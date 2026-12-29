/* 閱讀賓果題庫（出題頁和學生頁共用）
   注意：題目的順序就是 QR code 裡的編號，已經印出去的卡片靠它對應。
   要加新題目請加在每一類的「最後面」之後的新類別，不要調換或刪除既有題目。 */
(function(){
/* ---------- 題庫：100 題 ---------- */
var TOPICS = ["顏色","朋友","家人","動物","食物","冬天","過年","恐龍","海洋","太空","昆蟲","植物","天氣","交通工具","運動","音樂","畫畫","數字","時間","身體","情緒","勇氣","夢想","旅行","臺灣","節慶","學校","職業","科學","發明","環保","森林","高山","河流","鳥類","貓或狗","魔法","冒險","偵探","機器人","歷史","世界各國","金錢","禮物","月亮","下雨","大樹","分享","幫助別人","睡覺"];
var LOOKS = ["讀一本\n封面有動物\n的書","讀一本\n封面是藍色\n的書","讀一本\n書名有數字\n的書","讀一本\n書名有顏色\n的書","讀一本書名\n只有兩個字\n的書","讀一本書名\n超過七個字\n的書","讀一本\n沒有文字的\n繪本","讀一本\n橋梁書","讀一本\n童詩集","讀一本\n得過獎的書","讀一本\n外國作家\n寫的書","讀一本\n臺灣作家\n寫的書","讀一本\n超過 100 頁\n的書","讀一套書的\n第一集","讀一本\n比你年紀\n還大的書","讀一本\n主角是動物\n的書","讀一本\n主角是小孩\n的書","讀一本\n真實人物\n的故事","讀一本\n百科或\n知識類的書","讀一本\n食譜或\n手作書"];
var WAYS = ["念一本書\n給家人聽","請大人\n念一本書\n給你聽","躲在被窩裡\n讀一本書","在戶外\n讀一本書","去圖書館\n借一本書\n來讀","讀一本\n朋友推薦\n的書","讀一本大人\n小時候\n讀過的書","和家人一起\n讀同一本書","一口氣\n讀完一本書","連續三天\n每天讀\n20 分鐘","讀一本\n英文繪本","重讀一本\n你最喜歡\n的書","讀一篇\n報紙或雜誌\n的文章","去書店\n挑一本書\n來讀","讀一本\n你平常\n不會選的書"];
var TASKS = ["讀完後\n畫出最喜歡\n的一頁","把一個故事\n說給別人聽","抄下書裡\n最喜歡的\n一句話","幫一本書\n重新設計\n封面","寫下三個\n新學到的\n語詞","寫一張卡片\n給書中角色","幫故事想一個\n新結局","用三句話\n介紹一本書","幫一本書\n打星星\n並說出理由","把一本書\n推薦給朋友","查一個書裡\n不懂的語詞","畫出書中的\n主角","照著書\n做一道菜或\n一個實驗","和家人聊聊\n書裡最好笑\n的地方","寫下一個\n想問作者\n的問題"];
var CATS = [
  {id:"topic", name:"主題書",   tag:"主題", items:TOPICS.map(function(t){return "讀一本有關\n「"+t+"」\n的書";})},
  {id:"look",  name:"書的樣子", tag:"樣子", items:LOOKS},
  {id:"way",   name:"閱讀方式", tag:"方式", items:WAYS},
  {id:"task",  name:"讀後任務", tag:"任務", items:TASKS}
];
var FREE_TEXT = "自由選書\n讀一本你\n最想讀的書";

var FLAT=[]; CATS.forEach(function(c){ c.items.forEach(function(t){ FLAT.push(t); }); });
var PLAY_URL="https://teacher-liujikan.github.io/reading-bingo/";
var API_URL="https://reading-bingo.tina12345920.workers.dev";

function b64e(str){ var b=new TextEncoder().encode(str), s=""; b.forEach(function(x){ s+=String.fromCharCode(x); }); return btoa(s).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,""); }
function b64d(str){ str=str.replace(/-/g,"+").replace(/_/g,"/"); var bin=atob(str), b=new Uint8Array(bin.length); for(var i=0;i<bin.length;i++) b[i]=bin.charCodeAt(i); return new TextDecoder().decode(b); }
/* 25 格 → 短代碼：每格兩碼（題庫編號），zz=自由格，zc=老師自己寫的字（附在後面），zx=太長放不下 */
function encode(cells){
  var idx={}; FLAT.forEach(function(t,i){ idx[t]=i; });
  var code="a", extra=[], budget=170;
  cells.forEach(function(t){
    if(t===FREE_TEXT) code+="zz";
    else if(idx[t]!==undefined) code+=("0"+idx[t].toString(36)).slice(-2);
    else { var e=b64e(String(t).slice(0,40)); if(e.length+1<=budget){ budget-=e.length+1; extra.push(e); code+="zc"; } else code+="zx"; }
  });
  return code+(extra.length?"."+extra.join("."):"");
}
function decode(code){
  try{
    if(!code||code[0]!=="a") return null;
    var parts=code.slice(1).split("."), body=parts[0], k=1, out=[];
    if(body.length!==50) return null;
    for(var i=0;i<25;i++){
      var c=body.substr(i*2,2);
      if(c==="zz") out.push({text:FREE_TEXT,free:true});
      else if(c==="zc") out.push({text:b64d(parts[k++]||"")||null});
      else if(c==="zx") out.push({text:null});
      else { var n=parseInt(c,36); out.push({text:FLAT[n]||null}); }
    }
    return out;
  }catch(e){ return null; }
}
window.BINGO_POOL={CATS:CATS, FLAT:FLAT, FREE:FREE_TEXT, PLAY_URL:PLAY_URL, API_URL:API_URL, encode:encode, decode:decode};
})();
