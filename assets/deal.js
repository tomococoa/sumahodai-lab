/* 料金カード（順位・会社・月額・ボタン）。トップの「その場で比較」と格安SIMの比較で使う。
 * 並び順は月額だけで決める（広告の有無は見ない）。plans.js の後に読み込む。
 * トップの最初の表示は node scripts/hayami_build.js がHTMLに書き込む */
(function(root){
const BASE = {call:"none", family:1, hikari:"none", card:"none", age60:false};
const num = n => Math.round(n).toLocaleString("ja-JP");
const NET = {none:"かけ放題なし", short:"短時間かけ放題込み", long:"24時間かけ放題込み"};
root.dealRank = function(q){
  const seen = {};
  return root.PLAN_DATA.plans.map(p => root.calcPlan(p, Object.assign({}, BASE, q))).filter(Boolean)
    .sort((a,b) => a.total - b.total).filter(r => !seen[r.p.brand] && (seen[r.p.brand] = 1));
};
/* opt.noAff: 広告を出さないプランのid。opt.from: 比べる今の月額（年間の差額を出す） */
root.dealCard = function(r, i, opt){
  opt = opt || {};
  const p = r.p, ad = p.aff && !(opt.noAff || []).includes(p.id);
  const save = opt.from && opt.from > r.total ? "<i>大手の無制限より年" + num((opt.from - r.total) * 12) + "円安い</i>" : "";
  return '<article class="deal' + (i === 0 ? " top1" : "") + '"><div class="rk">' + (i + 1) + '</div>' +
    '<div class="who"><b>' + p.brand + '</b><small>' + p.plan + '｜' + r.gbLabel + '・' + p.net + '</small></div>' +
    '<div class="yen">月 <b>' + num(r.total) + '</b>円' + save + '</div>' +
    '<div class="go">' + (ad ? '<p class="ctalead">' + (p.id === "ymobile" ? "正規取扱店Yステーションの窓口へ" : p.brand + "の公式サイトへ") + '</p><p class="cta">' + p.aff + '</p>' : '<p class="off"><a href="' + (p.url || root.planUrl(p)) + '" target="_blank" rel="noopener">公式サイトを見る</a></p>') + '</div>' +
    '<ul class="chips">' + p.points.slice(0, 2).map(x => "<li>" + x + "</li>").join("") + '</ul></article>';
};
root.dealList = (q, n, opt) => root.dealRank(q).slice(0, n).map((r, i) => root.dealCard(r, i, opt)).join("");
root.dealNote = q => "割引なし・税込・" + NET[q.call || "none"] + "の月額";
})(typeof window !== "undefined" ? window : globalThis);
