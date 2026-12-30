from osgeo import gdal,ogr
import glob
gdal.UseExceptions()
gdal.SetCacheMax(350000000)
d=ogr.Open(glob.glob('../01_Source/**/*.gdb',recursive=True)[0])
l=d.GetLayer(0)
print(l.GetName(),l.GetFeatureCount(),l.GetSpatialRef())
out=gdal.GetDriverByName('GTiff').Create('mask.tif',60000,65000,1,gdal.GDT_Byte,options=['TILED=YES','COMPRESS=LZW','BIGTIFF=YES'])
out.SetGeoTransform([0,5,0,625000,0,-5]);out.SetProjection(l.GetSpatialRef().ExportToWkt())
gdal.RasterizeLayer(out,[1],l,options=['CHUNKYSIZE=6000','ATTRIBUTE=NBBG22'],callback=gdal.TermProgress_nocb)
out=None
