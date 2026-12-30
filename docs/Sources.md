# Below Zero   /   Source register

Scope is European Netherlands only. All original geographic data remain separate from the display geometry. Retain the credits when sharing the poster. The private concept image is excluded.

## Terrain

Actueel Hoogtebestand Nederland, AHN4, 2020–2022 national acquisition cycle, bare-earth 5 m DTM. The M5 product excludes above-ground returns through the provider’s ground classification. Cells may still include engineered terrain and residual classification errors. The campaign is a mosaic of survey dates, not one observation date.

- [Programme](https://www.ahn.nl/ahn-4) and [products](https://www.ahn.nl/producten)
- [Product XML](https://basisdata.nl/hwh-ahn/ahn4/02b_DTM_5m/M5_AHN4_2020.xml), archived as metadata.xml. It identifies EPSG 28992 and 5709 and carries the Public Domain Mark. [TU Delft tile catalogue](https://geotiles.citg.tudelft.nl/tiles/html/04FN2.html) lists AHN4 as CC0. Credit AHN4 for provenance. The 2020 series record and national product definition establish the datum. Individual TIFFs can report only a local RD New horizontal name. No geoid conversion was applied.
- Source files use https://basisdata.nl/hwh-ahn/ahn4/02b_DTM_5m/M5_04FN2.zip with the sheet ID substituted. Fetch uses the redirected object store. The archived GeoTiles JavaScript contains the index, including alternate sheet identifiers. It is a lookup aid only. Keep the catalogue outside any public distribution.
- Original terrain archives occupy 4,425,250,488 bytes. Allow at least 20 GB free for an independent rebuild including the geodatabase and intermediates.

## National mask, islands and water

Statistics Netherlands (CBS), [Nieuw Bestand Bodemgebruik 2022 v1](https://geodata.cbs.nl/files/Bodemgebruik/NBBG2022/), publicatiebestand File Geodatabase. The local product.pdf documents class definitions. This edition covers the country in RD New. This project derives a new grid, water polygons, coastline and terrain classes. CBS did not endorse the derivative. Retain the citation and identify alterations under the [CBS reuse terms](https://www.cbs.nl/en-gb/over-ons/website/copyright), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) unless separately stated. Water classes describe land use at the source mapping scale. Small channels, marinas and mixed-use polygons may differ from an instantaneous shoreline.

## Locator and external check

[Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), 1:10m Admin 0 Countries, public domain. Clip to Europe before projection to ETRS89 / LAEA Europe, EPSG 3035. The Netherlands is highlighted separately. Do not use the locator for area measurements.

[PBL and Rijkswaterstaat-Waterdienst](https://www.pbl.nl/correctie-formulering-over-overstromingsrisico-nederland-in-ipcc-rapport) provide the 26% contextual comparison. Their flood-susceptibility figures describe a different question.
