const {card,dots,shot,rows,sub}=require('./lib.js');
const page=(f,w,x,y,r,z=1)=>`<div class="paper" data-bleed style="position:absolute;width:${w}px;left:${x}px;top:${y}px;transform:rotate(${r}deg);z-index:${z}"><img src="${shot(f)}"></div>`;
const fan=st=>st?`<div data-bleed>${page('cal-british-columbia-1.png',640,-40,150,-9)}${page('cal-ontario-1.png',640,330,110,8,2)}${page('cal-nova-scotia-1.png',800,60,60,-1.5,3)}</div>`
 :`<div data-bleed>${page('cal-british-columbia-1.png',620,-60,110,-10)}${page('cal-ontario-1.png',620,390,90,9,2)}${page('cal-nova-scotia-1.png',800,56,40,-1.5,3)}</div>`;
const foot=b=>`<div data-bleed style="position:absolute;left:0;right:0;bottom:0;height:${b}px;background:#EEF0FD;z-index:5"></div>`;
const {leaf}=require('./lib.js');
const date=(k,l,t,body)=>card('sk',k%2?'':'soft',`<div style="display:flex;gap:46px;align-items:center">${l}<h1 style="font-size:76px">${t}</h1></div>`,body,dots(5,k));
module.exports={
// ---------- the 2027 calendar: one picture, one story, one carousel
'sk-0104-calendar':{slides:[
 card('sk','soft',`<h1>No deadline sneaks up on you <em>this year.</em></h1>${sub('The free 2027 HR calendar for Canadian employers. Pick your province and download the PDF.')}`,fan,'staffkin.com/compliance-calendar',st=>foot(st?400:158))]},
'sk-0104-calendar-carousel':{story:[],slides:[
 card('sk','soft',`<h1>You only need 4 dates <em>to start 2027 calm.</em></h1>${sub('Write them down now. January gets loud.')}`,()=>`<div data-bleed>${page('cal-nova-scotia-1.png',980,-20,62,-3,3)}</div>`,dots(5,1),foot(158)),
 date(2,leaf('January','1','Friday'),'EI and CPP rates changed.',`<div>${rows(['<b>EI:</b> $1.64 from the employee and $2.30 from you, for each $100 of insurable pay.','<b>CPP:</b> 5.75% each, on pay from $3,500 up to $76,700 a year.'])}<p class="tell" style="margin-top:30px"><b>Do this:</b> check that your payroll shows the 2027 rates before the first pay run.</p><p class="sm" style="margin-top:26px">Quebec has its own rates for both. CAD.</p></div>`),
 date(3,leaf('February','15','Monday'),'A paid holiday in eight provinces.',`<div><p style="font-size:46px;line-height:1.36"><b>Family Day:</b> Alberta, B.C., New Brunswick, Ontario, Saskatchewan<br><b>Heritage Day:</b> Nova Scotia<br><b>Louis Riel Day:</b> Manitoba<br><b>Islander Day:</b> P.E.I.</p><p class="tell" style="margin-top:42px"><b>Do this:</b> tell the team now if you're open, and check who gets holiday pay.</p></div>`),
 date(4,`<div style="display:flex;gap:20px;flex:none">${leaf('February','28','Sunday',222)}${leaf('March','1','Monday',222)}</div>`,'One weekend, two deadlines.',`<div>${rows(["<b>Sunday, February 28:</b> yearly payroll report for workers' comp in Alberta, B.C., Saskatchewan, N.W.T. and Nunavut. Elsewhere, check your board.",'<b>Monday, March 1:</b> 2026 T4 slips and summary. February ends on a Sunday, so it moves to Monday.'])}<p class="tell" style="margin-top:30px"><b>Do this:</b> put both on Friday, February 26.</p></div>`),
 card('sk','dark',`<h1>The rest of the year <em>is already written down.</em></h1>${sub('A free PDF for federal employers and for every province and territory. Which date caught you last year?')}`,()=>`<div data-bleed>${page('cal-ontario-1.png',760,300,40,6)}${page('cal-nova-scotia-1.png',780,-10,70,-3,3)}</div>`,'staffkin.com/compliance-calendar',`<div data-bleed style="position:absolute;left:0;right:0;bottom:0;height:158px;background:#2E2A6B;z-index:5"></div>`)]},
};
