import json,re,os,shutil,collections
d=json.load(open('enriched.json'))
DROP=re.compile(r'Hindenburg Disaster|Hindenburg Explodes|Hindenburg - End|Passengers Disembarking|Radar Secrets|Big Da-Dit-Da|Air Force Gets|Loyola Students Compete',re.I)
out=[]
os.makedirs('t',exist_ok=True)
for x in d:
    if DROP.search(x['title']): continue
    if re.search(r'Hindenburg Over|Graf Zeppelin',x['title']): x['cat']='speed'
    lic=x['lic']; col=(x['cols'] or [''])[0]
    L=lic.lower()
    if '/by/' in L: tier='credit'
    elif 'publicdomain' in L or 'zero' in L: tier='free'
    elif col in('nasa','nasaaudiocollection','jsc-pao-video-collection','nasa-apollo-multimedia-gallery','chandraspacetelescopecollection','amesresearchcentervideolibrary','prelinger','musopen','flickrcommons'): tier='free'
    else: tier='check'
    if col in ('classic_cartoons','brooklynmuseum','prelinger_library') or x['cat']=='cartoons': tier='check' if tier!='credit' else tier
    if col=='freemusicarchive' and tier=='free': tier='check'
    why={'nasa':'NASA, US government work','prelinger':'Prelinger Archives','flickrcommons':'No known copyright restrictions','musopen':'Musopen recording'}
    if tier=='free':
        basis='Public domain' if 'zero' not in L else 'CC0'
        if 'mark' in L: basis='Public domain mark'
        if col.startswith('nasa') or col in('jsc-pao-video-collection','chandraspacetelescopecollection','amesresearchcentervideolibrary'): basis='Public domain (NASA)'
        elif col=='flickrcommons': basis='No known copyright restrictions'
        elif col=='musopen': basis=basis if lic else 'Public domain (Musopen)'
        elif col=='prelinger' and not lic: basis='Public domain (Prelinger)'
    elif tier=='credit':
        v=re.search(r'/by/([\d.]+)',L).group(1); basis='CC BY '+v
    else:
        basis={'classic_cartoons':'Marked public domain; characters may be trademarks','brooklynmuseum':'Check the rights line on the museum page','prelinger_library':'Old scan; check the publication year'}.get(col,'Check the licence on the item page')
    cr=x['creator']
    if tier=='credit':
        if 'MacLeod' in cr or x['id'] in('Incompetech','KevinMacLeod_2019-04_Discography') or 'Sampler-96' in x['id'] or x['id']=='Oddities-17185':
            credit='"[track title]" Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, creativecommons.org/licenses/by/4.0/'
        else:
            credit='"%s"%s, via Internet Archive (archive.org/details/%s), %s'%(x['title'],(' by '+cr) if cr else '',x['id'],basis)
    else: credit=''
    fn='t/%s.jpg'%re.sub(r'[^\w.-]','_',x['id'])
    shutil.copy('thumbs/%s.jpg'%re.sub(r'[^\w.-]','_',x['id']),fn)
    desc=x['desc']
    if len(desc)>=200: desc=desc[:desc.rfind(' ',0,180)]+'…'
    out.append(dict(i=x['id'],c=x['cat'],t=x['title'][:110],y=x['year'] if x['year'].isdigit() else '',r=x['runtime'][:8],l=tier,b=basis,cr=credit,d=desc,mb=x['bestMB'],f=x['best'],lt=x['light'],lmb=x['lightMB'],n=x['nfiles'],mt=x['mt'],th=fn,col=col))
print(collections.Counter(o['l'] for o in out),len(out))
print(collections.Counter(o['c'] for o in out))
json.dump(out,open('items.json','w'))
