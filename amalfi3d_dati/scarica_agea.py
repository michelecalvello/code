# Scarica tile AGEA 2012 (WMS PCN) in EPSG:3857, z10-18, solo dove servono
import mercantile, requests, os, sys, json, io, concurrent.futures as cf
import shapely.geometry as sg
from PIL import Image
# Uso (dalla cartella del repo code):  pip install requests mercantile shapely pillow
#   python amalfi3d_dati/scarica_agea.py amalfi3d_dati/agea
out=sys.argv[1]; S=requests.Session()
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data')
URL='http://wms.pcn.minambiente.it/ogc?map=/ms_ogc/WMS_v1.3/raster/ortofoto_colore_12.map'
LAYER=sys.argv[2] if len(sys.argv)>2 else 'OI.ORTOIMMAGINI.2012'
am=sg.shape(json.load(open(os.path.join(D,'amalfi_confine.geojson')))['features'][0]['geometry'])
ba=sg.shape(json.load(open(os.path.join(D,'canneto.geojson')))['features'][0]['geometry'])
area=am.union(ba).buffer(0.004)
W,Sb,E,N=area.bounds
jobs=[]
for z in range(10,19):
    for t in mercantile.tiles(W,Sb,E,N,[z]):
        b=mercantile.bounds(t)
        if z>=14 and not area.intersects(sg.box(b.west,b.south,b.east,b.north)): continue
        jobs.append(t)
print(len(jobs),'tile',file=sys.stderr)
def get(t):
    p=f'{out}/{t.z}/{t.x}/{t.y}.jpg'
    if os.path.exists(p): return 0
    b=mercantile.xy_bounds(t)
    q=dict(service='WMS',version='1.3.0',request='GetMap',layers=LAYER,styles='',crs='EPSG:3857',
           bbox=f'{b.left},{b.bottom},{b.right},{b.top}',width=256,height=256,format='image/jpeg')
    for i in range(4):
        try:
            r=S.get(URL,params=q,timeout=60)
            if r.headers.get('content-type','').startswith('image'):
                im=Image.open(io.BytesIO(r.content)).convert('RGB')
                os.makedirs(os.path.dirname(p),exist_ok=True); im.save(p,quality=82); return len(r.content)
        except Exception as e: pass
    print('fail',t,file=sys.stderr); return -1
with cf.ThreadPoolExecutor(6) as ex: res=list(ex.map(get,jobs))
print('fail',sum(1 for r in res if r<0),file=sys.stderr)
