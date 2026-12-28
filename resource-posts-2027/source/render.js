// FONTS=<folder of open fonts> node render.js <brand file> [id filter]    draws the pictures and checks them
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os');
const {css}=require('./lib.js');const [,,file,only]=process.argv;const posts=require('./'+file+'.js');
const OUT=path.join(__dirname,'..',file.replace(/\d+$/,''));fs.mkdirSync(OUT,{recursive:true});const T=fs.mkdtempSync(path.join(os.tmpdir(),'r-'));
(async()=>{const b=await chromium.launch();const jobs=[];
for(const [id,p] of Object.entries(posts)){if(only&&!id.match(only))continue;p.slides.forEach((s,i)=>jobs.push([`${id}_${i+1}`,s,0]));(p.story||[1]).forEach(n=>jobs.push([`${id}_${n}_story`,p.storySlide||p.slides[n-1],1]))}
const work=async()=>{const pg=await b.newPage();let j;while(j=jobs.shift()){const [n,s,st]=j;await pg.setViewportSize({width:1080,height:st?1920:1350});
 const f=path.join(T,n+'.html');fs.writeFileSync(f,`<!doctype html><meta charset=utf8><style>${css}</style><body>${s(st)}`);await pg.goto('file://'+f);await pg.evaluate(()=>document.fonts.ready);
 await pg.evaluate(()=>{for(const e of document.querySelectorAll('[data-tiny]')){const i=e.querySelector('img');e.style.position='relative';if(i&&i.getBoundingClientRect().bottom>e.getBoundingClientRect().bottom+6)e.insertAdjacentHTML('beforeend','<i style="position:absolute;left:0;right:0;bottom:0;height:130px;background:linear-gradient(#fff0,#fff 82%)"></i>')}});
 const w=await pg.evaluate(st=>{const o=[],m=document.querySelector('.m'),f=document.querySelector('.f').getBoundingClientRect(),h=document.querySelector('.h').getBoundingClientRect();
  if(m.scrollHeight>m.clientHeight+2&&!m.querySelector('[data-bleed]'))o.push('main overflows by '+(m.scrollHeight-m.clientHeight));
  for(const e of m.children){const r=e.getBoundingClientRect();if(!('bleed' in e.dataset)&&(r.top<h.bottom-2||r.bottom>f.top+2))o.push(`overlap ${Math.round(r.top-h.bottom)} ${Math.round(f.top-r.bottom)}`)}
  for(const i of document.images)if(!i.naturalWidth)o.push('missing picture '+i.src);
  if(document.body.innerHTML.includes('\u2014'))o.push('em dash');
  const t=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let x;while(x=t.nextNode()){if(!x.data.trim())continue;const e=x.parentElement;if(e.tagName=='STYLE')continue;const g=document.createRange();g.selectNodeContents(x);const r=g.getBoundingClientRect(),z=parseFloat(getComputedStyle(e).fontSize)*(e.ownerSVGElement?e.ownerSVGElement.getScreenCTM().a:1);
   if((r.left<50||r.right>1030||r.top<(st?240:50)||r.bottom>innerHeight-(st?300:40))&&!e.closest('[data-bleed]'))o.push('edge: '+x.data.trim().slice(0,30));if(z<29.5&&!e.closest('[data-tiny]'))o.push(Math.round(z)+'px: '+x.data.trim().slice(0,30))}
  return o},st);
 await pg.screenshot({path:path.join(OUT,n+'.png')});if(w.length)console.log(n,w.join(' | '))}await pg.close()};
await Promise.all([1,2,3,4].map(work));await b.close();fs.rmSync(T,{recursive:true})})();
