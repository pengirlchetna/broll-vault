import json,re,urllib.request,urllib.parse,concurrent.futures as cf,os,html
picks=json.load(open('picks.json'))
def get(u,t=40):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'broll-vault/1.0'}),timeout=t).read()
VID=('MPEG4','h.264','h.264 HD','h.264 IA','QuickTime','MPEG2','Matroska','Ogg Video','Cinepack','512Kb MPEG4','Animated GIF')
def first(v): return v[0] if isinstance(v,list) else v
def one(p):
    i=p['id']
    try: m=json.loads(get('https://archive.org/metadata/'+urllib.parse.quote(i)))
    except Exception as e: return None
    md=m.get('metadata');
    if not md: return None
    fs=m.get('files',[])
    mt=first(md.get('mediatype'))
    def sz(f): 
        try: return int(f.get('size',0))
        except: return 0
    if mt=='movies':
        v=[f for f in fs if f.get('format') in VID or re.search(r'\.(mp4|mov|mpe?g|mkv|avi|ogv|webm)$',f['name'],re.I)]
        v=[f for f in v if not f['name'].endswith('.gif')]
        best=max(v,key=sz) if v else None
        mp4=[f for f in v if f['name'].lower().endswith('.mp4')]
        light=min(mp4,key=sz) if mp4 else None
        nfiles=len([f for f in v if f.get('source')=='original'])
    elif mt=='audio':
        v=[f for f in fs if re.search(r'\.(mp3|wav|flac|ogg|aif+)$',f['name'],re.I)]
        best=None; light=None; nfiles=len([f for f in v if f['name'].lower().endswith('.mp3')]) or len(v)
    else:
        v=[f for f in fs if re.search(r'\.(jpe?g|png|tiff?)$',f['name'],re.I) and 'thumb' not in f['name'].lower()]
        best=max(v,key=sz) if v else None; light=None; nfiles=len(v)
    rt=first(md.get('runtime')) or ''
    if not rt and best and best.get('length'):
        try:
            s=float(best['length']); rt='%d:%02d'%(s//60,s%60)
        except: pass
    d=first(md.get('description')) or ''
    d=html.unescape(re.sub(r'<[^>]+>',' ',str(d))); d=re.sub(r'\s+',' ',d).strip()
    o=dict(p, title=str(first(md.get('title')) or i).strip(), creator=str(first(md.get('creator')) or '').strip(),
      lic=str(first(md.get('licenseurl')) or ''), year=str(first(md.get('year')) or first(md.get('date')) or '')[:4],
      desc=d[:220], runtime=str(rt), mt=mt, cols=[c for c in (md.get('collection') if isinstance(md.get('collection'),list) else [md.get('collection')]) if c][:3],
      best=(best['name'] if best else ''), bestMB=round(sz(best)/1e6,1) if best else 0,
      light=(light['name'] if light and light is not best else ''), lightMB=round(sz(light)/1e6,1) if light and light is not best else 0,
      nfiles=nfiles, dl=m.get('item_size',0) and 0)
    try:
        b=get('https://archive.org/services/img/'+urllib.parse.quote(i),30)
        open('thumbs/%s.jpg'%re.sub(r'[^\w.-]','_',i),'wb').write(b); o['thumb']=1
    except Exception: o['thumb']=0
    return o
with cf.ThreadPoolExecutor(16) as ex: out=[r for r in ex.map(one,picks) if r]
json.dump(out,open('enriched.json','w'))
print(len(out),'of',len(picks), 'thumbs',sum(o['thumb'] for o in out))
