import os
os.environ.pop('PROJ_LIB',None)
os.environ.pop('PROJ_DATA',None)
import numpy as np,rasterio as rio,glob,zipfile,csv,json,os,time
from rasterio.windows import Window
from pathlib import Path
doc=Path('../07_Documentation')
# Grid extent 0..300000, 300000..625000
def analyse():
 mask=None
 table={};total=np.zeros(11,np.int64);hist=np.zeros(420000,np.int64);sm=0.
 for a in glob.glob('../01_Source/M5*.zip'):
  if not zipfile.is_zipfile(a):continue
  with rio.open('zip://'+a) as d:
   x=int(d.bounds.left);y=int(d.bounds.top)
   assert d.res==(5,5) and d.shape==(1250,1000) and x%5000==y%6250==0 and ('RD New' in str(d.crs) or d.crs.to_epsg() in (28992,7415)),(a,d.profile)
   assert (x,y) not in table
   table[x,y]=a
 print(len(table))
 while not os.path.exists('mask.ready'):time.sleep(3)
 mask=rio.open('mask.tif')
 audit=open(doc/'tiles.csv','w',newline='');w=csv.writer(audit);w.writerow(['x','north','file','land','water','valid','rejected','min','max','below','seam_median_abs_m'])
 out=rio.open('national_counts.tif','w',driver='GTiff',width=12000,height=13000,count=10,dtype='uint8',transform=rio.transform.from_origin(0,625000,25,25),crs=28992,tiled=True,blockxsize=400,blockysize=256,compress='lzw')
 bottom={};n=0
 for y in range(625000,300000,-6250):
  right=None
  for x in range(0,300000,5000):
   i=(625000-y)//5;j=x//5
   m=mask.read(1,window=Window(j,i,1000,1250))
   if not m.any():right=None;bottom[x]=None;continue
   m=np.where(m>=70,2,m>0).astype('B');a=table.get((x,y),'')
   z=np.full(m.shape,np.nan,'f')
   if a:
    with zipfile.ZipFile(a) as arc, rio.MemoryFile(arc.read(next(f for f in arc.namelist() if f.lower().endswith('.tif')))) as mem,mem.open() as d:z=d.read(1,masked=True).filled(np.nan)
   land=m==1;bad=np.isfinite(z)&((z< -15)|(z>350))
   z[(~land)|bad]=np.nan
   valid=np.isfinite(z);v=z[valid];sm+=v.sum(dtype='d')
   diff=[]
   for prev,cur in [(right,z[:,0]),(bottom.get(x),z[0])]:
    if prev is not None:
     t=np.abs(prev-cur);diff.extend(t[np.isfinite(t)])
   bottom[x]=z[-1].copy();right=z[:,-1].copy()
   if not m.any():continue
   b=np.empty((10,250,200),'B')
   def count(q):return q.reshape(250,5,200,5).sum((1,3),dtype='B')
   b[0]=count(land);b[1]=count(m==2);b[2]=count(valid)
   for k in range(7):b[k+3]=count(z< -k)
   cnt=b.sum((1,2),dtype='int64')
   assert cnt[2]==len(v) and cnt[3]==np.count_nonzero(np.signbit(v)&(v!=0))
   total[:10]+=cnt;total[10]+=np.count_nonzero(bad&land)
   if len(v):
    h=np.floor(v.astype('d')*1000).astype('i')+20000
    hist+=np.bincount(h,minlength=len(hist))
   w.writerow([x,y,a,*cnt[:3],np.count_nonzero(bad&land),v.min() if len(v) else '',v.max() if len(v) else '',cnt[3],np.median(diff) if diff else ''])
   out.write(b,window=Window(j//5,i//5,200,250));n+=1
  print(y,n,time.ctime())
 out.close();audit.close()
 assert hist.sum()==total[2] and hist[:20000].sum()==total[3]
 for k in range(7):assert hist[:20000-1000*k].sum()==total[3+k]
 med=np.searchsorted(hist.cumsum(),[(total[2]+1)//2,total[2]//2+1]).mean()/1000-20
 res=dict(counts=total.tolist(),km2=(total/40000).tolist(),percent=100*total[3]/total[2],coverage=100*total[2]/total[0],mean=sm/total[2],median_lower_mm_m=med,missing_km2=(total[0]-total[2])/40000)
 print(res);json.dump(res,open(doc/'result.json','w'),indent=2)
 np.savetxt(doc/'frequency.csv',np.c_[np.arange(-200,4000),hist.reshape(-1,100).sum(1)],fmt='%d',delimiter=',',header='lower_edge_decimetres,cells',comments='')
if __name__=='__main__':
 with rio.Env(GDAL_CACHEMAX=64000000):analyse()




