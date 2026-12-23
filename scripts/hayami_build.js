/* 早見表・トップページのニュースなど、plans.js から作る部分をHTMLに書き込む（JavaScriptを動かさない検索エンジン用）。
 * 使い方: node scripts/hayami_build.js        … 書き込む
 *         node scripts/hayami_build.js --check … 古くなっていないか確かめるだけ（古ければ終了コード1） */
const fs = require("fs"), path = require("path"), ROOT = path.join(__dirname, "..");
globalThis.window = globalThis;
require("../assets/plans.js"); require("../assets/hayami.js"); require("../assets/deal.js");
const D = PLAN_DATA, check = process.argv.includes("--check"); let stale = 0;
function fill(file, edit){
  const f = path.join(ROOT, file), old = fs.readFileSync(f, "utf8"), now = edit(old);
  if(now === old) return;
  if(check){ stale++; console.log("古い:", file, "→ node scripts/hayami_build.js を実行してください"); }
  else { fs.writeFileSync(f, now); console.log("更新:", file); }
}
for(const file of ["articles/hayamihyo.html"])
  fill(file, h => h.replace(/(<div class="tablewrap" data-hayami="(\w+)">)[\s\S]*?(<\/div>)/g, (_, a, k, z) => a + HAYAMI[k]() + z)
    .replace(/(<span data-checked>)[^<]*/g, "$1" + D.checked));
/* トップページ：data-price="プランid:GB" は月額、data-save="高いid:安いid:GB" は年間の差額、data-w は棒の長さ、data-setmax は割引の最大額 */
const price = (id, gb) => calcPlan(D.plans.find(p => p.id === id), {gb:+gb, call:"none", family:1, hikari:"none", card:"none", age60:false}).total;
const n = v => v.toLocaleString("ja-JP");
const setMax = Math.max(...D.plans.map(p => { const h = p.hikari ? p.hikari.amt : 0, f = p.family ? Math.max(...Object.values(p.family)) : 0; return p.noStack ? Math.max(h, f) : h + f; }));
fill("index.html", h => h.replace(/(<ul id="news">)[\s\S]*?(<\/ul>)/, (_, a, z) => a + D.news.slice(0, 5).map(x => `<li><time>${x.date}</time>${x.text}</li>`).join("") + z)
  .replace(/(<span id="chk">)[^<]*/, "$1料金データ：" + D.checked + "時点")
  .replace(/(<div class="deals" id="deals"[^>]*>)[\s\S]*?(<\/div>\n<p class="sub">)/, (_, a, z) => a + dealList({gb:20, call:"none"}, 3, {noAff:["ymobile"]}) + z)
  .replace(/(data-price="([\w-]+):(\d+)"[^>]*>)[^<]*/g, (_, a, id, gb) => a + n(price(id, gb)))
  .replace(/(data-save="([\w-]+):([\w-]+):(\d+)"[^>]*>)[^<]*/g, (_, a, x, y, gb) => a + n((price(x, gb) - price(y, gb)) * 12))
  .replace(/style="width:[\d.]+%" data-w="([\w-]+):(\d+)"/g, (_, id, gb) => `style="width:${Math.round(price(id, gb) / price("docomo-max", 100) * 100)}%" data-w="${id}:${gb}"`)
  .replace(/(data-setmax>)[^<]*/, "$1" + n(setMax)));
fill("tools/shindan.html", h => h.replace(/(<span id="chk">)[^<]*/, "$1" + D.checked));
process.exit(stale ? 1 : 0);
