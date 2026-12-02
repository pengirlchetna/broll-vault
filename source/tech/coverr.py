import re,json,time,subprocess,sys
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"
T={'code':['coding','programming','computer'],'laptop':['laptop','typing','home-office','working'],'phone':['smartphone','iphone','phone','social-media'],
'ai':['artificial-intelligence','robot','futuristic','virtual-reality'],'data':['data','digital','server','network'],'abstract':['abstract','particles'],
'stress':['stress','frustration','tired'],'win':['celebration','success','happy'],'team':['meeting','office','startup','teamwork','video-call'],
'growth':['finance','money','shopping','ecommerce'],'city':['city-night','timelapse'],'green':['green-screen']}
out={}
for shelf,terms in T.items():
    for term in terms:
        r=subprocess.run(['curl','-s','-L','-A',UA,f'https://coverr.co/stock-video-footage/{term}'],capture_output=True,text=True); time.sleep(2)
        m=re.search(r'<script id="ng-state" type="application/json">(.*?)</script>',r.stdout,re.S)
        if not m: print('miss',term,file=sys.stderr); continue
        d=json.loads(m.group(1)); hits=(d.get('videoTermPage_coverr_videos') or {}).get('hits',[])
        n=0
        for x in hits:
            if x.get('isPremium'): continue
            k=x['id']
            if k in out: out[k]['tags'].append(term); continue
            u=x.get('urls',{}); n+=1
            out[k]=dict(i=k,shelf=shelf,t=x.get('title','').strip().rstrip('.'),d=(x.get('description') or '').strip(),vert=bool(x.get('isVertical')),ai=bool(x.get('isAiGenerated')),dur=float(x.get('duration') or 0),hmax=x.get('maxHeight'),mp4=u.get('mp4Download') or u.get('mp4'),prev=u.get('mp4Preview'),thumb=x.get('thumbnail'),slug=x.get('slug'),dl=x.get('downloads',0),tags=[term])
        print(shelf,term,len(hits),n,len(out),file=sys.stderr)
json.dump(list(out.values()),open('cv_videos.json','w'))
