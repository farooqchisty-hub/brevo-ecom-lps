import json, subprocess, sys, re, urllib.request, concurrent.futures as cf
import concepts
from PIL import Image
ids = sys.argv[1:]
def run(a):
    i=a['id']; req=f'raw/{i}.req.json'
    json.dump({"model":"gpt-image-2","prompt":concepts.prompt(a),"size":"1:1","resolution":"2k"},open(req,'w'))
    out=subprocess.run(['treg','call','reapi.image-gen.gpt-image-2','--file',req,'--await','--timeout','900'],capture_output=True,text=True)
    m=re.search(r'https://\S+?\.png',out.stdout+out.stderr)
    if not m: return i,'FAIL '+(out.stdout+out.stderr)[-300:]
    r=urllib.request.Request(m.group(0),headers={'User-Agent':'curl/8'})
    open(f'raw/{i}.png','wb').write(urllib.request.urlopen(r).read())
    Image.open(f'raw/{i}.png').convert('RGB').resize((1024,1024)).save(f'raw/{i}.prev.jpg',quality=80)
    return i,'ok'
todo=[a for a in concepts.ADS if a['id'] in ids] if ids else [a for a in concepts.ADS if a['id']!='a1']
with cf.ThreadPoolExecutor(5) as ex:
    for r in ex.map(run,todo): print(*r)
