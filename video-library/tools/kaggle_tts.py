#!/usr/bin/env python3
"""Make voiceover lines with Kokoro v1.0 (kokoro-onnx, Apache 2.0) in a private Kaggle GPU notebook.

usage: kaggle_tts.py jobs.json out_dir

jobs.json: [{"id": "...", "text": "...", "voice": "af_heart", "speed": 0.95}, ...]
Writes out_dir/<id>.wav (24 kHz mono) for every job, and skips ids that already exist.

Auth: the Kaggle token is read from KAGGLE_API_TOKEN and sent as a Bearer header.
It is never written to disk, printed or put in the notebook.
Flow: push a private GPU notebook -> wait -> download the zip -> delete the notebook
(which deletes its output too).
"""
import base64, io, json, os, sys, time, zipfile
import requests

USER = os.environ.get("KAGGLE_USERNAME", "VatsalThakkar1311")
SLUG = os.environ.get("VO_KERNEL", "video-library-vo")
API = os.environ.get("KAGGLE_API_BASE", "https://www.kaggle.com/api/v1/kernels.KernelsApiService/")

KERNEL = r'''
import base64, json, os, subprocess, sys, time, zipfile, urllib.request
t0 = time.time()
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "kokoro-onnx>=0.4.9", "soundfile"], check=True)
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "onnxruntime-gpu"])
REL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
for f in ["kokoro-v1.0.onnx", "voices-v1.0.bin"]:
    urllib.request.urlretrieve(REL + f, "/kaggle/working/" + f)
import numpy as np, soundfile as sf, onnxruntime as ort
from kokoro_onnx import Kokoro
prov = [p for p in ["CUDAExecutionProvider", "CPUExecutionProvider"] if p in ort.get_available_providers()]
sess = ort.InferenceSession("/kaggle/working/kokoro-v1.0.onnx", providers=prov)
tts = Kokoro.from_session(sess, "/kaggle/working/voices-v1.0.bin")
jobs = json.loads(base64.b64decode("__JOBS__").decode())
os.makedirs("/kaggle/working/out", exist_ok=True)
log = {"ok": 0, "failed": [], "providers": sess.get_providers(), "setup_s": round(time.time() - t0)}
for j in jobs:
    try:
        a, sr = tts.create(j["text"], voice=j["voice"], speed=float(j.get("speed", 1.0)), lang=j.get("lang", "en-us"))
        sf.write(f"/kaggle/working/out/{j['id']}.wav", a, sr, subtype="PCM_16")
        log["ok"] += 1
    except Exception as e:
        log["failed"].append([j["id"], repr(e)[:300]])
log["total_s"] = round(time.time() - t0)
json.dump(log, open("/kaggle/working/out/_log.json", "w"))
with zipfile.ZipFile("/kaggle/working/vo.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in os.listdir("/kaggle/working/out"):
        z.write("/kaggle/working/out/" + f, f)
import shutil; shutil.rmtree("/kaggle/working/out")
for f in ["kokoro-v1.0.onnx", "voices-v1.0.bin"]:
    os.remove("/kaggle/working/" + f)
print("DONE", json.dumps(log)[:2000])
'''


def call(method, body):
    tok = os.environ.get("KAGGLE_API_TOKEN")
    if not tok:
        sys.exit("Set KAGGLE_API_TOKEN (a KGAT_ token).")
    r = requests.post(API + method, json=body, headers={"Authorization": f"Bearer {tok}"}, timeout=120)
    if r.status_code >= 400:
        raise RuntimeError(f"{method}: {r.status_code} {r.text[:300]}")
    return r.json() if r.text else {}


def push(src, gpu):
    res = call("SaveKernel", {"slug": f"{USER.lower()}/{SLUG}", "newTitle": SLUG, "text": src, "language": "python",
                              "kernelType": "script", "isPrivate": True, "enableGpu": gpu, "enableInternet": True,
                              "datasetDataSources": [], "kernelDataSources": [], "competitionDataSources": [],
                              "modelDataSources": [], "categoryIds": []})
    if res.get("error"):
        raise RuntimeError(res["error"])
    print("pushed", res.get("ref"), "gpu" if gpu else "cpu", flush=True)


def status():
    st = call("GetKernelSessionStatus", {"userName": USER.lower(), "kernelSlug": SLUG})
    return str(st.get("status") or "queued").lower(), st.get("failureMessage")


def run(jobs, out_dir, queue_limit=int(os.environ.get("VO_GPU_WAIT", "600"))):
    """GPU first. If no GPU is free within queue_limit seconds, the same private notebook runs on CPU."""
    os.makedirs(out_dir, exist_ok=True)
    todo = [j for j in jobs if not os.path.exists(os.path.join(out_dir, j["id"] + ".wav"))]
    if not todo:
        print("nothing to do"); return
    src = KERNEL.replace("__JOBS__", base64.b64encode(json.dumps(todo).encode()).decode())
    gpu = os.environ.get("VO_GPU", "1") != "0"
    push(src, gpu)
    print("lines", len(todo), flush=True)
    t = time.time()
    while True:
        time.sleep(20)
        s, why = status()
        print(f"  {int(time.time() - t)}s {s}", flush=True)
        if "complete" in s:
            break
        if "error" in s or "cancel" in s:
            raise RuntimeError(f"kernel {s}: {why}")
        if gpu and s == "queued" and time.time() - t > queue_limit:
            print("no GPU free; running the same notebook on CPU", flush=True)
            call("DeleteKernel", {"userName": USER.lower(), "kernelSlug": SLUG})
            time.sleep(5)
            gpu = False; push(src, gpu); t = time.time()
    out = call("ListKernelSessionOutput", {"userName": USER.lower(), "kernelSlug": SLUG})
    zf = [f for f in out.get("files", []) if f.get("fileName", "").endswith("vo.zip")]
    if not zf:
        raise RuntimeError("no vo.zip in output; log: " + str(out.get("log", ""))[-1500:])
    data = requests.get(zf[0]["url"], timeout=600).content
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        z.extractall(out_dir)
    log = json.load(open(os.path.join(out_dir, "_log.json")))
    log["accelerator"] = "gpu" if gpu else "cpu"
    json.dump(log, open(os.path.join(out_dir, "_log.json"), "w"))
    print("log", json.dumps(log)[:1500])
    call("DeleteKernel", {"userName": USER.lower(), "kernelSlug": SLUG})
    print("notebook and its output deleted", flush=True)
    return log


if __name__ == "__main__":
    run(json.load(open(sys.argv[1])), sys.argv[2])
