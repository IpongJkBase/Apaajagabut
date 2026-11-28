import importlib.util, time
spec = importlib.util.spec_from_file_location("eng", "/home/hatch/workspace/makefun/tiny-chess-01/engine.py")
eng = importlib.util.module_from_spec(spec); spec.loader.exec_module(eng)
for fen, label in [
  ("r1bqk2r/pppp1ppp/2n2n2/2b1p3/2B1P3/3P1N2/PPP2PPP/RNBQK2R w KQkq - 0 1", "italian-mid"),
  ("r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1", "kiwipete"),
]:
    eng.ps(fen)
    print("==", label)
    for d in range(1, 9):
        eng.N = 0; eng.ABORT = False; eng.PA = []
        t0 = time.time()
        sc = eng.sr(d, -eng.MT, eng.MT, 0)
        print(f" depth {d}: nodes {eng.N} score {sc} time {time.time()-t0:.2f}s abort={eng.ABORT}")
