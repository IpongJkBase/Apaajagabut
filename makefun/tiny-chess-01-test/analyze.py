"""Replay trial-0 games; flag big eval swings on my moves."""
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "eng", "/home/hatch/workspace/makefun/tiny-chess-01/engine.py")
eng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(eng)

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


def apply_uci(u):
    """Find my generated move matching UCI string, make it, return True."""
    for m in eng.gn():
        if eng.uc(m) == u:
            eng.mk(m)
            return True
    return False


state = json.load(open(
    "/home/hatch/workspace/makefun/tiny-chess-01-test/trial0-state/export/state.json"))
for g in state["games"]:
    moves = g["moves"]
    opp = g.get("opponent") or g.get("opponent_name")
    colour = g.get("colour")
    eng.ps(START)
    my = 0 if colour == "white" else 1
    print(f"--- game {g['game']} vs {opp} as {colour}: {g.get('result')} "
          f"by {g.get('reason')} ({len(moves)} plies)")
    for i, u in enumerate(moves):
        before = eng.ev()  # side-to-move view
        if not apply_uci(u):
            print(f"  ply {i+1} {u}: ILLEGAL per my movegen!")
            break
        # eval after the move, from the mover's view = -ev() now (side flipped)
        after = -eng.ev()
        if i % 2 == my and i >= 8:  # my moves after the book
            swing = after - before
            if swing <= -150:
                print(f"  ply {i+1} my {u}: eval {before} -> {after} "
                      f"(swing {swing})")
    print(f"  final ev (side to move): {eng.ev()}")
