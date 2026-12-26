// node render.js jan|feb|mar|apr|may|jun [id filter]   OUT=folder for the pictures
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const {css}=require('./lib.js');const mon=process.argv[2],only=process.argv[3];
const posts=require('./'+mon+'.js');const OUT=process.env.OUT||path.join(__dirname,'..');
const names={kg:'keegix',sk:'staffkin',wp:'waypoint',nb:'neatbookings',jj:'jj-pumps'};
(async()=>{const b=await chromium.launch();const jobs=[];
for(const [id,p] of Object.entries(posts)){if(only&&!id.match(only))continue;
 p.story=p.story??true;p.slides.forEach((s,i)=>{jobs.push([id,`${id}_${i+1}`,s,0]);if(p.story===true||(p.story&&p.story.includes(i+1)))jobs.push([id,`${id}_${i+1}_story`,s,1])})}
const work=async()=>{const pg=await b.newPage({viewport:{width:1080,height:1350}});let j;
 while(j=jobs.shift()){const [id,n,s,st]=j;await pg.setViewportSize({width:1080,height:st?1920:1350});
 const tmp=`/tmp/w/${n}.html`;fs.writeFileSync(tmp,`<!doctype html><meta charset=utf8><style>${css}</style><body>${s(st).replace(/([A-Za-z0-9])'([a-z])/g,'$1’$2')}`);
 await pg.goto('file://'+tmp);await pg.evaluate(()=>document.fonts.ready);
 // measured checks: overflow, clipped main, small text
 const w=await pg.evaluate((st)=>{const o=[];const H=innerHeight;const m=document.querySelector('.m');if(m){
  if(m.scrollHeight>m.clientHeight+2)o.push('main overflows '+(m.scrollHeight-m.clientHeight));
  const hb=document.querySelector('.h').getBoundingClientRect().bottom;
  for(const e of m.children){const r=e.getBoundingClientRect();if(!e.dataset.bleed&&(r.top<hb-2||r.bottom>document.querySelector('.f').getBoundingClientRect().top+2))o.push('main child overlaps '+Math.round(r.top-hb)+' '+Math.round(r.bottom))}}
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){if(!t.data.trim())continue;const e=t.parentElement;if(e.tagName=='STYLE')continue;
   const rg=document.createRange();rg.selectNodeContents(t);const r=rg.getBoundingClientRect();const fs=r.height&&parseFloat(getComputedStyle(e).fontSize)*(e.ownerSVGElement?e.ownerSVGElement.getScreenCTM().a:1);
   if(r.left<40||r.right>1040||r.top<40||r.bottom>H-30)if(!e.closest('[data-bleed]'))o.push('edge: '+t.data.trim().slice(0,30));if(fs<29.5&&!e.closest('[data-tiny]'))o.push(Math.round(fs)+'px: '+t.data.trim().slice(0,30))}
  return o},st);
 const d=path.join(OUT,names[id.slice(0,2)],mon);fs.mkdirSync(d,{recursive:true});
 await pg.screenshot({path:path.join(d,n+'.png')});if(w.length)console.log(n,w.join(' | '));fs.unlinkSync(tmp)}await pg.close()};
await Promise.all([1,2,3,4].map(work));await b.close()})()
