#!/usr/bin/env python3
"""カードや記事の絵（assets/img/*.svg）を作る。全部この中の図形で描いた自作の絵で、会社のロゴや他社の画像は使わない。
絵を足すときは ART に1つ足して  python3 scripts/illust.py  を実行する。"""
import os
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img")
G, GD, G2, Y, INK, W, OR, BL, SK = "#0b7d55", "#075c3f", "#bfe6d4", "#ffd43b", "#16352a", "#fff", "#ff8a4c", "#5aa9e6", "#f6c9a4"
FONT = "font-family=\"'Hiragino Sans','Noto Sans JP','Yu Gothic UI',sans-serif\" font-weight=\"800\""
def rr(x, y, w, h, r, f, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def ci(x, y, r, f, extra=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>'
def pa(d, s=INK, w=5, f="none"): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def tx(x, y, s, t, f=INK, a="middle"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" {FONT}>{t}</text>'
def g(x, y, inner, s=1, rot=0): return f'<g transform="translate({x} {y}) scale({s}) rotate({rot})">{inner}</g>'
def phone(inner="", f=W): return rr(0, 0, 84, 150, 14, INK) + rr(6, 8, 72, 134, 8, f) + rr(32, 12, 20, 4, 2, INK) + inner
def coin(): return ci(0, 0, 20, "#e0a800") + ci(0, -3, 20, Y) + tx(0, 5, 22, "¥", "#8a6400")
def coins(n): return "".join(g(0, -i * 9, '<ellipse cx="0" cy="4" rx="24" ry="9" fill="#e0a800"/><ellipse cx="0" cy="0" rx="24" ry="9" fill="%s"/>' % Y) for i in range(n))
def wifi(c=G, w=7): return pa("M-34-14A50 50 0 0 1 34-14M-21 2A31 31 0 0 1 21 2", c, w) + ci(0, 18, 6, c)
def house(c=W, roof=G): return pa("M-58 0 0-50 58 0", roof, 11) + f'<path d="M-44-6 0-44 44-6V52H-44z" fill="{c}"/>' + pa("M-58 0 0-50 58 0", roof, 11)
def sim(c=Y): return f'<path d="M0 6a6 6 0 0 1 6-6h34l18 18v58a6 6 0 0 1-6 6H6a6 6 0 0 1-6-6z" fill="{c}"/>' + rr(13, 34, 32, 32, 5, "#e8b200") + pa("M13 50h32M29 34v32", "#a97f00", 2)
def person(c, s=1): return g(0, 0, ci(0, -30, 15, SK) + '<path d="M-15-32a15 15 0 0 1 30 0c-8-5-22-5-30 0z" fill="%s"/>' % INK + f'<path d="M-24 26c0-24 8-36 24-36s24 12 24 36z" fill="{c}"/>', s)
def bars(c=G): return rr(0, 26, 12, 20, 3, c) + rr(18, 14, 12, 32, 3, c) + rr(36, 0, 12, 46, 3, c)
def play(): return rr(0, 0, 56, 38, 6, G) + f'<path d="M22 11v16l14-8z" fill="{W}"/>'
def cal(t): return rr(0, 0, 92, 84, 10, W) + rr(0, 0, 92, 24, 10, OR) + rr(0, 14, 92, 10, 0, OR) + rr(20, -7, 7, 16, 3, INK) + rr(65, -7, 7, 16, 3, INK) + tx(46, 62, 26, t)
def check(c=G): return ci(0, 0, 18, c) + pa("m-8 0 6 6 11-12", W, 5)
def lens(): return ci(0, 0, 30, W, f'stroke="{INK}" stroke-width="9"') + pa("m23 23 24 24", INK, 11)
def arrow(c=G): return pa("M0 0h52M36-15l16 15-16 15", c, 9)
def bub(t, w=92, c=W, f=INK): return rr(0, 0, w, 40, 12, c) + f'<path d="M20 38l-4 16 20-16z" fill="{c}"/>' + tx(w / 2, 27, 20, t, f)
def doc(): return rr(0, 0, 80, 104, 8, W) + "".join(rr(12, 34 + i * 14, 56 - (i == 3) * 20, 6, 3, G2) for i in range(4)) + rr(12, 12, 38, 12, 3, G)
def wave(c, y=160): return f'<path d="M0 {y}c60-22 110 14 180-4s110-18 220 6V200H0z" fill="{c}"/>'
def dots(c): return "".join(ci(x, y, 4, c) for x, y in [(34, 30), (60, 44), (366, 34), (342, 56), (376, 78), (24, 74)])
def art(bg, *parts): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 200" width="400" height="200">{rr(0,0,400,200,0,bg)}' + "".join(parts) + "</svg>\n"
A, B, C, D, E_ = "#d9f1e6", "#fff1c9", "#dcecfa", "#ffe3d3", "#e9e6fb"
ART = {
 # 目的別のおすすめ
 "unlimited": art(D, wave("#ffd0b8"), dots(OR), g(158, 28, phone(g(14, 34, play()) + tx(42, 112, 46, "∞", G)), 1), g(290, 92, play(), 1.1), g(60, 88, bars(OR), 1.2), g(322, 60, coin(), .9)),
 "saving": art(B, wave("#ffe08a"), dots("#e0a800"), g(158, 28, phone(tx(42, 66, 26, "20GB", G) + rr(16, 82, 52, 10, 5, G2) + rr(16, 82, 36, 10, 5, G) + g(42, 118, check(), .8))), g(300, 158, coins(6)), g(94, 158, coins(3)), g(94, 74, coin())),
 "family": art(A, wave(G2), dots(G), g(200, 84, house(), 1.35), g(200, 104, wifi(), .7), g(92, 144, person(OR)), g(308, 144, person(BL)), g(260, 152, person(G), .8)),
 "home": art(C, wave("#b9d9f3"), dots(BL), g(200, 92, house(), 1.45), g(200, 106, wifi(BL), .9), g(318, 150, coins(4)), g(70, 122, bars(BL), 1.1)),
 # 光回線
 "nolock": art(A, wave(G2), dots(G), g(96, 62, cal("0円")), g(284, 106, house(), 1.1), g(284, 112, wifi(), .62), pa("M205 86a20 20 0 0 1 38-6", INK, 7), rr(198, 94, 46, 38, 8, Y), ci(221, 112, 5, INK)),
 "setwari": art(D, wave("#ffd0b8"), dots(OR), g(88, 34, phone(tx(42, 84, 24, "−割", OR))), g(286, 104, house(), 1.15), g(286, 112, wifi(OR), .65), pa("M192 106h32M208 90v32", INK, 9)),
 "ahamo": art(C, wave("#b9d9f3"), dots(BL), g(88, 34, phone(g(42, 74, wifi(BL), .7))), g(286, 104, house(), 1.15), g(286, 112, wifi(BL), .65), g(196, 106, arrow(INK), .7)),
 "kyushu": art(B, f'<path d="M0 160 92 62l34 34 40-54 86 118z" fill="#9bd3b8"/><path d="M150 65l16-22 18 25-17 9z" fill="{W}"/>', wave(G2, 158), dots("#e0a800"), g(294, 100, house(), 1.15), g(294, 110, wifi(), .65)),
 # 記事
 "esim": art(C, wave("#b9d9f3"), dots(BL), g(158, 28, phone(g(20, 40, sim(), .75) + g(42, 122, check(), .7))), g(286, 70, sim("#fff"), .9), g(66, 100, bars(BL), 1.1)),
 "versus": art(A, wave(G2), dots(G), g(74, 42, phone(tx(42, 88, 34, "A", G)), .9), g(162, 28, phone(tx(42, 88, 38, "B", OR))), g(254, 42, phone(tx(42, 88, 34, "C", BL)), .9)),
 "kids": art(B, wave("#ffe08a"), dots("#e0a800"), g(130, 130, person(G), 1.5), g(222, 146, person(OR), 1.05), g(262, 44, phone(g(42, 74, wifi(), .7)), .75), g(60, 52, bub("学割", 80))),
 "mnp": art(D, wave("#ffd0b8"), dots(OR), g(66, 40, phone(tx(42, 88, 20, "090")), .9), g(262, 40, phone(tx(42, 88, 20, "090", G), "#e6f5ee"), .9), g(170, 104, arrow(OR), 1.15)),
 "two": art(E_, wave("#cfc9f5"), dots("#8b7fe0"), g(92, 32, phone(tx(42, 90, 40, "Y", "#d6336c"))), g(224, 32, phone(tx(42, 90, 34, "UQ", "#7048e8"))), tx(200, 118, 26, "VS")),
 "wari": art(A, wave(G2), dots(G), g(126, 92, house(), 1.3), g(126, 104, wifi(), .75), g(238, 32, phone(tx(42, 72, 18, "セット割", G) + tx(42, 104, 24, "−円", OR)))),
 "senior": art(B, wave("#ffe08a"), dots("#e0a800"), g(120, 134, ci(0, -30, 15, SK) + '<path d="M-16-32a16 16 0 0 1 32 0c-8-5-24-5-32 0z" fill="#cfd6d3"/><path d="M-24 26c0-24 8-36 24-36s24 12 24 36z" fill="#0b7d55"/>', 1.6), g(204, 30, phone(tx(42, 76, 26, "60+", G) + g(42, 112, check(), .8))), g(312, 128, coin(), 1.1)),
 "giga": art(C, wave("#b9d9f3"), dots(BL), g(158, 28, phone(pa("M20 96a24 24 0 1 1 44 0", G2, 10) + pa("M20 96a24 24 0 0 1 24-36", G, 10) + tx(42, 122, 20, "GB"))), g(298, 82, lens()), g(66, 96, bars(BL), 1.2)),
 "return": art(E_, wave("#cfc9f5"), dots("#8b7fe0"), g(82, 40, phone(tx(42, 90, 24, "2年")), .9), g(178, 88, arrow("#7048e8"), 1), pa("M238 122h40", "#7048e8", 0), rr(262, 82, 84, 66, 8, "#e0ac6b"), rr(262, 82, 84, 20, 8, "#c98f49"), rr(296, 82, 16, 30, 2, "#f3d3a6")),
 "news": art(A, wave(G2), dots(G), g(100, 48, doc(), 1.15), g(222, 62, bub("NEW", 96, OR, W), 1.1), g(290, 152, coins(3))),
}
os.makedirs(OUT, exist_ok=True)
for k, v in ART.items(): open(os.path.join(OUT, k + ".svg"), "w", encoding="utf-8").write(v)
print(len(ART), "枚")
