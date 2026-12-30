import arcpy as a,sys,os,time,json
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
gdb=str(root/'Paper.gdb')
p=a.mp.ArcGISProject(str(root.parent/'04_ArcGIS'/'Below Zero.aprx'))
a.env.overwriteOutput=True
for lay in p.listLayouts():
 if lay.name!='Below Zero':p.deleteItem(lay)
for m in p.listMaps():
 if m.name not in ('Below Zero','Locator'):p.deleteItem(m)
p.updateConnectionProperties(str(root.parent/'03_Geodatabase'/'Paper.gdb'),gdb)
p.defaultGeodatabase=gdb;p.homeFolder=str(root)
original=p.listMaps('Below Zero')[0]
old=p.listLayouts('Below Zero')[0]
test=False
def newmap(name,sr):
 m=p.createMap(name,'MAP')
 for lyr in m.listLayers():m.removeLayer(lyr)
 m.spatialReference=a.SpatialReference(sr)
 return m
def rect(x,y,w,h):
 return a.Polygon(a.Array([a.Point(x+i*w,y+j*h) for i,j in [(0,0),(0,1),(1,1),(1,0),(0,0)]]))
def rgb(h,alpha=100):return [*bytes.fromhex(h),alpha]
def color(h,alpha=100):
 c=a.cim.CreateCIMObjectFromClassName('CIMRGBColor','V3');c.values=rgb(h,alpha);return c
def box(name,x,y,w,h,col,alpha=100):
 e=p.createGraphicElement(l,rect(x,y,w,h),None,name)
 c=e.getDefinition('V3');s=c.graphic.symbol.symbol
 s.symbolLayers=[t for t in s.symbolLayers if type(t).__name__=='CIMSolidFill']
 s.symbolLayers[0].color=color(col,alpha);e.setDefinition(c)
ink='102F43';mut='526775'
def txt(name,s,x,y,size,font='Century Gothic',col=ink,anchor='CENTER_POINT',style='Regular'):
 t=p.createTextElement(l,a.Point(x,y),'POINT',s,size,font,style,None,name)
 t.setAnchor(anchor);t.elementPositionX=x;t.elementPositionY=y
 c=t.getDefinition('V3');c.graphic.symbol.symbol.symbol.symbolLayers[0].color=color(col);t.setDefinition(c)
 return t
def frame(m,x,y,w,h,cx,cy,scale):
 f=l.createMapFrame(rect(x,y,w,h),m,m.name)
 c=f.getDefinition('V3');c.graphicFrame.borderSymbol.symbol.symbolLayers[0].width=0;f.setDefinition(c)
 f.camera.X=cx;f.camera.Y=cy;f.camera.scale=scale
 return f
def layer(m,fc,name,h,opacity=100,edge=None,width=.16):
 q=m.addDataFromPath(os.path.join(gdb,fc));q.name=name
 s=q.symbology;sy=s.renderer.symbol;sy.color={'RGB':rgb(h)}
 sy.outlineColor={'RGB':rgb(edge or h,95 if edge else 0)};sy.outlineWidth=width if edge else 0
 q.symbology=s;q.transparency=100-opacity
 if edge:
  c=q.getDefinition('V3');sym=c.renderer.symbol.symbol
  import copy
  thin=copy.deepcopy(sym.symbolLayers[0]);thin.width=width*.4;thin.color=color('FFFFFF',80)
  sym.symbolLayers=[thin]+list(sym.symbolLayers);q.setDefinition(c)
 path=root/'Layers'/(m.name+'_'+fc+'.lyrx')
 if not test and not path.exists():q.saveACopy(str(path))
 return q

pal='F3EFE6 D6E9EB A8D2DE 69ACCB 347FAA 185883 0A395F 041F37'.split()
water='BFCBD0'
def paint(e,h):
 c=e.getDefinition('V3')
 for v in c.graphic.symbol.symbol.symbolLayers:
  if type(v).__name__=='CIMSolidFill':v.color=color(h)
 e.setDefinition(c)
def make(name,width,clean=False):
 global l
 m=newmap(name,28992)
 for j in range(9,0,-1):layer(m,'Cast'+str(j),'Cast shadow '+str(j),'493B2A',[0,16,12,10,8,7,5,4,3,2][j])
 layer(m,'Land','Raised paper',pal[0],100,'FFFDF4',.38)
 for k in range(7):
  tag=('E' if clean else 'R')+str(k)
  label=str(-k)+' m'
  layer(m,tag if clean else 'Cut'+str(k),'Below '+label,pal[k+1],100,'FFFCF2',.36)
  for j in [5,4,3,2,1]:
   layer(m,tag+'S'+str(width)+'x'+str(j),label+'   Shade '+str(j),'021D33',[0,22,17,13,9,6][j])
  layer(m,tag+'Wall',label+'   Cut wall','EDE0C7',53)
  layer(m,tag+'Lip',label+'   Light edge','FFFCF5',62)
 gap=m.addDataFromPath(str(root/'Gaps.tif'));gap.name='Missing land observations | 5 m'
 print(name,type(getattr(gap.getDefinition('V3'),'colorizer',None)).__name__,time.ctime())
 if not (root/'Layers'/'Missing.lyrx').exists():gap.saveACopy(str(root/'Layers'/'Missing.lyrx'))
 layer(m,'Water','Inland water',water,100,'67818F',.28)
 layer(m,'Tooth','Paper tooth','745D48',5)
 layer(m,'Grain','Paper fibres','FFFFFF',11)
 l=p.copyItem(old,name)
 f=l.listElements('MAPFRAME_ELEMENT','Below Zero')[0];f.map=m;f.name=name
 f.camera.X=155000;f.camera.Y=462000;f.camera.scale=770000
 for i,lab in enumerate(['≥ 0','0 to −1','−1 to −2','−2 to −3','−3 to −4','−4 to −5','−5 to −6','< −6','Water']):
  paint(l.listElements('GRAPHIC_ELEMENT','Swatch '+lab)[0],(pal+[water])[i])
 box('No data key',23,30.5,5,3.6,'CFC4B4')
 txt('Missing land','No terrain observation',31,32.4,9.5,'Segoe UI',mut,'LEFT_MID_POINT')
 return m
A=make('One',770)
B=make('Sculptural',1155)
C=make('Two',1540)
D=make('Exhibition',1155,True)
for name,scale,cols in [('Regional',320000,[(original,'Previous'),(B,'Sculptural'),(D,'Exhibition')]),('Widths',770000,[(A,'1.0 mm'),(B,'1.5 mm'),(C,'2.0 mm')])]:
 l=p.createLayout(460,556,'MILLIMETER',name)
 box('Stock',0,0,460,556,'EAE5DA')
 txt('Heading','B E L O W   Z E R O     /     '+name.upper(),18,535,24,'Century Gothic',ink,'LEFT_MID_POINT')
 txt('Scale',f'1 : {scale:,}     ·     NORTH UP',442,535,12,'Segoe UI',mut,'RIGHT_MID_POINT')
 for j,(area,x,y) in enumerate([('FLEVOLAND',162000,496000),('AMSTERDAM',121000,484000),('ROTTERDAM',94000,441000),('ZEELAND',49000,391000)]):
  y0=377-j*120
  txt(area,area,18,y0+110,13,'Segoe UI',ink,'LEFT_MID_POINT')
  for i,(m,title) in enumerate(cols):
   x0=18+143*i
   if j==0:txt(title,title,x0+69,509,17)
   f=frame(m,x0,y0,138,103,x,y,scale);f.name=m.name+' '+area
 txt('Caption','Print at 100% for A2 shadow widths.' if scale==770000 else 'Enlarged views. Warm grey marks missing observations in the two new editions.',18,8,11,'Segoe UI',mut,'LEFT_MID_POINT')
print('saving',time.ctime())
p.saveACopy(str(root/'Sculptural.aprx'))


