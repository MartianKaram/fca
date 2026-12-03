# re-centre question papers supplied with print margins onto plain A4
import glob
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject
for f in [f for d in ('s19.*','j20.*','n20.*','j21.*','u21.*','n21.*','j22.*','u22.*','j23.*','u23.*','n23.*','u24.*','n24.*','u25.*','m25.*','u26.*','m26.*','n25.*') for f in glob.glob(d+'/Question-paper/*.pdf')]:
    r=PdfReader(f)
    if float(r.pages[0].mediabox.width)<620: continue
    w=PdfWriter()
    for pg in r.pages:
        pg=w.add_page(pg); mb=pg.mediabox
        dx=float(mb.left)+(float(mb.width)-595.28)/2; dy=float(mb.bottom)+(float(mb.height)-841.89)/2
        pg.add_transformation(Transformation().translate(-dx,-dy))
        box=RectangleObject([0,0,595.28,841.89])
        for k in ('mediabox','cropbox','trimbox','bleedbox','artbox'): setattr(pg,k,box)
    w.write(f); print('normalised',f.split('/')[-1])
