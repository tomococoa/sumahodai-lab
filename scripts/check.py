#!/usr/bin/env python3
"""公開前の点検。1つでも問題があれば終了コード1。  使い方: python3 scripts/check.py
 - ページ内リンク切れ、JSON-LD、title/description/canonical、サイトマップの過不足
 - A8の広告リンクの文言が、発行された原文のままか（A8は文言の変更を禁止している）
 - Yステーション（ワイモバイル）の広告が出るページに、広告主が禁止する言葉がないか
 - 旧ドメイン・もしもアフィリエイトのリンクが残っていないか
 - 早見表・トップの新着が assets/plans.js と一致しているか
新しい広告を置いたら、A8 の一覧に「コード: 原文」を足すこと。"""
import html, json, os, posixpath, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = "https://sumahodailab.com/"
A8 = {
    "4BIJFU+AL1FXU+4SHG+5YRHE": ["【おてがる光】"],
    "4BIJFU+AL1FXU+4SHG+5YJRM": ["複雑な条件なし！契約期間しばりなし光回線【おてがる光】"],
    "4BIJFU+ALMVJM+1QFI+354KNM": ["DTI 光"],
    "4BIJFU+ALMVJM+1QFI+354SDE": ["【DTI 光】 最低利用期間も違約金もなし！！"],
    "4BIJFU+AM8B5E+447K+BYLJM": ["【＠nifty光】キャンペーン実施中！"],
    "4BIJFU+B2B0HE+348K+2Z8T76": ["九州のネット回線ならBBIQがおトク！"],
    "4BIK8I+25EDF6+5W58+5YJRM": ["データ無制限・国内通話無料・楽天ポイントでお得に使える【楽天モバイル】"],
    "4BIK8I+25ZT0Y+3NMM+614CY": ["【SoftBank光キャンペーン】新規・転用・事業者変更申込でキャッシュバック！"],
    "4BIJFU+AM8B5E+447K+BWVTE": ["【＠nifty光】"],
    "4BIJFU+B0IPO2+3UM0+5YRHE": ["格安SIMなら【ＬＩＢＭＯ】"],
    "4BIJFU+B2B0HE+348K+2Z861U": ["BBIQキャンペーン"],
    "4BIJFU+BAN2YA+B4+2Z6GBM": ["【BIGLOBE】"],
    "4BIJFU+BB8IK2+3SPO+CKHNGY": ["安定した光回線をコスパ良く【ahamo光】"],
    "4BIK8I+25EDF6+5W58+5YRHE": ["【楽天モバイル】"],
    "4BIK8I+25ZT0Y+3NMM+61JSI": ["SoftBank光キャンペーンサイト"],
    "4BIK8I+2BCPGY+424K+BY642": ["【Yステーション】お問合せ・お申込みはこちら"],
    "4BIK8I+2BCPGY+424K+BYDTU": ["【Yステーション】お見積り・ご相談はこちら"],
}
Y_CODE = "4BIK8I+2BCPGY+424K"
Y_NG = re.compile(r"iPhone|iPad|Apple|アイフォン|一括\s*[01０１]\s*円|実質\s*[01０１]\s*円|転売|買取", re.I)
err = []
pages = sorted(subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard", "*.html"], text=True).split())
plans = open("assets/plans.js", encoding="utf-8").read()
site = open("sitemap.xml", encoding="utf-8").read()
for f in pages:
    s = open(f, encoding="utf-8").read()
    base = posixpath.dirname(f)
    for u in re.findall(r'(?:href|src)="([^"]+)"', s):
        if "${" in u or re.match(r"(https?:|mailto:|tel:|data:|#|//)", u):
            continue
        p = u.split("#")[0].split("?")[0]
        t = p.lstrip("/") if p.startswith("/") else posixpath.normpath(posixpath.join(base, p))
        if p.endswith("/"): t = posixpath.join(t, "index.html")
        if not os.path.exists(t):
            err.append(f"{f}: リンク切れ {u}")
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: json.loads(j)
        except ValueError as e: err.append(f"{f}: JSON-LD {e}")
    if re.search(r"tomococoa\.github\.io|moshimo\.com", s):
        err.append(f"{f}: 旧ドメインかもしものリンクが残っている")
    if f == "404.html":
        continue
    if "<h1" not in s: err.append(f"{f}: h1 がない")
    if 'name="description"' not in s: err.append(f"{f}: description がない")
    url = BASE + ("" if f == "index.html" else f)
    if f'rel="canonical" href="{url}"' not in s: err.append(f"{f}: canonical が違う")
    if f"<loc>{url}</loc>" not in site: err.append(f"{f}: sitemap.xml にない")
    # Yステーションの広告が出うるページ（直接置いた、または planAction を除外指定なしで呼ぶ）
    shows = Y_CODE in s or any('"ymobile"' not in a for a in re.findall(r"planAction\(([^)]*)\)", s))
    if f == "tools/tanmatsu.html":  # 楽天・ahamo だけを渡す2行は対象外
        shows = Y_CODE in s or 'planAction(r)' in s
    if shows and (m := Y_NG.search(re.sub(r'<style.*?</style>|<link rel="apple-touch-icon"[^>]*>', "", s, flags=re.S))):
        err.append(f"{f}: ワイモバイル広告のあるページに使えない言葉「{m[0]}」")
for u in re.findall(r"<loc>([^<]+)</loc>", site):
    p = u.replace(BASE, "") or "index.html"
    if not os.path.exists(p): err.append(f"sitemap.xml: ファイルがない {u}")
def a8(where, code, text):
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).strip()
    if code not in A8: err.append(f"{where}: 一覧にない広告コード {code}（{text}）")
    elif text not in A8[code]: err.append(f"{where}: 広告の文言が原文と違う「{text}」")
for f in pages + ["assets/plans.js"]:
    s = open(f, encoding="utf-8").read()
    for c, t in re.findall(r'<a [^>]*href="https://px\.a8\.net/svt/ejp\?a8mat=([^"&]+)[^"]*"[^>]*>(.*?)</a>', s, re.S):
        a8(f, c, t)
if subprocess.run(["node", "scripts/hayami_build.js", "--check"]).returncode:
    err.append("早見表かトップの新着が古い: node scripts/hayami_build.js を実行")
if subprocess.run([sys.executable, "scripts/layout.py", "--check"]).returncode:
    err.append("ヘッダー・フッターが古い: python3 scripts/layout.py を実行")
hk = open("hikari.html", encoding="utf-8").read()
for v in re.findall(r"data-hk>([^<]+)<", open("index.html", encoding="utf-8").read()):
    if v + "円" not in hk: err.append(f"index.html: 光回線の料金 {v}円 が hikari.html にない（片方だけ直していないか確認）")
print("\n".join(err) or f"問題なし（{len(pages)}ページ）")
sys.exit(bool(err))
