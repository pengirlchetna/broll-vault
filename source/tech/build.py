import json,os,re,collections
bad=re.compile(r'christmas|santa|xmas|wedding|bride|yoga|romantic|kiss|halloween|valentine|bikini|beer|wine|cocktail|champagne|alcohol|cigarette|smok|gun|weapon|soldier|riot|military|church|pray|baby|toddler|little girl|children|kids?\b|funeral|blood|drunk|nude|lingerie|easter|meditat',re.I)
def nice(t):
    t=t.strip().rstrip('.'); return t[:1].upper()+t[1:]
items=[]
for x in json.load(open('mk_videos.json')):
    if not os.path.exists(f"t_mk{x['i']}.jpg") or bad.search(x['t']): continue
    b=f"https://assets.mixkit.co/videos/{x['i']}/{x['i']}"
    items.append(dict(i='mk'+x['i'],s='Mixkit',c=x['shelf'],k='video',t=nice(x['t']),th=f"data/t_mk{x['i']}.jpg",pv=b+'-360.mp4',dl=b+'-720.mp4',dq='720p',pg=x['page'],more='1080p and 4K on its page',kw=' '.join(x['tags'])))
cv=sorted(json.load(open('cv_videos.json')),key=lambda x:-x['dl'])
for x in cv:
    if not os.path.exists(f"t_cv{x['i']}.jpg") or bad.search(x['t']+' '+x['d']): continue
    hm=x.get('hmax') or 1080
    items.append(dict(i='cv'+x['i'],s='Coverr',c=x['shelf'],k='video',t=nice(x['t']),th=f"data/t_cv{x['i']}.jpg",pv=x['prev'],dl=x['mp4'],dq='1080p',pg='https://coverr.co/videos/'+x['slug'],more=('4K on its page' if hm>=2160 else ''),v=x['vert'],dur=round(x['dur']),kw=' '.join(x['tags'])+' '+x['d'][:160]))
amap={'click':'ui','interface':'ui','notification':'ui','pop':'ui','error':'ui','camera':'ui','whoosh':'whoosh','swoosh':'whoosh','transition':'whoosh','glitch':'whoosh','typing':'typing','keyboard':'typing','win':'wins','bell':'wins','cash':'wins',
      'tech':'mtech','electronic':'mtech','corporate':'mup','upbeat':'mup','hip-hop':'mhip','lofi':'mchill','chill':'mchill'}
mbad=re.compile(r'romantic|wedding|yoga|meditat|relax|praise|lord|pills|molly|lean|twerk|love|nap time|forest|spirit|nature|waka|trap hamza|sparta',re.I)
seen=set()
for x in json.load(open('mk_audio.json')):
    c=amap.get(x['tag'])
    if not c or (x['kind']=='music' and mbad.search(x['t'])) or (x['kind'],x['i']) in seen: continue
    seen.add((x['kind'],x['i']))
    if x['kind']=='sfx':
        dl=f"https://assets.mixkit.co/active_storage/sfx/{x['i']}/{x['i']}.wav"; pg=f"https://mixkit.co/free-sound-effects/{x['tag']}/"
    else:
        dl=x['prev']; pg="https://mixkit.co/free-stock-music/"+('tag/' if x['tag'] not in('upbeat','chill') else 'mood/')+x['tag']+'/'
    items.append(dict(i='a'+x['kind'][0]+x['i'],s='Mixkit',c=c,k='audio',t=nice(x['t']),pv=x['prev'],dl=dl,dq='WAV' if x['kind']=='sfx' else 'MP3',pg=pg,durs=x['dur'],kw=x['tag']))
cats=[
 dict(id='stress',g='video',name='Stress and overwhelm',icon='frown',col='tomato',use='The pain-point hook: "you, doing it the old way." Open on it, then cut to the fix.'),
 dict(id='laptop',g='video',name='Laptop and desk work',icon='laptop',col='sea',use='Typing, home office, remote work. Sits under "I built this in an hour" or any setup line.'),
 dict(id='code',g='video',name='Code and screens',icon='code-xml',col='plum',use='Scrolling code and screens for the "here is what happens behind it" beat.'),
 dict(id='ai',g='video',name='AI and futuristic',icon='bot',col='plum',use='Robots, holograms, VR, sci-fi UI. Use for "AI does this now" lines; one shot, not a whole minute.'),
 dict(id='phone',g='video',name='Phones and apps',icon='smartphone',col='sea',use='Scrolling, tapping, texting, social apps. Great for "from your phone" and notification moments.'),
 dict(id='team',g='video',name='Meetings and teams',icon='users',col='mint',use='Calls, meetings, startup offices. Under "your team", "clients", "agency" lines.'),
 dict(id='data',g='video',name='Data, networks and servers',icon='database',col='sea',use='Server rooms, network lines, digital streams. Fills "connects to your apps" and scale claims.'),
 dict(id='growth',g='video',name='Money, charts and shopping',icon='trending-up',col='sun',use='Charts, cash, online shopping, checkout. For revenue, e-commerce and "it paid off" beats.'),
 dict(id='win',g='video',name='Wins and reactions',icon='party-popper',col='sun',use='Celebrating, excited, shocked faces. The payoff after the reveal, 1 to 2 seconds.'),
 dict(id='city',g='video',name='City and time-lapse',icon='building-2',col='sea',use='Time-lapses and city lights for "1 hour later", hustle and time passing.'),
 dict(id='abstract',g='video',name='Tech backgrounds and loops',icon='sparkles',col='plum',use='Particles, circuits, gradients. Put them behind title cards, text hooks and quotes.'),
 dict(id='glitch',g='video',name='Glitch, transitions, light leaks',icon='tv',col='tomato',use='Lay on top with Screen or Add blend for cuts between scenes and "something broke" moments.'),
 dict(id='green',g='video',name='Green screen',icon='scan',col='mint',use='Key out the green to drop your screen recording or UI onto a laptop or phone.'),
 dict(id='ui',g='audio',name='Clicks, pops and UI sounds',icon='mouse-pointer-click',col='sea',use='Every on-screen tap, button and notification. Small clicks make screen recordings feel real.'),
 dict(id='whoosh',g='audio',name='Whooshes and transitions',icon='wind',col='mint',use='Under every cut, zoom and sticker pop-in. Keep them 6 to 10 dB under the voice.'),
 dict(id='typing',g='audio',name='Typing and keyboards',icon='keyboard',col='plum',use='Under prompt-typing shots and "I just typed one line" moments.'),
 dict(id='wins',g='audio',name='Dings, wins and cash',icon='bell-ring',col='sun',use='The reveal, the result, the sale. One hit on the payoff frame.'),
 dict(id='mtech',g='audio',name='Music: tech and electronic',icon='music',col='plum',use='Driving beds for AI explainers and product demos.'),
 dict(id='mup',g='audio',name='Music: upbeat and corporate',icon='music-2',col='sun',use='Brighter beds for launches, wins and founder stories.'),
 dict(id='mhip',g='audio',name='Music: hip-hop and trap',icon='music-3',col='tomato',use='Punchy beds for fast cuts and trend-style reels.'),
 dict(id='mchill',g='audio',name='Music: lo-fi and chill',icon='headphones',col='mint',use='Soft beds for desk vlogs and calm talking-head explainers.'),
]
order={c['id']:n for n,c in enumerate(cats)}
items=[x for x in items if x['c'] in order]
for x in items:
    if x['c']=='mchill': x['c']='mup'
cats=[c for c in cats if c['id']!='mchill']
for c in cats:
    if c['id']=='mup': c['name']='Music: upbeat, corporate and lo-fi'; c['use']='Brighter beds for launches and wins, softer lo-fi for desk vlogs and calm explainers.'
gneg=re.compile(r'couple|girlfriend|boyfriend|family|pregnan|birthday|graduat|new year|firework|hugg|mosque|temple|wailing|screaming|street market|moving boxes|photographer|vintage camera|hotel',re.I)
pos={
 'win':r'laptop|computer|office|desk|business|screen|phone|smartphone|tablet|green (back|screen)|work|team|colleague|employee|startup|surprised|shocked|amazed|thumbs|winner|success|goal|yes',
 'growth':r'money|cash|dollar|euro|coin|bill|chart|graph|stock|invest|trading|financ|bank|card|payment|pay|online|commerce|checkout|credit|calculat|crypto|bitcoin|tablet|laptop|smartphone|phone|delivery|package|shopping cart|sale',
 'team':r'office|meeting|business|colleague|team|cowork|video call|facetime|zoom|conference|presentation|startup|handshake|shaking hands|laptop|computer|whiteboard|brainstorm|employee|work|call',
 'phone':r'phone|iphone|mobile|app\b|texting|message|scroll|tablet|selfie|social|swip|tap',
 'data':r'server|data|network|cable|digital|code|screen|monitor|computer|laptop|tablet|chip|circuit|hologra|interface|dots|lines|binary|cyber|tech|crypto|graph|particle|connect',
 'stress':r'work|office|desk|laptop|computer|paper|deadline|business|overtime|phone|screen|headache|stress|overwhelm|tired|exhaust|frustrat|anxi|upset|bored|sleep',
 'ai':r'robot|vr\b|virtual|hologra|futur|\bai\b|artificial|circuit|cyber|digital|sci-fi|neon|android|3d|interface|tech|metaverse|headset',
}
def keep(x):
    if x['k']!='video': return True
    hay=x['t']+' '+(x.get('kw','') if x['s']=='Coverr' else '')
    if gneg.search(x['t']+' '+x.get('kw','')): return False
    p=pos.get(x['c']); return not p or re.search(p,hay,re.I)
items=[x for x in items if keep(x)]
# interleave sources within each shelf
by=collections.defaultdict(lambda:collections.defaultdict(list))
for x in items: by[x['c']][x['s']].append(x)
out=[]
for c in cats:
    d=by[c['id']]; ls=list(d.values()); n=0
    while any(ls):
        for l in ls:
            if l: out.append(l.pop(0))
out_ids=set()
items=[x for x in out if not (x['i'] in out_ids or out_ids.add(x['i']))]
old=json.load(open('/home/user/broll-vault.artifact/data/figures.json'))['src']
src=[s for s in old if s['g'] in ('Stock video','Photos','Audio','Type and icons') or s['name']=='Openverse']
json.dump(dict(items=items,cats=cats,src=src),open('figures.json','w'),separators=(',',':'))
C=collections.Counter(x['c'] for x in items); K=collections.Counter(x['k'] for x in items); S=collections.Counter(x['s'] for x in items if x['k']=='video')
print(len(items),K,S,sum(1 for x in items if x.get('v')),len(src)); print(C)
print(os.path.getsize('figures.json'))
