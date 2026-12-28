// Shared look for the 2027 resource posts. Fonts are open fonts, read from the FONTS folder.
const fs=require('fs'),path=require('path');
const A=process.env.FONTS||'/tmp/fonts', SH=path.join(__dirname,'shots');
const ff=(n,f,w,x='')=>`@font-face{font-family:'${n}';src:url(file://${A}/${f});font-weight:${w};${x}}`;
const css=`
${ff('Newsreader','Newsreader.ttf','200 800')}${ff('Newsreader','Newsreader-Italic.ttf','200 800','font-style:italic')}${ff('Archivo','Archivo.ttf','100 900','font-stretch:62% 125%')}
${ff('Outfit','Outfit.ttf','100 900')}${ff('Manrope','Manrope.ttf','200 800')}${ff('DM Sans','DMSans.ttf','100 1000')}${ff('Kalam','Kalam-400.ttf',400)}${ff('Kalam','Kalam-700.ttf',700)}
${ff('Satoshi','satoshi-400.woff2',400)}${ff('Satoshi','satoshi-500.woff2',500)}${ff('Satoshi','satoshi-700.woff2',700)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;overflow:hidden;-webkit-font-smoothing:antialiased}
.c{position:relative;width:1080px;height:1350px;padding:84px 84px 72px;display:flex;flex-direction:column;overflow:hidden}
.c.st{height:1920px;padding:270px 84px 330px}
h1{text-wrap:balance}.sub{text-wrap:pretty;margin-top:28px;font-size:42px;line-height:1.35}
.kick{font-size:34px;font-weight:600;margin-bottom:24px}
.m{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;position:relative;padding:44px 0}
.f{display:flex;align-items:center;justify-content:space-between;font-size:32px;height:56px;position:relative;z-index:6}
.h{position:relative;z-index:7}
.logo{display:flex;align-items:center;gap:14px}
.dots{display:flex;gap:13px}.dots i{width:14px;height:14px;border-radius:9px;background:currentColor;opacity:.25}.dots i.on{opacity:1}
svg{display:block;overflow:visible}img{display:block}
/* a real page, shown as paper */
.paper{background:#fff;overflow:hidden;box-shadow:0 26px 60px #1b184a33,0 2px 6px #1b184a22;border-radius:6px}
.paper img{width:100%}
/* a real screen, shown on a phone */
.phone{background:#0d1220;border-radius:58px;padding:14px;box-shadow:0 30px 70px #0b122040}.phone div{border-radius:45px;overflow:hidden;background:#fff}.phone img{width:100%}
.win{border-radius:22px;overflow:hidden;background:#fff;box-shadow:0 22px 54px #0b122026,0 0 0 2px #0b12201a}.win img{width:100%}
.row{display:flex;gap:30px;align-items:flex-start;padding:26px 0;border-top:3px solid var(--line);font-size:46px;line-height:1.26}.row:first-child{border-top:0}
.n{flex:none;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:700;background:var(--soft);color:var(--deep)}
.box{flex:none;width:52px;height:52px;border-radius:12px;border:5px solid var(--deep);margin-top:2px;display:flex;align-items:center;justify-content:center}
.tell{border-radius:28px;padding:42px 46px;font-size:44px;line-height:1.34;background:var(--soft);color:var(--ink)}
.tell b{color:var(--deep)}
.sm{font-size:32px;line-height:1.4;color:var(--mute)}
/* Staffkin */
.sk{--ink:#23213F;--deep:#2E2A6B;--soft:#EEF0FD;--line:#D9DCF2;--mute:#5F5C85;--pop:#4F63E8;font-family:Outfit;color:var(--ink);background:#fff}
.sk h1{font-size:88px;line-height:1.08;letter-spacing:-.02em;font-weight:600}
/* Keegix */
.kg{--ink:#15304A;--deep:#15304A;--soft:#E3ECE9;--line:#D3DCDA;--mute:#4E5C66;--pop:#15304A;font-family:Archivo;color:var(--ink);background:#fff}
.kg h1{font-family:Newsreader;font-weight:500;font-size:94px;line-height:1.05;letter-spacing:-.025em}
.kg h1 em{font-style:normal;background:linear-gradient(transparent 76%,#F4C430 76%,#F4C430 94%,transparent 94%)}
.kg .logo{font-weight:800;font-stretch:120%;font-size:38px;letter-spacing:-.01em}
/* Waypoint */
.wp{--ink:#12252F;--deep:#9E1149;--soft:#FBE3EC;--line:#E3DED2;--mute:#5A6B75;--pop:#C2185B;font-family:'DM Sans';color:var(--ink);background:#FBF9F4}
.wp h1{font-family:Manrope;font-size:84px;line-height:1.1;letter-spacing:-.045em;font-weight:700}
.wp .logo{font-family:Manrope;font-weight:700;font-size:37px;letter-spacing:-.02em}
/* NeatBookings */
.nb{--ink:#1A1D1A;--deep:#1F6619;--soft:#EAF3E7;--line:#DEE3DB;--mute:#565B54;--pop:#1F6619;font-family:Satoshi;color:var(--ink);background:#fff}
.nb h1{font-size:92px;line-height:1.06;letter-spacing:-.035em;font-weight:700}
.nb .logo{font-weight:700;font-size:38px;letter-spacing:-.03em;color:#141A2A}
h1 em{font-style:normal;color:var(--pop)}
.sub,.f{color:var(--mute)}.logo{color:var(--ink)}
.sk.soft{background:#EEF0FD}.kg.soft{background:#E3ECE9}.wp.soft{background:#FBE3EC}.nb.soft{background:#EAF3E7}.soft{--soft:#fff}.sk.soft{--line:#CDD2F0}.kg.soft{--line:#C3D0CD}.nb.soft{--line:#CBDAC6}.wp.cloud{--soft:#fff;--line:#D9CFBC}.nb.warm{--soft:#fff}.kg.yel{background:#F4C430;--mute:#15304A;--line:#15304A33;--soft:#fff}.kg.yel h1 em{background:none}
.sk.dark{background:#2E2A6B;--mute:#D5D9FB;--ink:#fff;--pop:#B9C2FF;--line:#5650A0;--soft:#3D3888;--deep:#fff}
.kg.dark{background:#0E2236;--mute:#C6D2DC;--ink:#fff;--line:#2A4660;--soft:#1B3A55;--deep:#fff}.kg.dark h1 em{background:none;color:#F4C430}
.wp.dark{background:#12252F;--mute:#C9D3D8;--ink:#fff;--pop:#FF7FB0;--line:#34505D;--soft:#1F3A46;--deep:#FF9CC3}
.wp.cloud{background:#F2ECE0}.nb.dark{background:#16301A;--mute:#CFE0CB;--ink:#fff;--pop:#A7D69D;--line:#355239;--soft:#24452A;--deep:#fff}.nb.dark .logo{color:#fff}
.nb.warm{background:#F5F4F0}
`;
const kmark=d=>`<svg width="48" height="52" viewBox="10 2 44 60"><path d="M20 4h24a8 8 0 0 1 8 8v30L32 60 12 42V12a8 8 0 0 1 8-8z" fill="${d?'#fff':'#15304A'}"/><circle cx="32" cy="17" r="6" fill="#F4C430"/><rect x="22" y="31" width="20" height="4" rx="2" fill="${d?'#15304A':'#fff'}"/><rect x="25" y="39" width="14" height="4" rx="2" fill="${d?'#15304A':'#fff'}"/></svg>`;
const wsvg=d=>fs.readFileSync(path.join(__dirname,d?'waypoint-mark-reversed.svg':'waypoint-mark.svg'),'utf8').replace(/viewBox="0 0 128 128" width="128" height="128"/,'viewBox="22 18 84 84" width="62" height="62"');
const nmark=`<svg width="50" height="50" viewBox="0 0 96 96"><rect width="96" height="96" rx="24" fill="#141A2A"/><path d="M19.5 47 A22.5 22.5 0 0 1 64.5 47 V70 A6.5 6.5 0 0 1 51.5 70 V47 A9.5 9.5 0 0 0 32.5 47 V70 A6.5 6.5 0 0 1 19.5 70 Z" fill="#fff"/><rect x="66" y="58" width="13" height="13" rx="3.5" fill="#5FAE4A"/></svg>`;
const logo=(b,d)=>`<div class="logo">${b=='nb'?`${nmark}<span>neatbookings<span style="color:#5FAE4A">.</span></span>`:b=='kg'?kmark(d)+'Keegix':b=='wp'?wsvg(d)+'Waypoint':`<img src="file://${A}/staffkin-logo${d?'-white':''}.svg" height="50">`}</div>`;
const dots=(n,k)=>`<div class="dots">${Array.from({length:n},(_,i)=>`<i class="${i==k-1?'on':''}"></i>`).join('')}</div>`;
// card(brand, look, head, main, footer right, extra layer). Each part is html, or a function of "is it a story".
const curl=t=>t.replace(/(\w)'(\w)/g,'$1’$2').replace(/(\d|s)' /g,'$1’ ');
const card=(b,look,head,main,foot,extra='')=>st=>curl(card0(b,look,head,main,foot,extra)(st));
const card0=(b,look,head,main,foot,extra)=>st=>{const r=x=>typeof x=='function'?x(st):x;
 return `<div class="c ${b} ${look} ${st?'st':''}">${extra?r(extra):''}<div class="h">${r(head)}</div><div class="m">${r(main)}</div><div class="f">${logo(b,look.includes('dark'))}<div>${r(foot)}</div></div></div>`};
const shot=f=>`file://${SH}/${f}`;
const rows=(items,kind='n',from=1)=>`<div>${items.map((t,i)=>`<div class="row"><span class="${kind=='n'?'n':'box'}">${kind=='n'?i+from:''}</span><span>${t}</span></div>`).join('')}</div>`;
const sub=t=>`<p class="sub">${t}</p>`;
// a photo or a real screen that fills the space under the headline
const pic=(f,pos='50% 40%')=>`<div style="flex:1;min-height:0;border-radius:36px;overflow:hidden"><img src="${shot(f)}" style="width:100%;height:100%;object-fit:cover;object-position:${pos}"></div>`;
const screen=(f,o={})=>`<div data-tiny style="${o.fit?'':'flex:0 1 auto;'}min-height:0;width:${o.w||900}px;margin:0 auto;border-radius:26px;overflow:hidden;background:${o.bg||'#fff'};box-shadow:0 26px 60px #0b122030,0 0 0 2px #0b122014;padding:${o.pad||0}px"><img src="${shot(f)}" style="width:100%;${o.up?`margin-top:-${o.up}px`:''}"></div>`;
// a chat bubble; me = from the host
const say=(t,me,o='')=>`<div style="max-width:800px;${me?'align-self:flex-end;margin-left:auto;border-bottom-right-radius:10px;background:var(--me,#15304A);color:var(--mei,#fff)':'align-self:flex-start;border-bottom-left-radius:10px;background:var(--soft);color:var(--ink)'};border-radius:40px;padding:34px 42px;font-size:44px;line-height:1.34;${o}">${t}</div>`;
// quiz choices
const pick=(items,right=-1,dim=1)=>`<div style="display:grid;gap:26px">${items.map((t,i)=>`<div style="display:flex;align-items:center;gap:32px;border-radius:30px;padding:36px 40px;font-size:50px;line-height:1.25;font-weight:600;${right==i?'background:var(--deep);color:var(--on,#fff)':'background:var(--soft)'};${dim&&right>=0&&right!=i?'opacity:.55':''}"><span style="flex:none;width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:700;${right==i?'background:#fff;color:#1a1d1a':'background:var(--deep);color:var(--on,#fff)'}">${'ABC'[i]}</span><span>${t}</span></div>`).join('')}</div>`;
// two boxes, one over the other: not this, then this
const swap=(a,b,la='Before',lb='After')=>`<div style="display:grid;gap:34px"><div style="border-radius:32px;padding:38px 44px 44px;background:var(--soft)"><p style="font-size:34px;font-weight:700;margin-bottom:16px;color:var(--mute)">${la}</p><div style="font-size:46px;line-height:1.32;color:var(--mute)">${a}</div></div><div style="border-radius:32px;padding:38px 44px 44px;background:var(--deep);color:var(--on,#fff)"><p style="font-size:34px;font-weight:700;margin-bottom:16px;opacity:.85">${lb}</p><div style="font-size:50px;line-height:1.3">${b}</div></div></div>`;
// one date, big, like a leaf from a wall calendar
const leaf=(mon,day,wd,w=330)=>`<div style="width:${w}px;border-radius:30px;overflow:hidden;background:#fff;box-shadow:0 18px 44px #2e2a6b26;text-align:center;flex:none"><div style="background:#2E2A6B;color:#fff;font-size:${w<300?34:40}px;font-weight:600;padding:14px 0">${mon}</div><div style="font-size:${w*.58}px;line-height:1;font-weight:600;color:#2E2A6B;padding:20px 0 6px;letter-spacing:-.04em">${day}</div><div style="font-size:${w<300?32:36}px;color:#5F5C85;padding-bottom:20px">${wd}</div></div>`;
// two short swaps on one slide
const swaps=(list,la='Before',lb='After')=>`<div style="flex:none;display:grid;gap:40px">${list.map(([a,b])=>`<div style="border-radius:32px;overflow:hidden"><div style="background:var(--soft);padding:26px 40px 30px;font-size:42px;line-height:1.3;color:var(--mute)"><b style="display:block;font-size:32px;margin-bottom:8px">${la}</b>${a}</div><div style="background:var(--deep);color:var(--on,#fff);padding:26px 40px 32px;font-size:44px;line-height:1.3"><b style="display:block;font-size:32px;margin-bottom:8px;opacity:.85">${lb}</b>${b}</div></div>`).join('')}</div>`;
const tell=(t,o='')=>`<p class="tell" style="margin-top:36px;${o}">${t}</p>`;
const small=t=>`<p class="sm" style="margin-top:28px">${t}</p>`;
module.exports={css,card,dots,logo,shot,rows,sub,SH,pic,screen,say,pick,swap,swaps,tell,small,leaf};
