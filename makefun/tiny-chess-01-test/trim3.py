"""Round 3 trims: blank lines, short names, join lines, drop operator spaces."""
import re

P = '/home/hatch/workspace/makefun/tiny-chess-01/engine.py'
src = open(P).read()

# drop blank lines
src = '\n'.join(l for l in src.split('\n') if l.strip())

# renames
for old, new in [('post', 'po'), ('main', 'mn'), ('uci', 'uc'),
                 ('ZSIDE', 'ZS'), ('ksq', 'kq'), ('sgn', 'sg'),
                 ('cap', 'cp'), ('req', 'rq'), ('res', 'rs'),
                 ('body', 'bd'), ('path', 'ph')]:
    src = re.sub(r'\b' + old + r'\b', new, src)

# join short statement lines
src = src.replace('    s = 0\n    nq = 0\n    bw = 0\n    bb = 0\n',
                  '    s = nq = bw = bb = 0\n')
src = src.replace('    N = 0\n    ABORT = False\n    PA = [H]\n',
                  '    N = 0; ABORT = False; PA = [H]\n')
src = src.replace('    s = m & 127\n    t = m >> 7 & 127\n    pr = m >> 14 & 7\n    fl = m >> 17 & 7\n    p = B[s]\n',
                  '    s = m & 127; t = m >> 7 & 127; pr = m >> 14 & 7; fl = m >> 17 & 7; p = B[s]\n')
# (rename cap->cp runs before this, so match the post-rename text)
src = src.replace('    m, cp, C0, E0, H0, KW0, KB0 = u\n',
                  '    m, cp, C0, E0, H0, KW0, KB0 = u\n')
src = src.replace('    B = [0] * 128\n    C = 0\n    E = -1\n',
                  '    B = [0] * 128; C = 0; E = -1\n')
src = src.replace('B = [0] * 128\nS = 1\nC = 0\nE = -1\nH = 0\nKW = 4\nKB = 116\nPA = []\nN = 0\nABORT = False\n',
                  'B = [0] * 128; S = 1; C = 0; E = -1; H = 0; KW = 4; KB = 116; PA = []; N = 0; ABORT = False\n')
src = src.replace('KL = [[0, 0] for _ in range(64)]', 'KL = [[0, 0] for _ in range(64)]')

# drop spaces around operators (two-char ops first, then single-char, then =)
for op in ['==', '!=', '>=', '<=', '>>', '<<']:
    src = src.replace(' ' + op + ' ', op)
for op in ['+', '-', '*', '/', '%', '&', '|', '^', '<', '>']:
    src = src.replace(' ' + op + ' ', op)
src = src.replace(' = ', '=')
src = src.replace('[[0, 0]', '[[0,0]')

open(P, 'w').write(src)
print('trim3 bytes:', len(src))
