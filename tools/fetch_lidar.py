import json,urllib.request,pyproj,laspy,numpy as np,io,sys,concurrent.futures as cf
B='https://s3-us-west-2.amazonaws.com/usgs-lidar-public/TX_Jefferson_2006/'
get=lambda u:urllib.request.urlopen(u,timeout=120).read()
ept=json.loads(get(B+'ept.json'));cube=ept['bounds'];print(ept['srs'].get('horizontal'),ept['dataType'])
t=pyproj.Transformer.from_crs(4326,3857,always_xy=True)
x0,y0=t.transform(-93.9856,29.9368);x1,y1=t.transform(-93.9644,29.9482)
def nb(k):
  d,X,Y,Z=map(int,k.split('-'));s=(cube[3]-cube[0])/2**d
  return cube[0]+X*s,cube[1]+Y*s,cube[0]+(X+1)*s,cube[1]+(Y+1)*s
hits=[]
def walk(f):
  h=json.loads(get(B+'ept-hierarchy/'+f+'.json'))
  for k,c in h.items():
    a,b,c2,d=nb(k)
    if c2<x0 or a>x1 or d<y0 or b>y1: continue
    if c==-1:
      if k!=f: walk(k)
    elif c>0: hits.append(k)
walk('0-0-0-0');print(len(hits),'nodes')
def load(k):
  las=laspy.read(io.BytesIO(get(B+'ept-data/'+k+'.laz')))
  m=(las.x>x0)&(las.x<x1)&(las.y>y0)&(las.y<y1)
  return np.c_[las.x[m],las.y[m],las.z[m],np.asarray(las.classification)[m]]
with cf.ThreadPoolExecutor(8) as ex: arrs=list(ex.map(load,hits))
P=np.vstack(arrs);print(P.shape,np.unique(P[:,3],return_counts=True))
np.save('/tmp/ept/course_pts.npy',P)
