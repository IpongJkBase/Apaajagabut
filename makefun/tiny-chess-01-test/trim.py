"""Trim engine.py source so the LZMA-packed main.py fits <= 4096 bytes.
Behaviour-preserving by construction: PST values decode to the same numbers,
castling rewrites use the same squares, renames are word-boundary only."""
import importlib.util
import re

P = '/home/hatch/workspace/makefun/tiny-chess-01/engine.py'
src = open(P).read()

spec = importlib.util.spec_from_file_location('e', P)
e = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e)

# 1. PST: encode 448 values (all multiples of 5, range -50..50) as 1 char each.
vals = [v for t in e.PST[1:] for v in t]
assert len(vals) == 448 and all(v % 5 == 0 for v in vals)
enc = ''.join(chr(v // 5 + 107) for v in vals)
assert all(32 <= ord(c) < 127 for c in enc), [c for c in enc if not 32 <= ord(c) < 127]
a = src.index('PST = [None,')
b = src.index('\n\nND = ')
new_pst = ('_Q = "' + enc + '"\n'
           'PST = [None] + [[5 * (ord(c) - 107) for c in _Q[i * 64:(i + 1) * 64]] '
           'for i in range(7)]')
src = src[:a] + new_pst + src[b:]

# 2. Header comment -> one line.
a = src.index('# Tiny chess engine')
b = src.index('import json')
src = src[:a] + '# tiny chess engine\n' + src[b:]

# 3. Docstrings out (att, gen, ev).
src = src.replace('    """Is square q attacked by side by (1 white, -1 black)?"""\n', '')
src = src.replace('    """Pseudo-legal moves, packed: from | to<<7 | promo<<14 | flag<<17.\n    Flags: 1 double pawn push, 2 en passant, 3 castle kingside, 4 queenside."""\n', '')
src = src.replace('    """Static eval from the side-to-move\'s view."""\n', '')
src = src.replace('    # Endgame king table replaces the middlegame one.\n', '')
src = src.replace('    ms = -S  # side that made the move\n', '    ms = -S\n')

# 4. gen() castling: table-driven (same squares, rights, attack checks).
old_castle_gen = '''            if S > 0 and s == 4:
                if C & 1 and not B[5] and not B[6] and B[7] == 4 \\
                        and not att(4, -1) and not att(5, -1) and not att(6, -1):
                    ms.append(4 | 6 << 7 | 3 << 17)
                if C & 2 and not B[3] and not B[2] and not B[1] and B[0] == 4 \\
                        and not att(4, -1) and not att(3, -1) and not att(2, -1):
                    ms.append(4 | 2 << 7 | 4 << 17)
            elif S < 0 and s == 116:
                if C & 4 and not B[117] and not B[118] and B[119] == -4 \\
                        and not att(116, 1) and not att(117, 1) and not att(118, 1):
                    ms.append(116 | 118 << 7 | 3 << 17)
                if C & 8 and not B[115] and not B[114] and not B[113] and B[112] == -4 \\
                        and not att(116, 1) and not att(115, 1) and not att(114, 1):
                    ms.append(116 | 114 << 7 | 4 << 17)
'''
new_castle_gen = '''            if s == (4 if S > 0 else 116):
                for bit, d, fl in ((1 if S > 0 else 4, 1, 3),
                                   (2 if S > 0 else 8, -1, 4)):
                    if C & bit and not B[s + d] and not B[s + 2 * d] \\
                            and (d > 0 or not B[s - 3]) \\
                            and B[s + 3 * d if d > 0 else s - 4] == 4 * S \\
                            and not att(s, -S) and not att(s + d, -S) \\
                            and not att(s + 2 * d, -S):
                        ms.append(s | s + 2 * d << 7 | fl << 17)
'''
assert old_castle_gen in src
src = src.replace(old_castle_gen, new_castle_gen)

# 5. make() castling branches -> arithmetic (rook from/to from king dest t).
old_make = '''    if fl == 3:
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
'''
new_make = '''    if fl == 3:
        B[t - 1] = 4 * S
        B[t + 1] = 0
        H ^= Z[(4 * S + 6) * 128 + t + 1] ^ Z[(4 * S + 6) * 128 + t - 1]
    elif fl == 4:
        B[t + 1] = 4 * S
        B[t - 2] = 0
        H ^= Z[(4 * S + 6) * 128 + t - 2] ^ Z[(4 * S + 6) * 128 + t + 1]
'''
assert old_make in src
src = src.replace(old_make, new_make)

# 6. unmake() castling branches -> arithmetic.
old_un = '''    if fl == 3:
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
'''
new_un = '''    if fl == 3:
        B[t + 1] = 4 * ms
        B[t - 1] = 0
    elif fl == 4:
        B[t - 2] = 4 * ms
        B[t + 1] = 0
'''
assert old_un in src
src = src.replace(old_un, new_un)

# 7. parse() castling-rights if/elif chain -> dict.
old_parse = '''    if len(parts) > 2:
        for ch in parts[2]:
            if ch == 'K':
                C |= 1
            elif ch == 'Q':
                C |= 2
            elif ch == 'k':
                C |= 4
            elif ch == 'q':
                C |= 8
'''
new_parse = '''    if len(parts) > 2:
        for ch in parts[2]:
            C |= {'K': 1, 'Q': 2, 'k': 4, 'q': 8}.get(ch, 0)
'''
assert old_parse in src
src = src.replace(old_parse, new_parse)

# 8. Numeric list spaces.
src = src.replace('V = [0, 100, 320, 330, 500, 900, 0]', 'V = [0,100,320,330,500,900,0]')
src = src.replace('ND = [14, 18, 31, 33, -14, -18, -31, -33]', 'ND = [14,18,31,33,-14,-18,-31,-33]')
src = src.replace('KD = [1, 15, 16, 17, -1, -15, -16, -17]', 'KD = [1,15,16,17,-1,-15,-16,-17]')
src = src.replace('BD = [15, 17, -15, -17]', 'BD = [15,17,-15,-17]')
src = src.replace('RD = [1, 16, -1, -16]', 'RD = [1,16,-1,-16]')

# 9. Identifier renames (word-boundary, internal names only).
for old, new in [('nullunmake', 'nuk'), ('nullmake', 'nmk'), ('searched', 'sd'),
                 ('inchk', 'ck'), ('iscap', 'ic'), ('legal', 'lg'),
                 ('caps', 'cc'), ('best', 'bt'), ('flag', 'fg'),
                 ('order', 'od'), ('att', 'at'), ('undo', 'u'),
                 ('KILL', 'KL'), ('HIST', 'HI'), ('PATH', 'PA')]:
    src = re.sub(r'\b' + old + r'\b', new, src)
# qs local 'chk' -> 'ck' (sr's inchk is already 'ck' in its own scope; fine).
# Note: 'att' was already renamed to 'at' above, so match the post-rename text.
src = src.replace('    chk = at(ksq, -S)', '    ck = at(ksq, -S)')
src = src.replace('if not chk:', 'if not ck:')
src = src.replace('if chk or B[t]', 'if ck or B[t]')
src = src.replace('if chk and legal == 0:', 'if ck and lg == 0:')
# 'att' rename also hit the word inside 'attacked' comments? comments are gone; check.
assert 'att(' not in src and 'attack' not in src.split('#')[0]

open(P, 'w').write(src)
print('trimmed bytes:', len(src))
