import os
os.environ.pop('PROJ_LIB',None)
os.environ.pop('PROJ_DATA',None)
import rasterio as r,numpy as np,csv,json
from rasterio.windows import Window
from scipy.ndimage import gaussian_filter,label
def reduce():
 d=r.open('national_counts.tif');stats=json.load(open('../07_Documentation/result.json'))
 report=csv.writer(open('../07_Documentation/resolutions.csv','w',newline=''));report.writerow(['metres','threshold','majority_km2','delta_km2','horizontal_transitions'])
 for scale in (1,2,4):
  totals=np.zeros(7,'int64');patch=totals.copy()
  for row in range(0,13000,400):
   b=d.read(window=Window(0,row,12000,min(400,13000-row)))
   if scale>1:b=b.reshape(10,-1,scale,12000//scale,scale).sum((2,4),dtype='uint16')
   land=b[0]*1.0>=12.5*scale**2
   for k in range(7):
    q=land&(b[2]>0)&(b[3+k].astype('i')*2>=b[2])
    totals[k]+=q.sum();patch[k]+=np.count_nonzero(q[:,1:]!=q[:,:-1])
   if scale==4:
    if row==0:out=np.lib.format.open_memmap('grid.npy',mode='w+',dtype='uint16',shape=(10,3250,3000))
    out[:,row//4:row//4+b.shape[1]]=b
  for k,n in enumerate(totals):
   area=n*(scale*25)**2/1e6;report.writerow([scale*25,-k,area,area-stats['km2'][3+k],patch[k]])
  print(scale,totals)
if __name__=='__main__':
 with r.Env(GDAL_CACHEMAX=32000000):reduce()

