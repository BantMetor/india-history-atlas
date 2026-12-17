import subprocess,concurrent.futures as cf,json,pathlib
years="bc500 bc300 bc200 100 400 700 900 1000 1200 1300 1400 1500 1530 1600 1650 1700 1715 1783 1800 1815 1871 1900 1914 1938 1945 1960 2010".split()
def fetch(y):
 p=pathlib.Path('data/'+y+'.json')
 if not p.exists() or p.stat().st_size<10000:
  subprocess.run(['curl.exe','--retry','2','-Ls','https://raw.githubusercontent.com/aourednik/historical-basemaps/master/geojson/world_'+y+'.geojson','-o',str(p)])
if __name__=='__main__':list(cf.ThreadPoolExecutor(10).map(fetch,years))
