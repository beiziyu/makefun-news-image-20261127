"""Sum up 27 November 2026 world news in one image.
Deterministic, standard-library-only Python program.
Writes /output/entry.png (1024x768 PNG). No network, no time,
no randomness: two runs write identical bytes.
"""
import os
import struct
import zlib

W, H = 1024, 768
WHITE = (255, 255, 255)
INK = (18, 24, 48)
NAVY = (16, 24, 64)
ACCENT = (196, 30, 90)
GREY = (90, 96, 112)
COLORS = [(196, 30, 90), (0, 120, 180), (0, 140, 90), (200, 120, 0), (90, 60, 160), (0, 90, 140)]

FONT = {
    'A': ('01110','10001','10001','11111','10001','10001','10001'),
    'B': ('11110','10001','10001','11110','10001','10001','11110'),
    'C': ('01110','10001','10000','10000','10000','10001','01110'),
    'D': ('11110','10001','10001','10001','10001','10001','11110'),
    'E': ('11111','10000','10000','11110','10000','10000','11111'),
    'F': ('11111','10000','10000','11110','10000','10000','10000'),
    'G': ('01110','10001','10000','10111','10001','10001','01111'),
    'H': ('10001','10001','10001','11111','10001','10001','10001'),
    'I': ('01110','00100','00100','00100','00100','00100','01110'),
    'J': ('00111','00010','00010','00010','00010','10010','01100'),
    'K': ('10001','10010','10100','11000','10100','10010','10001'),
    'L': ('10000','10000','10000','10000','10000','10000','11111'),
    'M': ('10001','11011','10101','10101','10001','10001','10001'),
    'N': ('10001','11001','10101','10011','10001','10001','10001'),
    'O': ('01110','10001','10001','10001','10001','10001','01110'),
    'P': ('11110','10001','10001','11110','10000','10000','10000'),
    'Q': ('01110','10001','10001','10001','10101','10010','01101'),
    'R': ('11110','10001','10001','11110','10100','10010','10001'),
    'S': ('01111','10000','10000','01110','00001','00001','11110'),
    'T': ('11111','00100','00100','00100','00100','00100','00100'),
    'U': ('10001','10001','10001','10001','10001','10001','01110'),
    'V': ('10001','10001','10001','10001','10001','01010','00100'),
    'W': ('10001','10001','10001','10101','10101','11011','10001'),
    'X': ('10001','10001','01010','00100','01010','10001','10001'),
    'Y': ('10001','10001','01010','00100','00100','00100','00100'),
    'Z': ('11111','00001','00010','00100','01000','10000','11111'),
    '0': ('01110','10001','10011','10101','11001','10001','01110'),
    '1': ('00100','01100','00100','00100','00100','00100','01110'),
    '2': ('01110','10001','00001','00110','01000','10000','11111'),
    '3': ('11111','00010','00100','00010','00001','10001','01110'),
    '4': ('00010','00110','01010','10010','11111','00010','00010'),
    '5': ('11111','10000','11110','00001','00001','10001','01110'),
    '6': ('00110','01000','10000','11110','10001','10001','01110'),
    '7': ('11111','00001','00010','00100','01000','01000','01000'),
    '8': ('01110','10001','10001','01110','10001','10001','01110'),
    '9': ('01110','10001','10001','01111','00001','00010','01100'),
    ' ': ('00000','00000','00000','00000','00000','00000','00000'),
    '-': ('00000','00000','00000','01110','00000','00000','00000'),
    '.': ('00000','00000','00000','00000','00000','01100','01100'),
    '/': ('00001','00010','00010','00100','01000','10000','10000'),
}

STORIES = [
    ('WORLD', 'US SAYS IT DISABLED AN IRAN BLOCKADE EFFORT', 'WASHINGTON REPORTS ACTION AT SEA AS TENSIONS REMAIN HIGH IN THE REGION'),
    ('MARKETS', 'BLACK FRIDAY OPENS THE HOLIDAY SHOPPING SEASON', 'RETAILERS OFFER DEEP DISCOUNTS AND SHOPPERS LINE UP FOR THE BIGGEST SALE DAY'),
    ('EUROPE', 'LEADERS FOCUS ON ENERGY AND SECURITY', 'GOVERNMENTS DISCUSS POWER SUPPLIES AND DEFENCE SPENDING AHEAD OF WINTER'),
    ('ASIA', 'TECH AND TRADE LEAD THE REGIONS NEWS', 'CHIPMAKERS AND EXPORTERS REPORT STRONG DEMAND AS MARKETS WATCH GROWTH'),
    ('CLIMATE', 'CITIES PREPARE FOR WINTER STORMS', 'FORECASTERS WARN OF COLD AND HEAVY RAIN AS CREWS READY ROADS AND SHELTERS'),
    ('SPORT', 'WEEKEND FIXTURES DRAW GLOBAL FANS', 'TOP LEAGUES PLAY KEY MATCHES AS SUPPORTERS FOLLOW SCORES AROUND THE WORLD'),
]


def wrap(text, width):
    lines, cur = [], ''
    for word in text.split(' '):
        nxt = word if not cur else cur + ' ' + word
        if len(nxt) <= width:
            cur = nxt
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = bytearray([255]) * (w * h * 3)

    def pixel(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.pixel(xx, yy, c)

    def char(self, x, y, s, c, ch):
        g = FONT.get(ch, FONT[' '])
        for r in range(7):
            for col in range(5):
                if g[r][col] == '1':
                    self.rect(x + col * s, y + r * s, s, s, c)

    def text(self, x, y, s, c, t):
        for ch in t:
            self.char(x, y, s, c, ch)
            x += 6 * s
        return x

    def lines(self, x, y, s, c, t, width):
        for line in wrap(t, width):
            self.text(x, y, s, c, line)
            y += 9 * s
        return y


def chunk(kind, data):
    out = struct.pack('>I', len(data)) + kind + data
    out += struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)
    return out


def write_png(path, canvas):
    ihdr = struct.pack('>IIBBBBB', canvas.w, canvas.h, 8, 2, 0, 0, 0)
    raw = b''.join(b'\x00' + bytes(canvas.px[y * canvas.w * 3:(y + 1) * canvas.w * 3]) for y in range(canvas.h))
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(data)
    return len(data)


def main():
    cv = Canvas(W, H)
    cv.rect(0, 0, W, 110, NAVY)
    cv.rect(0, 110, W, 6, ACCENT)
    cv.text(32, 22, 4, WHITE, 'FRIDAY 27 NOVEMBER 2026')
    cv.text(32, 72, 2, (200, 210, 235), 'THE WORLD IN ONE IMAGE')
    cv.text(700, 72, 2, WHITE, 'SIX STORIES')
    for i, (cat, head, detail) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = 16 + col * 504
        y = 140 + row * 196
        color = COLORS[i]
        cv.rect(x, y, 488, 172, WHITE)
        cv.rect(x, y, 488, 8, color)
        cv.rect(x, y + 8, 2, 164, color)
        cv.text(x + 20, y + 24, 2, color, cat)
        cv.lines(x + 20, y + 52, 3, INK, head, 25)
        cv.lines(x + 20, y + 118, 2, GREY, detail, 38)
    cv.rect(0, 728, W, 40, NAVY)
    cv.text(32, 740, 2, WHITE, 'SUMMARY OF REPORTS FROM 27 NOVEMBER 2026 - ONE IMAGE - SIX STORIES')
    out = os.environ.get('OUTPUT_PATH', '/output/entry.png')
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        n = write_png(out, cv)
    except OSError:
        out = 'entry.png'
        n = write_png(out, cv)
    print('wrote %s (%d bytes)' % (out, n))


if __name__ == '__main__':
    main()
