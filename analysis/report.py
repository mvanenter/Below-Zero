import pandas as pd,numpy as np,json
from pathlib import Path
doc=Path('../07_Documentation')
r=json.load(open(doc/'result.json'));v=json.load(open(doc/'check.json'));t=pd.read_csv(doc/'tiles.csv');d=pd.read_csv(doc/'display.csv');g=pd.read_csv(doc/'resolutions.csv');a=r['km2']
assert v['negative']==t.below.sum()==r['counts'][3] and v['valid']==t.valid.sum()==r['counts'][2]
s=t.seam_median_abs_m.dropna()
p=r['percent']
f=open(doc/'Validation.md','w',encoding='utf8')
def line(x):print(x,file=f)
line(f"""# Below Zero   /   Analytical record

**{p:.3f}%** of valid European Dutch land observations are below 0 m NAP. This corresponds to **{a[3]:,.3f} km²** of {a[2]:,.3f} km². The Caribbean Netherlands is outside the grid. All areas are planar in Amersfoort / RD New.

## What was measured

Each 5 m cell contributes 25 m² if its centre belongs to a CBS NBBG 2022 land polygon and its AHN4 DTM observation is valid. The vector land area is {v['CBS_vector_land_km2']:,.3f} km². Rasterising it gives {a[0]:,.3f} km², a change of {a[0]-v['CBS_vector_land_km2']:+.3f} km². Excluded water and other codes ≥70 total {a[1]:,.3f} km² within the grid, including offshore areas. Codes outside the source coverage are zero and excluded.

Valid coverage is **{r['coverage']:.3f}%**. Missing land totals {r['missing_km2']:,.3f} km², including {t.loc[t.file.isna(),'land'].sum()/40000:,.3f} km² without an archive footprint. Terrain gaps were never assigned an elevation. If all missing land were above or below the threshold, respectively, the resulting whole-mask proportions would range from {100*a[3]/a[0]:.2f}% to {100*(a[3]+r['missing_km2'])/a[0]:.2f}%. These are bounds, not a confidence interval.

Mean terrain elevation is {r['mean']:.3f} m. Median is approximately {r['median_lower_mm_m']:.3f} m NAP, based on millimetre bins with less than 1 mm truncation. See frequency.csv for the 0.1 m distribution. Multiply counts by 0.000025 for square kilometres.

|Strict threshold (m NAP)|Analytical km²|Valid land %|Display km²|Change km²|
|---:|---:|---:|---:|---:|""")
for k in range(7):line(f'|{ -k}|{a[k+3]:,.3f}|{100*a[k+3]/a[2]:.4f}|{d.km2[k]:,.3f}|{d.delta_km2[k]:+.3f}|')
line(f"""
## Independent computation and quality checks

The 1,380 archive footprints were checked for unique origins, RD New identification, dimensions and grid alignment. analyse.py compared the strict cuts with cumulative counts in a separate millimetre histogram. verify.py read the ZIP members again and selected observations directly using source class codes and numerical limits. It counted {v['negative']:,} negative observations out of {v['valid']:,}. The totals also agree with tiles.csv. This checks arithmetic and reads independently while sharing the source terrain and land mask.

Finite land observations outside −15 to 350 m were rejected ({r['counts'][10]:,} samples). The retained range {t['min'].min():.3f} to {t['max'].max():.3f} m describes observations only. A raster extreme is unsuitable for assigning an official national low point. AHN ground classification removes most structures and vegetation. No independent building-footprint correction was applied. Artificial embankments and roads can be genuine terrain. Small channels, changes between survey dates, ground classification errors and missing returns can affect the result.

For {len(s)} tiles with adjoining valid cells, the median of tile-level median absolute differences across west and north seams was {s.median():.3f} m. The 95th percentile was {s.quantile(.95):.3f} m and the maximum was {s.max():.3f} m. This diagnostic includes genuine slopes. It does not independently establish vertical accuracy. The survey XML specifies RD New and NAP. Individual legacy TIFFs need the product metadata for vertical interpretation.

## Comparison

[PBL and Rijkswaterstaat](https://www.pbl.nl/correctie-formulering-over-overstromingsrisico-nederland-in-ipcc-rapport) reported 26% below sea level. The difference is {p-26:+.2f} percentage points. Their historical rounded figure does not specify the same terrain vintage, water mask and valid-cell denominator. The bounds above isolate the effect of missing observations. Differences cannot be attributed uniquely to subsidence or landscape change from this comparison. Dikes, pumps and hydraulic connections are outside this elevation analysis.

## Resolution test

|Grid|Below zero km²|Change km²|Horizontal transitions|Cell on paper|
|---|---:|---:|---:|---:|""")
for _,q in g[g.threshold==0].iterrows():line(f"|{q.metres:.0f} m|{q.majority_km2:,.2f}|{q.delta_km2:+.2f}|{q.horizontal_transitions:,.0f}|{q.metres/770:.3f} mm|")
line(f"""
The trials use at least half land and at least half the valid samples below the cut, with ties included. Transition counts indicate edge complexity and depend on grid spacing. All thresholds appear in resolutions.csv. At 300 dpi the 25 and 50 m grids are finer than a print pixel. The selected 100 m grid supports smoother edges. Its generalised contours differ from the binary trials because counts are smoothed before thresholding. The maximum area outside an immediate parent before geodatabase coordinate rounding was {d.outside_parent_m2.max():.6f} m². Cartographic areas are measured before overlaying the water symbols.

The display land uses a smoothed 45% land contour. The water overlay selects channels and enclosed gaps by a 15-cell closing operation, then traces smoothed water counts at 118 of 400 samples. Wide open sea and large lake interiors show through to the stock. Very small features and unresolved data gaps may merge with the paper base. Use the analytical data for local interpretation.
""")
line("""## Visible area and sensitivity

The saved File Geodatabase was read back in audit.py. All seven nested polygons pass the containment test after coordinate quantisation. A 3 cm inward tolerance on each parent prevents round-off slivers. This tolerance is about 0.00004 mm on the page. See visible.csv for the cumulative area remaining after excluding the display water layer.

The visible below-zero footprint is 8,908.27 km², 554.95 km² larger than the measured negative area. Majority assignment and smoothing can fill unobserved gaps, cover narrow raised edges and combine adjacent polders. At the deep end only 18.78 of the measured 25.56 km² remain visible below −6 m. Never digitise these sheets to estimate area. The smaller isolated hollows are particularly sensitive to this scale.

The frequency table includes 12,387 observations below −7 m, equivalent to 0.310 km². Even treating all those observations as errors would change the displayed proportion by less than 0.001 percentage point. This is a sensitivity check. The observations were retained. The largest seam median occurs on sheet 03HZ2, which contributes only 397 land cells. Small overlaps and steep banks warrant caution at local scale.
""")
