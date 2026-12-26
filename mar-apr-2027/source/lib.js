// Shared look for the March and April 2027 posts. Fonts are open fonts, read from ASSETS.
const fs=require('fs'),path=require('path');
const A=process.env.ASSETS||'/tmp/w/fonts';
const css=`
@font-face{font-family:Newsreader;src:url(file://${A}/Newsreader.ttf);font-weight:200 800}
@font-face{font-family:Newsreader;font-style:italic;src:url(file://${A}/Newsreader-Italic.ttf);font-weight:200 800}
@font-face{font-family:Archivo;src:url(file://${A}/Archivo.ttf);font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:Outfit;src:url(file://${A}/Outfit.ttf);font-weight:100 900}
@font-face{font-family:Manrope;src:url(file://${A}/Manrope.ttf);font-weight:200 800}
${[400,500,600,700].map(w=>`@font-face{font-family:'DM Sans';font-weight:${w};src:url(file://${A}/DMSans-${w}.ttf)}@font-face{font-family:Caveat;font-weight:${w};src:url(file://${A}/Caveat-${w}.ttf)}`).join('')}
@font-face{font-family:Kalam;font-weight:400;src:url(file://${A}/Kalam-400.ttf)}@font-face{font-family:Kalam;font-weight:700;src:url(file://${A}/Kalam-700.ttf)}
@font-face{font-family:Courier;font-weight:400;src:url(file://${A}/CourierPrime-400.ttf)}@font-face{font-family:Courier;font-weight:700;src:url(file://${A}/CourierPrime-700.ttf)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;overflow:hidden;-webkit-font-smoothing:antialiased}
.c{position:relative;width:1080px;height:1350px;padding:84px 84px 76px;display:flex;flex-direction:column;overflow:hidden}
.c.st{height:1920px;padding:270px 84px 330px}
h1{font-weight:500;text-wrap:balance}
.kick+h1{margin-top:0}
.sub{text-wrap:balance;margin-top:30px;font-size:42px;line-height:1.35}
.kick{font-size:32px;margin-bottom:26px}
.m{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;position:relative;padding:44px 0}
.f{display:flex;align-items:center;justify-content:space-between;font-size:31px;height:56px;position:relative}
.logo{display:flex;align-items:center;gap:14px}
.dots{display:flex;gap:13px}.dots i{width:14px;height:14px;border-radius:9px;background:currentColor;opacity:.25}.dots i.on{opacity:1}
svg{display:block;overflow:visible}
/* Keegix */
.kg{font-family:Archivo;color:#15304A;background:#fff}
.kg h1{font-family:Newsreader;font-size:90px;line-height:1.06;letter-spacing:-.025em}
.kg h1 em{background:linear-gradient(transparent 76%,#F4C430 76%,#F4C430 94%,transparent 94%)}
.kg .sub{color:#4E5C66}.kg .f{color:#4E5C66}.kg .logo{color:#15304A;font-weight:800;font-stretch:120%;font-size:38px;letter-spacing:-.01em}
.kg.glass{background:#E3ECE9}.kg.navy{background:#0E2236;color:#fff}.kg.navy h1 em{background:none;color:#F4C430}.kg.navy .sub,.kg.navy .f{color:#C6D2DC}.kg.navy .logo{color:#fff}
.kg.yel{background:#F4C430}.kg.yel h1 em{background:none}.kg.yel .sub,.kg.yel .f{color:#15304A}
/* Staffkin */
.sk{font-family:Outfit;color:#23213F;background:#fff}
.sk h1{font-size:84px;line-height:1.1;letter-spacing:-.02em;font-weight:600}.sk h1 em{font-style:normal;color:#5067F2}
.sk .sub,.sk .f{color:#5F5C85}.sk.mist{background:#EEF0FD}.sk.ind{background:#2E2A6B;color:#fff}.sk.ind h1 em{color:#B9C2FF}.sk.ind .sub,.sk.ind .f{color:#D5D9FB}
/* Waypoint */
.wp{font-family:'DM Sans';color:#12252F;background:#FBF9F4}
.wp h1{font-family:Manrope;font-size:80px;line-height:1.12;letter-spacing:-.045em;font-weight:600}.wp h1 em{font-style:normal;color:#C2185B}
.wp .sub,.wp .f{color:#5A6B75}.wp.cloud{background:#F2ECE0}.wp.ink{background:#12252F;color:#fff}.wp.ink h1 em{color:#FF7FB0}.wp.ink .sub,.wp.ink .f{color:#C9D3D8}
.wp .logo{font-family:Manrope;font-weight:700;font-size:37px;letter-spacing:-.02em;color:#12252F}.wp.ink .logo{color:#fff}
`;
const kmark=(w)=>`<svg width="48" height="52" viewBox="10 2 44 60"><path d="M20 4h24a8 8 0 0 1 8 8v30L32 60 12 42V12a8 8 0 0 1 8-8z" fill="${w?'#fff':'#15304A'}"/><circle cx="32" cy="17" r="6" fill="#F4C430"/><rect x="22" y="31" width="20" height="4" rx="2" fill="${w?'#15304A':'#fff'}"/><rect x="25" y="39" width="14" height="4" rx="2" fill="${w?'#15304A':'#fff'}"/></svg>`;
const wmark=fs.readFileSync(path.join(__dirname,'waypoint-mark.svg'),'utf8');
const wrev=fs.readFileSync(path.join(__dirname,'waypoint-mark-reversed.svg'),'utf8');
const wm=(d)=>(d?wrev:wmark).replace('viewBox="0 0 128 128" width="128" height="128"','viewBox="22 18 84 84" width="62" height="62"');
const logo=(b,d)=>b=='kg'?`<div class="logo">${kmark(d)}Keegix</div>`:b=='wp'?`<div class="logo">${wm(d)}Waypoint</div>`:`<div class="logo"><img src="file://${A}/staffkin-logo${d?'-white':''}.svg" height="50"></div>`;
const dots=(n,k)=>`<div class="dots">${Array.from({length:n},(_,i)=>`<i class="${i==k-1?'on':''}"></i>`).join('')}</div>`;
// card(brand, look, head html, main html, footer right)
const card=(b,look,head,main,foot,extra='')=>st=>{const r=x=>typeof x=='function'?x(st):x;
 return `<div class="c ${b} ${look} ${st?'st':''}">${extra?r(extra):''}<div class="h">${r(head)}</div><div class="m">${r(main)}</div><div class="f">${logo(b,['navy','ind','ink'].includes(look))}<div>${r(foot)}</div></div></div>`};
module.exports={css,card,dots,logo,kmark,A};
