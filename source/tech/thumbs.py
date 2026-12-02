import json,os,sys,subprocess,concurrent.futures as cf
from PIL import Image
src=sys.argv[1]; jobs=json.load(open(src))
os.makedirs('raw',exist_ok=True)
def one(j):
    out=j['out']
    if os.path.exists(out): return 1
    raw='raw/'+os.path.basename(out)
    subprocess.run(['curl','-s','-L','-A','Mozilla/5.0','-o',raw,'--max-time','40',j['url']])
    try:
        im=Image.open(raw).convert('RGB'); im.thumbnail((400,400)); im.save(out,'JPEG',quality=72,optimize=True); return 1
    except Exception as e: return 0
with cf.ThreadPoolExecutor(8) as ex: r=list(ex.map(one,jobs))
print(sum(r),'of',len(r))
