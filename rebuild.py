"""Build in a NEW directory. Invoke with the standalone GIS environment."""
import argparse,csv,sys,shutil,subprocess,zipfile
from pathlib import Path
import requests
repo=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('destination',type=Path)
parser.add_argument('--sources',type=Path,help='Existing 01_Source directory with original ZIP files')
parser.add_argument('--pro',type=Path,default=Path(r'C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe'))
args=parser.parse_args()
root=args.destination.resolve()
if not args.pro.is_file():raise SystemExit('ArcGIS Pro Python was not found')
root.mkdir(parents=True,exist_ok=False)
for d in ['01_Source','02_Processing','03_Geodatabase','04_ArcGIS','05_Symbology','06_Artwork','07_Documentation','Sculptural/Layers','Final/Project/Layers','Final/Artwork']:(root/d).mkdir(parents=True)
src=root/'01_Source';proc=root/'02_Processing';sc=root/'Sculptural';proj=root/'Final/Project'
def obtain(name,url):
 target=src/name
 if args.sources:shutil.copy2(args.sources/name,target)
 else:
  with requests.get(url,stream=True,timeout=180) as response:
   response.raise_for_status()
   with target.open('wb') as f:
    for block in response.iter_content(1048576):f.write(block)
 if not zipfile.is_zipfile(target):raise ValueError(name)
 return target
with (repo/'docs/check.csv').open() as f:
 sheets=[Path(row['sheet'].replace(chr(92),'/')).name for row in csv.DictReader(f)]
assert len(set(sheets))==1380
for name in sheets:obtain(name,'https://basisdata.nl/hwh-ahn/ahn4/02b_DTM_5m/'+name)
obtain('ne_10m_admin_0_countries.zip','https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_countries.zip')
with zipfile.ZipFile(obtain('NBBG.zip','https://geodata.cbs.nl/files/Bodemgebruik/NBBG2022/CBS_Publicatiebestand_NBBG2022_v1_def_GDB.zip')) as archive:
 for member in archive.namelist():
  if not (src/member).resolve().is_relative_to(src):raise ValueError(member)
 archive.extractall(src)
for path in (repo/'analysis').glob('*.py'):shutil.copy2(path,proc)
for path in (repo/'sculptural').glob('*.py'):shutil.copy2(path,sc)
shutil.copytree(repo/'final',root/'Final/Scripts')
def run(folder,name,*extra,pro=False):
 subprocess.run([str(args.pro if pro else sys.executable),name+'.py',*extra],cwd=folder,check=True)
run(proc,'locator')
run(proc,'mask',pro=True)
(proc/'mask.ready').touch()
for step in ['analyse','verify','reduce','paper','audit','report']:run(proc,step)
import json
if json.loads((root/'07_Documentation/result.json').read_text())['counts']!=json.loads((repo/'docs/result.json').read_text())['counts']:raise ValueError('Source totals differ from archived edition')
run(proc,'poster',pro=True)
def copydb(source,destination):shutil.copytree(source/'Paper.gdb',destination/'Paper.gdb',ignore=shutil.ignore_patterns('*.lock'))
copydb(root/'03_Geodatabase',sc)
run(sc,'coverage','..')
for n in ['pack','strips','sculpt','order']:run(sc,n,pro=n in ('sculpt','order'))
copydb(sc,proj)
shutil.copy2(sc/'Coverage.tif',proj)
shutil.copy2(sc/'Sculptural Edition.aprx',proj/'Base.aprx')
for n in ['finish','print_map']:run(root/'Final/Scripts',n,pro=True)

