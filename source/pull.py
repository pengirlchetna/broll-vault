import json,urllib.parse,urllib.request
def allq(q,n):
    p={'q':q,'fl[]':['identifier','title','year','date','downloads','licenseurl','collection','runtime','description','subject'],'sort[]':'downloads desc','rows':str(n),'output':'json'}
    return json.load(urllib.request.urlopen('https://archive.org/advancedsearch.php?'+urllib.parse.urlencode(p,doseq=True),timeout=120))['response']['docs']
d={}
d['stock']=allq('collection:stock_footage AND mediatype:movies',2100)
d['vista']=allq('collection:prelinger AND title:("stock shots" OR "stock footage")',80)
d['news']=allq('collection:universal_newsreels',700)
d['nasa']=allq('collection:nasa AND mediatype:movies',400)
json.dump(d,open('pool.json','w'))
print({k:len(v) for k,v in d.items()})
