"""Lossless A2 wrapper for the frozen, fully opaque RGB artwork. Requires Pillow."""
import hashlib,sys,zlib
from pathlib import Path
from PIL import Image
expected='a365f674163519ac32e6962f1874aa318272d51a3b5b39764f048e18ab9c2a09'
source,out=map(Path,sys.argv[1:3])
assert hashlib.sha256(source.read_bytes()).hexdigest()==expected
img=Image.open(source)
assert img.size==(4961,7016) and img.getchannel('A').getextrema()==(255,255)
rgb=img.convert('RGB').tobytes()
w,h=[f'{i*72/25.4:.8f}' for i in (420,594)]
data=zlib.compress(rgb,9)
stream=f'q {w} 0 0 {h} 0 0 cm /Poster Do Q'.encode()
pdf=bytearray(b'%PDF-1.7\n%\xe2\xe3\xcf\xd3\n')
offsets=[]
def add(obj):
 offsets.append(len(pdf))
 pdf.extend(f'{len(offsets)} 0 obj\n'.encode()+obj+b'\nendobj\n')
add(b'<< /Type /Catalog /Pages 2 0 R >>')
add(b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>')
add(f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {w} {h}] /TrimBox [0 0 {w} {h}] /Resources << /XObject << /Poster 4 0 R >> >> /Contents 5 0 R >>'.encode())
add(f'<< /Type /XObject /Subtype /Image /Width 4961 /Height 7016 /ColorSpace /DeviceRGB /BitsPerComponent 8 /Interpolate false /Filter /FlateDecode /Length {len(data)} >>\nstream\n'.encode()+data+b'\nendstream')
add(f'<< /Length {len(stream)} >>\nstream\n'.encode()+stream+b'\nendstream')
add(b'<< /Title (Below Zero - The Netherlands) /Author (Melanie van Enter) >>')
x=len(pdf)
pdf.extend(b'xref\n0 7\n0000000000 65535 f \n')
for off in offsets:pdf.extend(f'{off:010} 00000 n \n'.encode())
pdf.extend(f'trailer\n<< /Size 7 /Root 1 0 R /Info 6 0 R >>\nstartxref\n{x}\n%%EOF\n'.encode())
out.write_bytes(pdf)
assert zlib.decompress(out.read_bytes().split(b'stream\n',1)[1])==rgb
print('Verified embedded RGB',hashlib.sha256(rgb).hexdigest())
