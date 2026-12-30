import arcpy as a,os,json,sys,time
from pathlib import Path
root=Path.cwd().parent
gdb=str(root/'03_Geodatabase'/'Paper.gdb')
p=a.mp.ArcGISProject(r'C:\Program Files\ArcGIS\Pro\Resources\ArcToolBox\Services\routingservices\data\Blank.aprx')
for m in p.listMaps():p.deleteItem(m)
a.env.overwriteOutput=True;p.defaultGeodatabase=gdb;p.homeFolder=str(root/'04_ArcGIS')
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
 path=root/'05_Symbology'/(m.name+'_'+fc+'.lyrx')
 if not test and not path.exists():q.saveACopy(str(path))
 return q
test="test" in sys.argv;loc=newmap('Locator',3035)
layer(loc,'Europe','Europe','B7B6AB')
layer(loc,'NL','Netherlands','13466B')
base='F3EFE6 D6E9EB A8D2DE 75B3CF 428DB6 24648F 13466B 082D49'.split()
variants=[('Porcelain',base, 'EAE5DA',.6, [5,8,14],.28),('Deep Delft','F3EFE6 B9DEE6 78BBD4 448EBA 256995 114C79 073452 041F37'.split(),'EAE5DA',1,[8,13,21],.43),('Architectural','FEFDF9 E3EDF0 C4D9E1 A4BECF 7D9EB6 557D98 305877 163953'.split(),'EFEEE9',.3,[6,10,18],.22)]
test='test' in sys.argv
pct='—' if test else f"{json.load(open('../07_Documentation/result.json'))['percent']:.1f}%"
for name,pal,bg,mm,op,edge in variants+[('Below Zero',base,'EAE5DA',1,[10,16,26],.52)]:
 print(name,time.ctime())
 m=newmap(name,28992)
 if not test:
  for j in range(9,0,-1):layer(m,'Cast'+str(j),'Cast shadow '+str(j),'493B2A',[0,16,12,10,8,7,5,4,3,2][j])
  layer(m,'Land','Cut paper • land',pal[0],100,'FFFDF4',.38)
  for k in range(7):
   tag='Cut'+str(k)
   layer(m,tag,'Below '+str(-k)+' m',pal[k+1],100,'FFFDF4',edge)
   for j in [3,2,1]:
    fc=tag+'S'+str(round(mm*10))+'_'+str(j)
    layer(m,fc,'Inner shade '+str(-k)+' / '+str(j),'06283B',op[3-j])
  layer(m,'Water','Open water','FAF9F3',100,'5D8798',.34)
  layer(m,'Tooth','Paper tooth','786443',9)
  layer(m,'Grain','Paper fibres','FFFFFF',23)
 l=p.createLayout(420,594,'MILLIMETER',name)
 box('Stock',0,0,420,594,bg)
 frame(m,12,85,396,423,155000,462000,770000)
 txt('Title','B E L O W   Z E R O',210,551,105)
 txt('Subtitle','T H E    N E T H E R L A N D S',210,519,29)
 box('Rule',23,81,374,.24,'A9ADA5')
 txt('Share',pct,23,57,54,'Century Gothic',ink,'LEFT_MID_POINT')
 txt('Denominator','of the analysed land lies below 0 m NAP.',23,39,12,'Segoe UI',ink,'LEFT_MID_POINT')
 txt('Key heading','E L E V A T I O N   R E L A T I V E   T O   N A P    ·    M E T R E S',125,69,11,'Segoe UI',ink,'LEFT_MID_POINT')
 for i,(h,lab) in enumerate(zip(pal+['FAF9F3'],['≥ 0','0 to −1','−1 to −2','−2 to −3','−3 to −4','−4 to −5','−5 to −6','< −6','Water'])):
  x=125+i*23
  box('Shade '+lab,x+.45,51.35,21,10,ink,19);box('Lip '+lab,x,52,21,10,'FFFDF7');box('Swatch '+lab,x+.26,52,20.74,9.7,h)
  txt('Key '+lab,lab,x+10.5,45,10,'Segoe UI')
 frame(loc,345,35,52,40,4020000,3250000,63000000)
 txt('Note','Elevation relative to NAP does not represent flood extent.',125,34,11,'Segoe UI',mut,'LEFT_MID_POINT')
 box('Colophon rule',23,27,374,.18,'A9ADA5')
 txt('Credit','MELANIE VAN ENTER   ·   CARTOGRAPHY & SPATIAL ANALYSIS',23,16,11,'Segoe UI',ink,'LEFT_MID_POINT')
 txt('Sources','AHN4 DTM 5 m   /   CBS NBBG 2022   /   Natural Earth     ·     RD New',397,16,10,'Segoe UI',mut,'RIGHT_MID_POINT')
 if test:
  l.exportToPNG(str(root/'02_Processing'/'proof.png'),55);break
 print('Built',name)


if not test:
 l=p.createLayout(460,556,'MILLIMETER','Details')
 box('Stock',0,0,460,556,'EAE5DA')
 txt('Heading','B E L O W   Z E R O     /     D E T A I L S',18,535,24,'Century Gothic',ink,'LEFT_MID_POINT')
 txt('Scale','1 : 320 000     ·     NORTH UP',442,535,12,'Segoe UI',mut,'RIGHT_MID_POINT')
 for j,(area,x,y) in enumerate([('FLEVOLAND',162000,496000),('AMSTERDAM',121000,484000),('ROTTERDAM',94000,441000),('ZEELAND',49000,391000)]):
  y0=377-j*120
  txt(area,area,18,y0+110,13,'Segoe UI',ink,'LEFT_MID_POINT')
  for i,(name,pal,bg,mm,op,edge) in enumerate(variants):
   x0=18+143*i
   if j==0:txt(name,name+'    /    '+str(mm)+' mm',x0+69,509,17)
   box(name+area,x0,y0,138,103,bg)
   f=frame(p.listMaps(name)[0],x0,y0,138,103,x,y,320000);f.name=name+' '+area
 txt('Caption','Shadows are enlarged with the terrain. Widths refer to the A2 national print at 1 : 770 000.',18,8,11,'Segoe UI',mut,'LEFT_MID_POINT')
 p.saveACopy(str(root/'04_ArcGIS'/'Below Zero.aprx'))


