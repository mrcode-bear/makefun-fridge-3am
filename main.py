import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    row = bytes(c) * (x1 - x0)
    for y in range(max(y0, 0), min(y1, H)):
        i = (y * W + x0) * 3
        px[i:i + len(row)] = row


def circle(cx, cy, r, c):
    for y in range(cy - r, cy + r + 1):
        dx = int((r * r - (y - cy) ** 2) ** 0.5)
        rect(cx - dx, y, cx + dx + 1, y + 1, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        dx = int(rx * (1 - ((y - cy) / ry) ** 2) ** 0.5)
        rect(cx - dx, y, cx + dx + 1, y + 1, c)


def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(int(x0 + (y - y0) * (x1 - x0) / (y1 - y0)))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(xs[i], y, xs[i + 1] + 1, y + 1, c)


def line(x0, y0, x1, y1, r, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        circle(x0 + (x1 - x0) * i // steps, y0 + (y1 - y0) * i // steps, r, c)


def eyes(cx, cy, gap, r=13, look=4):
    for s in (-1, 1):
        circle(cx + s * gap, cy, r, (255, 255, 255))
        circle(cx + s * gap + look, cy + 2, r // 2, (25, 25, 40))


FONT = {
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    ":": ["00000", "00100", "00100", "00000", "00100", "00100", "00000"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    " ": ["00000"] * 7,
}


def text(x, y, s, scale, c):
    for ch in s:
        glyph = FONT[ch]
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == "1":
                    rect(x + gx * scale, y + gy * scale,
                         x + (gx + 1) * scale, y + (gy + 1) * scale, c)
        x += 6 * scale


# Night kitchen and the open fridge
rect(0, 0, W, H, (16, 22, 48))
for x, y in [(70, 90), (150, 180), (900, 80), (950, 220), (60, 420), (960, 520)]:
    circle(x, y, 4, (200, 215, 255))
rect(112, 62, 912, 972, (225, 238, 245))
rect(142, 92, 882, 942, (246, 252, 255))
rect(142, 92, 882, 150, (205, 230, 242))
circle(512, 121, 26, (255, 240, 170))
ellipse(512, 175, 300, 62, (255, 248, 205))
for shelf in (392, 648, 902):
    rect(142, shelf, 882, shelf + 16, (170, 205, 222))
text(430, 158, "3:00", 9, (40, 70, 110))

# Milk carton on guard duty, flashlight in hand
poly([(205, 392), (205, 250), (255, 205), (305, 250), (305, 392)], (250, 250, 252))
poly([(205, 250), (255, 205), (305, 250)], (70, 140, 220))
rect(205, 300, 305, 345, (70, 140, 220))
eyes(255, 275, 24)
line(238, 330, 272, 330, 4, (25, 25, 40))
line(305, 330, 355, 360, 9, (250, 250, 252))
rect(348, 344, 392, 378, (60, 60, 75))
poly([(392, 350), (560, 300), (560, 430), (392, 372)], (255, 240, 160))
text(180, 160, "SHH!", 7, (40, 70, 110))

# Cake pretending it was never touched, one slice clearly gone
ellipse(690, 372, 150, 26, (190, 210, 225))
rect(565, 262, 815, 372, (250, 180, 200))
rect(565, 262, 815, 292, (255, 240, 246))
poly([(815, 262), (735, 262), (815, 372)], (246, 252, 255))
for cx, cy in [(790, 300), (800, 335), (772, 352)]:
    circle(cx, cy, 5, (240, 170, 190))
for cx in (600, 650, 700):
    circle(cx, 258, 17, (220, 50, 80))
    line(cx, 244, cx + 12, 226, 3, (90, 140, 70))
eyes(655, 325, 26, look=-5)
ellipse(655, 212, 52, 13, (255, 215, 80))
ellipse(655, 212, 34, 7, (246, 252, 255))

# Leftovers holding a meeting around a plate table
ellipse(512, 636, 210, 30, (190, 210, 225))
rect(492, 560, 532, 636, (150, 180, 200))
ellipse(512, 558, 190, 34, (235, 242, 248))
# noodle bowl chairing the meeting
poly([(440, 558), (465, 492), (560, 492), (585, 558)], (80, 170, 210))
ellipse(512, 492, 48, 14, (250, 220, 150))
for dx in (-30, -10, 12, 30):
    line(512 + dx, 488, 512 + dx + 8, 462, 4, (240, 200, 110))
eyes(512, 528, 22, r=11)
# pickle jar and ketchup bottle attending
rect(300, 470, 378, 640, (190, 230, 205))
rect(300, 470, 378, 498, (90, 170, 90))
for cx, cy in [(325, 545), (352, 585), (328, 612)]:
    ellipse(cx, cy, 15, 30, (70, 160, 80))
eyes(339, 525, 18, r=10)
rect(660, 500, 722, 640, (215, 55, 55))
poly([(672, 500), (710, 500), (700, 452), (682, 452)], (215, 55, 55))
rect(678, 438, 704, 454, (250, 240, 230))
eyes(691, 560, 17, r=10, look=-4)
# cheese wedge taking minutes
poly([(760, 640), (760, 540), (862, 640)], (250, 200, 70))
for cx, cy, r in [(790, 600, 13), (822, 622, 9), (782, 562, 8)]:
    circle(cx, cy, r, (230, 170, 45))
eyes(798, 585, 17, r=10)
text(408, 408, "MEETING", 8, (40, 70, 110))

# Eggs in sunglasses, tomato DJ, carrot asleep
rect(190, 760, 470, 902, (225, 235, 242))
for cx in (255, 340, 425):
    ellipse(cx, 825, 42, 54, (255, 252, 244))
    rect(cx - 38, 800, cx + 38, 822, (25, 25, 40))
    line(cx - 20, 852, cx + 20, 852, 4, (25, 25, 40))
circle(650, 820, 78, (225, 60, 55))
poly([(650, 742), (622, 712), (650, 728), (678, 712)], (70, 160, 80))
eyes(650, 805, 27, look=6)
ellipse(650, 852, 26, 12, (120, 30, 30))
line(760, 880, 855, 790, 26, (245, 130, 45))
for dx, dy in [(0, 0), (22, -18), (-20, -14)]:
    line(858, 786, 858 + dx, 740 + dy, 7, (70, 170, 80))
eyes(812, 838, 16, r=10, look=0)
line(786, 866, 812, 866, 4, (25, 25, 40))


def chunk(kind, data):
    return (struct.pack(">I", len(data)) + kind + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))


raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))
with open("/output/entry.png", "wb") as fh:
    fh.write(png)
