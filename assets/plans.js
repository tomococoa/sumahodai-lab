/* スマホ代ラボ 料金データ（税込・円/月）
 * 最終確認日：2026-12-22（ドコモ MAX・ahamo・LINEMO・ワイモバイル・UQ・ソフトバンク ミニフィット2・au シニアバリューを確認。LIBMOは12-05、ほかは12-07〜12-21に確認）
 * 料金を変えるときは、このファイルだけを直せば診断ツールに反映されます。
 * tiers: [データ上限GB, 月額]（9999 = 無制限）
 * call: short = 5〜10分かけ放題の追加料金（0 = プランに含む / null = 公式で確認できず対象外）
 *       long  = 24時間かけ放題の追加料金 / long60 = 60歳以上の人の24時間かけ放題の追加料金
 * aff : 提携広告のコード。A8.netの規約で文言（リンクの文字）は変えられないので、説明は affLead（リンクの外）に書く
 * affBig: 広い場所（診断結果など）で使う長い文言の広告。なければ aff を使う
 * hikari: 光回線セット割 {type, amt}  family: {2:2回線時, 3:3回線以上時}
 * card: {normal: 年会費無料カード, gold: ゴールドカード}
 * noStack: 光セット割と家族割が重ならないブランド
 */
window.PLAN_DATA = {
  checked: "2026年12月22日",
  plans: [
    {id:"docomo-mini2", brand:"ドコモ", plan:"ドコモ mini2", net:"ドコモ回線", color:"#cc0033",
     tiers:[[6,3278],[12,4598]], call:{short:880,long:1980,long60:990},
     hikari:{type:"docomo",amt:1210}, family:{2:550,3:550}, card:{normal:220,gold:550},
     points:["家族間の国内通話が無料","60歳以上はかけ放題が990円"], src:"docomo.ne.jp/charge/docomo_mini2/"},
    {id:"docomo-max", brand:"ドコモ", plan:"ドコモ MAX", net:"ドコモ回線", color:"#cc0033",
     tiers:[[1,5698],[3,6798],[9999,8448]], call:{short:880,long:1980},
     hikari:{type:"docomo",amt:1210}, family:{2:550,3:1210}, card:{normal:220,gold:550},
     points:["使った量で料金が3段階","3GBを超えるとデータ無制限"], src:"docomo.ne.jp/charge/docomo_max/"},
    {id:"ahamo", brand:"ahamo", plan:"ahamo", net:"ドコモ回線", color:"#00a0e9",
     tiers:[[40,3135],[60,4125],[120,5115]], call:{short:0,long:1100},
     points:["5分以内の国内通話が無料","事務手数料0円","海外91の国・地域で月40GBまで追加料金なし"], src:"ahamo.com/plan/"},
    {id:"au-mini", brand:"au", plan:"スマホミニプラン＋", net:"au回線", color:"#eb5505",
     tiers:[[1,4928],[3,6578],[5,8228]], call:{short:880,long:1980},
     hikari:{type:"au",amt:1100}, family:{2:660,3:1210}, card:{normal:220,gold:220},
     points:["使った量で料金が3段階（5GBまで）"], src:"au.com/mobile/charge/smartphone/plan/sp-mini-plus/"},
    {id:"au-senior", brand:"au", plan:"シニアバリュープラン", net:"au回線", color:"#eb5505", age60:true,
     tiers:[[5,4048]], call:{short:0,long:1100},
     hikari:{type:"au",amt:1100}, card:{normal:220,gold:220},
     points:["60歳以上が対象","5分以内の国内通話が無料","家族への国内通話が無料（申込必要）"], src:"au.com/mobile/charge/smartphone/plan/seniorvalue/"},
    {id:"au-valuelink", brand:"au", plan:"auバリューリンクプラン", net:"au回線", color:"#eb5505",
     tiers:[[9999,8008]], call:{short:880,long:1980},
     hikari:{type:"au",amt:1100}, family:{2:660,3:1210}, card:{normal:220,gold:220},
     points:["データ無制限","Pontaパスつき"], src:"au.com/mobile/charge/"},
    {id:"uq-toku2", brand:"UQモバイル", plan:"トクトクプラン2", net:"au回線", color:"#e6007e", noStack:true,
     tiers:[[5,2948],[30,4048]], call:{short:880,long:1980,long60:880},
     hikari:{type:"au",amt:1100}, family:{2:550,3:550}, card:{normal:220,gold:220},
     points:["5GB以下の月は自動で1,100円引き","60歳以上はかけ放題が880円"], src:"uqwimax.jp/mobile/plan/tokutoku2/"},
    {id:"uq-komikomi", brand:"UQモバイル", plan:"コミコミプランバリュー", net:"au回線", color:"#e6007e",
     tiers:[[35,3828]], call:{short:0,long:1100},
     points:["10分以内の国内通話が無料","Pontaパスつき","初めての加入なら最大13ヶ月 3,168円"], src:"uqwimax.jp/mobile/plan/komikomi-pv/"},
    {id:"sb-minifit2", brand:"ソフトバンク", plan:"ミニフィット2", net:"ソフトバンク回線", color:"#555",
     tiers:[[2,5258],[5,6358]], call:{short:880,long:1980},
     hikari:{type:"sb",amt:1100}, family:{2:220,3:550}, card:{normal:330,gold:550},
     points:["使った量で料金が2段階（5GBまで）"], src:"softbank.jp/mobile/price_plan/data/minifit2/"},
    {id:"sb-teigaku", brand:"ソフトバンク", plan:"テイガク無制限", net:"ソフトバンク回線", color:"#555",
     tiers:[[9999,8008]], call:{short:880,long:1980},
     hikari:{type:"sb",amt:1100}, family:{3:1210}, card:{gold:550},
     points:["データ無制限","家族割は3回線以上の場合のみ反映"], src:"softbank.jp/mobile/price_plan/comparison/"},
    {id:"ymobile", brand:"ワイモバイル", plan:"シンプル3", net:"ソフトバンク回線", color:"#ff0033", noStack:true,
     tiers:[[5,3278],[30,4378],[35,5478]], call:{short:880,long:1980,long60:880}, callL:{short:0,long:1100,long60:0},
     hikari:{type:"sb",amt:1650}, family:{2:1100,3:1100}, card:{normal:330,gold:770},
     points:["全国の店舗で相談できる","35GBプランは10分かけ放題つき","家族割は2回線目以降が対象","60歳以上はかけ放題が1,100円引き"], src:"ymobile.jp/plan/",
     aff:'<a href="https://px.a8.net/svt/ejp?a8mat=4BIK8I+2BCPGY+424K+BYDTU" rel="nofollow sponsored">【Yステーション】お見積り・ご相談はこちら</a><img border="0" width="1" height="1" src="https://www11.a8.net/0.gif?a8mat=4BIK8I+2BCPGY+424K+BYDTU" alt="">',
     affLead:"ワイモバイルの正規取扱店で相談・申し込み",
     affNote:"※ワイモバイル公式（ソフトバンク）ではなく、正規取扱店Yステーションの窓口です。見積もりや手続きをメール・電話で相談できます。条件は申し込み前に確認してください。"},
    {id:"linemo", brand:"LINEMO", plan:"LINEMOベストプラン", net:"ソフトバンク回線", color:"#06c755",
     tiers:[[3,990],[10,2090]], call:{short:550,long:1650},
     points:["LINEのトーク・通話はデータ消費ゼロ","12ヶ月以内の解約は解除料990円"], src:"linemo.jp/plan/"},
    {id:"linemo-v", brand:"LINEMO", plan:"LINEMOベストプランV", net:"ソフトバンク回線", color:"#06c755",
     tiers:[[30,2970]], call:{short:0,long:1100},
     points:["5分以内の国内通話が無料","LINEのトーク・通話はデータ消費ゼロ"], src:"linemo.jp/plan/"},
    {id:"rakuten", brand:"楽天モバイル", plan:"Rakuten最強プラン", net:"楽天回線", color:"#bf0000",
     tiers:[[3,1078],[20,2178],[9999,3278]], call:{short:0,long:0}, family:{2:110,3:110},
     points:["Rakuten Linkアプリで国内通話かけ放題","20GBを超えるとデータ無制限"], src:"network.mobile.rakuten.co.jp/fee/saikyo-plan/",
     affLead:"楽天モバイルの公式サイトで確認・申し込み",
     affBig:'<a href="https://px.a8.net/svt/ejp?a8mat=4BIK8I+25EDF6+5W58+5YJRM" rel="nofollow sponsored">データ無制限・国内通話無料・楽天ポイントでお得に使える【楽天モバイル】</a><img border="0" width="1" height="1" src="https://www14.a8.net/0.gif?a8mat=4BIK8I+25EDF6+5W58+5YJRM" alt="">',
     aff:'<a href="https://px.a8.net/svt/ejp?a8mat=4BIK8I+25EDF6+5W58+5YRHE" rel="nofollow sponsored">【楽天モバイル】</a><img border="0" width="1" height="1" src="https://www18.a8.net/0.gif?a8mat=4BIK8I+25EDF6+5W58+5YRHE" alt="">'},
    {id:"libmo", brand:"LIBMO", plan:"超なっとくプラン", net:"ドコモ回線", color:"#e60012",
     tiers:[[5,990],[10,1540],[20,1980],[40,2970],[60,3960]], call:{short:550,long:1430}, bind:true,
     points:["余ったデータは翌月に繰り越し","1年以内の解約は月額1ヶ月分の解除料"], src:"libmo.jp/plan/（2026年12月5日確認）",
     /* 2026-12-21から広告主（TOKAIコミュニケーションズ）がA8の広告を一時停止中・再開未定のため、広告を外している */
     affPausedLead:"LIBMOの公式サイトで確認・申し込み",
     affPaused:'<a href="https://px.a8.net/svt/ejp?a8mat=4BIJFU+B0IPO2+3UM0+5YRHE" rel="nofollow sponsored">格安SIMなら【ＬＩＢＭＯ】</a><img border="0" width="1" height="1" src="https://www16.a8.net/0.gif?a8mat=4BIJFU+B0IPO2+3UM0+5YRHE" alt="">'}
  ],
  /* 光回線セット割の申し込み先（提携済みの広告があるものだけ） */
  hikariAff: {
    sb: {lead:"セット割に必要な光回線：正規代理店のキャンペーン",
         html:'<a href="https://px.a8.net/svt/ejp?a8mat=4BIK8I+25ZT0Y+3NMM+614CY" rel="nofollow sponsored">【SoftBank光キャンペーン】新規・転用・事業者変更申込でキャッシュバック！</a><img border="0" width="1" height="1" src="https://www13.a8.net/0.gif?a8mat=4BIK8I+25ZT0Y+3NMM+614CY" alt="">'}
  },
  news: [
    {date:"2027年1月12日まで", text:"ワイモバイル、オンラインストアの事務手数料が0円（1月12日14時59分まで。機種変更は対象外で、ほかにも条件あり）"},
    {date:"2027年1月1日", text:"ワイモバイル、2026年6月1日までにシンプル3に加入した人の「シンプル3 特別割引」（月220円）が12月31日で終了。1月利用分から改定後の基本料（S 3,278円・M 4,378円・L 5,478円）に"},
    {date:"2026年12月11日", text:"au、ALL STARパック・DAZNパックなどサブスクがセットになった一部の料金プランの新規受付を12月23日で終了と発表（契約中の人はそのまま利用可）"},
    {date:"2026年12月", text:"SoftBank 光が「SoftBank 光＋」に名称変更。SoftBank 光・SoftBank Airの月額基本料金が330円値上げ（自動更新なしプラン等は12月利用分から）"},
    {date:"2026年12月1日", text:"SoftBank 光＋「2ねんメガ得割」開始。他社回線からの乗り換えや引っ越しで新しく申し込むと、月額基本料金を24カ月割引（終了日は未定）"},
    {date:"2026年12月1日", text:"ドコモ「ドコモ光／ahamo 光 10ギガ 1年まるっと割」開始。10ギガを初めて契約すると最大12か月目まで月額2,970円"},
    {date:"2026年12月1日", text:"au・UQ mobile「Netflixおトク割」開始。Netflix広告つきスタンダードが最大5カ月間追加料金なし（申込は2027年3月31日まで）"},
    {date:"2026年12月1日", text:"ドコモ「ドコモ mini2」提供開始。ahamoがリニューアル（40GB 3,135円〜）"}
  ]
};

/* 条件に合わせて1プランの月額を計算する */
window.calcPlan = function(p, q){
  // q: {gb, call:'none'|'short'|'long', family:1|2|3, hikari:'none'|'docomo'|'au'|'sb'|'any', card:'none'|'normal'|'gold', age60:bool}
  if(p.age60 && !q.age60) return null;
  const t = p.tiers.find(x => x[0] >= q.gb); if(!t) return null;
  let base = t[1]; const parts = []; const conds = [];
  const callTbl = (p.callL && t[0] === 35) ? p.callL : p.call;
  let callAdd = 0;
  if(q.call !== "none"){
    let v = callTbl[q.call];
    if(q.call === "long" && q.age60 && callTbl.long60 != null) v = callTbl.long60;
    if(v == null) return null;
    callAdd = v;
    if(v > 0) parts.push({label: q.call === "short" ? "かけ放題（短時間）" : "かけ放題", amt: v});
  }
  let disc = 0;
  let hik = 0, fam = 0;
  if(p.hikari && (q.hikari === "any" || q.hikari === p.hikari.type)) hik = p.hikari.amt;
  if(p.family && q.family >= 2) fam = p.family[q.family >= 3 ? 3 : 2] || 0;
  if(p.noStack){ if(hik >= fam) fam = 0; else hik = 0; }
  const HNAME = {docomo:"ドコモ光（またはhome 5G）", au:"auひかりなど（auスマートバリュー対象）", sb:"SoftBank 光・SoftBank Air"};
  if(hik){ disc += hik; parts.push({label:"光回線セット割", amt:-hik}); conds.push(HNAME[p.hikari.type] + "を契約" + (q.hikari === "any" ? "（光回線も乗り換え）" : "")); }
  if(fam){ disc += fam; parts.push({label:"家族割", amt:-fam}); conds.push("家族" + (q.family >= 3 ? "3人以上" : "2人") + "で契約"); }
  if(p.card && q.card !== "none"){
    const c = p.card[q.card] || 0;
    if(c){ disc += c; parts.push({label:"カード払い割", amt:-c}); conds.push(q.card === "gold" ? "指定のゴールドカードで支払い" : "指定のクレジットカードで支払い"); }
  }
  return {
    p, hik: hik ? p.hikari.type : null, gbLabel: t[0] >= 9999 ? "無制限" : t[0] + "GBまで",
    base: t[1], callAdd, disc, total: base + callAdd - disc, parts, conds
  };
};

/* 各社の公式ページのURL（確認元 src から作る） */
window.planUrl = function(p){
  const s = p.src.replace(/（.*$/, "");  /* 「（2026年12月5日確認）」などの注記はURLに入れない */
  const noWww = /^(ahamo\.com|network\.mobile\.rakuten\.co\.jp)/;
  return "https://" + (noWww.test(s) ? "" : "www.") + s;
};

/* 診断・シミュレーター結果の「次の一歩」ボタン。広告がないプランは公式サイトへの普通のリンク
 * noAff: 広告を出さないプランのid（例：Apple製品名があるページではワイモバイルのYステーション広告を出せない） */
window.planAction = function(r, noAff){
  const p = r.p, ad = p.aff && !(noAff || []).includes(p.id); let h = "";
  if(ad){
    h += '<p class="ctalead">' + p.affLead + '</p><p class="cta">' + (p.affBig || p.aff) + '</p>' + (p.affNote ? '<p class="sub">' + p.affNote + '</p>' : '');
  } else {
    h += '<p class="off"><a href="' + planUrl(p) + '" target="_blank" rel="noopener">' + p.brand + 'の公式サイトで確認する</a></p>';
  }
  const ha = r.hik && window.PLAN_DATA.hikariAff[r.hik];
  if(ha) h += '<p class="ctalead">' + ha.lead + '</p><p class="adline">' + ha.html + '</p><p class="sub">光回線セット割を受けるには、対象の光回線の契約が必要です。特典の内容と条件はリンク先で確認してください。</p>';
  return '<div class="act">' + h + '</div>';
};
