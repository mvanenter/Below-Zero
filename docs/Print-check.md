# Print verification · v1.0.0

The approved PNG is 4,961 × 7,016 pixels with a fully opaque alpha channel. Its SHA-256 is a365f674163519ac32e6962f1874aa318272d51a3b5b39764f048e18ab9c2a09.

**Below-Zero-A2.pdf** is a single portrait page, 420 × 594 mm, with no bleed or printer marks. The image is embedded as a lossless RGB stream without resampling. At 300 dpi Poppler rendered the master to the same dimensions and all 34,806,376 RGB pixels matched the approved PNG. Print at actual size. No physical paper or press colour proof has been performed. No CMYK conversion or PDF/X certification is claimed.

**Below-Zero-ArcGIS.pdf** is the original layered ArcGIS Pro export. Independent rendering of its fine lines, raster and transparency differs from the approved pixel grid. Use the print master for visual fidelity and the project for editing.

To build the print wrapper from the approved file with Python and Pillow, run:

~~~sh
python final/print_master.py Below-Zero-300dpi.png Below-Zero-A2.pdf
pdftoppm -singlefile -r 300 -png Below-Zero-A2.pdf proof
python -c "from PIL import Image,ImageChops; assert ImageChops.difference(Image.open('Below-Zero-300dpi.png').convert('RGB'), Image.open('proof.png').convert('RGB')).getbbox() is None"
~~~

The wrapper deliberately rejects a different source hash. A new render from another computer may look correct but have different PNG encoding or font rasterisation.
