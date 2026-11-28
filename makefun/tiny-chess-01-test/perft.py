"""Perft + hash + eval sanity tests for the rebuilt tiny-chess engine."""
import importlib.util
import random
import sys
import time

spec = importlib.util.spec_from_file_location(
    "eng", "/home/hatch/workspace/makefun/tiny-chess-01/engine.py")
eng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(eng)


def full_hash():
    h = 0
    for s in eng.SQ:
        p = eng.B[s]
        if p:
            h ^= eng.Z[(p + 6) * 128 + s]
    if eng.S < 0:
        h ^= eng.ZS
    h ^= eng.ZC[eng.C]
    if eng.E != -1:
        h ^= eng.ZE[eng.E & 7]
    return h


def perft(d):
    if d == 0:
        return 1
    n = 0
    for m in eng.gn():
        u = eng.mk(m)
        if eng.at(eng.KW if eng.S < 0 else eng.KB, eng.S):
            eng.um(u)
            continue
        n += perft(d - 1)
        eng.um(u)
    return n


CASES = [
    ("startpos", "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
     {1: 20, 2: 400, 3: 8902, 4: 197281}),
    ("kiwipete", "r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1",
     {1: 48, 2: 2039, 3: 97862}),
    ("pos3-ep", "8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1",
     {1: 14, 2: 191, 3: 2812, 4: 43238}),
    ("pos4", "r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1",
     {1: 6, 2: 264, 3: 9467}),
    ("pos5", "rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ - 1 8",
     {1: 44, 2: 1486, 3: 62379}),
    ("pos6", "r4rk1/1pp1qppp/p1np1n2/2b1p1B1/2B1P1b1/P1NP1N2/1PP1QPPP/R4RK1 w - - 0 10",
     {1: 46, 2: 2079, 3: 89890}),
]

ok = True
for name, fen, want in CASES:
    eng.ps(fen)
    assert eng.H == full_hash(), f"{name}: initial hash mismatch"
    for d, w in sorted(want.items()):
        t0 = time.time()
        got = perft(d)
        dt = time.time() - t0
        status = "OK" if got == w else "FAIL"
        if got != w:
            ok = False
        print(f"{name} perft({d}) = {got} want {w} {status} ({dt:.1f}s)", flush=True)
        assert eng.H == full_hash(), f"{name}: hash drift after perft({d})"
        eng.ps(fen)

# Hash + board restore check on a random playout from startpos.
eng.ps(CASES[0][1])
rng = random.Random(7)
for i in range(200):
    snap = list(eng.B)
    ms = eng.gn()
    legal = []
    for m in ms:
        u = eng.mk(m)
        if eng.at(eng.KW if eng.S < 0 else eng.KB, eng.S):
            eng.um(u)
            continue
        legal.append((m, u))
        eng.um(u)
    assert eng.B == snap and eng.H == full_hash(), f"restore fail at ply {i}"
    if not legal:
        break
    m, _ = rng.choice(legal)
    u = eng.mk(m)
    assert eng.H == full_hash(), f"hash mismatch after make at ply {i}"
    if eng.B == snap:
        print("WARN: board unchanged after a move")
print("random playout hash/restore OK, plies:", i + 1, flush=True)

# Eval sanity: startpos must be 0 (symmetric), material-only positions sane.
eng.ps(CASES[0][1])
print("eval startpos:", eng.ev(), flush=True)
assert eng.ev() == 0
eng.ps("4k3/8/8/8/8/8/8/4K2R w K - 0 1")
print("eval K+R vs K (white to move):", eng.ev(), flush=True)
assert eng.ev() > 400
eng.ps("4k2r/8/8/8/8/8/8/4K3 w - - 0 1")
print("eval K vs K+R (white to move):", eng.ev(), flush=True)
assert eng.ev() < -400

# Root search speed + move choice from startpos and a middlegame.
for fen, label in [
    (CASES[0][1], "startpos"),
    ("r1bqk2r/pppp1ppp/2n2n2/2b1p3/2B1P3/3P1N2/PPP2PPP/RNBQK2R w KQkq - 0 1",
     "italian-mid"),
]:
    eng.ps(fen)
    t0 = time.time()
    m = eng.rt()
    dt = time.time() - t0
    print(f"root {label}: move {eng.uc(m)} nodes {eng.N} time {dt:.2f}s", flush=True)

print("ALL OK" if ok else "PERFT FAILURES PRESENT")
