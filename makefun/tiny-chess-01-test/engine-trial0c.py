# Tiny chess engine, rewritten from scratch in this session.
# 0x88 board, negamax + alpha-beta, quiescence (captures, promotions and
# every reply to a check), transposition table, MVV-LVA + killer ordering,
# iterative deepening with a fixed node budget per move (deterministic:
# no clock, no randomness). Talks to the make.fun env over HTTP.
import json
import os
import sys
import urllib.error
import urllib.request

MATE = 100000
BUDGET = 120000
V = [0, 100, 320, 330, 500, 900, 0]
# Piece-square tables, rank 8 first. Index for white: (7-rank)*8+file,
# for black: rank*8+file (the table is mirrored for black).
PST = [None,
 [0, 0, 0, 0, 0, 0, 0, 0,
  50, 50, 50, 50, 50, 50, 50, 50,
  10, 10, 20, 30, 30, 20, 10, 10,
  5, 5, 10, 25, 25, 10, 5, 5,
  0, 0, 0, 20, 20, 0, 0, 0,
  5, -5, -10, 0, 0, -10, -5, 5,
  5, 10, 10, -20, -20, 10, 10, 5,
  0, 0, 0, 0, 0, 0, 0, 0],
 [-50, -40, -30, -30, -30, -30, -40, -50,
  -40, -20, 0, 0, 0, 0, -20, -40,
  -30, 0, 10, 15, 15, 10, 0, -30,
  -30, 5, 15, 20, 20, 15, 5, -30,
  -30, 0, 15, 20, 20, 15, 0, -30,
  -30, 5, 10, 15, 15, 10, 5, -30,
  -40, -20, 0, 5, 5, 0, -20, -40,
  -50, -40, -30, -30, -30, -30, -40, -50],
 [-20, -10, -10, -10, -10, -10, -10, -20,
  -10, 0, 0, 0, 0, 0, 0, -10,
  -10, 0, 5, 10, 10, 5, 0, -10,
  -10, 5, 5, 10, 10, 5, 5, -10,
  -10, 0, 10, 10, 10, 10, 0, -10,
  -10, 10, 10, 10, 10, 10, 10, -10,
  -10, 5, 0, 0, 0, 0, 5, -10,
  -20, -10, -10, -10, -10, -10, -10, -20],
 [0, 0, 0, 0, 0, 0, 0, 0,
  5, 10, 10, 10, 10, 10, 10, 5,
  -5, 0, 0, 0, 0, 0, 0, -5,
  -5, 0, 0, 0, 0, 0, 0, -5,
  -5, 0, 0, 0, 0, 0, 0, -5,
  -5, 0, 0, 0, 0, 0, 0, -5,
  -5, 0, 0, 0, 0, 0, 0, -5,
  0, 0, 0, 5, 5, 0, 0, 0],
 [-20, -10, -10, -5, -5, -10, -10, -20,
  -10, 0, 0, 0, 0, 0, 0, -10,
  -10, 0, 5, 5, 5, 5, 0, -10,
  -5, 0, 5, 5, 5, 5, 0, -5,
  0, 0, 5, 5, 5, 5, 0, -5,
  -10, 5, 5, 5, 5, 5, 0, -10,
  -10, 0, 5, 0, 0, 0, 0, -10,
  -20, -10, -10, -5, -5, -10, -10, -20],
 [-30, -40, -40, -50, -50, -40, -40, -30,
  -30, -40, -40, -50, -50, -40, -40, -30,
  -30, -40, -40, -50, -50, -40, -40, -30,
  -30, -40, -40, -50, -50, -40, -40, -30,
  -20, -30, -30, -40, -40, -30, -30, -20,
  -10, -20, -20, -20, -20, -20, -20, -10,
  20, 20, 0, 0, 0, 0, 20, 20,
  20, 30, 10, 0, 0, 10, 30, 20],
 [-50, -40, -30, -20, -20, -30, -40, -50,
  -30, -20, -10, 0, 0, -10, -20, -30,
  -30, -10, 20, 30, 30, 20, -10, -30,
  -30, -10, 30, 40, 40, 30, -10, -30,
  -30, -10, 30, 40, 40, 30, -10, -30,
  -30, -10, 20, 30, 30, 20, -10, -30,
  -30, -30, 0, 0, 0, 0, -30, -30,
  -50, -30, -30, -30, -30, -30, -30, -50]]

ND = [14, 18, 31, 33, -14, -18, -31, -33]
KD = [1, 15, 16, 17, -1, -15, -16, -17]
BD = [15, 17, -15, -17]
RD = [1, 16, -1, -16]
SQ = [s for s in range(128) if not s & 0x88]

# Zobrist keys from a fixed LCG seed: deterministic across runs.
_z = 123456789
Z = []
for _ in range(13 * 128 + 1 + 16 + 8):
    _z = (_z * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
    Z.append(_z)
ZSIDE = Z[13 * 128]
ZC = Z[13 * 128 + 1:13 * 128 + 17]
ZE = Z[13 * 128 + 17:13 * 128 + 25]

B = [0] * 128
S = 1
C = 0
E = -1
H = 0
KW = 4
KB = 116
PATH = []
N = 0
ABORT = False
TT = [None] * 65536
KILL = [[0, 0] for _ in range(64)]
HIST = [[0] * 16384 for _ in range(2)]


def att(q, by):
    """Is square q attacked by side by (1 white, -1 black)?"""
    for t in (q - 16 * by - 1, q - 16 * by + 1):
        if not t & 0x88 and B[t] == by:
            return True
    for d in ND:
        t = q + d
        if not t & 0x88 and B[t] == 2 * by:
            return True
    for d in KD:
        t = q + d
        if not t & 0x88 and B[t] == 6 * by:
            return True
    for d in BD:
        t = q + d
        while not t & 0x88:
            p = B[t]
            if p:
                if p == 3 * by or p == 5 * by:
                    return True
                break
            t += d
    for d in RD:
        t = q + d
        while not t & 0x88:
            p = B[t]
            if p:
                if p == 4 * by or p == 5 * by:
                    return True
                break
            t += d
    return False


def gen():
    """Pseudo-legal moves, packed: from | to<<7 | promo<<14 | flag<<17.
    Flags: 1 double pawn push, 2 en passant, 3 castle kingside, 4 queenside."""
    ms = []
    for s in SQ:
        p = B[s]
        if not p or (p > 0) != (S > 0):
            continue
        a = p if p > 0 else -p
        if a == 1:
            d = 16 * S
            t = s + d
            if not t & 0x88 and not B[t]:
                if (t >> 4) == (7 if S > 0 else 0):
                    for q in (5, 4, 3, 2):
                        ms.append(s | t << 7 | q << 14)
                else:
                    ms.append(s | t << 7)
                    if (s >> 4) == (1 if S > 0 else 6) and not B[t + d]:
                        ms.append(s | t + d << 7 | 1 << 17)
            for dd in (d - 1, d + 1):
                t = s + dd
                if t & 0x88:
                    continue
                q = B[t]
                if q and (q > 0) != (S > 0):
                    if (t >> 4) == (7 if S > 0 else 0):
                        for pr in (5, 4, 3, 2):
                            ms.append(s | t << 7 | pr << 14)
                    else:
                        ms.append(s | t << 7)
                elif t == E:
                    ms.append(s | t << 7 | 2 << 17)
        elif a == 2:
            for d in ND:
                t = s + d
                if t & 0x88:
                    continue
                q = B[t]
                if not q or (q > 0) != (S > 0):
                    ms.append(s | t << 7)
        elif a == 6:
            for d in KD:
                t = s + d
                if t & 0x88:
                    continue
                q = B[t]
                if not q or (q > 0) != (S > 0):
                    ms.append(s | t << 7)
            if S > 0 and s == 4:
                if C & 1 and not B[5] and not B[6] and B[7] == 4 \
                        and not att(4, -1) and not att(5, -1) and not att(6, -1):
                    ms.append(4 | 6 << 7 | 3 << 17)
                if C & 2 and not B[3] and not B[2] and not B[1] and B[0] == 4 \
                        and not att(4, -1) and not att(3, -1) and not att(2, -1):
                    ms.append(4 | 2 << 7 | 4 << 17)
            elif S < 0 and s == 116:
                if C & 4 and not B[117] and not B[118] and B[119] == -4 \
                        and not att(116, 1) and not att(117, 1) and not att(118, 1):
                    ms.append(116 | 118 << 7 | 3 << 17)
                if C & 8 and not B[115] and not B[114] and not B[113] and B[112] == -4 \
                        and not att(116, 1) and not att(115, 1) and not att(114, 1):
                    ms.append(116 | 114 << 7 | 4 << 17)
        else:
            ds = BD if a == 3 else RD if a == 4 else BD + RD
            for d in ds:
                t = s + d
                while not t & 0x88:
                    q = B[t]
                    if not q:
                        ms.append(s | t << 7)
                    else:
                        if (q > 0) != (S > 0):
                            ms.append(s | t << 7)
                        break
                    t += d
    return ms


def make(m):
    global S, C, E, H, KW, KB
    s = m & 127
    t = m >> 7 & 127
    pr = m >> 14 & 7
    fl = m >> 17 & 7
    p = B[s]
    if fl == 2:
        cap = B[t - 16 * S]
    else:
        cap = B[t]
    undo = (m, cap, C, E, H, KW, KB)
    H ^= Z[(p + 6) * 128 + s]
    if fl == 2:
        cs = t - 16 * S
        H ^= Z[(cap + 6) * 128 + cs]
        B[cs] = 0
    elif cap:
        H ^= Z[(cap + 6) * 128 + t]
    np = pr * S if pr else p
    H ^= Z[(np + 6) * 128 + t]
    B[t] = np
    B[s] = 0
    if p == 6 or p == -6:
        if S > 0:
            KW = t
        else:
            KB = t
    if fl == 3:
        if S > 0:
            B[5] = 4
            B[7] = 0
            H ^= Z[10 * 128 + 7] ^ Z[10 * 128 + 5]
        else:
            B[117] = -4
            B[119] = 0
            H ^= Z[2 * 128 + 119] ^ Z[2 * 128 + 117]
    elif fl == 4:
        if S > 0:
            B[3] = 4
            B[0] = 0
            H ^= Z[10 * 128 + 0] ^ Z[10 * 128 + 3]
        else:
            B[115] = -4
            B[112] = 0
            H ^= Z[2 * 128 + 112] ^ Z[2 * 128 + 115]
    nc = C
    if s == 0 or t == 0:
        nc &= ~2
    if s == 7 or t == 7:
        nc &= ~1
    if s == 112 or t == 112:
        nc &= ~8
    if s == 119 or t == 119:
        nc &= ~4
    if s == 4 or t == 4:
        nc &= ~3
    if s == 116 or t == 116:
        nc &= ~12
    if nc != C:
        H ^= ZC[C] ^ ZC[nc]
        C = nc
    oe = E
    E = s + 16 * S if fl == 1 else -1
    if oe != -1:
        H ^= ZE[oe & 7]
    if E != -1:
        H ^= ZE[E & 7]
    S = -S
    H ^= ZSIDE
    return undo


def unmake(undo):
    global S, C, E, H, KW, KB
    m, cap, C0, E0, H0, KW0, KB0 = undo
    s = m & 127
    t = m >> 7 & 127
    pr = m >> 14 & 7
    fl = m >> 17 & 7
    ms = -S  # side that made the move
    p = B[t]
    B[s] = ms if pr else p
    if fl == 2:
        B[t] = 0
        B[t - 16 * ms] = cap
    else:
        B[t] = cap
    if fl == 3:
        if ms > 0:
            B[7] = 4
            B[5] = 0
        else:
            B[119] = -4
            B[117] = 0
    elif fl == 4:
        if ms > 0:
            B[0] = 4
            B[3] = 0
        else:
            B[112] = -4
            B[115] = 0
    S = -S
    C = C0
    E = E0
    H = H0
    KW = KW0
    KB = KB0


def ev():
    """Static eval from the side-to-move's view."""
    s = 0
    nq = 0
    bw = 0
    bb = 0
    for q in SQ:
        p = B[q]
        if not p:
            continue
        a = p if p > 0 else -p
        if a == 5:
            nq += 1
        elif a == 3:
            if p > 0:
                bw += 1
            else:
                bb += 1
        r = q >> 4
        f = q & 7
        i = (7 - r) * 8 + f if p > 0 else r * 8 + f
        v = PST[a][i] if a == 6 else V[a] + PST[a][i]
        s += v if p > 0 else -v
    if nq == 0:
        # Endgame king table replaces the middlegame one.
        for ksq, sgn in ((KW, 1), (KB, -1)):
            r = ksq >> 4
            f = ksq & 7
            i = (7 - r) * 8 + f if sgn > 0 else r * 8 + f
            s += sgn * (PST[7][i] - PST[6][i])
    if bw == 2:
        s += 25
    if bb == 2:
        s -= 25
    return s * S


def order(ms, ttm, ply):
    def sc(m):
        if m == ttm:
            return 10000000
        t = m >> 7 & 127
        v = B[t]
        s = 0
        if v:
            av = v if v > 0 else -v
            ap = B[m & 127]
            ap = ap if ap > 0 else -ap
            s = 10000 + V[av] * 10 - V[ap] // 10
        elif (m >> 17 & 7) == 2:
            s = 10000 + 100
        if m >> 14 & 7:
            s += 9000 + (m >> 14 & 7) * 100
        if ply < 64:
            if m == KILL[ply][0]:
                s += 5000
            elif m == KILL[ply][1]:
                s += 4000
            elif not v and not (m >> 14 & 7):
                h = HIST[0 if S > 0 else 1][(m & 127) * 128 + t]
                s += h // 8 if h // 8 < 3000 else 3000
        return s
    ms.sort(key=sc, reverse=True)


def qs(al, be, ply):
    global N, ABORT
    if ABORT:
        return 0
    N += 1
    if N > BUDGET:
        ABORT = True
        return 0
    if ply > 64:
        return ev()
    ksq = KW if S > 0 else KB
    chk = att(ksq, -S)
    if not chk:
        st = ev()
        if st >= be:
            return be
        if st > al:
            al = st
    else:
        al = -MATE
    ms = gen()
    caps = []
    for m in ms:
        t = m >> 7 & 127
        if chk or B[t] or (m >> 17 & 7) == 2 or (m >> 14 & 7):
            caps.append(m)
    order(caps, 0, ply)
    legal = 0
    for m in caps:
        if not chk:
            fl = m >> 17 & 7
            t = m >> 7 & 127
            v = B[t]
            val = V[v if v > 0 else -v] if v else 0
            if fl == 2:
                val = 100
            if m >> 14 & 7:
                val += 800
            if st + val + 200 < al:
                continue
        u = make(m)
        if att(KW if S < 0 else KB, S):
            unmake(u)
            continue
        legal += 1
        sc = -qs(-be, -al, ply + 1)
        unmake(u)
        if ABORT:
            return 0
        if sc >= be:
            return be
        if sc > al:
            al = sc
    if chk and legal == 0:
        return -MATE + ply
    return al


def nullmake():
    global S, E, H
    undo = (E, H)
    if E != -1:
        H ^= ZE[E & 7]
    E = -1
    S = -S
    H ^= ZSIDE
    return undo


def nullunmake(undo):
    global S, E, H
    E, H = undo
    S = -S


def sr(d, al, be, ply, nm=False):
    global N, ABORT
    if ABORT:
        return 0
    N += 1
    if N > BUDGET:
        ABORT = True
        return 0
    if H in PATH:
        return 0
    if d <= 0:
        return qs(al, be, ply)
    PATH.append(H)
    try:
        e = TT[H & 65535]
        ttm = 0
        if e and e[0] == H:
            ttm = e[4]
            if e[1] >= d and abs(e[2]) < MATE - 500:
                if e[3] == 0:
                    return e[2]
                if e[3] == 1 and e[2] >= be:
                    return e[2]
                if e[3] == 2 and e[2] <= al:
                    return e[2]
        inchk = att(KW if S > 0 else KB, -S)
        if d >= 3 and not inchk and not nm and ev() >= be:
            has = False
            for q in SQ:
                p = B[q]
                if p and (p > 0) == (S > 0):
                    a = p if p > 0 else -p
                    if 2 <= a <= 5:
                        has = True
                        break
            if has:
                u = nullmake()
                sc = -sr(d - 3, -be, 1 - be, ply + 1, True)
                nullunmake(u)
                if ABORT:
                    return 0
                if sc >= be:
                    return be
        ms = gen()
        order(ms, ttm, ply)
        ao = al
        best = -MATE
        bm = 0
        flag = 2
        legal = 0
        searched = 0
        for m in ms:
            t = m >> 7 & 127
            iscap = B[t] != 0 or (m >> 17 & 7) == 2
            u = make(m)
            if att(KW if S < 0 else KB, S):
                unmake(u)
                continue
            legal += 1
            if not iscap and not (m >> 14 & 7) and searched >= 3 \
                    and d >= 3 and not inchk:
                sc = -sr(d - 2, -be, -al, ply + 1)
                if sc > al:
                    sc = -sr(d - 1, -be, -al, ply + 1)
            else:
                sc = -sr(d - 1, -be, -al, ply + 1)
            unmake(u)
            searched += 1
            if ABORT:
                return 0
            if sc > best:
                best = sc
                bm = m
            if sc > al:
                al = sc
            if al >= be:
                flag = 1
                if not B[m >> 7 & 127] and not (m >> 14 & 7) and ply < 64:
                    KILL[ply][1] = KILL[ply][0]
                    KILL[ply][0] = m
                    HIST[0 if S > 0 else 1][(m & 127) * 128 + (m >> 7 & 127)] += d * d
                break
        if legal == 0:
            return -MATE + ply if inchk else 0
        if flag != 1:
            flag = 0 if best > ao else 2
        if abs(best) < MATE - 500:
            TT[H & 65535] = (H, d, best, flag, bm)
        return best
    finally:
        PATH.pop()


def root():
    global N, ABORT, PATH
    N = 0
    ABORT = False
    PATH = [H]
    ms = gen()
    legal = []
    for m in ms:
        u = make(m)
        if att(KW if S < 0 else KB, S):
            unmake(u)
            continue
        legal.append(m)
        unmake(u)
    if not legal:
        return None
    if len(legal) == 1:
        return legal[0]
    order(legal, 0, 0)
    bm = legal[0]
    for d in range(1, 17):
        a = -MATE
        best = None
        for m in legal:
            u = make(m)
            sc = -sr(d - 1, -MATE, -a, 1)
            unmake(u)
            if ABORT:
                break
            if sc > a:
                a = sc
                best = m
        if ABORT or best is None:
            break
        bm = best
        order(legal, bm, 0)
    return bm


def parse(fen):
    global B, S, C, E, H, KW, KB
    B = [0] * 128
    C = 0
    E = -1
    parts = fen.split()
    for ri, row in enumerate(parts[0].split('/')):
        r = 7 - ri
        f = 0
        for ch in row:
            if ch.isdigit():
                f += int(ch)
            else:
                p = 'pnbrqk'.index(ch.lower()) + 1
                B[r * 16 + f] = p if ch.isupper() else -p
                f += 1
    S = 1 if parts[1] == 'w' else -1
    if len(parts) > 2:
        for ch in parts[2]:
            if ch == 'K':
                C |= 1
            elif ch == 'Q':
                C |= 2
            elif ch == 'k':
                C |= 4
            elif ch == 'q':
                C |= 8
    if len(parts) > 3 and parts[3] != '-':
        E = (int(parts[3][1]) - 1) * 16 + (ord(parts[3][0]) - 97)
    KW = next(s for s in SQ if B[s] == 6)
    KB = next(s for s in SQ if B[s] == -6)
    H = 0
    for s in SQ:
        p = B[s]
        if p:
            H ^= Z[(p + 6) * 128 + s]
    if S < 0:
        H ^= ZSIDE
    H ^= ZC[C]
    if E != -1:
        H ^= ZE[E & 7]


def uci(m):
    s = m & 127
    t = m >> 7 & 127
    pr = m >> 14 & 7
    r = 'abcdefgh'[s & 7] + str((s >> 4) + 1) + 'abcdefgh'[t & 7] + str((t >> 4) + 1)
    if pr:
        r += 'nbrq'[pr - 2]
    return r


def post(path, body):
    req = urllib.request.Request(
        URL + path,
        data=json.dumps(body).encode(),
        headers={'content-type': 'application/json'},
    )
    try:
        with urllib.request.urlopen(req) as res:
            return json.load(res)
    except urllib.error.HTTPError as e:
        sys.exit(f"{path}: HTTP {e.code} {e.read().decode(errors='replace')}")


def main():
    while True:
        g = post('/game', {})
        if g.get('status') == 'done':
            break
        while g.get('status') == 'your_move':
            try:
                parse(g['fen'])
                m = root()
                u = uci(m) if m is not None else None
            except Exception:
                u = None
            if not u or u not in g.get('legal_moves', []):
                u = g['legal_moves'][0]
            g = post('/move', {'game': g['game'], 'move': u})
        print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}", file=sys.stderr)
    print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost", file=sys.stderr)


if __name__ == '__main__':
    URL = os.environ.get('MAKEFUN_ENV_URL') or sys.exit('MAKEFUN_ENV_URL is not set')
    main()
