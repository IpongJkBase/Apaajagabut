"""Round 2 trims: renames + line joining. Behaviour-preserving."""
import re

P = '/home/hatch/workspace/makefun/tiny-chess-01/engine.py'
src = open(P).read()

# imports: one line + short urllib aliases
src = src.replace(
    'import json\nimport os\nimport sys\nimport urllib.error\nimport urllib.request\n',
    'import json,os,sys\nfrom urllib import request as R,error as E\n')
src = src.replace('urllib.request.Request', 'R.Request')
src = src.replace('urllib.request.urlopen', 'R.urlopen')
src = src.replace('urllib.error.HTTPError', 'E.HTTPError')

# Zobrist init: join lines, numeric slice bounds
src = src.replace(
    '_z = 123456789\nZ = []\nfor _ in range(13 * 128 + 1 + 16 + 8):\n'
    '    _z = (_z * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF\n'
    '    Z.append(_z)\n',
    '_z=123456789;Z=[]\n'
    'for _ in range(1689):_z=(_z*6364136223846793005+1442695040888963407)&0xFFFFFFFFFFFFFFFF;Z.append(_z)\n')
src = src.replace('ZSIDE = Z[13 * 128]', 'ZSIDE = Z[1664]')
src = src.replace('ZC = Z[13 * 128 + 1:13 * 128 + 17]', 'ZC = Z[1665:1681]')
src = src.replace('ZE = Z[13 * 128 + 17:13 * 128 + 25]', 'ZE = Z[1681:1689]')

# PST decode line: drop spaces
src = src.replace(
    'PST = [None] + [[5 * (ord(c) - 107) for c in _Q[i * 64:(i + 1) * 64]] for i in range(7)]',
    'PST=[None]+[[5*(ord(c)-107)for c in _Q[i*64:i*64+64]]for i in range(7)]')

# gen(): hoist pawn last/start ranks
src = src.replace(
    '    ms = []\n    for s in SQ:\n',
    '    ms = []\n    lr = 7 if S > 0 else 0\n    sr0 = 1 if S > 0 else 6\n    for s in SQ:\n')
src = src.replace("(t >> 4) == (7 if S > 0 else 0)", "(t >> 4) == lr")
src = src.replace("(s >> 4) == (1 if S > 0 else 6)", "(s >> 4) == sr0")

# parse(): parts -> pp
src = re.sub(r'\bparts\b', 'pp', src)

# main(): direct dict indexing (env always sends these keys)
src = src.replace("g.get('game')", "g['game']")
src = src.replace("g.get('outcome')", "g['outcome']")
src = src.replace("g.get('reason')", "g['reason']")
src = src.replace("g.get('wins')", "g['wins']")
src = src.replace("g.get('draws')", "g['draws']")
src = src.replace("g.get('losses')", "g['losses']")
src = src.replace("g.get('legal_moves', [])", "g['legal_moves']")
src = src.replace("if not u or u not in g['legal_moves']:\n                u = g['legal_moves'][0]",
                  "if not u or u not in g['legal_moves']:\n                u = g['legal_moves'][0]")

# __main__ guard: join lines
src = src.replace(
    "if __name__ == '__main__':\n    URL = os.environ.get('MAKEFUN_ENV_URL') or sys.exit('MAKEFUN_ENV_URL is not set')\n    main()\n",
    "if __name__ == '__main__':\n    URL = os.environ.get('MAKEFUN_ENV_URL') or sys.exit('MAKEFUN_ENV_URL is not set')\n    main()\n")

# Identifier renames (word-boundary). Order matters: unmake before make.
for old, new in [('unmake', 'um'), ('BUDGET', 'BG'), ('MATE', 'MT'),
                 ('parse', 'ps'), ('root', 'rt'), ('gen', 'gn'),
                 ('make', 'mk')]:
    src = re.sub(r'\b' + old + r'\b', new, src)

open(P, 'w').write(src)
print('trim2 bytes:', len(src))
