import os
os.environ.pop('PROJ_LIB',None);os.environ.pop('PROJ_DATA',None)
import numpy as np,shapely as s,geopandas as g,contourpy as cp,time,json,csv
from scipy.ndimage import gaussian_filter as blur,maximum_filter,minimum_filter
from shapely.affinity import translate
db='../03_Geodatabase/Paper.gdb'
def parts(z):
 a=s.get_parts(s.get_parts(z));return a[(s.get_type_id(a)==3)&(s.area(a)>1)]
def save(name,z):
 a=parts(z)
 print(name,len(a),round(s.area(a).sum()/1e6,3),time.ctime())
 if not len(a):return
 g.GeoDataFrame({'sheet':[name]*len(a)},geometry=a,crs=28992).to_file(db,layer=name,driver='OpenFileGDB',index=False)
def vec(field,level,minimum,tol):
 c=cp.contour_generator(x=np.arange(3000)*100+50,y=624950-np.arange(3250)*100,z=field,fill_type='OuterOffset')
 points,offset=c.filled(level,1e8)
 polygons=[]
 for xy,o in zip(points,offset):
  if len(xy)<6:continue
  outer=xy[:o[1]]
  if s.Polygon(outer).area<minimum:continue
  holes=[xy[j:k] for j,k in zip(o[1:-1],o[2:]) if k-j>=6 and s.Polygon(xy[j:k]).area>minimum*.55]
  polygons.append(s.Polygon(outer,holes))
 return s.union_all(s.buffer(s.simplify(polygons,tol,preserve_topology=False),0))
def shift(q,w):return translate(q,w*.70710678,-w*.70710678)
b=np.load('grid.npy',mmap_mode='r')
land=vec(blur(b[0].astype('f'),.88),180,65000,44)
save('Land',land)
for j,w in enumerate([250,480,730,1050,1450,1900,2450,3100,3950],1):save('Cast'+str(j),s.buffer(shift(land,w),w*.36,quad_segs=2))
# Only water bounded by nearby banks, avoiding a halo along the North Sea.
a=b[0]>160
close=minimum_filter(maximum_filter(a,15),15)
water=vec(blur((close*b[1]).astype('f'),.68),118,65000,35)
save('Water',water)
rng=np.random.default_rng(28992)
x=rng.uniform(0,290000,360000);y=rng.uniform(305000,615000,360000)
s.prepare(land);keep=s.contains_xy(land,x,y)
x=x[keep];y=y[keep];r=rng.uniform(24,78,len(x));save('Grain',s.MultiPolygon(list(s.polygons(np.stack([np.c_[x-r,y],np.c_[x,y+r*.55],np.c_[x+r,y+r*.3],np.c_[x,y-r*.5]],axis=1)))))
save('Tooth',translate(s.MultiPolygon(list(s.polygons(np.stack([np.c_[x-r,y],np.c_[x,y+r*.55],np.c_[x+r,y+r*.3],np.c_[x,y-r*.5]],axis=1)))),45,-37))
parent=land
den=blur(b[2].astype('f'),1.35)
report=csv.writer(open('../07_Documentation/display.csv','w',newline=''));report.writerow(['threshold','km2','delta_km2','outside_parent_m2'])
stats=json.load(open('../07_Documentation/result.json'))
for k in range(7):
 tag='Cut'+str(k)
 v=blur(b[3+k].astype('f'),1.35)/np.maximum(den,175)
 q=vec(v,.50,120000 if k<5 else 40000,55)
 q=s.intersection(q,s.buffer(parent,-.03,quad_segs=1));q=s.MultiPolygon(list(parts(q)))
 outside=s.difference(q,parent).area
 assert outside<1
 report.writerow([-k,q.area/1e6,q.area/1e6-stats['km2'][3+k],outside])
 save(tag,q);parent=q
 for size in [6,10,3]:
  for j in range(1,4):
   # Overlapping clipped bands accumulate opacity toward the illuminated rim
   shadow=s.difference(q,shift(q,77*size*[0,.23,.55,1][j]))
   save(tag+'S'+str(size)+'_'+str(j),shadow)

