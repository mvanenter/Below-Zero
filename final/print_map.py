"""Run in a fresh ArcGIS Pro Basic Python process. No post-processing."""
from pathlib import Path
import arcpy as a,sys,struct,hashlib
root=Path(__file__).resolve().parents[1]
folder=root/'Project'
p=a.mp.ArcGISProject(str(folder/'Below Zero.aprx'))
assert not p.listBrokenDataSources()
print(a.GetInstallInfo()['Version'],a.ProductInfo(),'0 broken sources')
for m in p.listMaps():
 print(m.name,len(m.listLayers()))
 for q in m.listLayers():assert Path(q.dataSource).is_relative_to(folder),q.dataSource
m=p.listMaps('Sculptural')[0]
gap=m.listLayers()[3]
print(gap.name,gap.getDefinition('V3').colorizer.colors[1].values)
assert gap.visible and gap.getDefinition('V3').colorizer.colors[1].values==[228,220,206,100]
l=p.listLayouts('Below Zero')[0]
f=l.listElements('MAPFRAME_ELEMENT','Sculptural')[0]
print(l.pageWidth,l.pageHeight,f.camera.scale)
assert l.pageWidth==420 and l.pageHeight==594 and abs(f.camera.scale-770000)<1
print(l.listElements('TEXT_ELEMENT','Note')[0].text)
out=root/'Artwork';out.mkdir(exist_ok=True)
if '--verify' in sys.argv:
 dest=Path.cwd()/'Repeat.png'
 l.exportToPNG(str(dest),300)
 h=lambda x:hashlib.sha256(x.read_bytes()).digest()
 assert h(dest)==h(out/'Below Zero.png')
 print('Identical 300 dpi re-export')
else:
 l.exportToPNG(str(out/'Below Zero web.png'),100)
 l.exportToPDF(str(out/'Below Zero.pdf'),resolution=300,image_quality='BEST',embed_fonts=True,layers_attributes='LAYERS_ONLY',output_as_image=False)
 l.exportToPNG(str(out/'Below Zero.png'),300)
 size=struct.unpack('>II',(out/'Below Zero.png').read_bytes()[16:24])
 assert size==(4961,7016)
 for file,minimum in [('Below Zero.png',3000000),('Below Zero web.png',500000),('Below Zero.pdf',3000000)]:
  if (out/file).stat().st_size < minimum:raise RuntimeError('Unexpectedly small export. Check map frames and retry in a fresh Pro process: '+file)
 print('Exported',size)

