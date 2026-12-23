import sys,os,math,csv,re
sys.path.insert(0,os.path.expanduser('~/work'))
from sexp import *
pcb=sys.argv[1]; out=sys.argv[2]
root=parse(open(pcb,encoding='utf-8').read())
# Reference -> (Comment, LCSC#)
M={}
def m(refs,comment,lcsc):
    for r in refs.split(','): M[r.strip()]=(comment,lcsc)
m('C1,C2','33pF 50V C0G 0805','C107115')
m('C3,C5,C6,C7,C8,C10,C11,C13,C14,C18','100nF 50V X7R 0805','C1711')
m('C4,C9','4.7uF 0805','C1779')
m('C12','1uF 0805','C28323')
m('C19','10uF 1206','C9807')
m('C20','22uF 1206','C12891')
m('D8','SMBJ20A unidirectional SMB','C2803672')
m('FB1','BLM21PG331SN1D 0805','C74764')
m('J2','JST B04B-XASK-1','C264994')
m('J4,J5,J6,J7','JST B06B-XASK-1','C264995')
m('J8,J12','XT60-M','C98733')
m('J10','XT60-F','C98734')
m('J9,J13,J14','HRO TYPE-C-31-M-12','C165948')
m('R1,R2,R3','2k 1/4W MF','C58593')
m('R5,R25,R26','5.1k 1/4W MF','C58591')
m('R4,R6,R7,R9,R10,R11,R12,R13,R14,R15,R16,R20,R21,R23,R24,R27,R28','10k 1/4W MF','C57436')
m('R8,R19','15k 1/4W','C63491')
m('R17,R18','20k 1/4W MF','C58594')
m('R22','51k 1/4W MF','C119363')
m('U2','STM32F446RET6','C69336')
m('U3','Female header 1x8 2.54 (for GY-521)','C27438')
m('U8','USBLC6-2SC6','C7519')
m('U9','AZ1117CH-3.3TRG1','C92102')
m('Y1','8MHz HC-49S 20pF','C21263')
rows=[];seen=set()
for fp in find(root,'footprint'):
    ref=[p[2] for p in find(fp,'property') if p[1]=='Reference'][0]
    seen.add(ref)
    if ref not in M: continue
    at=first(fp,'at'); X=float(at[1]); Y=float(at[2]); th=float(at[3]) if len(at)>3 else 0.0
    layer=first(fp,'layer')[1]
    pads=[p for p in find(fp,'pad') if p[2]!='np_thru_hole']
    smd=any(p[2]=='smd' for p in pads)
    if smd:
        cx,cy=X,Y
    else:
        t=math.radians(th); xs=[];ys=[]
        for p in pads:
            a=first(p,'at'); x=float(a[1]); y=float(a[2])
            xs.append(X+x*math.cos(t)+y*math.sin(t)); ys.append(Y-x*math.sin(t)+y*math.cos(t))
        cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2
    lib=first(fp,'property')  # unused
    fpname=fp[1].split(':')[-1]
    corr={'U2':270,'U8':270,'U9':180,'U3':90,'Y1':270,'D1':180,'D2':180,'D3':180,'D4':180,'D5':180,'D6':180}
    rows.append((ref,cx,cy,'Top' if layer=='F.Cu' else 'Bottom',(th+corr.get(ref,0))%360,fpname))
missing=sorted(set(M)-seen); print('mapped but not on board:',missing)
def key(r): return (re.sub(r'\d','',r), int(re.sub(r'\D','',r) or 0))
rows.sort(key=lambda r:key(r[0]))
with open(os.path.join(out,'CPL_JLCPCB.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['Designator','Mid X','Mid Y','Layer','Rotation'])
    for ref,cx,cy,l,th,_ in rows: w.writerow([ref,f'{cx:.3f}mm',f'{-cy:.3f}mm',l,f'{th:.1f}'])
groups={}
for ref,cx,cy,l,th,fpn in rows:
    c,lc=M[ref]; groups.setdefault((c,lc,fpn),[]).append(ref)
with open(os.path.join(out,'BOM_JLCPCB.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['Comment','Designator','Footprint','JLCPCB Part #'])
    for (c,lc,fpn),refs in sorted(groups.items(),key=lambda kv:key(kv[1][0])):
        w.writerow([c,','.join(sorted(refs,key=key)),fpn,lc])
print('placed parts:',len(rows),' BOM lines:',len(groups))
print('NOT placed:',sorted(seen-set(M),key=key))
