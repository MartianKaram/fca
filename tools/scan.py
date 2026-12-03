# Some January 2019 question pages are pictures with no text layer.
# Supply the positions the cropper needs (read from the page images, in points).
import pdfplumber,re
def W(t,x0,top,x1,bottom): return {'text':t,'x0':x0,'top':top,'x1':x1,'bottom':bottom}
def num(n,top=62): return W(str(n),42.3,top,48 if n<10 else 53,top+9)
def tot(q,m,top): return W(f'(Total for Question {q} is {m} marks)',341,top,515,top+12)
def lab(c,top): return W(f'({c})',61,top,73,top+11)
def mk(v,top): return W(f'({v})',496,top,508,top+11)
PAGES={
 ('1H',5):[lab('c',436),mk(2,451),tot(2,6,475)],
 ('1H',6):[num(3),tot(3,4,726)],
 ('2H',11):[num(10),tot(10,3,617)],
 ('1HR',9):[num(7),tot(7,3,612)],
 ('1HR',12):[num(10),tot(10,3,683)],
 ('1HR',20):[num(17),lab('a',309),mk(2,771)],
 ('2HR',18):[num(18,64),lab('a',392),mk(2,475),lab('b',531),mk(2,650),tot(18,4,676)],
}
_w=pdfplumber.page.Page.extract_words; _l=pdfplumber.page.Page.extract_text_lines
def _find(pg):
    name=str(getattr(pg.pdf.stream,'name',''))
    if 'Questionpaper' not in name or 'January2019' not in name: return None
    paper=name.split('Paper')[-1].split('-')[0]
    return PAGES.get((paper,pg.page_number))
pdfplumber.page.Page.extract_words=lambda self,*a,**k: v if (v:=_find(self)) else _w(self,*a,**k)
pdfplumber.page.Page.extract_text_lines=lambda self,*a,**k: v if (v:=_find(self)) else _l(self,*a,**k)

# June 2019: some letters are stored as unnamed glyphs "(cid:N)"; the real character is N+29.
_fw,_fl=pdfplumber.page.Page.extract_words,pdfplumber.page.Page.extract_text_lines
def _decode(pg,items):
    if 'June2019' not in str(getattr(pg.pdf.stream,'name','')): return items
    fix=lambda t:re.sub(r'\(cid:(\d+)\)',lambda m:chr(int(m.group(1))+29) if 3<=int(m.group(1))<98 else m.group(0),t)
    return [dict(w,text=fix(w['text'])) for w in items]
pdfplumber.page.Page.extract_words=lambda self,*a,**k:_decode(self,_fw(self,*a,**k))
pdfplumber.page.Page.extract_text_lines=lambda self,*a,**k:_decode(self,_fl(self,*a,**k))
