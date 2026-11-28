# tiny chess engine
import json,os,sys
from urllib import request as R,error as E
MT=100000
BG=120000
V=[0,100,320,330,500,900,0]
# Piece-square tables,rank 8 first. Index for white:(7-rank)*8+file,
# for black:rank*8+file (the table is mirrored for black).
_Q="kkkkkkkkuuuuuuuummoqqommllmppmllkkkookkkljikkijllmmggmmlkkkkkkkkaceeeecacgkkkkgcekmnnmkeelnoonleeknoonkeelmnnmlecgkllkgcaceeeecagiiiiiigikkkkkkiiklmmlkiillmmlliikmmmmkiimmmmmmiilkkkkligiiiiiigkkkkkkkklmmmmmmljkkkkkkjjkkkkkkjjkkkkkkjjkkkkkkjjkkkkkkjkkkllkkkgiijjiigikkkkkkiikllllkijkllllkjkkllllkjilllllkiiklkkkkigiijjiigeccaacceeccaacceeccaacceeccaaccegeecceegiggggggiookkkkoooqmkkmqoaceggecaegikkigeeioqqoieeiqssqieeiqssqieeioqqoieeekkkkeeaeeeeeea"
PST=[None]+[[5*(ord(c)-107)for c in _Q[i*64:i*64+64]]for i in range(7)]
ND=[14,18,31,33,-14,-18,-31,-33]
KD=[1,15,16,17,-1,-15,-16,-17]
BD=[15,17,-15,-17]
RD=[1,16,-1,-16]
SQ=[s for s in range(128) if not s&0x88]
# Zobrist keys from a fixed LCG seed:deterministic across runs.
_z=123456789;Z=[]
for _ in range(1689):_z=(_z*6364136223846793005+1)&0xFFFFFFFFFFFFFFFF;Z.append(_z)
ZS=Z[1664]
ZC=Z[1665:1681]
ZE=Z[1681:1689]
B=[0]*128; S=1; C=0; E=-1; H=0; KW=4; KB=116; PA=[]; N=0; ABORT=False
TT=[None]*65536
KL=[[0,0]for _ in range(64)]
HI=[[0]*16384 for _ in range(2)]
def at(q,by):
    for t in (q-16*by-1,q-16*by+1):
        if not t&0x88 and B[t]==by:
            return True
    for d in ND:
        t=q+d
        if not t&0x88 and B[t]==2*by:
            return True
    for d in KD:
        t=q+d
        if not t&0x88 and B[t]==6*by:
            return True
    for d in BD:
        t=q+d
        while not t&0x88:
            p=B[t]
            if p:
                if p==3*by or p==5*by:
                    return True
                break
            t += d
    for d in RD:
        t=q+d
        while not t&0x88:
            p=B[t]
            if p:
                if p==4*by or p==5*by:
                    return True
                break
            t += d
    return False
def gn():
    ms=[]
    lr=7 if S>0 else 0
    sr0=1 if S>0 else 6
    for s in SQ:
        p=B[s]
        if not p or (p>0)!=(S>0):
            continue
        a=p if p>0 else -p
        if a==1:
            d=16*S
            t=s+d
            if not t&0x88 and not B[t]:
                if (t>>4)==lr:
                    for q in (5,4,3,2):
                        ms.append(s|t<<7|q<<14)
                else:
                    ms.append(s|t<<7)
                    if (s>>4)==sr0 and not B[t+d]:
                        ms.append(s|t+d<<7|1<<17)
            for dd in (d-1,d+1):
                t=s+dd
                if t&0x88:
                    continue
                q=B[t]
                if q and (q>0)!=(S>0):
                    if (t>>4)==lr:
                        for pr in (5,4,3,2):
                            ms.append(s|t<<7|pr<<14)
                    else:
                        ms.append(s|t<<7)
                elif t==E:
                    ms.append(s|t<<7|2<<17)
        elif a==2:
            for d in ND:
                t=s+d
                if t&0x88:
                    continue
                q=B[t]
                if not q or (q>0)!=(S>0):
                    ms.append(s|t<<7)
        elif a==6:
            for d in KD:
                t=s+d
                if t&0x88:
                    continue
                q=B[t]
                if not q or (q>0)!=(S>0):
                    ms.append(s|t<<7)
            if s==(4 if S>0 else 116):
                for bit,d,fl in ((1 if S>0 else 4,1,3),
                                   (2 if S>0 else 8,-1,4)):
                    if C&bit and not B[s+d] and not B[s+2*d] \
                            and (d>0 or not B[s-3]) \
                            and B[s+3*d if d>0 else s-4]==4*S \
                            and not at(s,-S) and not at(s+d,-S) \
                            and not at(s+2*d,-S):
                        ms.append(s|s+2*d<<7|fl<<17)
        else:
            ds=BD if a==3 else RD if a==4 else BD+RD
            for d in ds:
                t=s+d
                while not t&0x88:
                    q=B[t]
                    if not q:
                        ms.append(s|t<<7)
                    else:
                        if (q>0)!=(S>0):
                            ms.append(s|t<<7)
                        break
                    t += d
    return ms
def mk(m):
    global S,C,E,H,KW,KB
    s=m&127; t=m>>7&127; pr=m>>14&7; fl=m>>17&7; p=B[s]
    if fl==2:
        cp=B[t-16*S]
    else:
        cp=B[t]
    u=(m,cp,C,E,H,KW,KB)
    H ^= Z[(p+6)*128+s]
    if fl==2:
        cs=t-16*S
        H ^= Z[(cp+6)*128+cs]
        B[cs]=0
    elif cp:
        H ^= Z[(cp+6)*128+t]
    np=pr*S if pr else p
    H ^= Z[(np+6)*128+t]
    B[t]=np
    B[s]=0
    if p==6 or p==-6:
        if S>0:
            KW=t
        else:
            KB=t
    if fl==3:
        B[t-1]=4*S
        B[t+1]=0
        H ^= Z[(4*S+6)*128+t+1]^Z[(4*S+6)*128+t-1]
    elif fl==4:
        B[t+1]=4*S
        B[t-2]=0
        H ^= Z[(4*S+6)*128+t-2]^Z[(4*S+6)*128+t+1]
    nc=C
    if s==0 or t==0:
        nc &= ~2
    if s==7 or t==7:
        nc &= ~1
    if s==112 or t==112:
        nc &= ~8
    if s==119 or t==119:
        nc &= ~4
    if s==4 or t==4:
        nc &= ~3
    if s==116 or t==116:
        nc &= ~12
    if nc!=C:
        H ^= ZC[C]^ZC[nc]
        C=nc
    oe=E
    E=s+16*S if fl==1 else -1
    if oe!=-1:
        H ^= ZE[oe&7]
    if E!=-1:
        H ^= ZE[E&7]
    S=-S
    H ^= ZS
    return u
def um(u):
    global S,C,E,H,KW,KB
    m,cp,C0,E0,H0,KW0,KB0=u
    s=m&127
    t=m>>7&127
    pr=m>>14&7
    fl=m>>17&7
    ms=-S
    p=B[t]
    B[s]=ms if pr else p
    if fl==2:
        B[t]=0
        B[t-16*ms]=cp
    else:
        B[t]=cp
    if fl==3:
        B[t+1]=4*ms
        B[t-1]=0
    elif fl==4:
        B[t-2]=4*ms
        B[t+1]=0
    S=-S
    C=C0
    E=E0
    H=H0
    KW=KW0
    KB=KB0
def ev():
    s=nq=bw=bb=0
    for q in SQ:
        p=B[q]
        if not p:
            continue
        a=p if p>0 else -p
        if a==5:
            nq += 1
        elif a==3:
            if p>0:
                bw += 1
            else:
                bb += 1
        r=q>>4
        f=q&7
        i=(7-r)*8+f if p>0 else r*8+f
        v=PST[a][i] if a==6 else V[a]+PST[a][i]
        s += v if p>0 else -v
    if nq==0:
        for kq,sg in ((KW,1),(KB,-1)):
            r=kq>>4
            f=kq&7
            i=(7-r)*8+f if sg>0 else r*8+f
            s += sg*(PST[7][i]-PST[6][i])
    if bw==2:
        s += 25
    if bb==2:
        s -= 25
    return s*S
def od(ms,ttm,ply):
    def sc(m):
        if m==ttm:
            return 10000000
        t=m>>7&127
        v=B[t]
        s=0
        if v:
            av=v if v>0 else -v
            ap=B[m&127]
            ap=ap if ap>0 else -ap
            s=10000+V[av]*10-V[ap] // 10
        elif (m>>17&7)==2:
            s=10000+100
        if m>>14&7:
            s += 9000+(m>>14&7)*100
        if ply<64:
            if m==KL[ply][0]:
                s += 5000
            elif m==KL[ply][1]:
                s += 4000
            elif not v and not (m>>14&7):
                h=HI[0 if S>0 else 1][(m&127)*128+t]
                s += h // 8 if h // 8<3000 else 3000
        return s
    ms.sort(key=sc,reverse=True)
def qs(al,be,ply):
    global N,ABORT
    if ABORT:
        return 0
    N += 1
    if N>BG:
        ABORT=True
        return 0
    if ply>64:
        return ev()
    kq=KW if S>0 else KB
    ck=at(kq,-S)
    if not ck:
        st=ev()
        if st>=be:
            return be
        if st>al:
            al=st
    else:
        al=-MT
    ms=gn()
    cc=[]
    for m in ms:
        t=m>>7&127
        if ck or B[t] or (m>>17&7)==2 or (m>>14&7):
            cc.append(m)
    od(cc,0,ply)
    lg=0
    for m in cc:
        if not ck:
            fl=m>>17&7
            t=m>>7&127
            v=B[t]
            val=V[v if v>0 else -v] if v else 0
            if fl==2:
                val=100
            if m>>14&7:
                val += 800
            if st+val+200<al:
                continue
        u=mk(m)
        if at(KW if S<0 else KB,S):
            um(u)
            continue
        lg += 1
        sc=-qs(-be,-al,ply+1)
        um(u)
        if ABORT:
            return 0
        if sc>=be:
            return be
        if sc>al:
            al=sc
    if ck and lg==0:
        return -MT+ply
    return al
def nmk():
    global S,E,H
    u=(E,H)
    if E!=-1:
        H ^= ZE[E&7]
    E=-1
    S=-S
    H ^= ZS
    return u
def nuk(u):
    global S,E,H
    E,H=u
    S=-S
def sr(d,al,be,ply,nm=False):
    global N,ABORT
    if ABORT:
        return 0
    N += 1
    if N>BG:
        ABORT=True
        return 0
    if H in PA:
        return 0
    if d<=0:
        return qs(al,be,ply)
    PA.append(H)
    try:
        e=TT[H&65535]
        ttm=0
        if e and e[0]==H:
            ttm=e[4]
            if e[1]>=d and abs(e[2])<MT-500:
                if e[3]==0:
                    return e[2]
                if e[3]==1 and e[2]>=be:
                    return e[2]
                if e[3]==2 and e[2]<=al:
                    return e[2]
        ck=at(KW if S>0 else KB,-S)
        if d>=3 and not ck and not nm and ev()>=be:
            has=False
            for q in SQ:
                p=B[q]
                if p and (p>0)==(S>0):
                    a=p if p>0 else -p
                    if 2<=a<=5:
                        has=True
                        break
            if has:
                u=nmk()
                sc=-sr(d-3,-be,1-be,ply+1,True)
                nuk(u)
                if ABORT:
                    return 0
                if sc>=be:
                    return be
        ms=gn()
        od(ms,ttm,ply)
        ao=al
        bt=-MT
        bm=0
        fg=2
        lg=0
        sd=0
        for m in ms:
            t=m>>7&127
            ic=B[t]!=0 or (m>>17&7)==2
            u=mk(m)
            if at(KW if S<0 else KB,S):
                um(u)
                continue
            lg += 1
            if not ic and not (m>>14&7) and sd>=3 \
                    and d>=3 and not ck:
                sc=-sr(d-2,-be,-al,ply+1)
                if sc>al:
                    sc=-sr(d-1,-be,-al,ply+1)
            else:
                sc=-sr(d-1,-be,-al,ply+1)
            um(u)
            sd += 1
            if ABORT:
                return 0
            if sc>bt:
                bt=sc
                bm=m
            if sc>al:
                al=sc
            if al>=be:
                fg=1
                if not B[m>>7&127] and not (m>>14&7) and ply<64:
                    KL[ply][1]=KL[ply][0]
                    KL[ply][0]=m
                    HI[0 if S>0 else 1][(m&127)*128+(m>>7&127)] += d*d
                break
        if lg==0:
            return -MT+ply if ck else 0
        if fg!=1:
            fg=0 if bt>ao else 2
        if abs(bt)<MT-500:
            TT[H&65535]=(H,d,bt,fg,bm)
        return bt
    finally:
        PA.pop()
def rt():
    global N,ABORT,PA
    N=0; ABORT=False; PA=[H]
    ms=gn()
    lg=[]
    for m in ms:
        u=mk(m)
        if at(KW if S<0 else KB,S):
            um(u)
            continue
        lg.append(m)
        um(u)
    if not lg:
        return None
    if len(lg)==1:
        return lg[0]
    od(lg,0,0)
    bm=lg[0]
    for d in range(1,17):
        a=-MT
        bt=None
        for m in lg:
            u=mk(m)
            sc=-sr(d-1,-MT,-a,1)
            um(u)
            if ABORT:
                break
            if sc>a:
                a=sc
                bt=m
        if ABORT or bt is None:
            break
        bm=bt
        od(lg,bm,0)
    return bm
def ps(fen):
    global B,S,C,E,H,KW,KB
    B=[0]*128; C=0; E=-1
    pp=fen.split()
    for ri,row in enumerate(pp[0].split('/')):
        r=7-ri
        f=0
        for ch in row:
            if ch.isdigit():
                f += int(ch)
            else:
                p='pnbrqk'.index(ch.lower())+1
                B[r*16+f]=p if ch.isupper() else -p
                f += 1
    S=1 if pp[1]=='w' else -1
    if len(pp)>2:
        for ch in pp[2]:
            C |= {'K':1,'Q':2,'k':4,'q':8}.get(ch,0)
    if len(pp)>3 and pp[3]!='-':
        E=(int(pp[3][1])-1)*16+(ord(pp[3][0])-97)
    KW=next(s for s in SQ if B[s]==6)
    KB=next(s for s in SQ if B[s]==-6)
    H=0
    for s in SQ:
        p=B[s]
        if p:
            H ^= Z[(p+6)*128+s]
    if S<0:
        H ^= ZS
    H ^= ZC[C]
    if E!=-1:
        H ^= ZE[E&7]
def uc(m):
    s=m&127
    t=m>>7&127
    pr=m>>14&7
    r='abcdefgh'[s&7]+str((s>>4)+1)+'abcdefgh'[t&7]+str((t>>4)+1)
    if pr:
        r += 'nbrq'[pr-2]
    return r
def po(ph,bd):
    rq=R.Request(URL+ph,data=json.dumps(bd).encode(),headers={'content-type':'application/json'})
    try:
        with R.urlopen(rq) as rs:
            return json.load(rs)
    except E.HTTPError as e:sys.exit(e)
def mn():
    while True:
        g=po('/game',{})
        if g['status']=='done':break
        while g['status']=='your_move':
            try:ps(g['fen']);m=rt();u=uc(m) if m is not None else None
            except Exception:u=None
            if not u or u not in g['legal_moves']:u=g['legal_moves'][0]
            g=po('/move',{'game':g['game'],'move':u})
        print(f"{g['game']}:{g['outcome']}/{g['reason']}",file=sys.stderr)
    print(f"done:{g['wins']}W {g['draws']}D {g['losses']}L",file=sys.stderr)
if __name__=='__main__':
    URL=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('no env url')
    mn()