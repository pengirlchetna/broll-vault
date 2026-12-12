import re,json,time,html,subprocess,sys
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"
def get(u):
    for t in range(4):
        r=subprocess.run(['curl','-s','-L','-A',UA,'-w','\n%{http_code}',u],capture_output=True,text=True)
        body,_,code=r.stdout.rpartition('\n')
        if code=='200': return body
        time.sleep(4+t*4)
    print('FAIL',code,u,file=sys.stderr); return ''
V={ # shelf: [url paths]
 'code':['discover/coding','discover/programming','discover/code'],
 'laptop':['discover/typing-on-laptop','discover/working-on-laptop','discover/home-office'],
 'phone':['discover/smartphone','discover/scrolling-phone','discover/texting'],
 'ai':['discover/artificial-intelligence','discover/robot','discover/hologram','discover/futuristic'],
 'data':['discover/data','discover/network','discover/digital','discover/server'],
 'abstract':['discover/abstract-technology','discover/particles','discover/gradient'],
 'stress':['discover/stressed','discover/frustrated','discover/tired-at-work'],
 'win':['discover/celebrating','discover/excited','discover/surprised'],
 'team':['discover/business-meeting','discover/video-call','discover/startup'],
 'growth':['discover/stock-market','discover/money','discover/online-shopping'],
 'glitch':['discover/glitch','discover/transition','discover/light-leak'],
 'green':['discover/green-screen'],
 'city':['discover/city-night','discover/timelapse-city'],
}
vids={}
for shelf,paths in V.items():
    for p in paths:
        for page in (1,2):
            s=get(f'https://mixkit.co/free-stock-video/{p}/'+('' if page==1 else f'?page={page}')); time.sleep(1.5)
            cards=re.findall(r'data-algolia-analytics-object-id="video-(\d+)"(.*?)</a>',s,re.S)
            for vid,blk in cards:
                t=re.search(r'alt="([^"]*)"',blk); h=re.search(r'href="(/free-stock-video/[^"]+)"',blk)
                w=re.search(r'width="(\d+)" height="(\d+)"',blk)
                if vid in vids: vids[vid]['tags'].add(p.split('/')[-1]); continue
                vids[vid]=dict(i=vid,shelf=shelf,t=html.unescape(t.group(1)).rstrip('.') if t else '',page='https://mixkit.co'+h.group(1) if h else '',w=int(w.group(1)) if w else 0,h=int(w.group(2)) if w else 0,tags={p.split('/')[-1]})
            print(shelf,p,page,len(cards),len(vids),file=sys.stderr)
            if len(cards)<20: break
for v in vids.values(): v['tags']=sorted(v['tags'])
json.dump(list(vids.values()),open('mk_videos.json','w'))
A={'sfx':{'click':'free-sound-effects/click','whoosh':'free-sound-effects/whoosh','swoosh':'free-sound-effects/swoosh','typing':'free-sound-effects/typing','keyboard':'free-sound-effects/keyboard','notification':'free-sound-effects/notification','interface':'free-sound-effects/interface','glitch':'free-sound-effects/glitch','pop':'free-sound-effects/pop','win':'free-sound-effects/win','error':'free-sound-effects/error','transition':'free-sound-effects/transition','camera':'free-sound-effects/camera','bell':'free-sound-effects/bell','cash':'free-sound-effects/cash-register'},
   'music':{'tech':'free-stock-music/tag/technology','electronic':'free-stock-music/tag/electronic','corporate':'free-stock-music/tag/corporate','lofi':'free-stock-music/tag/lofi','upbeat':'free-stock-music/mood/upbeat','hip-hop':'free-stock-music/tag/hip-hop','chill':'free-stock-music/mood/chill','ambient':'free-stock-music/tag/ambient'}}
auds={}
for kind,d in A.items():
    for tag,p in d.items():
        s=get('https://mixkit.co/'+p+'/'); time.sleep(1.5)
        for blk in s.split('class="item-grid-card item-grid-card--show-meta"')[1:]:
            m=re.search(r'preview-url-value="([^"]+)"',blk); iid=re.search(r'item-id-value="(\d+)"',blk)
            t=re.search(r'item-grid-card__title">\s*(.*?)\s*</h2>',blk,re.S); du=re.search(r'meta-time"[^>]*>\s*([\d:]+)',blk)
            ar=re.search(r'item-grid-card__artist[^>]*>\s*(?:<[^>]+>\s*)*([^<]+)',blk)
            if not (m and iid): continue
            k=kind+iid.group(1)
            if k in auds: continue
            auds[k]=dict(i=iid.group(1),kind=kind,tag=tag,t=html.unescape(re.sub('<[^>]+>','',t.group(1))).strip() if t else '',prev=m.group(1),dur=du.group(1) if du else '',by=ar.group(1).strip() if ar else '')
        print(kind,tag,len(auds),file=sys.stderr)
json.dump(list(auds.values()),open('mk_audio.json','w'))
