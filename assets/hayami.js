/* スマホ代の早見表：plans.js の料金データから表を作る。
 * ページを開くと最新のデータで表を作り直す。HTMLに書いてある表（検索エンジン用）は
 *   node scripts/hayami_build.js
 * で更新する。plans.js の料金を変えたら実行する。 */
(function(root){
const yen = n => Math.round(n).toLocaleString("ja-JP") + "円";
const D = () => root.PLAN_DATA, base = {call:"none", family:1, hikari:"none", card:"none", age60:false};
const rank = q => D().plans.map(p => root.calcPlan(p, Object.assign({}, base, q))).filter(Boolean).sort((a,b) => a.total - b.total);
const best = (q, f) => { const r = rank(q).filter(f || (() => true)); return r.filter(x => x.total === r[0].total); };
const cell = rs => rs.map(r => r.p.brand).filter((b,i,a) => a.indexOf(b) === i).join("・") + "<br><strong>" + yen(rs[0].total) + "</strong>";
const table = (head, rows) => '<table class="cmp"><thead><tr>' + head.map(h => "<th>" + h + "</th>").join("") + "</tr></thead><tbody>" +
  rows.map(r => "<tr><th>" + r[0] + "</th>" + r.slice(1).map(c => "<td>" + c + "</td>").join("") + "</tr>").join("") + "</tbody></table>";
const GB = [[3,"3GBまで"],[10,"10GBまで"],[20,"20GBまで"],[30,"30GBまで"],[60,"60GBまで"],[100,"60GB超・無制限"]];
const BIG = r => ["ドコモ","au","ソフトバンク","ワイモバイル","UQモバイル"].includes(r.p.brand);

/* 家族n人が同じ使い方をしたときの合計。ワイモバイルの家族割は1回線目が対象外なので、その分を戻す */
function familyBest(gb, n, hikari){
  const rs = rank({gb, family: n >= 3 ? 3 : n, hikari}).map(r => {
    const fam = r.parts.find(x => x.label === "家族割");
    return {r, sum: r.total * n + (fam && r.p.id === "ymobile" ? -fam.amt : 0)};
  }).sort((a,b) => a.sum - b.sum);
  return rs.filter(x => x.sum === rs[0].sum);
}
/* 診断で選べる条件（今の料金を除く1,620通り）で、それぞれ何回1位になるか。同額1位はどちらも数える */
function share(){
  const w = {}; let n = 0;
  for(const gb of [3,10,20,30,60,100]) for(const call of ["none","short","long"]) for(const family of [1,2,3])
  for(const hikari of ["none","docomo","au","sb","any"]) for(const card of ["none","normal","gold"]) for(const age60 of [false,true]){
    n++; new Set(best({gb,call,family,hikari,card,age60}).map(r => r.p.brand)).forEach(b => w[b] = (w[b]||0) + 1);
  }
  return {n, list: Object.entries(w).sort((a,b) => b[1] - a[1])};
}
root.HAYAMI = {
  solo: () => table(["使うギガ数","電話はほぼしない","短い電話をときどき","長電話が多い"],
    GB.map(([g,l]) => [l, cell(best({gb:g})), cell(best({gb:g,call:"short"})), cell(best({gb:g,call:"long"}))])),
  net: () => table(["家の光回線","ギガ数","大手・サブブランドの最安<br>（セット割込み）","オンライン専用・格安SIMの最安<br>（セット割なし）"],
    [["sb","SoftBank 光"],["au","auひかりなど"],["docomo","ドコモ光"]].flatMap(([h,l]) => [[3,"3GB"],[20,"20GB"],[30,"30GB"]].map(([g,gl]) =>
      [l, gl, cell(best({gb:g,hikari:h}, BIG)), cell(best({gb:g}, r => !BIG(r)))]))),
  family: () => table(["1人あたり","2人の合計","3人の合計","4人の合計"],
    GB.slice(0,5).map(([g,l]) => [l].concat([2,3,4].map(n => { const b = familyBest(g,n,"none");
      return b.map(x => x.r.p.brand).filter((v,i,a) => a.indexOf(v) === i).join("・") + "<br><strong>" + yen(b[0].sum) + "</strong>"; })))),
  down: () => { const from = [["docomo-max","ドコモ MAX"],["au-valuelink","auバリューリンクプラン"],["sb-teigaku","ソフトバンク テイガク無制限"]];
    return table(["今のプラン（無制限・割引なし）","20GBで足りる人","無制限のまま"], from.map(([id,l]) => {
      const now = D().plans.find(p => p.id === id).tiers.slice(-1)[0][1];
      const f = g => { const b = best({gb:g}); return b[0].p.brand + "なら年間<br><strong>" + yen((now - b[0].total) * 12) + "安い</strong>"; };
      return [l + "<br><span class=\"sub\">月" + yen(now) + "</span>", f(20), f(100)]; })); },
  share: () => { const s = share();
    return table(["会社","1位になった条件の数","割合"], s.list.map(([b,c]) => [b, c.toLocaleString("ja-JP") + "通り", c / s.n < 0.01 ? "1%未満" : Math.round(c / s.n * 100) + "%"])); },
  checked: () => D().checked
};
if(typeof document !== "undefined") document.querySelectorAll("[data-hayami]").forEach(e => { e.innerHTML = root.HAYAMI[e.dataset.hayami](); });
})(typeof window !== "undefined" ? window : globalThis);
