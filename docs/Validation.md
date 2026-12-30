# Below Zero   /   Analytical record

**26.167%** of valid European Dutch land observations are below 0 m NAP. This corresponds to **8,353.318 km²** of 31,923.090 km². The Caribbean Netherlands is outside the grid. All areas are planar in Amersfoort / RD New.

## What was measured

Each 5 m cell contributes 25 m² if its centre belongs to a CBS NBBG 2022 land polygon and its AHN4 DTM observation is valid. The vector land area is 33,625.999 km². Rasterising it gives 33,626.033 km², a change of +0.034 km². Excluded water and other codes ≥70 total 15,873.967 km² within the grid, including offshore areas. Codes outside the source coverage are zero and excluded.

Valid coverage is **94.936%**. Missing land totals 1,702.943 km², including 10.117 km² without an archive footprint. Terrain gaps were never assigned an elevation. If all missing land were above or below the threshold, respectively, the resulting whole-mask proportions would range from 24.84% to 29.91%. These are bounds, not a confidence interval.

Mean terrain elevation is 9.876 m. Median is approximately 3.471 m NAP, based on millimetre bins with less than 1 mm truncation. See frequency.csv for the 0.1 m distribution. Multiply counts by 0.000025 for square kilometres.

|Strict threshold (m NAP)|Analytical km²|Valid land %|Display km²|Change km²|
|---:|---:|---:|---:|---:|
|0|8,353.318|26.1670|9,115.499|+762.181|
|-1|4,999.790|15.6620|5,466.480|+466.689|
|-2|2,806.442|8.7913|3,028.186|+221.743|
|-3|2,033.040|6.3686|2,251.393|+218.353|
|-4|1,198.770|3.7552|1,321.663|+122.894|
|-5|215.809|0.6760|208.255|-7.553|
|-6|25.557|0.0801|18.943|-6.614|

## Independent computation and quality checks

The 1,380 archive footprints were checked for unique origins, RD New identification, dimensions and grid alignment. analyse.py compared the strict cuts with cumulative counts in a separate millimetre histogram. verify.py read the ZIP members again and selected observations directly using source class codes and numerical limits. It counted 334,132,736 negative observations out of 1,276,923,604. The totals also agree with tiles.csv. This checks arithmetic and reads independently while sharing the source terrain and land mask.

Finite land observations outside −15 to 350 m were rejected (0 samples). The retained range -12.288 to 322.447 m describes observations only. A raster extreme is unsuitable for assigning an official national low point. AHN ground classification removes most structures and vegetation. No independent building-footprint correction was applied. Artificial embankments and roads can be genuine terrain. Small channels, changes between survey dates, ground classification errors and missing returns can affect the result.

For 1322 tiles with adjoining valid cells, the median of tile-level median absolute differences across west and north seams was 0.034 m. The 95th percentile was 0.108 m and the maximum was 0.917 m. This diagnostic includes genuine slopes. It does not independently establish vertical accuracy. The survey XML specifies RD New and NAP. Individual legacy TIFFs need the product metadata for vertical interpretation.

## Comparison

[PBL and Rijkswaterstaat](https://www.pbl.nl/correctie-formulering-over-overstromingsrisico-nederland-in-ipcc-rapport) reported 26% below sea level. The difference is +0.17 percentage points. Their historical rounded figure does not specify the same terrain vintage, water mask and valid-cell denominator. The bounds above isolate the effect of missing observations. Differences cannot be attributed uniquely to subsidence or landscape change from this comparison. Dikes, pumps and hydraulic connections are outside this elevation analysis.

## Resolution test

|Grid|Below zero km²|Change km²|Horizontal transitions|Cell on paper|
|---|---:|---:|---:|---:|
|25 m|8,720.60|+367.28|1,316,294|0.032 mm|
|50 m|8,819.51|+466.19|362,478|0.065 mm|
|100 m|8,906.93|+553.61|102,032|0.130 mm|

The trials use at least half land and at least half the valid samples below the cut, with ties included. Transition counts indicate edge complexity and depend on grid spacing. All thresholds appear in resolutions.csv. At 300 dpi the 25 and 50 m grids are finer than a print pixel. The selected 100 m grid supports smoother edges. Its generalised contours differ from the binary trials because counts are smoothed before thresholding. The maximum area outside an immediate parent before geodatabase coordinate rounding was 0.000000 m². Cartographic areas are measured before overlaying the water symbols.

The display land uses a smoothed 45% land contour. The water overlay selects channels and enclosed gaps by a 15-cell closing operation, then traces smoothed water counts at 118 of 400 samples. Wide open sea and large lake interiors show through to the stock. Very small features and unresolved data gaps may merge with the paper base. Use the analytical data for local interpretation.

## Visible area and sensitivity

The saved File Geodatabase was read back in audit.py. All seven nested polygons pass the containment test after coordinate quantisation. A 3 cm inward tolerance on each parent prevents round-off slivers. This tolerance is about 0.00004 mm on the page. See visible.csv for the cumulative area remaining after excluding the display water layer.

The generalised below-zero footprint after the Water layer and before the missing-observation overlay is 8,908.27 km², 554.95 km² larger than the measured negative area. Majority assignment and smoothing can fill unobserved gaps, cover narrow raised edges and combine adjacent polders. At the deep end only 18.78 of the measured 25.56 km² remain in that display geometry below −6 m. Never digitise these sheets to estimate area. The smaller isolated hollows are particularly sensitive to this scale.

The frequency table includes 12,387 observations below −7 m, equivalent to 0.310 km². Even treating all those observations as errors would change the displayed proportion by less than 0.001 percentage point. This is a sensitivity check. The observations were retained. The largest seam median occurs on sheet 03HZ2, which contributes only 397 land cells. Small overlaps and steep banks warrant caution at local scale.

