#!/usr/bin/env python3
"""全ページのヘッダー・フッター・スマホの下メニューをそろえる。
メニューを変えるとき、新しいページを足したときに  python3 scripts/layout.py  を実行する。
--check を付けると、古くなっていないか確かめるだけ（古ければ終了コード1）。
ページの本文と広告には触らない。"""
import os, posixpath, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
VER = "2026122405"  # style.css・assets/*.js を変えたら日付を上げる（古い見た目が残らないようにする）
ICON = {
 "home": '<path d="M3.5 10.5 12 3.5l8.5 7V19a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 19z"/><path d="M9.5 20.5v-6h5v6"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 "table": '<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="M3.5 9.5h17M3.5 14.5h17M9.5 9.5v10"/>',
 "sim": '<path d="M6 3.5h8l4 4V19a1.5 1.5 0 0 1-1.5 1.5h-10A1.5 1.5 0 0 1 5 19V4.5a1 1 0 0 1 1-1z"/><rect x="8" y="11" width="7" height="6" rx="1"/>',
 "wifi": '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.5 16a5 5 0 0 1 7 0"/><path d="M12 19.5h.01"/>',
}
NAV = [("tools/shindan.html", "30秒診断"), ("articles/hayamihyo.html", "早見表"), ("sim.html", "格安SIM"), ("hikari.html", "光回線"), ("tools/tanmatsu.html", "端末代")]
TABS = [("index.html", "ホーム", "home"), ("tools/shindan.html", "診断", "search"), ("articles/hayamihyo.html", "早見表", "table"), ("sim.html", "格安SIM", "sim"), ("hikari.html", "光回線", "wifi")]
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#0b7d55"/><rect x="9.5" y="5.5" width="13" height="21" rx="3" fill="#fff"/><path d="M13 20v-3M16 20v-6M19 20v-9" stroke="#0b7d55" stroke-width="2.2" stroke-linecap="round"/><path d="M14.5 23.6h3" stroke="#0b7d55" stroke-width="1.4" stroke-linecap="round"/></svg>'

def build(page):
    base = posixpath.dirname(page) or "."
    # 404 はどの階層でも出るので、先頭からのパスで書く
    r = (lambda t: "/" + ("" if t == "index.html" else t)) if page == "404.html" else (lambda t: posixpath.relpath(t, base))
    cur = lambda t: ' aria-current="page"' if t == page else ""
    head = (f'<header><div class="hd-in"><a href="{r("index.html")}" class="logo">{LOGO}スマホ代ラボ</a><nav class="gnav" aria-label="メニュー">'
            + "".join(f'<a href="{r(t)}"{cur(t)}>{n}</a>' for t, n in NAV)
            + f'</nav><a class="hd-cta" href="{r("tools/shindan.html")}">無料で診断</a></div></header>')
    a = lambda t, n: f'<a href="{r(t)}">{n}</a>'
    foot = ('<footer><div class="ft-in"><div><b>スマホ代ラボ</b><p>各社の公式サイトで確かめた料金だけを使い、割引まで入れた月額で比べるサイトです。広告（アフィリエイト）で運営しています。順位は広告の有無に関係なく、料金だけで決めています。</p></div>'
            '<div><b>調べる・比べる</b>' + a("tools/shindan.html", "30秒スマホ料金診断") + a("articles/hayamihyo.html", "スマホ代の早見表") + a("sim.html", "格安SIMの比較") + a("hikari.html", "光回線の比較") + a("tools/tanmatsu.html", "端末代込みの2年総額") + a("tools/norikae.html", "乗り換えの損得計算") + '</div>'
            '<div><b>このサイトについて</b>' + a("about.html", "運営者情報・料金の調べ方") + a("contact.html", "お問い合わせ") + a("privacy.html", "プライバシーポリシー") + '</div></div></footer>')
    tabs = ('<nav class="tabs" aria-label="下のメニュー">' + "".join(
        f'<a href="{r(t)}"{cur(t)}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[i]}</svg>{n}</a>' for t, n, i in TABS) + '</nav>')
    return head, foot + "\n" + tabs

def main():
    check, stale = "--check" in sys.argv, 0
    pages = subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard", "*.html"], text=True).split()
    for p in pages:
        old = open(p, encoding="utf-8").read()
        head, foot = build(p)
        new = re.sub(r"<header>.*?</header>", lambda m: head, old, count=1, flags=re.S)
        if "<footer>" in new:
            new = re.sub(r'<footer>.*?</footer>(\s*<nav class="tabs".*?</nav>)?', lambda m: foot, new, count=1, flags=re.S)
        else:
            new = new.replace("</main>", "</main>\n" + foot, 1)
        new = re.sub(r'(style\.css|assets/[a-z]+\.js)(\?v=\d+)?"', lambda m: f'{m[1]}?v={VER}"', new)
        assert "<header>" in new and "<footer>" in new, p
        if new != old:
            stale += 1
            if check: print("古い:", p, "→ python3 scripts/layout.py を実行")
            else: open(p, "w", encoding="utf-8").write(new); print("更新:", p)
    return check and stale
if __name__ == "__main__": sys.exit(1 if main() else 0)
