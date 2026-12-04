"""
Pure-Python pixel-art engine for Cat Fishing Club (Garmin Forerunner 165).
Generates crisp, nearest-neighbor RGBA PNGs with zero external dependencies.
"""

import math
import os
import struct
import zlib

TRANSPARENT = (0, 0, 0, 0)


def hex_to_rgba(hex_str, alpha=255):
    if hex_str is None:
        return TRANSPARENT
    h = hex_str.lstrip("#")
    if len(h) == 8:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16))
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def rgba_to_hex(rgba):
    r, g, b, a = rgba
    if a == 255:
        return f"#{r:02X}{g:02X}{b:02X}"
    return f"#{r:02X}{g:02X}{b:02X}{a:02X}"


def to_rgb565_hex(hex_str):
    """Simulate Garmin FR165 16-bit RGB565 quantization."""
    r, g, b, _ = hex_to_rgba(hex_str)
    r5 = (r >> 3) << 3
    g6 = (g >> 2) << 2
    b5 = (b >> 3) << 3
    return f"#{r5:02X}{g6:02X}{b5:02X}"


def _png_chunk(chunk_type, data):
    chunk = chunk_type + data
    return struct.pack(">I", len(data)) + chunk + struct.pack(">I", zlib.crc32(chunk) & 0xFFFFFFFF)


class Canvas:
    def __init__(self, width, height, fill=TRANSPARENT):
        self.w = int(width)
        self.h = int(height)
        if isinstance(fill, str):
            fill = hex_to_rgba(fill)
        self.px = [fill] * (self.w * self.h)

    def clone(self):
        c = Canvas(self.w, self.h)
        c.px = list(self.px)
        return c

    def _norm(self, color):
        if color is None:
            return TRANSPARENT
        if isinstance(color, str):
            return hex_to_rgba(color)
        if len(color) == 3:
            return (color[0], color[1], color[2], 255)
        return color

    def set_px(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[y * self.w + x] = self._norm(color)

    def get_px(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.px[y * self.w + x]
        return TRANSPARENT

    def fill_rect(self, x, y, w, h, color):
        c = self._norm(color)
        x0 = max(0, int(x))
        y0 = max(0, int(y))
        x1 = min(self.w, int(x + w))
        y1 = min(self.h, int(y + h))
        for py in range(y0, y1):
            row = py * self.w
            for px in range(x0, x1):
                self.px[row + px] = c

    def draw_rect_outline(self, x, y, w, h, color):
        self.draw_hline(x, y, w, color)
        self.draw_hline(x, y + h - 1, w, color)
        self.draw_vline(x, y, h, color)
        self.draw_vline(x + w - 1, y, h, color)

    def draw_hline(self, x, y, length, color):
        self.fill_rect(x, y, length, 1, color)

    def draw_vline(self, x, y, length, color):
        self.fill_rect(x, y, 1, length, color)

    def draw_line(self, x0, y0, x1, y1, color):
        c = self._norm(color)
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set_px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def draw_circle_outline(self, cx, cy, r, color, dashed=False):
        c = self._norm(color)
        for y in range(self.h):
            for x in range(self.w):
                d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
                if abs(d - r) <= 0.65:
                    if dashed:
                        ang = int((math.atan2(y - cy, x - cx) + math.pi) * 24 / math.pi)
                        if ang % 2 == 1:
                            continue
                    self.set_px(x, y, c)

    def apply_circle_mask(self, cx, cy, r, outside_color="#000000"):
        oc = self._norm(outside_color)
        r2 = r * r
        for y in range(self.h):
            dy = y + 0.5 - cy
            row = y * self.w
            for x in range(self.w):
                dx = x + 0.5 - cx
                if dx * dx + dy * dy > r2:
                    self.px[row + x] = oc

    def draw_grid(self, grid_lines, cmap, ox=0, oy=0, flip_x=False):
        """Draw pixel art from a list of equal-width strings or multiline string."""
        if isinstance(grid_lines, str):
            lines = [line for line in grid_lines.splitlines() if line.strip() != ""]
        else:
            lines = list(grid_lines)
        resolved = {k: self._norm(v) for k, v in cmap.items()}
        for gy, line in enumerate(lines):
            row_str = line[::-1] if flip_x else line
            for gx, ch in enumerate(row_str):
                if ch in (".", " "):
                    continue
                if ch not in resolved:
                    raise KeyError(f"Unknown palette symbol '{ch}' at ({gx}, {gy})")
                col = resolved[ch]
                if col[3] > 0:
                    self.set_px(ox + gx, oy + gy, col)

    def blit(self, other, ox=0, oy=0, tint=None):
        ox, oy = int(ox), int(oy)
        tint_rgba = self._norm(tint) if tint is not None else None
        for sy in range(other.h):
            dy = oy + sy
            if dy < 0 or dy >= self.h:
                continue
            srow = sy * other.w
            drow = dy * self.w
            for sx in range(other.w):
                dx = ox + sx
                if dx < 0 or dx >= self.w:
                    continue
                sr, sg, sb, sa = other.px[srow + sx]
                if sa == 0:
                    continue
                if tint_rgba is not None:
                    sr, sg, sb = tint_rgba[0], tint_rgba[1], tint_rgba[2]
                    sa = (sa * tint_rgba[3]) // 255
                if sa == 255:
                    self.px[drow + dx] = (sr, sg, sb, 255)
                else:
                    dr, dg, db, da = self.px[drow + dx]
                    inv = 255 - sa
                    nr = (sr * sa + dr * inv) // 255
                    ng = (sg * sa + dg * inv) // 255
                    nb = (sb * sa + db * inv) // 255
                    na = min(255, sa + (da * inv) // 255)
                    self.px[drow + dx] = (nr, ng, nb, na)

    def scale(self, factor):
        f = int(factor)
        if f == 1:
            return self.clone()
        out = Canvas(self.w * f, self.h * f)
        for y in range(self.h):
            srow = y * self.w
            for x in range(self.w):
                c = self.px[srow + x]
                if c[3] == 0:
                    continue
                bx, by = x * f, y * f
                for dy in range(f):
                    drow = (by + dy) * out.w + bx
                    for dx in range(f):
                        out.px[drow + dx] = c
        return out

    def crop(self, x, y, w, h):
        out = Canvas(w, h)
        for cy in range(h):
            for cx in range(w):
                out.set_px(cx, cy, self.get_px(x + cx, y + cy))
        return out

    def crop_tight(self, pad=0):
        min_x, min_y = self.w, self.h
        max_x, max_y = -1, -1
        for y in range(self.h):
            row = y * self.w
            for x in range(self.w):
                if self.px[row + x][3] > 0:
                    if x < min_x:
                        min_x = x
                    if y < min_y:
                        min_y = y
                    if x > max_x:
                        max_x = x
                    if y > max_y:
                        max_y = y
        if max_x < min_x:
            return Canvas(1, 1), 0, 0
        min_x = max(0, min_x - pad)
        min_y = max(0, min_y - pad)
        max_x = min(self.w - 1, max_x + pad)
        max_y = min(self.h - 1, max_y + pad)
        return self.crop(min_x, min_y, max_x - min_x + 1, max_y - min_y + 1), min_x, min_y

    def remap_colors(self, hex_map):
        rgba_map = {hex_to_rgba(k): hex_to_rgba(v) for k, v in hex_map.items()}
        out = Canvas(self.w, self.h)
        out.px = [rgba_map.get(c, c) for c in self.px]
        return out

    def unique_colors(self):
        return {rgba_to_hex(c) for c in self.px if c[3] > 0}

    def lit_pixel_ratio(self):
        lit = sum(1 for c in self.px if c[3] > 0 and (c[0] > 0 or c[1] > 0 or c[2] > 0))
        return lit / float(self.w * self.h)

    def save_png(self, path):
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        raw = bytearray()
        for y in range(self.h):
            raw.append(0)  # Filter type 0 (None)
            row = y * self.w
            for x in range(self.w):
                r, g, b, a = self.px[row + x]
                raw.extend((r, g, b, a))
        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 6, 0, 0, 0)
        idat = zlib.compress(bytes(raw), level=9)
        png = (
            b"\x89PNG\r\n\x1a\n"
            + _png_chunk(b"IHDR", ihdr)
            + _png_chunk(b"IDAT", idat)
            + _png_chunk(b"IEND", b"")
        )
        with open(path, "wb") as f:
            f.write(png)
        return os.path.getsize(path)


# Tiny built-in 3x5 debug label font strictly for swatch/preview captions outside watch face
_LABEL_3X5 = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "J": ["001", "001", "001", "101", "010"],
    "K": ["101", "101", "110", "101", "101"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "101", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "Q": ["010", "101", "101", "111", "011"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "111"],
    "V": ["101", "101", "101", "101", "010"],
    "W": ["101", "101", "111", "111", "101"],
    "X": ["101", "101", "010", "101", "101"],
    "Y": ["101", "101", "010", "010", "010"],
    "Z": ["111", "001", "010", "100", "111"],
    "0": ["111", "101", "101", "101", "111"],
    "1": ["010", "110", "010", "010", "111"],
    "2": ["110", "001", "010", "100", "111"],
    "3": ["110", "001", "010", "001", "110"],
    "4": ["101", "101", "111", "001", "001"],
    "5": ["111", "100", "110", "001", "110"],
    "6": ["011", "100", "111", "101", "111"],
    "7": ["111", "001", "010", "010", "010"],
    "8": ["111", "101", "111", "101", "111"],
    "9": ["111", "101", "111", "001", "110"],
    "#": ["101", "111", "101", "111", "101"],
    ":": ["000", "010", "000", "010", "000"],
    "-": ["000", "000", "111", "000", "000"],
    "_": ["000", "000", "000", "000", "111"],
    "/": ["001", "001", "010", "100", "100"],
    "(": ["010", "100", "100", "100", "010"],
    ")": ["010", "001", "001", "001", "010"],
    ".": ["000", "000", "000", "000", "010"],
    "&": ["010", "101", "010", "101", "011"],
    "%": ["101", "001", "010", "100", "101"],
    " ": ["000", "000", "000", "000", "000"],
}


def draw_debug_label(canvas, text, x, y, color="#F5EBD3", scale=1):
    cx = x
    for ch in text.upper():
        pat = _LABEL_3X5.get(ch, _LABEL_3X5[" "])
        for gy, row in enumerate(pat):
            for gx, bit in enumerate(row):
                if bit == "1":
                    canvas.fill_rect(cx + gx * scale, y + gy * scale, scale, scale, color)
        cx += 4 * scale
