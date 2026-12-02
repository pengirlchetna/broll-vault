import json, urllib.parse, urllib.request, re, concurrent.futures as cf, html
VC='collection:(prelinger OR stock_footage OR universal_newsreels OR fedflix OR nasa OR classic_cartoons OR feature_films OR Ephemeral_Films)'
def f(words):
    w=' OR '.join(words)
    return f'(title:({w}) OR subject:({w}))'
CATS=[
 # id, group, name, use, query, rows
 ('office','Video','Office chaos & busywork','Hook for "drowning in tasks", manual work before Runable', f(['office','typewriter','typewriters','secretary','secretaries','clerk','filing','paperwork','"office work"','stenographer']),18),
 ('computers','Video','Retro computers & "electronic brains"','AI and automation moments, "the old way of computing"', f(['computer','computers','univac','eniac','"electronic brain"','"data processing"','"punch card"','"punched card"','"IBM"','calculator']),18),
 ('future','Video','Robots & the world of tomorrow','Big-vision lines: "the future of work is here"', f(['robot','robots','future','tomorrow','"world of tomorrow"','futuristic','automation','"push button"']),18),
 ('factory','Video','Factories & assembly lines','"Runs on autopilot", scale, shipping fast', f(['"assembly line"','factory','factories','"mass production"','conveyor','manufacturing','industry']),16),
 ('money','Video','Money, sales & business','Pricing, ROI, agencies, "save $X"', f(['money','bank','banking','"stock exchange"','"wall street"','salesman','salesmanship','selling','dollar','business','advertising']),18),
 ('phones','Video','Phones, TV & communication','Notifications, outreach, "your inbox", calls', f(['telephone','telephones','switchboard','"telephone operator"','television','telegraph','"radio broadcasting"','mail','"post office"']),16),
 ('city','Video','Cities, crowds & rush hour','Hustle, scale, "everyone is doing this"', f(['city','cities','traffic','crowd','crowds','skyscraper','skyscrapers','"new york"','"rush hour"','street']),18),
 ('space','Video','Rockets & space','Launch moments, "ship it", lift-off energy', f(['rocket','rockets','launch','apollo','"space shuttle"','satellite','astronaut','moon','mercury','gemini']),18),
 ('explosions','Video','Explosions, crashes & fails','Pattern interrupts, "what happens when you DIY it"', f(['explosion','explosions','crash','crashes','disaster','collapse','wreck','fire','"test"','demolition','hindenburg']),18),
 ('speed','Video','Speed: cars, planes & racing','"10x faster", before/after speed beats', f(['race','racing','"auto race"','jet','airplane','aviation','speed','motorcycle','train','"speed boat"']),16),
 ('people','Video','People, reactions & fun','Reaction cut-ins, humor beats, relatable moments', f(['laugh','laughing','audience','applause','dance','dancing','beauty','contest','humor','oddities','stunt']),18),
 ('home','Video','Home, kitchen & everyday life','Lifestyle, "get your evenings back", family time', f(['kitchen','cooking','housewife','home','homemaking','family','dinner','leisure','vacation']),16),
 ('school','Video','School, learning & how-tos','Tutorial reels, "learn this in 60 seconds"', f(['classroom','school','teacher','students','education','"how to"','training','instruction']),16),
 ('nature','Video','Nature, sky & time-lapses','Calm outros, breathing room between beats', f(['"time lapse"','timelapse','ocean','sunset','sky','clouds','waves','beach','forest','flowers','stars','nature']),18),
 ('texture','Video','Textures: smoke, fire, water & light','Overlays, backgrounds, transitions, mood', f(['smoke','flame','flames','fireplace','rain','water','abstract','light','particles','bokeh','fog']),16),
 ('leaders','Video','Film leaders, countdowns & title cards','Retro intros, "3-2-1", "The End" cards', f(['countdown','"film leader"','leader','intermission','"the end"','"coming attractions"','trailer','bumper','"snipe"','"drive-in"']),16),
 ('cartoons','Video','Classic cartoons & animation','Mascot-style gags, comic punchlines', 'collection:classic_cartoons OR (collection:prelinger AND subject:(animation OR cartoon OR cartoons))',18),
]
AUD=[
 ('sfx','Audio','Sound effects (CC0)','Whooshes, clicks, dings, ambience for edits','collection:folksoundomy_effects OR identifier:Sound_Effects',20),
 ('music_pd','Audio','Classical music (public domain / CC0)','Dramatic or elegant beds, no credit needed','collection:musopen',16),
 ('music_by','Audio','Modern music (CC BY, credit needed)','Upbeat beds, credit the artist in the caption','collection:freemusicarchive AND licenseurl:*licenses/by/*',20),
 ('nasa_audio','Audio','NASA mission audio','"Houston", countdowns, mission control voices','collection:nasaaudiocollection',14),
 ('pd_sfx_more','Audio','More free sound packs','Extra CC0 packs from the community','mediatype:audio AND licenseurl:*zero* AND (title:("sound effects" OR sfx OR foley OR whoosh OR ambience OR ambient))',16),
]
IMG=[
 ('nasa_img','Images','NASA photo archives','Space, Earth-from-orbit, launch stills','collection:nasa AND mediatype:image',12),
 ('vintage_img','Images','Vintage photo archives','Old photos for "back then" beats','collection:flickrcommons',12),
 ('art_img','Images','Museum art & illustration','Paintings, prints, illustrations for collages','collection:brooklynmuseum',12),
 ('books_img','Images','Old catalogs, magazines & manuals','Retro ads, diagrams and type to scan into collages','collection:prelinger_library',12),
]
BLOCK=re.compile(r"hitler|nazi|\bjap|relocation|negro|minstrel|assassinat|war crime|holocaust|lynch|execut|boys beware|nude|naked|concentration|klan|darkie|savage|sex|venereal|drug|marijuana|reefer|suicide|corpse|dead body|atrocit|massacre|genocide|kkk|sambo|injun|coon|camp", re.I)
def search(q, rows, extra=''):
    p={'q':q+extra,'fl[]':['identifier','title','year','date','downloads','licenseurl','collection','runtime','mediatype','description','creator','subject'],'sort[]':'downloads desc','rows':str(rows*3),'output':'json'}
    url='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode(p,doseq=True)
    return json.load(urllib.request.urlopen(url,timeout=60))['response']['docs']
out=[];seen=set()
for cid,grp,name,use,q,rows in CATS+AUD+IMG:
    extra=''
    if grp=='Video': extra=f' AND {VC} AND mediatype:movies AND NOT licenseurl:(*nc* OR *nd*)'
    if grp=='Audio' and cid!='pd_sfx_more': extra=' AND NOT licenseurl:(*nc* OR *nd*)'
    try: docs=search('('+q+')',rows,extra)
    except Exception as e: print('ERR',cid,e); docs=[]
    n=0
    for d in docs:
        i=d['identifier']; t=d.get('title') or i
        if isinstance(t,list): t=t[0]
        desc=d.get('description') or ''
        if isinstance(desc,list): desc=' '.join(desc)
        desc=re.sub(r'<[^>]+>',' ',html.unescape(desc)); desc=re.sub(r'\s+',' ',desc).strip()
        if i in seen or BLOCK.search(t+' '+desc[:400]): continue
        cols=d.get('collection'); cols=cols if isinstance(cols,list) else [cols]
        if any(c in ('feature_films','SciFi_Horror') for c in cols) and i in ('SciFi_Horror',): continue
        # skip collection-level items for video
        if grp=='Video' and d.get('mediatype')=='collection': continue
        seen.add(i); n+=1
        out.append(dict(id=i,cat=cid,group=grp,title=t.strip(),year=str(d.get('year') or (d.get('date') or '')[:4]),dl=d.get('downloads',0),lic=d.get('licenseurl') or '',cols=cols,runtime=d.get('runtime') or '',mt=d.get('mediatype'),desc=desc[:600],creator=(d.get('creator') if not isinstance(d.get('creator'),list) else d['creator'][0]) or ''))
        if n>=rows: break
    print(cid,n)
meta=[dict(id=c[0],group=c[1],name=c[2],use=c[3]) for c in CATS+AUD+IMG]
json.dump({'cats':meta,'items':out},open('raw.json','w'),indent=1)
print(len(out))
