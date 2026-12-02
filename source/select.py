import json,re
P=json.load(open('pool.json'))
T=lambda x:(x['title'] if isinstance(x.get('title'),str) else (x.get('title') or [x['identifier']])[0])
BAD=re.compile(r"iwo jima|troop|nazi|hitler|bomb|relocation|riot|unrest|demonstra|execution|mussolini|pearl harbor|chain gang|blood|dead|death|cemet|graveyard|co2|theft|kennedy|president|roosevelt|cold war|cuba|korea|laos|rap brown|japanese|missile|depth charge|frogmen|marine|tank|navy|storming|landing craft|armored|beachead|p2v|s2f|carrier|war\b|wwii|battle|luftwaffe|czar|grant montage|lee montage|henry viii|einstein|lindberg|earhart|nosferatu|zombie|vampire|phantom|leech|harvest of death|disrob|sexist|rectal|ghetto|infected|soviet|berlin|algiers|evicted|dmca|cotton bales|cotton cultivation|annie oakley|buffalo dance|cowboy shoots|shoots the bad|gambling|bucking|calf branding|longhorn|cherokee|ruined|dust bowl|weary|fire set|lunatic|alien|eye\" am|cg blood|surgery|lasik|election|eisenhower|map of korea|bill c-61|dead bird|church|cripple creek|barroom|brawl|chase|pamplona|bulls|parade|tiger|sideshow|hidden|mediocre|boring|footage makes|text flyby|voting|torn flag|flag", re.I)
LIC_OK=lambda l: (not l) or ('publicdomain' in l) or ('/by/' in l and 'by-' not in l)
RULES=[
 ('glitch',r"static|glitch|test pattern|crt|bad tv|analog|digital chaos|cartridge|8-bit|retro wave|retro square|tv screen|tv tube|plaidical|digital camo|snow\) on"),
 ('film',r"countdown|leader|film burn|light leak|projector|film strip|film rewind|bokeh|news intro|sfx_film|title backdrop|theater panels"),
 ('disaster',r"explosion|crash|plunge|collapse|hindenburg|tacoma|lava|eruption|demolition|fire shoots|accident|careens|big fire|ash fall|meteor|lightning strike|storm rolls|tornado|ambulance"),
 ('tech',r"computer|hard drive|circuit|ethernet|keyboard|typewriter|cassette|record player|vinyl|record background|cd dvd|light bulb|meter|spedometer|speed limit|volume|satellite dish|radar|electric fan|camera servo|\btv\b|rca|phone|radio|teletype|waveform|scanning robot|refrigerator|kodak|crystal ball|cells|germs|8mm|seatbelt|power lines|window blinds"),
 ('texture',r"smoke|fire|flame|match strike|candle|fireworks|sparkler|bubble|kaleidoscope|plasma|abstract|chroma key|backdrop|snow falling|raindrop|food colou|coffee beans|droplets|rorschach|3d background|swamp gas|thermal|time travel|starfield|starship|floating eye|airlock|gold pour|beer pour|coffee cup|crayons|clothes pin|cookies"),
 ('space',r"chimp into space|satellite|rocket|x-15|space"),
 ('speed',r"train|locomotive|express|jet|plane|airplane|helicopter|zeppelin|graf|corvair|automobile|auto\b|antique auto|steam boat|ship|tri-motor|crop dust|freeway|driving|road trip|car window|morning drive|horseless|freight|trolley|cable car|chutes|barrel|roller coaster"),
 ('city',r"traffic|city|street|crowd|nyc|new york|subway|tube|skyline|coney island|rush hour|stockholm|uppsala|stadium|small town|walmart|katarinahissen|calgary|london|hallway|grandstand|aerial|bunker hill|san francisco|golden gate|bay bridge|nightclub|supermarket|store|shops|drug"),
 ('retro',r"going to work|lunch pail|business men|top hats|fashion|office|mail|postman|blacksmith|steel mill|welding|grist|lumber|home crafts|harvest|plow|mowing|commercial|special delivery|frustration|exercise|how to say good night|teenage fun|asking for a date|ford|mower|construction|semiconductor|meat handling|stock exchange|entertainment|people|laundry|kissing|kiss|sneeze|gag photos|bathing|talkative cat|sneaky cat|mother swings|little girl|dog show|men with"),
 ('sky',r"cloud|time ?lapse|sunrise|sunset|sunup|sun\b|moon|star|sky|fog|mist|overcast|rainbow|sunburst|daybreak|afterglow|cumulus|eclipse|storm|thunder|weather|front"),
 ('nature',r"wave|beach|creek|falls|waterfall|river|rain|leaf|leaves|flower|bloom|blossom|bird|seagull|swan|duck|crow|blackbird|bee|deer|doe|fawn|squirrel|chipmunk|spider|slug|turtle|alligator|fish|horse|cow|pony|cat|dog|rabbit|turkey|mockingbird|sparrow|hummingbird|dandelion|reeds|cattail|tree|forest|snow|icicle|winter|ocean|lake|dock|seashore|zoo|animals|lily|lilies|clover|clematis|myrtle|redbud|yucca|magnolia|banana|pumpkin|jack-o|mountain|valley|barn|hiking|dew|stream|ice|garden|autumn|fall\b|birch|log|swamp|harvestman|daddy|edge of water|dewdrop|skipping stone|shore|sundial|reflection|filtered|sunlight|sunshine|pathway|trail|halloween|spooky trees"),
]
def cls(t):
    for c,r in RULES:
        if re.search(r,t,re.I): return c
    return None
items=[];seen=set()
def add(x,cat,src,note=''):
    i=x['identifier']
    if i in seen: return
    seen.add(i); lic=x.get('licenseurl') or ''
    items.append(dict(id=i,title=T(x).strip(),cat=cat,src=src,lic=lic,dl=x.get('downloads',0),year=str(x.get('year') or '')[:4],note=note))
bulk=[x for x in P['stock'] if T(x).startswith('Publicvideos')]
for x in P['stock']:
    t=T(x)
    if t.startswith('Publicvideos') or BAD.search(t): continue
    if not LIC_OK(x.get('licenseurl') or ''): continue
    if not x.get('licenseurl'): continue  # unknown license in stock_footage: skip
    c=cls(t)
    if c: add(x,c,'stock')
for x in bulk[:24]: add(x,'bulk','stock')
for x in P['vista']:
    t=T(x)
    if BAD.search(t): continue
    add(x,'vista','prelinger')
json.dump(items,open('sel1.json','w'),indent=0)
from collections import Counter
print(Counter(i['cat'] for i in items), len(items))
def base(t):
    t=re.sub(r'\(.*?\)','',t); t=re.sub(r'stock footage\s*-?\s*','',t,flags=re.I)
    t=re.sub(r'[\d\-_/\.]+$','',t.strip()); t=re.sub(r'\s+\d+$','',t.strip())
    t=re.sub(r'(clip|part|series|release|roll|version)\s*\w*$','',t.strip(),flags=re.I)
    return t.strip().lower()
CAP=dict(nature=48,sky=40,texture=48,vista=40,tech=40,disaster=30,city=36,film=30,retro=36,speed=30,glitch=24,bulk=12,space=10)
out=[];bs=set();cnt=Counter()
for it in sorted(items,key=lambda z:-z['dl']):
    b=(it['cat'],base(it['title']))
    if b in bs or cnt[it['cat']]>=CAP[it['cat']]: continue
    bs.add(b);cnt[it['cat']]+=1;out.append(it)
json.dump(out,open('sel2.json','w'),indent=0)
print(cnt,len(out))
for c in CAP:
    print('\n##',c,': '+' ; '.join(i['title'][:40]+('*' if '/by/' in i['lic'] else '') for i in out if i['cat']==c))
