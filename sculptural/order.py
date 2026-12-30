import arcpy as a,os,time
from pathlib import Path
root=Path(__file__).resolve().parent
p=a.mp.ArcGISProject(str(root/'Sculptural.aprx'))
for name in ['Sculptural','One','Two','Exhibition']:
 m=p.listMaps(name)[0]
 old=m.listLayers('Missing*')[0]
 gap=m.addDataFromPath(str(root/'Coverage.tif'))
 gap.name='No terrain observation | 5 m'
 m.removeLayer(old);m.moveLayer(m.listLayers('Inland water')[0],gap,'AFTER');print([q.name for q in m.listLayers()[:5]]);assert m.listLayers()[3].name==gap.name
 print(name,type(gap.getDefinition('V3').colorizer).__name__)
 if name=='Sculptural':gap.saveACopy(str(root/'Layers'/'TerrainCoverage.lyrx'))
p.saveACopy(str(root/'Sculptural Edition.aprx'))

