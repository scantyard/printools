__version__ = "1.1.0a1"

import re

def _normalize_styles(styles):
    if styles is None or styles == []:
        return ""
    if isinstance(styles, (int, str)):
        return str(styles)
    if isinstance(styles, (list, tuple, set)):
        return ";".join(str(s) for s in styles)
    return ""

def rgbtoansi(r, g, b):
    """converts RGB to ANSI."""
    return 16 + 36 * int(r / 51) + 6 * int(g / 51) + int(b / 51)


def rgbstring(text='', txtcolor=(-1, -1, -1), bgcolor=(-1, -1, -1), styles=None):
    """returns a colored string (RGB)."""
    styleSeq = _normalize_styles(styles)

    seq = []
    if styleSeq:
        seq.append(styleSeq)
    if txtcolor != (-1, -1, -1):
        seq.append(f"38;5;{rgbtoansi(*txtcolor)}")
    if bgcolor != (-1, -1, -1):
        seq.append(f"48;5;{rgbtoansi(*bgcolor)}")

    return f"\033[{';'.join(seq)}m{text}\033[0m"


def ansistring(text='', txtcolor=-1, bgcolor=-1, styles=None):
    """returns a colored string (ANSI)."""
    styleSeq = _normalize_styles(styles)

    seq = []
    if styleSeq:
        seq.append(styleSeq)
    if txtcolor != -1:
        seq.append(f"38;5;{txtcolor}")
    if bgcolor != -1:
        seq.append(f"48;5;{bgcolor}")

    return f"\033[{';'.join(seq)}m{text}\033[0m"


def ansitorgb(code):
    """converts ANSI to RGB."""
    basic_colors = {
        0: (0, 0, 0),   1: (128, 0, 0),   2: (0, 128, 0),   3: (128, 128, 0),
        4: (0, 0, 128), 5: (128, 0, 128), 6: (0, 128, 128), 7: (192, 192, 192),
        8: (128, 128, 128), 9: (255, 0, 0), 10: (0, 255, 0), 11: (255, 255, 0),
        12: (0, 0, 255), 13: (255, 0, 255), 14: (0, 255, 255), 15: (255, 255, 255),
    }

    if 0 <= code <= 15:
        return basic_colors[code]
    elif 16 <= code <= 231:
        code -= 16
        return (code // 36 * 51, (code % 36) // 6 * 51, code % 6 * 51)
    elif 232 <= code <= 255:
        v = 8 + (code - 232) * 10
        return (v, v, v)
    else:
        rgbprint('Incompatible ANSI code found. Try values between 0 and 256', txtcolor=(255, 0, 0))
        return (0, 0, 0)


def rgbprint(text='', txtcolor=(-1, -1, -1), bgcolor=(-1, -1, -1), styles=None, end='\n'):
    """prints a colored string (RGB)."""
    print(rgbstring(text, txtcolor, bgcolor, styles), end=end)


def ansiprint(text='', txtcolor=-1, bgcolor=-1, styles=None, end='\n'):
    """prints a colored string (ANSI)."""
    print(ansistring(text, txtcolor, bgcolor, styles), end=end)


def listtostring(lst, joiners=None):
    """prints a list."""
    dims = 0
    for i in str(lst)[:6]:
        if i == '[':
            dims += 1
    if joiners is None:
        joiners = ('\n', ', ')

    def recurse_print(cl, cd):
        joiner = joiners[cd - 1] if cd - 1 < len(joiners) else joiners[-1]
        if cd == dims:
            return joiner.join(str(x) for x in cl)
        else:
            lines = [recurse_print(i, cd + 1) for i in cl]
            return joiner.join(lines)

    return recurse_print(lst, 1)


def stripansi(s):
    """strips ANSI codes from the line."""
    return re.compile(r'\x1b\[[0-9;]*m').sub('', s)


__all__ = [
    "rgbstring", "ansistring", "rgbprint", "ansiprint",
    "rgbtoansi", "ansitorgb", "listtostring", "stripansi"
]
