import os,sys,csv,time
from pathlib import Path
import geopandas as g,numpy as np,shapely as s
from shapely.affinity import translate
os.chdir(Path(__file__).resolve().parent)
db='Paper.gdb'
def get(n):return s.union_all(g.read_file(db,layer=n).geometry.values)
def parts(q):
 a=s.get_parts(s.get_parts(q));return a[(s.get_type_id(a)==3)&(s.area(a)>.01)]
def put(n,a):
 a=parts(a)
 g.GeoDataFrame({'sheet':[n]*len(a)},geometry=a,crs=28992).to_file(db,layer=n,driver='OpenFileGDB',index=False)
def strip(poly,d):
 x=d/2**.5
 return s.difference(poly,translate(poly,x,-x))
def bands(a,tag,width):
 widths=np.minimum(width,.55*2*s.area(a)/s.length(a))
 for j,frac in enumerate([.09,.26,.49,.74,1],1):
  q=[strip(p,w*frac) for p,w in zip(a,widths)]
  put(tag+'S'+str(width)+'x'+str(j),q)
 print(tag,width,len(a),sum(widths<width),round(max(s.area(q)/s.area(a)),4),time.ctime())
def finish(q,tag,ws):
 a=parts(q)
 for name,d in [('Lip',-118),('Wall',68)]:
  put(tag+name,[strip(p,np.sign(d)*min(abs(d),.1*p.area/p.length)) for p in a])
 for w in ws:bands(a,tag,w)
water=get('Water');parent=get('Land')
with open('Geometry.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['threshold','original_km2','clean_km2','net_km2','symmetric_difference_km2','original_vertices','clean_vertices','outside_parent_m2','visible_delta_km2'])
 for k in range(7):
  q=get('Cut'+str(k))
  finish(q,'R'+str(k),[770,1155,1540])
  new=s.intersection(s.simplify(q,87,preserve_topology=True),s.buffer(parent,-.035,quad_segs=1))
  name='E'+str(k);put(name,new);new=get(name)
  outside=s.difference(new,parent).area;assert outside<.001
  w.writerow([-k,q.area/1e6,new.area/1e6,(new.area-q.area)/1e6,s.symmetric_difference(q,new).area/1e6,s.get_num_coordinates(q),s.get_num_coordinates(new),outside,(new.difference(water).area-q.difference(water).area)/1e6]);f.flush()
  finish(new,name,[1155]);parent=new
