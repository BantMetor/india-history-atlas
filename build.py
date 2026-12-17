from geom import *
from shapely.ops import unary_union
from shapely.geometry import Polygon
from shapely import maximum_inscribed_circle
def path(g):
 def ring(r):return "M"+" ".join(f'{(x-80)*19+430:.1f},{(38-y)*21:.1f}' for x,y,*_ in r.coords)+"Z"
 if g.is_empty:return ''
 if g.geom_type=='Polygon':return ring(g.exterior)+''.join(map(ring,g.interiors)) if g.area>.015 else ''
 return ''.join(map(path,getattr(g,'geoms',[])))
def poly(s):return Polygon([list(map(float,i.split(',')))for i in s.split()]).buffer(0)
modern=dict(read('2010'))
land=unary_union(list(modern.values())).buffer(.01).simplify(.025)
scope=unary_union([modern[k] for k in ('India','Pakistan','Bangladesh')]).buffer(.02)
maps={}
def frame(y,src,items):
 fs=list(read(str(src)));data={};used=Polygon()
 for k,n in items.items():
  if isinstance(n,str):n=[n]
  if isinstance(n,list):
   g=unary_union([g for i,(m,g) in enumerate(fs) if m in n or i in n])
  else:g=n
  g=g.intersection(scope).difference(used).buffer(0).simplify(.026)
  if g.area<.05:print('missing',y,k);continue
  used=used.union(g)
  x,t=maximum_inscribed_circle(g,tolerance=.03).coords[0]
  data[k]=[path(g),round((x-80)*19+430),round((38-t)*21),round(g.area)]
 maps[y]=data
def part(y,name,lo,hi):
 return unary_union([g for n,g in read(str(y)) if n==name and g.intersects(box(60,3,102,40)) and lo<g.intersection(box(60,3,102,40)).centroid.x<hi])
south=poly('70,15 74,14 76,13 79,13.5 83,14 82,7 71,7')
frame(-500,'bc500',dict(mag='Magadha',gan='Gandhāra',ava='Avanti',kos='Kosala',jan=['Kuru','Kasi','Pancala','Vatsa','Malla','Surasena'],iron='Iron Age megalith cultures'))
frame(-300,'bc300',dict(mau='Mauryan Empire',tam='Hindu kingdoms',dec='Hindu kingdoms and republics'))
frame(-250,'bc200',dict(mau=part('bc200','Mauryan Empire',75,82).union(part('bc200',None,82,84)),tam='Iron Age chieftainships'))
frame(-200,'bc200',dict(mau='Mauryan Empire',tam='Iron Age chieftainships',bac='Bactria'))
frame(100,100,dict(sat='Satavahanihara',sak='Saka Kingdom',kal='Kalinga',tam=south))
frame(400,400,dict(gup='Gupta Empire',vak='Satavahanihara',tam=south))
frame(700,700,dict(cha='Chalukyas',kan='Kanauj',mai='Maitraka Kingdom',sin='Kingdom of Sind',pav='Pallavas',pan='Pandyas'))
frame(900,900,dict(pra='Gurjara Pratihara',ras='Rashtrakuta',pal='Palas',cho='Cholas',pan='Pandya state',ven='Vengi',kal=['Kalinga','Somvamsis'],sha='Hindu Shahis',sin=['Sindh','Multan']))
frame(1000,1000,dict(cho='Chola Empire',wes='Chalukya Empire',raj=['Rajput kingdoms','Chauhans'],pal='Palas',kal=['Orissa','Kalinga']))
frame(1300,1300,dict(delhi='Sultanate of Delhi',pan=['Pandya state','Chola Empire'],ganE='Orissa',yad=part(1300,'minor Hindu kingdoms',70,85).intersection(box(71,9,86,21.8))))
assam=poly('93,26 94,26.4 95,27 97,27 96,28.7 94,28 93,27')
decc=dict(bid='Bidar',bij='Bijapur',ahm='Ahmadnagar',gol='Golkonda')
west=dict(guj=part(1500,'Islamic states',71,74),sin=part(1500,'Islamic states',65,70))
east=dict(aho=assam,gaj='Orissa',ben='Bengal')
frame(1500,1500,dict(delhi='Sultanate of Delhi',vij='Vijayanagara',raj='Rajastan',**east,**west,**decc,cen=part(1500,'Islamic states',79,83)))
frame(1530,1530,dict(mug='Mughal Empire',vij='Vijayanagara',raj='Rajputana',**east,**west,**decc,cen='Islamic and Hindu states'))
niz=part(1800,"Nizam's Dominions",75,83)
as2=poly("90,26 92,25.7 94,26.2 97,27 96,28.6 94,28 92,27 90,26.8")
mar=part(1715,'Maratha',70,80)
frame(1600,1650,dict(mug='Mughal Empire',aho=as2,bij='Bijapur',gol='Golkonda',bid='Bidar',ahm='Ahmadnagar',vij='Vijayanagara',cen='Islamic and Hindu states'))
frame(1650,1650,dict(aho=as2,mug=['Mughal Empire','Ahmadnagar'],bij=['Bijapur','Bidar'],gol='Golkonda',nay='Vijayanagara',cen='Islamic and Hindu states'))
for y in (1700,1715):
 frame(y,y,dict(aho=as2,mar=mar,nay='Hindu kingdoms',mug='Mughal Empire'))
frame(1783,1783,dict(raj=part(1800,'Rajputs',70,80),mar='Maratha Confederacy',eic=['Bengal','India'],mys='Mysore',hyd='Golconda',oud='Oudh',sin='Sind',aho='Assam',tra='Travancore'))
pun=poly('71,29 74,30 76,30 77,32 78,33 76,34 73,34 71,33')
frame(1800,1800,dict(mar='Maratha Confederacy',raj='Rajputs',eic=['Circars','Kanara','Malabar', 'Bundelkhand'],mys='Mysore',hyd="Nizam's Dominions",oud='Oudh',sin='Sindh',sik=pun,tra='Travancore',aho=as2))
frame(1815,1815,dict(sik=pun,sin=part(1800,'Sindh',65,73),hyd=niz,raj=part(1800,'Rajputs',70,80),mys='Mysore (Indian princely state)',oud='Oudh',tra='Travancore',eic='British East India Company',mar=part(1815,'Maratha Confederacy',70,80).intersection(box(69,12,84,28.7)),aho=as2))
for y in (1871,1900,1914,1938,1945):
 frame(y,1871,dict(hyd=niz,mys=part(1815,'Mysore (Indian princely state)',76,80),tra=part(1815,'Travancore',75,80),brit='British Raj'))
frame(1960,1960,dict(ind='India',pak='Pakistan'))
frame(2010,2010,dict(ind='India',pak='Pakistan',ban='Bangladesh'))
for y,data in maps.items():print(y,' '.join(k+str(v[-1]) for k,v in data.items()))
pathlib.Path('maps.js').write_text('const LAND='+json.dumps(path(land))+';const MAPS='+json.dumps(maps)+';',encoding='utf8')



