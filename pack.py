import json,pathlib
def read(n):return pathlib.Path(n).read_text(encoding='utf-8-sig')
db={}
for l in read('history.txt').splitlines():
 k,name,life,url,h,t=l.split('|')
 db[k]=dict(name=name,life=life,url=url,history=h.split('/'),notes=dict(p.split(' ',1) for p in t.split('/')))
maps=json.loads(read('maps.js').split('MAPS=')[1][:-1])
assert {(y,k) for y,f in maps.items() for k in f}=={(y,k) for k,d in db.items() for y in d['notes']}
pathlib.Path('天竺图志.html').write_text(read('template.html').replace('/*DATA*/',read('maps.js')+'const DB='+json.dumps(db,ensure_ascii=False)+';'),encoding='utf8')
# Keep the public GitHub Pages entry identical to the standalone release.
site = pathlib.Path('docs')
site.mkdir(exist_ok=True)
(site / 'index.html').write_bytes(pathlib.Path('天竺图志.html').read_bytes())
