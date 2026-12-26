# Builds the four CAPTIONS files. Alt text comes from alt.js, which reads the slides themselves.
import json,sys
alt=json.load(open(sys.argv[1]))
HOOK={'cost':'cost','false':'false statement','comp':'comparison','warn':'warning','call':'callout','bold':'bold'}
LINK='Free on our site, link in bio.'
P=[]  # brand,id,date,title,resource,url,hook,story,format,next,feeling,ig,fb,li,tt,sources,photo
def post(*a):P.append(a)
exec(open('captions_data.py').read())
# NeatBookings posts go out on Waypoint's pages, whose bio link is Waypoint's: name the address instead.
P=[p[:11]+tuple(t.replace(LINK,'Free at neatbookings.com/'+('templates' if 'neatbookings.com/templates' in p[5] else 'tools')) for t in p[11:15])+p[15:] if p[0]=='nb' else p for p in P]
NUM=set('ABC123456789')
def say(x,n):
    h=' '.join(t if t[-1] in '.?!:”"' else t+'.' for t in x['h']);m=[];q=None
    for t in x['m']:
        if len(t)==1 and t in NUM: q=t;continue
        m.append(f'{q}: {t}' if q else t);q=None
    lab={'Before','After','Mistake','Fix','Slow','Quick'};o=[];i=0
    while i<len(m):
        if m[i] in lab and i+1<len(m): o.append(m[i]+': '+m[i+1]);i+=2
        else: o.append(m[i]);i+=1
    b=' '.join(t if t[-1] in '.?!:”"' else t+'.' for t in o)
    s=h+(' '+b if b else '')+(' '+'. '.join(x['pics'])+'.' if x['pics'] else '')
    return s+(f" Address: {x['f'][0]}." if x['f'] and '.' in x['f'][0] and not x['f'][0].startswith('Free') else '')
NAME={'sk':('Staffkin','staffkin'),'kg':('Keegix','keegix'),'wp':('Waypoint','waypoint'),'nb':('NeatBookings','neatbookings')}
def block(p):
    k,id,date,title,res,url,hook,story,fmt,nxt,feel,ig,fb,li,tt,src,photo=p
    f=NAME[k][1];o=[f'## {date}: {title}\n']+(['**Do not post until the "Days your team may be marking" section is live on the calendar page.**\n'] if 'HOLD' in date else [])+[f'**Resource:** {res}, {url} (free, no sign-up)\n',
    f'**Pictures:** `{f}/{id}_1.png` to `_5.png`. Story: `{f}/{id}_1_story.png`\n',
    f'- Hook: {hook}\n- Story type: {story}\n- Format: {fmt}\n- Next step: {nxt}\n- Feeling: {feel}\n']
    for n,t in (('Instagram',ig),('Facebook',fb),('LinkedIn',li),('TikTok',tt)): o.append(f'**{n} caption**\n\n{t.strip()}\n')
    o.append('**Alt text**\n\n'+'\n'.join(f'{i+1}. {say(x,i)}' if i<5 else f'\nStory: {say(x,i)}' for i,x in enumerate(alt[id]))+'\n')
    if src:o.append('**Checked on December 26, 2026 at**\n'+'\n'.join('- '+s for s in src)+'\n')
    o.append(f'**Photo:** {photo}\n');return '\n'.join(o)
for k,(N,f) in NAME.items():
    body='\n'.join(block(p) for p in P if p[0]==k)
    path=f'../CAPTIONS-{f}.md'
    if k=='sk':
        old=open(path).read();i=old.find('\n## Fri Jan 22');old=old[:i+1] if i>0 else old.rstrip()+'\n\n'
    else: old=f'# {N}: resource posts 2027\n\nDRAFT. Nothing here is posted, scheduled or approved. Dates are suggestions.\n\nFeed pictures are 1080 x 1350 (4:5). Story pictures are 1080 x 1920 (9:16) and end in `_story`.\n\n'
    open(path,'w').write(old+body)
