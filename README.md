# Below Zero

**The Netherlands · Elevation relative to Normaal Amsterdams Peil**

[A2 print PDF](https://github.com/mvanenter/Below-Zero/releases/download/v1.0.0/Below-Zero-A2.pdf) · [300 dpi PNG](https://github.com/mvanenter/Below-Zero/releases/download/v1.0.0/Below-Zero-300dpi.png) · [Editable ArcGIS project](https://github.com/mvanenter/Below-Zero/releases/download/v1.0.0/Below-Zero-ArcGIS-Pro.zip) · [All v1.0.0 assets](https://github.com/mvanenter/Below-Zero/releases/tag/v1.0.0)

![National elevation poster](preview/Below-Zero.png)

Melanie van Enter · Cartography & Spatial Analysis

The 5 m AHN4 analysis found **26.2%** of measured land in the European Netherlands below NAP. The calculation excludes open water and missing observations. Valid terrain covers 94.94% of the CBS land mask. Negative elevation alone does not predict flooding.

[Methods and validation](docs/Validation.md) · [Sources and attribution](docs/Sources.md) · [ArcGIS Pro tutorial](docs/Tutorial.md) · [Export instructions](docs/Finishing.md) · [Reproducibility limits](docs/Limitations.md) · [Print verification](docs/Print-check.md)

## Cartography

The final ArcGIS Pro Basic layout uses nested cuts, five overlapping inner shadow strips, light edges and a maximum 1.5 mm recess. Cool grey-blue indicates inland water. Warm grey indicates unobserved land. The editable display geometry is independent of the analytical counts. ArcGIS Pro exports the layered PDF and PNG directly. The separate print master embeds the approved PNG losslessly at A2 size.

## Reproduce the project

Use Windows, ArcGIS Pro 3.5.3 Basic with a valid local licence, Century Gothic and Segoe UI. Create a separate Python 3.13 environment for the open GIS packages. Keep the Esri environment unchanged. Allow at least 20 GB of working space. Use a fresh path for every build.

~~~powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r analysis\requirements.txt
.\.venv\Scripts\python.exe rebuild.py C:\GIS\BelowZeroBuild --sources C:\GIS\BelowZeroSources
~~~

The source folder should contain the 1,380 M5 terrain ZIPs listed in docs/check.csv, NBBG.zip and ne_10m_admin_0_countries.zip. Omit --sources to request the archives from their original public endpoints. Availability and versions can change. Pass --pro with the full path to the ArcGIS Pro Python executable if it is installed elsewhere. The wrapper calls each interpreter separately, checks the archived totals and stops on errors. The build stages have been run locally. A complete fresh network rebuild with this wrapper has not been tested.

|Folder|Purpose|
|---|---|
|analysis|Land mask, tile counts, independent check, display trials and earlier project|
|sculptural|Gap mask, shadow strips and Sculptural layout|
|final|Final colour, footer, export and reproduction check|
|docs|Source register, archived measurements and cartographic notes|
|preview|Direct ArcGIS Pro web export|

The final build writes Final/Project/Below Zero.aprx and Final/Artwork. If using the separate portable ZIP, start with its README. This source tree excludes GIS project binaries, raw downloads, private reference imagery and local caches.

## Rights

Credit AHN4, Statistics Netherlands (CBS) NBBG 2022 and Natural Earth. Source terms are documented in the [register](docs/Sources.md). The author has not assigned a redistribution licence to the original artwork or code. Third-party source rights remain with their respective providers.
