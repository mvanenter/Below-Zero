import os,sys,zipfile,json
os.environ.pop('PROJ_LIB',None);os.environ.pop('PROJ_DATA',None)
from pathlib import Path
import rasterio as r,numpy as np,pandas as pd
from rasterio.windows import Window
root=Path(__file__).resolve().parent
src=Path(sys.argv[1])/'02_Processing'
t=pd.read_csv(src.parent/'07_Documentation/tiles.csv')
mask=r.open(src/'mask.tif')
n=0
with r.Env(GDAL_CACHEMAX=96000000), r.open(root/'Gaps.tif','w',driver='GTiff',width=60000,height=65000,count=1,dtype='uint8',transform=mask.transform,crs=28992,nodata=0,tiled=True,blockxsize=256,blockysize=256,compress='LZW',sparse_ok=True,BIGTIFF='YES') as out:
 out.write_colormap(1,{0:(0,0,0,0),1:(207,196,180,255)})
 for i,row in enumerate(t.itertuples()):
  if row.land==row.valid:continue
  w=Window(row.x//5,(625000-row.north)//5,1000,1250)
  m=mask.read(1,window=w);gap=(m>0)&(m<70)
  if isinstance(row.file,str):
   with zipfile.ZipFile(src/row.file) as arc,r.MemoryFile(arc.read(next(f for f in arc.namelist() if f.lower().endswith('.tif')))) as mem,mem.open() as d:
    z=d.read(1,masked=True).filled(np.nan)
    gap&=~(np.isfinite(z)&(z>=-15)&(z<=350))
  count=gap.sum();assert count==row.land-row.valid
  n+=int(count);out.write(gap.astype('B'),1,window=w)
  if i%100==0:print(i,n)
assert n==68117726
print('Missing 5 m land cells',n,n/40000)
with r.open(root/'Gaps.tif') as d:
 assert sum(int(d.read(1,window=Window(0,y,60000,min(250,65000-y))).sum()) for y in range(0,65000,250))==n
print('Readback agrees')
