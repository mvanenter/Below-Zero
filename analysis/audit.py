import geopandas as g,shapely as s,json,csv
from pathlib import Path
db='../03_Geodatabase/Paper.gdb'
doc=Path('../07_Documentation')
def get(name):
 a=g.read_file(db,layer=name).geometry.values
 print(name,len(a),sum(~s.is_valid(a)))
 return s.union_all(s.make_valid(a))
par=get('Land');water=get('Water')
stats=json.load(open(doc/'result.json'))
w=csv.writer(open(doc/'visible.csv','w',newline=''))
w.writerow(['threshold','exposed_km2','delta_km2','outside_parent_m2'])
for k in range(7):
 a=get('Cut'+str(k));q=s.difference(a,water).area/1e6
 w.writerow([-k,q,q-stats['km2'][3+k],s.difference(a,par).area])
 par=a
