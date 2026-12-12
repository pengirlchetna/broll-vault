import json,re
P=json.load(open('pool.json')); R=json.load(open('raw.json'))['items']; S=json.load(open('sel2.json'))
T=lambda x:(x['title'] if isinstance(x.get('title'),str) else (x.get('title') or [x['identifier']])[0])
items={}
def put(i,cat,note='',check=''):
    if i in items: items[i].update(cat=cat); 
    else: items[i]=dict(id=i,cat=cat,note=note,check=check)
    if note: items[i]['note']=note
    if check: items[i]['check']=check
CATMAP=dict(tech='tech',retro='people',disaster='chaos',texture='overlay',film='film',glitch='glitch',sky='sky',nature='nature',city='city',speed='speed',space='space',vista='reels',bulk='bulk')
SKIP=re.compile(r"Fall Of Paris|Roy Rogers|Ambulance|Folding Up|Overcast Moving|Daddy|Crystal Ball|Sneakers on Power|Seatbelt|Germs|Cells|Window Blinds|\[Misc|Misc\. Stock|Untitled|Home Movie or|Hardcastle|County Fair|Adirondack|Clothes Pin|Industrial Smoke|Industry Smoke|For the Dogs|Floating Eye|Watching The Sky",re.I)
for s in S:
    t=s['title']
    if SKIP.search(t): continue
    c=CATMAP[s['cat']]
    if re.search(r'Little Girl|Mother Swings',t): c='people'
    if re.search(r'Rush Hour',t): c='city'
    if re.search(r'Harvest Moon|Negative Space|Storm Rolls',t): c='sky'
    if re.search(r'Waves Crashing',t): c='nature'
    if re.search(r'Horse Drawn Fire',t): c='speed'
    if re.search(r'Welding|Steel Mill|Blacksmith|Going To Work|Lunch Pail|Business Men|Postman|Special Delivery|Construction|Lumbering|Grist|Office Comm|Stock Exchange|Semiconductor|Typewriter|Typing',t): c='work'
    if re.search(r'Sunsets and Sunrises|Sunrises and Sunsets',t): c='sky'
    put(s['id'],c)
full=lambda p:[r['id'] for r in R if r['id'].startswith(p)][0]
H={
'work':['OfficeEt1950','IWanttoB1941','OfficeCo1952','new_girl_in_the_office_1','new_girl_in_the_office_2'],
'tech':['OnGuard1956','200371_Information_Machine','sharp_calculator','sharp_calculator_2','0317_Electronic_Computers_Impr','Philosophy_of_Computing','0808_Computer_Calculator_for_M','0766_Data_Processing_Division_','HowtoUse1927','Townandt1950','Televisi1961','Radioand1940','scanning_robot'],
'future':['Designfo1956','world_of_tomorrow_1','world_of_tomorrow_2','tomorrow_television','Frontier1937','Century21964','JustImag1947','Chickeno1948','OutofThi1954','Tomorrow1941_2'],
'ads':['ClassicT1948','ClassicT1948_2','ClassicT1948_3','ClassicT1948_4','ClassicT1948_5','Televisi1960','Cheerios1960','1955Chev1955','Wonderfu1960','InMyMerr1932','Corvairi1960','TouchofM1961','Breakfas1939','RelaxedW1957','MakeMine1948','ItsEvery1954','TimeSave1936','American1958','GoingPla1948','612Magic1958'],
'people':['DateWith1950','HowtoBeW1949','HowtoGoP1954','TexasFar1952','ForHealt1941','Usingthe1947','MollyGro1953'],
'city':['TripDown1905','CityTheP1939','DetroitC1965','ConeyIsl1940','BerlinSymphonyofaGreatCity','Miracleo1955','ToNewHor1940'],
'chaos':['hindenberg_explodes','berkeley_fire'],
'speed':['CC_1914_02_07_KidsAutoRaceAtVe','OurWorldWindTunnelsInAction'],
'cartoons':['superman_the_mechanical_monste','superman_electric_earthquake','the_cobweb_hotel','FLIP_FROG-FIDDLESTICKS','bb_minnie_the_moocher','popeye_i_dont_scare','isforAto1953','DuckandC1951','CaseofSp1940','the_big_bad_wolf'],
'film':['Countdow1960'],
'sfx':['Sound_Effects','24-piano-keys','WilliamDyerSoundEffectsLibrary','various-sound-effects','bbt_sfx','valentinosoundeffectslibrary','book-sound-effects','auldhame-general-sounds','office-sound-effects','whale-songs-whale-sound-effect','bird-sound-effects-ringtones'],
'music':['musopen-chopin','musopen-lossless-dvd','musopen-brahms-symphony-premix','musopen-beethoven-coriolan-ove','musopen-mozart-marriage-of-fig','musopen-beethoven-egmont-overt','musopen-mozart-magic-flute-ove','musopen-tchaikovsky-symphony-p','musopen-grieg-peer-gynt-compre','musopen-beethoven-symphony-no-','musopen-mozart-symphony-no-40-','musopen-smetana-vltava-compres','musopen-borodin-in-the-steppes','musopen-suk-meditation-compres','musopen-beethoven-string-quart','CalmPills'],
'voice':['apolloaudiocollection','spaceshuttleaudiocollection','spacestationaudiocollection','geminiaudiocollection','audiohighlightreels','mercuryaudiocollection','apollosoyuztestprogram','Apollo11Audio','Apollo13Audio','Apollo17'],
'images':['MSFC-6900937','GPN-2000-001115','SPD-SLRSY-1867','SPD-SLRSY-2823','SPITZ-sig07-012','GPN-2002-000188','theu.s.nationalarchivesflickr','georgeeastmanhouseflickr','nationallibrarynzflickr','smithsonianinstitutionflickr','gettyresearchinstituteflickr','thelibraryofcongressflickr','nationalgalleriesofscotlandfli','statelibraryofqueenslandaustra','bergenpubliclibraryflickr','aerodigest','misslesandrockets','principlesofscie00taylrich','birdbookillustra00reedrich','encyclopediabrit26ed11arch','southerncookbook00lustrich','brooklynmuseum-o610-the-peacea','brooklynmuseum-o4368-the-great','brooklynmuseum-o2791-chicago-w','brooklynmuseum-o17617-mustard-','brooklynmuseum-o4315-oniwakama','brooklynmuseum-o50058-anatomy-'],
}
for c,l in H.items():
    for p in l:
        try: i=full(p)
        except IndexError: i=p
        put(i,c)
for i in ['FilmLeader','smpte_univ-lead_Sj4aGt5lxOA9_Lza','TrippyFilmLeader']: put(i,'film')
for i in ['Incompetech','KevinMacLeod_2019-04_Discography','Classical_Sampler-9615','Jazz_Sampler-9619','Funk_Sampler-9613','Blues_Sampler-9614','Global_Sampler-9620','Contemporary_Sampler-9616','Oddities-17185','Slam_Funk-7603','Directionless_EP-8295','Disco_High-7879']: put(i,'music')
# NASA video picks by title
NT=r"^APOLLO 11 16MM ONBOARD|NASA Ultra High Definition|ISS Video Resource Earth Views|Earth_in_4K|Europe-from-Space|Ocean Moon Glint|First-8K|NASA Time Lapse Videos|Time-Lapse Astronaut Photography|High Definition Views of Earth|SR-71A|Supernova Explosion|Ares 1-X Test Rocket|STS-118 Launch|Space Shuttle Launch and Landing|Firing the Space Shuttle Main|Discovery Lights Up|Mercury, Gemini, Apollo HD Resource|APOLLO 16 MM LAUNCH VIEWS|Animation: To the Moon|Crab Nebula|Curiosity Rover Animation|Rice Stadium|Space X DM-1|Astronaut-Candidate-Training|Orion Spacecraft - Media B-Roll|Discovery Flyaround|Tour the International Space|Apollo 11 Highlights|Kepler Discovers|NASA Earth Views|Top-17-Earth|ISS Video Resource Life On Station|Action Camera Videos|Apollo 13 Highlights|Apollo 17 Highlights|One Year Crew Resource"
seen=set()
for x in P['nasa']:
    t=T(x); m=re.search(NT,t)
    if m and m.group(0) not in seen:
        seen.add(m.group(0)); put(x['identifier'],'voice' if 'Rice' in t else 'space', note='JFK "We choose to go to the Moon" speech' if 'Rice' in t else '')
NW=r"First_US_Satellite|Farmer_Plays_Tune|Space_Movie|_Fashions|New_Moon|Space_Triumph|New_York_Worlds_Fair|Chimp_into_space|Attack_By_Mars|Automobile_for_Cross|Space_Monkeys|Atlas_In_Orbit|X-15_Aloft|Moon_Is_Born|Space_Race|Expo_67|Monster_Flying_Wing|New_Airliner|Giant_Dirigible|Brussels_Worlds_Fair|Christmas_Brings_Joy|Olympics_End|Aloha_Hawaii|Stratosphere_Balloon|Radar_Secrets|Navys_Biggest_Airplane|Cosmonaut|Space_Progress|Space_Tour|Biggest_Bomber|Seattle|New_York_City|Satchmo_Swings|Air_Force_Gets_A_New_Theme|Big_Da-Dit-Da|Loyola_Students"
seen=set()
for x in P['news']:
    m=re.search(NW,x['identifier'])
    if m and m.group(0) not in seen and not re.search('Biggest_Bomber',x['identifier']):
        seen.add(m.group(0)); put(x['identifier'],'news')
json.dump(list(items.values()),open('picks.json','w'))
from collections import Counter; print(Counter(v['cat'] for v in items.values()),len(items))
