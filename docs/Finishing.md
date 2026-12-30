# Below Zero · Final A2 edition

**Melanie van Enter · Cartography & Spatial Analysis**

Open Project/Below Zero.aprx in ArcGIS Pro 3.5.3 Basic. In Catalog → Layouts, double-click Below Zero. Keep the extracted folder tree together. The map is fully local. No online basemap, credit, extension or external graphics editor is needed. Install Century Gothic and Segoe UI through a licensed Windows installation if absent.

## What changed

The national frame remains at 1:770,000 on 420 × 594 mm paper. The seven cumulative cuts, 1.5 mm maximum directional recess, upper-left light, outer silhouette, grain, inland water and 26.2% statistic are inherited from Sculptural. NAP is expanded to Normaal Amsterdams Peil in the existing footer note.

In Contents → Sculptural, select No terrain observation | 5 m. Its unique class 1 is now #E4DCCE at 100% opacity. This reduces contrast against #F3EFE6 ivory without allowing underlying terrain colours to show through. Missing terrain remains warmer than #BFCBD0 water. NoData 255 is transparent, so observed terrain remains visible. Keep nearest-neighbour sampling. Never smooth the mask or reassign gaps to zero. Above the highest cut, the drawing order from top to bottom is Paper fibres, Paper tooth, Inland water, No terrain observation, then the −6 m light edge. If you change the mask colour, update the No data key graphic as well.

The stored mask contains 68,117,726 missing land samples. A 300 dpi pixel covers approximately 65 m. Individual 5 m observations cannot all be resolved at national scale. Use Coverage.tif for local inspection. The headline percentage uses measured land only. Read Documentation/Validation.md for coverage exclusions and generalisation effects.

## Export and verify

1. Extract the ZIP to a short, writable local path. Close other instances of this project. Use Pro's Python Command Prompt and change to the extracted directory.
2. Run **python Scripts/print_map.py** to regenerate the web PNG, layered PDF and 4,961 × 7,016 PNG. It checks data references, extent scale, colour and page dimensions. The manual equivalent is Share → Export Layout, 300 dpi, whole page, Best quality, embedded fonts and Output as image disabled for PDF. Web resolution is 100 dpi.
3. From a separate empty scratch folder, run **python "FULL_PATH_TO_EXTRACTED_FOLDER/Scripts/print_map.py" --verify**. This writes Repeat.png in that scratch folder and compares it with the included A2 PNG. For an independent check use the unmodified supplied print before regenerating it. A different renderer, font installation or Pro version can change pixel output. If a frame is empty, discard that export, check the local links and run again in a fresh Pro process. A broken-source check alone cannot guarantee rendering.
4. To recreate the finishing pass, copy Project/Base.aprx, Paper.gdb and Coverage.tif into a fresh Project folder with an empty Layers directory. Copy Scripts next to Project. Run **python Scripts/finish.py**, then **python Scripts/print_map.py**. Base.aprx is a copy of the previous Sculptural edition. Keep the original delivery intact.

The public-ready source folder contains the full analytical build chain separately. The portable edition uses the already computed project data. Raw AHN and CBS source archives and the supplied concept are excluded. No physical print proof has been made.
