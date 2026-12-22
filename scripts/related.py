#!/usr/bin/env python3
"""各ページ末尾の「あわせて読みたい」(関連リンク)を作り直す。

新しいページを足したら:
  1. TITLES にそのページの表示名を足す
  2. RELATED にそのページの関連ページ(3〜4本)を足し、近いページの関連にも入れる
  3. リポジトリの一番上で  python3 scripts/related.py  を実行する
ブロックは <!-- related:start --> 〜 <!-- related:end --> の間に入る(なければ </main> の直前に作る)。
広告リンクなど、ほかの部分には触らない。
"""
import os, posixpath, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TITLES = {
    "sim.html": "格安SIM・オンライン専用プランの料金比較",
    "hikari.html": "光回線の月額料金比較",
    "tools/shindan.html": "30秒スマホ料金診断",
    "tools/norikae.html": "スマホ乗り換え損益シミュレーター｜何ヶ月で元が取れる？",
    "tools/tanmatsu.html": "スマホ本体を買うと月いくら？端末代込みの2年総額シミュレーター",  # Yステーション広告のあるページにも出るので、Apple製品名を入れない
    "articles/data-check.html": "携帯のギガ数を確認する方法｜8社のアプリ別の見方と目安",
    "articles/hayamihyo.html": "スマホ代の早見表｜ギガ数・家族・光回線別の一番安いプラン",
    "articles/henkyaku.html": "スマホの返却プログラムとは？仕組みと注意点",
    "articles/mnp-onestop.html": "MNPワンストップとは？予約番号なしで乗り換える手順",
    "articles/news-2026-12.html": "【2026年12月】スマホ料金の最新ニュースまとめ",
    "articles/senior.html": "60歳以上のスマホプランの選び方",
    "articles/set-wari.html": "光回線のセット割・家族割の仕組み",
    "articles/ymobile-uq.html": "ワイモバイルとUQモバイルの違いは？",
    "articles/kodomo-sumaho.html": "子ども・学生のスマホが安いプランは？親子割・学割を比較",
    "articles/ahamo-linemo-rakuten.html": "ahamo・LINEMO・楽天モバイルの違いは？料金と通話を比較",
    "articles/esim.html": "eSIMとは？メリット・デメリットと乗り換え・機種変更の手順",
}

RELATED = {
    "sim.html": ["articles/hayamihyo.html", "articles/ahamo-linemo-rakuten.html", "articles/data-check.html", "articles/ymobile-uq.html"],
    "hikari.html": ["articles/set-wari.html", "articles/hayamihyo.html", "articles/news-2026-12.html", "tools/shindan.html"],
    "tools/shindan.html": ["articles/hayamihyo.html", "articles/data-check.html", "tools/norikae.html", "articles/set-wari.html"],
    "tools/norikae.html": ["tools/shindan.html", "articles/mnp-onestop.html", "tools/tanmatsu.html", "articles/henkyaku.html"],
    "tools/tanmatsu.html": ["articles/henkyaku.html", "tools/norikae.html", "sim.html", "articles/mnp-onestop.html"],
    "articles/data-check.html": ["articles/hayamihyo.html", "articles/ahamo-linemo-rakuten.html", "tools/shindan.html", "sim.html"],
    "articles/hayamihyo.html": ["tools/shindan.html", "articles/data-check.html", "articles/set-wari.html", "tools/norikae.html"],
    "articles/henkyaku.html": ["tools/tanmatsu.html", "tools/norikae.html", "articles/mnp-onestop.html", "sim.html"],
    "articles/mnp-onestop.html": ["tools/norikae.html", "articles/esim.html", "sim.html", "articles/henkyaku.html"],
    "articles/news-2026-12.html": ["hikari.html", "articles/set-wari.html", "articles/ymobile-uq.html", "sim.html"],
    "articles/senior.html": ["articles/hayamihyo.html", "articles/data-check.html", "articles/ymobile-uq.html", "tools/shindan.html"],
    "articles/set-wari.html": ["hikari.html", "articles/ymobile-uq.html", "articles/hayamihyo.html", "tools/shindan.html"],
    "articles/ymobile-uq.html": ["articles/set-wari.html", "articles/mnp-onestop.html", "articles/kodomo-sumaho.html", "sim.html"],
    "articles/kodomo-sumaho.html": ["articles/ymobile-uq.html", "articles/hayamihyo.html", "tools/tanmatsu.html", "articles/set-wari.html"],
    "articles/ahamo-linemo-rakuten.html": ["articles/hayamihyo.html", "articles/data-check.html", "articles/ymobile-uq.html", "articles/mnp-onestop.html"],
    "articles/esim.html": ["articles/mnp-onestop.html", "articles/ahamo-linemo-rakuten.html", "tools/tanmatsu.html", "tools/norikae.html"],
}

BLOCK_RE = re.compile(r"\n?<!-- related:start -->.*?<!-- related:end -->\n?", re.S)


def block(page):
    base = posixpath.dirname(page) or "."
    links = "\n".join(
        f'<a href="{posixpath.relpath(t, base)}">{TITLES[t]}</a>' for t in RELATED[page]
    )
    return ("\n<!-- related:start -->\n<section class=\"related\">\n<h2>あわせて読みたい</h2>\n"
            f"<div class=\"list\">\n{links}\n</div>\n</section>\n<!-- related:end -->\n")


def main():
    for page, targets in RELATED.items():
        assert 3 <= len(targets) <= 4 and page not in targets, page
        for t in targets:
            assert t in TITLES and os.path.exists(os.path.join(ROOT, t)), t
        path = os.path.join(ROOT, page)
        html = open(path, encoding="utf-8").read()
        new = BLOCK_RE.sub("\n", html)
        assert new.count("</main>") == 1, page
        new = new.replace("\n</main>", block(page) + "</main>", 1)
        if new != html:
            open(path, "w", encoding="utf-8").write(new)
            print("updated", page)
    missing = [p for p in TITLES if p not in RELATED]
    if missing:
        sys.exit("RELATED がないページ: " + ", ".join(missing))


if __name__ == "__main__":
    main()
