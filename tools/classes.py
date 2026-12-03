# Two teacher tables. "1H modular"/"2H modular" are units, not paper names.
# (code, name, is_main_heading)
def t(spec): return [(c,n.lstrip('*'),n.startswith('*')) for c,n in (x.split(':') for x in spec.split('|'))]
UNITS=[
("1","1H modular",t("NUM:*Numbers|HCF:HCF & LCM|ACC:Limits of accuracy|SF:Standard form|REC:Recurring decimals|FRA:Fractions|SET:Sets|ARI:*Arithmetic|SDT:Speed, distance, time|CMP:Compound measures|UNI:Units and conversions|ALG:*Algebra|SFE:Simplify, factorise and expand|IND:Indices|SUR:Surds|SOL:Solving equations|CSQ:Complete square|GRA:*Graph|COG:Coordinate geometry|GRS:Graphs|GEO:*Geometry|TRI:Trigonometry|T3D:3D trigonometry|BEA:Bearing|MEN:*Mensuration|AREA:Area|STA:*Statistics|HIS:Histogram|PROB:*Probabilities")),
("2","2H modular",t("NUM:*Numbers|SF:Standard Form|ARI:*Arithmetic|RAT:Ratio|MAP:Map Scale|PER:Percentages|VAR:Variation|INT:Interest|ALG:*Algebra|SUB:Make The Subject|SIM:Simultaneous Equations|FUN:Functions|GRA:*Graph|INQ:Inequalities|LP:Linear programming|GEO:*Geometry|ANG:Lines and angles|CIR:Circles|POL:Polygons|BEA:Bearing|SIMI:Similarity|CON:Constructions|MEN:*Mensuration|VOL:Volume|VEC:*Vectors|TRA:*Transformations|STA:*Statistics|AVG:Mean, mode, median|CF:Cumulative frequency graph|SEQ:*Sequences|DIF:*Differentiation|SKE:*Sketch Graph|PRF:*Algebraic Proof")),
]
SF="1:SF,2:SF"
# whole questions: n:(topic,difficulty); split questions: n:[(parts,topic,difficulty),...]
C18={
"1H":{1:("2:AVG","E"),2:("2:RAT","E"),3:[("ab","1:IND","M"),("c","1:SOL","E"),("d","1:SFE","M")],4:[("ab","1:SET","E"),("c","1:PROB","M")],5:(SF,"E"),6:("2:CIR","E"),7:[("a","2:INT","E"),("b","2:PER","M")],8:("1:HCF","M"),9:("1:TRI","M"),10:("2:CF","E"),11:[("a","1:SFE","M"),("b","1:SOL","E")],12:[("a","2:SIM","E"),("b","2:INQ","M")],13:("2:CIR","E"),14:("2:FUN","E"),15:[("a","1:IND","H"),("b","1:SFE","H")],16:("2:SIMI","H"),17:("2:VEC","M"),18:("2:SKE","M"),19:("1:PROB","H"),20:("1:COG","M")},
"2H":{1:[("a","2:SUB","E"),("b","2:INQ","M"),("c","1:SFE","M")],2:("2:RAT","E"),3:("2:PER","E"),4:("1:FRA","E"),5:("2:CIR","M"),6:[("a","1:AREA","E"),("b","2:SIMI","M")],7:("2:AVG","E"),8:("1:TRI","E"),9:("2:SIM","E"),10:("1:IND","M"),11:("1:CMP","E"),12:("2:POL","M"),13:("1:PROB","E"),14:("1:GRS","M"),15:("1:ACC","M"),16:("2:VAR","E"),17:("2:DIF","M"),18:("1:TRI","M"),19:("1:T3D","H"),20:("1:HIS","M"),21:[("ab","1:SUR","M"),("c","1:CSQ","M")],22:("2:CIR","H"),23:("2:SEQ","H")},
"1HR":{1:("1:AREA","E"),2:("2:AVG","E"),3:("2:TRA","M"),4:("2:RAT","E"),5:("2:PRF","M"),6:("2:ANG","M"),7:("2:SEQ","E"),8:(SF,"E"),9:("2:VOL","E"),10:("2:SIM","E"),11:("1:UNI","E"),12:("2:PER","E"),13:("1:FRA","E"),14:[("ac","1:IND","M"),("bd","1:SFE","M")],15:("1:PROB","E"),16:("2:CIR","H"),17:("1:HIS","E"),18:("1:TRI","M"),19:("2:DIF","H"),20:("2:FUN","H"),21:("2:PRF","M"),22:("2:VOL","H"),23:("2:SEQ","E")},
"2HR":{1:("2:AVG","M"),2:("1:CMP","E"),3:("2:PER","E"),4:[("abc","1:SFE","E"),("d","1:SOL","E")],5:("1:SDT","E"),6:("2:INT","E"),7:[("a","1:IND","M"),("b","2:SUB","M")],8:("1:TRI","E"),9:("2:POL","E"),10:("1:TRI","M"),11:[("a","2:AVG","E"),("bcde","2:CF","E")],12:("2:CIR","E"),13:("1:COG","M"),14:("1:IND","M"),15:("1:SET","H"),16:("1:PROB","M"),17:[("a","1:REC","M"),("b","1:SUR","M")],18:("2:SIM","H"),19:("1:ACC","M"),20:("2:INQ","M"),21:("2:SKE","H"),22:("1:SFE","M"),23:("2:VEC","M"),24:("1:CSQ","H")},
}
# split questions whose later parts do not need the opening text
NO_STEM={("1H",7,"b")}
# split questions with opening text/diagram shared by the parts
HAS_STEM={("1H",4),("1H",7),("1H",12),("2H",6),("2HR",11)}
J={
"1H":{1:[("ab","1:SFE","E"),("c","1:SOL","E")],2:("2:TRA","M"),3:("1:PROB","M"),4:("2:PER","E"),5:("2:ANG","M"),6:("1:GRS","M"),7:(SF,"E"),8:("1:TRI","M"),9:("2:CF","E"),10:("1:TRI","M"),11:("1:SFE","M"),12:("2:DIF","M"),13:[("a","1:SET","M"),("b","1:PROB","H")],14:("2:VAR","E"),15:("2:VOL","H"),16:[("a","1:SUR","M"),("b","1:IND","H")],17:("1:TRI","M"),18:("2:SKE","H"),19:("2:FUN","H"),20:("1:PROB","H"),21:("2:SEQ","M")},
"2H":{1:("2:MAP","E"),2:("2:SEQ","E"),3:("2:RAT","M"),4:("1:SET","E"),5:("1:AREA","M"),6:("1:HCF","M"),7:[("a","2:INT","E"),("b","2:PER","H")],8:[("a","1:CMP","E"),("b","1:UNI","M")],9:("2:SIM","E"),10:("1:COG","E"),11:("2:AVG","M"),12:[("ab","1:IND","E"),("c","1:SFE","H"),("d","2:SUB","H")],13:("2:AVG","H"),14:("1:PROB","E"),15:("1:SOL","M"),16:("2:SIMI","H"),17:("2:FUN","E"),18:("1:ACC","H"),19:("1:HIS","M"),20:("2:CIR","H"),21:("1:COG","M"),22:("1:TRI","H"),23:("2:VEC","H")},
"1HR":{1:("1:FRA","E"),2:("2:RAT","E"),3:("1:TRI","E"),4:("2:AVG","E"),5:("1:SDT","E"),6:("2:ANG","E"),7:("2:MAP","E"),8:("2:SIM","E"),9:[("a",SF,"E"),("bc","1:HCF","M")],10:("1:AREA","M"),11:("2:AVG","E"),12:[("a","2:SEQ","E"),("b","2:PRF","H")],13:("2:DIF","M"),14:("2:CF","E"),15:[("a","1:IND","M"),("bcd","1:SFE","M")],16:("1:PROB","M"),17:("1:AREA","H"),18:("1:SUR","M"),19:("2:CIR","H"),20:("1:T3D","H"),21:("1:TRI","M"),22:("2:VEC","H"),23:("2:FUN","H")},
"2HR":{1:("2:AVG","E"),2:("2:VOL","E"),3:("2:SEQ","E"),4:("2:PER","E"),5:("1:BEA,2:BEA","M"),6:("2:POL","E"),7:("1:TRI","E"),8:[("a","1:IND","E"),("b","2:INQ","E")],9:("2:INT","M"),10:[("a","1:IND","M"),("b","1:SOL","M"),("c","2:SUB","M")],11:("1:COG","M"),12:("2:AVG","M"),13:("2:PER","H"),14:("1:IND","H"),15:("1:PROB","H"),16:[("a","1:SET","M"),("b","1:PROB","M")],17:("1:ACC","E"),18:("2:SKE","M"),19:("1:TRI","E"),20:("1:CSQ","H"),21:("2:SIM","M"),22:("2:CIR","H"),23:("2:SEQ","M")},
}
K={
"1H":{1:("1:FRA","E"),2:("1:SDT","M"),3:[("ab","1:IND","E"),("cd","1:SFE","E")],4:("1:GRS","E"),5:("1:PROB","M"),6:("1:CMP","E"),7:(SF,"E"),8:("2:INT","E"),9:("1:AREA","M"),10:("1:HCF","H"),11:("1:ACC","H"),12:[("a","1:SFE","E"),("b","1:SOL","M"),("c","1:IND","H")],13:("1:PROB","M"),14:("1:SET","M"),15:("1:REC","E"),16:("2:SEQ","E"),17:("2:SIMI","M"),18:("1:TRI","M"),19:("1:HIS","E"),20:("2:CIR","H"),21:("2:VOL","H"),22:[("a","2:SKE","M"),("b","1:CSQ","H")],23:("1:COG","H"),24:("2:DIF","M")},
"2H":{1:("2:AVG","E"),2:("2:CON","E"),3:("1:SET","E"),4:("2:VOL","E"),5:("2:PER","M"),6:("2:SIMI","E"),7:("2:AVG","E"),8:("1:UNI","H"),9:("2:SIM","E"),10:[("a","1:COG","E"),("b","2:INQ","M")],11:[("ab",SF,"E"),("c","2:PER","M")],12:("1:TRI","M"),13:("2:CF","E"),14:("2:VEC","H"),15:("2:SUB","M"),16:("1:SUR","H"),17:("2:VAR","M"),18:("2:DIF","H"),19:("1:TRI","H"),20:("2:SIM","M"),21:("1:T3D","H"),22:("1:SFE","M"),23:("1:PROB","H"),24:("2:FUN","H")},
"1HR":{1:("2:VOL","M"),2:("2:POL","E"),3:("1:SET","E"),4:("1:SOL","E"),5:("1:HCF","E"),6:("2:PER","E"),7:("1:TRI","M"),8:("2:AVG","M"),9:("1:IND","E"),10:("1:UNI","M"),11:("2:RAT","M"),12:("1:CMP","H"),13:("1:SET","M"),14:("1:PROB","E"),15:("1:COG","M"),16:("2:DIF","M"),17:("1:HIS","M"),18:[("a","1:SFE","M"),("b","2:SUB","M")],19:("2:SEQ","H"),20:(SF,"H"),21:("2:SKE","H"),22:("2:SIM","M"),23:("2:CIR","H"),24:("2:VEC","H"),25:("1:BEA,2:BEA","H")},
"2HR":{1:("2:INQ","E"),2:("1:FRA","E"),3:("1:GRS","E"),4:("2:SIMI","M"),5:("1:SFE","E"),6:("1:PROB","E"),7:("2:RAT","E"),8:("1:HCF","E"),9:(SF,"E"),10:("2:INT","E"),11:("1:COG","E"),12:("1:TRI","M"),13:("2:CF","E"),14:("1:IND","M"),15:("2:CIR","M"),16:("2:VAR","M"),17:("2:PRF","H"),18:[("abc","2:FUN","M"),("d","1:GRS","H")],19:("1:AREA","H"),20:("1:ACC","M"),21:("2:SIMI","H"),22:("1:CSQ","H"),23:("1:T3D","H"),24:("1:PROB","H")},
}
C={"2018-06":C18,"2019-01":J,"2019-06":K}
HAS_STEM={("2018-06",)+k for k in HAS_STEM}|{("2019-01",)+k for k in [("1H",13),("2H",7),("2H",8),("1HR",9),("1HR",12),("2HR",16)]}
NO_STEM={("2018-06",)+k for k in NO_STEM}|{("2019-01",)+k for k in [("2H",7,"b"),("2H",8,"b"),("1HR",12,"b")]}
# mark scheme pages holding only an answer diagram: page -> question (and part, if the question is split)
EXTRA={("2018-06","1H"):{24:(12,"b")},("2018-06","1HR"):{16:(3,),17:(15,),18:(17,)},
       ("2019-01","1HR"):{21:(14,)},("2019-01","2H"):{23:(4,),24:(6,)},
       ("2019-06","1H"):{24:(19,),25:(22,"a")}}
SERIES=[("2018-06","June 2018",2018,"zip.*","June2018"),("2019-01","January 2019",2019,"s19.43F0","January2019"),("2019-06","June 2019",2019,"s19.GMZK","June2019")]

def _d(spec):
    out={}
    for tok in spec.split():
        n,body=tok.split(':',1)
        if body=='X': out[int(n)]='X'; continue
        items=[]
        for seg in body.split(';'):
            f=seg.split('/')
            code=','.join({'a':'1:','b':'2:'}[c[0]]+c[2:] for c in f[-2].split('+'))
            items.append((f[0],code,f[-1]) if len(f)==3 else (code,f[-1]))
        out[int(n)]=items if len(items[0])==3 else items[0]
    return out
# a.X = 1H modular code X, b.X = 2H modular code X
C20J={
"1H":_d("1:a.COG/E 2:a.HCF/E 3:a.AREA/E 4:ab/b.AVG/E;c/a.PROB/E 5:b.RAT/M 6:a.SF+b.SF/E 7:ab/a.SFE/E;c/a.IND/E;d/a.SOL/E 8:b.TRA/E 9:a.TRI/E 10:b.INQ/M 11:b.INT/M 12:b.CF/M 13:a.CMP/M 14:a.TRI/M 15:a/a.SFE/M;b/b.DIF/H 16:a.ACC/M 17:a/a.SUR/M;b/a.IND/H 18:a.PROB/H 19:a.T3D/H 20:b.SKE/H 21:b.FUN/H 22:a.COG/H"),
"2H":_d("1:a.IND/E 2:a.UNI/M 3:a.FRA/E 4:b.ANG/E 5:b.CON/E 6:a.PROB/E 7:a/b.INQ/E;b/a.SOL/E 8:b.PER/M 9:a.CMP/E 10:a.UNI/E 11:a.AREA/E 12:a.UNI/M 13:b.CIR/M 14:a.PROB/E 15:a.GRS/H 16:b.SUB/M 17:b.PRF/H 18:a.HIS/H 19:a.COG/M 20:a.SUR/H 21:b.SKE/H 22:b.SIM/M 23:b.VEC/H 24:a.SFE/H 25:b.SEQ/H 26:a.AREA+b.VOL/H"),
"1HR":_d("1:b.RAT/E 2:a.FRA/E 3:a/b.SUB/E;bc/a.SFE/E;d/a.IND/E 4:a.SET/E 5:a.AREA/E 6:a.SOL/E 7:b.PER/E 8:b.AVG/M 9:a.CMP/M 10:a.SOL/M 11:a.ACC/M 12:b.CF/E 13:a/a.REC/E;b/a.SUR/H 14:b.CIR/H 15:a.TRI/E 16:a.PROB/M 17:b.FUN/M 18:a.GRS/M 19:a.HIS/M 20:b.VOL/H 21:a.T3D/H 22:b.SKE/H 23:b.DIF/H"),
"2HR":_d("1:a/a.IND/E;b/a.HCF/E 2:b.AVG/E 3:a.SOL/E 4:a.TRI/E 5:a.SDT/E 6:b.CON/E 7:b.SIM/E 8:b.INT/M 9:a.CMP/M 10:a.SF+b.SF/E 11:b.INQ/M 12:b.POL/E 13:b.VOL/M 14:b.AVG/E 15:a.GRS/M 16:a.PROB/M 17:a.SET/M 18:b.CIR/M 19:a/a.SOL/M;b/b.INQ/H 20:b.SIMI/H 21:a/a.SFE/M;b/a.IND/H 22:b.SEQ/M 23:a.CSQ/H 24:a.COG/H 25:b.PRF/H 26:b.VEC/H"),
}
C20N={
"1H":_d("1:ab/a.SET/E;c/a.PROB/E 2:a.PROB/M 3:a.GRS/E 4:b.AVG/H 5:a.SF+b.SF/E 6:a.SDT/M 7:a/a.SOL/E;bc/a.SFE/M 8:b.POL/M 9:b.PER/E 10:a.HCF/E 11:a.TRI/M 12:b.SIM/E 13:b.INT/M 14:b.VAR/M 15:a.PROB/M 16:b.CIR/M 17:a.ACC/H 18:a.HIS/M 19:a.SUR/H 20:b.SIMI/H 21:a.SFE/H 22:a.COG/H 23:b.DIF/H 24:b.SEQ/H 25:b.SKE/H"),
"2H":_d("1:abc/a.IND/E;d/b.INQ/E 2:b.AVG/E 3:b.ANG/M 4:b.RAT/M 5:a/b.PER/E;b/b.INT/E 6:a.COG/E 7:a.TRI/E 8:a.AREA/E 9:b.VOL/M 10:b.CF/E 11:ab/a.IND/M;c/a.SOL/M 12:a.IND/H 13:a.REC/M 14:a.SET/M 15:b.SUB/M 16:b.SIM/M 17:b.INQ/H 18:a.T3D/M 19:b.VEC/H 20:a.PROB/H 21:a/a.CSQ/H;b/b.FUN/H"),
"1HR":_d("1:a.FRA/E 2:b.CON/M 3:a/a.IND/E;b/a.SFE/E;c/a.SOL/E 4:b.AVG/E 5:b.PER/E 6:a.COG/M 7:a.SDT/M 8:b.INT/E 9:a.CMP/E 10:b.RAT/M 11:b.CF/E 12:b.SIM/E 13:b.DIF/M 14:a.SFE/M 15:b.CIR/H 16:b.FUN/M 17:a.T3D/M 18:b.SEQ/H 19:a.ACC/M 20:b.SKE/H 21:a.IND/H 22:a.AREA+b.POL/M 23:a.PROB/H"),
"2HR":_d("1:a.PROB/E 2:a.HCF/E 3:a.SF+b.SF/E 4:b.AVG/M 5:a.ACC/M 6:a.ACC/M 7:a.TRI/E 8:b.AVG/E 9:a/a.SFE/M;b/b.INQ/M 10:a.IND/E 11:b.INQ/H 12:a.COG/M 13:a.TRI/E 14:b.AVG/M 15:a.CMP/M 16:b.CIR/M 17:b.SUB/E 18:a.GRS/M 19:b.CIR/M 20:b.VAR/E 21:a.HIS/M 22:b.SIM/H 23:a.COG/H 24:a/a.CSQ/H;b/a.CSQ/M 25:b.VEC/H 26:b.CIR+a.SUR/H"),
}
C.update({"2020-01":C20J,"2020-11":C20N})
HAS_STEM|={("2020-01","1H",4),("2020-11","1H",1)}
SERIES+=[("2020-01","January 2020",2020,"j20.*","January2020"),("2020-11","November 2020",2020,"n20.*","November2020")]
EXTRA[("2020-11","2HR")]={23:(11,)}
ADJ={("2020-01","2HR",21):("b",12),("2020-11","2H",11):("b",9)}
HAS_STEM|={("2020-01","1H",15),("2020-11","2H",21)}
# part (b) needs the answer to part (a): that answer is printed above part (b)
GIVEN={
 ("2020-01","1H","15b"):[r"The volume of the cuboid, $V\,$cm$^3$, is given by $V = 15 + 16x - x^2 - 2x^3$"],
 ("2020-11","2H","21b"):[r"$5 + 6x - x^2 = 14 - (x - 3)^2$"],
 ("2020-11","2HR","24b"):[r"$7 + 12x - 3x^2 = 19 - 3(x - 2)^2$"],
 ("2019-01","1H","13b"):["Number of students in each region of the Venn diagram:",
   "G only 8,   H only 14,   R only 18,   G and H only 6,",
   "G and R only 1,   H and R only 3,   all of G, H and R 15"],
 ("2019-01","2HR","16b"):["Number of people in each region of the Venn diagram:",
   "S only 20,   B only 10,   G only 17,   S and B only 1,   S and G only 5,",
   "B and G only 3,   all of S, B and G 2,   none of S, B or G 62"],
}

# 2021: June 2021 came without examiner reports, so its difficulties are estimates (lower case)
C21J={
"1H":_d("1:b.RAT/E 2:b.AVG/E 3:b.VOL/M 4:a.SET/E 5:a/a.SFE/E;b/a.SOL/E 6:a.SF+b.SF/E 7:a/b.INT/E;b/b.PER/M 8:a.AREA/M 9:a/a.IND/E;b/a.SFE/E 10:a.TRI/M 11:b.CF/M 12:a.SFE/M 13:a.COG/M 14:a.PROB/E 15:a.ACC/M 16:a.BEA+b.BEA/M 17:b.DIF+b.VOL/H 18:a.SUR/H 19:b.SIM/H 20:b.SIMI/M 21:b.SKE/H 22:b.FUN/H 23:b.VEC/H 24:b.SEQ/H"),
"2H":_d("1:a.SDT/E 2:b.AVG/E 3:b.PER/E 4:b.INQ/E 5:a/a.SFE/E;b/a.IND/E;c/b.INQ/E 6:a/a.IND/E;b/a.SF+b.SF/M 7:b.AVG/E 8:a.AREA/E 9:a.HCF/E 10:b.RAT/M 11:a.IND/M 12:b.AVG/E 13:b.CIR/E 14:a/a.SOL/M;b/b.SUB/M 15:a/a.HIS/M;b/a.PROB/H 16:a.SET/M 17:a/b.VOL/M;b/a.T3D/H 18:a.COG/H 19:b.DIF/M 20:a.AREA+b.POL/H 21:a.SFE/H 22:a.TRI+a.AREA/H"),
"1HR":_d("1:a.FRA/E 2:b.AVG/E 3:b.INQ/E 4:a.SDT/E 5:a/b.VOL/E;b/a.UNI/E 6:a/b.SUB/E;b/a.IND/E;c/a.SFE/E 7:b.INT/E 8:b.POL/E 9:a.HCF/M 10:a.AREA/E 11:b.CF/E 12:ac/a.IND/E;b/a.SFE/E 13:b.VEC/E 14:b.CIR/M 15:a/a.REC/M;b/a.SUR/M 16:a/a.SFE/M;b/a.CSQ/M 17:b.SIM/M 18:a.HIS/M 19:a.ACC/M 20:b.DIF/M 21:b.SEQ/H 22:a.COG/M"),
"2HR":_d("1:a.SFE/E 2:a.AREA/E 3:a.SET/E 4:a.IND/E 5:b.TRA/M 6:b.PER/M 7:b.INQ/H 8:a.SF+b.SF/E 9:a.SOL/E 10:b.AVG/M 11:a.AREA/M 12:b.SIM/E 13:a.TRI/E 14:b.PER/H 15:b.PRF/H 16:a/a.SET/E;b/a.PROB/M 17:b.FUN/M 18:a.SOL/M 19:a.IND/M 20:a.AREA+b.CIR/M 21:a.PROB/M 22:a.T3D/H"),
}
C21U={
"1H":_d("1:a.SDT/e 2:b.SEQ/e 3:a.AREA/e 4:b.RAT/e 5:a/a.SFE/e;b/b.SUB/e;c/a.IND/e 6:a.PROB/e 7:b.INQ/e 8:a.SF+b.SF/e 9:a/a.SFE/m;b/a.SOL/m 10:b.AVG/e 11:a.IND/e 12:a.AREA/e 13:a.SFE/e 14:b.AVG/e 15:b.CIR/m 16:a.REC/m 17:b.PRF/h 18:ab/a.HIS/m;c/a.PROB/m 19:a.SET/m 20:a.ACC/m 21:a.IND/h 22:a.T3D/h 23:b.SEQ/h 24:b.FUN/h 25:a.AREA/h 26:b.VEC/h"),
"2H":_d("1:a.HCF/e 2:a.FRA/e 3:a.BEA+b.BEA/e 4:a.SET/e 5:b.ANG/e 6:b.RAT/e 7:a.TRI/e 8:b.SIM/e 9:a.SFE/e 10:b.VOL/e 11:a/b.PER/e;b/b.INT/e 12:b.CF/e 13:a.PROB/m 14:a.IND/m 15:a.GRS/m 16:b.VAR/m 17:a.COG/m 18:a.TRI/h 19:b.SIM/m 20:b.SIMI/m 21:b.DIF/h 22:a.CSQ+b.SKE/h 23:a.PROB/h"),
}
C21N={
"1H":_d("1:a/a.IND/E;b/a.SFE/E 2:a.TRI/E 3:a.PROB/E 4:a.AREA/M 5:a.SOL/H 6:b.SIM/M 7:a.HCF/M 8:b.PER/M 9:b.INQ/M 10:a.CMP/M 11:b.CF/E 12:a.TRI/E 13:a.ACC+a.TRI/H 14:a/b.VEC/H;b/a.AREA+b.SIMI/H 15:a.PROB/M 16:ab/a.SET/H;c/a.PROB/H 17:a/a.SFE/M;b/b.SUB/M;c/a.CSQ/H 18:a.REC/H 19:a/a.AREA/H;b/b.DIF/H 20:a.COG/H"),
"2H":_d("1:a.IND/E 2:a.SOL/E 3:a/a.PROB/E;b/b.AVG/E 4:b.SIMI/E 5:b.POL/E 6:b.PER/M 7:b.INT/E 8:a/a.IND/M;b/a.SOL/E 9:a.SF+b.SF/M 10:a.TRI/E 11:b.CIR/M 12:a/a.IND/M;bc/a.SFE/M 13:b.INQ/H 14:a/a.HIS/M;b/a.PROB/M 15:b.FUN/M 16:a.PROB/M 17:a.SUR/M 18:a.TRI+a.AREA/H 19:b.SIM/H 20:b.SEQ/H 21:b.SKE/H 22:a.T3D+b.VOL/H"),
}
C.update({"2021-01":C21J,"2021-06":C21U,"2021-11":C21N})
SERIES+=[("2021-01","January 2021",2021,"j21.*","January2021"),("2021-06","June 2021",2021,"u21.*","June2021"),("2021-11","November 2021",2021,"n21.*","November2021")]
GIVEN.update({
 ("2021-06","1H","18c"):["Completed frequencies for the table:",
   r"$0 \leq d < 10$: 40,   $10 \leq d < 15$: 35,   $15 \leq d < 20$: 39,",
   r"$20 \leq d < 30$: 56,   $30 \leq d < 60$: 30"],
 ("2021-01","2H","15b"):["The total number of parcels the postman delivered last Monday was 142."],
 ("2021-01","2HR","16b"):["Number of elements in each region of the Venn diagram:",
   "A only 38,   B only 6,   in both A and B 24,   in neither A nor B 12"],
 ("2021-11","1H","16c"):[r"$x = 7$.   Number of students in each region of the Venn diagram:",
   "M only 3,   E only 0,   F only 1,   M and E only 11,   M and F only 4,",
   "E and F only 2,   all of M, E and F 7,   none of M, E or F 4"],
 ("2021-11","1H","19b"):[r"The area, $R\,$cm$^2$, of $ABCED$ is  $R = \frac{x}{4}\,(200 - 6x + \sqrt{3}\,x)$"],
})
HAS_STEM|={("2021-01","2H",15),("2021-01","2H",17),("2021-01","2HR",16),("2021-06","1H",18),
 ("2021-11","1H",14),("2021-11","1H",16),("2021-11","1H",19),("2021-11","2H",3),("2021-11","2H",14)}
ADJ.update({("2021-01","1HR",1):("q",8),("2021-01","1HR",15):("b",4),("2021-01","2H",5):("b",4),
 ("2021-06","1H",9):("b",4),("2021-11","1H",19):("stem",8)})
# Teacher's rule: inequalities shown as regions on a graph belong to "Linear programming" (2:LP)
def _lp(series,paper,q,part=None):
    v=C[series][paper][q]
    sw=lambda t:t.replace("2:INQ","2:LP")
    if part is None:
        assert "2:INQ" in v[0]; C[series][paper][q]=(sw(v[0]),)+tuple(v[1:])
    else:
        i=[x[0] for x in v].index(part); assert "2:INQ" in v[i][1]
        v[i]=(v[i][0],sw(v[i][1]))+tuple(v[i][2:])
C["2020-01"]["2HR"][11]=[("a",)+tuple(C["2020-01"]["2HR"][11]),("b",)+tuple(C["2020-01"]["2HR"][11])]
for _a in [("2018-06","1H",12,"b"),("2019-06","2H",10,"b"),("2020-01","1H",10),("2020-01","2HR",11,"b"),
           ("2020-11","2HR",11),("2021-01","2H",4),("2021-01","2HR",7),("2021-11","2H",13)]: _lp(*_a)

# 2022-2023 (classified from examiner reports)
CJ22={"1H":_d("1:abc/a.IND/E;d/b.SUB/M 2:b.RAT/M 3:a.TRI/E 4:b.PER/M 5:b.AVG/E 6:a/b.INQ/E;b/a.SFE/E 7:a.SET/M 8:a.SF+b.SF/M 9:a.AREA/M 10:a.COG/E 11:b.INT/M 12:b.CF/M 13:a/a.SFE/M;b/a.IND/H 14:a.PROB/E 15:b.VAR/M 16:b.CIR/H 17:b.SIMI/H 18:a.ACC/H 19:b.SIM/M 20:a.CSQ/H 21:a.T3D/H 22:b.VEC/H 23:b.TRA/M 24:b.DIF/H"),
"2H":_d("1:a.SFE/E 2:a.FRA/E 3:b.SIMI/E 4:a.ACC/M 5:a/a.BEA+b.BEA/E;b/b.MAP/E 6:a.PROB/M 7:a.HCF/M 8:b.PER/M 9:b.AVG/M 10:b.SIM/E 11:b.POL/M 12:a.SF+b.SF/M 13:b.LP/M 14:a.TRI/E 15:b.AVG/E 16:b.CIR/M 17:a.SUR/M 18:b.PRF/M 19:b.CIR/H 20:a.HIS/M 21:a.GRS/M 22:b.INQ/H 23:a.TRI/H 24:b.DIF/H 25:b.FUN/H 26:b.SEQ/H"),
"1HR":_d("1:b.INQ/E 2:a.PROB/E 3:a.TRI/E 4:a.GRS/E 5:b.AVG/M 6:a.HCF/M 7:a.SDT/E 8:a.SF+b.SF/E 9:ab/a.IND/E;c/a.SFE/M 10:a.AREA+b.PER/M 11:a.AREA/M 12:a.SFE/M 13:a.PROB/M 14:b.CIR/M 15:b.PRF/M 16:b.SEQ/M 17:a.SET/M 18:b.SIMI/H 19:a/a.IND/E;b/a.CSQ/H 20:b.TRA/H 21:a.HIS/M 22:a.ACC/H 23:b.DIF/H 24:b.VEC/H"),
"2HR":_d("1:a.PROB/E 2:b.PER/E 3:b.INQ/E 4:b.POL/M 5:b.INT/E 6:a.IND/M 7:a/a.COG/E;b/b.LP/E 8:b.AVG/M 9:a.TRI+b.CIR/M 10:a.SF+b.SF/M 11:a.GRS/E 12:a.TRI/M 13:a.SUR/H 14:b.CF/M 15:b.SUB/E 16:a.TRI/H 17:b.DIF/M 18:b.SIM/M 19:a.T3D/H 20:b.VAR/H 21:a.AREA+b.VOL/H 22:a.COG/H 23:b.FUN/M")}
CU22={"1H":_d("1:b.SEQ/E 2:a.PROB/M 3:a.HCF/E 4:b.POL/E 5:a/a.SFE/E;b/a.SOL/M 6:b.PER/M 7:a.CMP+b.VOL/E 8:a.SF+b.SF/E 9:a.IND/E 10:a.COG/H 11:a.SFE/M 12:a.PROB/E 13:b.PER/M 14:b.FUN/M 15:a.PROB/M 16:a.SUR/H 17:b.DIF/H 18:a.TRI/M 19:a.AREA/H 20:b.SKE/H 21:a.HIS/M 22:b.VOL/H 23:b.SEQ+b.POL/H 24:a.CSQ/H"),
"2H":_d("1:b.AVG/E 2:b.LP/E 3:a.SDT/E 4:a.FRA/E 5:a.AREA/M 6:a.TRI/E 7:a.UNI/E 8:b.RAT/M 9:b.INT/E 10:b.SIM/E 11:a.SFE+a.SOL/E 12:b.AVG/E 13:b.CF/E 14:a/a.SFE/E;b/b.SUB/M 15:a/a.SOL/M;b/b.INQ/M 16:ab/a.SET/E;c/a.PROB/M 17:b.VAR/M 18:a.ACC/M 19:a.SFE/H 20:a.AREA/H 21:b.VEC/H 22:a.COG/H 23:b.SKE/H 24:a.IND/H"),
"1HR":_d("1:a.PROB/E 2:b.SEQ/M 3:b.AVG/E 4:b.PER/M 5:a.SFE+a.SOL/E 6:a.FRA/E 7:a.CMP+b.VOL/E 8:b.PER/E 9:b.INQ/M 10:a.COG/M 11:a.TRI+a.AREA/M 12:a/a.HCF/E;b/a.IND/M 13:b.AVG/E 14:b.SIM/E 15:b.CIR/M 16:a/a.SFE/M;b/a.IND/M 17:a.TRI+a.AREA/M 18:a.T3D/M 19:a.HIS/H 20:b.SIMI/H 21:a.SUR/H 22:b.DIF/H 23:a.CSQ/H 24:a.PROB/H 25:b.SEQ/H"),
"2HR":_d("1:b.TRA/E 2:a.HCF/E 3:b.AVG/M 4:a.SET/M 5:a.AREA/M 6:a/a.SOL/E;b/a.IND/E;cd/a.SFE/M 7:a.IND+b.SUB/H 8:b.PER/M 9:a.SF+b.SF/E 10:b.POL+a.TRI/M 11:b.CF/E 12:b.SIMI/M 13:a.AREA/E 14:a.PROB/M 15:a.TRI+a.AREA/E 16:a.GRS/M 17:a.REC/M 18:a.ACC/H 19:b.FUN+b.INQ/M 20:a.COG/M 21:b.SIM/M 22:b.SKE/H 23:a.SFE/H 24:b.VOL+b.SIMI/H 25:b.VEC/H")}
CJ23={"1H":_d("1:b.AVG/E 2:a.SOL/E 3:b.CON/E 4:b.POL/E 5:b.RAT/E 6:b.PER/E 7:a.PROB/M 8:a.TRI/M 9:a.SF+b.SF/E 10:a/a.SFE/M;bc/b.INQ/M 11:b.LP/M 12:a.IND/E 13:a.SFE/E 14:a.GRS/E 15:a.PROB/E 16:a.TRI/M 17:b.VAR/M 18:b.FUN/M 19:a.ACC/H 20:b.DIF/H 21:a.AREA/H 22:b.SEQ/H 23:a.COG/H 24:b.VEC/H"),
"2H":_d("1:a.FRA/E 2:a.CMP/E 3:a.SET/E 4:a.SOL/E 5:a.ACC/E 6:a.COG/E 7:b.SIM/E 8:b.INT/M 9:ab/a.IND/E;c/a.SFE/E;d/a.COG/M 10:a.TRI/M 11:a.GRS/M 12:b.CF/E 13:a.SOL/E 14:b.CIR/M 15:b.AVG/M 16:a.REC/M 17:a.SUR/M 18:a.HIS/M 19:b.SIMI/H 20:b.SIM/E 21:b.VOL/E 22:b.INQ/M 23:a.T3D/H 24:b.SKE/H 25:b.FUN/H 26:a.IND/H"),
"1HR":_d("1:b.AVG/E 2:a.AREA/E 3:b.AVG/E 4:b.PER/E 5:b.RAT/M 6:b.SIM/E 7:a.SF+b.SF/E 8:a.SFE+a.SOL/E 9:a.AREA+a.TRI/M 10:a.TRI+a.AREA/E 11:b.CF/E 12:a.IND/E 13:a.REC/E 14:a.ACC/E 15:a.GRS/M 16:ab/b.FUN/M;c/a.CSQ/M 17:a.TRI/M 18:a.SUR/E 19:b.VAR/M 20:b.SKE/H 21:a.T3D/M 22:b.VEC/M 23:b.DIF/H 24:b.SEQ/H"),
"2HR":_d("1:a.FRA/E 2:b.TRA/E 3:b.INQ/E 4:b.CON/M 5:a.GRS/E 6:a.PROB/E 7:a.HCF/E 8:b.AVG/E 9:a/b.INT/E;b/b.PER/M 10:a.CMP/M 11:b.POL/M 12:ab/a.IND/E;c/a.SFE/E 13:b.PER/M 14:b.CIR+a.AREA/M 15:b.AVG/M 16:b.VEC/E 17:a.HIS/M 18:b.SIMI/M 19:b.PRF/E 20:a.SET/M 21:b.DIF/M 22:b.SIM/H 23:b.CIR/H 24:b.VOL/H 25:a.COG/H 26:a.SFE/H")}
CU23={"1H":_d("1:b.RAT/E 2:b.AVG/E 3:b.PER/E 4:b.TRA/M 5:a.TRI/E 6:ab/a.IND/M;cd/a.SFE/M 7:b.LP/M 8:a.HCF/M 9:b.SIM/E 10:b.AVG/M 11:b.DIF/E 12:b.CF/E 13:a.COG/M 14:a.SFE/M 15:a/a.IND/M;b/a.SF+b.SF/E 16:a.SET/M 17:b.FUN/M 18:a.HIS/E 19:b.VEC/H 20:b.SEQ/H 21:b.SKE/M 22:a.AREA/H 23:b.SIMI+a.AREA/H"),
"2H":_d("1:a.FRA/E 2:a.PROB/E 3:b.ANG/M 4:a.GRS/E 5:b.RAT/M 6:a.SF+b.SF/E 7:b.CIR/E 8:b.INT/E 9:a.UNI/E 10:b.AVG/M 11:b.POL/M 12:a.TRI/M 13:a.PROB/E 14:b.CIR/E 15:ab/a.IND/M;c/a.SOL/M 16:b.VAR/M 17:a/a.SFE/E;b/b.SUB/M 18:a.GRS/M 19:a.CSQ/M 20:a.PROB/E 21:b.SIM/M 22:a.T3D/H 23:a.SUR/H 24:a.COG/H 25:a.ACC+a.CMP/H"),
"1HR":_d("1:a.HCF/E 2:a.SET/E 3:b.SIMI/E 4:a.TRI+a.AREA/E 5:a.PROB/E 6:a.IND/E 7:a.SFE/M 8:a.SF+b.SF/E 9:b.PER/M 10:b.TRA/M 11:a.CMP/M 12:a/a.PROB/M;b/b.SIM/E 13:a.PROB/E 14:b.CF/E 15:b.POL/M 16:a.REC/E 17:b.VAR/E 18:a.ACC/M 19:b.VEC/H 20:b.SKE/H 21:a/b.DIF/E;b/b.INQ/H 22:a.HIS/H 23:a.SFE/H 24:a.IND+a.CSQ/H 25:a.TRI/H"),
"2HR":_d("1:a.SFE/E 2:a.HCF/M 3:a.SDT/E 4:b.SEQ/E 5:a.AREA+a.UNI/E 6:b.PER/M 7:a.IND/E 8:a/b.INQ/E;b/b.LP/M 9:a.TRI+b.VOL/M 10:b.AVG/E 11:a.IND/E 12:a.GRS/M 13:b.INT/M 14:b.AVG/M 15:a.PROB/H 16:a.SUR/M 17:b.SUB/M 18:b.CIR/H 19:a.SET+a.PROB/H 20:b.CIR/E 21:b.SIM/E 22:a.T3D/H 23:b.SEQ/H 24:b.SIMI+b.VOL/H 25:a.COG/H 26:b.SKE/H")}
CN23={"1H":_d("1:a.SET/E 2:a/a.SFE/E;b/a.SOL/E 3:b.PER/E 4:a.PROB/E 5:a.AREA/M 6:b.PER/M 7:a.HCF/E 8:a/b.INQ/E;b/b.LP/M 9:a.SF+b.SF/E 10:a.TRI/M 11:a.SFE/H 12:a.GRS/E 13:b.CF/M 14:b.CIR/E 15:b.SUB/M 16:b.DIF/E 17:a.HIS/M 18:a.TRI+a.BEA+a.SDT/H 19:b.SEQ/H 20:a.PROB/H 21:a.T3D+b.VOL/H 22:a.COG/H 23:b.SIMI/H 24:a/b.TRA/H;b/b.SKE/H"),
"2H":_d("1:b.AVG/E 2:a.TRI/E 3:b.TRA/M 4:a/a.SOL/E;bcd/a.IND/E 5:b.RAT/E 6:a.FRA/E 7:b.INT/E 8:b.AVG/E 9:a.COG/E 10:a.AREA+a.SOL/M 11:a.PROB/E 12:a.IND/M 13:b.AVG/E 14:b.SIM/M 15:a/a.REC/M;b/a.SUR/M 16:a.SFE/M 17:a.ACC/M 18:b.DIF/H 19:b.FUN/H 20:a.AREA/H 21:b.SIM/H 22:b.VEC/M 23:b.VOL+b.SIMI/H 24:a.SFE+a.SOL/H")}
C.update({"2022-01":CJ22,"2022-06":CU22,"2023-01":CJ23,"2023-06":CU23,"2023-11":CN23})
SERIES+=[('2022-01', 'January 2022', 2022, 'j22.*', 'January2022'),('2022-06', 'June 2022', 2022, 'u22.*', 'June2022'),('2023-01', 'January 2023', 2023, 'j23.*', 'January2023'),('2023-06', 'June 2023', 2023, 'u23.*', 'June2023'),('2023-11', 'November 2023', 2023, 'n23.*', 'November2023')]
HAS_STEM|={('2022-06', '2H', 16), ('2023-06', '1HR', 21), ('2022-01', '2H', 5)}
NO_STEM|={('2022-01', '2HR', 7, 'b'), ('2023-06', '1HR', 12, 'b'), ('2023-06', '1H', 15, 'b'), ('2022-01', '1HR', 19, 'b'), ('2023-06', '2H', 17, 'b'), ('2023-11', '1H', 24, 'b'), ('2023-06', '2H', 15, 'c'), ('2022-06', '2H', 16, 'c')}
GIVEN.update({('2022-06','2H','16c'):['Completed Venn diagram, number of farmers in each region:', 'G only 13, S only 9, C only 24', 'G and S only 5, G and C only 12, S and C only 11', 'all three (G, S and C) 6, none of G, S, C 20', '$n(C)=53$ and 18 have goats and chickens'],
 ('2023-06','1HR','21b'):['$\\frac{dy}{dx}=3x^2-4x-9$']})
ADJ.update({("2023-06","1HR",21):("a",6),("2023-06","1HR",21):("a",6),("2023-01","2H",1):("q",6),("2023-01","2HR",1):("q",6)})

# 2024-2025 (classified from examiner reports)
CU24={"1H":_d("1:b.SEQ/E 2:a.PROB/M 3:a.HCF/E 4:b.PER/M 5:b.POL/M 6:a/a.SFE/E;b/a.SOL/M 7:a.SET/E 8:a.CMP/E 9:a.SF+b.SF/E 10:a.IND/E 11:a.TRI/E 12:a.SFE/M 13:a.PROB/E 14:b.PER/M 15:b.FUN/M 16:a.PROB/M 17:a.SUR/M 18:b.DIF/M 19:a.TRI/M 20:a.AREA/H 21:b.SKE/M 22:a.HIS/M 23:b.VOL/H 24:b.SEQ+b.POL/H 25:a.CSQ/H"),
"2H":_d("1:b.AVG/E 2:b.LP/E 3:a.SDT/E 4:a.FRA/E 5:a.TRI/E 6:a.UNI/M 7:a.AREA/M 8:b.RAT+b.PER/E 9:b.INT/E 10:b.SIM/E 11:a.SFE+a.SOL/E 12:b.AVG/E 13:b.CF/E 14:a/a.SFE/E;b/a.SOL/M 15:a/b.SUB/M;b/b.INQ/H 16:a.SET/M 17:b.VAR/E 18:a.COG/M 19:a.ACC/M 20:a.SFE/H 21:a.AREA/H 22:b.SIM/H 23:a.IND/H 24:b.VEC/H 25:b.SKE/H"),
"1HR":_d("1:b.AVG/E 2:a.PROB/E 3:b.RAT+b.PER/E 4:a.FRA/E 5:b.INT/E 6:a/b.VOL/E;b/a.CMP/M 7:a/a.IND/E;bc/a.SFE/E;d/b.INQ/M 8:a.AREA/E 9:a.COG/E 10:b.AVG/M 11:a.HCF/M 12:b.SIM/E 13:b.CIR/M 14:a/a.SFE/E;b/a.IND/M 15:a.TRI/E 16:a.HIS/M 17:a/a.IND/M;b/a.SUR/H 18:b.SIMI/M 19:b.DIF/M 20:a.CSQ/H 21:a.PROB/H 22:a.T3D/H 23:b.SEQ/H"),
"2HR":_d("1:a.HCF/E 2:b.TRA/M 3:b.AVG/M 4:a.SET/M 5:a.AREA/E 6:a/a.SOL/E;bc/a.IND/E;d/a.SFE/M 7:a.SOL/E 8:b.PER/E 9:a.SF+b.SF/E 10:a.AREA+a.TRI/M 11:b.CF/M 12:b.SIMI/M 13:a.AREA/M 14:a.PROB/M 15:a.AREA+b.POL/M 16:a.GRS/M 17:b.FUN/M 18:a.REC/M 19:a.ACC/M 20:b.INQ/E 21:a.COG/H 22:b.SIM/M 23:b.SKE/E 24:a/b.VOL/H;b/b.SIMI/M 25:b.VEC/H 26:a.SFE/M")}
CN24={"1H":_d("1:b.AVG/E 2:b.CON/M 3:ab/a.SFE/E;c/a.SOL/E 4:a.SET/E 5:b.VOL+a.UNI/M 6:a.HCF/M 7:b.PER/M 8:a/a.SOL/M;b/b.INQ/M 9:a.SF+b.SF/E 10:b.SIMI/E 11:a.GRS/E 12:a.TRI/M 13:a.PROB/E 14:b.VAR/M 15:a.SFE/E 16:a.AREA/M 17:a.SUR/M 18:a.HIS/M 19:b.SEQ/H 20:b.DIF/M 21:a.ACC/H 22:b.VOL/H 23:a.SOL/H 24:b.VEC/H 25:b.FUN/H"),
"2H":_d("1:a.FRA/E 2:a.ACC/E 3:a.TRI/E 4:b.PER/E 5:a.PROB/E 6:a.AREA/E 7:b.LP/E 8:b.AVG/E 9:b.INT/E 10:a.SOL/M 11:b.POL/M 12:a/a.SOL/M;b/b.SUB/E 13:b.CF/E 14:a.IND/M 15:a.REC/M 16:b.CIR/E 17:b.VEC/H 18:a.COG/M 19:b.SKE/H 20:b.INQ/M 21:a.SET/M 22:b.SIM/M 23:a.SFE/H 24:a.BEA+b.BEA+a.TRI/H 25:a.AREA+a.TRI/H")}
CU25={"1H":_d("1:b.AVG/E 2:a/b.PER/E;bc/a.ACC/E 3:b.POL/M 4:a.IND/E 5:b.PER/E 6:a/a.SOL/E;b/a.SFE/E 7:b.VOL/E 8:a.SF+b.SF/E 9:a.AREA+a.TRI/M 10:a.GRS/E 11:a.AREA/E 12:a.SFE/M 13:b.PER/E 14:a.PROB/E 15:a.SUR/M 16:b.FUN/M 17:a.HIS/M 18:b.VAR/M 19:b.SKE/M 20:a.TRI/M 21:a.PROB/M 22:b.SIM/M 23:b.VEC/H 24:b.SEQ/H 25:a.COG/H"),
"2H":_d("1:b.AVG/E 2:b.TRA/M 3:a.FRA/E 4:b.CON/M 5:b.SIMI/E 6:b.RAT/E 7:b.INT/E 8:b.SIM/E 9:a/b.INQ/E;b/b.LP/M 10:a.TRI/E 11:a.PROB/E 12:a.SFE/E 13:b.CF/E 14:a.GRS/E 15:a.IND/M 16:b.SUB/M 17:b.DIF/M 18:a.REC/E 19:b.INQ/M 20:ab/a.SET/E;c/a.PROB/M 21:b.PRF/M 22:a.ACC/H 23:a.SFE/H 24:a.T3D/H 25:a/a.CSQ/H;b/b.SKE/H 26:b.SIMI/H"),
"1HR":_d("1:a.HCF/E 2:a.ACC/E 3:a.FRA/E 4:a.PROB/E 5:a.SET/M 6:b.INQ/E 7:a.UNI/M 8:ab/a.IND/E;c/a.SFE/E 9:a.TRI/E 10:b.VOL/E 11:b.INT/M 12:b.CF/E 13:b.AVG/M 14:a.SF+b.SF/M 15:a/a.SOL/E;b/a.IND/M 16:a.REC/E 17:b.PRF/M 18:b.VAR/E 19:a.PROB/H 20:a.T3D/M 21:b.SKE/M 22:b.SIM/M 23:b.CIR/H 24:b.SEQ/H 25:a.AREA/H 26:b.SIMI/H"),
"2HR":_d("1:a/a.SFE/E;b/a.SOL/E 2:a.HCF/E 3:b.SIM/E 4:b.PER/E 5:b.TRA/E 6:a.IND/E 7:a.CMP/E 8:b.AVG/E 9:b.PER/E 10:a.COG/E 11:a.TRI+a.AREA/E 12:b.PER/E 13:a.SFE/E 14:a.PROB/M 15:b.CIR/M 16:a.SUR/M 17:b.SUB/M 18:b.VEC/E 19:b.FUN/M 20:a.HIS/M 21:b.INQ/M 22:b.DIF/H 23:a.T3D/H 24:a.COG/H 25:b.SKE/H 26:b.VOL/H")}
C.update({"2024-06":CU24,"2024-11":CN24,"2025-06":CU25})
SERIES+=[('2024-06', 'June 2024', 2024, 'u24.*', 'June2024'),('2024-11', 'November 2024', 2024, 'n24.*', 'November2024'),('2025-06', 'June 2025', 2025, 'u25.*', 'June2025')]
HAS_STEM|={('2025-06', '2H', 20), ('2024-06', '1HR', 6), ('2024-06', '2HR', 24)}
NO_STEM|={('2025-06', '2H', 20, 'c'), ('2025-06', '1H', 2, 'b')}
GIVEN.update({('2025-06','2H','20c'):['Venn diagram (n=120): $C$ only $=10$', '$C\\cap P$ only $=6$', '$C\\cap P\\cap T=12$', '$C\\cap T$ only $=15$', '$P$ only $=14$', '$P\\cap T$ only $=20$', '$T$ only $=14$', 'none $=29$'],
 ('2025-06','2H','25b'):['$28+24x-6x^2 = 52-6(x-2)^2$']})

# 2025 modular (classified from examiner reports)
CM25={"1H":_d("1:a.FRA/M 2:a.ACC/E 3:a.PROB/E 4:a.AREA/M 5:X 6:a.CMP/M 7:X 8:a.SET/H 9:a.IND/E 10:X 11:a.SFE/M 12:X 13:X 14:a.AREA/M 15:a.SOL/E 16:a.IND/M 17:X 18:X 19:a.SFE/H 20:a.SUR/M 21:X 22:X 23:a.T3D/H 24:X 25:a.CSQ/H"),
"2H":_d("1:X 2:b.VOL/E 3:b.PER/E 4:X 5:b.SEQ/E 6:X 7:X 8:b.AVG/M 9:X 10:X 11:X 12:b.SF/M 13:b.CIR/M 14:X 15:b.PER/H 16:b.AVG/E 17:b.SF/M 18:b.VAR/E 19:X 20:b.PRF/H 21:b.FUN/H 22:b.DIF/M 23:X 24:b.SEQ/M 25:X 26:b.VEC/H 27:b.SKE/H"),
"1HR":_d("1:a.ACC/E 2:X 3:X 4:X 5:a.IND/E 6:a.SOL/E 7:a.UNI/E 8:a.TRI/M 9:a/a.IND/M;bc/a.SFE/M 10:a.CMP/M 11:a.PROB/E 12:X 13:a.TRI/M 14:X 15:a/a.SOL/E;b/a.SFE/M 16:a.SUR/M 17:X 18:a.CSQ/H 19:a.AREA/M 20:X 21:a.HIS/M 22:X 23:a.COG/H 24:a.SFE/H"),
"2HR":_d("1:b.AVG/E 2:X 3:X 4:b.TRA/M 5:X 6:b.SF/E 7:X 8:X 9:a/b.INQ/E;b/b.LP/M 10:b.POL/E 11:b.CF/E 12:X 13:b.SF/M 14:X 15:X 16:X 17:b.FUN/M 18:b.CIR/M 19:b.DIF/H 20:X 21:X 22:b.SIM/M 23:X 24:b.SEQ/H 25:X")}
C.update({"2025-06M":CM25})
SERIES+=[('2025-06M', 'June 2025 Modular', 2025, 'm25.*', 'June2025')]
HAS_STEM|=set()
NO_STEM|=set()
GIVEN.update({})

# 2025 modular (classified from examiner reports)
CN25={"1H":_d("1:b.AVG/E 2:a.ACC/M 3:b.CON/M 4:b.AVG/E 5:a.FRA/E 6:b.RAT/E 7:a.ACC/E 8:a.IND/E 9:b.PER/M 10:ad/a.IND/E;b/b.INQ/M;c/a.SFE/E 11:a.TRI/M 12:b.POL/M 13:a.PROB/E 14:a/a.SFE/E;b/a.SOL/M 15:a.AREA/E 16:b.AVG/E 17:a.SUR/M 18:b.SUB/E 19:a.TRI/E 20:a.COG/E 21:a.CSQ/M 22:a.PROB/H 23:a.SFE/M 24:b.SKE/M 25:b.INQ/M 26:a.T3D+b.VOL/H 27:b.VEC/M 28:b.SIM/H"),
"2H":_d("1:a.COG/E 2:b.SIM/E 3:a.FRA/M 4:b.SIMI/E 5:b.PER/E 6:a.AREA/M 7:a.SOL/E 8:a.SF+b.SF/E 9:a.PROB/M 10:a/b.INQ/E;b/b.LP/M 11:a.AREA/E 12:a.GRS/M 13:a.IND/M 14:b.CF/M 15:b.CIR/M 16:a.REC/E 17:b.VAR/E 18:a.SET/M 19:b.FUN/M 20:a.SOL/H 21:a.HIS/M 22:b.DIF/M 23:b.SIMI/H 24:a.ACC/M 25:b.SEQ/M 26:b.VOL/H")}
CU26={"1H":_d("1:a.FRA/e 2:a.TRI/e 3:a.SET/e 4:a.SDT/m 5:ab/a.SFE/e;c/b.SUB/e;d/b.INQ/e 6:a.IND/e 7:a.PROB/e 8:a.UNI/e 9:a.SF+b.SF/e 10:b.SIM/e 11:a.AREA/m 12:a/a.IND/m;b/a.SFE/m 13:a.PROB/e 14:b.PER/m 15:a.COG/e 16:a.TRI/e 17:a.SUR/m 18:a.SFE/m 19:b.VAR/m 20:a.ACC/h 21:b.DIF/h 22:a.HIS/m 23:a.PROB/h 24:a.CSQ/h 25:a.T3D/h"),
"2H":_d("1:a.HCF/e 2:b.SEQ/e 3:b.AVG/e 4:b.PER/e 5:b.TRA/m 6:b.POL/e 7:b.VOL/e 8:b.PER/e 9:ab/a.IND/e;cd/a.SFE/e 10:b.PER/m 11:a.HCF/m 12:a.SET/e 13:b.AVG/m 14:b.CF/e 15:a.AREA/m 16:b.FUN/e 17:a.REC/m 18:b.SUB/m 19:b.CIR/m 20:a.PROB/m 21:a.GRS/m 22:b.VEC/h 23:b.SIM/h 24:b.SIMI/h 25:b.SEQ/h 26:b.SKE/h"),
"1HR":_d("1:a.FRA/e 2:a.HCF/e 3:a.IND/e 4:a.ACC/e 5:a.PROB/e 6:b.SIMI/e 7:b.INQ/e 8:a.SFE/e 9:b.AVG/m 10:b.INT/e 11:b.VOL/m 12:b.SIM/e 13:a.COG/e 14:b.CF/e 15:b.POL/m 16:a.SFE/m 17:b.DIF/m 18:a.PROB/m 19:b.CIR/m 20:b.VAR/h 21:a.SET/m 22:a.TRI/m 23:b.FUN/h 24:a.COG/h 25:b.VEC/h 26:a.IND/h"),
"2HR":_d("1:a.TRI/e 2:b.SEQ/e 3:a.SET/e 4:a/a.SOL/e;b/a.SFE/e;cd/a.IND/e 5:b.RAT/m 6:b.AVG/m 7:a.SF+b.SF/e 8:b.PER/e 9:a.UNI/e 10:a.CMP/e 11:a.TRI+a.AREA/m 12:b.LP/m 13:a.GRS/e 14:a.PROB/m 15:b.AVG/e 16:a.IND/m 17:a.REC/e 18:b.VEC/e 19:a.HIS/m 20:b.SUB/m 21:a.ACC/m 22:b.SIM/h 23:b.SIMI/h 24:b.POL+a.AREA/h 25:b.SKE/h 26:b.SEQ/h 27:b.PER/h")}
CM26={"1H":_d("1:X 2:X 3:abc/a.IND/e;de/a.ACC/e 4:a.AREA/m 5:a/a.SET/m;b/a.PROB/e 6:X 7:X 8:a.CMP/e 9:a.SFE/e 10:a.COG/e 11:a.PROB/m 12:X 13:a.PROB/e 14:a.GRS/m 15:X 16:a/a.CSQ/h;b/a.SUR/m 17:a.COG/m 18:X 19:a.T3D/m 20:a.SFE/h 21:a.HIS/m 22:X 23:a.AREA/h 24:a.CSQ/h"),
"2H":_d("1:b.SF/e 2:b.INQ/e 3:b.SF/e 4:b.AVG/e 5:X 6:b.LP/m 7:a/b.INT/e;b/b.PER/m 8:X 9:b.SF/e 10:X 11:b.CF/e 12:X 13:b.SIM/e 14:X 15:b.CIR/m 16:b.SUB/m 17:b.AVG/m 18:X 19:X 20:b.VOL/h 21:b.VEC/h 22:b.SEQ/h 23:b.DIF/h 24:X"),
"1HR":_d("1:X 2:X 3:a/a.SFE/e;b/a.SOL/m 4:a.TRI/e 5:X 6:a.SET/e 7:a.CMP/e 8:a.AREA/m 9:a.SFE/e 10:a.IND/e 11:a.TRI/m 12:X 13:a.PROB/m 14:X 15:a/a.SFE/e;b/a.IND/m 16:a/a.SFE/m;b/a.SOL/m 17:a.AREA/m 18:X 19:a.GRS/e 20:X 21:X 22:a.CSQ/m 23:a.HIS/m 24:a.COG/h 25:a.T3D/h 26:X"),
"2HR":_d("1:b.SF/e 2:b.SIMI/e 3:b.INQ/e 4:X 5:X 6:X 7:X 8:b.AVG/m 9:b.SIM/e 10:b.INT/e 11:b.VOL/m 12:X 13:b.CF/m 14:b.CIR/m 15:X 16:b.VAR/m 17:b.FUN/m 18:b.VEC/m 19:X 20:b.VOL/h 21:X 22:X 23:b.DIF/h 24:X 25:X")}
C.update({"2025-11":CN25,"2026-06":CU26,"2026-06M":CM26})
SERIES+=[('2025-11', 'November 2025', 2025, 'n25.*', 'November2025'),('2026-06', 'June 2026', 2026, 'u26.*', 'June2026'),('2026-06M', 'June 2026 Modular', 2026, 'm26.*', 'June2026')]
HAS_STEM|=set()
NO_STEM|={('2026-06M', '1HR', 16, 'b')}
GIVEN.update({('2026-06M','1H','5b'):['Venn diagram: only A = 3, 7, 11', 'A and B = 2, 5', 'only B = 1, 8, 10, 12', 'in neither = 4, 6, 9'],
 ('2026-06M','1HR','16b'):['$x^2 + 10x - 68 = 0$']})
