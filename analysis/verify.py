"""Fresh read of compressed terrain bytes. Compare signed observations with histogram totals."""
import os
os.environ.pop('PROJ_LIB',None);os.environ.pop('PROJ_DATA',None)
from pathlib import Path
import pyogrio,rasterio as r,numpy as np,zipfile,json,glob,time,csv
doc=Path('../07_Documentation')
data=pyogrio.read_dataframe(glob.glob('../01_Source/**/*.gdb',recursive=True)[0],read_geometry=False)
area=data.loc[data.NBBG22<70,'Shape_Area'].sum()/1e6
print(area)
while not Path('mask.ready').exists():time.sleep(5)
mask=r.open('mask.tif')
count=neg=0
w=csv.writer(open(doc/'check.csv','w',newline=''));w.writerow(['sheet','usable','negative'])
for i,f in enumerate(sorted(glob.glob('../01_Source/M5*.zip'))):
 with zipfile.ZipFile(f) as archive:
  with r.MemoryFile(archive.read(next(a for a in archive.namelist() if a.lower().endswith('.tif')))) as mem,mem.open() as d:
   x,y=mask.index(d.bounds.left,d.bounds.top)
   codes=mask.read(1,window=((x,x+d.height),(y,y+d.width)))
   raw=d.read(1);z=raw[(codes>0)&(codes<70)&(raw>=-15)&(raw<=350)&(raw!=d.nodata)]
   n=len(z);below=np.count_nonzero(z<0)
   w.writerow([f,n,below]);count+=n;neg+=below
 if i%100==0:print(i,time.ctime())
print(neg,count,100*neg/count)
while not (doc/'result.json').exists():time.sleep(4)
res=json.load(open(doc/'result.json'))
assert [count,neg]==res['counts'][2:4]
json.dump(dict(CBS_vector_land_km2=area,valid=count,negative=neg,percent=100*neg/count),open(doc/'check.json','w'),indent=2)
