"""Round 5 trims: comma/colon spaces, join po()/mn() blocks, short logs."""
P = '/home/hatch/workspace/makefun/tiny-chess-01/engine.py'
src = open(P).read()

# global ', ' -> ',' and ': ' -> ':' (only remaining strings are log text: cosmetic)
src = src.replace(', ', ',')
src = src.replace(': ', ':')

# po(): join Request call, short error exit
src = src.replace(
    "    rq=R.Request(\n        URL+ph,\n        data=json.dumps(bd).encode(),\n"
    "        headers={'content-type':'application/json'},\n    )",
    "    rq=R.Request(URL+ph,data=json.dumps(bd).encode(),headers={'content-type':'application/json'})")
src = src.replace(
    '    except E.HTTPError as e:\n        sys.exit(f"{ph}:HTTP {e.code} {e.read().decode(errors=\'replace\')}")',
    '    except E.HTTPError as e:sys.exit(e)')

# mn(): joins + direct status access + short logs
src = src.replace("g.get('status')", "g['status']")
src = src.replace(
    "            try:\n                ps(g['fen'])\n                m=rt()\n"
    "                u=uc(m) if m is not None else None\n            except Exception:\n                u=None",
    "            try:ps(g['fen']);m=rt();u=uc(m) if m is not None else None\n"
    "            except Exception:u=None")
src = src.replace(
    "        if g['status']=='done':\n            break",
    "        if g['status']=='done':break")
src = src.replace(
    "            if not u or u not in g['legal_moves']:\n                u=g['legal_moves'][0]",
    "            if not u or u not in g['legal_moves']:u=g['legal_moves'][0]")
src = src.replace(
    'print(f"game {g[\'game\']}:{g[\'outcome\']} by {g[\'reason\']}",file=sys.stderr)',
    'print(f"{g[\'game\']}:{g[\'outcome\']}/{g[\'reason\']}",file=sys.stderr)')
src = src.replace(
    'print(f"done:{g[\'wins\']} won,{g[\'draws\']} drawn,{g[\'losses\']} lost",file=sys.stderr)',
    'print(f"done:{g[\'wins\']}W {g[\'draws\']}D {g[\'losses\']}L",file=sys.stderr)')

open(P, 'w').write(src)
print('trim5 bytes:', len(src))
