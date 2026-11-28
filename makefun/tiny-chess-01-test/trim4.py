"""Round 4 trims: shorten messages, join small blocks, LCG increment -> 1."""
P = '/home/hatch/workspace/makefun/tiny-chess-01/engine.py'
src = open(P).read()

# LCG: increment 1 keeps full period (multiplier = 1 mod 4, increment odd).
src = src.replace(
    'for _ in range(1689):_z=(_z*6364136223846793005+1442695040888963407)&0xFFFFFFFFFFFFFFFF;Z.append(_z)',
    'for _ in range(1689):_z=(_z*6364136223846793005+1)&0xFFFFFFFFFFFFFFFF;Z.append(_z)')

# post(): short error exit, join except line
src = src.replace(
    "        except E.HTTPError as e:\n            sys.exit(f\"{ph}: HTTP {e.code} {e.read().decode(errors='replace')}\")",
    "        except E.HTTPError as e:sys.exit(e)")

# main(): join try/except and short log lines
src = src.replace(
    "                try:\n                    ps(g['fen'])\n                    m=rt()\n                    u=uc(m)if m is not None else None\n                except Exception:\n                    u=None",
    "                try:ps(g['fen']);m=rt();u=uc(m)if m is not None else None\n                except Exception:u=None")
src = src.replace(
    "                if not u or u not in g['legal_moves']:\n                    u=g['legal_moves'][0]",
    "                if not u or u not in g['legal_moves']:u=g['legal_moves'][0]")
src = src.replace(
    "            if g['status']=='done':\n                break",
    "            if g['status']=='done':break")
src = src.replace(
    'print(f"game {g[\'game\']}: {g[\'outcome\']} by {g[\'reason\']}",file=sys.stderr)',
    'print(f"{g[\'game\']}:{g[\'outcome\']}/{g[\'reason\']}",file=sys.stderr)')
src = src.replace(
    'print(f"done: {g[\'wins\']} won, {g[\'draws\']} drawn, {g[\'losses\']} lost",file=sys.stderr)',
    'print(f"done:{g[\'wins\']}W {g[\'draws\']}D {g[\'losses\']}L",file=sys.stderr)')

# __main__: shorter missing-env message
src = src.replace("sys.exit('MAKEFUN_ENV_URL is not set')", "sys.exit('no env url')")

# killer/history table literals: drop space before 'for'
src = src.replace('[[0,0] for _ in range(64)]', '[[0,0]for _ in range(64)]')
src = src.replace('[[0]*16384 for _ in range(2)]', '[[0]*16384 for _ in range(2)]')

open(P, 'w').write(src)
print('trim4 bytes:', len(src))
