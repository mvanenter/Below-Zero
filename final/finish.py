"""Apply the final colour and footer to a local copy of the Sculptural project."""
import arcpy as a
from pathlib import Path
root=Path(__file__).resolve().parents[1]
folder=root/'Project'
p=a.mp.ArcGISProject(str(folder/'Base.aprx'))
p.homeFolder=str(folder)
p.defaultGeodatabase=str(folder/'Paper.gdb')
for l in p.listLayouts():
 if l.name!='Sculptural':p.deleteItem(l)
for m in p.listMaps():
 if m.name not in ['Sculptural','Locator']:p.deleteItem(m)
l=p.listLayouts()[0]
m=p.listMaps('Sculptural')[0]
assert not p.listBrokenDataSources()
for mp in p.listMaps():
 for item in mp.listLayers():assert Path(item.dataSource).is_relative_to(folder),item.dataSource
colour=[228,220,206,100]
gap=m.listLayers('No terrain observation*')[0]
c=gap.getDefinition('V3')
print(c.colorizer.colors[1].values)
c.colorizer.colors[1].values=colour
gap.setDefinition(c)
key=l.listElements('GRAPHIC_ELEMENT','No data key')[0]
c=key.getDefinition('V3')
c.graphic.symbol.symbol.symbolLayers[0].color.values=colour
key.setDefinition(c)
note=l.listElements('TEXT_ELEMENT','Note')[0]
note.text='NAP = Normaal Amsterdams Peil. Elevation relative to NAP does not represent flood extent.'
print('Footer end',note.elementPositionX+note.elementWidth)
assert note.elementPositionX+note.elementWidth<344
l.name='Below Zero'
for mp in p.listMaps():
 for i,item in enumerate(mp.listLayers()):
  dest=folder/'Layers'/(mp.name+'_'+str(i).zfill(2)+'_'+Path(item.dataSource).stem+'.lyrx')
  if not dest.exists():item.saveACopy(str(dest))
p.saveACopy(str(folder/'Below Zero.aprx'))
print('Saved')
