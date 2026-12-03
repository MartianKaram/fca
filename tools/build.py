import os
import io
import pdfplumber,glob,re,os,io,zlib,struct,base64,json,subprocess,tempfile,difflib,sys
import numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(__file__)); import scan
from classes import C,UNITS,NO_STEM,HAS_STEM,EXTRA,SERIES,ADJ,GIVEN
Z=glob.glob('zip.*')[0]; OUT='/home/claude/exam-builder/data'; S=300/72
SESSION,KEY,YEAR='June 2018','2018-06',2018
def render(pdf,i):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm','-r','300','-gray','-f',str(i+1),'-l',str(i+1),'-png','-singlefile',pdf,d+'/p'],check=True)
        return np.array(Image.open(d+'/p.png').convert('L'))
def png(a):
    h,w=a.shape; q=((a.astype(np.uint16)*15+127)//255).astype(np.uint8)
    if w%2: q=np.pad(q,((0,0),(0,1)),constant_values=15)
    packed=(q[:,0::2]<<4)|q[:,1::2]
    raw=np.hstack([np.zeros((h,1),np.uint8),packed]).tobytes()
    ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    b=b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,4,0,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b'')
    return [w,h,base64.b64encode(b).decode()]
def unpng(im):
    return np.array(Image.open(io.BytesIO(base64.b64decode(im[2]))).convert('L'))
def vtrim(a,pad=14):
    r=np.where((a<200).sum(1)>0)[0]
    if len(r)==0: return None,0
    top=max(0,r[0]-pad); return a[top:min(len(a),r[-1]+pad)],top
def cut(img,x0,y0,x1,y1): return img[int(y0*S):int(y1*S),int(x0*S):int(x1*S)].copy()

def rules(a):
    # only the page's own box border at the very top; graph and table lines must stay
    dark=a[:int(7*S)]<200
    for r in np.where(dark.sum(1)>0.85*a.shape[1])[0]: a[max(0,r-1):r+2]=255
    for r in np.where((a[:int(3*S)]<250).sum(1)>0.5*a.shape[1])[0]: a[r]=255
    c=int(5*S); a[:int(7*S),:c]=255; a[:int(7*S),-c:]=255   # rounded corners of that box
    return a

def questions(pdf):
    p=pdfplumber.open(pdf); res={}; q=1; segs=[]; num=None
    for i,pg in enumerate(p.pages):
        if i==0: continue
        lines=pg.extract_text_lines()
        tot=[(l['top'],l['bottom'],int(m.group(1)),int(m.group(2))) for l in lines if (m:=re.search(r'Total for Question\s+(\d+)\s+is\s+(\d+)\s+mark',l['text']))]
        words=pg.extract_words()
        nums=[w for w in words if 36<w['x0']<52 and w['text']==str(q) and w['top']<780]
        if q==1 and not nums: continue
        if not tot and any('BLANK PAGE' in l['text'] for l in lines): continue
        if KEY>='2022' and not tot and any('Turn over for' in l['text'] for l in lines) and len([w for w in words if w['top']<780])<16: continue   # notice-only page
        y=37
        if q==1: y=nums[0]['top']-8
        while True:
            t=[t for t in tot if t[2]==q]
            end=t[0][0]-6 if t else 786
            n=[w for w in words if 36<w['x0']<52 and w['text']==str(q) and y-4<w['top']<end]
            if n: num=(i,n[0])
            if not (y>700 and not t and not n): segs.append((i,y,end))
            if not t: break
            res[q]={'marks':t[0][3],'segs':segs,'num':num}; segs=[]; y=t[0][1]+8; q+=1
            nt=[l['top']-2 for l in lines if 'Turn over for' in l['text']] if KEY>='2022' else []
            if y>760 or not any(w['top']>y and w['top']<780 and 36<w['x0']<550 and not any(abs(w['top']-t)<14 for t in nt) for w in words): break
    # part labels and printed part marks
    for n,v in res.items():
        L=[]; M=[]
        for i,y0,y1 in v['segs']:
            for w in p.pages[i].extract_words():
                if not (y0-2<w['top']<y1): continue
                if re.match(r'^\([a-h]\)(\s|$)',w['text']) and w['x0']<80:
                    if len(w['text'])>3: w=dict(w,text=w['text'][:3],x1=w['x0']+12.5)   # label glued to the following words
                    L.append((i,w['top'],w,w['text'][1]))
                if re.match(r'^\(\d\)$',w['text']) and w['x0']>440: M.append((i,w['bottom'],int(w['text'][1])))
        v['labels']=sorted(L,key=lambda x:x[:2]); v['pm']=sorted(M)
    return res

def pieces(pdf,v,ranges,cache,relabel):
    """crop the given (start,end) positions of a question; returns images with number/label positions"""
    out=[]
    n_i,nw=v['num']; letter=0
    for A,B in ranges:
        for i,y0,y1 in v['segs']:
            a0,a1=max((i,y0),A),min((i,y1),B)
            if a0[0]!=i or a1[0]!=i or a1[1]-a0[1]<4: continue
            if i not in cache: cache[i]=render(pdf,i)
            img=cache[i].copy()
            def wipe(w): img[int((w['top']-1.5)*S):int((w['bottom']+1.5)*S),int((w['x0']-1.5)*S):int((w['x1']+1.5)*S)]=255
            if i==n_i: wipe(nw)
            labs=[l for l in v['labels'] if l[0]==i and a0[1]-3<l[1]<a1[1]]
            if relabel:
                for l in labs: wipe(l[2])
            crop=cut(img,39,a0[1],556,a1[1])
            if a0[1]<45: crop=rules(crop)
            t,top=vtrim(crop)
            if t is None: continue
            keep=crop[top:] if a1[1]<y1+1 else t
            info={'a':keep,'y':a0[1]+top/S}
            if relabel: info['l']=[[int((l[2]['x0']-39)*S),max(0,int((l[1]-info['y'])*S)),l[3]] for l in labs]
            out.append(info)
    return out

def markscheme(pdf,count,extra,split):
    p=pdfplumber.open(pdf); first=None; col=None
    def hdrfind(p):
        for i,pg in enumerate(p.pages):
            w=pg.extract_words()
            h=[x for x in w if x['text'] in('Question','Q')]
            if h and any(x['text']=='Working' for x in w): return i,h[0]
        return None,None
    first,hw=hdrfind(p); src=p; srcpdf=pdf
    if first is None:   # no header row in this mark scheme: borrow the column header from a sibling paper of the same session
        for f_ in sorted(glob.glob(os.path.dirname(pdf)+'/*.pdf')):
            if f_==pdf or 'Paper1F' in f_ or 'Paper2F' in f_ or 'Unit1F' in f_ or 'Unit2F' in f_: continue
            q_=pdfplumber.open(f_); i_,h_=hdrfind(q_)
            if i_ is not None: src,srcpdf,first_h,hw=q_,f_,i_,h_; break
        first=next(i for i,pg in enumerate(p.pages) if pg.width>pg.height and len([e for e in pg.edges if e['orientation']=='v' and e['height']>8])>3)
    else: first_h=first
    pg=src.pages[first_h]
    V=sorted({round(e['x0']) for e in pg.edges if e['orientation']=='v' and e['height']>8})
    left=max(v for v in V if v<hw['x0']); col=min(v for v in V if v>hw['x1']-1); right=max(V)
    H=sorted({round(e['top'],1) for e in pg.edges if e['orientation']=='h' and e['x0']<=left+6 and e['width']>20})
    htop=max(y for y in H if y<=hw['top']+1); hbot=min(y for y in H if y>=hw['bottom']-1)
    head=png(cut(render(srcpdf,first_h),left-1,htop-.2,right+1,hbot+1))
    pages=[]; starts=[]; q=1
    for i in range(first,len(p.pages)):
        if i+1 in extra: continue
        pg=p.pages[i]; w=pg.extract_words()
        hs=[e for e in pg.edges if e['orientation']=='h' and e['width']>20]
        vs=[e for e in pg.edges if e['orientation']=='v' and e['height']>8]
        if not hs or not vs or pg.width<pg.height: continue
        L=min(e['x0'] for e in vs); R=max(e['x0'] for e in vs)
        if KEY>='2023':   # ignore a single stray vertical mark left of the table
            cn={}
            for e in vs: cn[round(e['x0'])]=cn.get(round(e['x0']),0)+1
            ok_=[e['x0'] for e in vs if cn[round(e['x0'])]>=2]
            if ok_: L=min(ok_); vs=[e for e in vs if e['x0']>=L-1]
        if R-L<500: continue
        top=min(e['top'] for e in hs); bot=max(max(e['top'] for e in hs),max(e['bottom'] for e in vs))
        c=min([e['x0'] for e in vs if e['x0']>L+25] or [L+60])
        hdr=sorted([x for x in w if x['text'] in('Question','Q','Qu') and x['x0']<c and (x['text']=='Question' or KEY<'2022' or any(y_['text'] in('Working','Answer','Mark','Notes') and abs(y_['top']-x['top'])<4 for y_ in w))],key=lambda x:x['top'])
        # some mark schemes give every question its own table, so a page can hold several header rows
        tables=[]
        if KEY>='2021' and len(hdr)>1 and any(hdr[k+1]['top']-hdr[k]['top']>20 for k in range(len(hdr)-1)):
            for k,h_ in enumerate(hdr):
                lim=hdr[k+1]['top']-6 if k+1<len(hdr) else 9999
                inside=[e['top'] for e in hs if h_['bottom']-1<=e['top']<lim]
                if inside: tables.append((min(inside),max(inside) if k+1<len(hdr) else bot))
            lead=[e['top'] for e in hs if e['top']<hdr[0]['top']-12]   # rows carried over from the page before
            if lead and max(lead)-min(lead)>6: tables.insert(0,(min(lead),max(lead)))
        elif [h_ for h_ in hdr if h_['top']<130]:
            below=[e['top'] for e in hs if e['top']>=[h_ for h_ in hdr if h_['top']<130][-1]['bottom']-1]
            if below: top=min(below)
        for top,bot in (tables or [(top,bot)]):
            if KEY=='2025-06M' and 'Unit2H-' in pdf and q==19 and i==18: starts.append((19,len(pages),top,top+10)); q+=1   # question number missing in this mark scheme
            for x in sorted([x for x in w if x['x0']<c and top-2<x['top']<bot],key=lambda x:x['top']):
                m=re.match(r'^(\d+)',x['text'])
                if q==24 and KEY=='2023-06' and 'Paper2HR' in pdf and x['text']=='4': m=re.match(r'^(4)',x['text']); m=type('M',(),{'group':lambda self,i:'24'})()
                if m and int(m.group(1))==q:
                    above=[e['top'] for e in hs if e['top']<=x['top']+1.5 and e['x0']<=x['x0']+3]
                    prevb=starts[-1][3] if starts and starts[-1][1]==len(pages) else top-3
                    above=[y_ for y_ in above if y_>=prevb]
                    starts.append((q,len(pages),max(above) if above else x['top']-3,x['bottom'])); q+=1
            pages.append((i,L,R,top,bot))
    assert len(starts)==count,(pdf,len(starts),count,[(s_[0],s_[1]) for s_ in starts],[(a_[0],round(a_[3]),round(a_[4])) for a_ in pages])
    res={}; cache={}
    def piece(j,a0,a1,n):
        i,L,R,top,bot=pages[j]
        if i not in cache: cache[i]=render(pdf,i)
        img=cache[i].copy(); pos=[]; labs=[]
        if KEY>='2022':   # nothing after the last "Total ... marks" row belongs to this question
            ws_=p.pages[i].extract_words(); tt_=[x for x in ws_ if x['text']=='Total' and a0<x['top']<a1 and any(y['text']=='marks' and abs(y['top']-x['top'])<3 for y in ws_)]
            if tt_:
                ln_=[e['top'] for e in p.pages[i].edges if e['orientation']=='h' and e['width']>20 and e['top']>tt_[-1]['bottom']-1]
                if ln_ and min(ln_)<a1: a1=min(ln_)
        for x in p.pages[i].extract_words():
            if not (a0-2<x['top']<a1-2 and x['x0']<L+110): continue
            m=re.match(r'^%d(?!\d)'%n,x['text'])
            if not m and n==24 and KEY=='2023-06' and x['text']=='4' and x['x0']<L+60: m=re.match(r'^4',x['text'])
            if m and x['x0']<L+60:
                wd=(x['x1']-x['x0'])*len(m.group(0))/len(x['text'])
                img[int((x['top']+.3)*S):int((x['bottom']-.3)*S),int((x['x0']-.5)*S):int((x['x0']+wd+.3)*S)]=255
                pos.append([int((x['x0']-L+1)*S),int((x['top']-a0+.8)*S)])
        return (png(cut(img,L-1,a0-0.8,R+1,a1+1)),pos),img,L
    starts=[s_[:3] for s_ in starts]
    for k,(n,pi,y) in enumerate(starts):
        npi,ny=(starts[k+1][1],starts[k+1][2]) if k+1<len(starts) else (len(pages)-1,None)
        want=split.get(n)
        if not want:
            out=[]
            for j in range(pi,npi+1):
                i,L,R,top,bot=pages[j]
                a0=y if j==pi else top
                a1=ny if (j==npi and ny is not None) else bot
                if a1-a0<6 or not any(a0-2<x['top']<a1-4 for x in p.pages[i].extract_words()): continue
                out.append(piece(j,a0,a1,n)[0])
        else:
            # locate each part's first row, in reading order
            found=[]; need=[c for g in want for c in g]; need.sort()
            span=[]
            for j in range(pi,npi+1):
                i,L,R,top,bot=pages[j]
                a0=y if j==pi else top; a1=ny if (j==npi and ny is not None) else bot
                span.append((j,a0,a1))
                hs=[e for e in p.pages[i].edges if e['orientation']=='h' and e['width']>20]
                for x in sorted(p.pages[i].extract_words(),key=lambda x:x['top']):
                    if len(found)==len(need) or not (a0-2<x['top']<a1-2 and x['x0']<L+105) or (KEY>='2021' and x['text'].startswith('(') and ')' not in x['text']): continue
                    c=need[len(found)]
                    m=re.match(r'^(?:%d)?\(*(%s)\)?(?:\(i\))?$'%(n,c),x['text'])
                    if m:
                        above=[e['top'] for e in hs if e['top']<=x['top']+1.5 and e['x0']<=x['x0']+3]
                        # ignore a ruling that is above the previous part's label (parts sharing one cell)
                        floor=found[-1][3]['bottom'] if found and found[-1][1]==j else a0-1
                        above=[y_ for y_ in above if y_>=floor]
                        ys=a0 if not found else (max(above) if above else x['top']-3)
                        found.append((c,j,ys,x,L))
            assert [f[0] for f in found]==need,(pdf,n,need,[f[0] for f in found])
            out={}
            for g in want:
                res_g=[]
                for c in g:
                    k2=need.index(c); _,j0,y0,x,L=found[k2]
                    j1,y1=(found[k2+1][1],found[k2+1][2]) if k2+1<len(found) else (npi,None)
                    for j,a0,a1 in span:
                        if not j0<=j<=j1: continue
                        s0=y0 if j==j0 else a0
                        s1=y1 if (j==j1 and y1 is not None) else a1
                        ws=p.pages[pages[j][0]].extract_words()
                        tot=[w['top'] for w in ws if w['text']=='Total' and s0<w['top']<s1]
                        if tot: s1=min(tot)-2.5
                        if s1-s0<6 or not any(s0-2<w['top']<s1-4 for w in ws): continue
                        (pg_,pos),img,L2=piece(j,s0,s1,n)
                        labs=[]
                        if j==j0:
                            t=x['text']; at=t.index(c); cw=(x['x1']-x['x0'])/len(t)
                            lo=at-1 if at and t[at-1]=='(' else at
                            hi=at+2 if at+1<len(t) and t[at+1]==')' else at+1
                            x0=x['x0']+lo*cw; x1=x['x0']+hi*cw
                            img[int((x['top']+.2)*S):int((x['bottom']-.2)*S),int((x0-.3)*S):int((x1+.3)*S)]=255
                            pg_=png(cut(img,L2-1,s0-0.8,pages[j][2]+1,s1+1))
                            labs=[[int((x0-L2+1)*S),int((x['top']-s0+.8)*S),c]]
                            if not res_g and not pos: pos=[[int(5*S),int((x['top']-s0+.8)*S)]]
                        res_g.append((pg_,pos,labs))
                out[g]=res_g
        res[n]=out
    for page,tgt in extra.items():
        n=tgt[0]; a=render(pdf,page-1).copy()
        for x in p.pages[page-1].extract_words():
            if x['top']<110 and x['x0']<130 and re.match(r'^(Question|%d[a-z]?)$'%n,x['text']):
                a[int((x['top']-1)*S):int((x['bottom']+1)*S),int((x['x0']-1)*S):int((x['x1']+1)*S)]=255
        for x in p.pages[page-1].extract_words():   # publisher's address under an appendix
            if x['text']=='Pearson' and x['top']>350: a[int((x['top']-2)*S):]=255; break
        a=a[40:-40,40:-40]
        a,_=vtrim(a); a,_=vtrim(a.T); item=(png(a.T),[])
        if isinstance(res[n],dict):
            g=[g for g in res[n] if tgt[1] in g][0]; res[n][g].append(item+([],))
        else: res[n].append(item)
    return head,res

def given_box(a,lines):
    """a shaded box stating the answer to part (a), set in the paper's text size"""
    import matplotlib; matplotlib.use('Agg')
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.patches import Rectangle
    matplotlib.rcParams.update({'mathtext.fontset':'stix','font.family':'STIXGeneral'})
    ink=np.where((a[:int(40*S)]<200).any(0))[0]
    x=int(ink[0]) if len(ink) else int(30*S)
    w=a.shape[1]; line=int(17*S); pad=int(6*S); h=pad*2+line*(len(lines)+1)
    fig=Figure(figsize=(w/300,(h+int(8*S))/300),dpi=300); cv=FigureCanvasAgg(fig); H=h+int(8*S)
    fig.add_artist(Rectangle(((x-pad)/w,1-h/H),(w-x+pad-int(8*S))/w,(h-2)/H,transform=fig.transFigure,facecolor='0.93',edgecolor='0.45',linewidth=.8))
    for i,t in enumerate(['Given (answer to part (a)):']+lines):
        fig.text(x/w,1-(pad+line*i+line*.72)/H,t,fontsize=11,fontweight='bold' if i==0 else 'normal',va='baseline')
    cv.draw(); g=np.asarray(cv.buffer_rgba())[:,:,0]
    assert g.shape[1]==w,(g.shape,w)
    t_=fig.get_window_extent()
    for t in fig.texts: assert t.get_window_extent(cv.get_renderer()).x1<w-int(8*S),('given line too long',t.get_text())
    return np.vstack([g.astype(a.dtype),a])

# ONLY="2021-01 2021-06" rebuilds just those series and keeps the others as they are
ONLY=set(os.environ.get('ONLY','').split())
index=[x for x in json.load(open('build/index.json'))['questions'] if x['f'].split('_')[0] not in ONLY] if ONLY else []
npapers=len({x['f'] for x in index})
for old in glob.glob(OUT+'/qdata_*.js'):
    if not ONLY or old.split('qdata_')[1].split('_')[0] in ONLY: os.remove(old)
dropped=json.load(open('build/dropped.json')) if os.path.exists('build/dropped.json') else {}
for k_ in [k for k in dropped if (not ONLY or k in ONLY)]: dropped.pop(k_)
for KEY,SESSION,YEAR,folder,tag in SERIES:
  if ONLY and KEY not in ONLY: continue
  Z=glob.glob(folder)[0]
  for paper in ['1H','2H','1HR','2HR']:
    if paper not in C[KEY]: continue
    npapers+=1
    qp=glob.glob(f'{Z}/Question-paper/Question[Pp]aper-[PU][an][pi][et]*{paper}-{tag}.pdf')[0]
    found=[f for f in glob.glob(f'{Z}/Mark-scheme/*.pdf') if re.search(rf'(?i)markscheme(-(?:Paper|Unit){paper}-{tag}|4MA1-{tag}.Paper{paper})\.pdf$',f)]
    assert len(found)==1,(KEY,paper,found); ms=found[0]
    Q=questions(qp); cls=C[KEY][paper]
    assert sorted(Q)==sorted(cls) and sum(v['marks'] for v in Q.values())==100
    for (k_,p_,n_),(l_,dy) in ADJ.items():
        if (k_,p_,l_)==(KEY,paper,'q'):   # formula taller than the first line of a whole question
            i_,y_,e_=Q[n_]['segs'][0]; Q[n_]['segs'][0]=(i_,y_-dy,e_)
    split={n:[g[0] for g in v] for n,v in cls.items() if isinstance(v,list)}
    head,M=markscheme(ms,len(Q),EXTRA.get((KEY,paper),{}),split)
    fid=f'{KEY}_{paper}'; data={'head':dict(zip('whd',head)),'q':{}}; cache={}
    def pic(x):
        d=dict(zip('whd',png(x['a'])))
        for k in ('n','l'):
            if x.get(k): d[k]=x[k]
        return d
    def msd(m):
        d=dict(zip('whd',m[0]))
        if m[1]: d['n']=m[1]
        if len(m)>2 and m[2]: d['l']=m[2]
        return d
    for n,v in Q.items():
        if cls[n]=='X': dropped[KEY]=dropped.get(KEY,0)+v['marks']; continue
        spec=cls[n]; groups=spec if isinstance(spec,list) else [(None,)+spec]
        if isinstance(spec,list):
            labs=v['labels']; letters=[l[3] for l in labs]
            assert letters==sorted(set(letters)),(paper,n,letters)
            assert sorted(''.join(g[0] for g in spec))==letters,(paper,n,letters)
            bounds={}; marks={}; prev=(labs[0][0],labs[0][1]-4)
            for k,l in enumerate(labs):
                nxt=(labs[k+1][0],labs[k+1][1]) if k+1<len(labs) else (99,0)
                ms_=[m for m in v['pm'] if (l[0],l[1])<(m[0],m[1])<=(nxt[0],nxt[1]+4)]
                assert ms_,(paper,n,l[3])
                end=(ms_[-1][0],ms_[-1][1]+1) if k+1<len(labs) else (99,0)
                bounds[l[3]]=(prev,end); marks[l[3]]=sum(m[2] for m in ms_); prev=end
            assert sum(marks.values())==v['marks'],(paper,n,marks,v['marks'])
            stem=((v['segs'][0][0],v['segs'][0][1]),(labs[0][0],labs[0][1]-4))
            for (l_,dy) in ([ADJ[(KEY,paper,n)]] if (KEY,paper,n) in ADJ else []):   # tall formula starts above the boundary
                if l_=='q': continue
                if l_=='stem':
                    stem=(stem[0],(stem[1][0],stem[1][1]-dy)); l_=labs[0][3]
                (bp,by),be=bounds[l_]; bounds[l_]=((bp,by-dy),be)
        for parts,topic,d in groups:
            key=str(n)+(parts or '')
            if parts is None:
                imgs=pieces(qp,v,[((0,0),(99,0))],cache,False); mk=v['marks']; mimgs=M[n]
            else:
                rng=[bounds[c] for c in parts]
                if (KEY,paper,n) in HAS_STEM:
                    if (KEY,paper,n,parts) not in NO_STEM: rng=[stem]+rng
                elif parts[0]==letters[0]:
                    rng[0]=(stem[0],rng[0][1])
                imgs=pieces(qp,v,rng,cache,True); mk=sum(marks[c] for c in parts); mimgs=M[n][parts]
                if len(parts)==1:
                    for x in imgs: x.pop('l',None)
                    for m in mimgs: m[2].clear()
            if (KEY,paper,key)==('2019-01','2HR','23'): imgs=imgs[1:]   # "Turn over" notice page
            if (KEY,paper,key)==('2019-01','1H','20'): mimgs=mimgs[:1]  # heading row belonging to Q21
            if (KEY,paper,key)==('2019-06','2HR','24'): imgs=imgs[1:]   # "Turn over" notice page
            if (KEY,paper,key)==('2019-06','2H','8'):   # heading row belonging to Q9
                mimgs=mimgs[:1]
                a_=unpng(mimgs[0][0]); ink=np.where((a_<225).any(1))[0]
                gaps=[(x,y) for x,y in zip(ink,ink[1:]) if y-x>15]
                mimgs[0]=(png(a_[:gaps[-1][0]+8].copy()),)+tuple(mimgs[0][1:])
            if (KEY,paper,key)==('2019-06','1H','12c'):  # stray "contd" under the question number
                a_=unpng(mimgs[0][0]); h_,w_=a_.shape
                a_[int(.22*h_):int(.46*h_),int(.006*w_):int(.060*w_)]=255; mimgs[0]=(png(a_),)+tuple(mimgs[0][1:])
            if (KEY,paper,key)==('2019-01','1H','16a'):   # tip of the next part's formula
                a_=imgs[-1]['a']; a_[-int(5*S):,:int(380*S)]=255
            if (KEY,paper,key) in {('2020-11','1HR','23'),('2020-11','2HR','26')}: imgs=imgs[1:]   # "Turn over" notice page
            if (KEY,paper,key)==('2020-01','2HR','21a'):   # tip of part (b)'s formula
                a_=imgs[-1]['a']; a_[-int(13*S):,:int(380*S)]=255
            if (KEY,paper,key)==('2020-01','2HR','21b'):   # remains of part (a)'s marks
                imgs[0]['a'][:int(13*S),int(390*S):]=255
            if (KEY,paper,key)==('2020-11','2H','11ab'):
                imgs[0]['a'][-int(11*S):,:int(380*S)]=255; imgs[1]['a'][:int(17*S),int(390*S):]=255
            if (KEY,paper,key) in {('2021-01','1H','24'),('2021-01','2H','22'),('2021-01','1HR','22'),('2021-01','2HR','22'),('2021-06','1H','26'),('2021-11','1H','20')}:
                imgs=imgs[1:]   # "Turn over" notice page
            for k_,end_ in (('2021-01 1HR 15a','b'),('2021-01 2H 5a','b'),('2021-06 1H 9a','b'),('2021-01 1HR 15b','t'),('2021-01 2H 5b','t'),('2021-06 1H 9b','t')):
                if k_==f'{KEY} {paper} {key}':   # neighbouring part's marks / formula tip
                    a_=imgs[-1 if end_=='b' else 0]['a']; cut_=int(.8*a_.shape[1])
                    if end_=='b': a_[-int(7*S):,:cut_]=255
                    else: a_[:int(6*S),cut_:]=255
            if (KEY,paper,key)==('2021-11','1H','5'):   # heading of the next question's alternative table
                a_=unpng(mimgs[-1][0]); ink=np.where((a_<225).any(1))[0]
                gaps=[(x,y) for x,y in zip(ink,ink[1:]) if y-x>15]
                print('elim',[m[0][:2] if isinstance(m[0],tuple) else 0 for m in mimgs],a_.shape,len(gaps))
                if gaps: mimgs=list(mimgs[:-1])+[(png(a_[:gaps[-1][0]+8].copy()),)+tuple(mimgs[-1][1:])]
                elif len(mimgs)>1 and a_.shape[0]<120: mimgs=list(mimgs[:-1])
            assert imgs and mimgs,(KEY,paper,key,len(imgs),len(mimgs),v['segs'],[(l[0],round(l[1]),l[3]) for l in v['labels']],rng if parts else '')
            while len(imgs)>1 and imgs[-1]['a'].shape[0]<45*S and not imgs[-1].get('n') and not imgs[-1].get('l') and imgs[-1]['a'].shape[1]==imgs[-2]['a'].shape[1]:
                tail_=imgs.pop(); imgs[-1]['a']=np.vstack([imgs[-1]['a'],tail_['a']])
            if (KEY,paper,key)==('2020-11','2HR','24a'):   # alternative method printed below the first table
                pg_=pdfplumber.open(ms).pages[19]
                hs=[e for e in pg_.edges if e['orientation']=='h' and 310<e['top']<422 and e['width']>20]
                al=[w['top'] for w in pg_.extract_words() if w['text']=='Alternative'][0]
                row_b=[w['top'] for w in pg_.extract_words() if w['text']=='(b)' and w['top']>al][0]
                end=max(e['top'] for e in hs if e['top']<=row_b+1.5)
                a_=cut(render(ms,19),min(e['x0'] for e in hs)-1,al-4,max(e['x1'] for e in hs)+1,end+1)
                mimgs=list(mimgs)+[(png(a_),[])]
            if (KEY,paper,key) in GIVEN: imgs[0]['a']=given_box(imgs[0]['a'],GIVEN[(KEY,paper,key)])
            # question number sits beside the first line of text
            imgs[0]['n']=[int(3*S),int(max(0,(v['num'][1]['top']-imgs[0]['y'])*S) if parts is None else 14)]
            data['q'][key]={'p':[pic(x) for x in imgs],'m':[msd(m) for m in mimgs]}
            index.append({'id':f'{fid}_{key}','f':fid,'k':key,'s':SESSION,'y':YEAR,'paper':paper,'n':n,'parts':parts or '','marks':mk,'t':topic.split(','),'d':d.upper(),'est':int(d.islower())})
    open(f'{OUT}/qdata_{fid}.js','w').write(f'window.QDATA=window.QDATA||{{}};QDATA["{fid}"]={json.dumps(data,separators=(",",":"))};\n')
    print(paper,len(data['q']),os.path.getsize(f'{OUT}/qdata_{fid}.js')//1024,'KB',flush=True)
json.dump(dropped,open('build/dropped.json','w'))
order={k[0]:i for i,k in enumerate(SERIES)}
index.sort(key=lambda x:order[x['f'].split('_')[0]])   # stable: keeps paper and question order
assert sum(x['marks'] for x in index)==100*npapers-sum(dropped.values()),(npapers,sum(x['marks'] for x in index))
for (K_,P_,key_) in GIVEN:   # a part and the part that states its answer never share a paper
    pair=[x for x in index if x['f']==f'{K_}_{P_}' and x['n']==int(key_[:-1])]
    assert len(pair)==2,pair
    pair[0]['x'],pair[1]['x']=pair[1]['id'],pair[0]['id']
js={'units':[{'id':u,'name':nm,'subs':[{'code':f'{u}:{c}','name':n,'main':m} for c,n,m in l]} for u,nm,l in UNITS],'questions':index}
codes={s['code'] for u in js['units'] for s in u['subs']}
assert all(set(q['t'])<=codes for q in index)
open(f'{OUT}/index.js','w').write('window.QINDEX='+json.dumps(js,separators=(",",":"))+';\n')
json.dump(js,open('build/index.json','w'))
print(len(index),'items')
