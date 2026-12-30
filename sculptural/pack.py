import os
os.environ.pop('PROJ_LIB',None);os.environ.pop('PROJ_DATA',None)
import rasterio as r,numpy as np
from rasterio.windows import Window
from rasterio.enums import Resampling
with r.Env(GDAL_CACHEMAX=96000000),r.open('Gaps.tif') as d,r.open('Coverage.tif','w',driver='GTiff',width=d.width,height=d.height,count=1,dtype='uint8',transform=d.transform,crs=28992,nodata=255,tiled=True,blockxsize=512,blockysize=512,compress='LZW',BIGTIFF='NO') as out:
 out.write_colormap(1,{255:(0,0,0,0),1:(207,196,180,255)})
 for y in range(0,d.height,512):
  w=Window(0,y,d.width,min(512,d.height-y))
  b=d.read(1,window=w);b[b==0]=255;out.write(b,1,window=w)
 print('Pyramids')
 out.build_overviews([2,4,8,16,32,64,128],Resampling.nearest)
print('Done')
