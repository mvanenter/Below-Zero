import geopandas as g,glob,shapely as s
d=g.read_file(glob.glob('../01_Source/ne*.zip')[0])
d=d.clip(s.box(-25,32,42,74)).to_crs(3035)
d=d.explode(index_parts=False);d=d[d.geom_type=="Polygon"].copy();d.geometry=d.simplify(5000); d=d[d.area>1e7]
for a,b in [('NL',d.ADM0_A3=='NLD'),('Europe',d.ADM0_A3!='NLD')]:
 d.loc[b,['geometry']].to_file('../03_Geodatabase/Paper.gdb',driver='OpenFileGDB',layer=a,index=False)
