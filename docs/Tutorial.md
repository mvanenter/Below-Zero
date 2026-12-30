# Below Zero   /   ArcGIS Pro Basic tutorial

Open Project/Below Zero.aprx in ArcGIS Pro 3.5.3 Basic and choose Catalog → Layouts → Below Zero. Work on a copy. The final map is named Sculptural. The comparison layouts mentioned below are in Project/Base.aprx. Keep Coverage.tif and Paper.gdb together with the projects. Use the final project for the approved colours and footer.

## 1   Preserve the original page

**Pro Basic** · Duplicate the map and layout before experimenting. In the main frame select the new map. Check centre 155000 E, 462000 N, scale 1:770,000, zero rotation, RD New. The 396 × 423 mm frame begins 12 mm from the left and 85 mm above the bottom of the A2 page. Leave the locator alone.

Keep all nine Cast layers beneath Land. Nearest to farthest, they use #493B2A at 16, 12, 10, 8, 7, 5, 4, 3 and 2% opacity. Their original lower-right offsets remain unchanged.

**Pro Basic** · Select a layer → Symbology → Single Symbol → click the patch → Properties → Layers. Set the solid fill to 100% opacity. In Layout Contents select the corresponding Swatch graphic and change its fill under Format Graphic Element. The manual key needs updating with any palette change. Use Layers/*.lyrx to restore the saved treatments.

|Sheet|Colour|
|---|---|
|Raised land|#F3EFE6|
|Below 0 m|#D6E9EB|
|Below −1 m|#A8D2DE|
|Below −2 m|#69ACCB|
|Below −3 m|#347FAA|
|Below −4 m|#185883|
|Below −5 m|#0A395F|
|Below −6 m|#041F37|
|Inland water|#BFCBD0|
|No observation|#E4DCCE|

## 2   Cut the recessed edge

**Python GIS processing** · strips.py splits Cut0 through Cut6 into individual polygons, retaining holes. Multiply the requested width in mm by 770 to obtain 770, 1,155 or 1,540 m. For each polygon of area A and perimeter P cap the width at 1.1 × A/P. This limits darkening on small cutouts. A narrow neck attached to a large feature can still receive a wider shadow.

Shift a copy of the polygon by +d/√2 east and −d/√2 north. Subtract the copy from the unshifted polygon. The remaining strip sits inside the upper-left edge. Repeat for 9%, 26%, 49%, 74% and 100% of the capped distance d. The strips overlap, concentrating shade against the cut wall.

**Pro Basic** · Draw these layers in table order, bottom first. The values in the final column are the Transparency settings on the Feature Layer ribbon.

|Example for the first cut|Appearance|Transparency|
|---|---|---:|
|Cut0|Pale blue with 0.36 pt #FFFCF2 edge plus 0.144 pt white stroke|0%|
|R0S1155x5|#021D33 at full width|94%|
|R0S1155x4|Same colour at 74% width|91%|
|R0S1155x3|Same colour at 49% width|87%|
|R0S1155x2|Same colour at 26% width|83%|
|R0S1155x1|Same colour at 9% width|78%|
|R0Wall|Warm thickness #EDE0C7|47%|
|R0Lip|Illuminated edge #FFFCF5|38%|

Set the strips to no outline. The wall uses a 68 m inward strip on the shaded side. The lip reverses the shift and uses 118 m on the lit side. Both widths are capped at 0.1 × A/P. Inspect the fill’s two strokes under Properties → Structure. Place the fine white stroke above the ivory stroke. Draw Cut1 over this entire stack. Repeat through Cut6, substituting the cut number in each name. The optional simplified layers start with E.

## 3   Separate gaps, water and grain

**Python** · coverage.py reads original ZIPs and the CBS mask in windows. Mark land where AHN is masked, non-finite or outside the earlier −15 to 350 m range. Check each tile against its archived land count minus valid count. Read back the raster and verify all 68,117,726 missing cells (1,702.94315 km²). Class 1 marks missing observations. pack.py converts transparent zero in the intermediate mask to NoData 255 in Coverage.tif, using non-sparse tiles and nearest-neighbour pyramids. A measured zero elevation remains valid.

**Pro Basic** · Place Coverage.tif immediately below Inland water and above the −6 m light edge. Use its embedded colour map with nearest-neighbour resampling. Check the stack manually after adding a raster because Pro can place it beneath the opaque Land layer. The builder verifies this order. Draw Water above it with the cool grey-blue fill and 0.28 pt #67818F edge. Large open water outside the silhouette shows the background. A generalised bank may cover part of the mask. The old comparison layout retains its original treatment. At 300 dpi each poster pixel spans about 65 m. Inspect the 5 m layer at source resolution for local checks.

Draw Tooth above Water in #745D48 at 95% transparency. Place Grain at the top in white at 89% transparency. Toggle both editable polygon layers at print scale. They should be barely visible.

## 4   Compare the optional outline

**Python** · Simplify each sheet with topology preservation at 87 m (0.113 mm on paper). Intersect with the parent inset by 0.035 m to avoid rounding slivers. Read back and check containment. Geometry.csv reports the area, vertex count and area outside the parent for each cut. Symmetric difference measures both additions and losses. The last column subtracts the Water overlay only. The analytical grids and the 26.2% figure remain unchanged.

The Regional layout in Base.aprx illustrates the earlier shadow trials. Its mask colour predates the final refinement.

## 5   Export from Pro

**Pro Basic** · Share → Export Layout → PDF. Use 300 dpi, Best image quality and embedded fonts. Keep Output as image off. Export the whole page to opaque PNG at 300 dpi for 4,961 × 7,016 pixels. Export the Widths layout from Base.aprx and print it at 100% without fitting to paper, using a selection if necessary. The enlarged regional sheet scales up the shadows with the geography.

For another scale regenerate all offsets and update the key. For the original analysis see [Validation](Validation.md).

---




## 6   Ground data and verification

Before styling, use analysis/mask.py to rasterise CBS land use by cell centre in Amersfoort / RD New. In analysis/analyse.py, exclude water, outside cells, non-finite observations, declared NoData and implausible values. Use strict comparisons at 0, −1, −2, −3, −4, −5 and −6 m NAP. Each valid 5 m cell represents 25 m². A cell at exactly −2 m enters the first two cuts. The cumulative areas overlap, so never sum them. Run verify.py against the original ZIP members as an independent arithmetic check.

Use reduce.py to compare 25, 50 and 100 m grids. In paper.py smooth each count and the denominator separately at 1.35 cells on the 100 m grid. Divide using a denominator floor of 175 observations per 400-cell block. Trace the 0.5 contour and simplify at 55 m. Remove polygons below 0.12 km², or 0.04 km² on the deepest two sheets. Intersect each child with its parent inset by 3 cm to prevent storage-rounding slivers. Use audit.py to check containment. These are display choices only.

## 7   Match the approved print

Keep the original mask geometry. Apply #E4DCCE at full opacity to class 1 and to the No data key graphic. Set the note to “NAP = Normaal Amsterdams Peil. Elevation relative to NAP does not represent flood extent.” See final/finish.py for these two style edits. The layered PDF can render fine details differently between viewers. The A2 print master preserves the approved RGB pixels. See [print verification](Print-check.md).
