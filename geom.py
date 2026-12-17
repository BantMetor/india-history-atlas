from shapely.geometry import shape,box
from fetch import *
def read(y):
 try:fs=json.load(open('data/'+y+'.json',encoding='utf8'))['features']
 except:return
 for f in fs:
  if not f['geometry']:continue
  g=shape(f['geometry'])
  if g.intersects(box(20,-20,140,68)):yield f['properties'].get('NAME'),g.buffer(0).intersection(box(20,-20,140,68))
if __name__=='__main__':
 for y in years:
  print(y,' '.join(f'{n}({g.centroid.x:.0f},{g.centroid.y:.0f})' for n,g in read(y) if g.area>1 and 66<g.centroid.x<94 and 6<g.centroid.y<35))

