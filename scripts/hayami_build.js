/* 早見表・トップページのニュースなど、plans.js から作る部分をHTMLに書き込む（JavaScriptを動かさない検索エンジン用）。
 * 使い方: node scripts/hayami_build.js        … 書き込む
 *         node scripts/hayami_build.js --check … 古くなっていないか確かめるだけ（古ければ終了コード1） */
const fs = require("fs"), path = require("path"), ROOT = path.join(__dirname, "..");
globalThis.window = globalThis;
require("../assets/plans.js"); require("../assets/hayami.js");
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
fill("index.html", h => h.replace(/(<ul id="news">)[\s\S]*?(<\/ul>)/, (_, a, z) => a + D.news.map(n => `<li><time>${n.date}</time>${n.text}</li>`).join("") + z)
  .replace(/(<span id="chk">)[^<]*/, "$1料金データ：" + D.checked + "時点"));
fill("tools/shindan.html", h => h.replace(/(<span id="chk">)[^<]*/, "$1" + D.checked));
process.exit(stale ? 1 : 0);
