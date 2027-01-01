# -*- coding: utf-8 -*-
"""내 연봉 10억 만들기 — 정적 페이지 빌드 스크립트.
python3 build.py 실행 시 index.html 과 하위 폴더 index.html 을 전부 새로 씁니다.
(부분 수정 금지 원칙: 매번 파일 전체를 다시 생성)"""
import json, os, datetime

UPDATED = "2027-01-02"
SITE = "내 연봉 10억 만들기"

CSS = r"""
:root{
  --bg:#f6f4ef; --card:#ffffff; --ink:#1f2328; --muted:#6b7280; --line:#e6e2d8;
  --accent:#0f6e56; --accent-soft:#dff3ea; --gold:#b7791f; --gold-soft:#fbf1dc;
  --red:#b42318; --red-soft:#fde8e6; --blue:#1d4ed8; --blue-soft:#e3ebfd;
  --shadow:0 1px 2px rgba(0,0,0,.05),0 6px 20px rgba(0,0,0,.05);
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#121414; --card:#1c1f21; --ink:#ececec; --muted:#9aa3ad; --line:#2d3235;
    --accent:#4fd1a5; --accent-soft:#12312a; --gold:#e3b04b; --gold-soft:#3a2d12;
    --red:#ff7b6e; --red-soft:#3d1a17; --blue:#8fb0ff; --blue-soft:#1b2a4d;
    --shadow:0 1px 2px rgba(0,0,0,.4),0 6px 20px rgba(0,0,0,.35);
  }
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Noto Sans KR","Gowun Dodum",system-ui,-apple-system,sans-serif;line-height:1.6;font-size:16px}
.wrap{max-width:600px;margin:0 auto;padding:20px 16px 64px}
h1,h2,h3{font-family:"Gowun Dodum","Noto Sans KR",sans-serif;line-height:1.3;margin:0}
h1{font-size:26px;letter-spacing:-.01em}
h2{font-size:19px;margin:28px 0 12px;display:flex;align-items:baseline;gap:8px}
h2 small{font-size:13px;color:var(--muted);font-weight:400}
h3{font-size:16px;margin:0 0 6px}
p{margin:0 0 10px}
a{color:var(--accent);text-decoration:none}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;font-size:13px;color:var(--muted)}
.top a{color:var(--muted)}
.hero{background:linear-gradient(135deg,var(--accent) 0%,#134e3f 100%);color:#fff;border-radius:18px;padding:22px 20px;box-shadow:var(--shadow)}
.hero h1{color:#fff}
.hero .sub{opacity:.9;margin-top:6px;font-size:14px}
.hero .goal{display:flex;gap:10px;margin-top:14px;flex-wrap:wrap}
.hero .goal div{background:rgba(255,255,255,.14);border-radius:12px;padding:10px 12px;flex:1;min-width:130px}
.hero .goal b{display:block;font-size:20px;font-family:"Gowun Dodum",sans-serif}
.hero .goal span{font-size:12px;opacity:.9}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;box-shadow:var(--shadow);margin-bottom:12px}
.card.accent{border-color:var(--accent);background:var(--accent-soft)}
.card.gold{border-color:var(--gold);background:var(--gold-soft)}
.card.blue{border-color:var(--blue);background:var(--blue-soft)}
.sky{background:radial-gradient(ellipse at 50% 16%,#17323a 0%,#0e1a22 52%,#080d12 100%);border:1px solid var(--line);border-radius:16px;padding:8px 4px 4px;box-shadow:var(--shadow);margin-bottom:12px;overflow:hidden}
.sky svg{display:block;width:100%;height:auto}
.legend{display:flex;gap:10px;flex-wrap:wrap;font-size:12px;color:var(--muted);margin:-4px 0 14px 2px}
.legend span{display:inline-flex;align-items:center;gap:5px}
.legend i{width:9px;height:9px;border-radius:50%;display:inline-block}
@keyframes luPulse{0%,100%{opacity:.22;transform:scale(1)}50%{opacity:.5;transform:scale(1.16)}}
@keyframes luTwinkle{0%,100%{opacity:.2}50%{opacity:.85}}
@keyframes luDash{to{stroke-dashoffset:-56}}
@keyframes luBreathe{0%,100%{opacity:.55}50%{opacity:1}}
.lu-halo{transform-origin:180px 330px;animation:luPulse 4.6s ease-in-out infinite}
.lu-star{animation:luTwinkle 3.4s ease-in-out infinite}
.lu-flow{stroke-dasharray:5 9;animation:luDash 2.8s linear infinite}
.pg{display:flex;gap:11px;align-items:flex-start}
.pg .pgn{flex:0 0 auto;width:52px;text-align:center;background:var(--accent);color:#fff;border-radius:12px;padding:7px 4px;font-family:"Gowun Dodum",sans-serif;line-height:1.15}
.pg .pgn b{display:block;font-size:21px}
.pg .pgn span{font-size:10px;opacity:.88;letter-spacing:.02em}
.pg .pgn.q{background:var(--gold)}
.pg .pgb{min-width:0;flex:1}
.pg h3{margin-bottom:2px}
.say{background:var(--accent-soft);border-left:3px solid var(--accent);border-radius:8px;padding:10px 12px;margin:9px 0 0;font-size:14.5px;line-height:1.75}
.say:before{content:"말할 것";display:block;font-size:11px;letter-spacing:.08em;color:var(--accent);margin-bottom:4px;font-weight:700}
.emph{font-size:13px;background:var(--gold-soft);border-left:3px solid var(--gold);padding:8px 10px;border-radius:6px;margin-top:8px}
.emph b{color:var(--gold)}
.tm{font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums;white-space:nowrap}
.hd{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.qa{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:11px 13px;margin-bottom:8px;box-shadow:var(--shadow)}
.qa summary{cursor:pointer;font-size:14px;font-weight:500}
.qa .a{font-size:13.5px;color:var(--muted);margin-top:9px}
.qa .a b{color:var(--ink)}
.skiprow{display:grid;grid-template-columns:52px 1fr;gap:6px 11px;font-size:13px;align-items:baseline}
.skiprow dt{text-align:center;color:var(--muted);font-family:"Gowun Dodum",sans-serif}
.skiprow dd{margin:0;color:var(--muted)}
.fb{font-size:13px;color:var(--muted);border-left:2px solid var(--line);padding-left:10px;margin:0 0 9px;line-height:1.62}
.fb b{color:var(--ink);font-weight:500}
.ba2{margin:9px 0 0;font-size:13.5px;display:grid;gap:5px}
.ba2 .b,.ba2 .a{padding:8px 10px;border-radius:8px;line-height:1.62}
.ba2 .b{background:var(--red-soft)}
.ba2 .a{background:var(--accent-soft)}
.ba2 .b:before{content:"수정 전";display:block;font-size:10.5px;font-weight:700;color:var(--red);margin-bottom:3px;letter-spacing:.06em}
.ba2 .a:before{content:"수정 후";display:block;font-size:10.5px;font-weight:700;color:var(--accent);margin-bottom:3px;letter-spacing:.06em}
.en{font-family:Georgia,"Times New Roman",serif;font-style:italic;font-size:12.5px;color:var(--muted)}
.why2{font-size:13.5px;margin-top:9px;line-height:1.68}
.why2:before{content:"왜";display:inline-block;font-size:10.5px;font-weight:700;color:var(--gold);background:var(--gold-soft);border-radius:4px;padding:1px 6px;margin-right:6px;vertical-align:1px}
.ov{display:grid;grid-template-columns:70px 1fr;gap:7px 10px;font-size:13.5px}
.ov dt{color:var(--muted);font-family:"Gowun Dodum",sans-serif}
.ov dd{margin:0}
/* ===== 회의록 밝은 테마 ===== */
.mtg{--mA:#0ea5a4;--mB:#3b82f6;--mC:#f59e0b;--mD:#ec4899;--mE:#8b5cf6;
     --sPD:#eef4ff;--sMT:#e7fbf7;--sLK:#fff6e6;--sNT:#fdf0f7}
@media (prefers-color-scheme: dark){
  .mtg{--sPD:#162238;--sMT:#0e2b2a;--sLK:#2e2410;--sNT:#2b1724}
}
.mtg .hero{background:linear-gradient(130deg,#12b2a6 0%,#3b82f6 58%,#8b5cf6 100%)}
.mtg h2{position:relative;padding-left:14px}
.mtg h2:before{content:"";position:absolute;left:0;top:.26em;bottom:.16em;width:5px;border-radius:3px;
  background:linear-gradient(180deg,var(--mA),var(--mB))}
.mtg .card{box-shadow:0 2px 4px rgba(0,0,0,.04),0 10px 28px rgba(0,0,0,.07)}
.mtg table th{background:linear-gradient(180deg,var(--sMT),transparent)}

/* 담당자 카드 */
.who{border:1px solid var(--line);border-radius:18px;overflow:hidden;margin-bottom:12px;background:var(--card);
  box-shadow:0 2px 4px rgba(0,0,0,.04),0 10px 28px rgba(0,0,0,.07)}
.who>.hd2{color:#fff;padding:12px 16px;display:flex;justify-content:space-between;align-items:center;gap:10px}
.who>.hd2 b{font-family:"Gowun Dodum",sans-serif;font-size:17px}
.who>.hd2 span{font-size:12px;opacity:.92;background:rgba(255,255,255,.2);border-radius:999px;padding:3px 10px;white-space:nowrap}
.who.pd>.hd2{background:linear-gradient(100deg,#3b82f6,#6366f1)}
.who.mint>.hd2{background:linear-gradient(100deg,#0ea5a4,#14b8a6)}
.who.luke>.hd2{background:linear-gradient(100deg,#f59e0b,#f97316)}
.who.pd{background:var(--sPD)} .who.mint{background:var(--sMT)} .who.luke{background:var(--sLK)}
.who .bd{padding:13px 15px}
.who .bd .list li{border-bottom-color:rgba(128,128,128,.18)}

/* 실시간 D-day */
.dday{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;border-radius:999px;
  padding:3px 10px;font-variant-numeric:tabular-nums;white-space:nowrap;background:var(--accent-soft);color:var(--accent)}
.dday .cd{font-weight:500;opacity:.85}
.dday.soon{background:var(--gold-soft);color:var(--gold)}
.dday.urgent{background:var(--red-soft);color:var(--red)}
.dday.past{background:var(--line);color:var(--muted)}
.who .dday{background:rgba(255,255,255,.22);color:#fff}
.who .dday.past{background:rgba(0,0,0,.18);color:rgba(255,255,255,.75)}
.ddrow{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;
  padding:10px 0;border-bottom:1px solid var(--line)}
.ddrow:last-child{border-bottom:0}
.ddrow .lab{min-width:0;flex:1}
.ddrow .lab b{display:block;font-size:14.5px}
.ddrow .lab span{font-size:12.5px;color:var(--muted)}

/* 회의록 메뉴 */
.mnav{display:flex;gap:7px;flex-wrap:wrap;margin:0 0 14px}
.mnav a{font-size:13px;padding:7px 13px;border-radius:999px;border:1px solid var(--line);
  background:var(--card);color:var(--ink);box-shadow:var(--shadow)}
.mnav a.on{background:linear-gradient(100deg,var(--mA,#0ea5a4),var(--mB,#3b82f6));border-color:transparent;color:#fff;font-weight:700}

/* 인포그래픽 */
.ig{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 12px 10px;
  margin-bottom:12px;box-shadow:var(--shadow)}
.ig svg{display:block;width:100%;height:auto}
.ig .cap{font-size:12px;color:var(--muted);margin:8px 2px 0;line-height:1.55}

.lu-spoke{stroke-dasharray:3 7;animation:luDash 5.2s linear infinite}
.lu-pflow{animation:luDash 9s linear infinite}
.lu-node{animation:luBreathe 3.8s ease-in-out infinite}
.lu-lab{paint-order:stroke;stroke:#0a1016;stroke-width:3px;stroke-linejoin:round}
.uni-hit{cursor:pointer}
.uni-reg{transition:opacity .25s}
.uni-nd.sel text{fill:#fff;font-weight:700}
.uni-nd.sel circle{stroke:#fff}
#uniPanel .tag{margin-right:6px}
.uniBar{display:flex;gap:6px;flex-wrap:wrap;margin:-4px 0 10px}
.uniBar button{font:inherit;font-size:13px;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer;box-shadow:var(--shadow)}
.uniBar button.on{background:var(--accent);border-color:var(--accent);color:#fff;font-weight:700}
body.uni-wide .wrap{max-width:1240px}
body.uni-wide .uni-split{display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:18px;align-items:start}
body.uni-wide .uni-right{position:sticky;top:16px;max-height:calc(100vh - 32px);overflow:auto}
body.uni-wide #uniPanel{margin-bottom:0}
body.uni-wide .uniPossGrid{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}
@media (max-width:920px){body.uni-wide .wrap{max-width:600px}body.uni-wide .uni-split{display:block}body.uni-wide .uni-right{position:static;max-height:none}body.uni-wide .uniPossGrid{display:block}}
body.uni-full{overflow:hidden}
#uniStage.full{position:fixed;inset:0;z-index:9998;background:#070c11;display:block;margin:0}
#uniStage.full .uni-left{position:absolute;inset:0}
#uniStage.full .sky{position:absolute;inset:0;border:0;border-radius:0;margin:0;padding:0;box-shadow:none}
#uniStage.full .sky svg{width:100%;height:100%}
#uniStage.full .uniBar{position:absolute;top:10px;left:10px;right:10px;z-index:3;margin:0}
#uniStage.full .legend{position:absolute;left:12px;z-index:3;margin:0;background:rgba(8,14,20,.74);padding:6px 10px;border-radius:12px;color:#c7d3dc;max-width:min(620px,72vw)}
#uniStage.full #uniLeg{bottom:80px}
#uniStage.full .uniLeg2{bottom:10px}
#uniStage.full .legend a{color:#dfe9f0}
#uniStage.full .uni-right{position:absolute;top:58px;right:12px;width:380px;max-height:calc(100% - 76px);overflow:auto;z-index:4}
@media (max-width:760px){
 #uniStage.full .uni-right{left:8px;right:8px;width:auto;top:auto;bottom:0;max-height:60%}
 #uniStage.full .legend{display:none}
 #uniStage.full .uniBar{gap:5px}
 #uniStage.full .uniBar button{font-size:12px;padding:6px 10px}
}
.uniForm{position:fixed;inset:0;z-index:10000;background:rgba(4,8,12,.74);display:none;align-items:center;justify-content:center;padding:16px}
.uniForm.on{display:flex}
.uniForm .box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;max-width:470px;width:100%;max-height:88vh;overflow:auto;box-shadow:var(--shadow)}
.uniForm label{display:block;font-size:13px;color:var(--muted);margin:12px 0 4px}
.uniForm input,.uniForm select,.uniForm textarea{width:100%;font:inherit;font-size:15px;padding:10px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink)}
.uniForm textarea{min-height:88px;resize:vertical}
.uniForm .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.uniForm .row button{flex:1;min-width:120px;font:inherit;font-size:14px;padding:10px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.uniForm .row button.on{background:var(--accent);border-color:var(--accent);color:#fff;font-weight:700}
@media (prefers-reduced-motion: reduce){.lu-halo,.lu-star,.lu-flow,.lu-spoke,.lu-node,.lu-pflow{animation:none}}
.card.red{border-color:var(--red);background:var(--red-soft)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media (max-width:420px){.grid{grid-template-columns:1fr}}
.nav a{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;color:var(--ink);box-shadow:var(--shadow)}
.nav a b{display:block;font-family:"Gowun Dodum",sans-serif;font-size:16px;margin-bottom:2px}
.nav a span{font-size:13px;color:var(--muted)}
.tag{display:inline-block;font-size:11px;padding:2px 8px;border-radius:999px;background:var(--line);color:var(--ink);margin-right:4px;vertical-align:middle;white-space:nowrap}
.tag.p0{background:var(--red-soft);color:var(--red)}
.tag.p1{background:var(--gold-soft);color:var(--gold)}
.tag.p2{background:var(--blue-soft);color:var(--blue)}
.tag.p3{background:var(--line);color:var(--muted)}
.tag.cash{background:var(--accent-soft);color:var(--accent)}
.tag.done{background:var(--accent-soft);color:var(--accent)}
ul.list{list-style:none;padding:0;margin:0}
ul.list li{padding:10px 0;border-top:1px solid var(--line)}
ul.list li:first-child{border-top:0;padding-top:0}
ul.list li .t{font-weight:600}
ul.list li .m{font-size:13px;color:var(--muted);margin-top:2px}
.kv{display:grid;grid-template-columns:96px 1fr;gap:6px 10px;font-size:14px}
.kv dt{color:var(--muted)}
.kv dd{margin:0}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--muted);font-weight:500;font-size:12px}
td.num{text-align:right;white-space:nowrap;font-family:"Gowun Dodum",sans-serif;color:var(--accent);font-weight:700}
.wrapx{overflow-x:auto}
.note{font-size:13px;color:var(--muted);margin-top:8px}
.warn{font-size:13px;background:var(--gold-soft);color:var(--ink);border-left:3px solid var(--gold);padding:8px 10px;border-radius:6px;margin-top:8px}
.tl{position:relative;padding-left:18px;margin:0}
.tl:before{content:"";position:absolute;left:5px;top:6px;bottom:6px;width:2px;background:var(--line)}
.tl li{list-style:none;position:relative;padding:0 0 14px 0}
.tl li:before{content:"";position:absolute;left:-17px;top:7px;width:8px;height:8px;border-radius:50%;background:var(--accent);border:2px solid var(--card)}
.tl li.big:before{background:var(--gold)}
.tl .d{font-size:12px;color:var(--muted)}
.tl .t{font-weight:600}
.steps{display:flex;gap:6px;align-items:stretch;margin:8px 0}
.steps div{flex:1;background:var(--accent-soft);border-radius:10px;padding:8px;font-size:12px;text-align:center}
.steps div b{display:block;font-size:14px;font-family:"Gowun Dodum",sans-serif}
.bar{height:8px;background:var(--line);border-radius:4px;overflow:hidden;margin:6px 0}
.bar i{display:block;height:100%;background:var(--accent)}
:root{--f1:#6fbb9f;--f2:#3d9273;--f3:#1a6d54;--f4:#054d39}
@media (prefers-color-scheme: dark){:root{--f1:#35775f;--f2:#43997d;--f3:#4cbc95;--f4:#62dcb0}}
.fig{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 12px;box-shadow:var(--shadow);margin-bottom:12px}
.fig svg{display:block;width:100%;height:auto}
.fig figcaption{font-size:12.5px;color:var(--muted);margin-top:8px;padding:0 4px}
.now{display:grid;grid-template-columns:76px 1fr;gap:8px 10px;font-size:14px;align-items:start}
.now dt{font-size:11.5px;font-weight:700;letter-spacing:.02em;text-align:center;border-radius:999px;padding:3px 0}
.now dd{margin:0}
.now .ok{background:var(--accent-soft);color:var(--accent)}
.now .go{background:var(--blue-soft);color:var(--blue)}
.now .zero{background:var(--red-soft);color:var(--red)}
.now .q{background:var(--gold-soft);color:var(--gold)}
.ms{border-left:3px solid var(--line);padding:2px 0 2px 14px;margin:0 0 16px}
.ms.on{border-left-color:var(--accent)}
.ms h3{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.ms h3 .when{font-size:12px;color:var(--muted);font-weight:400}
.ms ul{list-style:none;padding:0;margin:8px 0 0}
.ms li{font-size:14px;padding:4px 0 4px 22px;position:relative}
.ms li:before{content:"";position:absolute;left:0;top:9px;width:12px;height:12px;border:1.5px solid var(--line);border-radius:3px}
.ms .one{margin-top:10px;font-size:13.5px;background:var(--accent-soft);border-radius:8px;padding:8px 10px}
.ms .one b{color:var(--accent)}
ul.list li.chk{display:grid;grid-template-columns:24px 1fr;gap:8px;align-items:start}
ul.list li.chk input{width:20px;height:20px;margin:3px 0 0;accent-color:var(--accent)}
ul.list li.done .t{text-decoration:line-through;color:var(--muted)}
ul.list li.done{opacity:.55}
.nlink{font-size:12px;margin-left:6px;color:var(--blue)}
.btnrow{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.btn{font:inherit;font-size:13px;padding:8px 12px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.btn.pri{background:var(--accent);color:#fff;border-color:var(--accent)}
details.donebox{margin-top:10px}
details.donebox summary{cursor:pointer;font-size:13px;color:var(--muted)}
.foot{margin-top:28px;font-size:12px;color:var(--muted);text-align:center}
.src{font-size:12px;color:var(--muted)}
.src ul{padding-left:16px;margin:6px 0}
.today{font-family:"Gowun Dodum",sans-serif;font-size:14px;color:var(--muted)}
.empty{font-size:14px;color:var(--muted)}
.slots{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.slots div{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px 6px;font-size:12px;text-align:center}
.slots div b{display:block;font-family:"Gowun Dodum",sans-serif;font-size:13px;color:var(--accent)}
.week{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;font-size:11px;text-align:center}
.week div{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:6px 2px}
.week div b{display:block;font-size:13px;font-family:"Gowun Dodum",sans-serif}
.week div.on{border-color:var(--accent);background:var(--accent-soft)}
"""

HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{title} — {site}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<div class="wrap">
<div class="top"><a href="{root}">← {site}</a><span>갱신 {updated}</span></div>
<script>window.LUKE_ROOT="{root}";</script>
"""

FOOT = """
<div class="card donebox-wrap"><details class="donebox"><summary>완료</summary><ul class="list donelist" style="margin-top:8px"></ul></details>
<div class="btnrow"><button class="btn pri" onclick="luke1bCopy()">완료 목록 복사 → 클로드에 붙여넣기</button><button class="btn" onclick="luke1bClear()">체크 초기화</button></div>
<div class="note">체크는 이 기기에만 저장됩니다. 클로드에게 알리려면 '복사' 눌러 채팅에 붙여넣으면 노션 완료 처리 + 페이지 갱신이 됩니다. 노션 ↗ 링크가 있는 항목은 노션에서 직접 완료로 바꿔도 다음 갱신 때 반영됩니다.</div></div>
<div class="foot">{site} · 갱신 {updated} · <a href="{root}sources/">출처·갱신 방법</a></div>
</div>

<script>
(function(){
  const KEY='luke1b-done';
  const load=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}};
  const save=o=>{try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}};
  const state=load();
  const slug=t=>t.replace(/\\s+/g,' ').trim().slice(0,60);
  function wire(li){
    if(li.dataset.wired) return; li.dataset.wired='1';
    const t=li.querySelector('.t'); if(!t) return;
    const id=li.dataset.g||li.dataset.id||slug(t.textContent);
    li.dataset.id=id; li.classList.add('chk');
    const cb=document.createElement('input'); cb.type='checkbox'; cb.checked=!!state[id];
    const body=document.createElement('div'); while(li.firstChild) body.appendChild(li.firstChild);
    if(li.dataset.g){const g=document.createElement('a');g.href=(window.LUKE_ROOT||'./')+'guides/'+li.dataset.g+'/';g.className='nlink';g.textContent='설명서 →';body.querySelector('.t').appendChild(g);}
    if(li.dataset.n){const a=document.createElement('a');a.href=li.dataset.n;a.target='_blank';a.className='nlink';a.textContent='노션 ↗';body.querySelector('.t').appendChild(a);}
    li.appendChild(cb); li.appendChild(body);
    const apply=()=>{li.classList.toggle('done',cb.checked)};
    apply();
    cb.addEventListener('change',()=>{ li.dataset.wired='1'; if(cb.checked) state[id]={t:t.textContent.replace('노션 ↗','').replace('설명서 →','').trim(),at:new Date().toISOString().slice(0,10)}; else delete state[id]; save(state); apply(); render(); });
  }
  function render(){
    document.querySelectorAll('ul.list.tasks li, ul.list li[data-g], ul.list li[data-n]').forEach(wire);
    document.querySelectorAll('.donebox').forEach(box=>{
      if(!box.querySelector('.donelist')) return;
      const items=Object.values(state).sort((a,b)=>a.at<b.at?1:-1);
      box.querySelector('summary').textContent='내가 체크한 완료 '+items.length+'건 (이 기기에 저장)';
      box.querySelector('.donelist').innerHTML=items.length?items.map(i=>'<li><span class="tag done">'+i.at.slice(5).replace('-','/')+'</span>'+i.t+'</li>').join(''):'<li class="empty">아직 없음</li>';
    });
  }
  window.luke1bCopy=function(){
    const items=Object.values(state).sort((a,b)=>a.at<b.at?-1:1);
    const txt=items.length?('아래 항목 완료 처리했어. 노션 액션보드 상태 완료로 바꾸고 10억 페이지 갱신해줘.\\n'+items.map(i=>'- ['+i.at+'] '+i.t).join('\\n')):'완료 체크한 항목이 없습니다.';
    (navigator.clipboard?navigator.clipboard.writeText(txt):Promise.reject()).then(()=>alert('복사됨. 클로드 채팅에 붙여넣으세요.')).catch(()=>prompt('복사해서 클로드에 붙여넣기',txt));
  };
  window.luke1bClear=function(){ if(confirm('체크 기록을 모두 지울까요? (노션은 안 바뀜)')){for(const k in state)delete state[k];save(state);render();} };
  document.addEventListener('DOMContentLoaded',render); if(document.readyState!=='loading') render();
})();
</script>

<script>
(function(){
  function kd(ms){return new Date(ms).toLocaleDateString('en-CA',{timeZone:'Asia/Seoul'});}
  function pad(n){return n<10?'0'+n:''+n;}
  function tick(){
    var now=Date.now();
    var els=document.querySelectorAll('[data-due]');
    for(var i=0;i<els.length;i++){
      var el=els[i], due=Date.parse(el.getAttribute('data-due'));
      if(isNaN(due)) continue;
      var dn=Math.round((Date.parse(kd(due)+'T00:00:00+09:00')-Date.parse(kd(now)+'T00:00:00+09:00'))/86400000);
      var diff=due-now, a=Math.abs(diff);
      var d=Math.floor(a/86400000), h=Math.floor(a%86400000/3600000), m=Math.floor(a%3600000/60000), sc=Math.floor(a%60000/1000);
      el.classList.remove('soon','urgent','past');
      var cd=(d?d+'일 ':'')+pad(h)+':'+pad(m)+':'+pad(sc);
      if(diff<0){ el.classList.add('past');
        el.innerHTML='<span>D+'+Math.abs(dn)+'</span><span class="cd">'+cd+' 지남</span>'; }
      else{
        if(dn<=0) el.classList.add('urgent'); else if(dn<=2) el.classList.add('soon');
        el.innerHTML='<span>'+(dn===0?'D-DAY':'D-'+dn)+'</span><span class="cd">'+cd+' 남음</span>'; }
    }
  }
  tick(); setInterval(tick,1000);
  document.addEventListener('DOMContentLoaded',tick);
})();
</script>
</body>
</html>
"""

# ---------------------------------------------------------------- 데이터
# 일정 데이터: 허브의 "오늘의 추천 일정"과 일정 페이지가 같이 씀
# 출처: 노션 '루크 액션보드'에서 상태가 시작 전/진행 중이고 기한이 있는 항목(완료 제외, '사업 외 개인' 목표 제외)
#       + 노션에 없는 회의 기한(물류·지영 등) + 플라우드 Action Item으로 새로 만든 항목.
# d=기한, t=할 일, who=담당, p=우선순위, n=노션 url, g=설명서 slug,
# cash=노션 목표가 '9월 현금 1000만' 또는 '월 3000~5000만 구조'
# 기한순 → P순 → 현금순 정렬. 수강생 이름은 기존에 페이지에 있던 분 외에는 가림.
EVENTS = [
  {"d":"2026-09-30","t":"물류 업데이트/운영 책임자 지정 + 현안 이슈 보드 시작 [설명서]","who":"뿌요·루크","p":"P0","g":"logistics-stabilize","cash":False},
  {"d":"2026-09-30","t":"잔디 이슈 채널 운영 규칙(이슈 템플릿·상태 태그)","who":"루크","p":"P1","cash":False},
  {"d":"2026-10-01","t":"물류 삭제/무효화 임시 규칙 + 핸드오버 체크리스트","who":"루크·뿌요","p":"P1","cash":False},
  {"d":"2026-10-01","t":"지영 인스타 주간 운영 캘린더 시작","who":"지영","p":"P1","cash":False},
  {"d":"2026-10-02","t":"물류·전산 전체 프로세스 맵 + 병목 표시","who":"뿌요","p":"P1","cash":False},
  {"d":"2026-10-03","t":"물류 중복·충돌 기능 정리 우선순위","who":"루크","p":"P2","cash":False},
  {"d":"2026-10-04","t":"물류 표준 운영 가이드 배포 / 피크일(월·화) 택배 우선 운영안","who":"루크·뿌요","p":"P1","cash":False},
  {"d":"2026-10-06","t":"물류 CS 포인트 분석 + 사전 안내 스크립트 정비","who":"루크","p":"P2","cash":False},
  {"d":"2026-10-07","t":"물류 권한 재설계 + 감사 로그","who":"루크","p":"P2","cash":False},
  {"d":"2026-10-07","t":"지영 예약·매출 간단 대시보드 완료 목표","who":"지영","p":"P2","cash":False},
  {"d":"2026-10-08","t":"지영 미팅 — 정부지원사업 후보 3개 + 사업계획서 초안 리뷰","who":"루크·지영","p":"P1","cash":False},
  {"d":"2026-10-08","t":"사진 기반 입고/검수 자동화 플로우 설계","who":"루크","p":"P2","cash":False},
  {"d":"2026-10-10","t":"물류 선반 추가·라벨링·박스 재배치","who":"뿌요","p":"P2","cash":False},
  {"d":"2026-10-15","t":"지영 내년 조달(최소 1억) 월별 마일스톤 확정","who":"루크·지영","p":"P1","cash":False},
  {"d":"2026-10-15","t":"미입고 자동 알림·반품 트리거 프로토타입","who":"루크","p":"P2","cash":False},
  {"d":"2026-11-09","t":"수강생 → 활성 셀러 전환율 실측 — 3PL 이용 수강생 수와 월 매출이 꾸준한 사람 수 (300억 가능 여부를 가르는 지표)","who":"루크","p":"P0","n":"https://app.notion.com/p/40e0cf8fea04815e9d9efd7107fd5765","cash":False},
  {"d":"2026-11-23","t":"화~목 통화 12칸 캘린더 블록 + 유튜브 라이브 예약·송출 테스트 + 보상 발송(북클럽 편집본+전자책, 제목 미정) — 단톡방 메시지 4통·통화 순서는 live-d1/","who":"루크","p":"P0","n":"https://app.notion.com/p/4200cf8fea0481c4aba4f7f73b1c368f","cash":True},
  {"d":"2026-11-23","t":"원크루 소개(/about) 재구성 + 가격 페이지(/about/price) 분리 — 인포그래픽 6개 (진행 중 · 11/22 [결정] 정가→수강생 할인가, 이번 딱 2명, 재모집 계획 없음 · 확인: 3억 사례 파트너 여부)","who":"루크","p":"P0","n":"https://app.notion.com/p/4200cf8fea04811bb75ac7169dccd0fe","cash":True},
  {"d":"2026-11-23","t":"물류 운영 방식(전담 운영 vs 수익 배분) 비용 산정 기준 정리 — 공간·시스템 사용료·관리비, 이용자 수/입출고 건수 기준 단가 · 현재 물량(주 약 200건)·인력 기준 비용 + 물량 증가 시 인원 · 입고·출고·CS 담당 인원·근무 시간 → 주말 정리본 공유, 2주 안(12/2) 기준 검토 (플라우드 11/18 메이븐 회의, 기한 추정)","who":"루크","p":"P0","n":"https://app.notion.com/p/41c0cf8fea0481cca041d9da1bd8c7d9","cash":False},
  {"d":"2026-11-24","t":"월 라이브 전환 추정 대조 — 11/23 15:00·11/24 09:00 온도표 숫자로 깔때기(신청 40~75·접속 20~40·문의 5~10·결제 0~2, 추정값) 갱신 · 통화 기준: 월 순수익 300만 이상에게만 값 안내","who":"루크","p":"P0","n":"https://app.notion.com/p/4200cf8fea0481419737df25d754c86b","cash":True},
  {"d":"2026-11-28","t":"강○○ 대표님 통화 → 일십백천 1차 세션 날짜 확정 — 통화 전 가격·구성 한 줄 확정 · 메이븐님과 소개 수익 배분 합의 · 법인 계좌로 결제 · 원크루는 앵커로만(3,500만에 열지 않음) · 통화 후 30분 안에 요약 카톡 (11/28 13:00 · 기대: 신청 의사 + 12/5(토) 1차 세션 확정, 1주 내 결제 — 11/29 06:41 기준 노션 시작 전, 통화 결과 기록 없음)","who":"루크","p":"P0","n":"https://app.notion.com/p/4260cf8fea0481f28a10cecb48689955","cash":False},
  {"d":"2026-11-29","t":"인베이더 정산 1차 확인 — 카톡 감사 메시지(정산 금액·날짜 명시) + 네이버 커머스 1년 플레이북 전자책(PDF) 발송 → 미정산액·지급일(12/10 이전) 서면 회신 확보 (11/23 의장님께 감사 인사+전자책은 발송 완료 · 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/4200cf8fea04812d8070dce13e7dce18","cash":True},
  {"d":"2026-11-29","t":"정복녀 대표님 무료특강 기획 — 컨셉·날짜·가격·혜택 확정(11/29, 진행 중): [결정] 컨셉 A '엄마의 비밀 ○○ 창고' 흐름으로(이름은 흐름 보며 확정) · 전체 흐름 v1 12파트 58장 약 130분 발행 → 루크 흐름 피드백 → 이름 확정 · 특강 날짜·정규 강의 가격·커리큘럼 4회 주제 받기 · 수강생 사례 추가 확보 → 12월 초 무료특강으로 정규 강의(4회) 수강생 모집","who":"루크","p":"P0","n":"https://app.notion.com/p/4240cf8fea0481899a31d3141f881fec","cash":True},
  {"d":"2026-11-30","t":"[결정 필요] 수익을 힐링디어스 법인으로 모으는 전환 계획 — 어느 수익줄(강의·컨설팅·3PL·툴박스)부터 법인 매출로 잡을지, 언제부터 (세무사와 같이)","who":"루크","p":"P0","n":"https://app.notion.com/p/4110cf8fea0481bc9957e923998c0439","cash":True},
  {"d":"2026-11-30","t":"[결정 필요] 물류 수익에 루크·법인 몫이 없는 구조 — 엑시트 핵심 자산(3PL)의 매출이 법인 밖으로 나가는 문제, 배분 전에 법인 매출 경로 먼저","who":"루크","p":"P0","n":"https://app.notion.com/p/4110cf8fea048163b8eef50d67cae2fc","cash":True},
  {"d":"2026-11-30","t":"셀러 멤버십 파일럿 설계 확정 — 9월 '멤버십+공급형' 기획서 v0.1 기반, 12월 창립 멤버 50명(대기방 10개 · 월 2.9만 · 주간 공급 상품 10개 + 프로그램 + 3PL 옵션 · 노코드) · 위너/슬롯 규칙·반사입 원칙·KPI(3개월 유지율 70%)","who":"루크","p":"P0","n":"https://app.notion.com/p/4110cf8fea048130812ed113351546f8","cash":True},
  {"d":"2026-11-30","t":"메이븐·디노와 주주간계약 체결 — 베스팅 4년+1년 클리프(루크 포함 전원)·드래그얼롱·우선매수권, 변호사 작성","who":"루크","p":"P0","n":"https://app.notion.com/p/40e0cf8fea0481899418d7cdb999df48","cash":False},
  {"d":"2026-11-30","t":"12/7 고부가가치 특강 — 원크루 사이트에 특강 소개·신청 페이지 오픈 + 단톡방 카톡 발송 (11/30 P0 진행 중 · 11/30 23시 /live/1207을 워크숍·컨퍼런스 형식으로 개편 중, 남은 것: 휴대폰 비로그인 테스트·개인정보 목적 문구·단톡방 카톡) · 기대: 신청 120명, 월매출 응답 60명","who":"루크","p":"P0","n":"https://app.notion.com/p/4280cf8fea048122ba8ecbaafe99ad92","cash":False},
  {"d":"2026-11-30","t":"메이크업헬퍼 12주 테스트 9주차 판정 (11월 말)","who":"루크·최은봉","p":"P1","cash":True},
  {"d":"2026-12-02","t":"12/7 특강 개인 초대 — 온도표 연락 순서표 12명에게 개인 초대(12/1~12/2, 판매 권유 없이 초대만) · 대상: 순서표 2·3·4·6·7·8번 + 비용 화면 30초 이상 6명, 1번은 루크 판단·5번은 공지로 · 뷰셀 기수는 메이븐님과 먼저 조율 · 기대: 12명 중 8명 이상 신청","who":"루크","p":"P0","n":"https://app.notion.com/p/4280cf8fea048154a052f69fae088884","cash":False},
  {"d":"2026-12-03","t":"힐링디어스 사업자등록 주소 정정(본점이전 반영) — 11/24 홈택스 정정신고 접수 완료 → 1~3일 내 처리결과 확인 → 새 사업자등록증 PDF → 전 사무실 임차인·새 사무실·세무사 전달 → 은행·통신판매업·판매채널 주소 변경 (진행 중 · 기한 11/29 → 12/3)","who":"루크","p":"P0","n":"https://app.notion.com/p/4220cf8fea048171be43e76a428b4504","cash":False},
  {"d":"2026-12-03","t":"원크루 사이트에 '3파이프라인 개론' 단독 자료 + 완독 후 해금 자료 4종 오픈 — 새로 쓰지 않고 기존 전자책·다시보기·수익화전략 글 재사용 · 기존 '무료 자료 6종 매일 발송' 항목 대체(그 항목은 보류) · 사이트 작업은 12/3까지, 이후 강의안 집중 · 기대: 개론 완독자·해금 자료 열람 주제로 12/8 상담 순서 결정 (12/2 채팅 '특강 사전 자료 설계' · 12/2 직접 보고로 개론→해금 자료 4개 완성, 노션은 시작 전 — 완료 처리 대상)","who":"루크","p":"P0","n":"https://app.notion.com/p/42a0cf8fea0481d08af9c666f087a734","cash":False},
  {"d":"2026-12-04","t":"11/23 특강 공개용 롱폼(3파이프라인 개론, 약 30분) 편집·유튜브 업로드 + 해금용 클립 3개 — 공개 전 단톡방 비밀번호·특정 업체 실명·광고 업체 이야기·투자 조언·수강생 실명·채팅 구간 삭제 · 매각 사례 숫자는 출처 확인 후 자막 · 기대: 매출 있는 새 사람을 12/7 워크숍 신청으로 유입 (12/2 채팅 '특강 영상 편집 기획')","who":"루크","p":"P0","n":"https://app.notion.com/p/42a0cf8fea04813c8b88c1715dc50239","cash":False},
  {"d":"2026-12-04","t":"인베이더 법인 등기부등본 발급해 현재 대표이사 확인 — 내용증명 수신인·가압류 대상 특정","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea048144bbe8ea7af57b08db","cash":False},
  {"d":"2026-12-04","t":"인베이더 내용증명(메이브님 몫) 자료 받아 완성·발송 — 12/4 공문형 최종본 완료(A4 2쪽), 3기 잔액 즉시 / 4기 12/10·내역 12/8 청구 → 날인 후 우체국 창구 발송(각 3부·배달증명) · 진행 중","who":"메이브님","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481b18ef4ee9e9c74dc7b","cash":False},
  {"d":"2026-12-04","t":"루크 몫 인베이더 미정산금 유무 확인 → 있으면 루크 명의 내용증명 별도 발송 (계약 명의별로 청구권 분리)","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481cf8c18c9ffb0746b39","cash":False},
  {"d":"2026-12-05","t":"공방에 '(전)수강생' 등급 만들고 옛 수강생 약 100명에게 11/23 특강 1편 영상·12/7 워크숍 초대 링크 발송 — 12/4 결정: 첫 화면 단추 3개(시즌2 강의 신청(할인가) / 12/7 워크숍 / 무료 1:1 상담) · 확정 필요: 이용 기간·환불 규정·할인 마감일, 결제는 법인 계좌 · 등급·화면 배포는 12/4 완료(노션 툴박스)","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481e0b636e554eafdcb98","cash":False},
  {"d":"2026-12-06","t":"지영 원장 결정 받기 — 헤어 비율(45~55%)·얼리 수당·수습 100%·매출 정의·추천 보상·설 이후 입사 허용 → 공고 빈칸 없이 확정해 재게시","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea04818e90dcdf44f3522bf4","cash":True},
  {"d":"2026-12-06","t":"오픈멤버 공고 수정본으로 재게시 — 미용커플·수노아저씨 카페·핸드SOS·서경대/성북 뷰티창업센터·인스타 DM(채널별 지원 코드) · 1차 마감 12/20, 면접 12/9부터 · 기대: 파트별 후보 2명 이상","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481a3819bf94bcbb9c70c","cash":True},
  {"d":"2026-12-06","t":"매니저 지원자 1명 면접 — 예약·톡톡·정산·회원권 판매 체크리스트 · 1/4 입사 가능한 매니저 확정 또는 당근알바 재모집","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481cc99a9c2197721e4b3","cash":True},
  {"d":"2026-12-06","t":"12/7 특강 강의안·가치 스택·상담 QR 완성 → 리허설 후 12/6 밤 진행 여부 점검(기준: 강의업체 합의 · 매출 인증 3건 · 신청 60+, 월매출 3천+ 5명) · 기대: CTA 3번 들어간 100분 강의안","who":"루크","p":"P0","n":"https://app.notion.com/p/4280cf8fea0481ce8282e49c3c07016e","cash":False},
  {"d":"2026-12-06","t":"무료 1:1 상담 '맞춤 결과지' 틀 만들기 — 주제 5종 공통 3~5쪽 · 12/2 [결정] 신청서에 무료 상담 신청(주제 1개 선택) 추가, 상담 후 맞춤 결과지 발송 · 상담 녹음 → 클로드가 결과지 초안 · 기대: 상담 1건당 결과지 제작 10분 이내, 마지막 장에 다음 단계 제안 (12/2 채팅 '특강 신청서 설계')","who":"루크","p":"P0","n":"https://app.notion.com/p/42a0cf8fea0481629816e3935fc920f2","cash":False},
  {"d":"2026-12-06","t":"다마고치(스스로 월백 리턴즈) 프로젝트 정리 — 광고 중단 → 계약서 중도 종료·잔여 지급 조항 확인 → 민트님 통화 → 종료 합의 서면화(종료일·최종 지급액·채널·광고 계정·신청자 명단·촬영 원본 이관) · 12/4 루크 결정: 빨리 정리, 이번 정산은 약속대로 지급 · PD님은 따로 정리 · 신청자 5명은 12/7 워크숍 초대 · 진행 중","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481d8ba93c5130f621635","cash":False},
  {"d":"2026-12-06","t":"토탈샵 전략 설계용 현황 질문 12개 답변 — 3라운드까지 답변 완료(계약·오픈 시점·인테리어·운전자금·인력·현재 매출·목표 수익·웨딩 제휴·루크 투입 보상) → 다음: 경쟁샵·채널 숫자·대출 여력·가격표 · 진행 중","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481e6a15dd83fdb1c49ba","cash":False},
  {"d":"2026-12-06","t":"토탈샵 오픈 멤버 입사 확정(청담 실장 2명 포함) — 기본급+인센티브 조건 제시 · [결정] 인건비 구조는 전문가·지영 결론대로 유지, 안정화 논의는 1월부터 · 기대: 1월 말 프리오픈 전 최소 인원 서명","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481b984b6ca17ce6431de","cash":False},
  {"d":"2026-12-06","t":"토탈샵 운전자금 최소 3개월분 확보 방안 정하기 — 인테리어 예산 하한 고정 + 선결제 패키지·정책자금·은행 순 검토(초기 자금 설계 페이지 작성, 수치는 가정치) → 다음: 잔금일·보유 현금·기존 매장 보증금 숫자 받기 · 진행 중","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481f9ae92d87bf5648079","cash":False},
  {"d":"2026-12-06","t":"토탈샵 초기 자금 숫자 확인 — 보증금·권리금 잔금일 · 보유 현금 · 기존 매장 보증금 회수액 → 초기 자금 부족액 확정","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea048122ac3ef0532f1afca0","cash":False},
  {"d":"2026-12-06","t":"키티티바이지영 '최고 피부관리사 모임' 다음 카페 등업 확인 — 12/5 가입·등업 신청 글 등록(피부관리사 8만 명 카페), 운영자가 며칠 치를 자정 무렵 한꺼번에 처리 → 다음 처리 때 댓글·등급 확인 (12/5 채팅, 진행 중 · 직접 보고 12/5)","who":"루크","p":"P0","n":"https://app.notion.com/p/42d0cf8fea04813b8475e1a2a0152593","cash":False},
  {"d":"2026-12-06","t":"정복녀 대표님 강의 리허설 12/6(토) 16:30 — PPT 함께 읽으며 전달 태도·표현 연습(기억 안 나는 부분은 멈추지 말고 이어가기, 청중 3명 떠올리며 대화하듯) · '세 가지 강조점' 내용 정하기 (플라우드 12/5 코칭 녹음 코치 Action Item)","who":"루크","p":"P0","n":"https://app.notion.com/p/42d0cf8fea0481a2a3ebfea3e57ce618","cash":False},
  {"d":"2026-12-06","t":"정복녀 대표님께 사진 2장 받기(베란다에 쌓인 재고 박스·창고 전경) — 무료특강 PPT m1-me·w-open 장의 빈 사진 자리 채우기(12/6 16:30 PPT 같이 읽기 때 요청)","who":"루크","p":"P0","n":"https://app.notion.com/p/42e0cf8fea04818386a2db831a1dd72f","cash":False},
  {"d":"2026-12-06","t":"정복녀 대표님께 파트별 실제 손해 경험·금액 받기(재고 금액·물건 못 구한 기간·날린 광고비·상품 하나 올리는 시간 + 사진) — 덱의 예시 값을 실제 숫자로 교체","who":"루크","p":"P0","n":"https://app.notion.com/p/42e0cf8fea048105bfc8d84903f98258","cash":False},
  {"d":"2026-12-07","t":"인베이더 가압류 변호사 상담 잡기 — 3기 미지급분 기준, 신청인은 메이브님 본인 · 준비 자료: 계약서·해지합의서·3기 정산서·입금 내역·내용증명·배달증명·상대 회사 거래 은행·결제대행사 정보 · 확인: 신청 시점·담보 비용·대상 재산·루크 몫 별도 신청 여부","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea04816ab676eaf2541618bf","cash":False},
  {"d":"2026-12-07","t":"다음 카페 '수노아저씨의 미용구인구직' 키티티바이지영으로 가입·등업(회원 3.9만) — 12/5 준회원 가입·등업 신청 글 등록, 운영자 수동 처리(주말 신청이라 월요일 예상) → 12/7 등급 확인 → 출석부 출석 → 헤어·메이크업 구인신청 게시판에 오픈멤버 공고 · 운영자에게 등업 문자·카톡 금지 (12/5 채팅, 진행 중 · 직접 보고 12/5)","who":"루크","p":"P0","n":"https://app.notion.com/p/42d0cf8fea048121b3f1e170fa7ec71d","cash":False},
  {"d":"2026-12-08","t":"정복녀 대표님 후속 코칭(리허설 3회차) 12/8(화) 14:50 — 12/7 리허설 표현 수정 의견을 강의안에 반영 · 대표님께 받은 공개 가능한 수치·과거 사진 반영 · 수정 결과 정리 담당·반영 시점 확정 (플라우드 12/6·12/7 코칭 녹음)","who":"루크","p":"P0","n":"https://app.notion.com/p/42f0cf8fea0481cd8b06ed7973cc29e9","cash":False},
  {"d":"2026-12-09","t":"공방: 12/7 워크숍 신청자 대상 다시보기 팝업 + 마이페이지 '원크루 소개' 연결 — 12/8 노션 툴박스 완료 항목(다시보기 팝업+소개 카드+관리자 /admin/ws1207)과 같은 일로 보임, 완료 처리 확인","who":"루크","p":"P0","n":"https://app.notion.com/p/4300cf8fea0481159b4afa1f10fdf8b0","cash":False},
  {"d":"2026-12-09","t":"워크숍 문의자 상담 전 질문지(원크루·강사·리셀 마진 유형별) + 문의 11건 통화 — 진행 중(질문지·개인 링크·답 조회는 12/8 직접 보고 4건으로 배포됨, 통화 결과 숫자 기록 없음)","who":"루크","p":"P0","n":"https://app.notion.com/p/4300cf8fea0481bba58edafbc2bb70a6","cash":False},
  {"d":"2026-12-09","t":"원크루 신규 1명 계약서 발송·설명 통화 + 정식 결제 수단과 분납 일정 확정(상품 바꿔 등록하는 카드 결제는 쓰지 않기) — 12/8 20:00 상담 통화(플라우드 60분)에서 합류 의사, 계약·결제 전까지 미확정","who":"루크","p":"P0","n":"https://app.notion.com/p/4300cf8fea0481729a19fdec33154f23","cash":False},
  {"d":"2026-12-09","t":"원크루 안내 페이지 만들기 — 통화에서 설명한 항목 정리, 가입 희망 2명에게 개인 링크 전달(12/9 P0 진행 중 — 12/9 직접 보고 12건으로 배포됨, 노션 완료 처리 대상)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea0481268e7fcbc12d7ed38d","cash":False},
  {"d":"2026-12-10","t":"지영 미수금 대응 방안 별도 채팅에서 조사 — 6단계 절차 체크리스트 작성(합의서 확인 → 상담 → 재합의 → 무응답 시 지급명령/소액소송), 자금표에서는 회수액 0 유지 · 진행 중 — 기한 12/6 → 12/10(12/5 변경)","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea04819e956affc453ea85de","cash":False},
  {"d":"2026-12-10","t":"뷰셀 무료 특강(12/15) 가격표·결제 수단 확정 — 카드·현금 가격 차이, 스마트스토어 결제는 세무사·정책 확인 후 (12/7 채팅 · [결정] 12/7: 할인 없이 단일가, 결제는 루크 직접, 루크 개인 명의 — 법인 밖 수익)","who":"루크","p":"P0","n":"https://app.notion.com/p/42f0cf8fea048127a6e9ded2f73c01ef","cash":False},
  {"d":"2026-12-10","t":"12/10 21:00 정산금 입금 확인 → 12/15 특강 진행 최종 확정, 채팅 가능한 새 대기방 개설·규칙 고정(12/15 뷰셀×멘토루크 특강)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea0481d0bff7ebce0baa2873","cash":False},
  {"d":"2026-12-11","t":"세무사에 회원권 매출 시점·간이/일반과세·12월분 부가세(1/25) 처리 확인 — 질문 10개 정리(연 매출 기준 일반 전환 여부 · 간이 포기 신고 기한 12/31 · 12월 간이분 차감 처리) → 12월 판매 전 부가세 예비액·신고 방식 확정","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea048190ade1d791f4879177","cash":True},
  {"d":"2026-12-11","t":"회원권 광고 발송 수단 준비 — 080 무료 수신거부 되는 문자 업체 또는 카카오톡 채널 · 네이버 예약 번호 마케팅 이용 가능 여부 확인 · 결제 시 광고 수신 동의는 약관과 분리·선택 → 12/14 1차 발송을 규정대로","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481c6b3ffff186a0423d6","cash":True},
  {"d":"2026-12-11","t":"우○○ 대표님 일십백천 1:1 컨설팅 — 1차 시장조사 35개 분석 → 추천 3개(생강청·치아씨드·도라지청) 전달, 다음 주 금 20:00 컨설팅에서 공급처(위탁/사입/OEM) 확정 후 1개 진입 결정 · 루크: 규칙 점검·타깃 7곳 추적·리뷰 50 설계·재검색 (12/7 채팅, 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/42f0cf8fea048115b94bd30c804782ec","cash":True},
  {"d":"2026-12-11","t":"토탈샵 오픈멤버 공고 수정 — 근무일수·최저임금 확인(신입 기본급이 2027 최저임금 미달 소지), 헤어 비율 명시, 예상 월수입 예시, 채널 확대 · 24시간 조회 약 50·지원 1명(매니저) · 모집 프롬프트 작성 완료 · 진행 중 — 기한 12/6 → 12/11(12/5 변경)","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481688a1ae73260b338fc","cash":False},
  {"d":"2026-12-11","t":"물류 현장 처리 역량 점검 — 12/7(월) 디노님 단독 처리로 시간당 처리량·CAPA 확인 → 월~수 관찰 → 12/10~11(목·금) 루크도 현장 업무 같이 수행해 프로세스·병목 점검 (플라우드 12/6 회의 녹음)","who":"루크","p":"P0","n":"https://app.notion.com/p/42e0cf8fea04818ca579c72d0ffb57dd","cash":False},
  {"d":"2026-12-11","t":"강사 런칭 3종 페이지 만들기: ①혜택·과정·수익(공개) ②비용·정산·환불(공개) ③강사 교육자료(크루 전용)(12/11 P0 진행 중 — 12/9 직접 보고 3건으로 안내 페이지 배포·수정됨)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea048143a652e5b5b9c6a66e","cash":False},
  {"d":"2026-12-11","t":"원크루 신규 1명 OT(12/11 09:00) + 100문 100답 개인 페이지 만들기(12/11 직접 보고로 배포) / 1월 예약 1명 계약서 발송 (P0 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/4320cf8fea0481048d64e30c0f74a7ac","cash":False},
  {"d":"2026-12-11","t":"공방 강의 소개 페이지 + 새 대기방 개설 + 1차 홍보(12/11 오전) — 뷰셀×멘토루크 연말 스페셜 6주 과정","who":"루크","p":"P0","n":"https://app.notion.com/p/4320cf8fea048133987cefc69b20a286","cash":False},
  {"d":"2026-12-11","t":"원크루 1월 예약 1명: 안내 자료 발송 + 금액 3,000만·납부 완료 시점 글로 확인(12/11까지) — 12/10 08:40 상담 통화(39분) 후속","who":"루크","p":"P0","n":"https://app.notion.com/p/4320cf8fea04815f8e9ac2dbdcb8af58","cash":False},
  {"d":"2026-12-11","t":"강사 공개 모집 페이지(원크루 사이트) 제작 + 수강생 공지 '제2의 뷰셀 강사를 초대합니다' 게시(12/11 P0 진행 중 — 12/11 직접 보고로 /instructor/recruit 배포, 제목 '제2의 뷰셀을 찾습니다')","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea0481f697baf1d91666cfa9","cash":False},
  {"d":"2026-12-11","t":"공방 채팅: 라이브 신청 페이지에 12/12 후기·12/13 프로그램 영상·12/14 당일 안내·12/15 자료가 그날 0시에 열리게 하기('매일 접속하면 새 혜택' 약속 — 12/12 직접 보고 '오늘의 혜택 12/12' 배포, 노션 시작 전)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea0481d98f9ff4f6a61c6fa0","cash":False},
  {"d":"2026-12-12","t":"다음 카페 '손톱나라' 키티티바이지영으로 가입·등업(네일·속눈썹 5.8만) — 12/5 다음 아이디 생성, 카페 가입에 휴대폰 본인인증 필요 → 계정 주인(지영) 인증 대기 → 가입 신청서 → 등업 안내 읽기 → 가입인사(등업 필수) 글 (12/5 채팅, 진행 중 · 직접 보고 12/5)","who":"루크","p":"P0","n":"https://app.notion.com/p/42d0cf8fea0481bd928dec4ea0d95a5c","cash":False},
  {"d":"2026-12-12","t":"[결정 필요] 디노님 보상·수익 배분 조건 최종 합의 — 최소 보장액·매출 구간별 지급액·배분 방식을 함께 재확인하고 계산 기준·지급 예시 문서화(기한 추정) (플라우드 12/6 회의 녹음)","who":"루크","p":"P0","n":"https://app.notion.com/p/42e0cf8fea048101b7e9d35163264433","cash":False},
  {"d":"2026-12-12","t":"물류 입고·출고 아르바이트 2명 채용 공고(오전 입고 1·오후 출고 1) — 인력 이탈 공백 대응 · 운영 안정 뒤 전체 관리 인력 1명 추가 여부 검토(기한 추정, 담당 루크/메이브님 확인 필요) (플라우드 12/9 메이브님 통화)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea0481b3a56ae454c4a57f76","cash":False},
  {"d":"2026-12-12","t":"12/12(토) 14시 정복녀 대표님 출연자 특강 진행(12/12 P0 진행 중) — 출연자 2명과 말 맞춰 보고 28일 리허설 숙제(사례 1개+질문 1개) 전달 · 12/12 직접 보고 '라이브 출연 안내' 페이지(출연자용 강의안+관리 화면)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea0481feaea6ddcfa66b0bb7","cash":False},
  {"d":"2026-12-12","t":"인베이더 스쿨 대기방(3~4천 명 추정)에 라이브 공지 올려도 되는지 해지 계약서 조항 확인(고객 연락·유인 금지) (12/12 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea048174a38bd5dada02d40b","cash":False},
  {"d":"2026-12-13","t":"3층 영업신고 구조(한 사업자 vs 샵인샵)와 담당자 확정 후 회원권 3층 사용 범위 결정 — 12/13까지 미확정이면 2층 전용판(3층 지갑은 2027.3.31 미오픈 시 전액+10% 환불 또는 2층 전환) · 샵인샵이면 전금법 가맹점 2개 판단 확인","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea048163b815f73000814bb2","cash":True},
  {"d":"2026-12-13","t":"원장님과 오픈 회원권 설계안 v2(정식판/2층 전용판·웨딩 혜택 처리안 B·2단계 가격) 검토·확정 — 원장 결정 5가지: 판(정식/2층)·혜택안 B·오픈가·인상 시점·가격 고정 기간·문자 수단 → 12/14 1차 연락 전 판매 상품·가격·약관 확정 · 진행 중","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea0481b3908cd32aa056c743","cash":True},
  {"d":"2026-12-13","t":"12/9 읽기 연습 통화 기반 PPT 수정 제안 7가지 — 루크 확인 후 반영(억양·쉼 표시 · 상품 11개 구간 축소/퀴즈 · 중복 문장 · 질문 장 3곳 '채팅 기다리며 할 말' · 옛 단어 정리 · 실제 읽기 60분 넘을 듯)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea048196914df2bea6b58c7c","cash":True},
  {"d":"2026-12-13","t":"본론 PPT를 50~70대 수강층·확정 혜택에 맞게 다시 맞추기(루크 결정 필요) — 말투(지금은 30대 후반~40대 육아맘 기준)·무기 13가지 ↔ 셀피티 혜택 13가지 불일치·'4년/6년' 숫자·세일즈 파트(혜택 공개·정규/멱살반) 없음","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea048116837ed56fe28153e4","cash":True},
  {"d":"2026-12-13","t":"풀케어반 전용 소싱 도구 — 새로 만들지, 기존 창고 사이트를 전용으로 묶을지 주말에 결정(멱살반 04번 혜택 실체 · 셀피티 '전용 소싱몰'·'2대1 전문 코칭 24시간' 뜻 확인)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea0481edb2f8e74770a3f4d1","cash":True},
  {"d":"2026-12-13","t":"정복녀 대표님 무료특강 본론 '물건 구하기' 파트 문장 명확하게 정리 + 도매 사이트·'믿고 팔 수 있어요' 장을 창고 이야기로 이동(덱 v21) — 물건 구하기 완료, 다음: 광고비·시간·재고 파트도 같은 기준(슬라이드만 보고 무슨 얘기인지 알기), 파트 첫 장 '이렇게 손해 봐요' 제목 구체화 · 진행 중 (12/7 채팅 '원크루 본론 PPT / 문장 명확하게')","who":"루크","p":"P0","n":"https://app.notion.com/p/42f0cf8fea0481f08c56c7b60a36ef48","cash":False},
  {"d":"2026-12-13","t":"강사 런칭 계약서 조항 정리(수익 정의·환불 조건·계약 기간·강사 의무) 후 변호사 확인 — 12/8 [결정] 계약금 1천만·최종수익 6:4(강사 6)·지원 12가지·1회차 수익 없으면 전액 환불","who":"루크","p":"P0","n":"https://app.notion.com/p/4300cf8fea0481e68eadf47d396ce3d4","cash":False},
  {"d":"2026-12-13","t":"[결정 필요] 본론 PPT '창고' 낱말 나누기 — 싸게 떼어 오는 곳 = 창고, 포장·발송해 주는 곳 = 다른 이름(물류대행 등) → 이름 정해지면 재고·시간 파트 '창고가 보내요' 화면 한꺼번에 교체(정복녀 대표님 무료특강 PPT)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea048146a2d0d4391e19748a","cash":False},
  {"d":"2026-12-13","t":"원크루 사이트 채팅에 '배포해 줘' + '0005_crew_deep_notes 실행해 줘' 말하기 — 심화 16 「강사 만들기」 강의안 + 읽고 느낀 점 남기는 자리(/admin/notes 답변)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea0481d986bae1bbf94eda5e","cash":False},
  {"d":"2026-12-13","t":"정복녀 대표님께 상품 11개 사진·실제 수치 받기 — 순수익 200~500만 표시 6개, 대본 속 예시 건수 5곳(덱 v23 173장)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea048153af54e879d303bd24","cash":False},
  {"d":"2026-12-13","t":"단비페이 카드결제 루트 실테스트 — 지인 1명 소액 결제로 승인·입금 확인(12/13 P0 진행 중) · 남은 일: 개인 사업자등록 여부 확인 → 단비페이 문의 → 이용료(4.4%) 부담 주체·환불 규정 결정 → 안내문 실제 값 → 지인 테스트 · [결정] 단비페이는 단기 브릿지, 개인 계좌 입금(법인 매출 아님 — 필터 2)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea0481e39afce65bcd97790b","cash":False},
  {"d":"2026-12-13","t":"259만 과정 환불 규정 변호사 확인 + 단비페이 심사(납부 안내문 제출)·입금 계좌 확정(12/13 P0 진행 중, 12/15 뷰셀×멘토루크 특강 — 결제는 개인 계좌라 법인 매출에 안 잡힘)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea0481da96b6ed08d67b5a53","cash":False},
  {"d":"2026-12-13","t":"셀피티 강사 계약서 확인(독점·경업금지 조항이 자체 강의와 부딪히는지) + 가을님 강의안 수정 — 변호사 확인 지점","who":"루크","p":"P0","n":"https://app.notion.com/p/4320cf8fea048190b3a9f686bd5e0d46","cash":False},
  {"d":"2026-12-13","t":"원크루 → 강사 런칭 전환 조건 정하기 — 계약금·6:4·환불 보장 적용 여부, 런칭 전 통과 기준, 동시 진행 인원","who":"루크","p":"P0","n":"https://app.notion.com/p/4320cf8fea0481668437e3ab06eea497","cash":False},
  {"d":"2026-12-13","t":"무료 라이브 주제 고르기 — 파트별(뷰셀·루크·보너스) 60분씩 확정, 메이븐님과 뷰셀 파트 같이 보기(12/13 P0 진행 중 — 12/11 주제 9개 선택, 다음: 순서 확정 → 분 단위 큐시트·대본 · 옛 자료의 '보장·무조건·인베이더 계좌·옛 가격' 교체 필요)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea048153bd4ac04179469828","cash":False},
  {"d":"2026-12-13","t":"정복녀 대표님 본론 PPT '손해 피하기' → '이렇게 벌고 아끼기'로 뒤집기 — 4파트·통장 합계 완료(206장), 실제 숫자 교체 대기(대표님께 한 달 순수익·광고비·상품당 시간·마진 받기) (12/13 P0 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea048128b376c23fa897ed21","cash":False},
  {"d":"2026-12-13","t":"정복녀 대표님 무료특강 PPT v3(셀피티 캔바 가이드판) 270장 — 새 디자인+장마다 대사 게시(12/13 P0 진행 중) · 다음: 대표님 캡처·사진, 브랜드 원가 퀴즈 근거 확인, '셀수다' 뜻 확인, 270장 분량(2시간 넘음) 셀피티와 줄이기","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea0481539bffcf6a156fc7d0","cash":False},
  {"d":"2026-12-13","t":"화요일(12/15) 공지 자료 고르기 — 후보: 네이버 금지어·정지 사유(추천) / 마진 계산기 / 도매 사이트 / 뷰셀 영상 → 12/15 공지와 신청 페이지 날짜별 자료 완성(12/13 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea0481e795b8f7eaec88a001","cash":False},
  {"d":"2026-12-13","t":"강사 모집 페이지 열람 65명·지원 0건(12/12 07시 기준) → 원크루 안내 클릭한 4명에게 개별 연락 · 지원서 문턱(문항 수·계약금 노출 시점) 점검 → 강사 후보 상담 1건 이상(12/13 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea04812981adc64488b6e98b","cash":False},
  {"d":"2026-12-13","t":"무료 라이브 신청 60명(공지 10시간) → 일요일 밤까지 150명 목표: 메이븐님 방 게시 확인, 카페·기존 수강생 채널 추가 / 강사 모집은 매출 높은 수강생 10명에게 직접 연락(12/13 P0 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea0481ada3ccceeaad4e01f0","cash":False},
  {"d":"2026-12-14","t":"뷰셀 무료 특강 모집 공지 4회(12/11~12/14, 하루 1회) + 회차별 무료 자료 배정 (12/7 채팅, 목표 L0 · 12/15(화) 특강 본방송)","who":"루크","p":"P0","n":"https://app.notion.com/p/42f0cf8fea048100a3f9d876e8ad2b4c","cash":False},
  {"d":"2026-12-14","t":"특강 도매·시연·가격 파트 자료 완성 + 12/14 23:00 뷰셀과 리허설, 송출 도구·입장 링크 확정 — 12/15 19:30~23:30 특강, 계획 기준 24명 등록(추정)","who":"루크","p":"P0","n":"https://app.notion.com/p/4310cf8fea0481528284c56a95ef73ef","cash":False},
  {"d":"2026-12-14","t":"라이브 전 결제 테스트 1건(카드·계좌) + 옛 수강생 페이지 가격 265만 정리 — 12/16 뷰셀 무료 라이브 전","who":"루크","p":"P0","n":"https://app.notion.com/p/4320cf8fea0481a2813becd1a165f1e6","cash":False},
  {"d":"2026-12-14","t":"6주 과정 수강 신청 페이지(/viewcell-luke/apply) — 1차 뼈대 완성(12/11 툴박스) → 강의 기획 정리 → 데이터 파일로 상세 수정 · 결제 전 필수: 통신판매업 신고(준비 중 표기)·판매자 정보 실제 수령자로·수강료 259/299 확정·환불 기준(12/14 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea04810f90cacc6fb2a40fcf","cash":False},
  {"d":"2026-12-14","t":"판매 구간 확정 — 수강생 혜택 목록·기간, 6주 주차 제목, 환불 기준, 앵콜·1회차 시간, 사례 공개 동의 — 메이븐님과 → 22:00 판매 구간 대본 완성(12/14 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea048114a6c7eff969e6fc90","cash":False},
  {"d":"2026-12-15","t":"1회차 강의안(12/19) 화요일까지 완성 — 금요일은 과외 3건·코칭·앵콜로 준비 시간 없음 (뷰셀×멘토루크 연말 스페셜)","who":"루크","p":"P0","n":"https://app.notion.com/p/4320cf8fea0481efa9f7c5a2bb9bafad","cash":False},
  {"d":"2026-12-15","t":"연말 스페셜 6주 과정 강의 소개(등록) 페이지 제작 — 라이브 세일즈 파트(22:00 가격 공개)에서 공개(12/15 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea0481c3baf1dbf196ff91d1","cash":False},
  {"d":"2026-12-15","t":"소개 파트너 조건 한 장 정리(소개 수수료 10%: 기준 금액·지급 시점·환불 시 처리·관리 범위) + 메이븐님 합의 + 등록 신청서에 추천인 칸(12/15 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea048133ad23ec5568c80305","cash":False},
  {"d":"2026-12-15","t":"12/15(화) 밤 라이브 신청 수 확인 — 500명 근처면 계획대로, 250명 아래면 1:1 메시지·옛 수강생 연락 추가(라이브 참석 200명 확보 여부 미리 판단, 12/15 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4330cf8fea04811fb7d0d2f16f3a3fcc","cash":False},
  {"d":"2026-12-15","t":"수요일(12/16) 라이브 1교시(뷰셀 리셀) 강의안 재구축 — 공방 채팅에 프롬프트 넣고 기획안 확인(12/15 P0 진행 중 · 12/14 13:48 등록, 프로젝트·채팅 칸 비어 있음, 목표 L0)","who":"루크","p":"P0","n":"https://app.notion.com/p/4360cf8fea048186b46af7e516385a07","cash":False},
  {"d":"2026-12-16","t":"2교시 강의안 v3 — 공방에 넣고 【확인】 장·캡처 채우기 (19:30 라이브 전, 12/16 등록, 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/4380cf8fea0481118f0fedd1947bd67a","cash":False},
  {"d":"2026-12-16","t":"3교시 세일즈 강의안 v1 — 공방에 넣고 가격·혜택 【확인】 채우기 (19:30 라이브 전, 12/16 등록, 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/4380cf8fea0481b8a16efaa53188a1d8","cash":False},
  {"d":"2026-12-16","t":"결제 상세페이지 — 공방에 기획안 넣고 결제 링크·환불 규정·확인 필요 칸 채우기 (3교시 전, 12/16 등록, 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/4380cf8fea04816fac70c34fcae50a20","cash":False},
  {"d":"2026-12-17","t":"네이버 커머스 API 키 재발급(로테이션) — 판매자센터 앱 설정에서 Secret 재발급, 새 키는 키 관리 도구에만 저장 (박태경 대표 컨설팅, 12/16 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/4380cf8fea04812591e5e646f0b22c9b","cash":False},
  {"d":"2026-12-17","t":"6주 과정 결제자 입금·승인 한 명씩 확인 (12/17 01:43 등록 P0, 시작 전 · 목표 L1 · 프로젝트·채팅 칸 비어 있음)","who":"루크","p":"P0","n":"https://app.notion.com/p/4390cf8fea0481fc878ed5928626f4c5","cash":False},
  {"d":"2026-12-17","t":"집중반(10명 한정 신설반) 남은 자리 숫자 고치고 10명 차면 결제 닫기 (12/17 등록 P0, 시작 전 · 목표 L1)","who":"루크","p":"P0","n":"https://app.notion.com/p/4390cf8fea04815e9564f80c5faf2e77","cash":False},
  {"d":"2026-12-17","t":"재방송 링크 + 289만 원 마감(12/17 23:59) 안내 발송 (12/17 등록 P0, 시작 전 · 12/11 [결정]의 299만 원 단일가와 금액이 다름 — 확인 필요)","who":"루크","p":"P0","n":"https://app.notion.com/p/4390cf8fea04813fa28eea9462aaa99c","cash":False},
  {"d":"2026-12-17","t":"앵콜 라이브 강의안: 공방에 프롬프트 넣고 도매꾹 소싱 프로그램 캡처 채우기 (12/17 등록 P0, 진행 중 · 12/17 툴박스 완료 보고 deck-4 130장·deck-5 40장 배포)","who":"루크","p":"P0","n":"https://app.notion.com/p/4390cf8fea0481009ff2ebaf72009093","cash":False},
  {"d":"2026-12-18","t":"정복녀 강사님 리허설 준비 + 강의안 수정 — 리허설 12/19 (12/18 등록 P0 진행 중, 목표 L1 · 12/19 Zoom 리허설 P1 항목과 같은 일로 보임)","who":"루크","p":"P0","n":"https://app.notion.com/p/43a0cf8fea04818c9dabead4b8debd11","cash":False},
  {"d":"2026-12-18","t":"6주 과정 1주차 강의안 신정현 강사님께 제공 — 1회차 강의 12/19(토) 14시 (12/18 등록 P0 진행 중, 목표 L1)","who":"루크","p":"P0","n":"https://app.notion.com/p/43a0cf8fea04811abe43ccf3861ada26","cash":False},
  {"d":"2026-12-19","t":"토탈샵 면접 후보 채용 여부 결정·연락 — 12/10 면접 2건 완료(매니저·헤어메이크업, 최종 합의 전·채용 미확정), 12/15(화) 추가 면접까지 보고 판단 · 미정: 근무·휴무 체계, 수습 평가 항목, 매장 관리 프로그램 · 근로 조건 노무사 확인(루크는 운영이사로 관찰 참석, 12/19 P0 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/42c0cf8fea04818ebb72e430e8d3e249","cash":False},
  {"d":"2026-12-19","t":"도매 소싱 프로그램 완성 — 토요일(12/19)까지 (12/18 등록 P0 진행 중, 목표 운영 효율·자동화 · 도매꾹 수집기 5일 체험판과 같은 줄기인지 확인 필요)","who":"루크","p":"P0","n":"https://app.notion.com/p/43a0cf8fea04812eb369f4d54924ff99","cash":False},
  {"d":"2026-12-19","t":"이○○ 대표님 코칭 1회차(12/16) 후속 — 논의한 지침·자료 정리해 전달(원크루 자료실) · 강의 자료 정리 전달 · 2회차 상담 일정 조율 · 다음 상담에서 월별 매출·비용 정리본과 채널별(쿠팡·네이버) 정산 흐름 확인 (플라우드 12/16, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/4380cf8fea0481328b64fdcb6f874c12","cash":False},
  {"d":"2026-12-20","t":"정복녀 대표님 무료강의 대본 '하루 1시간' 표현을 실제 운영 시간과 맞게 정리 — 과장 소지 없이 주문 처리 1시간 / 전체 운영 시간으로 구분(12/20 P0 · 12/15 03:40 채팅 '특강 진행 기획안')","who":"루크","p":"P0","n":"https://app.notion.com/p/4360cf8fea048130a7d4e20940a1e45d","cash":False},
  {"d":"2026-12-20","t":"셀피티에 정복녀 강사님 특강 강조 포인트 3가지 회신 — 회신 초안 완료, 후킹 1순위 베란다 재고 실패담·첫 강의 혜택 자동 등록 프로그램 7일권 → 셀피티가 성과·차별점·후킹 기준으로 홍보·PPT 준비(12/20 P0 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/4360cf8fea0481afa0e5d7c40c2eab81","cash":False},
  {"d":"2026-12-20","t":"정복녀 대표님께 상세페이지용 증빙 자료 10종 요청·수집 — 가장 급한 것은 코칭생 2~3명 성과·매출 인증 캡처, 실패 사진·창고 영상 → 셀피티 전달(12/20 P0 · 자료 목록은 클로드 문서 '부업 강의 상세페이지 조사', 지난 회신 초안은 글 위주라 재구성)","who":"루크","p":"P0","n":"https://app.notion.com/p/4360cf8fea048138a632c4e794519a44","cash":False},
  {"d":"2026-12-20","t":"박태경 대표 12월 매출 분석 피드백 전달 — 원가 누락 정리로 실제 마진율 확정 · 손해 상품 중단·가격 조정 · 저마진 구간 정리 · 남은 12월 고가 품목 소싱 방향 합의 (12/16 채팅 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/4380cf8fea0481aa919fe4e8a75f0b1e","cash":False},
  {"d":"2026-12-20","t":"집중반 납품 계획: 코치 지정, 등록 담당, 계정 권한 받는 방식 정하기 (12/17 등록 P0, 시작 전 · 목표 L3 루크 없이 운영 · 6주 과정 1회차 12/19 토 14시 전)","who":"루크","p":"P0","n":"https://app.notion.com/p/4390cf8fea0481baa2f1f11742c94c29","cash":False},
  {"d":"2026-12-21","t":"월 500만 원 사무실 자리 상품(3명 한정) 공방 페이지 만들기 → 12월 안 오픈 — 공방 /desk 「1월 사무실 동행 (3자리)」 상품 페이지+관리 /admin/desk는 12/18 완료 보고 (12/18 등록 P0 진행 중, 목표 L2 반복매출 50% · 결제가 법인으로 들어오는지 기록 없음)","who":"루크","p":"P0","n":"https://app.notion.com/p/43a0cf8fea0481969381ec231792a8b5","cash":False},
  {"d":"2026-12-21","t":"김○○ 대표님 12/14 상담 후속 — 2% 마진·10원 단위 가격 계산 사례 설명 · 역마진 시 클레임·판매 지속·주문 처리 기준 안내 · 다음 상담에서 프로그램 미해결 질문·주간 점검 기록 확인(12/21 P1, 기한 추정 · 플라우드 12/14 녹음 60분)","who":"루크","p":"P1","n":"https://app.notion.com/p/4360cf8fea048103a6aacf39b4b44998","cash":False},
  {"d":"2026-12-22","t":"가을 대표님 대본 쓰기 — 12/28 라이브·1/3 런칭용 대본 완성 (12/22 등록 P0 진행 중, 기한일 지남)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea0481198ce7c50ac121de4b","cash":False},
  {"d":"2026-12-22","t":"연말특별반 12/22 1:1 설치 지원 2건 결과 확인 — 09:30 노트북 설치·커머스 API 키·Gemini 과금 설정 / 11:00 초기 설정·네이버 승인·연결 확인 (플라우드 12/21 상담에서 예약, 진행됐으면 완료 처리)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea04811b9f7bc06b802fd59a","cash":False},
  {"d":"2026-12-23","t":"크루원 2회차 준비 글 검토하고 같이 볼지 정하기 — 관리자 화면 비공개 보관, 자동화·강의 후보는 클로드가 먼저 적은 안이라 루크 확인 → 2회차에서 쿠팡 자동화 첫 일 하나·첫 강의 주제 하나 정하기 (12/22 등록 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea0481a9ae47e5f479dcc5f3","cash":True},
  {"d":"2026-12-23","t":"수강생 법적 대응 지원 — 의견서 초안(클로드 문서) 루크 검토 → 대표님께 전달 · 문제 주문 확인 요청 · 관련 일정 나오면 다시 받기 — 수요일(12/23)까지 전달 약속 (12/18 채팅 등록 P0 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/43a0cf8fea0481239d69e32d22d7722f","cash":False},
  {"d":"2026-12-23","t":"이○○ 대표님 원크루 잔금 입금 확인 (12/23까지 — 12/23 P1 '원크루 신규 1명 잔금 입금 확인' 항목과 같은 건으로 보임)","who":"루크","p":"P0","n":"https://app.notion.com/p/43c0cf8fea048145b2adc79be24caa52","cash":False},
  {"d":"2026-12-23","t":"연말특별반 서○○ 대표님(온라인 판매 첫 시작) 사무실 방문 세팅 13:00 — 프로그램 설치·스마트스토어 개설·사업자 등록 안내, 방문 전 일정 최종 안내 (플라우드 12/21 상담)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea0481fb8639c5ec1cba8be7","cash":False},
  {"d":"2026-12-23","t":"12/23 통화 후 확인 — 미확인 입고 6개·12/21·12/22 입고 수량 전산 대조 → 고객용 시트에 상품 정보 입력해 회신 · 송장 미입력·미출고 건 물류 확인 (플라우드 12/23 이○○ 대표님 컨설팅 — 진행됐으면 완료 처리)","who":"루크","p":"P0","n":"https://app.notion.com/p/43f0cf8fea048143b95edcf843dbba7c","cash":False},
  {"d":"2026-12-24","t":"원크루 사이트 법인 명의 결제 수단 정하기 — 연내는 법인 계좌 입금, PG 연동은 1월 (12/22 [결정] 원크루 사이트 결제는 전부 힐링디어스 법인 매출로 · 12/22 등록 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea04819b8a77f0f98820d636","cash":False},
  {"d":"2026-12-24","t":"키티티: 웨딩업체 제휴 계획 — 12/31 웨딩 플래너·스드메 제휴처 첫 연결 항목과 같은 줄기 (12/18 등록 P1 · 노션 목표가 '사업 외 개인'으로 적혀 있음 — 확인 필요)","who":"루크","p":"P1","n":"https://app.notion.com/p/43a0cf8fea048187a6ace215e9c26f2f","cash":False},
  {"d":"2026-12-26","t":"연말특별반 다음 주 상품 발굴 강의 전 안내 자료 4종 — '52주 상품 오늘의 할인' 찜→업로드→등록 절차·역마진/순마진 판단 기준 · 자동소싱 '오늘의 찜'·연간 멤버십 화면 사용법 · KC 인증·판매제한·건강기능식품 신고 등 등록 전 체크리스트 · 꼬리물기 발굴 실습 자료 (플라우드 12/21 상담 5건 공통 질문, 기한 추정)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea04814f95d1e2133742b4ca","cash":False},
  {"d":"2026-12-26","t":"집중반 주간 상품 소싱 12/26(토) 개시 — 첫 주 상품 100개 찾아 수강생 계정 등록 지원 시작(월 100개×3개월), 담당 스탭·계정 권한 방식 확정 (플라우드 12/21 상담 3건 · 12/17 등록 '집중반 납품 계획'과 이어짐)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea0481ad8017da607a3da714","cash":False},
  {"d":"2026-12-26","t":"키티티 현수막 시안 정리해 원장 실측 치수와 함께 인테리어 업체에 전달 — 이전 예정 장소 30% 현수막 · 기존 샵 확장 안내 현수막(기존 30% 현수막은 4월까지 유지) · 1월 얼리 예약 홍보물은 별도 준비 · 문구·할인 조건은 원장 확정 (플라우드 12/25 운영 회의)","who":"루크","p":"P0","n":"https://app.notion.com/p/4410cf8fea0481c9acb9cff3fba98614","cash":False},
  {"d":"2026-12-26","t":"키티티 플레이스 매니저 권한 받고 예약 연동 방식 확인 — 네이버 예약 별도 분리 vs 예약 링크 연결 · 네이버 로그인·정보 연동 범위 · 바디텐 연동 · 1월 얼리 프로모션은 우선 기존 플레이스에 메뉴 추가(예약 가능일 2/1 이후), 플레이스 분리 신청은 인테리어·간판 완료 뒤 (플라우드 12/25 운영 회의)","who":"루크","p":"P0","n":"https://app.notion.com/p/4410cf8fea0481d78a5bce23cd3098de","cash":False},
  {"d":"2026-12-26","t":"박○○ 대표님(원크루 가입 희망, 12/26 첫 만남) 사전 대화 — 지식창업 큰 그림 PDF 전달, 먼저 내세울 분야 1개와 첫 상품·목표 날짜 정하기(12/26 P0 진행 중 · 채팅 '1,000억 자산가 달성' 12/26 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/4420cf8fea04816fbe22fea9f72a2d7c","cash":False},
  {"d":"2026-12-27","t":"현수막 '전 시술 30%' 문구 유지 여부·조건을 지영 원장과 결정 — 1월 회원권 선판매·웨딩 할인·직원 인센티브와 충돌 확인, 대안은 'QR로 오픈 혜택 받기' (12/21 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/43d0cf8fea0481ecba76df7dd5bc74bd","cash":True},
  {"d":"2026-12-27","t":"키티티 지원 조건을 잔금 전에 지영 원장과 글로 정하기 — 빌려주기 / 상한 있는 수익 나눔 / 계속 받는 몫 가운데 하나로, 12/12에 낸 고정 급여·5대5 요구와 겹치지 않게 하나로 줄일 것 · 세금·공동 사업자 문제는 세무사 확인 (금액은 노션에)","who":"루크","p":"P0","n":"https://app.notion.com/p/4410cf8fea0481338adad2a81fbd01f5","cash":True},
  {"d":"2026-12-27","t":"연말특별반 정산 확정 — 부가세 포함 여부 · 실제 수수료 · 소개 수수료 10% 대상자 · 정산 방식","who":"루크","p":"P0","n":"https://app.notion.com/p/43c0cf8fea0481d9a922d783d253df06","cash":False},
  {"d":"2026-12-27","t":"원크루 능력치 — 박태경 대표 초안 검토하고 승인하기(공개 전) · 별 모양·점수가 괜찮으면 나머지 크루원으로 넓힘","who":"루크","p":"P0","n":"https://app.notion.com/p/43c0cf8fea04812fb49fef48acadefe8","cash":False},
  {"d":"2026-12-27","t":"미라클 모닝 10일(1/4 시작) — 시작 시각·이름 확정하고 모집 공지","who":"루크","p":"P0","n":"https://app.notion.com/p/43c0cf8fea0481dfbb8bc1d4b5747efb","cash":False},
  {"d":"2026-12-27","t":"키티티 토탈샵 그랜드 오픈 현수막 인쇄 전 확정 — 크기·설치 높이·QR 링크·인스타 계정·인쇄용 PDF(2~3층 외벽이라 현수막엔 QR 빼고 네이버 검색어 크게, QR은 1층 입간판·스티커·전단으로) (12/21 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/43d0cf8fea0481e595cffad349e33311","cash":False},
  {"d":"2026-12-27","t":"가을 대표님 런칭 정산 배분율 확인(8%인지 18%인지) — 1월 들어올 금액 계산 (12/22 등록 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/43d0cf8fea0481a9a7a5e24aa1d9c330","cash":False},
  {"d":"2026-12-27","t":"세무사에게 1월 25일 부가세 납부 예상액 묻기 — 정산금에서 따로 빼 둘 세금 금액 확정 (12/22 등록 P0, 목표 L0)","who":"루크","p":"P0","n":"https://app.notion.com/p/43d0cf8fea0481339547cbe11da2084d","cash":False},
  {"d":"2026-12-27","t":"키티티 토탈샵 그랜드 오픈 현수막 하단 브랜드 철학 영문 문구 넣기 — 편집 툴에 넣고 실제 출력 크기에서 글자 크기 확인 (12/22 등록 P0 진행 중)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea0481a5bf12d0b0df48e8a9","cash":False},
  {"d":"2026-12-27","t":"연내 최소 범위: 있는 강의로 VOD 1개·전자책 1개를 원크루 사이트에서 판매 시작 — 1월 VOD 최소 목표 113만 원 받을 자리 확보 (12/22 등록 P0, 목표 L2 반복매출)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea04812a8bb4d0d63d8b20dc","cash":False},
  {"d":"2026-12-27","t":"자동소싱 프로그램 네이버 접속 차단 가능성 낮추도록 수정 — 연말특별반 전체 공통 도구 (플라우드 12/21 상담에서 약속, 이번 주)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea0481d5b272c5e13d06c3b7","cash":False},
  {"d":"2026-12-27","t":"수강생 특강 무료 강의(12/21 업로드) 링크 연말특별반 단체방 공유 (플라우드 12/21 상담에서 약속)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea04818a844ad844dd042b69","cash":False},
  {"d":"2026-12-27","t":"12/28(월) 11:30 코칭 신청 일정 재조정(코치 외부 촬영과 겹침 — 코치 또는 뷰셀 담당자로) + 잘못 신청된 원크루 상담 취소 — 백○○ 대표님 (플라우드 12/21 상담)","who":"루크","p":"P0","n":"https://app.notion.com/p/43e0cf8fea0481e286fae2af27bbee15","cash":False},
  {"d":"2026-12-27","t":"12/28(월) 11시 보문 만남 — 만날 자리·주차할 곳을 크루원(이○○ 대표님)께 보내기 (12/23 등록 P0, 원크루 2회차 컨설팅 후속)","who":"루크","p":"P0","n":"https://app.notion.com/p/43f0cf8fea048109b041e175a955e8a8","cash":False},
  {"d":"2026-12-27","t":"12/23 통화(박태경 대표님 13회차)에서 루크가 하겠다고 한 세 가지 — 스탭 활동 비용 정리해 알리기(주말 중) · 반품 회수 접수 2건 확인 · 이번 강사님 라이브 보여 드리기 (12/23 등록 P0)","who":"루크","p":"P0","n":"https://app.notion.com/p/43f0cf8fea04819faaaef8b54d936ffb","cash":False},
  {"d":"2026-12-27","t":"12/28 보문 만남 전 준비 — 공식몰 상품 목록 vs 쿠팡 위너 가격 비교·가격차 기준 상품 목록화용 초기 프로그램 틀·기본 프롬프트 → 당일 대표님 노트북+AI 도구로 약 2시간 안에 기본 프로그램 제작, 프롬프트로 직접 고치는 법 안내 (플라우드 12/23 이○○ 대표님 2회차 컨설팅, 목표 운영 효율)","who":"루크","p":"P0","n":"https://app.notion.com/p/43f0cf8fea0481deaef4da5380ad98be","cash":False},
  {"d":"2026-12-27","t":"연말특별반 12/22 상담 기술 지원 3건 — 이○○ 대표님 자동 소싱 결과 불일치 원격 점검 일정(입력 키워드·엑셀 결과 대조) · 허○○ 대표님 초기 설치 3종 단계별 안내, 12/27까지 확인, 막히면 원격 지원 · 류○○ 대표님 자동 소싱·자동 발주 프로그램 다운로드 불가 확인해 안내 (플라우드 12/22 1:1 상담 9건)","who":"루크","p":"P0","n":"https://app.notion.com/p/43f0cf8fea0481198a1cc73b8ad0702a","cash":False},
  {"d":"2026-12-27","t":"'오늘의 할인·찜' 갱신 주기 뷰셀에게 확인해 안내 · 류○○ 대표님이 제기한 메뉴(핫딜·모음전·3개월 최저가·하루 7개 제한)·표시 마진 vs 실제 순마진(택배비·수수료 차감)·프로그램 어려움 정리해 공유 → 강의 반영 + 메뉴 정리 특강 기획 (플라우드 12/22 상담, 목표 L3)","who":"루크","p":"P0","n":"https://app.notion.com/p/43f0cf8fea0481fe9cfcec1bdf9d81e8","cash":False},
  {"d":"2026-12-27","t":"연말특별반 정산 시트 확인 2건 — 환불 대납분(마이너스 항목)이 합산에서 빠지는지 · 31번째 결제 금액 확인 → 나누는 금액 확정(금액은 노션에)","who":"루크","p":"P0","n":"https://app.notion.com/p/4400cf8fea0481b8bd21e68b0d2fff7a","cash":False},
  {"d":"2026-12-27","t":"메이븐님께 받을 돈 합계 정산 요청 — 연말특별반 차액 + 3기 남은 돈 + 4기 환불 대신 낸 몫 60% → 시트에 결산 기록(금액은 노션에)","who":"루크","p":"P0","n":"https://app.notion.com/p/4400cf8fea04812a93e1c9246d1ef24a","cash":False},
  {"d":"2026-12-27","t":"뷰셀님께 카페24 결제 수수료율·정산 주기·실제 정산 내역 화면 받기(시트의 4%는 추정값) → 받을 돈·입금 가능일 확정","who":"루크","p":"P0","n":"https://app.notion.com/p/4400cf8fea0481a99c68e55b6ba802d1","cash":False},
  {"d":"2026-12-27","t":"알바 뽑기(상품 등록·검증 보조) 여부 결정 (12/18 등록 P1, 목표 L3 루크 없이 운영 — 필터 3: 등록·검증을 넘기면 루크 시간이 빠짐)","who":"루크","p":"P1","n":"https://app.notion.com/p/43a0cf8fea048113b1e6d880c8809726","cash":False},
  {"d":"2026-12-28","t":"맥북 프로 16(M5 Max) 법인 명의 구매 — 세금계산서·부가세 환급은 세무사 확인","who":"루크","p":"P0","n":"https://app.notion.com/p/43c0cf8fea048114bf0ac706a5d69d1c","cash":False},
  {"d":"2026-12-28","t":"스튜디오 난 단체 대화방 만들기(작가·대표 원장·운영이사) — 12/26 첫 미팅에서 운영이사가 개설하기로, 다낭 출발 전(12/28 P0 · 12/27 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/4420cf8fea048167b1bcd774ab173c12","cash":False},
  {"d":"2026-12-28","t":"박○○ 대표님 원크루 페이지 — 정리 프롬프트를 원크루 사이트 채팅에 붙여 넣어 페이지 발행, 12/26 만남 내용이 대표님 전용 페이지로 올라가 1월 작업의 기준이 됨(12/28 P0 · 채팅 '1,000억 자산가 달성' 12/27 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/4420cf8fea0481fd94d4ef9212c078fe","cash":False},
  {"d":"2026-12-28","t":"잔금 이체 — 은행 지점 방문해 이체 한도 해결(12/28 P0 진행 중 · 채팅 '잔금 이체 한도 문의' 12/28 등록, 노션 메모에 어떤 건의 잔금인지 없음 — 같은 날 플라우드 임대차 회의의 정산 잔금 지급 합의와 같은 건으로 보임, 확인 필요 · 금액은 노션에)","who":"루크","p":"P0","n":"https://app.notion.com/p/4430cf8fea0481a1a5fde9bc9358ccee","cash":False},
  {"d":"2026-12-31","t":"통장 잔액 중 이미 주인이 있는 돈 적기(부가세 1/25·파트너 정산 몫·사업 이체 예정액) → 자유로운 현금 크기 확정, 고금리 대출 상환 여부 결정 — 중도상환 수수료·채무조정 대출 조기상환 조건 확인 (금액·금리는 노션에 · 목표 L5~L7 · 클로드는 금융 자문 자격 없음)","who":"루크","p":"P0","n":"https://app.notion.com/p/4410cf8fea048153bda0f8100a0ca335","cash":False},
  {"d":"2026-12-31","t":"루크 툴박스 구독 500명 목표 / 3PL 판매 실적 정리(내년 강의 증거)","who":"루크","p":"P1","cash":True},
  {"d":"2026-12-31","t":"정복녀 대표님 판매 스토리 소설 초고 — ✏️ 각색 부분 대표님 사실 확인(11개 상품 실화 기반, 무료특강·유튜브 스토리 소재 · 홍보물에 실화로 표기 전 반드시 확인)","who":"루크","p":"P1","n":"https://app.notion.com/p/4310cf8fea0481e8a146fe4ce16a5ba0","cash":False},
  {"d":"2026-12-31","t":"[결정 대기] 수강생용 자동 컨설팅 사이트 — 지을지, 3단계 MVP 경로(① 박태경 대표 혼자 로컬 자동화 → ② 원크루 5~10명 파일럿 → ③ SaaS는 네이버 파트너 승인·보안 감사 뒤) 결정 — 선행 질문: 원크루 위에 상위 상품이 있는가 (12/16 등록)","who":"루크","p":"P1","n":"https://app.notion.com/p/4380cf8fea0481f09e19ff0d8bcc6727","cash":False},
  {"d":"2026-12-31","t":"2027년 1월 오프라인 무료 특강 진행 여부·일정 확정 → 초보 수강생에게 안내(기한 추정) (플라우드 12/18 상담 녹음 — 12/19 등록 P1)","who":"루크","p":"P1","n":"https://app.notion.com/p/43a0cf8fea0481599e6df9db35bac3a5","cash":False},
  {"d":"2026-12-31","t":"2027 계획 1번 초안 — 정할 것 5가지 답하기","who":"루크","p":"P1","n":"https://app.notion.com/p/43c0cf8fea0481ad9619fc1273d73525","cash":False},
  {"d":"2026-12-31","t":"컨설팅권 1시간·2시간 제공 내용과 가격 확정 후 공방에 올리기","who":"루크","p":"P1","n":"https://app.notion.com/p/43c0cf8fea0481dd954dfb2c2c983ffb","cash":False},
  {"d":"2026-12-31","t":"[결정] 주간 매출왕 상금 — 주 50만 원, 1등 한 명, 전체 수강생 대상, 1월 4주 시험 (진행 중)","who":"루크","p":"P1","n":"https://app.notion.com/p/43c0cf8fea04819eb8f2d79fcbe639ea","cash":False},
  {"d":"2026-12-31","t":"설화수 자음생크림 원가·비용 구조 교육자료 강의에 반영 — 웹페이지 초안 완성, 슬라이드·대본에 넣고 '추정치' 표기 확인(12/31 P1 진행 중)","who":"루크","p":"P1","n":"https://app.notion.com/p/43d0cf8fea0481d3b181e9bfcd9b0516","cash":False},
  {"d":"2026-12-31","t":"크몽 기사송출 업체 3곳 중 선택·구매 — 구매 전 매체 목록·네이버 뉴스 검색 노출·미게재 시 재송출/환불·업종별 가격 확인 → 작은 언론사 기사 1건 게재·링크 확보 (12/22 등록 P1, 목표 유입)","who":"루크","p":"P1","n":"https://app.notion.com/p/43e0cf8fea048106a45dc16ddea78bc4","cash":False},
  {"d":"2026-12-31","t":"연말특별반 코칭 일정 조정 4건 — 2027년 1월 코칭 시작 기록 1 · 주말 대면 코칭(토 강의 후/일 오후) 확정 1 · 다음 상담·후속 연락 일정 2 (플라우드 12/21 상담, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/43e0cf8fea04817c8faadffb337a6f3e","cash":False},
  {"d":"2026-12-31","t":"연말특별반 교육 개선 4건 — 등록 교육에 수수료·배송비 반영 손익 기준 · 리셀(뷰셀)↔도매·마진 확대 과정 연결 순서 · 문의 응답·코칭 지원 범위 안내문 · 하루 2시간 기준 주문처리·송장·CS·소싱 시간 배분안+사입/위탁·창고/직접포장 운영 기준 (플라우드 12/21 상담 5건 요청, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/43e0cf8fea0481a7a946dd5577169bd6","cash":False},
  {"d":"2026-12-31","t":"원크루 시스템 안건 5건(박태경 대표님 13회차) — 내부 몰 구축 방안·구매 규칙 · 상품 찜 해제 기능·찜 횟수 제한·마진 계산 시점 기준 · KC 인증 자동 확인 가능성·담당·일정 · 판매 제한·위수탁 문제 브랜드 자동 등록 제외 기준 · 판매량·키워드 성과 데이터로 소싱 제외/경고 팝업 + 자동 등록 결제 한도 재개 vs 수동 유지 기준 (플라우드 12/23, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/43f0cf8fea0481048555c49c0d980396","cash":False},
  {"d":"2026-12-31","t":"원크루·연말특별반 교육 운영 규칙(박태경 대표님 13회차) — 코칭·통화 요청 신청 방법·순서·형평성 규칙 수강생 전원 공개 · 긴급 문의 1시간 내 미연락 대응 기준 · 이번 기수부터 판매량 사이트 추적 안내+데이터 수집 · 오프라인 교육(토요일 선호·설치 실습·맥/윈도우 좌석 분리) · 기본 과정 커리큘럼(수동→반자동→자동 vs 자동 중심) · 박태경 대표님 강의 콘셉트 기획, 런칭 2월 말~3월 잠정(확정 아님) (플라우드 12/23, 기한 추정, 목표 L3)","who":"루크","p":"P1","n":"https://app.notion.com/p/43f0cf8fea0481f79998ed6fea7d8f64","cash":False},
  {"d":"2026-12-31","t":"연말특별반 12/22 상담 후속 연락·코칭 일정 5건 — 스마트스토어 개설·로그인 문제 해결 확인 1 · 사무실 대면 1:1 코칭 일정+프로그램·꼬리물기 재학습 1 · 초기 설정 확인 후 코칭 일정 1 · 다음 상담 일정 1 · 다섯 분 12/28 주부터 소싱 코칭 시작(이해 속도에 맞춰 단계 분할) (플라우드 12/22 상담 9건, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/43f0cf8fea048112999ad1b58743e784","cash":False},
  {"d":"2026-12-31","t":"소개 수수료(RS 10%) 13명 지급 — 세무사에게 원천징수 확인 후 지급, 1/1 결제 예정 1명분은 입금 확인 뒤(금액은 노션에)","who":"루크","p":"P1","n":"https://app.notion.com/p/4400cf8fea0481788540c288adb710b4","cash":False},
  {"d":"2026-12-31","t":"인베이더에 4기 환불을 대신 낸 사실을 글로 남기고 정산에 더해 달라고 요청(이체 내역 첨부) — 받으면 메이븐 6 : 루크 4(12/24 [결정] 미정산금은 받았을 때만 나눔)","who":"루크","p":"P1","n":"https://app.notion.com/p/4400cf8fea04818781c1daf03ba937ec","cash":False},
  {"d":"2026-12-31","t":"지출 분석기를 원크루 사이트에 연결(진행 중) — 로그인한 루크만 보이는 메뉴 1개 + 분석기 페이지(브라우저 안 계산, 서버 저장·전송 없음) · 금지: 실제 금액·엑셀을 저장소에 올리기, 카드사 로그인 입력 화면 · 다음: 원크루 채팅이 게시한 뒤 루크가 실제 파일로 확인, 카드사 엑셀 양식 확보 후 읽기 추가 (목표 L3)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea0481d39fdee418ad3d21e4","cash":False},
  {"d":"2026-12-31","t":"자산관리 교육자료(진행 중) — 뱅크샐러드 가입~자산 연결~가계부~엑셀 내보내기 폰 화면 기록(영상 1개 수신, 장면 101개 추출)을 원크루 사이트용 안내 페이지 1개로 조립 · 본인 확인 입력·채팅 목록·잔액 화면은 제외 또는 가림 → 사용 장면 확정 후 조립, 원본 영상 외부 공유 금지 (목표 L3)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea04815a9e1fdfe4b7e027f1","cash":False},
  {"d":"2026-12-31","t":"스마트스토어 정산이 들어오는 통장이 법인인지 개인인지 확인 — 세무사 확인, 필요 시 정산 계좌 전환 (필터 2 '법인 안으로 들어오는가' 판정 · 12월 정산이 10·11월 대비 급증, 금액은 노션에)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea04815a9216e7e417cc7064","cash":False},
  {"d":"2026-12-31","t":"6기 강의안을 넘겨주기 전 사용 범위를 글로 남기기 — 어느 강의에, 언제까지, 재배포 금지 (강의안 = 핵심 지식재산이 계약 없이 퍼지지 않게 · 템플릿 링크 46개 정리는 12/25 완료)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea04811ca066c360645739cc","cash":False},
  {"d":"2026-12-31","t":"12/25 운영 회의 안건 추적표 — 안건 번호별 피드백·완료 여부를 표로 정리하고 미완료 안건 계속 갱신(원장이 올리는 회의 타임테이블 공지가 기준) (플라우드 12/25 운영 회의, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea04812280bada12993b708a","cash":False},
  {"d":"2026-12-31","t":"키티티 공식 홈페이지에 '협력사-스튜디오 난' 페이지 올리기 — 홈페이지 채팅에 프롬프트·index.html 넘겨 /partners/studio-naan/ 배포 확인(메뉴 비노출·검색 차단·제3자 이름 제외)(12/31 P1 진행 중 · 12/27 등록)","who":"루크","p":"P1","n":"https://app.notion.com/p/4420cf8fea048119aba8eb329ba4cf5e","cash":False},
  {"d":"2026-12-31","t":"이○○ 대표님 테스트 녹화본(임의 상품 등록 완료 화면) 받아 강의 자료 구간 정리 + 클로드 설치·확장 프로그램 연동 마무리 확인·상품 정보 수집 초기 범위 정하기 · 후속 검토 일정 조율 (플라우드 12/28 보문 상담 120분, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/4440cf8fea04815fafebeb9b8afb4cb3","cash":False},
  {"d":"2027-01-02","t":"키티티 토탈샵 간판·공사 조율(12/28 임대차 회의) — 간판 시안(기존 판넬 보존·지정 중간 위치, 1층 두 칸·2층 안내 범위, 크기·가독성) 1/2까지 정리해 전달 · 기존 간판 1층 공사(1/3~4) 전 철거 조율 · 공사 완료 목표일·지연 시 2월 예약 대응안(본공사 1/4 시작) · 배관 누수 수리 견적 임대인 전달(비용 임대인 부담) · 1층 입구 벽·3층 가벽 철거 전 배관·소방·하중 확인 (플라우드 12/28)","who":"루크","p":"P1","n":"https://app.notion.com/p/4440cf8fea0481b4b9b8c7e8a33ef971","cash":False},
  {"d":"2027-01-03","t":"[결정 필요] 박○○ 대표님 원크루 결제를 1월 현금 계획에서 빼고 다시 짜기 — 확정되지 않은 입금에 기대지 않는 1월 계획, 후속 논의는 1월·일정 미정(1/3 P0 · 채팅 '1,000억 자산가 달성' 12/27 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/4420cf8fea048144ad63c85aab7a752a","cash":False},
  {"d":"2027-01-03","t":"키티티 단체 대화방 — 1/3 메이크업·운영진 방 개설(이사 참여) · 헤어·네일·에스테틱은 채용 즉시 파트별 방(전체 6개) · 메이크업 파트와 첫 만남·회식 일정 조율 · 퇴근 후 예약·일정 연락은 카카오톡 유지 — 연락·대응 원칙은 미정 (플라우드 12/25 운영 회의)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea0481938d29cca4077c407f","cash":False},
  {"d":"2027-01-03","t":"키티티 토탈샵 임대차 후속(12/28 회의) — 기존 사업자 새 장소로 이전·영업신고·소화기 준비 · 세금계산서용 사업자등록증·수신 이메일 임대인에게 전달 · 1/1~3 동파 예방(화장실 물 틀어 두기) · 첫 임대료·관리비 1/31 납부(렌트프리 1/30까지) — 임차인·원장 몫을 지영·루크 몫으로 묶음, 금액 없음 (플라우드 12/28, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/4440cf8fea0481479a50fc4871a676f6","cash":False},
  {"d":"2027-01-04","t":"웨딩 제휴 발품: 웨딩홀·드레스·한복(종로) 후보 목록 — 1/4까지 목록 → 1/4~6 원장과 선정 → 1/7·1/14 미팅 · [결정] 오픈 전 제휴는 웨딩 관련 집중(헬스·연기 아카데미·승무원 학원은 오픈 이후) · 웨딩홀은 강남 방향 중간 지점까지, 메이크업 장소~예식장 이동 거리 확인 · 업체 연락에 수강생 겸 아르바이트생 활용 안: 본격 연락 전 테스트 통화 2~3건 녹음 → 원장 확인, 미팅 성사 보상 기준 미정 (플라우드 12/25 운영 회의)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea0481b386fad1390d5a2b31","cash":False},
  {"d":"2027-01-04","t":"원크루 사이트 채팅에 '환불 문의 통화 대응 교육' 프롬프트 붙여 넣기 — 강사·운영진이 루크 없이도 환불 문의 통화를 같은 기준으로 받게 됨(1/4 P1, 목표 L3 · 프롬프트는 프로젝트 문서에 저장됨)","who":"루크","p":"P1","n":"https://app.notion.com/p/4470cf8fea04819ebec6da9a2184c09c","cash":False},
  {"d":"2027-01-06","t":"스튜디오 난 제휴: 키티티가 줄 혜택과 예약 확인 방법 정하기 — 1/7 식사 전, 예약 순서·서로 확인하는 방법·예약금·유치 집계(1/6 P1 · 12/27 등록)","who":"루크","p":"P1","n":"https://app.notion.com/p/4420cf8fea0481d4bd05ff90ab5ea214","cash":False},
  {"d":"2027-01-06","t":"웨딩홀 방문(1/7·1/14) 전 제휴 제안 자료 준비 — 사진·헤어·메이크업·드레스·한복·영상/본식 촬영 연계 범위를 사진작가·원장과 협의 → 웨딩홀에 제시할 제휴 상품·제안 자료 + 1/7·1/14 일정별 목표·담당 정하기 (플라우드 12/26 스튜디오 난 미팅, 기한 추정 · 12/27 등록 P1)","who":"루크","p":"P1","n":"https://app.notion.com/p/4420cf8fea0481038613ef77b8066e59","cash":False},
  {"d":"2027-01-10","t":"박○○ 대표님 원크루 조건을 글로 정리 — 금액·지급 방식·루크가 해 주기로 한 일의 범위(12/26 녹음에는 금액·결제 이야기가 없음)(1/10 P0 · 12/27 등록)","who":"루크","p":"P0","n":"https://app.notion.com/p/4420cf8fea04810c9c40d40aa854bc82","cash":False},
  {"d":"2027-01-10","t":"영상 담당 직원 1명 채용 — 업무 범위·급여 정하고 공고 올리기","who":"루크","p":"P1","n":"https://app.notion.com/p/43c0cf8fea0481d4bbd7fb87369bb2f6","cash":False},
  {"d":"2027-01-10","t":"키티티 채용 공고 지속 게시 — 기존 카페 구인 글 복사해 제공 계정으로 계속 올리기(헤어·네일 우선) · 면접 예정 지원자 면접 진행 · 제휴업체 전화 연락 담당(채용 vs 기존 인력 분담) 정리 (플라우드 12/25 운영 회의, 기한 추정 · 목표 L3)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea048167bf29dd30a66d46e9","cash":False},
  {"d":"2027-01-10","t":"박○○ 대표님 건 시작 전 확인 — 병원 분야 의료 광고 표현, 부동산 투자 강의가 교육 범위인지 변호사 확인(1/10 P1 · 12/26 등록)","who":"루크","p":"P1","n":"https://app.notion.com/p/4420cf8fea0481249014f077f86df117","cash":False},
  {"d":"2027-01-10","t":"박○○ 대표님: 경력·수익 방식 엑셀 정리본 받기, 병원 자문 1개 상품의 범위·가격표 초안 만들기 — 명함 3장 대신 병원 자문 하나로 좁혀 첫 유료 예약 3~5건 준비(1/10 P1 · 12/27 등록)","who":"루크","p":"P1","n":"https://app.notion.com/p/4420cf8fea0481519066fe93781bde2c","cash":False},
  {"d":"2027-01-10","t":"키티티·스튜디오 난 웨딩 샘플 촬영 일정 잡기 — 실제 커플 두 팀(정통 웨딩·화보풍), 1월 우선·안 되면 2월, 작가 1/9·1/16 불가(1/10 P1 · 12/27 등록)","who":"루크","p":"P1","n":"https://app.notion.com/p/4420cf8fea0481608a36f258a2846bf6","cash":False},
  {"d":"2027-01-10","t":"이○○ 대표님 2회차(12/28 보문) 후속 — 자동화 우선순위·소규모 파일럿 범위 제안(오류 확인·사람 승인 단계 포함) · 품절/역마진 취소 기준·판매자 점수 제약 확인 · 쿠팡 지식재산권 소명 기준·브랜드별 요구 자료·기한 체크리스트 · 자동 수집·등록 범위·위너 매칭 기준·예상 비용 · 이미지 처리 기준·최신 썸네일 정책·상품당 비용 (플라우드 12/28 상담 120분, 컨설턴트 몫, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/4440cf8fea048102a693e5b7291ea5f7","cash":False},
  {"d":"2027-01-15","t":"1월 우선순위 3건(12/22 업무 회의) — 키티티 지원사업 요건·일정·준비 자료 집중 검토 · KDT SNS 게시(약 1만 건 단위 언급, 확인 필요) 시 수익·추가 비용 산정 기준 확인 → 회식 자리에서 팀 설명 · 헤어 파트 채용 조건 재검토 (플라우드 12/22 2분 회의, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/43f0cf8fea0481178590dbdcaf466da7","cash":False},
  {"d":"2027-01-15","t":"설 연휴(2/6~2/9 언급) 매장 운영 방식·직원별 휴무 확정 + 파트별 인력 배치(헤어 2~3·네일 1·에스테틱 1·메이크업 원장+직원) · 정직원 5명 초과 시 유급휴가 일수·연휴 휴가 처리 기준 확인해 근로계약서·직원 안내에 반영 — 노무사 확인 지점 (플라우드 12/25 운영 회의, 기한 추정)","who":"루크","p":"P1","n":"https://app.notion.com/p/4410cf8fea0481da97e2cc4548ef1585","cash":False},
  {"d":"2027-01-28","t":"키티티 네이버 플레이스 분리 — 사업자 1개 이전 후 한 사업자로 플레이스 분리 먼저 시도, 한 달 안(1/28)에 안 되면 사업자 분리 비용·절차 검토해 임대인 측에 알리기(관련 접수 한 달 보류 합의 · 11/18 [보고] 다중 등록 규정 분석과 이어짐) (플라우드 12/28 임대차 회의)","who":"루크","p":"P1","n":"https://app.notion.com/p/4440cf8fea0481e2a7ddd984c101ff27","cash":False},
  {"d":"2027-01-31","t":"박○○ 대표님 기업 점검 상품: 변호사 1회 확인 — 조정 관여 범위·회수액 연동 성과금·'회계 감사' 명칭 사용 가능 여부(1/31 P1 · 12/27 등록)","who":"루크","p":"P1","n":"https://app.notion.com/p/4420cf8fea0481e8881add167fbec3a7","cash":False},
  {"d":"2027-01-31","t":"Claude Code 서브에이전트 3개(리서처·크리에이터·비평가) 시범 구축 후 2주 검증 — 새 핵심 엔진으로 올리지 않음, 자동매매 제외(파산 리스크)","who":"루크","p":"P2","n":"https://app.notion.com/p/43b0cf8fea0481f9b478e10bb4139d57","cash":False},
  {"d":"2027-01-31","t":"서울 사무실·오프라인 교육 공간 구상 정리 — 메인 사무실+소규모 강의실·학습·상담 공간·상주 스태프 1명 운영안, 시기 기준 확정(2027 하반기 vs 연말 언급) · 물류는 기존 공간 유지·확장+아르바이트 채용 · 물류 공간 앞 주차장 사용 소방 규정 적합성 확인(확장 전 선행) (플라우드 12/22 11분 회의, 기한 추정, 목표 L3)","who":"루크","p":"P2","n":"https://app.notion.com/p/43f0cf8fea0481b590d3eab1779046dd","cash":False},
  {"d":"2027-01-31","t":"키티티 토탈샵 외관·테라스 개선안 — 외관 개선안·견적·수익성 검토해 임대인 측에 제안(임대인은 추가 비용 지원에 원칙적 부정적) · 난간 영상 스크린은 하중·보강 확인 후 시기·비용 검토 · 지하 임대 시 철거 가능한 가벼운 자재로 · 데크 수리 제안서는 임대인 검토 대기 (플라우드 12/28, 기한 추정)","who":"루크","p":"P2","n":"https://app.notion.com/p/4440cf8fea0481c88b84f41d39b847e6","cash":False},
]


SHARED_SITE = "스스로 월백 프로젝트"

HEAD_S = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{title} — {site}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<div class="wrap">
<div class="top"><span>{site}</span><span>갱신 {updated}</span></div>
"""

FOOT_S = """
<div class="foot">{site} · 갱신 {updated}</div>
</div>
<script>
(function(){
  function kd(ms){return new Date(ms).toLocaleDateString('en-CA',{timeZone:'Asia/Seoul'});}
  function pad(n){return n<10?'0'+n:''+n;}
  function tick(){
    var now=Date.now(), els=document.querySelectorAll('[data-due]');
    for(var i=0;i<els.length;i++){
      var el=els[i], due=Date.parse(el.getAttribute('data-due'));
      if(isNaN(due)) continue;
      var dn=Math.round((Date.parse(kd(due)+'T00:00:00+09:00')-Date.parse(kd(now)+'T00:00:00+09:00'))/86400000);
      var diff=due-now, a=Math.abs(diff);
      var d=Math.floor(a/86400000), h=Math.floor(a%86400000/3600000), m=Math.floor(a%3600000/60000), sc=Math.floor(a%60000/1000);
      el.classList.remove('soon','urgent','past');
      var cd=(d?d+'일 ':'')+pad(h)+':'+pad(m)+':'+pad(sc);
      if(diff<0){ el.classList.add('past'); el.innerHTML='<span>D+'+Math.abs(dn)+'</span><span class="cd">'+cd+' 지남</span>'; }
      else{ if(dn<=0) el.classList.add('urgent'); else if(dn<=2) el.classList.add('soon');
        el.innerHTML='<span>'+(dn===0?'D-DAY':'D-'+dn)+'</span><span class="cd">'+cd+' 남음</span>'; }
    }
  }
  tick(); setInterval(tick,1000);
  document.addEventListener('DOMContentLoaded',tick);
})();
</script>
</body>
</html>
"""

def page_shared(title, body):
    """외부 공유용 — 대시보드 백링크·완료체크·출처 링크 없음."""
    return (HEAD_S.replace("{title}",title).replace("{site}",SHARED_SITE)
            .replace("{css}",CSS).replace("{updated}",UPDATED)
            + body
            + FOOT_S.replace("{site}",SHARED_SITE).replace("{updated}",UPDATED))


def page(title, body, root="../"):
    return HEAD.format(title=title, site=SITE, css=CSS, root=root, updated=UPDATED) + body + FOOT.replace("{site}",SITE).replace("{updated}",UPDATED).replace("{root}",root)

# ---------------------------------------------------------------- 허브
INDEX = """
<div class="hero">
  <h1>내 연봉 10억 만들기</h1>
  <div class="sub">루크(유믿음) · 우선순위 · 로드맵 · 매일 추천 일정</div>
  <div class="goal">
    <div><b>10억</b><span>12개월 귀속매출 목표</span></div>
    <div><b>3,000~4,000만</b><span>강의와 무관한 신규 파이프라인 월 순수익 (2~3개월 내)</span></div>
    <div><b>1~2명</b><span>원크루 전환 (3,300~3,900만)</span></div>
  </div>
</div>

<h2>오늘의 추천 일정 <small id="today"></small></h2>
<div class="card accent" id="todayBox">
  <div class="empty">불러오는 중…</div>
</div>
<div class="card">
  <h3>이번 주 리듬</h3>
  <div class="week" id="week"></div>
  <div class="note">월 파이프라인 점검 · 수 대본 검토 · 목 배치 촬영 · 금 발주·공지 · 토 컨설팅 자료 · 일 주간 정리. 하루는 6시간×4 슬롯으로 (9/29 메모).</div>
</div>

<h2>이번 주 최우선 <small>현금에 가깝고 선행 조건일수록 위</small></h2>
<div class="card">
  <ul class="list tasks">
    <li data-n="https://app.notion.com/p/4310cf8fea048146a2d0d4391e19748a"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 본론 PPT '창고' 낱말 나누기 — 싸게 떼어 오는 곳 = 창고, 포장·발송해 주는 곳 = 다른 이름(물류대행 등)(12/13 P0)</div><div class="m">12/9 채팅 '원크루 본론 PPT / 강사 만들기 강의안' 노션 등록(프로젝트 '정복녀 원크루 무료특강 PPT', 목표 L1) · 12/6 통화에서 루크: 3PL은 창고 말고 물류대행 등 다른 말로 고민 · 이름이 정해지면 재고·시간 파트 '창고가 보내요' 화면 한꺼번에 교체 · 12/5~7 통화 반영으로 덱 v22·대본 v16 · 12/13 06:41 기준 [결정 필요] 15건(디노님 보상 조건 건은 12/7 [결정] 퇴사·합의 건 종료로 목록에서 뺌) · 12/17 06:41 기준 16건(12/16 [결정 대기] 자동 컨설팅 사이트 추가) · 12/19 06:41 기준 16건(변동 없음) · 12/21 06:41 기준 17건(12/20 노션 [결정] '2027년 전략 축' — 시작 전이라 [결정 필요]로 올림) · 12/22 06:41 기준 17건(변동 없음) · 12/23 06:41 기준 17건(변동 없음 — 12/22 [결정] '원크루 사이트 결제는 전부 힐링디어스 법인 매출로'가 수익 법인 전환 건(e923998c0439)의 부분 답, 항목 자체는 시작 전 그대로) · 12/24 06:41 기준 17건(변동 없음 — 12/23 새 [결정] 없음) · 12/25 06:41 기준 17건(변동 없음 — 12/24 새 [결정] '인베이더 미정산금은 받았을 때만 나눔'은 최근 [결정]에, 열린 결정 아님) · 12/26 06:41 기준 17건(변동 없음 — 12/25 새 [결정] 2건(네이버 검색 naver_view 통일 · 재정관리 도구는 루크 개인용)은 최근 [결정]에, 열린 결정 아님 · 12/25 운영 회의의 미결 사항(얼리 예약·멤버십 가격, 제휴 조건, 알바 보상 기준, 연락 인력)은 원장·이사 공동 몫이라 노션 항목 메모에만) · 12/27 06:41 기준 <b>18건(+1)</b> — 새 [결정 필요] '박○○ 대표님 원크루 결제를 1월 현금 계획에서 빼고 다시 짜기'(c85aab7a752a 1/3 P0, 12/27 채팅 '1,000억 자산가 달성', 프로젝트 '개인 자금 정리') 아래 줄에 추가 · 같은 채팅 [결정] '박○○ 대표님: 원크루 결제는 1월·필명 활동·기업 점검 상품 포함'(12/27)은 최근 [결정]에 · 12/27 05:25 노션 주간 정리로 보류 +31(일정 제외)이지만 기존 [결정 필요] 17건은 전부 그대로 열려 있음 · 12/28 06:41 기준 <b>18건(변동 없음)</b> — 12/27 새 [결정] 없음, 노션 상태 변화 0건(12/27 등록은 박○○ 대표님 페이지 발행 1건뿐) · 12/29 06:41 기준 <b>18건(변동 없음)</b> — 12/28 새 [결정] 없음, 노션 새 항목 2건(잔금 이체 1·사업 외 개인 1)에 결정 사항 없음, 상태 변화 0건 · 12/30 06:41 기준 <b>18건(변동 없음)</b> — 12/29 새 [결정] 없음, 노션 새 항목 0건, 상태 변화 0건 · 12/31 06:41 기준 <b>18건(변동 없음)</b> — 12/30 새 [결정] 없음, 노션 새 항목 0건, 상태 변화 0건 · 1/1 06:41 기준 <b>18건(변동 없음)</b> — 12/31 새 [결정] 없음, 노션 새 항목 1건(원크루 사이트 환불 문의 통화 대응 교육 프롬프트 da9a2184c09c 1/4 P1)에 결정 사항 없음, 상태 변화 0건 · 1/2 06:41 기준 <b>18건(변동 없음)</b> — 1/1 새 [결정] 없음, 노션 새 항목 0건, 상태 변화 0건(1/1 보드 편집 0건)</div></li>
    <li data-n="https://app.notion.com/p/4210cf8fea0481168bf3e9f11accd5d6"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 원크루 가격·인원 — 3,300만×3명 vs 사이트 공지(3,500만·2명) (11/23 P0 · 라이브 전 확정 대상이었음 — 결정 기록 없음, <b>확인 필요</b>)</div><div class="m">11/23 채팅 노션 등록 — 권장은 값 3,500 유지(두 달 전 3,500 구매자·사이트 가격 계단과 충돌), 3명으로 늘리면 사이트 문구 먼저 수정 · 같은 날 등록: 입금 배분표(11/26) · 통화 순서 화~목 12칸(11/26) · 라이브 후 자료 순서(11/24) · 담당 칸 비어 있음 · <b>12/13 05:23 노션 주간 정리로 보류(P3)</b> — 결정 기록 없음, 원크루 가격은 12/10 상담·1월 예약 안내(3,000만)로 사실상 3,000만대로 움직임 → 닫을지 확인</div></li>
    <li data-n="https://app.notion.com/p/4200cf8fea0481669d52e76d1cad58b5"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 원크루 3번째 결제 희망자 응대 — 대기명단(4,500만+) vs 12월 자리 (11/24 P0)</div><div class="m">11/22 채팅 노션 등록 — /about/price의 '더 뽑을 계획 없음'과 D-1 응대 문구 '12월 첫 자리'가 충돌 · 권장은 대기명단 · 함께 확인: 3억 사례 줄(파트너 여부)·교육코칭 20년 근거·회원 소식 문장·운영 주체 · 담당 칸 비어 있음 · <b>12/13 05:23 노션 주간 정리로 보류(P3)</b> — 결정 기록 없음, 12/9 [결정] 불합류·1월 예약 1명 안내로 상황 바뀜 → 닫을지 확인</div></li>
    <li data-n="https://app.notion.com/p/41e0cf8fea048103b836f87e15fb57fe"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 원크루 라이브 특강 4장(사례) — 비공개 검토표 보고 표시 · 당사자(박태경 대표님) 동의 한 줄 · 소개 화면 값 한 줄 알려주기 (노션 P0 진행 중, 기한 없음)</div><div class="m">11/20 상황판 '막힘' 보고(사이트 구조 확인·주소 제안·질문 목록, 루크 답 대기) → 11/21 새벽 목차+1~3장 공개(/live, 로그인 없이 열림 — 직접 보고 완료) · 4장 사례는 동의·검토가 끝날 때까지 비공개 · 60분 진행표(시간·플랫폼 빈칸) 비공개 전달 · 소개 화면 값 한 줄은 자리만 예약 · 같은 날 노션 P0: 사례 동의+질문 8개 답(11/21) · 금 라이브 예고 → 값·정원 → 토 공지 → 1:1 12통(11/22) · 월 라이브 자료 4페이지+토 공지(11/22) · <a href="status/?p=원크루 사이트">상황판</a> · <b>11/21 채팅</b>: 사례 당사자 확인 한 통(동의·프리미엄 등급 시점·월 매출 숫자 출처) → 값·시간·구글폼 → 공지를 노션 P0(11/21)로 등록 · 11/21 14:10 /live 4·5·6장 공개, 5장 사례는 당사자 답 대기 · 11/22 상황판: 라이브 전 손볼 곳 10가지·보상 전자책·「내 라이브」·단톡방 비밀번호 표시 완료</div></li>
    <li data-n="https://app.notion.com/p/4110cf8fea0481bc9957e923998c0439"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 수익을 힐링디어스 법인으로 모으는 전환 계획 — 어느 수익줄(강의·컨설팅·3PL·툴박스)부터 법인 매출로 잡을지, 언제부터 (11/30 P0)</div><div class="m">11/7 낮 채팅(액션보드 대정리) 노션 새 항목 · 법인 매출이 없으면 엑시트 논의 자체가 성립 안 됨 — 전환 순서와 시작일 확정, 세무사와 같이 · 같은 날 [결정 필요] 2건 더(아래) · <a href="exit300/">300억 엑시트 — 가능한가</a> · <b>12/13 06:41 기준 11/30 기한 지남</b>, 노션 시작 전 그대로(결정 기록 없음) · <b>12/23 06:41 기준</b>: 12/22 [결정] 원크루 사이트 결제는 전부 힐링디어스(주) 법인 매출로(fb39c1fd9235) + 법인 명의 결제 수단 정하기(f0f98820d636 12/24 P0 — 연내 법인 계좌 입금, PG 1월) → 강의 줄기 하나가 법인 안으로 들어오는 첫 결정(필터 2) · 뷰셀×멘토루크 연말특별반 결제(개인 명의, 12/7 [결정])는 그대로 밖 — 이 항목은 노션 시작 전 그대로, 전환 순서·시작일 미정 · <b>12/24 06:41 기준</b>: 법인 명의 결제 수단(f0f98820d636) 12/24 기한일, 시작 전 — 이 항목도 시작 전 그대로 · <b>12/25 06:41 기준</b>: 법인 명의 결제 수단(f0f98820d636 12/24 P0) 기한 하루 지남, 시작 전 — 12/24 [실적] 연말특별반 31건 결제는 개인 명의(12/7 [결정])라 법인 밖, 12/24 등록 정산 4건(12/27 P0)도 개인 간 정산 → 12월 가장 큰 수익줄이 법인 숫자로 안 잡힘(필터 2), 이 항목은 시작 전 그대로 · <b>12/26 06:41 기준</b>: 법인 명의 결제 수단(f0f98820d636 12/24 P0) 이틀 지남, 시작 전 · 12/25 새 항목 '스마트스토어 정산 통장이 법인인지 개인인지 확인 — 세무사'(e7e417cc7064 12/31 P1, 목표 L0): 개인 명의로 조회되는 통장에 입금 중, 12월 정산 급증 → 이 전환 계획의 세 번째 수익줄(스토어 판매) 필터 2 판정 항목이 생김 · 이 항목은 시작 전 그대로 · <b>12/27 06:41 기준</b>: 변동 없음 — 법인 명의 결제 수단(f0f98820d636 12/24) 사흘 지남 · 박○○ 대표님 원크루 결제(1월)는 원크루 사이트 결제 = 법인 매출 [결정](12/22) 적용 대상 — 결제 수단이 정해지기 전에는 또 개인 명의가 될 위험</div></li>
    <li data-n="https://app.notion.com/p/4110cf8fea048163b8eef50d67cae2fc"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 물류 수익에 루크·법인 몫이 없는 구조 — 엑시트 핵심 자산(3PL)의 매출이 법인 밖으로 나가는 문제, 배분 전에 법인 매출 경로 먼저 (11/30 P0)</div><div class="m">11/7 노션 새 항목 · 기대 결과: 3PL 매출이 힐링디어스 매출로 잡히고 그 안에서 배분 · 11/7 [결정] 디노 합류 — 물류 책임자, 물류 수익은 메이븐+디노+리나님 구조 가능성, 리나님 역할 정리는 더 보고 · <b>12/13 06:41 기준 11/30 기한 지남</b>, 노션 시작 전 그대로</div></li>
    <li data-n="https://app.notion.com/p/4110cf8fea048150a764d1f6595d1765"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 셀러 멤버십과 스월백 강의 판매 충돌 해소 규칙 — 강의=평생 소유 / 멤버십=월 임대(라이트 한도) · 스월백 유입자에겐 1/20 라이브 다음 날 다운셀로만 · 12월 파일럿은 인베이더 대기방만 · 민트에게 멤버십 유입 RS 소액 (11/15 P0)</div><div class="m">11/7 노션 새 항목 · 기대 결과: 민트에게 설명할 수 있는 한 장 — 멤버십은 강의 경쟁자가 아니라 라이브 미결제 96%를 잡는 2차 퍼널 · 같은 날 P0 '셀러 멤버십 파일럿 설계 확정'(11/30)과 묶음 · <b>11/30 노션 주간 정리</b>: 이 항목은 노션 상태 '보류'(P3)로 바뀜 — 결정 자체는 아직 열려 있어 이 목록에 둠</div></li>
    <li data-n="https://app.notion.com/p/4000cf8fea04812394e8d9f178a0c95d"><span class="tag p0">결정 필요</span><div class="t">[결정 필요] 원크루 사이트 아이디어 점검 — 루크가 Supabase(공방 프로젝트)에 로그인해 표 만들기 SQL(migrations/0002) 한 번 실행 → 회원 아이디어 점검 화면이 열림</div><div class="m">10/21 상황판 '막힘' 보고(사업 아이디어 점검 — 회차 주고받기, 클로드 코드 직접 push) · 노션 P0 2건(진행 중 · 시작 전) · 클로드가 크롬으로 대신 하려 했으나 Supabase 로그인이 풀려 있어 멈춤 · 표 둘(crew_idea_threads · crew_idea_rounds) + crew_members에 drive_url 칸, 기존 표는 안 건드림 · <a href="status/?p=원크루 사이트">상황판</a> · <b>11/30 노션 주간 정리</b>: 이 항목은 노션 상태 '보류'(P3)로 바뀜 — 결정 자체는 아직 열려 있어 이 목록에 둠</div></li>
    <li data-n="https://app.notion.com/p/3f10cf8fea0481b3bd6dc3d1bfd8fa95"><span class="tag p0">결정 필요</span><div class="t">[결정 필요] 루크 툴박스 결제 — 포트원 결제사를 가입비 무료인 곳(KG이니시스)으로 확정하고 신청서 제출 · 070 번호 받기 · 통신판매업 신고번호·환불 기준 확인</div><div class="m">10/7 상황판 '막힘' 보고 11건(토스 연결 점검 → 토스 신청 멈춤 권고 → 포트원으로 결정 → 약관·개인정보처리방침·환불안내 배포, 결제 심사 사전 점검 8/9 통과) · 포트원 이용료는 월 거래액 5,000만원까지 무료, 결제사 가입비는 두 곳만 무료 · 토스는 테스트 키 상태라 지금은 손님이 결제해도 청구가 안 됨 — 실결제 전까지 프로그램 구매 길을 막을지도 결정 · 사업자등록증은 옛 주소본이라 홈택스 재발급 필요 · <a href="status/?p=루크 툴박스">상황판</a> · <b>11/7 [결정] 툴박스 잠정 보류</b>(거인의 도구공방 → 박○○ 대표님 수익 모델 강화로 전환) — 창고 택배비 결제 개통을 툴박스 보류와 분리할지는 노션 새 항목(11/30 P1)으로 따로 결정 · <b>11/30 노션 주간 정리</b>: 이 항목은 노션 상태 '보류'(P3)로 바뀜 — 결정 자체는 아직 열려 있어 이 목록에 둠</div></li>
    <li data-n="https://app.notion.com/p/3f10cf8fea0481a89c87d347be379b54"><span class="tag p0">결정 필요</span><div class="t">[결정 필요] 원크루 사이트 자동 배포 — 크롬 'Confirm access' 탭에서 깃허브 비밀번호 입력 후 Confirm (루크 클릭 한 번)</div><div class="m">10/6 상황판 '막힘' 보고 · Vercel에 깃허브 로그인 연결은 끝났고, 원크루 사이트 저장소 접근 권한 단계에서 대기 · 그동안 크루 자료는 수동 배포 중 · <a href="status/?p=원크루 사이트">상황판</a> · <b>11/30 노션 주간 정리</b>: 이 항목은 노션 상태 '보류'(P3)로 바뀜 — 결정 자체는 아직 열려 있어 이 목록에 둠</div></li>
    <li data-n="https://app.notion.com/p/3f20cf8fea048152b55cec152c0f6fc9"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 사업 구조화 페이지 4건 — 루크가 깃허브에서 저장소 만들고 Pages 켜기 (지영 원장 kittiti-jiyoung · 신정현 대표 onecrew-shin-jeonghyeon · 정복녀 대표님 · 최은봉 대표님 onecrew-ceb-fxddzyg9)</div><div class="m">10/7 노션 '[막힘]' 항목 · 페이지는 각 채팅에서 만들어 두었고 저장소가 없어 push 대기 · 공개 저장소 생성 → Pages(main / root) → Claude 깃허브 앱 권한 추가 · 기한 10/7~10/12 · 정복녀 대표님 저장소 이름은 기록에 없어 확인 필요 · <b>11/30 노션 주간 정리</b>: 이 항목은 노션 상태 '보류'(P3)로 바뀜 — 결정 자체는 아직 열려 있어 이 목록에 둠</div></li>
    <li data-n="https://app.notion.com/p/3f00cf8fea04818a937efb1274c10b22"><span class="tag p0">결정 필요</span><div class="t">[결정 필요] 키티티 AI 상담 — GPT 연결용 OpenAI API 키 발급(루크) · 원장님께 상담 정책 10가지 답 받기</div><div class="m">10/5 상황판 '막힘' 보고(상담실장 페르소나·가상 손님 9명 시험) · ChatGPT 구독과 API 키는 별개 — 키만 넣으면 연결되도록 코드는 준비됨(실제 호출은 미확인) · 정책 10가지: 소요 시간·2인 예약·할인·출장·결제·아기 동반·헬퍼/환복·토요일 오후·본식 업스타일·클래스 · <a href="status/?p=키티티 상담 사이트">상황판</a> · <b>11/29 노션 일요일 주간 정리</b>로 이 항목은 상태 '보류'(P3)로 바뀜 — 결정 자체는 아직 열려 있어 이 목록에 둠 · 11/30 기준 보류 그대로</div></li>
    <li data-n="https://app.notion.com/p/3ef0cf8fea048144b71af1d096a2f0a2"><span class="tag p0">결정 필요</span><div class="t">[결정 필요] 루크 툴박스 — 자동화 도구 판매 조건(환불 기준·설치 대수·윈도우/맥·네이버 계정 처리·결제 방식) · 원크루 페이지 결정 5가지 + 루크 사진·영상</div><div class="m">10/5 상황판 '막힘' 보고(도구 구매 검토 회의) · 도구가 눈에 안 보임 1.6/5, 99만원 이상 구매 의향 2명(조건부) · 원크루 페이지 결정 5가지: 2명 고정·안심 문구·빚 문구·평생 범위·계산기 3년 · 도구 1단계(준비 중 표시 정리·로그인 전 상세)는 클로드가 바로 가능 · <a href="status/?p=루크 툴박스">상황판</a> · <b>11/7 [결정] 툴박스 잠정 보류</b> — 판매 조건 결정은 보류 상태(노션 항목은 P1 미완료 그대로) · <b>11/29 노션 일요일 주간 정리</b>로 이 항목은 상태 '보류'(P3)로 바뀜 — 결정 자체는 아직 열려 있어 이 목록에 둠 · 11/30 기준 보류 그대로</div></li>
    <li><span class="tag p0">결정 필요</span><div class="t">[결정 필요] 헤메네일 — 카카오 지도에 없는 매장을 순위에 소폭 반영할지</div><div class="m">10/4 상황판 '막힘' 보고(폐업 의심 매장 순위 내리기) · 함께 물었던 상가(상권)정보 대조·전화번호 표시·가격 최신화는 10/5 노션에서 완료 처리됨 · 이 건은 결정 기록이 없어 확인 필요 · <a href="status/?p=헤메네일">상황판</a></div></li>
    <li data-n="https://app.notion.com/p/3ef0cf8fea048141a4aee0ab6b56da87"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 키티티 정부지원 — 초창패 본선 + 모두의 창업 보험으로 갈지 · 이종 사업자 등록 방식(업종 추가 vs 새 사업자)</div><div class="m">10/4 노션 [보고] '정부지원 전략 v13' 메모의 '[막힘] 루크 결정 필요' (노션 상태는 완료) · 다음: 창업진흥원 1357·세무사 확인, 트랙(일반/기술 vs 로컬) 결정 · <a href="reports/kititi-grant-strategy/?v=13">보고서</a> · <b>11/29 노션 일요일 주간 정리</b>로 이 항목은 상태 '보류'(P3)로 바뀜 — 결정 자체는 아직 열려 있어 이 목록에 둠 · 11/30 기준 보류 그대로</div></li>
    <li data-n="https://app.notion.com/p/4380cf8fea0481f09e19ff0d8bcc6727"><span class="tag p0">결정 필요</span><div class="t">[결정 필요] 수강생용 자동 컨설팅 사이트 — 지을지, 3단계 MVP 경로 결정(12/31 P1) — ① 박태경 대표 혼자 로컬 자동화(1~2주) → ② 원크루 5~10명 파일럿(브라우저 전용, 서버에 키 없음) → ③ SaaS는 네이버 파트너 승인·보안 감사·ISMS 뒤</div><div class="m">12/16 채팅 '원크루 / 자동 컨설팅 타당성' 노션 등록(프로젝트 '자동 컨설팅 SaaS', 목표 운영 효율) · 노션 메모: 기술 OK · 보안 리스크 중대(수천 명 × Secret) · 비즈니스 역설(자동화 = 가치 1/100) · 선행 질문: 원크루 위에 상위 상품이 있는가 — 자동화는 그 답이 생긴 다음 · 필터: ①자산 △(툴 IP) ②법인 안 — 미정 ③루크 없이 — SaaS면 가능 ④반복매출 — 구독이면 ○ ⑤사다리 — 새 불씨 → 엔진 3개 제한, 넣으려면 뺄 것 하나 먼저 · 순자산 기여: 지금 단계(①②)는 0, ③은 검증 전 추정 불가</div></li>
    <li data-n="https://app.notion.com/p/43c0cf8fea04816a84e7e6a0e0f668dd"><span class="tag p1">결정 필요</span><div class="t">[결정 필요] 2027년 전략 축 — 루크는 상품 설계·라이브 판매, 납품은 강사·스탭·프로그램으로 넘기는 구조 검토(12/31 P1, 노션 [결정] 항목이지만 시작 전)</div><div class="m">12/20 23:05 노션 등록(프로젝트·채팅 칸 비어 있음, 목표 L3 루크 없이 운영, 출처 사업) · 같은 날 [결정] 2027 연간 계획 확정·최소 목표(최근 [결정]) · 필터 3(루크가 빠져도 돌아가는가)·사다리 L3에 직결 — 2027 계획의 상위 결정이라 가장 먼저 답할 것 · 결정 내용·기준은 노션에 아직 없음</div></li>
    <li data-n="https://app.notion.com/p/4420cf8fea048144ad63c85aab7a752a"><span class="tag p0">결정 필요</span><span class="tag cash">현금</span><div class="t">[결정 필요] 박○○ 대표님 원크루 결제를 1월 현금 계획에서 빼고 다시 짜기 — 확정되지 않은 입금에 기대지 않는 1월 계획(1/3 P0 · 후속 논의는 1월, 일정 미정)</div><div class="m">12/27 05:07 채팅 '1,000억 자산가 달성' 노션 등록(프로젝트 '개인 자금 정리', 출처 사업, 목표 L1) · 12/26 14:04 첫 만남(플라우드 114분)에는 금액·결제 이야기가 없음 → 같은 채팅 [결정] 결제는 1월·필명 활동·기업 점검 상품 포함 · 함께 등록된 준비 5건: 원크루 조건 글로 정리(1/10 P0) · 변호사 확인 2건(의료 광고·투자 강의 범위 1/10 · 기업 점검 상품 성과금·명칭 1/31) · 경력·수익 방식 엑셀 + 병원 자문 상품 범위·가격표(1/10) · 사전 대화 PDF(12/26 진행 중) · 필터 3: 사무실 자리·미팅 동행·자료 조사 지원은 루크 시간 소득 — 범위를 글로 정하기 전에는 1월 현금에 넣지 않는 게 맞음 · 금액은 노션에 · 1/1 06:41 기준: 1/3 기한 이틀 전, 시작 전 — 1월 첫날, 1월 현금 계획 기록 없음 · 1/2 06:41 기준: 1/3 기한 하루 전, 시작 전 — 1월 현금 계획 기록 없음(1/1 노션 변화 0건)</div></li>
    <li data-n="https://app.notion.com/p/43c0cf8fea0481ad9619fc1273d73525"><span class="tag p1">P1</span><div class="t">2027 연간 계획(12/20 [결정] 3건 — 연간 계획 확정·1년 고정, 분기마다 숫자만 점검 · 최소 목표 9억 8,008만 원·매주 월요일 누적 점검 · 1번 초안 저장) — 페이지 <a href="y27-438bd141e5d8/">2027 연간 계획</a>(강사 10명을 세우고, 53번 런칭하는 해) · <a href="p27-79e03ae34f2e/">2027 수익 구간 · 1번 초안</a></div><div class="m">12/20 밤~12/21 새벽 다른 세션 커밋 8건(페이지 2개 신설·수정 — 이 실행은 손대지 않고 링크만 걺) · 후속 미완료(12/20 등록): 정할 것 5가지 답하기(12/31 P1) · [결정 필요] 2027 전략 축(e6a0e0f668dd, 위) · 미라클 모닝 10일 1/4 시작 — 시각·이름 확정·모집 공지(c1d4b5747efb 12/27 P0, 목표 L2) · [결정] 주간 매출왕 상금 주 50만·1등 1명·1월 4주 시험(d79fcbe639ea 12/31 P1 진행 중 — 비용 항목) · 컨설팅권 1·2시간 내용·가격 확정 후 공방(fb2c2c983ffb 12/31 P1) · 영상 담당 직원 1명 채용(fb87369bb2f6 1/10 P1, 목표 L3) · 맥북 프로 16 법인 명의 구매(c706a5d69d1c 12/27 P0 — 부가세 환급은 세무사 확인) · 필터: 최소 목표 9.8억은 매출 = 수단 지표, 순자산(법인 영업이익·지분가치) 환산은 어디에도 없음 — <b>확인 필요</b> · 매주 월요일 누적 점검의 첫 월요일 12/21 — <b>12/22 06:41 기준</b> 점검 기록 없음(노션·2027 연간 계획 페이지 모두) · <b>12/23 06:41 기준</b> 첫 월요일(12/21) 누적 점검 기록 여전히 없음 — 12/22 등록 '정산금에서 1/25 부가세 분리'(cbe11da2084d 12/27 P0)·'연내 VOD 1개·전자책 1개 판매 시작'(d0d63d8b20dc 12/27 P0 — 1월 VOD 최소 목표 113만)이 2027 수익 구간의 첫 실행 항목 · <b>12/24 06:41 기준</b> 첫 월요일(12/21) 누적 점검 기록 여전히 없음(나흘째) — 플라우드 12/22 업무 회의(2분)에서 1월 우선순위로 가을님 강의안·키티티 지원사업·정책자금·헤어 채용만 언급, 2027 숫자 점검 언급 없음 · <b>12/25 06:41 기준</b> 첫 월요일(12/21) 누적 점검 기록 닷새째 없음 — 다만 12/24 [실적] 항목(2026-12 연말특별반 31건, 12월 결산 기록, c954825f93fc 완료)이 노션에 생김: 2027 최소 목표 대비 누적 점검의 첫 숫자로 쓸 수 있음(매출·정산 금액은 노션에만) · <b>12/26 06:41 기준</b>: 누적 점검 기록 엿새째 없음 — 12/28(월) 첫 월요일 점검에 [실적] 31건을 첫 숫자로 쓸지 · <b>12/27 06:41 기준</b>: 누적 점검 기록 이레째 없음 — 내일 12/28(월) 두 번째 월요일, [실적] 31건을 첫 숫자로 쓸지 · 1월 현금 계획은 박○○ 대표님 결제 제외로 다시 짜야 함(c85aab7a752a) · <b>12/28 06:41 기준</b>: 12/28(월) 두 번째 월요일 — 누적 점검 기록 여드레째 없음, [실적] 31건(c954825f93fc)을 첫 숫자로 쓸지 그대로 열려 있음 · 1월 현금 계획 다시 짜기(c85aab7a752a 1/3 P0) 시작 전 · <b>12/29 06:41 기준</b>: 두 번째 월요일(12/28) 지남 — 누적 점검 기록 아흐레째 없음, [실적] 31건(c954825f93fc)을 첫 숫자로 쓸지 그대로 열려 있음 · 1월 현금 계획 다시 짜기(c85aab7a752a 1/3 P0) 시작 전 · <b>12/30 06:41 기준</b>: 누적 점검 기록 열흘째 없음, [실적] 31건(c954825f93fc)을 첫 숫자로 쓸지 그대로 열려 있음 · 1월 현금 계획 다시 짜기(c85aab7a752a 1/3 P0) 시작 전 · 연간 계획 확정(fc1273d73525 12/31 P1) 기한 하루 전, 시작 전 · <b>12/31 06:41 기준</b>: 누적 점검 기록 열하루째 없음, [실적] 31건(c954825f93fc)을 첫 숫자로 쓸지 그대로 열려 있음 · 1월 현금 계획 다시 짜기(c85aab7a752a 1/3 P0) 시작 전 · 연간 계획 확정(fc1273d73525 12/31 P1) 기한 당일, 시작 전 — 1/1부터 2027 연간 계획 첫 해 · <b>1/1 06:41 기준</b>: 2027 연간 계획 첫날 — 누적 점검 기록 열이틀째 없음(첫 월요일 점검은 1/4), [실적] 31건(c954825f93fc)을 첫 숫자로 쓸지 그대로 열려 있음 · 1월 현금 계획 다시 짜기(c85aab7a752a 1/3 P0) 시작 전 · 연간 계획 확정(fc1273d73525 12/31 P1) 기한 하루 지남, 시작 전 — 확정 기록 없음(<b>확인 필요</b>) · 2027 계획 '정할 것 5가지'·컨설팅권(12/31 P1)도 기한 하루 지남, 시작 전 · <b>1/2 06:41 기준</b>: 2027 연간 계획 둘째 날 — 누적 점검 기록 열사흘째 없음(첫 월요일 점검은 1/4), [실적] 31건(c954825f93fc)을 첫 숫자로 쓸지 그대로 열려 있음 · 1월 현금 계획 다시 짜기(c85aab7a752a 1/3 P0) 기한 하루 전, 시작 전 · 연간 계획 확정(fc1273d73525 12/31 P1) 기한 이틀 지남, 시작 전 — 확정 기록 없음(<b>확인 필요</b>) · '정할 것 5가지'·컨설팅권(12/31 P1) 이틀 지남, 시작 전 · 1/1 노션 변화 0건</div></li>
    <li data-n="https://app.notion.com/p/4390cf8fea0481fc878ed5928626f4c5"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">뷰셀×멘토루크 6주 과정 결제 마감 주간 — 12/17 등록 P0 5건(출처 강의): 6주 과정 결제자 입금·승인 한 명씩 확인(12/17) · 집중반(10명 한정 신설반) 남은 자리 숫자 고치고 10명 차면 결제 닫기(12/17) · 재방송 링크 + 289만 원 마감(12/17 23:59) 안내 발송(12/17) · 앵콜 라이브 강의안: 공방에 프롬프트 넣고 도매꾹 소싱 프로그램 캡처 채우기(12/17, 진행 중) · 집중반 납품 계획: 코치 지정·등록 담당·계정 권한 받는 방식(12/20, 목표 L3 루크 없이 운영)</div><div class="m">12/17 01:43 노션 등록 5건(프로젝트·채팅 칸 비어 있음, 담당 루크) · 흐름: 12/16(수) 라이브 → 앵콜 12/17·12/18 → 1회차 강의 12/19(토) 14시, 매주 토 12/19~1/23(12/10 [결정]·툴박스 보고) · 안내 문구의 <b>289만 원</b>은 12/11 [결정] 299만 원 단일가·12/10 옛 수강생 265만과 다름 — <b>확인 필요</b> · 12/17 툴박스 완료 보고 7건: 6주 과정 결제 페이지 공개(링크로 누구나)·일반반/집중반 설명·카페24 결제 주소(휴대폰·PC)·무료 체험 단추 2개(자동상품등록 5일·도매꾹)·과정·혜택 9가지·앵콜 강의안 deck-4(130장)·deck-5(40장) · 결제 수·입금 금액은 어디에도 기록 없음 · 결제는 12/7 [결정]대로 루크 개인 명의 — 필터 2(법인 안으로 들어오는가) 위반 그대로, 11/30 [결정 필요] 법인 전환 계획과 충돌 · 12/18 06:41 기준 5건 모두 노션 미완료 · <b>12/19 06:41 기준</b>: <b>12/18(금) 자정 결제 마감 지남 — 결제 수·입금 기록 없음</b>(노션 결과 항목 없음, 플라우드 12/17·12/18 라이브 녹음 없음 — 앵콜 진행 흔적은 툴박스 완료 보고의 '12/17 다시보기'·'12/18 2차 앵콜 다시보기'뿐) · 12/17 등록 5건 노션 미완료 그대로(앵콜 강의안만 진행 중) · 12/19(토) 14시 1회차 준비: 1주차 강의안 신정현 강사님께 제공(ccf3861ada26, 12/18 P0 진행 중) · 정복녀 강사님 리허설 준비+강의안 수정(ead4b8debd11, 12/18 P0 진행 중, 리허설 12/19) · 12/18 툴박스 완료 2건: 결제 페이지 맨 위 다시보기 영상 2편(12/16·12/17, 13:19) · 2차 앵콜(12/18) 다시보기 추가·라이브 3편별 주제·라이브 중 공지 내림(23:15) · <b>12/21 06:41 기준(12/20 실행 없음, 이틀치)</b>: 12/19(토) 14시 1회차 진행 여부·결제 수 기록 없음(플라우드 12/19~12/20 녹음 0건 · 1주차 강의안 ccf3861ada26·리허설 준비 ead4b8debd11 노션 진행 중 그대로 · 12/17 등록 5건 미완료 그대로) · 12/19~12/20 툴박스 완료 보고에 <b>'연말특별반'</b> 전용 강의실(/yearend)·명단 기수 정리·관리 화면(주차 과제·집중반 코칭 100일·스토어 연결)·사업일지·스탭 3명 임명이 생김 → 6주 과정이 '연말특별반' 이름으로 운영을 시작한 것으로 보임(<b>확인 필요</b>) · 6주 과정 결제 페이지는 12/19 설명 페이지로 전환(완료 보고) = 결제 마감 처리 · 12/20 등록: 연말특별반 정산 확정 — 부가세 포함 여부·실제 수수료·소개 수수료 10% 대상자·정산 방식(d783d253df06 12/27 P0) · 결제 수·입금 금액은 여전히 기록 없음 · <b>12/22 06:41 기준</b>: 12/21 툴박스 완료 보고 「연말특별반 1주차 강의 영상 타임라인(30개)·배운 것·과제·보충 자료 페이지, 6기 강의실도 영상 맨 위로」(13:26 KST) → 12/19(토) 1회차는 진행·녹화된 것으로 보임(<b>확인 필요</b>) · 결제 수·입금 금액 기록 여전히 없음 · 1주차 강의안(ccf3861ada26)·리허설 준비(ead4b8debd11) 노션 진행 중 그대로 · 정산 확정(d783d253df06 12/27 P0) 시작 전 · <b>12/23 06:41 기준</b>: 플라우드 12/21(월) 연말특별반 1:1 상담 16건(13:00~23:00 KST, 12~25분씩, 상담자=루크) → 1주차 운영이 시작된 것으로 확인 — 상담 중 언급: 집중반 약 10명 + 일반 약 19명 ≈ 30명(<b>확인 필요</b>), 10주 과정·매주 소싱·집중반 300개 등록 대행(월 100개×3개월)·하루 10개 등록 과제·코칭 매주(미루면 이월) · 상담자 Action Item → 노션 새 항목 9건(12/23 방문 세팅 P0 · 12/22 설치 지원 2건 확인 P0 · 자동소싱 네이버 차단 완화 수정 12/27 P0 · 특강 링크 단체방 공유 12/27 P0 · 안내 자료 4종 12/26 P0 · 집중반 소싱 12/26 개시 P0 · 12/28 코칭 재조정 12/27 P0 · 코칭 일정 조정 4건 12/31 P1 · 교육 개선 4건 12/31 P1) · 12/22 툴박스 완료: 연말특별반 1:1 상담 정리 3종(내 상담·전체 통계·관리 기록)+시트 탭 · 필터 3: 300개 등록 대행·1:1 코칭·원격 설치가 전부 루크 시간 — 스탭에게 넘기는 구조(집중반 납품 계획 12/20, 소싱 개시 12/26)가 핵심 · 결제 수·입금 금액 기록 여전히 없음 · 정산 확정(d783d253df06 12/27 P0) 시작 전 · <b>12/24 06:41 기준</b>: 플라우드 12/22(화) 연말특별반 1:1 상담 9건(13:30~22:00 KST, 7~31분, 상담자=루크) → 노션 새 항목 3건(기술 지원 3건: 자동 소싱 결과 불일치 원격 점검·설치 3종 단계별 안내·프로그램 다운로드 불가 확인 c73b8ad0702a 12/27 P0 · '오늘의 할인' 갱신 주기·메뉴·실제 순마진 정리 공유+특강 기획 ec1bdf9d81e8 12/27 P0 · 후속 연락·코칭 일정 5건 d1b58743e784 12/31 P1) · 상담 중 안내: 본격 소싱 코칭은 12/28 주 시작, 12/22·12/29 주는 뷰셀 코칭 위주·루크는 1월부터 집중 · 운영 이슈: 1:1 신청 화면 '자리 없음' 표시, 뷰셀에게 보낸 질문 미답변 상태 — 응답 지연 점검(필터 3: 응답이 루크 통화로만 풀리면 루크 의존) · 12/23 기한 2건(방문 세팅 c5ec1cba8be7 · 크루원 2회차 준비 글 e5f479dcc5f3)·12/22 설치 지원 확인(c06b802fd59a) 시작 전 그대로(기한 지남) · 12/23 툴박스 완료: 12/22 통화 9건 플라우드 제목 정리+상담 정리(본인·통계·관리) 추가(cdd92322ca4a) · 공방 「공지 올리기」 관리자 화면(d76d7409924d) · 결제 수·입금 금액 기록 여전히 없음 · <b>12/25 06:41 기준</b>: <b>12/24 [실적] 2026-12 연말특별반 31건(12/20 27건 → 12/25 31건, 시트 기준, c954825f93fc 완료)</b> — 결제 수 기록이 처음 생김(매출·나누는 금액은 노션에만) · 정산 후속 12/27 P0 4건(시트 확인 2건 e68b0d2fff7a · 메이븐님 차액 d6a8d35e76bd · 받을 돈 합계 c9246d1ef24a · 카페24 수수료율·정산 주기 e55b6ba802d1) + 12/31 P1 2건(소개 수수료 13명 c288adb710b4 · 인베이더 환불 대납 daf03ba937ec) · 12/24 등록 정산 확인 2건이 12/20 등록 '정산 확정'(d783d253df06 12/27 P0)과 같은 줄기 — 중복 정리 여부 <b>확인 필요</b> · 12/23 기한 2건(방문 세팅 c5ec1cba8be7 · 크루원 2회차 e5f479dcc5f3)·12/22 설치 지원 확인(c06b802fd59a) 여전히 시작 전 · 12/24 툴박스 완료 보고 0건 · <b>12/26 06:41 기준</b>: 12/27 P0 정산 4건(e68b0d2fff7a·d6a8d35e76bd·c9246d1ef24a·e55b6ba802d1) 진척 기록 없음, 시작 전 · 12/20 등록 '정산 확정'(d783d253df06)과 중복 정리 안 됨 · 12/23 기한 2건·12/22 설치 지원 확인 여전히 시작 전 · 12/25 툴박스 완료 보고 0건(원크루 사이트 완료 3건은 툴박스 줄) · <b>12/27 06:41 기준</b>: 12/27 P0 정산 기한 12/27 — 시트 확인 2건(e68b0d2fff7a)·받을 돈 합계(c9246d1ef24a)·카페24 수수료율(e55b6ba802d1)·정산 확정(d783d253df06) 시작 전, 차액 항목(d6a8d35e76bd)은 12/27 주간 정리가 합계 항목과 중복으로 보류(중복 정리 1건 해소) · 12/23 기한 2건(c5ec1cba8be7·e5f479dcc5f3)·12/22 설치 지원 확인(c06b802fd59a) 닷새째 시작 전 · 12/26 툴박스 완료 보고 3건(공방 소명 자료 ⑨ · 예민 상품 리스트·게시판 · 연말특별반 2주차 강의 화면) · <b>12/28 06:41 기준</b>: 12/27 P0 정산 4건(시트 확인 e68b0d2fff7a · 받을 돈 합계 c9246d1ef24a · 카페24 수수료율 e55b6ba802d1 · 정산 확정 d783d253df06) 기한 하루 지남, 전부 시작 전 그대로 · 12/23 기한 2건·12/22 설치 지원 확인 엿새째 시작 전 · 12/27 툴박스 완료 보고 0건(직접 보고 2건은 토탈샵 줄) · 12/29 06:41 기준: 12/27 P0 정산 4건(e68b0d2fff7a·c9246d1ef24a·e55b6ba802d1·d783d253df06) 기한 이틀 지남, 전부 시작 전 그대로 · 12/28 노션 완료 처리 0건, 툴박스 완료 보고 0건 · 12/30 06:41 기준: 12/27 P0 정산 4건(e68b0d2fff7a·c9246d1ef24a·e55b6ba802d1·d783d253df06) 기한 사흘 지남, 전부 시작 전 그대로 · 12/29 노션 완료 처리 0건, 툴박스 완료 보고 0건 · 소개 수수료 지급(c288adb710b4)·인베이더 환불 대납 요청(daf03ba937ec) 12/31 P1 기한 하루 전, 시작 전 · 12/31 06:41 기준: 12/27 P0 정산 4건(e68b0d2fff7a·c9246d1ef24a·e55b6ba802d1·d783d253df06) 기한 나흘 지남, 전부 시작 전 그대로 · 12/30 노션 완료 처리 0건, 툴박스 완료 보고 0건 · 소개 수수료 지급(c288adb710b4)·인베이더 환불 대납 요청(daf03ba937ec) 12/31 P1 기한 당일, 시작 전 · 1/1 06:41 기준: 12/27 P0 정산 4건(e68b0d2fff7a·c9246d1ef24a·e55b6ba802d1·d783d253df06) 기한 닷새 지남, 전부 시작 전 그대로 · 12/31 노션 완료 처리 0건, 툴박스 완료 보고 0건 · 소개 수수료 지급(c288adb710b4)·인베이더 환불 대납 요청(daf03ba937ec) 12/31 P1 기한 하루 지남, 시작 전(1/1 결제 예정 1명분은 입금 뒤 지급) · 1/2 06:41 기준: 12/27 P0 정산 4건(e68b0d2fff7a·c9246d1ef24a·e55b6ba802d1·d783d253df06) 기한 엿새 지남, 전부 시작 전 그대로 · 1/1 노션 완료 처리 0건, 툴박스 완료 보고 0건 · 소개 수수료 지급(c288adb710b4)·인베이더 환불 대납 요청(daf03ba937ec) 12/31 P1 기한 이틀 지남, 시작 전(1/1 결제 예정 1명분 입금 기록 없음 — <b>확인 필요</b>)</div></li>
    <li data-n="https://app.notion.com/p/42f0cf8fea048127a6e9ded2f73c01ef"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">12월 현금 3줄기(12/7 [결정], 프로젝트 '12월 현금') — ① 12/7 특강 → 12/8~12/9 무료 상담(상담 신청 마감 12/9 자정, 1차 마감 12/14) ② <b>12/15(화) 뷰셀 무료 특강</b>(메이븐님 공동, 정산 5:5 구상 → 12/9까지 메이븐님과 배분·디노님 보상 글로 확정 P0) — 가격표·결제 수단 12/10 P0, 모집 공지 12/11~12/14 하루 1회 4회 + 회차별 무료 자료(12/14 P0) ③ 1만 원 전자책 12/10 시작(2주 50권 기준, 광고비 0, 12/10 P1)</div><div class="m">12/7 채팅 '1,000억 자산가 달성 / 12월 현금 정리'·일정 관리 규칙 노션 등록(목표 L0·L1) · <b>[결정] 12/7 뷰셀 특강: 할인 없이 단일가, 결제는 루크가 직접, 법인이 아닌 루크 개인 명의로 진행</b> — 필터 2(법인 안으로 들어오는가) 위반: 법인 밖 수익은 엑시트 가치 0, 11/30 [결정 필요] '수익을 법인으로 모으는 전환 계획'과 충돌 → 개인 명의로 가는 이유(세무·속도)와 법인 전환 시점 기록 필요 <b>확인 필요</b> · 특강 시간·가격표·결제 수단은 12/10까지 확정(일정 규칙) · 12/9 06:41 기준 세 줄기 전부 노션 시작 전 · <b>12/9 06:41 기준 줄기 ①</b>: 12/8 상담 통화 진행 — 플라우드 상담 녹음 2건(20:00·21:00, 각 60분) + 노션 12/8 등록 P0(문의 11건 통화 진행 중 · 신규 1명 계약서 발송·분납 12/9 · 검토 중 1명 답변 확인 12/9) · 상담 신청 마감 12/9 자정 · 줄기 ②·③은 12/9 06:41 기준 노션 시작 전 · 결제 수·금액 기록 없음 · <b>12/13 06:41 기준</b>: 줄기 ① 상담 마감(12/9 자정) 지남 — 검토 중 1명은 <b>[결정] 이번에 합류하지 않음(12/9 답변, 다음 기회에 재연락)</b>, 신규 1명 계약서·분납(12/9 P0) 노션 시작 전 그대로, 원크루 안내 페이지(12/9 P0 진행 중)는 12/9 직접 보고 12건으로 배포됨, 신규 문의 1명 통화 12/10 08:00(노션 12/9 등록) · 결제 수·금액 기록 여전히 없음 · 줄기 ② <b>12/15 뷰셀×멘토루크 특강(노션 새 프로젝트명, 12/9 등록 4건)</b>: 12/10 21:00 정산금 입금 확인 → 진행 최종 확정·새 대기방(12/10 P0) · 6주 목차 주차 배분 메이브님과(12/12 P0) · 259만 과정 환불 규정 변호사 확인 + 단비페이 심사·입금 계좌(12/13 P0 진행 중) · 도매·시연·가격 자료 + 12/14 23:00 리허설·송출 도구(12/14 P0) · 12/15 19:30~23:30, 계획 기준 24명 등록(추정) · <b>[결정] 디노님 12/9 퇴사로 루크·메이븐 2인 운영, 특강 수익은 둘이 5:5</b>(12/9 완료 처리) · <b>카드결제 수단 구축(12/9 채팅)</b>: 단비페이 실테스트(12/13 P0 진행 중) — [결정] 단비페이는 단기 브릿지·개인 계좌 입금(법인 매출 아님), 이용료 4.4% 결제자 부담·신용카드만·납부 후 취소 불가·약관 12조 '반복 판매 비사업자는 사업자 신고 필수' · [보류] 토스페이먼츠 가맹 심사·대체 PG(P3) — <b>짚을 것</b>: 12/15 특강 결제가 개인 계좌·단비페이로 가면 필터 2(법인 안으로) 위반이 둘째 건이고 단비페이 약관 12조와 충돌 가능 → 세무사·단비페이 확인 지점 · 줄기 ③ 전자책 12/10 시작(노션 시작 전) — 12/9 '무료 전자책 모음' 43개 한 폴더 6묶음(노션 완료 + 직접 보고 2건, '초안·확인 필요 8'·플레이북 등 무료 여부 확인 필요) · <b>12/13 06:41 기준 — 12/10 저녁 [결정] 2건으로 줄기 ② 전면 교체</b>: <b>[결정] 인베이더 미입금 → 자체 강의 진행, 6주 과정 299만 원·목표 100명(뷰셀×멘토루크 연말 스페셜)</b> · <b>[결정] 뷰셀 무료 라이브 12/15 → 12/16(수) 저녁, 앵콜 12/17·12/18, 1회차 강의 12/19(토)</b> → 12/11 공방 강의 소개 페이지·새 대기방·1차 홍보(P0) → 12/14 결제 테스트 1건(카드·계좌)+옛 수강생 페이지 265만 정리 → 12/15 1회차 강의안 완성 → 12/16 라이브 · 툴박스: 뷰셀×멘토루크 소개 페이지(/viewcell-luke)+관리자 화면 배포 완료(노션 12/10) · 12/10 21:00 정산금 입금 확인(ebce0baa2873)·가격표(ded2f73c01ef)·6주 목차(12/12)·리허설 12/14는 노션 시작 전 그대로(12/16 변경에 맞춰 날짜 정리 필요) · 모집 공지 4회(12/11~14) 진행 중 · 줄기 ③ 전자책 12/10 시작 기록 없음(노션 시작 전) · <b>짚을 것</b>: 299만×100명 = 매출 2.99억은 L1 숫자로 의미 있지만 라이브까지 5일·결제 수단은 단비페이·개인 계좌 그대로 → 100명 결제가 개인 계좌로 들어오면 필터 2 위반 규모가 커짐, 법인 계좌·정식 PG 경로를 라이브 전(12/14 결제 테스트)에 정할 것 — 세무사 확인 지점 · 12/10 신규 문의 상담(39분)은 줄기 ① 후속(아래 특강 줄) · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: 12/11 채팅 '12/15 특강 준비물' <b>[결정] 12/16 라이브 22:00 가격 공개 · 299만 원 단일가 · 정원 30명 · 12/18(금) 자정 마감 · 6주 1~3주 뷰셀/4~6주 루크 · 앵콜=요약+새 내용+질문</b> → 노션 P0 9건(주제·공지 자료 12/13 · 판매 구간 확정·신청 페이지 12/14 · 소개 페이지·소개 파트너 10%·신청 수 확인 12/15) · 무료 라이브 신청 첫날 밤 누적 60명(회원 15·비회원 45, 신청 감시 켬) → 일요일 밤 150명 목표 · 12/15 밤 500명 근처면 계획대로, 250명 아래면 1:1·옛 수강생 연락 · 툴박스 직접 보고: 라이브 페이지(디자인·카운트다운·혜택·단추 한 번 신청)·6주 신청 페이지 /viewcell-luke/apply 1차 뼈대·관리자 '강의 신청' · 6주 목차(eed4d272e5d7)는 12/13 주간 정리로 보류, 정산금 확인(ebce0baa2873)·가격표(이 줄)·리허설(c56a95ef73ef)은 시작 전 그대로 · <b>짚을 것</b>: ① 12/10 '목표 100명'이 12/11 '정원 30명'으로 — 299만×30명 = 약 8,970만이 상한, 100명 목표는 앵콜 포함인지 <b>확인 필요</b> ② 결제 전 필수(노션 메모): 통신판매업 신고 '준비 중' 표기·판매자 정보·수강료 259/299 확정·환불 기준 — 12/14 신청 페이지 전에 법인 명의 결제 경로(필터 2)·세무사 확인 지점 그대로 · <b>12/14 06:41 기준</b>: 12/13(일) 노션 상태 변화 0건 — 12/13 기한 P0(주제 고르기·공지 자료·신청 60 → 150 목표·강사 후보 4명 연락·본론 뒤집기·v3·환불 규정·단비페이 등 19건) 전부 시작 전/진행 중 그대로, 신청 수·결과 기록 없음 · 12/14(월) 기한: 판매 구간 확정(메이븐님과)·신청 페이지 /apply·결제 테스트 1건+옛 수강생 265만 정리·법인 공동인증서 10:20·리허설 23:00(c56a95ef73ef — 12/16 변경 반영 여부 <b>확인 필요</b>)·계약서 설명 페이지(P1) · 12/13 툴박스 완료 1건: 무료 라이브 오늘의 혜택 12/13 '12~2월 겨울 유망주 키워드 100'(PDF 7쪽·미리보기 카드 3장) · 라이브 D-2 — 법인 명의 결제 경로·세무사 확인 지점 그대로 · <b>12/15 06:41 기준</b>: 12/14(월) 기한 8건(판매 구간 확정 eff969e6fc90 · 신청 페이지 /apply cc6fb2a40fcf · 결제 테스트+265만 ecd1a165f1e6 · 법인 공동인증서 e51aa93763b9 · 리허설 23:00 c56a95ef73ef · 모집 공지 4회 d876e8ad2b4c · 계약서 설명 페이지 c5ce8d9cc4ee · 1차 마감 d8318469421e) 노션 전부 시작 전/진행 중 그대로 — 결과·신청 수 기록 없음 · 12/14 새 항목: 수요일 라이브 1교시(뷰셀 리셀) 강의안 재구축(f7e516385a07, 12/15 P0 진행 중) · 12/15(화) 기한 4건: 1회차 강의안(c5a2bb9bafad)·6주 소개 페이지(dbf196ff91d1)·소개 파트너 10%(ec5568c80305)·신청 수 500/250 판단(d2f16f3a3fcc) · <b>12/16 라이브 D-1</b> — 결제 경로(법인 계좌·PG) 확정 기록 아직 없음(필터 2) · <b>12/16 06:41 기준</b>: <b>12/16(수) 뷰셀×멘토루크 무료 라이브</b>(계획: 22:00 가격 공개 · 299만 단일가 · 정원 30명 · 12/18(금) 자정 마감 · 앵콜 12/17·12/18 · 1회차 12/19) · 12/15(화) 기한 5건(1회차 강의안 c5a2bb9bafad · 6주 소개 페이지 dbf196ff91d1 · 소개 파트너 10% ec5568c80305 · 신청 수 500/250 판단 d2f16f3a3fcc · 라이브 1교시 강의안 재구축 f7e516385a07) 노션 시작 전/진행 중 그대로 — 신청 수·결과 기록 없음, 12/14 기한 8건도 그대로(사흘째) · 12/15 툴박스 완료 5건 중 라이브 준비 4건: 1교시 강의안 페이지 /viewcell-luke/deck-1 46장(발표자 메모·대본/발표 화면, 남은 것: 9번 기준 숫자·32~34번 시연 화면) · 통이미지 판(뷰셀 4기 캔바 원본 270쪽, 세일즈 파트 제안 233~270쪽 루크 확인 대기) · 캔바 4기 발표자 메모 213장+【확인】【겨울】【연결】 표시 16장 · 오늘의 혜택 12/15 '온라인 판매의 민낯'(루크 실패 10가지, 카드 14장+전자책 25쪽) · 결제 경로(법인 계좌·PG) 확정 기록 여전히 없음(필터 2) — 라이브 뒤 결제가 개인 계좌(단비페이)로 잡히면 법인 매출 0 · <b>12/17 06:41 기준</b>: <b>12/16(수) 라이브 진행 여부·참석 수·22:00 가격 공개 뒤 결제 수·결제 경로(개인/법인) 기록 없음</b>(플라우드에 라이브 녹음 없음, 노션 결과 항목 없음 — 확인 필요) · 12/16 당일 등록 P0 4건(2교시 강의안 f91e36b818e7 · 2교시 v3 edd1947bd67a · 3교시 세일즈 faa53188a1d8 · 결제 상세페이지 c34fcae50a20) 전부 진행 중 그대로 · 12/16 툴박스 완료 11건: 2교시 deck-2 56장 → v3 60장(도식·캡처·영상) · 3교시 deck-3 27장 + 1교시 참석자 혜택 장 · 집중반(10명 한정) 3장 + 6주 과정 결제 페이지(11:28 링크 공개) · 6주 일정 매주 토 14시 12/19~1/23 · 3교시 새 디자인 · 발표 화면 새 창 · 캡처 자리 채움 — 짚을 것: [결정] 정원 30명과 '집중반 10명 한정' 관계 기록 없음(확인 필요) · 12/15 기한 5건(c5a2bb9bafad·dbf196ff91d1·ec5568c80305·d2f16f3a3fcc·f7e516385a07) 나흘째 시작 전/진행 중, 12/14 기한 8건도 그대로 · 결제 경로(법인 계좌·PG) 확정 기록 여전히 없음(필터 2) · 앵콜 12/17·12/18 공지 기록 없음 · <b>12/18 06:41 기준</b>: 줄기 ② 12/16 라이브 끝 → 앵콜 12/17·12/18, 결제 마감 안내 12/17 23:59(289만 원 표기, 확인 필요) — 결제 수·입금 기록 없음, 후속은 12/17 등록 P0 5건(위 줄) · 줄기 ①·③ 노션 상태 변화 없음(1만 원 전자책 12/10 P1 시작 전 그대로) · <b>12/19 06:41 기준</b>: 줄기 ② 결제 마감(12/18 자정) 지남 — 결제 수·입금·결제 경로 기록 없음(위 줄) · <b>새 줄기 후보</b>: 월 500만 원 사무실 자리 상품 3명 한정, 12월 안 오픈(ec231792a8b5, 12/21 P0 진행 중, 목표 L2 반복매출 — 공방 /desk 「1월 사무실 동행 (3자리)」 상품 페이지·관리 화면 12/18 완료 보고) → 3명 차면 월 1,500만 반복매출(필터 4 통과), 결제가 법인인지 기록 없음(필터 2) · 줄기 ①·③ 노션 상태 변화 없음 · <b>12/21 06:41 기준</b>: 12/20(일) 주간 정리로 미완료+기한 보류 494 → 518건(+24) — 12/14 1차 마감 상담 주간(d8318469421e)·스월백 VOD(f0706147c59a)·고객 점수표(d2d12c3153f8)·인테리어 선정(ff69ad0370d4)·2교시 강의안(f91e36b818e7) 등 일정에 있던 19건 보류 → 뺌 · 12월 현금 줄기 중 남은 미완료: 연말특별반(6주 과정) 결제 수 확인·정산 확정(12/27 P0) · 사무실 자리 상품 공방 페이지(ec231792a8b5 12/21 P0 진행 중 — 기한일, 12/18 /desk 페이지 보고로 사실상 배포됐는데 노션 완료 처리 안 됨) · 12/20 신설 현금 후보: 컨설팅권 1·2시간 상품(fb2c2c983ffb 12/31 P1) · 미라클 모닝 10일(c1d4b5747efb 12/27 P0, 목표 L2 반복매출) · 주간 매출왕 상금 주 50만(d79fcbe639ea — 비용, 1월 4주 시험) · 도매 소싱 프로그램(f4d54924ff99 12/19 P0) 진행 중 그대로 — 12/19 수강생 전용 받기 메뉴 완료 보고가 있어 완료 처리 대상으로 보임 · <b>12/22 06:41 기준</b>: 사무실 자리 상품(ec231792a8b5) 12/21 기한 지남 — 노션 진행 중 그대로(완료 처리 여부 <b>확인 필요</b>) · 도매 소싱 프로그램(f4d54924ff99) 진행 중 그대로 · 보류 518건 변동 없음 · 12/21 등록 현금 후보: 키티티 토탈샵 현수막 '전 시술 30%' 문구·조건 결정(df7dd5bc74bd 12/27 P0, 목표 월 3000~5000만 구조 — 1월 회원권 선판매와 충돌 여부) · <b>12/23 06:41 기준</b>: 사무실 자리 상품(ec231792a8b5) 12/21 기한 이틀 지남 — 진행 중 그대로 · 도매 소싱 프로그램(f4d54924ff99) 진행 중 그대로 · 12/22 등록 현금 줄기: 세무사에게 1/25 부가세 납부 예상액(cbe11da2084d 12/27 P0 — 정산금 배분 전 세금 분리) · 연내 VOD 1개·전자책 1개 원크루 사이트 판매 시작(d0d63d8b20dc 12/27 P0) · 가을 대표님 런칭 정산 배분율 확인(e24aa1d9c330 12/27 P0) · 보류 518건 변동 없음 · <b>12/24 06:41 기준</b>: 사무실 자리 상품(ec231792a8b5) 12/21 기한 사흘 지남 — 진행 중 그대로 · 도매 소싱 프로그램(f4d54924ff99) 진행 중 그대로 · 법인 명의 결제 수단(f0f98820d636 12/24 P0) 기한일 · 이○○ 대표님 잔금 2건(c79be24caa52 P0·f81b7d70d343 P1) 12/23 기한 지남 · 12/27 P0 현금 줄기(부가세 예상액 cbe11da2084d·VOD/전자책 판매 d0d63d8b20dc·정산 배분율 e24aa1d9c330·정산 확정 d783d253df06) 전부 시작 전 · 보류 518건 변동 없음 · <b>12/25 06:41 기준</b>: 사무실 자리 상품(ec231792a8b5) 12/21 기한 나흘 지남 — 진행 중 그대로 · 도매 소싱 프로그램(f4d54924ff99) 진행 중 그대로 · 법인 명의 결제 수단(f0f98820d636 12/24 P0) 기한 지남 · 12/24 [실적] 연말특별반 31건 → 12월 현금의 가장 큰 줄기가 숫자로 기록됨(금액은 노션에만) · 받을 돈 3건(메이븐님 차액 d6a8d35e76bd·합계 c9246d1ef24a · 뷰셀님 카페24 정산 e55b6ba802d1) 12/27 P0 — 입금일 미확정 · 12/27 P0 기존 현금 줄기(부가세 예상액·VOD/전자책·정산 배분율·정산 확정) 전부 시작 전 · 보류 518건 변동 없음 · <b>12/26 06:41 기준</b>: 12/27 P0 현금 줄기(정산 4건·부가세 예상액·VOD/전자책·정산 배분율·정산 확정·키티티 지원 조건) 전부 시작 전 · 12/25 새 P0 '통장 잔액 중 주인 있는 돈 적기 → 고금리 대출 상환 여부'(f8100a0ca335 12/31, 목표 L5~L7) — 부가세 1/25·파트너 정산 몫을 먼저 빼야 자유 현금이 나옴, 금액은 노션에만 · 맥북 법인 구매 기한 12/27 → 12/28 · <b>12/27 06:41 기준</b>: 12/27 P0 현금 줄기(정산 3건+정산 확정·부가세 예상액·VOD/전자책·정산 배분율·키티티 지원 조건) 전부 시작 전 — 기한 12/27 · 맥북 법인 구매 12/28 · 12/27 주간 정리로 1만 원 전자책 첫 상품(c17be9df5934 12/10)·카톡 비서(f58aaa5b6fee) 보류 · 새 [결정 필요] 박○○ 대표님 원크루 결제는 1월 현금에서 제외(c85aab7a752a) — 1월 들어올 돈 계획에서 가장 큰 미확정 입금이 빠짐 · <b>12/28 06:41 기준</b>: 12/27 P0 현금 줄기(정산 3건+정산 확정·가을 배분율·VOD 1개 판매 d0d63d8b20dc·미라클 모닝 c1d4b5747efb·부가세 예상액 cbe11da2084d) 전부 기한 하루 지남, 노션 상태 변화 0건 · 12월 마지막 나흘(12/28~12/31) · 12/29 06:41 기준: 12월 남은 사흘(12/29~12/31) — 12/27 P0 현금 줄기 전부 시작 전, 12/28 기한 3건(맥북 법인 구매 c706a5d69d1c·스튜디오 난 단체 대화방 d774ab173c12·박○○ 대표님 페이지 발행 ef9212c078fe) 완료 기록 없음 · 12/28 새 P0 잔금 이체(e9bc9358ccee 진행 중 — 어떤 건의 잔금인지 노션에 없음, 금액은 노션에) · 12/30 06:41 기준: 12월 남은 이틀(12/30~12/31) — 12/27 P0 현금 줄기 전부 시작 전, 12/28 기한 3건(맥북 법인 구매 c706a5d69d1c·스튜디오 난 단체 대화방 d774ab173c12·박○○ 대표님 페이지 발행 ef9212c078fe) 이틀 지남, 완료 기록 없음 · 잔금 이체(e9bc9358ccee 12/28 P0) 노션 진행 중 그대로 — 완료 여부 <b>확인 필요</b> · 12/31 P0 통장 묶인 돈 적기·고금리 대출 상환 결정(f8100a0ca335) 시작 전 · 12/31 06:41 기준: 12월 마지막 날 — 12/27 P0 현금 줄기 전부 시작 전, 12/28 기한 3건(맥북 법인 구매 c706a5d69d1c·스튜디오 난 단체 대화방 d774ab173c12·박○○ 대표님 페이지 발행 ef9212c078fe) 사흘 지남, 완료 기록 없음 · 잔금 이체(e9bc9358ccee 12/28 P0) 노션 진행 중 그대로 — 완료 여부 <b>확인 필요</b> · 12/31 P0 통장 묶인 돈 적기·고금리 대출 상환 결정(f8100a0ca335) 기한 당일, 시작 전 · 1/1 실행에서 12월 현금 줄기 마감 정리 예정 · <b>1/1 06:41 기준 — 12월 마감 정리</b>: 12월이 끝났으나 12월 현금 3줄기의 결과(특강·라이브·연말특별반 정산) 기록은 [실적] 31건(c954825f93fc) 외에 없음, 금액은 노션에 · 12/27 P0 현금 줄기 전부 시작 전인 채 12월 종료, 12/28 기한 3건(맥북 법인 구매 c706a5d69d1c·스튜디오 난 단체 대화방 d774ab173c12·박○○ 대표님 페이지 발행 ef9212c078fe) 나흘 지남, 완료 기록 없음 · 잔금 이체(e9bc9358ccee 12/28 P0) 노션 진행 중 그대로 — 완료 여부 <b>확인 필요</b> · 통장 묶인 돈 적기·고금리 대출 상환 결정(f8100a0ca335 12/31 P0) 기한 하루 지남, 시작 전 · 이 줄은 기록용으로 두고 1월 현금은 '1월 현금 계획 다시 짜기'(c85aab7a752a 1/3 P0)로 이어짐 — 끝난 항목은 노션에서 완료로 바꾸면 일정에서 빠짐 · 1/2 06:41 기준(기록용): 1/1 노션 변화 0건 — 잔금 이체(e9bc9358ccee 12/28 P0) 진행 중 그대로(<b>확인 필요</b>) · 통장 묶인 돈 적기·고금리 대출 상환 결정(f8100a0ca335 12/31 P0) 기한 이틀 지남, 시작 전 · 12/28 기한 3건 닷새 지남, 완료 기록 없음</div></li>
    <li data-n="https://app.notion.com/p/4300cf8fea0481e68eadf47d396ce3d4"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">강사 런칭(12/8 [결정], 노션 프로젝트 없음) — 계약금 1천만 · 최종수익 6:4(강사 6) · 지원 12가지 · 1회차 수익 없으면 전액 환불 → 계약서 조항 정리(수익 정의·환불 조건·계약 기간·강사 의무) 후 변호사 확인(12/13 P0) · 소개 페이지(원크루 사이트, 통화하는 분께 링크용 — 12/8 직접 보고 완료, 노션 진행 중) · 12/7 특강 CTA(계약금 1,000만+6:4)와 같은 조건</div><div class="m">12/8 노션 등록 3건(목표 L1) · 11/24 등록 '강사 모집 설계 검토'(ccd34aee47b5, 11/30 P1 기한 지남)와 같은 뿌리 — 끝났으면 완료 처리 · 플라우드 12/8 상담: 신규 1명이 2027 상반기 강의 런칭 목표(계약·결제 전 미확정) · <b>짚을 것</b>: '1회차 수익 없으면 전액 환불'이면 계약금 1천만은 받아도 확정 매출이 아님(환불 충당 필요) — 수익 정의(매출/순수익·광고비 차감)와 환불 발생 조건을 계약서에 숫자로, 세무사(선수금 처리)·변호사 확인 지점 · 지원 12가지 목록은 노션에 없음 <b>확인 필요</b> · <b>12/13 06:41 기준</b>: 강사 런칭 3종 페이지(①혜택·과정·수익 ②비용·정산·환불 ③강사 교육자료 크루 전용, 12/11 P0 진행 중 — 12/9 직접 보고 3건: 안내 세 부분 배포·아홉 가지 수정·문장 세 곳 + 계약 전 안내 문장) · 계약서 조항→변호사(12/13) 노션 시작 전 그대로 · <b>플라우드 12/9 박태경 대표님 2세션(59분+37분)</b>: 박태경 대표님 강사 런칭 2027년 2월 중순~말 출시 목표(1월 초 구성 논의 → 1월 촬영 · 온라인/서울 오프라인/집중 케어반 약 10명·상품 300개·약 500만 수준 구상 · 계약금 과거 약 1,000만은 참고) → 노션 새 항목 3건(런칭 준비 1/9 P1 추정 · 1:1 케어 모집 12/14~20 P1 · 12/9 세션 후속 12/16 P1) · 루크 계획 발언: 강사 런칭은 한 달에 한두 명씩, 강의 수익 모델을 2~3년 내 정착·이전 → 강사 런칭 파이프라인 = 정복녀 대표님(12월 말, 12/28 마곡 라이브 언급 — 확인 필요) + 박태경 대표님(2027/2) · 필터 기준으로는 같은 엔진(강사 런칭 반복)이라 새 불씨 아님 — 단, 계약금·6:4·환불 조건이 두 번째 강사에게도 같은지 서면으로 · <b>12/13 06:41 기준</b>: 12/10 등록 <b>원크루 → 강사 런칭 전환 조건 정하기</b>(계약금·6:4·환불 보장 적용 여부, 런칭 전 통과 기준, 동시 진행 인원 — 12/13 P0) · <b>셀피티 강사 계약서 확인</b>(독점·경업금지 조항이 자체 강의와 부딪히는지 + 가을님 강의안 수정, 12/13 P0 — 12/10 [결정] 자체 강의 진행과 직결, 변호사 확인 지점) · 12/10 신규 문의 상담에서 상담자 본인 전문 분야 강의 런칭 2027년 3~4월 구상(강사 런칭 파이프라인 세 번째 후보, 1월 참여 희망 — 확인 필요) · 계약서 조항→변호사(12/13)·3종 페이지(12/11 진행 중) 노션 그대로 · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: 12/11 <b>강사 공개 모집 페이지 /instructor/recruit 배포</b>(직접 보고 4건 — 매출로만 셈·기준 1,000만·수익부터·제목 '제2의 뷰셀을 찾습니다', 노션 12/11 P0 진행 중) + 수강생 공지 · 12/12 07시 열람 약 65(카톡 인앱 48)·제출 시도 0·원크루 안내 클릭 12 → 클릭한 4명 개별 연락(12/13 P0) · 매출 높은 수강생 10명 직접 연락(12/13 진행 중) · 12/12 직접 보고: 기기별 열람 기록(다시 온 횟수·읽은 시간·어디까지) · <b>짚을 것</b>: 열람 65 대비 지원 0 — 노션 메모대로 지원서 문턱(문항 수·계약금 1,000만 노출 시점) 점검이 먼저, 전환 조건(e3ab06eea497)·셀피티 계약서(f686bd5e0d46)·계약서 변호사(이 줄) 12/13 P0 시작 전 그대로 · <b>12/14 06:41 기준</b>: 12/13 기한 4건(후보 4명 연락 c64488b6e98b · 전환 조건 e3ab06eea497 · 셀피티 계약서 f686bd5e0d46 · 계약서 변호사 확인(이 줄)) 노션 시작 전 그대로 — 결과 기록 없음, 지원 0 그대로인지 기록 없음 · <b>12/15 06:41 기준</b>: 12/13 기한 4건 변화 없음(시작 전 그대로), 12/14 등록 항목 없음 — 지원 0 그대로인지 기록 없음 · <b>12/16 06:41 기준</b>: 12/13 기한 4건 변화 없음(시작 전 그대로, 사흘째), 12/15 등록 항목 없음 — 지원 0 그대로인지 기록 없음 · <b>12/17 06:41 기준</b>: 12/13 기한 4건 변화 없음(시작 전 그대로, 나흘째) · 12/16 등록 항목 없음 — 지원 0 그대로인지 기록 없음 · 박태경 대표님 12/16 16:02 원크루 세션(52분)은 연관 상품·상세페이지·상품 등록 확대가 전부 대표님 몫, 강사 런칭 언급 없음 · <b>12/19 06:41 기준</b>: 12/13 기한 4건 변화 없음(시작 전 그대로, 엿새째) · 12/17·12/18 등록 항목 없음 — 지원 0 그대로인지 기록 없음 · <b>12/21 06:41 기준</b>: 12/13 기한 4건 여드레째 시작 전 · 12/20 등록 [결정 필요] 2027 전략 축(납품을 강사·스탭·프로그램으로, e6a0e0f668dd 12/31 P1)과 2027 연간 계획 페이지의 '강사 10명' 방향이 이 줄의 상위 결정 · 영상 담당 직원 1명 채용(fb87369bb2f6 1/10 P1) 신설 · <b>12/22 06:41 기준</b>: 12/13 기한 4건 아흐레째 시작 전 · 12/21 등록 항목 없음 · <b>12/23 06:41 기준</b>: 12/13 기한 4건 열흘째 시작 전 · 12/22 등록 2건: 가을 대표님 런칭 정산 배분율 확인 — 8%인지 18%인지(e24aa1d9c330 12/27 P0, 1월 입금액 계산 — <a href="gaeul-contract/">계약서 검토</a>의 8%와 대조) · 가을님 대본 쓰기 12/28 라이브·1/3 런칭용(c50ac121de4b 12/22 P0 진행 중, 기한일 지남) · <b>12/24 06:41 기준</b>: 12/13 기한 4건 열하루째 시작 전 · 가을님 대본(c50ac121de4b 12/22 P0) 진행 중 그대로 · 플라우드 12/23 박태경 대표님 13회차 통화(114분): 강사 런칭은 2월 광고 촬영·계약 일정과 다른 강의자 런칭이 겹쳐 <b>2월 말~3월 잠정(확정 아님)</b>, 당분간 매출·수익 우선·하루 1~2시간 강의 준비 · 강의 콘셉트(다른 강의자 라이브 참고하되 다른 결)·커리큘럼(수동→반자동→자동 vs 자동 중심)·오프라인 교육(토요일·설치 실습) 안건 → 노션 교육 운영 규칙(ed6fea7d8f64 12/31 P1) · 기존 1/9 항목(f339647bca81)의 '2월 중순~말 출시'는 <b>확인 필요</b> · 12/22 업무 회의: 가을님 1월 강의안 준비는 가을님 몫 · <b>12/25 06:41 기준</b>: 12/13 기한 4건 열이틀째 시작 전 · 가을님 대본(c50ac121de4b 12/22 P0) 진행 중 그대로 · 정산 배분율 확인(e24aa1d9c330 12/27 P0) 시작 전 · 12/24 등록 없음 · <b>12/26 06:41 기준</b>: 12/25 완료 '루크 6기 강의안 템플릿 링크 46개 정리(4주·1,815장)' 프로젝트 문서 저장(d73b19cd5828, 목표 L3) + 새 항목 '6기 강의안 넘기기 전 사용 범위 글로 남기기'(c360645739cc 12/31 P1) — 강의안이 계약 없이 퍼지지 않게 · 가을님 대본(12/22 P0) 진행 중 그대로 · 정산 배분율 확인(12/27 P0) 시작 전 · <b>12/27 06:41 기준</b>: 가을 대표님 런칭 정산 배분율 확인(e24aa1d9c330 12/27 P0) 12/27 기한, 시작 전 · 가을님 대본(c50ac121de4b 12/22 P0) 진행 중 그대로 · 12/27 주간 정리로 박태경 런칭 준비(f339647bca81 1/9)·도매 런칭 구성(ea426b2a2b42)·상급자 포지셔닝(ed982b98190c)·정복녀 PPT 사진·혜택·읽어 주기(dc739ead1a2a·c334bb92ce9f·c1c507c6f190) 보류 — 박태경 대표 런칭 2월 말~3월 일정은 열린 항목이 없어짐(<b>확인 필요</b>) · <b>12/28 06:41 기준</b>: 가을 대표님 런칭 정산 배분율 확인(e24aa1d9c330 12/27 P0) 기한 하루 지남, 시작 전 · 가을님 대본(c50ac121de4b 12/22 P0 진행 중) — 12/28 라이브 당일, 완료 기록 없음 · 6기 강의안 사용 범위(c360645739cc 12/31 P1) 시작 전 · 12/29 06:41 기준: 가을님 대본(c50ac121de4b) 12/28 라이브 지남 — 노션 진행 중 그대로, 라이브 진행·결과 기록 없음(<b>확인 필요</b>) · 배분율 확인(e24aa1d9c330 12/27 P0) 시작 전 · 12/30 06:41 기준: 가을님 대본(c50ac121de4b) 노션 진행 중 그대로 — 12/28 라이브 결과 기록 없음(<b>확인 필요</b>) · 배분율 확인(e24aa1d9c330 12/27 P0) 사흘 지남, 시작 전 · 6기 강의안 사용 범위(c360645739cc 12/31 P1) 기한 하루 전, 시작 전 · 12/31 06:41 기준: 가을님 대본(c50ac121de4b) 노션 진행 중 그대로 — 12/28 라이브 결과 기록 없음(<b>확인 필요</b>) · 배분율 확인(e24aa1d9c330 12/27 P0) 나흘 지남, 시작 전 · 6기 강의안 사용 범위(c360645739cc 12/31 P1) 기한 당일, 시작 전 · 1/3 런칭 사흘 전 · 1/1 06:41 기준: 가을님 대본(c50ac121de4b) 노션 진행 중 그대로 — 12/28 라이브 결과 기록 없음(<b>확인 필요</b>) · 배분율 확인(e24aa1d9c330 12/27 P0) 닷새 지남, 시작 전 · 6기 강의안 사용 범위(c360645739cc 12/31 P1) 기한 하루 지남, 시작 전 · 1/3 런칭 이틀 전 — 런칭 준비 완료 기록 없음 · 1/2 06:41 기준: 가을님 대본(c50ac121de4b) 노션 진행 중 그대로 — 12/28 라이브 결과 기록 없음(<b>확인 필요</b>) · 배분율 확인(e24aa1d9c330 12/27 P0) 엿새 지남, 시작 전 · 6기 강의안 사용 범위(c360645739cc 12/31 P1) 이틀 지남, 시작 전 · <b>1/3 런칭 하루 전</b> — 런칭 준비 완료 기록 없음, 1/1 노션 변화 0건</div></li>
    <li data-n="https://app.notion.com/p/4280cf8fea048122ba8ecbaafe99ad92"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">12/7(월) 고부가가치 특강(밤 9시로 앞당겨 진행 — 직접 보고) — 강사 모집·원크루 전환 이벤트(11/30 [결정], 1차 마감 12/14) — 11/30 소개·신청 페이지 오픈(진행 중) → 12/1~12/2 온도표 순서표 12명 개인 초대 → 12/1~12/6 무료 자료 6종 매일 발송 → 12/5 강사 모집 1주차 준비(수요 조사·매출 인증·강의업체 2~3곳 사전 확인·계약서 초안 — 세무사·변호사 확인) + 온도표 규칙 수정 → 12/6 강의안·가치 스택·상담 QR 완성·리허설 → 12/6 밤 진행 여부 점검(강의업체 합의·매출 인증 3건·신청 60+) → 12/7 특강 → 상담 주간 → 12/14 1차 마감(결제는 법인 계좌)</div><div class="m">11/30 채팅 '특강 일정 기획'·'온도표 1주 분석' 노션 등록(프로젝트 '12/7 고부가가치 특강', 목표 L1 법인 매출·이익 확보, 담당 루크 — 1주차 준비 항목은 프로젝트·담당 없음) · CTA: 원크루 3,500만(일십백천 + 강사 런칭 1,000 + 모든 강의 + 평생 1:1) / 강사 런칭 1,000만(6:4 동일), CTA 3번 + 15분 상담 QR · 기대: 신청 120명·월매출 응답 60명 → 상담 6건·결제 2건 · 11/24 P1 '강사 모집 설계 검토'(11/30 기한 지남, 시작 전)의 후속 · 강의업체 합의는 [보류](지금은 안 정함) — 12/6 점검 기준 '강의업체 합의'와 충돌, <b>확인 필요</b> · 15분 상담 단추 위치·문구는 툴박스 루크 몫 · <b>12/1 직접 보고 6건</b>(16:11~24:01, 모두 완료·막힘 0): 12/7 워크숍 문구 교체 · 신청서 세 문항 교체 · 신청서 Q2 교체 · 워크숍 화면을 행사 페이지로 · 타임테이블 교체 · 연사 소개 줄 — 소개·신청 페이지 오픈 항목(11/30)은 노션 진행 중 그대로 · <b>12/2 06:41 기준</b> 온도표 12명 개인 초대(12/2 기한) 노션 시작 전, 무료 자료 12/1 첫 발송 여부 기록 없음(<b>확인 필요</b>) · <b>12/2</b> 직접 보고 5건: 사전 키트·이름 칸 삭제+단톡방 자동 연결 · 제목 '고부가가치 설계 워크숍'으로 변경+무료 상담 신청 추가 · 무료 교육자료 개론 → 해금 자료 4개 · 개론→해금 대응표 보고(확인 대기) · 자주 묻는 질문 구간 뺌(막힘 0) · 12/2 채팅 노션 등록 P0 3건: 개론+해금 4종 오픈(12/3 — 무료 자료 6종 매일 발송 항목은 보류로 대체) · 11/23 특강 롱폼 편집·업로드+해금 클립 3개(12/4) · 무료 1:1 상담 맞춤 결과지 틀(12/6, [결정] 신청서에 무료 상담 신청 추가) · <b>12/3 06:41 기준</b> 온도표 12명 개인 초대(12/2 기한)·소개·신청 페이지 오픈(11/30)·개론·해금 오픈(12/3) 노션 미완료 그대로, 신청 수 기록 없음 확인 필요 · <b>12/4 06:41 기준</b> 12/3 기한 개론·해금 자료 오픈(직접 보고로는 완성)·12/2 온도표 12명 개인 초대·11/30 소개·신청 페이지 오픈 모두 노션 미완료 그대로, 12/4 기한 롱폼 편집·업로드 시작 전, 신청 수 기록 없음 확인 필요 · 12/3 노션 새 항목·직접 보고·녹음 0 · <b>12/4</b> 직접 보고 4건: 워크숍 단톡방 참여코드 팝업 · 강의안 화면별 목차 73장 보고(확인 대기, 초안 12/5 저녁까지) · 라이브 강의안 76화면+발표자 창+CTA 상담 링크 배포 · 무료 교육자료에 11/23 특강 영상 4편 연결(2~4편은 12/4·12/5·12/6 저녁 8시 예약 공개) — 막힘 0 · 12/4 노션: 공방 '(전)수강생' 등급 + 옛 수강생 약 100명에게 1편 영상·워크숍 초대 발송(12/5 P0 · 첫 화면 단추 3개 시즌2 강의/워크숍/무료 상담, 이용 기간·환불 규정·할인 마감일 확정 필요) · 미신청 회원 하루 한 번 팝업(완료) · 다마고치 신청자 5명도 워크숍 초대 · <b>12/13 06:41 기준</b> 12/4 기한 롱폼 편집·업로드 노션 시작 전(영상 4편 연결 보고로 보아 끝난 일일 수 있음 — 완료 처리 확인), 개론·해금 오픈(12/3)·온도표 개인 초대(12/2)·소개·신청 페이지 오픈(11/30) 노션 미완료 그대로, 신청 수 기록 없음 · <b>12/8 06:41 기준(특강 다음 날)</b> 12/5 기한 (전)수강생 약 100명 초대 발송·강사 모집 1주차 준비·온도표 규칙 수정 노션 미완료, 12/6 강의안·리허설·맞춤 결과지 틀 시작 전/진행 중 — 진행 여부 점검 기준 충족·신청 수 기록 없음 <b>확인 필요</b> · 12/5 직접 보고는 키티티 카페 3건뿐(특강 관련 0) · <b>12/6 노션 주간 정리</b>: 12/7 특강 항목은 보류 없이 그대로 · <b>12/7(월) 특강 진행 — 시작을 밤 10시에서 9시로 앞당김(직접 보고 13건: 방송본 68 → 197화면, 세션별 1순위 건너뛰기 차례, 강사 자격 '월 매출 1천만 이상', 상담 신청 마감 12/9(수) 자정, 21:10 신청 완료 화면에 특강 참석 링크 배포)</b> — 12/13 06:41 기준 참석·상담 신청·결제 수 기록 없음, 12/5·12/6 기한 준비 항목은 노션 미완료 그대로(끝났으면 완료 처리) <b>확인 필요</b> · <b>[결정] 12월 수익 줄기(12/7)</b>: ① 12/7 특강 → 12/8~12/9 무료 상담 → 원크루·강사 런칭·시즌2 ② 12/15(화) 뷰셀 무료 특강(메이븐님 공동) ③ 매일 소액 판매(1만 원 전자책, 12/10 시작) — 평가 기준은 12월 현금(부족액 500만~1,500만) · 12/6 회의(35분): 1월 정산 결과 확인 뒤 기존 DB·오픈채팅 문의자 대상 자체 특강(2/10 정산 확인 → 그 주 주말) 구상 → 노션 새 항목 1건(2/10 P1) · <b>12/8 후속</b>: 직접 보고 5건(상담 전 질문지 — 원크루·강사·리셀 마진 유형별 · 문의자별 개인 링크 · 링크 주소 보이게 · 답 조회 · 강사 런칭 소개 페이지, 모두 완료) + 노션 12/8 등록 6건(공방 다시보기 팝업·마이페이지 소개 연결 12/9 · 질문지+문의 11건 통화 12/9 진행 중 · 강사 런칭 소개 페이지 12/8 진행 중 · <b>[결정] 강사 런칭 조건: 계약금 1천만·최종수익 6:4(강사 6)·지원 12가지·1회차 수익 없으면 전액 환불</b> · 계약서 조항 정리 → 변호사 확인 12/13 · 원크루 신규 1명 계약서·검토 중 1명 답변 12/9) · 플라우드 12/8 상담 2건: 신규 1명(이○○ 대표님, 전업 셀러 — 쿠팡·네이버) 합류 의사 → 계약서 12/9 발송·분납 협의, 2027 상반기 강의 런칭 목표 / 1명(정○○ 대표님, 온라인 판매 2개월 차·태국 연계 사업 관심) 하루 검토 뒤 메시지 회신 — 금액 조정 안내는 금액 적지 않음 · 통화 중 '그날 여덟 번째 상담' 발언(문의 11건 중) · 12/9 06:41 기준 결제 수 0 기록(계약·결제 전 미확정) · <b>12/13 06:41 기준</b>: 검토 중 1명 → [결정] 이번에 합류하지 않음(12/9 답변, 완료 처리) · 신규 1명 계약서 발송·분납(12/9 P0)·문의 11건 통화(12/9 P0 진행 중) 노션 그대로 · 12/9 직접 보고 15건: 원크루 안내 페이지 12건(비용·납부·계산서 화면 · 이득인 이유 5 · 임원 월급 비교 · 마지막 화면 초대 · 가입 신청+긴급 알림 · 신청 2건 연락 완료 표시 · 상담 들어온 수강생 활동 분석 · 크루 자료실 12/8 첫 상담 두 분 교육자료 · 계약 전 안내 문장) + 강사 런칭 안내 3건 + 무료 전자책 모음 2건 — 모두 완료, 막힘 0 · 신규 문의 1명 통화 12/10 08:00(노션 12/9 등록, 통화 전 안내·질문지 발송) · 결제 수·금액 기록 없음 · <b>12/13 06:41 기준</b>: 신규 문의 1명 통화 12/10 08:40 진행(39분, 완료 처리) → 1월 참여 희망 → <b>1월 예약 1명 안내 자료 발송+금액 3,000만·납부 시점 글로 확인(12/11 P0)</b> · <b>신규 1명 OT 12/11 09:00 + 100문 100답 개인 페이지(12/11 직접 보고로 배포) / 1월 예약 1명 계약서 발송(12/11 P0 진행 중)</b> · <b>신규 1명 잔금 2,000만 입금 확인(12/23 P1 진행 중 — 1차 1,000만 결제 시작)</b> → 12/7 특강 → 상담 → 결제로 이어진 첫 기록 · 12/11 직접 보고 2건(크루 자료실 첫 상담 교육자료 한 곳 추가 · 100문 100답 페이지) · 12/9 등록 신규 1명 계약서·분납(fdec33154f23)·문의 11건 통화(dafbc2bb70a6)·안내 페이지(cbc12d7ed38d) 노션 그대로 — 결제 시작됐으니 완료 처리 대상 · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: 12/11 09:49 신규 1명 OT 진행(플라우드 48분 — 잔디 설치·운영 방 초대, 교육자료는 크루 자료실·일상 질문은 잔디) → <b>정기 코칭 매주 수 11~13시, 1회차 12/16</b>(노션 12/12 실행 등록, P1) · 12/11 직접 보고: 크루원 로그인 연결 · OT 교육자료(여덟 단계+보충)·그림 채움 · 크루 교육자료 네 편(11~12월 통화) · 상담 자료 '강의 로드맵과 수익화 전략' · 계약서 쉽게 읽기 /contract(원본 그림+원문) · 12/12: 원크루 심화 16 '화장품 제조업 1인 등록' · 라이브 출연 안내 페이지 · 12/11 등록 계약서 설명 페이지(12/14 P1) · 1월 예약 1명 안내(c2dbdcb8af58)·공방 소개 페이지(efc69b20a286)·OT·계약서 발송(e30c0f74a7ac) 노션 그대로 — 끝났으면 완료 처리 대상 · <b>12/14 06:41 기준</b>: 12/13 노션 변화 없음 — 12/14(월) 1차 마감(d8318469421e P1, 결제는 법인 계좌) 당일 · 12/9·12/11 기한 지난 항목(계약서·분납·문의 통화·안내 페이지·OT·1월 예약 안내) 완료 처리 대상 그대로 · <b>12/15 06:41 기준</b>: 12/14(월) 1차 마감(d8318469421e P1) 결과·결제 수 기록 없음, 노션 시작 전 그대로 · 12/9·12/11 기한 지난 항목 완료 처리 대상 그대로 · <b>12/16 06:41 기준</b>: 12/14(월) 1차 마감(d8318469421e P1) 결과·결제 수 기록 없음(이틀째) · <b>12/16(수) 11~13시 이○○ 대표님(신규 크루) 정기 코칭 1회차</b>(dacf6fad4c10 P1) 당일 — 사전 준비(OT 정리·자료실 업로드·열람 제한 풀기) 완료 기록 없음 · 12/9·12/11 기한 지난 항목 완료 처리 대상 그대로 · <b>12/17 06:41 기준</b>: 12/14(월) 1차 마감(d8318469421e P1) 결과·결제 수 기록 없음(사흘째) · <b>12/16 11:03 이○○ 대표님 정기 코칭 1회차 진행됨</b>(플라우드 133분 — 상담자=루크) → 상담자 몫 후속(지침·자료 정리 전달·2회차 일정) 노션 새 항목 1건(fdcb6f874c12, 12/19 P1 추정), 1회차 항목(dacf6fad4c10 12/16 P1)은 노션 시작 전 그대로 → 완료 처리 대상 · 대표님 사정·수치는 적지 않음 · 12/16 16:02 박태경 대표님 세션(52분) 진행 → 12/9 후속(fead9ad276bf 12/16 P1) 시작 전 그대로 → 완료 처리 대상, Action Item 전부 대표님 몫 · 12/16 채팅 등록: 12월 매출 분석 피드백 전달(e4e8a75f0b1e 12/20 P0) · API 키 재발급(e646f0b22c9b 12/17 P0) · 12/9·12/11 기한 지난 항목 완료 처리 대상 그대로 · <b>12/19 06:41 기준</b>: 12/14(월) 1차 마감(d8318469421e P1) 결과·결제 수 기록 없음(닷새째) · 이○○ 대표님 1회차 후속(fdcb6f874c12, 12/19 P1) 기한일, 시작 전 · dacf6fad4c10·fead9ad276bf 완료 처리 대상 그대로 · API 키 재발급(e646f0b22c9b, 12/17 P0) 기한 지남, 시작 전 · 12월 매출 분석 피드백 전달(e4e8a75f0b1e, 12/20 P0) 시작 전 · <b>12/21 06:41 기준</b>: 12/14 1차 마감 상담 주간(d8318469421e)은 12/20 주간 정리로 보류(P3) — 결과·결제 수 기록 끝내 없음 · 12/16 라이브 2교시 강의안(f91e36b818e7)도 보류, 2교시 v3·3교시·결제 상세페이지 3건은 진행 중 그대로 · 이○○ 대표님 1회차 후속(fdcb6f874c12 12/19 P1) 기한 지남, 시작 전 → 12/20 등록 이○○ 대표님 원크루 잔금 입금 확인(c79be24caa52 12/23 P0) · API 키 재발급(e646f0b22c9b 12/17 P0)·매출 분석 피드백(e4e8a75f0b1e 12/20 P0) 기한 지남, 시작 전 · dacf6fad4c10·fead9ad276bf 완료 처리 대상 그대로</div></li>
    <li data-n="https://app.notion.com/p/41a0cf8fea0481c79a58ee2d07efcc52"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">현금 5일 작전(11/16 채팅, 11/16~11/21) — 메이븐님께 10월분 루크 몫 정산 요청(11/16) · 수강생 대상 1:1 소싱 진단 30만×6명 즉시 공지(11/17 화 공지 → 수~토) · PD님께 촬영 인건비 정산서 요청 + 12/3 분할 타진(11/17) · 원크루 공지(11/18 — 사이트 무료 자료 공개를 앞세워 카톡·카페 동시)</div><div class="m">목표: 21일 민트 정산 · 12/3 촬영비 · 11/16 정정판 — 메이븐은 인베이더에서 10월분 수령 완료, 루크 몫만 미정산 · [보류] 민트님께 정산 지연 공유(P3, 대신 지급일 20일 vs 21일 확인) · 노션 5건 전부 11/16 등록 · 클로드 페이지 <a href="cash-week/">현금 5일 작전</a> · <a href="onecrew-push/">원크루 — 이번 주 2명</a>(11/15 관심도 리포트: 63명 열람·9명 가격 문의 → 1:1 먼저, 공지는 수요일) · <b>11/17 채팅 '원크루 5일 작전'</b>(다른 세션, 노션 8건 등록): [결정] 이번 주 원크루 모집은 이벤트(라이브 특강) 기반, 메이븐 요청은 일부러 후순위 — 원크루 결제 없으면 금(11/20)에 1,300만 요청(목 저녁 답 3명 미만이면 바로) · 민트님 300만 지급일 20일 vs 21일 확인(11/17) · PD 촬영비 정산 금액·지급일 확인(11/17, 250만+ 추정) · 원크루 값·11월 정원 확정 → 리포트 12명 중 8명 1:1 카톡(11/17) · 수 오전 사이트 수정(11/18) · 자료 드립 3회 화·목·토(11/21) · 월 11/23 라이브(권위·관계용) · 11/26(목) 모집 마감 · 목 특강 공지 취소(금 라이브 있음) · <a href="onecrew-5day/">원크루 5일 작전</a> · <a href="today-1117/">11/17 할 일</a> · <b>11/18 변경(노션 기한·제목 수정)</b>: 값·정원 확정 → 리포트 12명 전원 1:1 카톡을 11/18로(8명 → 12명 전부) · 메이븐님께 10월 강의비 한 줄은 금(11/20)에서 11/18 저녁으로 당김(이틀 지연으로 금요일 계획 무효 — 다른 세션 권고) · <a href="today-1118/">11/18 할 일</a>(어제 0건 · 값·정원 → 1:1 12통 → 자료 공지 → 사이트 값 넣기 → 저녁 3통: 메이븐·PD 촬영비·민트 20 vs 21일) · 11/18 실행 결과 기록 없음(<b>확인 필요</b>) · <b>11/20 채팅 'luke-1b / main'</b>: 11/17~20 1:1·값·공지 미실행(노션 메모) → 노션 P0 3건: 박태경 대표님 사례 동의 한 줄+질문 8개 답(11/21) · 금 라이브 끝 5분 월 라이브 예고(값·모집 언급 없이) → 밤 값·정원 확정 → 토 오전 공지 → 토·일 1:1 12통(11/22) · 월(11/23) 라이브 자료 4페이지+토 공지+값 확정(11/22) · 라이브 특강 목차+1~3장은 11/21 새벽 공개(직접 보고), 4장은 위 [결정 필요] · 현금 5일 작전(~11/21) 결과 기록 없음(<b>확인 필요</b>) · <b>11/21 [결정]</b> 원크루 11월 정원 2명 · 사이트에는 '무제한 컨설팅·수천만 원대·2명'만, 값은 1:1에서 · 월 라이브 11/23 22:00 유튜브 비공개 · <b>11/21~22 채팅 'luke-1b / main'</b>: 라이브 준비 P0 11건(공지→로그인 테스트→사례 당사자 한 통→유튜브 예약→1:1 12통 · 6장 자료 · 신청자 온도표 11/23 15:00·11/24 09:00 · 보상 영상·전자책 · 계약서 한 장 · 결제 방법·주체 · 화~목 통화 12칸 · 소개/가격 페이지 분리 · /ebook) → 페이지 <a href="live-d1/">라이브 D-1</a> · <a href="live-plan/">구성안</a> · <a href="live-forecast/">전환 추정</a> · <a href="room-msg/">단톡방 메시지</a> · <a href="site-audit/">사이트 점검</a> · <a href="review-system/">후기 자산</a> · 현금 5일 작전(~11/21)·원크루 5일 작전(~11/22) 결과 기록 없음(<b>확인 필요</b>) · 메이븐 정산은 11/22 '메이브님께 받은 정산분 중 루크 몫 요청'(P0 진행 중)으로 이어짐 · <b>11/24</b>: 월 라이브 진행됨(직접 보고) · 라이브 준비 P0 11건 중 11/22~23 기한 항목(결제 방법·계약서·통화 12칸·소개/가격·/ebook·6장 자료·온도표)은 노션 미완료 — 끝난 일이면 완료 처리 대상 · <b>11/30 노션 주간 정리</b>: '메이븐님께 10월분 루크 몫 요청'(11/16)은 보류(P3) → 이 줄은 '1:1 소싱 진단 30만×6명 공지'(11/17 P0 시작 전)에 연결 · 메이븐 1,300만 한 줄(11/18 P0)·PD 정산(11/17 P0)·민트 지급일(11/17 P0)은 노션 시작 전 그대로 · <b>12/6 노션 주간 정리</b>: 소싱 진단 공지(11/17)·메이븐 한 줄(11/18)·PD 정산(11/17)·민트 지급일(11/17) 전부 보류(P3) — 작전 결과 기록 없음은 그대로, 일정·우선순위에서 뺌</div></li>
    <li data-n="https://app.notion.com/p/42c0cf8fea0481d8ba93c5130f621635"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">스스로 월백 리턴즈 — 유튜브 다마고치로 셀러를 모아 1/20 세일즈 라이브로 전환(4년 전 '스스로 월백' 리부트) · 루크(멘토·출연) / 민트(기획·퍼널·광고) / 조윤호 PD(촬영·편집) · 정기회의 매주 수 13시 줌(10/30 킥오프 · 11/4 · 11/11) · <b>11/9(월) 모집영상 청문회 콘셉트로 촬영 완료</b>(1안 11/10보다 하루 앞당김) · <b>11/11 의결</b>: 윤호 PD 보상 = 프로젝트 순수익 15%(순수익 = 광고비·제작비 및 운영비·환불금액 제외, 강의 모집일 기준 익월 10일 입금) · 제작경비는 공유 시트에 월말까지 기입 → 루크가 월초 3영업일 내 일괄 입금, 순수익에서 제외 · 11/13(금) PD 편집·업로드 일정 공유 → <b>11/18 업로드·유튜브 광고</b> → 다마고치 미팅·첫 촬영 11월 말~12월 초 → 2027-01-20 라이브 · <b>11/14 노션 완료 3건</b>: '0원 다마고치' 채널 개설·민트·PD 관리자 추가·모집 광고 예산(11/4 공지로 이미 확정) → <b>남은 것</b>: 카카오톡 채널 개설 또는 공유(11/18) · <b>11/14 새 P0 3건</b>: 모집영상 풀버전(약 16분) 컷 리스트·수정점 PD께 전달(11/15 — 본편 8~10분 + 광고용 60~90초 컷 제안, 주말 안) · 채널 휴대폰 인증 + 구글 광고 계정 연결 승인(11/17) · 출연 배우 4명 출연동의서·비밀유지각서 받았는지 PD께 확인(11/17) · 민트는 신청서 양식·CRM(11/17 확인)</div><div class="m"><b>확정(10/30·11/4)</b>: 본편 5화 + 모집영상 1편 · 타깃 40대 초 · 유튜브는 월 순수익 100만까지 · 상금 300만 매출 기준 · 다마고치 최대 2명·인원 비공개 · 30일 챌린지 · 구성작가 없음 · 구글 광고 중심 · <b>11/14</b>: @0원다마고치 개설·민트·PD 관리자 초대 완료 · 인트로 가편 https://youtu.be/2RSQqjjE1ac · PD 11/13 '본편 약 16분' → 컷 리스트 11/15 · 출연동의서 확인 11/17 · 광고 예산은 11/4 공지(제작 200만 이내·광고 300만 구글)로 이미 정해져 있었음 · 채널은 11/4 공지대로 셀수다 업로드 + 0원 다마고치(11/6 이름 변경) 공동작업자 · <b>미결</b>: 상금 분배(11/18) · 본편 회차별 구성(11/30) · 1/20 고정 재확인(11/18 — 첫 촬영이 12월 초면 본편 5편을 6주에) · <b>11/11 의결의 빈 곳</b>(노션 11/30): '운영비'에 민트 용역비·PG·상금이 들어가는지 · 15%를 민트 6:4 전에 떼는지 · 2/10 입금 뒤 환불 시 회수 조항 없음 · 경비 시트에 월 상한·사전 승인 없음 · 공유 회의록 <a href="meetings/">스스로 월백 회의록</a>(11/11 페이지 추가 — 배분·입금 수치와 경비 시트 링크는 싣지 않음) · 채널 개설 방법은 클로드 페이지 '0원 다마고치 채널 개설'(11/11) · <b>11/16 채팅 '현금 5일 작전'</b>: PD님께 촬영 인건비 정산서 요청 + 12/3 분할 가능 여부 타진(11/17 P0 — 금액 미확정, PD는 11/2 통화에서 팀원 인건비 먼저 챙긴다고 해 분할 요청은 조심스럽게) · 11/17 채팅: PD 촬영비 정산 금액·지급일 확인 요청을 노션에 따로 등록(11/17 P0 — 250만 이상 추정, 미확정 → 12/3 지급 금액 확정) · <b>플라우드 11/18 '회의: 모집 캠페인 영상·광고 및 쇼츠 운영'(37분, 13:31 KST — PD·민트·루크)</b>: 영상 타깃 40대 — 배경음악 줄이고 포인트 자막 각진 글꼴로 수정 → 최종본 공유(PD) · 썸네일·제목 후보 각 3개(민트, PD 1~2개) · 광고 예산 전체 약 1,000만 가정(모집 200~300 · 1회차 300~400 · 라이브 나머지 — 미확정) · 모집 11/29까지·최종 발표 11/30 제안, 광고 11/22~23 설정 → 23~29 운영(PD 20일 촬영, 22일 가능) · 본편에서 쇼츠 5개 다음 주(PD) · 신청 CTA가 영상 후반이라 고정 댓글 링크·간지 장표·더보기 타임스탬프 검토 → 노션 새 항목 1건(11/22 P0) · 11/18 업로드 여부는 기록 없음(<b>확인 필요</b>) · <b>11/23 노션 기한 변경 반영</b>: 모집영상 편집본 피드백→업로드 11/18 → 11/22 · '0원 다마고치' 휴대폰 인증+광고 계정 11/17 → 11/21 — 둘 다 진행 중, 업로드·광고 집행 여부 기록 없음(<b>확인 필요</b>) · <b>11/23 채팅 '구글 애즈 계정 정지'</b>: 구글 애즈 계정이 시스템 우회로 정지(원인 추정: 약 3년 전 전자책 광고 이력) → 유튜브 영상 홍보는 메타(인스타·페이스북) 광고로 전환해 11/23 집행 + 카톡·카페 공지(P0) · 조직 확인 서류 제출 완료(검토 3~5영업일) → 본인인증 후 이의신청 1회(11/30 P1) · 새 계정·팀원·업체 계정 사용 금지, 민트님의 새 계정 제안은 보류 답장 · [보류] 구글(유튜브) 광고 집행(P3, 결과 나올 때까지) — 모집영상 유튜브 광고(11/11 [결정]) 일정은 이에 따라 바뀜(<b>확인 필요</b>) · <b>12/1 회의(플라우드 175분, 12:16 KST — 루크+민트님·PD님 참석 추정, 화자 확인 필요)</b> '광고 전환 개선·콘텐츠 브랜딩·2027년 론칭 계획': 디맨드젠은 신청서·클릭은 나와도 실제 전환 없음, 시간 제한 뒤 광고 중단 문제 · 롱폼 3분대 시청 25%+ vs 마지막 1~2분 0.86%(CTA 후반 집중) · 광고 노출 07~23시 제한, TV·태블릿 제외 완료, 모바일만 검토 · 최근 계획은 메타 제외·예산 추가 분할 없음 · 롱폼 목적(직접 전환/라이브 유입/정보 제공)·챌린지·카페 경로 미정 · 유료 도매 VOD 무료 공개, 자동 소싱 일일 한도 5/10개 미정 · 다마고치 출연 1명 집중 의견 우세(후보 1명, 미정) · 하루 20분 → 2시간 흐름, 한 달 약 60만·마진 5~6% 사례는 회의 발언(<b>확인 필요</b>) · 채널명·브랜드 구성 미정, 2027년 1월 중순 론칭 목표, 라이브 vs VOD(99,000원 언급)만 미정 · 타 업체·유○○ PD 협업 탐색 중 → <b>노션 새 항목 6건</b>(P0 3: [결정 필요] 롱폼·디맨드젠 운영 목적 12/8 · 광고 설정 변경 12/5 · 다마고치 출연자 12/8 / P1 3: 광고 소재·CTA 12/15 · 교육 콘텐츠·VOD 12/20 · 채널 브랜딩+1월 론칭 12/31 — 기한 전부 추정) · PD님 몫 스키장 촬영 일정은 넣지 않음 · 기존 모집영상 업로드(11/22)·휴대폰 인증(11/21)·캠페인 일정·예산(11/22) 항목은 노션 그대로 · <b>12/4 채팅 '다마고치 종료 검토' — 루크 결정: 프로젝트 빨리 정리</b>(12/6 P0 진행 중): 광고 중단 → 계약서 중도 종료·잔여 지급 조항 확인 → 민트님 통화 → 종료 합의 서면화(종료일·최종 지급액·채널·광고 계정·신청자 명단·촬영 원본 이관) · 이번 정산은 약속대로 지급, 추가 지출은 없음 · PD님은 따로 정리 · 신청자 5명은 12/7 워크숍 초대 → 12/2 등록 P0·P1 6건([결정 필요] 롱폼·디맨드젠 12/8 · 광고 설정 변경 12/5 · 출연자 12/8 · 광고 소재 12/15 · VOD 12/20 · 채널 브랜딩 12/31)은 종료 결정에 따라 정리 대상(노션 미완료 그대로 — 통화 결과 보고 완료·보류 처리) · <b>12/6 노션 주간 정리</b>: 휴대폰 인증(11/21)·모집영상 업로드(11/22)·캠페인 일정·예산(11/22) 항목 보류(P3) → 이 줄은 다마고치 프로젝트 정리(12/6 P0 진행 중)에 연결 · 12/2 등록 6건은 시작 전 그대로 · <b>12/13 06:41 기준</b> 민트님 통화·종료 합의 기록 없음(12/6 회의에서 '민트님과는 얘기가 됐다'는 발언만, 서면 합의 기록 없음) · <b>12/6 회의(35분, 15:48 KST — 발언자 1=루크 추정, 발언자 2=물류 담당 파트너 추정)</b>: 민트님과는 정리 얘기 됨, 돈벌쥐 PD님은 비용보다 기존 기획대로 브랜드 채널을 키우자는 입장(2~3월 정상화 예상, 촬영 계속할 듯) → 일한 사람 최소 보상 기준으로 비용 계산해 조율: 노션 새 항목 1건(12/12 P0 추정) · 루크 의견: 신생 채널 유기적 운영은 어려웠고 셀수다 채널(구독자 약 1만)에 돌렸으면 나았을 것(회의 발언)</div></li>
    <li data-n="https://app.notion.com/p/40e0cf8fea04815e9d9efd7107fd5765"><span class="tag p0">P0</span><div class="t">300억 엑시트(11/4 클로드 페이지 <a href="exit300/">300억 엑시트 — 가능한가</a>) — 수강생 → 활성 셀러 전환율 실측(11/9 · 300억 가능 여부를 가르는 지표: 풀 5,400명 기준 37%면 288억, 10%면 78억 — 가정값) · 모든 수취 주체를 힐링디어스 법인으로 전환(11/30 · 가을 1층 8%·민트 건·메이븐 정산을 법인 명의로, 세무사 확인) · 메이븐·디노와 주주간계약(11/30 · 베스팅 4년+1년 클리프 전원 적용·드래그얼롱·우선매수권, 변호사 작성) · 보부상님 엑시트 상세 5가지 파악(11/30 P1 · 공개 보도 검색 안 됨)</div><div class="m">11/4 노션 새 항목 4건(목표 칸 비어 있음) · 메모: 2년째 법인 매출이 거의 없고 수익이 인베이더·메이븐·초월스토리를 거쳐 개인·파트너 계산으로 흩어짐 — 인수자는 법인의 반복 가능한 수익을 삼, 2년 치 재무제표가 쌓여야 함 · <b>11/7 새 항목</b>: [결정 필요] 수익 법인 전환 계획(11/30 P0) · [결정 필요] 물류 수익 구조(11/30 P0) · 보부상 사례 세 가지 확인(11/30 P1) · 패시브 인컴(유통) 구조 설계 세션 준비 — 3PL 이용 수강생 수·월 출고 건수·건당 단가 / 사입 전환 비율 / 메이븐 스토어 공급처·마진율(11/15 P1) · 11/7 [결정] 디노 합류(물류 책임자) · <b>11/24</b> 프로젝트 지침 '1,000억 자산가 달성'으로 교체 완료(노션 ccc43d1090be — 모든 안건을 순자산 기여로 평가) · [결정] 액션보드 운영 방식 개편 진행 중(dfc63dedf175, 11/29 P0 — 목표 칸 L0~L7·상태 '보류' 신설·뷰 2개·일요일 05:23 주간 정리 예약, 남은 일: '🧹 일괄 정리 대상' 뷰에서 일괄 '보류') → 11/25 기준 보류 50건은 일정·우선순위에서 뺌 · <b>12/13 06:41 기준</b>: [결정] 디노님 12/9 퇴사 → 공동창업 3인(루크·메이븐·디노) 전제가 2인으로 바뀜 — 지침의 '3인 1/3 지분 → 1,000억 = 기업가치 3,000억' 산수는 2인 1/2 기준 1,500억으로 낮아지지만, 디노 지분 유무·정리 방식(주주간계약 11/30 P0 시작 전)부터 확인 — 세무사·변호사 확인 지점</div></li>
    <li data-n="https://app.notion.com/p/4110cf8fea048130812ed113351546f8"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">셀러 멤버십(11/7 신규 프로젝트) — 파일럿 설계 확정(11/30 P0): 9월 '멤버십+공급형' 기획서 v0.1 기반, 12월 창립 멤버 50명(대기방 10개 · 월 2.9만 · 주간 공급 상품 10개 + 프로그램 + 3PL 옵션 · 노코드) · 위너/슬롯 규칙·반사입 원칙·KPI(3개월 유지율 70%) · [검토] 상품 등록 대행 서비스 — 프로 티어/애드온(월 50개 49,000 안), 10/31 대리등록 항목과 통합(11/30 P1) · 가을 대표님 런칭 기획(11월, 진행 중 · 11/30 P0)</div><div class="m">11/7 노션 메모: 루크가 생산할 것 = '팔 상품 + 올리는 도구 + 보내는 창고' · 강사 네트워크(유입) + 멤버십(락인) + 3PL(반복)이 파는 회사 · 선행: 통판 신고·토스 운영 키 · 기대 결과: 반복층의 첫 상품, 3월 300명 월 2,000만 목표 · 첫 주문률이 멤버십 1순위 리스크 · 【최우선】 결제 시스템 실제 열기(창고 택배비, 11/8부터 매일 알림 · 노션 진행 중)는 툴박스 보류와 별개로 필요한지 확인(11/30 P1) · 11/10 운영 회의: 무제한 외에 월 100개 등록 등 횟수 제한 라이트 버전 → 기본 강의 연결 안 — 구독 모델은 계속 검토, 횟수·가격·강의 연결 방식 미정 · <b>12/13 06:41 기준 11/30 기한 지남</b>, 노션 시작 전 그대로(설계 확정 기록 없음)</div></li>
    <li data-n="https://app.notion.com/p/4120cf8fea048143944fcb5cae7793c7"><span class="tag p0">P0</span><div class="t">임원전용 운영 공유 사이트(11/8 신규 프로젝트) — 배포 마무리(11/15 P0 진행 중): Cloudflare Zero Trust 무료 요금제 활성화(결제수단·약관, 루크 직접) → Access 정책을 '임원 이메일 목록 허용'으로 변경 → 디노님·메이브님 이메일 추가 후 링크 공유 · <b>Access 활성화 전까지 사이트가 공개 상태</b></div><div class="m">11/8 [결정] Vercel 비밀번호 보호(Pro·공용 비밀번호 1개)·GitHub Pages(접근 제어 없음) 대신 Cloudflare Pages + Access · 저장소 Yoo-Mideum/sooda-exec(비공개), 루트 허브 + 문서 1개=폴더 1개, 첫 문서 = 물류 매뉴얼 v1.1 피드백 정리 · 11/8 12:00 Pages 배포 완료·Access 앱 생성 · 일상 할 일은 노션 액션보드, 정리 문서는 사이트 · <b>11/30 노션 주간 정리</b>: '배포 마무리'(11/15 P0) 항목이 보류(P3)로 바뀜 — Cloudflare Access 활성화 전까지 사이트 공개 상태는 그대로이므로 확인 필요 · <b>12/13 06:41 기준</b> 여전히 보류 — 사이트 공개 상태 그대로인지 확인 필요</div></li>
    <li data-n="https://app.notion.com/p/4290cf8fea0481c59914cc4f95eef202"><span class="tag p1">P1</span><span class="tag cash">현금</span><div class="t">돈벌쥐 PD 공동 프로젝트(10/23 통화) — 10/24(토) 오전 PD님께 연락 예정이었음 — 10/30(금) 민트님·PD님 3자 미팅 진행(플라우드 112분, '스스로월100 미팅') — 다마고치 콘셉트 신규 채널 프로젝트: 11월 시작 · 총 5개 에피소드 · 세일즈 라이브 2027-01-20 · 타깃 40대 초반 · 브랜드 '스스로 월백' · 상금 총 300만(광고비 일부 전환) · 정기 회의 매주 수 13시 Zoom → 노션 새 항목 5건(포맷 확정·12월 착수 여부 11/4 · PD 위임 범위·배분 모델 11/4 · 송출 채널 11/11 · 첫 에피소드 면접 콘셉트 촬영 준비 11/15 — 기한은 추정) · PD 몫 출처·3,000만 구성은 미팅 요약에 없음(노션 2건 미완료 · <b>확인 필요</b>) · 정할 것 넷: PD 몫을 어디서 떼지(배분 전 매출 / 우리 4 / 촬영비 800만 자리 대체) · PD 역할 범위(라이브 지원 포함 여부) · 3,000만에 용역비 900만 포함 여부 · 12월 촬영분을 11월에 당겨 찍는 일정(PD 12월 둘째·셋째 주 금토일 고정, 11/5) · <b>11/2</b> 클로드 페이지 2건(<a href="pd/">장기 파트너십 설계</a> · <a href="pd-long/">비용 산정</a>) → 노션 새 항목 7건(통화 준비 4건+[검토] 4분할, 기한 11/2 — 모두 지남·시작 전 · '스스로 월백' 법인 명의 11/8 · 1만 채널 애드센스 실적 확인 P2) · <b>11/2 17:47 PD님 통화(플라우드 44분)</b>: 신규 강의 프로젝트 — 홍보 영상 촬영 3~4명(인당 30~35만, 약 120만)·본편 2명(60~70만), 편집은 PD 직접, RS는 팀 단위 턴키(전체 매출의 일정 %) — 세부 %·규모는 수요일(11/4) 줌에서 기획안 확정 후 민트님·PD 직접 협의 · PD는 개인 수익 기대보다 촬영 인건비·팀 운영비 확보 우선 · 루크 개인 채널 퍼스널 브랜딩('유믿음' 인물 먼저 → 전문성)은 신규 프로젝트 안정화 → PD '여자들의 수다' 첫 화(13일 촬영) 뒤 본격 논의(대행 체계+하이브리드 보상) · 다음 주 화/수 저녁 대면 식사 미팅 → 노션 새 항목 4건(민트님께 인건비·턴키 RS 공유 11/4 P0 · 영상 링크 전달 11/4 · 식사 미팅 확정 11/6(지남 · 노션 미완료) · 니즈 문서화 11/14 — 기한 추정) · 요약의 '추석 전 런칭'은 1/20 라이브 계획과 달라 <b>확인 필요</b> · 통화는 진행됐으니 11/2 준비 항목은 완료 처리하면 빠짐 · 11/4(수) 13시 줌 정기 회의 당일 — 기한 11/4 항목 6건(민트님께 인건비·턴키 RS 공유 P0 · 다마고치 포맷·12월 착수 P0 · PD 위임 범위·배분 모델 · 영상 링크 전달 · 최은봉 회사소개서) · <b>11/4 정기회의 이후 다마고치 진행은 위 '스스로 월백 리턴즈' 줄</b>(포맷·12월 착수·송출 채널 3건 완료 처리)</div><div class="m">[결정](진행 중) 촬영팀은 돈벌쥐 PD님 쪽으로 — 김○○ PD 회사 대신, 외주비가 아니라 수익 배분으로 프로젝트에 참여 · 민트님께 카톡 상의 후 진행(김○○ PD 회사가 별로라서가 아니라 채널을 길게 가져갈 파트너가 필요하다는 틀) · 1~2월 영상 5~8편 + 카페 3,000명 추가 모집 → 1/20 라이브, 전환 5~10% 가정 150명·강의비 180만(가정값) · 뷰셀님 측 강의 기획사 미팅은 PD 컨택 결과(11/8) 뒤 조율(11/10) · <a href="oct23/">10월 23일 세 대화</a> · 11/7 대정리: 10/23 통화 후속 항목은 정리됨, 'PD 12월 촬영분을 11월에 당겨 찍는 일정'(11/5 지남 · 노션 미완료)만 남음 · <b>11/29 노션 주간 정리</b>: '12월 촬영분 11월에 당겨 찍기'(11/5)는 보류(P3) → 이 줄은 '0원 다마고치' 채널 개설(11/18 P0 진행 중)에 연결 · <b>11/30 노션 주간 정리</b>: '0원 다마고치' 채널 개설(11/18)도 보류(P3) → 이 줄은 '모집영상 편집본 → 업로드·광고'(11/22 P0 진행 중)에 연결 · <b>12/6 노션 주간 정리</b>: 모집영상 업로드(11/22)도 보류(P3) → 이 줄은 다마고치 출연자·진행 방식 확정(12/8 P0, 추정)에 연결 — 12/4 프로젝트 정리 결정에 따라 정리 대상 · <b>12/6 회의</b>: PD님은 정산과 별개로 브랜드 채널 촬영 계속 의향(민트님과 찍은 예고편은 PD님 팀 촬영) → 촬영 계속 시 비용·참여 인력 최소 보상 계산 뒤 조율(노션 새 항목 12/12 P0 추정) · <b>플라우드 12/8 PD 통화(17분, 23:48 KST)</b>: PD 제안 — 일정 기간 루크 채널 운영·촬영·편집 협업(스마트스토어 운영자 모습 중심 → 일상 콘텐츠로 확장, 퍼스널 브랜딩) · 연말 마지막 주는 강사 런칭·연말 기획으로 여유 적어 12월 넷째 주 협의 → 1월 촬영 착수·1월 말 정산 제안 · PD 몫: 제안서 전달, 강의 기획·연결 회사 소개 자료 전달 → 노션 새 항목 1건(제안서 검토 → 금액·조건 의견 → 12월 넷째 주 협의, 12/26 P1 추정) · 협업 금액·지급 조건·운영 기간·범위·미팅 일시 전부 미확정 · 12/4 '다마고치 빨리 정리' 결정과 별개 건(PD 채널 운영 협업)인지 같은 흐름인지 <b>확인 필요</b></div></li>
    <li data-n="https://app.notion.com/p/4330cf8fea048114a6c7eff969e6fc90"><span class="tag p1">P1</span><span class="tag cash">현금</span><div class="t">메이븐(메이브님) 정산 — 12월 정산 1,800만 확정 여부를 언제까지 정할지(10/31) · 5기 정산이 1월인지 2월인지(11/30) · 인베이더 없이 메이븐 기수를 돌릴 수 있는지 판단(11/30)</div><div class="m">10/23 [결정] 2건: 메이븐 5기 12/20 강의 · 앞으로 격달 2,000만 정산(연 1.2억, 바닥 수입) / 배분 네 건 확정(가을 6:루크 4 · 민트 건 루크 24%·메이븐 16% · 메이븐 기수 루크 20%) · 11·12월 각 1,800만은 가정값이고 실제 수령은 10월분뿐 — 12월분이 빠지면 11~1월 순현금 2,380만 → 580만 · 1월은 가을님 수입 630만 vs 지출 900만으로 −270만 → 1월에 떨어지는 수입 하나 더(도구공방, 11/30) · 10/23 민트님 협의 녹음: 인베이더 의장이 상품 중심 전환 언급·그만둘 소문 — 메이븐 기수 수익은 인베이더와 5:5라 끊기면 바닥이 사라지고, 반대로 인베이더 없이 돌리면 루크 몫 두 배 · <a href="cash/">11~2월 현금 흐름</a> · <b>11/16 정정(채팅 '현금 5일 작전')</b>: 메이븐은 인베이더에서 10월분 수령 완료, 루크 몫만 미정산 → 10월분 루크 몫 1,300~1,400만 요청(11/16 P0, '얘기하면 바로 받을 것') · <a href="cash-week/">현금 5일 작전</a> · <b>11/18</b>: 메이븐님께 한 줄은 11/18 저녁으로 당김(노션 기한 11/20 → 11/18, 다른 세션 권고) · <b>플라우드 11/18 메이븐 회의(129분, 18:00 KST, 3인 — Speaker 1=메이브님·Speaker 3=루크)</b>: 메이븐 브랜드 재고 — 광고·트래픽 구매 미루고 바이럴부터(수만 명 계정 월 1회, 제품 샘플 협찬·영상 광고 · Claude로 프로필 수집·콜드 메일 세팅 주말) → 노션 새 항목(11/23 P1, 담당 추정·확인 필요) · 네이버 스토어 정산 보류(초기 CS·소명 미처리, 2월분까지 증빙 요구·택배 송장 3개월 조회 한계) → 로톡 법률 자문·분쟁조정위 회수 가능성 확인은 메이브님 몫 · 세무 요청 자료 정리·중국 제조사 인보이스 문의 중(메이브님) · 재고·스토어 묶인 금액·개인 관계 내용은 싣지 않음 · <b>11/22 채팅 '빠른 대출 조사'</b>: 메이브님께 받은 정산분 중 루크 몫 정산 요청 — 계산 근거·지급일 서면(카톡), 11/22 전화 뒤 합의 내용 남기기(P0 진행 중) · 금액·배분 수치는 안 적음 · <b>11/30 노션 주간 정리</b>: '12월 정산 1,800만 확정 시점'(10/31)은 보류(P3) → 이 줄은 '메이브님께 받은 정산분 중 루크 몫 정산 요청'(11/22 P0 진행 중)에 연결 · <b>12/7 채팅</b>: 메이븐님과 특강 수익 배분·디노님 보상 글로 확정(12/9 P0, 목표 L0) · 12/15(화) 뷰셀 무료 특강 공동 진행 — 정산 5:5 구상(일정 관리 규칙), 12/9 17:30 배분·보상 확정 블록 · 12/11 06:41 기준 루크 몫 정산 요청(11/22) 노션 진행 중(12/13 주간 정리로 보류) · <b>12/13 06:41 기준</b>: '메이븐님과 특강 수익 배분·디노님 보상 글로 확정'(12/9 P0)은 <b>[결정] 디노님 12/9 퇴사로 루크·메이븐 2인 운영 · 보상 합의 건 종료 · 특강 수익은 둘이 5:5</b>로 완료 처리 · 12/15 특강은 노션 프로젝트 '12/15 뷰셀×멘토루크 특강'(12/9 등록 4건) · 플라우드 12/9 메이브님 통화(3분, 10:13 KST): 입고·출고 인력 공백 → 아르바이트 2명(오전 입고·오후 출고) 채용 공고, 관리 인력은 안정 뒤 검토 → 노션 새 항목 1건(12/12 P0 추정, 담당 확인 필요) · 루크 몫 정산 요청(11/22) 노션 진행 중(12/13 주간 정리로 보류) · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: 루크 몫 정산 요청(c6b891becd88, 11/22)은 12/13 주간 정리로 보류 → 이 줄은 12/14 '판매 구간 확정 — 메이븐님과'(P0)로 연결 · 소개 파트너 조건(10%) 메이븐님 합의 12/15 · 주제 뷰셀 파트 같이 보기 12/13 · <b>12/14 06:41 기준</b>: 판매 구간 확정 — 메이븐님과(이 줄, 12/14 P0)·소개 파트너 10% 합의(12/15) 시작 전, 12/13 변화 없음 · <b>12/15 06:41 기준</b>: 판매 구간 확정 — 메이븐님과(이 줄, 12/14 P0) 시작 전 그대로 · 소개 파트너 10% 합의(ec5568c80305) 12/15 당일 · <b>12/16 06:41 기준</b>: 판매 구간 확정 — 메이븐님과(이 줄, 12/14 P0) 시작 전 그대로 · 소개 파트너 10% 합의(ec5568c80305, 12/15 P0) 결과 기록 없음, 시작 전 그대로 — 12/16 라이브 22:00 가격 공개 전 확정 여부 <b>확인 필요</b> · <b>12/17 06:41 기준</b>: 판매 구간 확정 — 메이븐님과(이 줄, 12/14 P0)·소개 파트너 10% 합의(ec5568c80305, 12/15 P0) 둘 다 시작 전 그대로 — 12/16 라이브 가격 공개가 지났는데 결정 기록 없음 <b>확인 필요</b> · <b>12/19 06:41 기준</b>: 판매 구간 확정 — 메이븐님과(이 줄, 12/14 P0)·소개 파트너 10% 합의(ec5568c80305, 12/15 P0) 둘 다 시작 전 그대로 — 12/18 자정 결제 마감까지 지났는데 결정 기록 없음 <b>확인 필요</b> · 6주 과정 1주차 강의안 신정현 강사님께 제공(ccf3861ada26, 12/18 P0 진행 중, 1회차 12/19 14시) · <b>12/21 06:41 기준</b>: 1주차 강의안 신정현 강사님께(ccf3861ada26 12/18 P0) 진행 중 그대로 · 판매 구간·10% 결정 기록 없음 — 12/20 등록 연말특별반 정산 확정(d783d253df06 12/27 P0)에 '소개 수수료 10% 대상자'가 들어 있어 같은 자리에서 정해질 것으로 보임 · <b>12/25 06:41 기준</b>: 12/24 채팅 '1,000억 자산가 달성'에서 연말특별반 정산 계산 → 메이븐님께 정산 차액(d6a8d35e76bd)·받을 돈 합계 — 차액+3기 남은 돈+4기 환불 대납 60%(c9246d1ef24a) 12/27 P0 · 소개 수수료 10% 13명 지급은 세무사 원천징수 확인 후(c288adb710b4 12/31 P1) → 소개 파트너 10% 합의(ec5568c80305)는 대상자가 정해진 것으로 보이나 노션 상태는 시작 전 그대로 · 12/24 [결정] 인베이더 미정산금은 받았을 때만 나눔 · 금액은 노션에만</div></li>
    <li data-n="https://app.notion.com/p/4310cf8fea04811ba8ced49833146062"><span class="tag p0">P0</span><div class="t">루크 툴박스·자동등록 — 자동상품등록 프로그램(자동후불사입용) 전면 개편 12개 항목(P0 진행 중, 기한 없음): 설치 진행률·화면 2버튼·전자책·사전점검·수동입력·재설치 없는 업데이트 + AI 비용 60~70% 절감 · 자동소싱 인수 — 소싱 연동을 붙일 곳 결정(A: 내 v234에 이식 / B: 인계본으로 갈아타기 / C: 소싱만 따로 — A안 권장, P0) · 구글시트를 원작자와 같이 쓸지 따로 쓸지(P1) · 6기 1주차 덱별 영상 8개 유튜브 업로드(스튜디오에서 직접, P0) · <b>10/31</b>: 6기 1주차 편집본 8개 완성(루나 — 3:48:26 · 자막 4,948개 · 4.2GB · 자막 밀림 최대 9초의 원인(자막 트랙 time_base 불일치) 수정) → 루크 확인 후 강의 사이트(인베이더스쿨 1~8교시) 업로드만 남음(P0, 기한 없음) · 자동소싱 v4.94 배포본·설치안내(완료) → v4.95 재설치 없는 업데이트+설치파일+2주 리뷰 수(진행 중, 배포 저장소 공개·2단계 인증 완료) → v4.96 빈 수량 자리 찾기(코드·시험 101/101 완료 — 네이버가 제목 ', 4개'로 새 수량 옵션을 만드는지 루크 확인 전 배포 보류) · 루크 몫: 자동소싱 로그인 한 번 + 묶음 키워드 한 판(P0, 기한 없음) · 3주 집중 코칭 신청 화면 공개(2명 모집·띠 배너·신청 통계 · 코치 실명은 '가을님'으로만 — 10/31 직접 보고 2건 완료, 노션 P 없음) → <b>11/1</b> 코칭 모집 화면 손질 3건(제목 「3주간 매일 1시간씩 1:1 교육 받으실 분 모집!」·블로그 말투 → 주소를 /p/ 임의 주소로 옮기고 무료 이벤트 강조 → 신청하기 → 로그인 → 설문 → 확인창(약속 3가지) 흐름) + 6기 강의 서포트 화면 '같이 듣는 분' 명단(지난 기수 세 분이 6기 화면을 같이 보게, 기수·도구 권한은 그대로) — 클로드 코드 직접 보고 4건, 모두 완료(노션 완료 4건, P·기한 없음) → <b>11/2</b> 직접 보고 10건(모두 완료): 온라인 상담·원격 수업 준비 안내(그림 5장) → 2판(수업 전 설치/당일 분리) · 6기 명단 11명 정리 + 6기 전용 설치 파일(자동등록 신규·자동소싱 v4.98) · 운영진 한 분 관리자 · 설치 파일 사이트 전체 같은 주소 · 마이페이지 바로 가기 다섯 묶음 · 자동소싱 받는 자리 분리 · 가입 전 대표님 한 분 추석 특강 사전 개방 예약 · 소명자료 PDF 4권+수강생 전용 화면 · 코칭 모집 마감 11/3(화) 23:59로 연장(발표 11/4)+신청자 실시간 관리자 화면 · 노션 완료 2건: 자동등록 로그인을 뷰셀 290명·미니쌤 23명 명단까지 · 자동등록 v235(내 가게 기본정보 + 2~4개 한 번에) · 6기 1주차 편집본 8편 유튜브 재생목록 정리·썸네일 8장(노션 시작 전, P·기한 없음) · 11/2 수강생 녹음 4건(1:1 세팅·재설치 상담 29·50·29분 + 밤 1:1 컨설팅 117분): 재설치·API 키·IP 재등록을 되풀이 안내 — 설치·자동등록 표준 가이드(11/1 지남)와 같은 요청 · 신규 수강생 한 분 1:1 세션 11/4(수) 10:00·11/6(금) 14:15 예정 · 7기 부반장(녹음 제목 표기 그대로) 세팅에서 3PL 추천 상품 배정 인원 제한(상품당 2~3명) 후속 안내 필요(AI 제안) → <b>11/3</b> 직접 보고 7건(모두 완료): 추석 특강 1명 열기 · 비밀번호 찾기 메일(Resend, no-reply@giantstoolbox.com) · 발주 전 셋팅 페이지(/order-setup) · 코칭 신청 관리자 머리글 정렬+엑셀 내려받기 · 소명자료 ⑤ 실제 정품 소명서 예시(개인정보 가림) · 6기 「1주차 강의 정리」 페이지 · 사이트 속도 개선(서버 함수 서울 icn1, 첫 응답 1.0→0.15초) · 노션 완료 3건: 자동등록 v236(컴퓨터 3대 막힘 로그인 화면에서 지우기) · 6기 1주차 재생목록 대표 이미지 · 쇼츠 5편 · 11/3 수강생 녹음 4건(1:1 코칭·실습 58·69·31분 + 심○○ 대표님 컨설팅 118분): 되풀이 요청 = 수정판 재설치·소싱 프로그램 설치·역마진 계산 기준·품절 대체·송장 입력·자동 배송 연동 안내·코칭 예약 시간 중복 방지 — 설치·자동등록 표준 가이드(11/1 지남)와 같은 일 · 심○○ 대표님 후속: 11/6 소싱 프로그램·엑셀 데이터 보충 설명 · 11/10 주간 후속 점검(전자제품 조사) — 과제는 수강생 몫이라 노션 새 항목 없음 · 코칭 모집 마감 11/3 23:59 → 11/4 발표 · <b>11/4 직접 보고 14건</b>(상황판): 6기 1주차 보충 자료 8편 + 3주 코칭 신청 마감 화면(신청 47명 → 매출 100만 아래 31명은 다음 기회 안내, 16명은 따로 연락, 뽑힌 2명 전화는 루크) · 「부업을 시작하기 전에 반드시 읽어두세요!」 /before · 마이페이지 원격 수업 준비 링크 · 소명자료 ⑥ 확약서 예시 · 6기 화면 정리(추석특강 숨김) · 프로그램 받기 링크 깃허브 설치 파일로 통일 + 비수강생은 구매 안내 · 원크루 책장 2호 『가격은 어떻게 형성되는가』(11/3 수업 녹음 기반, 익명) · 원크루 자료 3건 게시 · 키티티 상담 사이트 5건 · 6기 수강생 계정 1건 정리 · <b>노션 11/4 등록(일정 추가)</b>: 심○○ 대표님 교재 PDF+11/6 보충(11/6 보충 통화 4건 진행됨 · 노션 진행 중) · 이○○ 대표님 11/6 14:15 세션(노션 진행 중) · 6기 수강생 두 분 후속(11/8) · 디노 원크루 자료실 첫 배포(11/8) · 민○○ 대표님 11/9 본격 등록 · 신정현 대표님 자료실 13장(onecrew-sjh, 11/11) · 유○○ 대표님 교육 일정(11/14) · 신규 수강생 2주차 코칭(11/15) · 소싱 주소값+비밀번호 변경(11/13 — 11/9 주소값 항목과 겹침) · 공유용 페이지 별도 저장소 결정(11/9 P0) → <b>11/5 직접 보고 3건</b>(상황판): 원크루 교육자료 두 건 게시(원본과 차이 0, 완료) · 키티티 상담 사이트 링크 공유 미리보기 교체(완료) · 창고 사서함·재고 관리(/warehouse 수강생 화면 · /admin/warehouse 관리자 — 사서함 번호 HD-1001~ 자동 발급, 입고/출고 기록, 사진 180일 뒤 삭제 · 지금은 관리자만, 루크가 확인하고 「열어」 하면 수강생에게 공개 — 진행 중, 노션 P·기한 없음) · 노션 11/5 자동등록 테스트판 2건(P0 진행 중, 기한 없음): v237 소싱 엑셀 그대로 붙여넣어 올리기 · v239 등록 현황 달력·하루 목표 + 점검 접기 → <b>11/6 직접 보고 17건</b>(상황판, 완료 16·진행 중 1): 거인의 창고 2판·3판(입고/출고 탭·상품 코드 FD/BT/LV…·유통기한·검수 → 엑셀 출고·운송장·코드 체계·관리자 탭 /admin/warehouse) · 카테고리 자동 분류·운송장 원본 서식 · 운송장 추적·관리자 재고 관리 탭 · 출고 취소·반품 관리 탭 · 입고(밤 11:59)·출고(오후 3시) 접수 마감 카운트다운 · 출고 취소 1시 카운트다운(공휴일 목록은 아직 없음) · 수강생 재고 관리 탭+보관 기간 신호등(진행 중) · 마이페이지 묶음 칸(펼치기/닫기) · 52주 추천상품 맨 위 · 접근 조이기(강의·자료·설치 파일은 승인 수강생만) · 6기 2주차(11/6 19:00 진행, 플라우드 313분 녹음 — AI 노트 없음): 카운트다운 팝업·안내 화면 · 쇼핑몰 5곳 구매 화면 가이드(수강생 전용, 사진 265장·PDF 6) · 임시 다시보기·꼬리물기 예시 구글 시트 · 스마트스토어 공지 문구 5개(복사 단추) · 강의 끝난 뒤 안내 칸 숨김 · 노션 완료 2건: 자동등록 v241(동시등록만 잠금)·v242(위탁·사입을 상품코드로) · <b>【최우선】 결제 시스템 실제 열기</b>(노션 11/6 진행 중, P·기한 없음 — 토스페이먼츠 열쇠가 테스트용이라 실제 입금 안 됨, 통신판매업 신고 「준비 중」 → ① 통신판매업 신고번호 ② 토스 심사 → 운영 열쇠 발급 → Vercel 환경변수 교체 ③ 창고 출고 택배비 결제 화면 · 11/8부터 매일 09:00 알림) · 쇼핑몰 5곳 구매 교육자료 완성(사이트별 HTML 5장+목차+PDF 6, 사진 249장·인포그래픽 53개) → 루크 검토·빠진 화면 직접 캡처(11/30 P1) · <b>11/6 심○○ 대표님 보충 통화 4건</b>(플라우드 59·44·10·5분): 소분 포장 확인 · 매입 총액 기준 마진 엑셀 · 2개/4개 묶음 옵션·토너 앵커링 전략 · 식품 카테고리 꼬리물기 소싱 실습(11/2~11/8) → 가전·디지털(11/9~11/15) — 대표님 몫은 노션 새 항목 없음, 루크 몫 2건 노션 새 항목(프로그램 묶음 옵션 자동 생성·검정 화면 깜빡임 11/6 P0 — v241·v242에 포함됐는지 확인 필요 · 추천상품 소싱 시연+엑셀 결과 등록·슬롯 설정 확인 11/10 P1, 기한 추정) · <b>11/6 상담 녹음</b>(72분, 12:23 KST): 신규 상담 수강생 한 분 기초 세팅(월 50만 부업 목표 · 사업자등록 신청·스마트스토어 개설·IP 등록, 상품 등록은 아직 없음 · 기기 조작 밀착 지원 필요) → 루크 몫 2건 노션 새 항목(녹화 강의·설치 링크·상담 요약 카톡 전달 11/7 P0 · 2차 상담(일요일경) 자택 IP·운송장 프로그램·엑셀 주문 처리+통신판매업 신고 안내 11/9 P0 — 기한 추정)</div><div class="m">10/30~10/31 클로드 코드·채팅 → 노션 새 항목 19건(완료 13건) · 인계본 286개 파일 전수 분석 완료: 소싱 4.90(크롬 확장) + 등록 v235/b182, 등록대기목록.csv 한 파일로만 연결 · 내 v234/b177에는 소싱연동·제외브랜드·하루상한 등 함수 29개가 없고 인계본에는 윈도우 OCR·무재설치 업데이트 등 27개가 없음 · 시트를 따로 쓰면 새 시트 2개·앱스스크립트 2개 배포 후 재빌드 + 수강생 전원 재가입 필요 · 상세이미지 글자 읽기는 제미나이 비전(상품당 약 114원) → 윈도우 OCR 하이브리드 · 10/30 직접 보고 7건(강의 서포트 화면·꼬리물기 키워드 도구·추석 특강 열기, 모두 완료) · <a href="status/?p=루크 툴박스">상황판</a> · <b>11/7 [결정] 툴박스 잠정 보류</b> — 거인의 도구공방에서 박○○ 대표님 수익 모델 강화로 전환 · 11/7 완료 '자동등록 v243 — 프로그램 강제 종료' · 창고 택배비 결제 개통 분리 여부 결정(11/30 P1) · 【최우선】 결제 시스템 실제 열기(진행 중, 11/8부터 매일 알림) · 11/10 직접 보고 2건(완료): 꼬리물기 '남는 돈' 카드 할인을 구매가에서 빼도록 셈 수정 · 원크루 사이트 공개 34번 긴 칼럼 '자아실현과 부의 길' 발행(6,874자·그림 10개, 갈래 '나와 돈' 신설) · <b>11/12 직접 보고 2건(완료)</b>: 셀수다 자동 소싱 v5.6 윈도우 설치파일 → 맥 설치판(dmg) 변환(바탕화면 자동 풀기·진행바·자동 업데이트, 실기기 설치 확인 · 애플 공증 없음 → 처음 '그래도 열기' 1회 · 다른 맥 1회 확인 남음) · 툴박스 /setup·자료실·강의 화면에 맥 설치판 받기 링크 추가(깃허브 릴리스 v5.6 업로드, 맥이면 맥판 먼저 — 새 버전은 dmg 재빌드 → 릴리스 → 주소 버전만 교체) · <b>11/13 직접 보고 7건(완료)</b>: 6기 3주차 강의 준비 화면(11/13 19:00 · 오늘 다룰 것 본론·심화 두 구역) · 3주차 자료실에 가격관리 프로그램(루크 드라이브 파일로 바로 받기) + 마이페이지 '루크 찐초보 6기 강의' 묶음 분리 · 무료 전자책 비밀 주소·안내 화면(giantstoolbox.com/book/…, 로그인 없음·검색 제외) · 원크루 사이트 공개 35번 '같이 일하면 안 되는 사람, 기회를 받는 사람'(7,838자)·36번 '기회가 비켜 가는 사람들의 열 가지 버릇'(8,748자) 발행 → 노션 [결정] 원크루 공개 자료를 네이버·구글 검색에 나오게 할지(시작 전 P1, 지금은 사이트 전체 noindex — 루크 결정 대기) · <b>11/14~11/15 직접 보고 9건</b>(완료 8 · 검토 대기 1, 11/15 매일 실행이 사이트를 갱신하지 못해 11/16에 반영): 롯데온 미러 사이트 완성(메인·마이롯데·주문내역 37건, 로컬 파일 — 수령인 개인정보 포함이라 외부 공개 금지 → 검토 후 팀원·수강생 공유 11/30 P1) · 6기 2주차 편집 영상 9편(타임라인·사이트 강의 화면·재생목록) · 6기 3주차 실시간 녹화 다시보기(목차 109개·정리 10장·유튜브 타임라인) · CS 답변 템플릿 103가지(/cs — 손님 세기 4단계·다섯 단 답, 따뜻한 긴 답으로 전면 수정) · 자동소싱 설치 파일 v5.11 · 자동등록 설치 파일 v251(릴리스 직접 받기 주소) · 관리자 보고서 칸 + 분석 보고서 3편(/admin/reports — 7주 접속·원크루/일십백천 관심·무료 자료 관심) · 원크루 사이트 30일 접속 분석(사람 방문자 11명 안팎, 11/11 칼럼 카톡 공유 날 8명 — 관리자 '열람 기록' 칸 만들지 P2) · 원크루 값어치 계산기 초안(검토 대기 — 실제 숫자·넣을 자리·공개 여부 결정, 노션 P1 진행 중) · 노션 완료 3건 더: 자동등록 v244·v245(묶음 고시가·사진 한 번만) · 진행 중 v246·v248(P 없음) · <b>루크 결정 대기 2건</b>(노션 진행 중, P·기한 없음): 매출 관리 화면(출고 요청/완료를 자동 집계, 상품별 매입가 칸 필요) · 바깥 동기부여·사업 글 매일 자동 재편집(남의 글 재편집은 저작권상 불가 → 사실만 가져와 새로 쓰고 루크 확인 후 발행, 주 2~3회) · <b>11/16 직접 보고 2건</b>: 수강생 후기관 열기(giantstoolbox.com/reviews — 본인 동의한 후기만 공개, 두 편은 동의 전) · 심화·예외 상황 자료실 신설(카탈로그 최저가가 공식몰보다 수상하게 쌀 때 — 승인 수강생만) · 노션 완료 6건 더(11/16): 거인의 창고 테스터 기록 삭제 · 추석 특강 3강 운송장 오류 화면 그림 · 소명자료 ⑦ 정품 소명서 · 꼬리물기 키워드 카테고리 규칙 · 신규 가입자 4기 등업 · 추석 특강 1교시 공지 3개 + 6기 2주차 공지 칸 복구 · 11/16 1:1 코칭(69분)에서 코치진이 소싱 자동화 프로그램 설치·매뉴얼 전달 약속(매뉴얼 없음) → 노션 새 항목(11/24 P1 추정) · 11/17 직접 보고 2건(완료): 관리자 무료 PDF 자료실(공방 /admin/pdfs — 상황 꼬리표로 골라 안내문+주소 복사, 새 PDF는 private/secret + secretFiles.ts + 배포) · 1기 모임 스터디 PDF '상품 소싱과 스토어 점수'(12쪽·인포그래픽 23개, 페널티 기준은 2025년 말 공개 자료) · <b>11/18 직접 보고 7건(완료)</b>: 거인의 창고 입고 검수 고시 기준 제목+검수 사진(7일 보관) · 용량·규격 자동 채우기 · 마이페이지 '요청자료' 칸(수동 상품 등록 강의 4구간) · 입고 검수 사진 휴대폰 촬영(QR) · 7기 수강생 1명에게 6기 강의 열기 · 6기 수강생 1명 접속 통계 분석(설치 단계에서 막힌 듯 → 개별 연락 권장) · 6기 2주차 ⑦ 판매장부 받기 단추 맨 위로 · <b>11/18 채팅 '셀러들의 도매몰'</b>: 수강생 폐쇄 선착순 도매몰 1차 제작·배포(sellers-dome.vercel.app, 회원은 도구공방 Supabase 공유) — 루크 몫 입금 계좌·푸터 사업자·통신판매업 신고번호·Vercel 2단계 인증 · [결정] 결제 = 무통장 기본 + 카드(토스) 선택 · [조사] 자동입금확인·현금영수증 의무(진행 중) → 우선순위 새 항목 · 박태경 9·10회차 교육자료 3건 발행(원크루 사이트, 노션 완료) · <b>11/20 직접 보고 9건(완료 8 · 막힘 1 → 11/21 새벽 완료)</b>: 6기 강의실 맨 위 자동소싱·자동등록 프로그램(수강생 1명 6기 열기) · 관리자 빨간 상황창(답 안 끝난 상담 5건·반복 질문 2가지 — 로그인·비밀번호, 프로그램 설치) · 수강생 1:1 특강 화면(공개 전 — 루크 몫: 선택지 6곳 고르고 「공개해」 + 30분 통화 일정, 노션 P·기한 없음) · 1:1 상담 신청 링크 3곳(마이페이지·6기 강의실·상담봇) · 상담 「강사 확인요청」+내 문의 게시판+관리자 답변 · 강의 영상 주소 보호(챌린지 학습관은 승인 수강생 누구나 — 루크 결정) · 6기 4주차 안내 화면 · 원크루 라이브 특강 구조 확인(막힘) → 목차+1~3장 공개(/live) · 노션 완료 추가 2건: 소명자료 자료실(팔면 안 되는 상품·소명 제보 목록) · 4주차 임시 다시보기+덱별 강의안 46개 · 루크 몫 1건 더(P·기한 없음): 2기 비회원 문의(11/8) 「강사 답변 달기」 · <b>플라우드 11/20 상담 회의(140분)</b>: 6기 수강생 한 분이 접속 승인 약 2주 지연으로 프로그램을 못 씀(원인 확인 필요) · 등록 40~50개 수익 없음·역마진 반복 → 원격 설치 코칭(11/23~24)·주 1회 점검(11/24 P1) · 11/27 사용 결과 보고 환불 여부 논의+강의업체 환불 규정·정산 일정 확인(11/27 P1) · 가입 승인·상담 요청 확인 주기·담당(11/30 P1 추정) → 노션 새 항목 3건 · <b>11/21~11/22 직접 보고 40건</b>(원크루 사이트 27 · 키티티 논문 설문 13): 라이브 참석 신청 폼+관리자 목록+텔레그램 알림 · 목차 카운트다운 · 6장 구조+선택 동의 · 신청·열람을 공방 DB 표로(회원 번호, 일별 집계 — 막힘 → 11/22 '신청자별 자료 읽기 기록+「내 라이브」'로 완료) · 설문 1~6장 문구·목표 금액·자료 잠금 · 관리자 아이디 변경·로그인 잠금 해제 · 문구 점검 90곳 · 소개 다시 짜기+비용·결제 화면 · 라이브 보상 전자책(수익화전략 36편)+바로 열기 · 단톡방 비밀번호 표시 · 신청자 전용 영상(비공개) · 라이브 전 손볼 곳 10가지 · 논문 설문 /survey/ 배포→결과 화면(통계·비밀번호 — 막힘 → 비밀번호 설정으로 완료)→편집 모드·추첨 참여 화면 · <b>노션 완료(툴박스)</b>: 운영 개선 3가지(승인 근거·상담창·「내 강의실」) · 사이트 운영 점검 보고서+감시 장치 · 심화 자료 ② · 촬영 질문지 v1~v4 · 예약 관리 회원 표 · 개인정보처리방침 한 줄+온도표 명령 · 하루 운영 체크리스트 /routine · <b>멘토루크 예약시스템 → 공방 이식</b>([결정] 11/21, 진행 중): 표 9개·시트 자료 이전 완료 → 관리 화면·자리 규칙·캘린더 다리(11/22 P0) → /reserve 신청 화면·휴대폰 번호 승계 로그인 · <b>셀러들의 도매몰</b>: 예시 상품 9개 구색(완료) · 퀵뱅크 자동 입금확인(11/28 P1, 오픈일 뒤 조정) · 상황판 피드 354건 · <b>11/23 노션 완료 3건</b>: 관리자 첫 화면 정리(사람 찾기+메뉴 6묶음) · 카드뉴스 맨 위 「영상으로 보기」+청문회 영상 · 청문회 영상 팝업 알림 · <b>11/23~24 직접 보고 26건</b>(완료, 막힘 0 — 원크루 라이브·온도표·강의 모드·모집 카드 뉴스·키티티 설문 추첨 화면 2건) · 상황판 피드 380건 · <b>11/24 직접 보고 11건</b>(모두 완료, 막힘 0): 원크루 특강 다시보기 화면 → 공방 회원만 · 정리본 특강 후기·전자책 124→132쪽·장 시작 두 쪽·장 첫 쪽 남색 · 공방·원크루 최근 24시간 접속 그래프 · 온도 다시 재기·시간별 온도 변화 그래프 · 키티티 사이트 비밀 자료 받기 링크·짧은 주소·설문 끝 화면 상표출원 링크 + 노션 완료 13건(마이페이지 개편·신규 수강생 셋팅 저장·예비수강생 안내 띠·강의 모드 공방 이식+상품 소싱 공부 5장·/recap 정리본 배포·확인 대기 승인·뷰셀 4기 명단 매시간 자동 승인·관리자 바로 승인 · 셀러들의 도매몰 3건: 스마트스토어 상품 781개 가져오기(공개 761·손해 숨김 20)·시험 구매·당일 출고·구매/판매 현황·재고 시트 공급가로 242개 가격 맞춤 · 프로젝트 지침 교체) · 루크 몫 P·기한 없음 6건: 1:1 상담 명단 맞추기+예약 공방 완전 이식 결정(진행 중) · 1~5기 과외 0·30분 코칭만 막기(진행 중) · 상품 소싱 공부(/sourcing) 검토 후 「공개해」 · 캡처 빈자리 3곳 보내기 · 원크루 쪽 /live/recap 안내문 붙여 넣기 · 뷰셀 4기 수강생 1명 승인 판단(명단 이름 있으나 전화번호 다름) · 달바 미러 샘플 5건 검토(12/1 P1 진행 중) · 도매몰 재고 시트 확인 필요 43개(11/28 P1) · <b>11/25 노션 완료 3건</b>(직접 보고 0건): 6기 신규 수강생 1명 확인 → 6기 강의 열림 · 6기 신규 수강생 1:1 과외(2시간) 5번 넣기(예약 시트+공방 마이페이지) · 인터뷰어 수강생 2명 6기 강의 같이 듣기로 열기(뷰셀 기수 그대로) · <b>11/27 노션 완료 2건</b>(직접 보고 0건): 창고 운송장 엑셀 — 택배사·송장번호를 수강생이 올린 원본에 채우기 + 관리자 발송 완료에 송장 칸 따로 · 창고 출고 — 묶음 상품 재고를 주문 수량×묶음 개수로 빼기 + 지난 출고 재고 다시 맞춤 · 루크 몫 P·기한 없음 1건: 11/16 주문 1건(분유) 송장번호 없이 발송 완료됨 → 송장번호 알려 주면 넣기 · <b>11/30 노션 주간 정리</b>: '자동등록 전면 개편 12개 항목'(P0, 기한 없음)은 보류(P3) → 이 줄은 '자동등록 결제 눌러 본 5명 1:1 후속'(11/25 P0)에 연결 · 툴박스 승인 주기·담당(11/30 P1)은 시작 전 · <b>11/30 노션 툴박스 완료 3건</b>(예약 시스템 강사 직접 일정 안내 카드+과외 예약 · 원크루 온도표 새 규칙 적용(11/23 데이터 다시 뽑음) · 온도표 고침: 확률% 숨김·관심×형편 네 칸·연락 순서표 15명·12/7 개인 초대 통일·같은 분 묶기·12/7 매출 구간) + 루크 몫 2건(P·기한 없음): 12/7 특강 라이브 중 「15분 상담 신청」 단추 위치·문구 결정 · 관리자 권한 계정 2개(대표 계정 아님) 그대로 둘지 결정 · 12/2 노션 완료 2건(직접 보고 없음): 심화 자료실 ③ 인증번호가 맞는데도 인증이 안 될 때(전기용품·어린이제품 KC) + 6기·추석 입구 + 상담봇 답 · 창고 관리자 수정 메뉴(입고·출고·기록·재고) + 테스트 재고 41건 삭제 · <b>12/4 노션 툴박스 완료 9건</b>(직접 보고 없음): 창고 입고 수량 낱개 설명·? 그림·자동 제안 + 관리자 수정 내역(설정·재고 조정) · 심화 자료실 ④⑤⑥ 주문·배송 예외(직접전달 뒤 취소·발송지연 놓침·상자 모자람) + 상담 창 답변 · 공방 12/7 워크숍 미신청 회원 하루 한 번 팝업 · 창고 출고 요청서 골라 엑셀 받기·글자 복사 · 공방 (전)수강생 등급(초대 가입·첫 화면·잠금·관리자 목록) 배포 · 창고 출고 엑셀 낱개 출고·주문별 확인 · (전)수강생 첫 화면 영상(11/23 전체본·요약본 카드·온도표 60분+ 뜨거움) · 창고 입고 때 「낱개로 나눠 팔 건가요?」 · 심○○ 대표님 1:1 상담 한 주 2번·2시간 교육(임시) 열기 · <b>12/6 노션 툴박스 완료 2건</b>(직접 보고 없음): (전)수강생 링크 — 가입 없이 바로 특강 보기 + 손님 상담 신청(이름·전화) + 관리자 「가입 없이 본 분」 집계 · 뷰셀 1기 명단 대조 승인 확인(수강생 이름은 싣지 않음) · <b>12/7 노션 툴박스 완료 2건</b>(직접 보고 없음): 심화 자료실 ⑦ 구매처 구매제한(14개 주문·2일에 2개) + 상담 창 답변 배포 · 자동등록 프로그램 v258로 모든 받기 링크 교체·배포 · <b>LV1 도매꾹 카탈로그 수집기(12/7 채팅, 새 프로젝트명)</b>: [결정] 사진 비교 상위 15개까지 + 네이버에만 모델번호 있으면 제외(v4.15.0 — 못 찾는 상품 AI 비용 절감, 무명 도매↔브랜드 모델 가짜 마진 제외) · v4.15 실전 최적화 완료(찾은 상품 3분→1.5분, AI 상품당 약 19원→11원, 네이버 2개 묶음이면 도매가×2 마진) — 회원은 [ver1207] zip 새로 받기 · <b>12/8 노션 툴박스 완료 2건</b>(직접 보고 없음): 12/7 워크숍 신청자 전용 다시보기 팝업 + 마이페이지 원크루 소개 카드 + 관리자 /admin/ws1207 · 미니쌤 수강생 1명을 루크 6기로 임시 수강 처리(화면 표시 「미니쌤 수강생 (임시 루크 수강)」) · <b>12/8 직접 보고 5건</b>(원크루 사이트): 상담 전 질문지(유형별) · 문의자별 개인 링크 · 링크 주소 보이게 · 답 조회 · 강사 런칭 소개 페이지 — 모두 완료, 막힘 0 · <b>12/9 노션 툴박스 완료 5건</b>(직접 보고 없음): 공방 원크루 안내(/guide) 팝업(본 뒤 24시간마다, 가입 신청자 제외) · 팝업 누른 분 기록+관리자 명단 /admin/onecrew-guide+알림 훅 · 임시 수강생 한 분 전용 안내 상자(4주차 완강 시 1:1 교육 안내) · 12/7 워크숍 다시보기 /replay(영상+강사 지원 알림+원크루 배너) · 특강 다시보기 타임라인(/replay/1123) · <b>LV1 수집기 12/9</b>: v4.15.1 — AI 크레딧 떨어지면 즉시 멈춤·알림(예전엔 빈 응답을 '같은 상품 없음'으로 처리해 30일 건너뜀), 제미나이 크레딧 충전 후 8시간 시험 재개(4개 카테고리 363개) — 회원은 [ver1209] zip · <b>스마트스토어 판매자센터 미러 3차</b>(12/9 채팅, 12/16 P1 진행 중 — 달바·롯데온 미러와 같은 계열, 개인정보 포함이라 공개 금지) · 12/9 직접 보고 15건은 위 특강 줄 · <b>12/13 06:41 기준 — 12/10 밤~12/11 새벽 직접 보고 5건</b>(모두 완료, 막힘 0): 원크루 크루 자료실 첫 상담 교육자료 한 곳 추가(12/10 통화 녹음 기반, 레슨 6개·그림 16개) · 하루 비서 맥 메뉴 막대 앱 완성·설치 · 자산관리사 아침 8시 소비 브리핑 실패 고침(9/15 이후 매일 실패 → 맥 자체 예약으로 교체) · 하루 비서 구글 캘린더 연결(5분마다 스스로 갱신) · 원크루 크루 개인 페이지 100문 100답(본인·관리자만) · 노션 12/10 완료 4건: 뷰셀×멘토루크 연말 스페셜 6주 과정 소개 페이지(/viewcell-luke)+관리자 화면 · 하루 비서 앱·캘린더 연결(프로젝트 '하루 비서') · 자산관리사 브리핑(프로젝트 '자산관리사') — 하루 비서·자산관리사는 루크 개인 생산성 도구(필터 1: 자산으로 남지 않음, 시간 절약 효과만) · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: <b>12/11 낮~12/12 오후 직접 보고 32건</b>(완료·done 22 · 진행 중 1 · 확인 대기 8 · 막힘 1 → 해결) — 하루 비서 9건(스프린트·마라톤 집중 모드 · 작은 창 크기·기본 모니터 · /하루위젯 명령 · 캘린더 쓰기 허용 → ✅·⏭·늘림 캘린더 반영 · 뒤 일정 저절로 당기기·밀기 · 막힘 1건 'Apps Script 허용'은 15:43 허용 완료로 해결) · 카톡 비서 9건(맥 카카오톡 읽기·보내기 시험 → 1단계 위젯 → 방 분류 → 답장 선택지 → 상담 중 자동 안내 스위치 → 결재 모드·운영 단톡 홍보글 — 확인 대기 8건: 루크 '계속'·손쉬운 사용 허용·나와의 채팅 시험, 노션 12/31 P1 진행 중) · 원크루 사이트 12건(위 특강·강사 런칭 줄) · 라이브 페이지·신청 감시 2건(위 12월 현금 줄) · 노션 12/11 완료 15건 중 툴박스 7건(라이브 페이지 6·신청 페이지 뼈대) · 이 줄 data-n은 자동등록(da83f587fbc6, 12/13 주간 정리로 보류) → 스마트스토어 미러 3차(12/16 P1 진행 중)로 교체 · 하루 비서·카톡 비서는 루크 개인 생산성 도구(필터 1) — 이틀간 직접 보고 32건 중 18건이 여기에 들어감, 라이브 D-3에 시간 배분 확인 · <b>12/14 06:41 기준</b>: 12/13 노션 완료 1건 — 무료 라이브 오늘의 혜택 12/13 '12~2월 겨울 유망주 키워드 100'(데이터랩 순위 기반 PDF 7쪽·미리보기 카드 3장·단톡방 소개 그림, 프로젝트 '루크 툴박스', 16:07 KST) · 12/12 14:00 이후 직접 보고 커밋 0건 · 스마트스토어 미러 3차(이 줄, 12/16 P1) 진행 중 그대로 · <b>12/15 06:41 기준</b>: 12/14 노션 완료 1건 — 무료 라이브 오늘의 혜택 12/14 '2027 부업 비교표'(부업 18가지 별점·살아남은 10가지 2027 전망, 카드 12장·PDF 12쪽, d9fca3351be5, 21:43 KST) · 스마트스토어 미러 3차(이 줄, 12/16 P1 진행 중) 그대로 · <b>12/16 06:41 기준</b>: 12/15 노션 완료 5건(프로젝트 '루크 툴박스', P 없음) — 환불 수강생 1명 차단(공방 유료 자료·6기 같이 듣기·프로그램 0원 끔 + 자동등록·자동소싱 로그인 중지, 환불 차단 목록 신설, 20:05 KST) · 12/16 라이브 1교시 강의안 페이지 /viewcell-luke/deck-1 46장(21:26) · 통이미지 판 270쪽(21:56) · 오늘의 혜택 12/15 '온라인 판매의 민낯' 카드 14장+전자책 25쪽(22:47) · 캔바 4기 발표자 메모 213장+표시 16장(12/16 01:04) · 12/15 직접 보고 커밋 0건 · 스마트스토어 미러 3차(이 줄, 12/16 P1 진행 중) 당일 · <b>12/17 06:41 기준</b>: 12/16 노션 완료 11건(프로젝트 '루크 툴박스', P 없음) — 2교시 deck-2 56장(04:43) → v3 60장 교체(08:34) · 3교시 deck-3 27장+1교시 혜택 장(08:34) · 캡처 자리 채우기(09:16) · 1교시 5일 사용권 장 이동(09:27) · 38번째 장 그림으로(09:30) · 집중반 10명 3장+6주 결제 페이지(09:52) · 발표 화면 새 창(09:52) · 6주 일정 매주 토 14시 12/19~1/23(10:06) · 6주 결제 페이지 공개(11:28) · 3교시 새 디자인(11:28) · [결정] LV1 수집기 v4.16 마진>매입원가 '확인 필요' 표시(09:19) · 새 P0 2건(기한 없음, 진행 중): 자동상품등록 5일 무료 체험판 서버·배포(ed71b70fdacf, 담당 미기재 — 설치·가입·등록 1건 성공) · 도매꾹 수집기 5일 체험판 실제 시험 후 배포(fbfd33cb1bf3, 로그인 서버 v13) · [결정 대기] 수강생용 자동 컨설팅 SaaS(ff0d8bcc6727, 12/31 P1) — 필터 5: 새 불씨, 엔진 3개 제한 · 스마트스토어 미러 3차(이 줄, 12/16 P1) 기한 지남, 진행 중 그대로 · 12/16 직접 보고 커밋 3건(크루원 상담 준비 화면 · 1회차 교육자료 · 고침) · <b>12/19 06:41 기준</b>: 12/18 노션 완료 5건(프로젝트 '루크 툴박스', P 없음) — 6주 결제 페이지 맨 위 다시보기 영상 2편(13:19) · 공방 소명자료 ⑧ 위수탁 위반(발송처 다름) 소명서 예시문 워드(17:03) · 예시문으로 수강생 한 분 개별 소명서 워드(17:37) · 공방 새 상품 페이지 /desk 「1월 사무실 동행 (3자리)」+관리 /admin/desk(결제 주소·남은 자리·확인 필요 3칸, 20:48) · 결제 페이지 2차 앵콜 다시보기·3편별 주제·라이브 중 공지 내림(23:15) · 새 P0: 도매 소싱 프로그램 완성 토요일(12/19)까지(f4d54924ff99, 12/18 등록 진행 중 — 도매꾹 수집기 5일 체험판(fbfd33cb1bf3)과 같은 줄기인지 확인 필요) · 5일 체험판 2건(ed71b70fdacf·fbfd33cb1bf3) 진행 중 그대로 · 미러 3차(이 줄, 12/16 P1) 진행 중 그대로 · 12/18 직접 보고 커밋 0건 · <b>12/21 06:41 기준(이틀치)</b>: 12/19~12/20 노션 완료 9건(프로젝트 '루크 툴박스', P 없음) — 도매 자동 소싱 프로그램 수강생 전용 받기 메뉴(/setup·6기 강의실)+1월 특강 안내(12/19 09:05) · 연말특별반 전용 강의실(/yearend)·1주차 커리큘럼·관리자 명단 + 6주 과정 결제 페이지 → 설명 페이지 전환(10:08) · 명단 기수 '연말특별반' 정리 + 거인의 창고·사서함 숨김(12/20 17:25) · 관리 화면: 주차 과제 체크·집중반 코칭 100일·스토어 연결(커머스 API)·매니저/스탭 권한(17:46) · 공방 공지사항 메뉴 /notice(강사 휴가 안내, 22:02) · 공방 상담: 답변 창고(등급별)·AI 답 고르기·같은 질문 두 번=강사 카톡·매일 05:30 답 쌓기(22:54) · 연말특별반 사업일지 /yearend/journal(22:54) · 스탭 3명 임명·운영자 2명 해제·자리별 색 입구(12/21 04:03) · 주간 매출왕(1월 4주) 행사 페이지·일요일 신청 양식·관리자 발표/입금/후기(05:19) · 도매 소싱 프로그램 완성(f4d54924ff99 12/19 P0) 진행 중 그대로 — 받기 메뉴 완료 보고로 보아 완료 처리 대상 · 5일 체험판 2건·미러 3차(이 줄) 진행 중 그대로 · 12/20~12/21 직접 보고 커밋 2건은 원크루 사이트(아래 원크루 줄) · <b>12/22 06:41 기준</b> 12/21 완료 보고 3건(KST): 공방 무료 자료 「오늘의 동기부여」 메뉴 + 매일 아침 8시 자동 한 편, 카톡 글 복사 단추(09:13) · 연말특별반 1주차 강의 영상 타임라인(30개)·배운 것·과제·보충 자료 페이지, 6기 강의실도 영상 맨 위로(13:26) · 공방 주간 매출왕 팝업(하루 한 번)·원크루 팝업과 안 겹치게 + 팝업 누른 비율 화면·감시(14:00) · <b>12/23 06:41 기준</b> 12/22 완료 보고 2건(KST): 연말특별반 1:1 상담 정리 3종(내 상담·전체 통계·관리 기록)+시트 탭(10:14) · 주간 매출왕 신청 양식(판매 분석 캡처 안내·총/순 판매금액·결제건수·후기, 13:05) · 12/23 등록: 자동소싱 네이버 접속 차단 완화 수정(c5e13d06c3b7 12/27 P0 — 플라우드 12/21 상담 약속) · [보류] 맥북 교체는 1월 입금 확인 뒤(c44807c8600a P3) · <b>12/24 06:41 기준</b> 12/23 완료 보고 2건(KST): 공방 「공지 올리기」 관리자 화면 — 팝업·맨 위 띠 선택, 기수·반별 대상, 기간(13:58, d76d7409924d) · 연말특별반 12/22 통화 9건 플라우드 제목 정리+상담 정리(본인·통계·관리) 추가(23:16, cdd92322ca4a) · 12/24 등록: 원크루 시스템 안건 5건(c49c0d980396 12/31 P1 — 내부 몰·찜 해제·KC 인증 자동 확인·판매 제한 브랜드 제외·키워드 성과 데이터 소싱 제외/경고 팝업·자동 등록 결제 한도, 플라우드 12/23 박태경 13회차) · 12/22 상담에서 자동 소싱 결과 불일치·자동 발주 다운로드 불가 2건(c73b8ad0702a 12/27 P0) · 자동소싱 네이버 차단 완화(c5e13d06c3b7 12/27 P0) 시작 전 · <b>12/25 06:41 기준</b> 12/24 완료 보고 0건 · 12/27 P0 2건(자동 소싱 불일치·다운로드 c73b8ad0702a · 네이버 차단 완화 c5e13d06c3b7) 시작 전 · 12/24 등록 없음 · <b>12/26 06:41 기준</b>: 12/25 완료 보고 — 원크루 운영 사이트 3건(판매 리포트 연습 화면 /admin/mirror/sales-report 관리자만·'임의로 만들기'·대표님 전용 월간 점검 화면 배포, 교육용 예시 화면 표시는 루크 확인 대기) · 메신저 만들기 특강용 '대화 화면 만들기' 프로그램+간편 모드 2건(직접 보고 2건, 다음: 루크가 실제 특강 대본 넣어 보기) · 지출 분석기 1차(브라우저 안 계산, 원크루 사이트 연결은 12/31 P1 진행 중) · [결정] 네이버 검색은 naver_view 도구로 통일 · 12/27 P0 2건(자동 소싱 불일치·네이버 차단 완화) 시작 전 · <b>12/27 06:41 기준</b>: 이 항목(자동등록 전면 개편) 자체가 12/27 주간 정리로 진행 중 → 보류(12/9 이후 갱신 없음) — 줄은 기록용으로 둠 · 12/26 완료 보고 3건(공방 소명 자료 ⑨ 정품 소명 메일 양식 · 소명 쪽 예민 상품 리스트 3칸+게시판+1차 조사 목록 · 연말특별반 2주차 강의 화면) · 미러 사이트 3차(d49833146062)·카톡 비서(f58aaa5b6fee) 보류 · 12/27 P0 2건(자동 소싱 불일치·네이버 차단 완화) 12/27 기한, 시작 전 · <b>12/28 06:41 기준</b>: 12/27 직접 보고 2건(14:36 스마트플레이스 예약·주문 교육자료 초안 · 15:00 키티티 협력사 전용 페이지 — 둘 다 상황판에만, 노션 항목 없음) · 노션 툴박스 줄기 변화 0건 · 12/29 06:41 기준: 12/28 직접 보고 0건, 노션 툴박스 줄기 변화 0건 · 12/30 06:41 기준: 12/29 직접 보고 0건, 노션 툴박스 줄기 변화 0건 · 12/31 06:41 기준: 12/30 직접 보고 0건, 노션 툴박스 줄기 변화 0건 · 1/1 06:41 기준: 12/31 직접 보고 0건, 노션 툴박스 줄기 변화 0건 · 1/2 06:41 기준: 1/1 직접 보고 0건, 노션 툴박스 줄기 변화 0건</div></li>
    <li data-n="https://app.notion.com/p/41c0cf8fea0481cca041d9da1bd8c7d9"><span class="tag p0">P0</span><div class="t">물류팀 보고 체계 — 매일 18:30 브리핑(15~20분) 고정 + 사실/경험/의견 분리 보고 양식(10/27 · 기한 지남, 노션 미완료 — 도입 여부 기록 없음) → 일일 KPI(처리 건수·시간 준수·보고 적시성) 설정·1주 평가·1:1 면담(10/31) · <b>11/3 물류 회의(플라우드 40분, 17:36 KST)</b>: 물류 현장 실습 3일(11/4~11/6 수·목·금, 08~18시 — 중국 수입→쿠팡 납품 업체, 업체·일정 확정 여부는 요약에 불분명 · 노션 '블럭마트 출근 전 기업 실사 마무리'(11/10 P0)는 목표 '사업 외 개인'으로 등록돼 일정에서 제외 · 녹음·촬영은 업체 동의 범위 확인) · 물류가 자리 잡으면 외부 3PL 고객·풀필먼트·오프라인 판매로 확장, 물류 수익은 담당자 성과 배분('최소 6' vs 강의 6:4 사례 — 미정) · 2027년 초 본사 서울 이전 시 강의 공간·창고 분리, 안정되면 창고 추가 임대(2027 하반기) · 회사 신고 시 물류 담당 파트너 이사 등재(요약은 '메이브님'으로 표기 — 화자 <b>확인 필요</b>) → 노션 새 항목 2건(수익 배분·3PL 이용료 구체화 11/30 P1 · 이사 등재 협의 2027-01-31 P2 — 기한 추정)</div><div class="m">10/24 새벽 물류 업무 회의(플라우드 25분, 루크·리나님·뿌요) 조치 사항 → 노션 새 항목 2건: 송장 잔류 금지(미처리 0건 확인 후 퇴근) · 합배송 출고 오류 사전 신고 · 오배송·반품·재고 부족 즉시 공유와 고객 보상 표준화 · 근무표·알람(CS 시간) 의무화 · 처리량은 하루 300건 기준 탄력 조정 · 재고 신속 처리 · <b>11/8 물류 채팅</b> → 노션 [결정] 3건(바코드 기반 통합 재고 운영 · 오후 1시 이후 출고 취소 불가 — 수강생 공지 완료, 시스템 차단은 아직 · 입고 동선 2중 카트·사서함 단위 포장) + 새 항목 4건: 리나님 역할 재정의(스토어 전체 책임자 → 출고 책임자 · 시간당 40건 · 300건 초과분 알바, 11/15 P0 — 급여 조건은 공개 페이지에 싣지 않음) · 매뉴얼 v1.2 반영(메이브님 담당, 11/30) · 통합재고 수강생 약정서 초안(11/30) · 물류 시스템 과제 4건(출고 취소 차단 > 셀프 조회·챗봇 > 미출고 판정 > 바코드, 11/30) · 목표: 하루 300건 출고 체계, 디노님 = 운영책임+입고(일 30만·월 660만은 노션 기대값) · <b>11/10 운영 회의</b>(플라우드 70분, 16:14 KST, 4명): 전날 300건 넘는 출고 중 약 100건만 처리·당일도 지연 → 디노님이 물류 파트 전담 관리로 정리(인계·바코드 분류 체계 적용 → 노션 새 항목 11/15 P0) · 11/9 갤럭시 탭 2대 오배송(스토어 주문 환불, 반송 요청 → 11/12 P0) · 입고 리스트 기준(수강생이 카탈로그명·운송장 직접 입력) 도입 → 11/30 P1 · 강의 종료 후 재고조사·상품별 재고 정리 → 11/30 P1 · 물류 담당자 조건 회신 11/15(리나님 역할 재정의 항목과 같은 건, '보라님' 역할·협업 방식은 이번 주 안 결정 — 같은 사람인지 <b>확인 필요</b>) · 금융상품 수익 모델은 진행 안 하기로(11/7 [결정]과 같음) · <b>11/10 물류 현안 진단</b>(플라우드 74분, 17:36 KST, 루크·물류 담당자): 선제 보고 체계(착수 시 소요 시간·필요 지원 수치화, 퇴근 전 미결 현황 공유) 합의 · 건당 1,000원 구조에서 일 100건은 적자, 출고 전담이면 일 280~300건·월 약 600만 규모(회의 발언, 확인 필요) · 다음 주 전체 회의(11/17 화 P0 — 처음 11/20 추정, 11/11 녹음으로 확정)·물류 센터 견학 기획(11/30 P1) → 노션 새 항목 · 급여 체계 논의는 싣지 않음 · <b>11/11 물류 녹음</b>(플라우드 77분, 10:54 KST — 루크가 물류 총괄을 맡을 분(요약의 '대표님', 디노님으로 추정 · 같은 사람인지 <b>확인 필요</b>)과 역할 논의): 창고 배치·전산·운영 자료를 신규 인력이 처음 봐도 3일 안에 적응할 수준으로 단순화(기능 추가보다 감추기·통합 · 인력은 1년 안팎 교체 가능성 전제) → 노션 새 항목 11/30 P1 · 총괄 후보가 일주일간 입고·출고·반품·전산·CS를 직접 측정(4시간 100건=시간당 25건 vs 메이브님 기대 3시간 100건 — 검증 전 수치) → 11/17(화) 리나님·메이브님과 역할·업무 범위 조율 자리의 근거 → 노션 새 항목 11/17 P0 · 리나님 역할 범위는 11/17 자리에서 본인이 설명 · 메이브님은 외부 고객 유치·강의 집중, 총괄이 현장·데이터 정리안 · 급여·감정 관리 조언은 싣지 않음 · <b>플라우드 11/18 메이븐 회의(129분)</b> 물류 부분: 주간 물량 약 200건(별도 처리 50~80건 기준 불명확) · 출고 담당 파트타임 vs 입고·출고/CS 분리 — 인원·시간 미정, 수강생 채용은 신중 · 물류를 별도 사업부처럼 전담 운영(공간·시스템 사용료·관리비 정해야) vs 수익 배분(이용자 불만 책임 범위) 비교, 이용자 수·입출고 건수 기준 단가 미확정 · 디노님은 원크루 가입비 전까지 수익 배분 확대 없음(루크 입장) · 물류 시험 운영 뒤 지속·담당 방식 판단, 인하우스는 점진 확대 · 2027 상반기 목표: 창고 한 곳 안정 운영으로 3PL 자리 잡기 → 노션 새 항목 1건(비용 산정 기준 주말 정리 11/23 P0 → 2주 내 12/2) · 급여·인사·개인 관계 내용은 싣지 않음 · <b>플라우드 11/20 상담(70분, 14:41 KST — 물류 업무를 맡은 팀원으로 보이는 분, 이름 없음)</b>: 물류 이용 고객 약 50명 추정(처음 60명으로 봤음) · 메이븐 물량은 본인 스토어 매출이라 물류 수익과 구분 · 강의 유입 전환율 약 10% 가정이면 강의만으론 성장 한계 → 외부 유입(콘텐츠·광고·카톡 광고)·사은품 차별화 검토(담당·기한 미정) · 고객 수·물량·인력·시간당 처리·고객당 수익 정리(대표 몫, 클로드와 검토 제안)는 물류 비용 산정(11/23 P0)·[결정 필요] 물류 수익 구조와 같은 일이라 새 항목 없음 · 인수인계·세 사람 소통 방식은 전체 회의(11/17)·역할 재정의 건과 이어짐 · 개인 목표·급여·재정 예시 수치는 싣지 않음 · <b>플라우드 11/27 사업 상담(81분, 11:18 KST — 물류 담당 파트너(이름 미상, 확인 필요)+외부 상담자+루크)</b>: 물류가 강의 사업과 섞여 실제 손익 파악 어려움 → 배송 건수·배송비·부자재비·인건비 장부 분리 먼저(기존 비용 산정 11/23 P0·[결정 필요] 물류 수익 구조와 같은 일) · 요금 건당 1,900원·마진 약 1,000원·3,000원 조정안은 회의 발언, 기준 <b>확인 필요</b> · 택배 시트–셀수다 연동·선충전금·계약은 즉시 변경 어려움 · 시간당 포장 40권·임금 대비 3~4배 가치는 상담자 예시 · 물류 담당 파트너 2027년부터 운영이사 참여 예정(언급, 역할·권한 미정) · 창고 확대·서울 사무실 이전 이해 차이 → <b>삼자 미팅 제안</b> → 노션 새 항목 1건(12/5 P1 추정) · 보상안 수치·개인 사정·다른 참석자 수입은 싣지 않음 · <b>플라우드 11/27 재고 상담(26분, 16:54 KST — 물류 담당 추정, 이름 미상)</b>: 재고 관리 화면(기존 시트 유지+별도 화면, 10분 주기 반영)·바코드 스캐너 블루투스·스캔 즉시 입력·수강생 고유번호·상품 코드·위치 규칙은 담당 몫(11/27 툴박스 창고 운송장·출고 항목과 같은 흐름) · 매입 상품 약 70%가 30일 미판매 → 월말 분류·분리·할인 회수 기준(20~50일 조정)·수강생 안내·재고 분석 코칭(예시 3만 원, 미확정) → 노션 새 항목 1건(11/30 P1 추정) · <b>11/29 노션 주간 정리</b>로 물류 P1 옛 항목 다수(매뉴얼 v1.2·통합재고 약정서·시스템 과제 4건·재고조사·입고 리스트·센터 견학·전체 회의·현장 검증 등) 보류 처리됨 — 일정에서 뺌 · <b>11/30 노션 주간 정리</b>: '매일 18:30 브리핑 양식'(10/27)은 보류(P3) → 이 줄은 '물류 운영 방식 비용 산정 기준'(11/23 P0)에 연결 · <b>12/6 회의(35분, 15:48 KST)</b>: 입고·검수 시스템·물류 앱 정비됨, 재고 위치 명확화로 출고 실수 감소 기대 · 오배송·작업 지연 발생 중 · 디노님 처리량 약 150건 추정 vs 안정화 목표 하루 500건(회의 발언, 확인 필요) · 12/7(월) 디노님 단독 처리로 CAPA 확인 → 12/10~11(목·금) 루크 현장 동행 점검 → 노션 새 항목 1건(12/11 P0) · 디노님 보상·수익 배분 조건은 서로 이해가 달라 미합의 → [결정 필요] 노션 새 항목 1건(12/12 P0 추정, 수치는 싣지 않음) · 재고자산 세금 부담·1월 정산금 중 납부액 우선 확보·컨설팅 하루 3개 이하는 발언자 2 몫(금액은 싣지 않음) · 도매가·미끼 상품 런칭(YK몰 인기 상품 조사·지역 후보 인천 등) → 노션 새 항목 1건(12/31 P1 추정, 프로젝트 확인 필요) · <b>12/13 06:41 기준</b> 12/7 디노님 단독 처리 CAPA 결과 기록 없음(노션 시작 전) · 디노님 보상 조건은 12/9 '메이븐님과 특강 수익 배분·디노님 보상 글로 확정'(12/9 P0)에 묶임 → [결정 필요] 12/12 항목과 같은 결론으로 닫힐 것 · <b>12/13 06:41 기준</b>: <b>[결정] 디노님 12/9 퇴사 → 루크·메이븐 2인 운영, 보상 합의 건 종료</b>(12/7 등록 항목이 12/9 완료 처리) → 12/7 CAPA 점검(디노님 단독 처리 → 12/10~11 루크 현장 동행, 12/11 P0)과 [결정 필요] 디노님 보상(12/12 P0)은 전제가 바뀜 — 노션 시작 전 그대로, 닫거나 '2인 체제 CAPA 점검'으로 바꿔야 함 <b>확인 필요</b>(허브 [결정 필요] 목록에서는 뺌) · 플라우드 12/9 메이브님 통화: 입고·출고 아르바이트 2명 채용(오전 입고·오후 출고) → 노션 새 항목(12/12 P0 추정) · 근무 시간·급여·시작일 미정 · <b>짚을 것</b>: L3(루크 없이 운영) 기준으로 디노 이탈은 창업자 의존도 상승 — 2인 체제에서 루크 현장 투입 시간이 늘면 사다리 역행, 알바 2명+매뉴얼로 루크 시간 0을 조건으로</div></li>
    <li data-g="developer-accounts"><span class="tag p0">P0</span><span class="tag cash">선행 조건</span><div class="t">개발자 계정 3종 등록 (Apple · Google Play · Microsoft)</div><div class="m">툴박스·영상공장·블로그타이퍼를 폰·맥·윈도우로 배포하는 모든 일의 앞단. Apple은 승인에 며칠 걸림 · 기한 10/2 지남(노션 미완료)</div></li>
    <li data-n="https://app.notion.com/p/3fc0cf8fea0481acaa81f970cc74f260"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">식스 엔진 지난 주 결과 확인(10/19~10/25 · 1주 목표·객단가 확정·500명 자산 확인·주간 고정 일정 모두 노션 미완료, 달성 여부 기록 없음 — <b>확인 필요</b> · 지난 주(12/7~12/13) 결과 기록·이번 주(12/14~12/20) 목표 모두 노션에 없음 — 지난 주 결과 확인) — 박종혁 본부장(사내 활동명 '민트', 10/21 노션 [결정]) 10/21(수) 근무 시작 → 닫을 것 다섯 중 6:4 분모는 B안(비용 차감 후)으로 확정(10/21 [결정]), 광고 첫 집행일 · 과거 CAC · 객단가 · 3개월 총액은 민트님 입력 폼(/park-terms/) 회신 대기 · 1월 자사 강의 객단가 확정(180만은 가정값 · 10/24) · 500명 자산 확인 4가지(메이브님 측 분배·회원 정의·고가 실단가·실제 재구매율 · 10/24) · 합류 전까지 카페 글·환영 동선·공지 쌓기</div><div class="m">10/17 노션 [결정] 2건: 수익 프로젝트 6개를 '식스 엔진' 체계로(엔진1 매일 고정, 5개 월~토 순환) · 거인의 도구공방을 교육+프로그램 판매 기본 사이트로(일십백천·원크루는 심화) · 10/17 설계 메모의 지연 비용(합류 1주 지연마다 루크 몫 약 1,555만 감소)·연 1.72억·CAC 3,000원·전환 10%는 모두 클로드 가정값 — 실측 전 · 같은 메모의 '10/20 라이브 → 10/25 6기 런칭'은 이 페이지의 10/25(일) 무료 라이브와 날짜가 달라 <b>확인 필요</b> · 10/18 주간 고정 일정(노션): 월 새벽·화 오후 물류, 화 19:30 메이브님 4기 라이브 참관(동시접속 최고·신청 전환·완주율 세 숫자만), 수 13~16시 합류 미팅, 금 사업자등록 정정 기한, 일 주간 리뷰·6기 런칭 — 엔진 09~12시 블록은 비우지 않음 · 루크가 고치는 '6기 무료 라이브 PPT'는 10/20용이 아니라 어느 날 라이브용인지 <b>확인 필요</b> · <a href="engine/">식스 엔진</a> · <a href="map/">지금 어디 있는가</a> · <b>11/7 대정리</b>: 1주 목표·500명 자산 확인·주간 고정 일정 항목은 노션에서 정리됨 — '1월 자사 강의 객단가 확정'(10/24 지남 · P0 미완료)만 남음 · <b>11/9 노션 완료 처리 2건</b>: '식스 엔진 1달 목표(~11/17)'(카페 1,000명·도구공방 첫 결제·전자책 1종·가을 촬영 — 달성 여부는 노션에 기록 없음, 확인 필요) · '[결정 필요] 연애상담 코스·앱 제작 정지 여부'(결정 내용 기록 없음) — 둘 다 일정·우선순위에서 뺌 · <b>11/30 노션 주간 정리</b>: '1월 객단가 확정'(10/24) 항목이 보류(P3)로 바뀜 — 식스 엔진 주간 목표·결과는 노션에 기록 없음 · <b>12/14 06:41 기준</b> 지난 주(12/7~12/13) 결과 기록 없음·이번 주(12/14~12/20) 목표 노션에 없음(11/30~12/6도 기록 없음), 객단가 확정 항목 보류 그대로 · <b>12/21 06:41 기준</b> 지난 주(12/14~12/20) 결과 기록 없음·이번 주(12/21~12/27) 목표 노션에 없음 — 12/20 [결정] '2027 최소 목표 매주 월요일 누적 점검'이 주간 점검 자리를 대신할 수 있음(첫 월요일 12/21 — <b>12/22 06:41 기준</b> 기록 없음) · <b>12/23 06:41 기준</b> 첫 월요일 점검 기록 여전히 없음(사흘째) · <b>12/24 06:41 기준</b> 첫 월요일 점검 기록 여전히 없음(나흘째) · <b>12/25 06:41 기준</b> 첫 월요일 점검 기록 여전히 없음(닷새째) — 12/24 [실적] 연말특별반 31건 기록이 주간 숫자 대신 생김 · <b>12/27 06:41 기준</b> 이번 주(12/21~12/27) 마지막 날 — 주간 결과 기록 없음, 첫 월요일 점검 기록 이레째 없음 · 12/27 주간 정리로 보류 +31(일정 32건 제외) · 내일부터 12/28~1/3 주(루크 휴가 겹침) · <b>12/28 06:41 기준</b> 12/28~1/3 주 첫날(두 번째 월요일) — 지난 주(12/21~12/27) 결과 기록 없음, 누적 점검 기록 여드레째 없음 · 12/27 노션 상태 변화 0건·새 항목 1건 · <b>12/29 06:41 기준</b> 12/28~1/3 주 둘째 날 — 지난 주(12/21~12/27) 결과 기록 없음, 누적 점검 기록 아흐레째 없음 · 12/28 노션 새 항목 2건(사업 1·사업 외 개인 1), 상태 변화 0건 · <b>12/30 06:41 기준</b> 12/28~1/3 주 셋째 날 — 지난 주(12/21~12/27) 결과 기록 없음, 누적 점검 기록 열흘째 없음 · 12/29 노션 새 항목 0건, 상태 변화 0건 · <b>12/31 06:41 기준</b> 12/28~1/3 주 넷째 날 — 지난 주(12/21~12/27) 결과 기록 없음, 누적 점검 기록 열하루째 없음 · 12/30 노션 새 항목 0건, 상태 변화 0건 · <b>1/1 06:41 기준</b> 12/28~1/3 주 다섯째 날 — 지난 주(12/21~12/27) 결과 기록 없음, 누적 점검 기록 열이틀째 없음 · 12/31 노션 새 항목 1건(원크루 사이트 교육 프롬프트), 상태 변화 0건 · <b>1/2 06:41 기준</b> 12/28~1/3 주 여섯째 날 — 지난 주(12/21~12/27) 결과 기록 없음, 누적 점검 기록 열사흘째 없음 · 1/1 노션 새 항목 0건, 상태 변화 0건 · 1/3(일) 주간 정리 뒤 1/4 새 주</div></li>
    <li data-n="https://app.notion.com/p/42c0cf8fea04818ebb72e430e8d3e249"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">키티티 토탈샵 오픈 준비 — 10/25 기한 3건 지남(노션 미완료): 헤어 기기·약제 공급처 결정(로레알 1순위 · 소개 미팅에서 7가지 답 확보 · 기존 기기 4대 철거) · 권리금 계약 인도 조건 부속 합의(중개사 문자 1~3안 → 인수·철거 목록 → 부속 합의서) · 인스타 공식 계정 구조 1장 · 10/24 아침 메모 → 새 항목 2건(10/31, 추정): 주간 촬영 출장 메이크업 계약(엑셀 방송 대표) 조건 문서화 · 헤어팀 보상안·2인 배치 손익 시뮬레이션 · 10/26 새 항목: 고대생 첫방문 20% 할인 배너(40×10cm) — 캔바 편집본은 10/27 완료 등록 2건(글자·이미지 레이어 분리 + 원본 소재로 해상도 복구, 2000×496 · 인스타 QR은 새로 받은 파일이 맞음 — 루크 확인) → 11/1 P0 '진행 중' 항목(캔바 편집본 만들기)은 같은 일이라 완료 처리하면 빠짐(11/1 지남 · 노션 미완료) · AI 생성 인물·배경 + 캔바 텍스트·QR → 인쇄 입고(10/31 진행 중, 10/26 스타일 합격 · 남은 것: 인쇄용 CMYK PDF·입고) · 10/29 새 항목 2건(P0): 지영 원장 영업신고증·면허 종류 확인 + 성북구청 위생과 문의(11/5 지남 · 노션 미완료 · 인테리어 도면 확정 전 선행 조건) · 상표 출원 — 특허고객번호 신청 + 사용 증거 수집(11/1 지남 · 노션 시작 전) · 대행 견적·지정상품 초안(11/1 지남 · 노션 P0 진행 중) · 10/29 [보고] 토탈샵 전환 영업신고·사업자등록 변경 정리(<a href="totalshop-license/">페이지</a> · 핵심 병목은 원장 본인 면허 — 피부·네일 면허 없으면 3층은 샵인샵 별도 신고) · <b>11/3</b> 키티티 홈페이지 리틀리형 전면 개편(인트로 유지·링크 한 장) + 리틀리식 관리자 편집기(/admin — 블록·프로필·디자인·기록, 옛 사이트는 archive/v5) 완료 → 링크 홈 내용 채우기(프로필 사진·버튼·사진)는 원장 몫(노션 P1, 기한 없음) · <b>11/4</b> 상담 사이트 보고 5건 완료(스킨 10개+키티티 시그니처 · 리틀리식 관리자(이전 공지·예약 메뉴, 2월 오픈 버튼) · 배경 로고(파일 미전달 막힘 → 수령 후 적용) · 원장 수정 요청 6건 · 관리자 코드 임시 변경) → 원장 몫 2건(노션, 기한 없음): 스킨·커버 사진 확정 · 2월 오픈 때 커트·펌/네일/에스테틱 예약 주소 넣기</div><div class="m">10/18 회의 녹음 4건 → 노션 [결정] 3건: 오픈 준비 순서(공간 구조 → 인원 → 원가 → 가격표 → 공고 → 브랜딩 → 1월 시공) · 인력 구조 권장안(직원 4 + 실장 2 정률, 네일·에스테틱은 3월 합류) · 프리오픈 1/26~31·정식 오픈 2/2(조건: 인테리어 계약 12/15 전, 1/5 착공, 급배수·전기 설계 11월 내) · 11월 할 일 9건(네일 세트 비교표 10/31 · 브랜딩 초안·인테리어 상담·에스테틱 기기 조사·페르소나 콘텐츠 11/15 · 주말 발품 11/22 · 손익·투자·급여 11/30 — 인테리어·기기·콘텐츠 3건은 플라우드 Action Item, 기한은 추정) · 로레알 월 약제 매입 조건(100만~300만)이 기기 지원과 묶이는지 <b>확인 필요</b> · 임대차·권리금 금액은 공개 페이지에 싣지 않음 · <a href="hair-vendor/">헤어 공급처 비교</a> · <b>11/19 화장품 제품 업체·헤어 기기 미팅</b>(플라우드 11/7 일정 조율 녹음 → 노션 새 항목 P1 — 업체명·안건은 녹음에 없음, 로레알 공급처 건과 같은 건인지 확인 필요) · <b>11/12 세무사 상담</b>(플라우드 134분, 14:16 KST — 지영 원장 토탈샵 건, 루크 동석): 네이버 플레이스 노출을 위해 헤어·메이크업·네일·에스테틱을 서비스별 사업자로 나누는 방향(관리 비용·기장료 증가는 감수) — 같은 주소라도 공간 구획 + 사업자별 임대차(또는 전대차) 계약·영업허가 필요, 실제 허용 구획·서류는 임대인·관할 기관 확인 · 기존 등록 업종 코드가 피부미용·왁싱 쪽으로 보인다는 지적 → 서류 재점검 · 분리 시 기존 사업자 지원 혜택 유지 못 할 가능성 · 간이과세 포기·일반과세 전환으로 인테리어 매입세액 환급 검토(전환 여부·시점 미확정 · 공사비 금액은 미확정) · 프리랜서 명칭이라도 정기 출퇴근·지휘 통제면 근로자성(퇴직금) · 사업자별 카드 단말기 분리 원칙 · 토탈 회원권 매출의 사업자 귀속·인센티브 계산은 미결 · 네이버페이 예약금 결제 도입함, 매출관리 프로그램은 미정 · 세무대리인이 단체 대화방 개설 예정 → <b>노션 새 항목 3건(11/30 P1, 기한 추정)</b>: 사업자 분리 서류 준비 · 인테리어 세금계산서·과세유형 · 근로/프리랜서 계약서 + 지출 구분 기록 · 정부 지원 여부는 기존 [결정 필요] 키티티 정부지원 건과 같이 확인 · <b>11/14 운영 회의</b>(플라우드 24분, 00:22 KST — '4개 미용 사업장 분리·상표·정산 체계'): 네이버 플레이스 노출·리뷰 선점을 위해 헤어·메이크업·네일·에스테틱을 사업자·플레이스로 분리 운영, 상호는 '키티티 by 지영(메이크업)'·'키티티 헤어/네일/에스테틱' 형태 검토 · 같은 주소 분리는 층별·룸별 구획(칸막이·유리문) + 입구 스틸 간판으로 증빙 · 플레이스 등록용 070 번호 3개 + 고객 노출 대표번호는 샵폰(010) 하나로 통일 · 플레이스 한 곳당 관리 프로그램 하나만 연동 → 메이크업만 메인 연동, 헤어는 디자이너 직접 등록·네일/에스테틱은 수기 · 패키지(토탈) 매출은 메인 사업자(메이크업) 매출로 우선 처리, 파트별 배분·직원 정산은 내부 양식 · 단말기 한 대로 분할 결제 업체 문의 중 → <b>노션 새 항목 4건</b>(11/15 실행): 사업장 4개 분리(11/15 P0 — 공인중개사 전대차 답변 · 구청 요구사항 · 입구 간판) · 전화 환경 · 예약·고객 관리 · 결제·정산 체계(동일 장소 4개 사업자 분리 시 단일 사업장 간주 세무·노무 리스크는 세무사 확인 — 모두 11/30 P1, 기한 추정) · 상표권 범위 검토는 같은 날 채팅 [결정]으로 정리됨 · <b>11/14 채팅 등록 4건</b>: 상표 출원 — '키티티바이지영'·'키티티'·영문 2건 문자상표 4건(44·41류, 로고 제외 · [결정] '키티' 계열은 더 찾지 않음 · 지영과 함께 특허고객번호 → 출원서 4장, P0 진행 중) · 오픈멤버 공고 수정 4건 지영에게 전달(인센 누진식·개인매출 정의·근무요일·새벽 수당·자리별 면허 — 카드 7장 v2 공유 후 카드별 선택 받기, P0 진행 중) · 공고 '근무 시간과 복지' 보완(5인 이상 여부·주말 근무일 명시·본식 새벽 조기출근 수당, P1) · 간이과세 포기신고 기한 세무사 서면 확인(1월 인테리어 계산서 환급이면 12/31까지인지 — P0, 기한 없음) · <b>11/17 채팅 '보증료 질문'</b>: 토탈샵 확장 자금 보증부 대출 신청(11/22 P0 진행 중 — 보증 기간·연 보증료율·선납·중도상환 환급 확인 뒤 신청, 노션 프로젝트명 '키티티 토탈샵 확장' · 금액·은행·조건은 싣지 않음) · 플라우드 11/17 정책자금·보증 상담 전화 2건(3분·8분)은 자금 상담이라 어디에도 적지 않음(요지: 접수 시기·심사 대상 사업장 확인 필요) · 플라우드 11/17 '계단 앞 난간 디스플레이'(1분, 19:33 KST): 어닝 대신 난간 높이에 모니터 + 아래 메뉴판·시술표 — 최종안·담당·예산·모니터 사양 미정 → 노션 새 항목(12/31 P2 추정) · <b>11/18 채팅 '플레이스 다중 등록 분석'</b>: [보고] 사업자 1개 플레이스 다중 등록 규정·사례 분석(상황판 이관 — 원칙 1사업자 1업체(2022.11~), 예외 종된사업장, 사례는 간판+시술자리 사진 소명으로 승인) · [결정] 먼저 지영 사업자로 신청 → 반려 시 네이버 소명(간판·시술자리·시술자 명단), 안 되면 다른 방안 · 노션 새 항목 2건: 사실 확인 3개(원장님 사례 등록 연도·지영 영업신고 범위·같은 호실 종된사업장 가능 여부, 11/22 P0) · 네일 플레이스 1개 테스트 신청(11/30 P1 — 4개 동시 신청 금지, 다른 업종·상호·번호) · 노션 프로젝트명 '키티티 토탈샵'(세 번째 표기, 통일 여부 확인 필요) · <b>플라우드 11/19 토탈샵 인테리어 회의 3건</b>(15:03 65분 · 16:08 42분 · 17:05 75분 — 지영 원장 + 업체 2곳 각각, 업체 비교 상담 전화 6분): 공간은 헤어·네일·에스테틱(베드 2)·메이크업(6자리 기본)·원장실·피팅룸(원장실과 연결, 포켓도어/커튼)·대기·직원 공간 · 콘셉트 블랙·스틸(실버·그레이·화이트 기본 + 블랙 포인트, 천장 화이트·벽 그레이) · 3층 바닥은 염색약 오염 고려(타일 vs 에폭시) · 입구~계단 템바 패널·로고·측면 조명(11/17 난간 디스플레이 건과 같이 볼 것) · 입주 가능 12/31 → 공사 완료 목표 1/25 → 2/1 전 3일 가오픈 → 오픈 2/1 · 업체 2곳 견적서·도면 11/23~25 수령 예정(업체 A 미용 경험·소통·근거리 사후관리 / 업체 B 꼼꼼·가격·마감 — 현장 인상, 견적 전) → 노션 새 항목 3건(견적 전 원장 결정 사항 11/25 P0 · 업체 선정 11/27 P0 · 공사·이사·오픈 일정안+현장 확인(전력·배수·간판·외부 조명) 11/30 P1, 기한 추정 · 공사 금액·지급 비율은 싣지 않음) · 11/19 녹음에 '화장품 제품 업체·헤어 기기 미팅'(노션 11/19 P1) 기록 없음 — 진행 여부 확인 필요 · <b>11/24 채팅 '상표 가이드북 큰틀 분석'</b>: 상표 셀프 출원 가이드북 전자책 28쪽 초안 v0.1(11/30 P1 진행 중 — 캡처 13장·프롤로그·FAQ 검수·뷰티랩 QR) · [보류] 상표 청년 감면 확인(P3, 가이드북에서 제외) · 키티티 설문 추첨 화면에 뷰티랩 초대·소요시간 5분(직접 보고 11/24) · <b>11/30 노션 주간 정리</b>: '공급처 결정·권리금 계약'(10/25)은 보류(P3) → 이 줄은 '인테리어 업체 선정'(11/27 P0, 추정)에 연결 · 견적 전 원장 결정(11/25 P0)·일정안(11/30 P1)·플레이스 테스트(11/30 P1)·보증부 대출(11/22 P0 진행 중)은 노션 미완료 그대로 · <b>12/4 채팅 '토탈샵 전략 설계·평가'·'오픈 회원권 설계'·'오픈멤버 채용 공고 진단'</b>: 1월 말 프리오픈 목표 · 노션 새 항목 20건(P0 14·P1 6 — 현황 질문 12개 답변·오픈 멤버 입사 확정·운전자금 3개월분 확보 방안·초기 자금 숫자 확인·지영 미수금 대응 조사·오픈멤버 공고 수정·원장 결정 받기·공고 재게시·매니저 면접·공동 보드 공유 12/6 · 세무사 회원권 과세 확인·광고 발송 수단 12/11 · 3층 영업신고 구조·회원권 설계안 v2 확정 12/13 · 고객 점수표·1차 연락 12/20 · 회원권(100~300만) 선판매·웨딩 제휴처·2027 정책자금 접수 준비·매니저 면접·노무사 검토 12/31) · [결정] 전략 설계·평가 전용 채팅 시작 · [결정] 지영 전달용 페이지 별도 저장소 배포 · [보류] 루크 보상 구조 확정(P3, 루크 지시 '나중에') · 공고 24시간 조회 약 50·지원 1명 · 임대차·인테리어·자금 수치는 싣지 않음 · <b>12/6 노션 주간 정리</b>: 인테리어 업체 선정(11/27)·견적 전 원장 결정(11/25)·일정안(11/30)·플레이스 테스트(11/30)·보증부 대출(11/22) 전부 보류(P3) → 이 줄은 인테리어 업체 3곳 비교 후 선정·예산 확정(12/20 P1)에 연결 · <b>12/5 채팅</b>: 네이버 예약 쿠폰 노출 확인+리뷰 답글+카페 등업(12/6 P0 — 쿠폰 최대 2만 원, 프로모션 12/7, 톡톡 약 3,400명 발송분, 12/4엔 예약 화면에서 안 보였음) · 인테리어 업체 3곳 비교(12/20 P1, 주말 자료 수령 → 대출·지원 자금 계획) · 키티티바이지영 다음 카페 3곳 가입·등업(최고 피부관리사 모임 12/6 · 수노아저씨 미용구인구직 12/7 · 손톱나라 12/12 — 모두 진행 중, 직접 보고 3건 12/5 17:09~17:14) · 기한 변경 2: 지영 미수금 대응 12/6 → 12/10 · 오픈멤버 공고 수정 12/6 → 12/11 · 12/4 녹음(38분, 루크+지영 원장)은 12/5 채팅이 이미 반영(순서 채용 → 인테리어 → 회원권 · 매니저·헤메 후보 면접은 상호 모델 실기, 루크는 운영이사로 참석 · 후보자 개인 정보는 싣지 않음) · <b>12/13 06:41 기준</b> 12/6 기한 토탈샵 P0 10건 기한 지남(잔금일·보유 현금 확인 · 현황 질문 12개 · 오픈 멤버 입사 · 운전자금 · 원장 결정 · 공고 재게시 · 매니저 면접 · 공동 보드 공유 · 쿠폰 확인 · 카페 등업) 전부 미완료 · <b>12/6 녹음(4분, 18:42 KST) 성신여대 메이크업 샵 블로그 운영 전략</b>: 12/4경 테스트 글이 피부결·립 포인트 주제라 샵 방문과 연결 약함 → 제목은 샵·시술 강점 어필형 번갈아, 글 하나에 주제 하나·후기 사진 1장, AI 생성 글 제외(이미지·영상만), 가격·영업시간·추가금 제외, 100% 예약제·당일 예약 전화 안내+예약 링크 → 노션 새 항목 1건(12/14 P1 추정, 프로젝트 '키티티바이지영') · 담당자·게시 주기·예약 링크 경로 미정 · <b>12/7 채팅 '데이트 준비 / main'(노션 프로젝트 '지영 샵 오픈 지원' — 새 이름, 목표 '사업 외 개인'이지만 샵 운영 업무라 일정에 넣음)</b>: 네이버 예약 할인쿠폰 미노출 원인 확인·수정(12/8 P0) · 12/10 2차 입금 확인+후속 대응 상태(12/10 P0 — 12/10 미수금 대응 항목과 같은 일) · 구인 카페(다음 '미용커플') 가입·등업+리뷰 답글(12/13 P0) · 블로그 운영 규칙(12/6) 자동화 반영(12/13 P1 — 12/7 등록 키티티 블로그 규칙 12/14 P1과 같은 일, 노션에 둘 다) · 12/13 06:41 기준 12/6 기한 토탈샵 P0 10건·12/7 수노아저씨 등급 확인 여전히 미완료 · <b>12/13 06:41 기준 — 플라우드 12/10 토탈샵 녹음 5건</b>: 면접 2건(13:27 매니저 후보 33분 · 15:42 메이크업 후보 53분 — 루크는 운영이사로 관찰 참석, 채용 여부·조건은 면접 후 결정, 노션 '매니저·메이크업 후보 면접 진행' 12/10 P0 진행 중으로 되살아남 — 후보 개인 정보는 적지 않음) · 20:52 보수·역할 분담·첫 만남 일정 조율(5분 → 노션 새 항목 12/17 P1 추정, 참석자 확인 필요) · 20:58 뷰티 비즈니스 협업(28분 — 미용실 제품 유통 아이디어, 루크: 제품 받아 파는 방식은 경쟁·재고 위험, 역공급 검토, 당장 주력 아님 → 노션 새 항목 12/31 P2 '새 불씨') · 21:39 오픈 초기 수요 검증·광고 계획(28분 — 지영 원장: 오픈 후 2개월 이벤트·유료 광고 없음 → 3개월 차 자연 수요 → 4개월 차 광고, 초기 손실 한도 미확정 / 루크 몫: 오픈 전후 1~2주 예약·직원별 업무량 점검 → 노션 새 항목 2027-02-14 P2 추정) · 12/10 2차 입금 확인(f5ffb18570dc)·미수금 대응(ffc453ea85de) 노션 그대로 · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: <b>플라우드 12/12 토탈샵 2건</b> — 19:36 '사업 컨설팅: 웨딩 토탈 뷰티샵 오픈·운영 및 협업 조건'(121분, 고객=지영 원장·컨설턴트=루크 = 노션 '12/12 19시 선릉 운영이사 역할·수익 배분 결정' d5a4fa576884, 12/4 등록 P0 진행 중 — 12/11까지 일정에 없어 12/13에 넣음): 2월 오픈·본인 제외 9명 구상, 복합 서비스 모델 시장 검증 부족, 지원 역할 1·2·3번(광고·캐스팅 / 샵 수익 지원 / 별도 수익화) — 지영은 1·2번 우선·3번 추후, 루크는 3번 전제 없이는 참여 이유 없음 → 미합의, 콘텐츠 협업 배분·시범 기간도 미합의(숫자는 적지 않음) → 노션 새 항목 1건(협업안 문서화 12/19 P1 추정) · 21:55 '운영 회의: 역할 분담·마케팅 성과·외부 제휴'(36분): 원장=최종 승인·매니저=실무 소통·운영이사=구조 정비·외부 제휴, 정기 회의 요일 미정(목 휴무·토 바쁨), 플레이스 전환율·키워드 순위 기록, 성신여대 인근 전단지 테스트, 웨딩홀 우선 제휴 → 노션 새 항목 1건(12/20 P1 추정) · 면접 항목 제목·기한 변경(12/19 — 12/10 면접 2건 완료, 12/15 추가 면접까지 보고 판단, 급여 조건은 적지 않음) · 12/13 주간 정리로 보류: 블로그 규칙(cf0810ff9b1e)·네이버 쿠폰(d3873e9ed37b)·물류 삼자 미팅(f12ac268b9ea) · <b>짚을 것</b>: 운영이사 역할·보상이 12/10 → 12/12 두 번 논의되고도 미합의 — 필터 2·3 기준으로 루크 시간 투입 대비 법인에 남는 것이 무엇인지 먼저(1·2번만 하면 루크 시간만 들어가는 소득, 3번은 새 불씨 → 엔진 3개 제한) · <b>12/14 06:41 기준</b>: 12/12 선릉 결정 항목(d5a4fa576884) 진행 중 그대로 — [결정] 기록 없음 · 12/12 녹음 2건 → 노션 2건(협업안 문서화 12/19 · 운영 체계 12/20, P1) 시작 전 · 면접 판단 12/15 추가 면접 뒤 · 플라우드 12/13 녹음 없음 · <b>12/15 06:41 기준</b>: 12/15(화) 추가 면접 당일 → 채용 판단 12/19(e430e8d3e249 P0 진행 중) · 12/12 선릉 결정 항목(d5a4fa576884)·협업안 문서화(12/19)·운영 체계(12/20) 변화 없음 · <b>12/16 06:41 기준</b>: 12/15(화) 추가 면접 결과 기록 없음(플라우드 12/15 녹음 없음) → 채용 판단 12/19(e430e8d3e249 P0 진행 중) 그대로 · 보수·역할 문서화(c32c63dc8467, 12/17 P1)·협업안 문서화(12/19)·운영 체계(12/20)·선릉 결정(d5a4fa576884) 변화 없음 · <b>12/17 06:41 기준</b>: 12/15(화) 면접 2건 녹음 확인(헤어 디자이너·매니저 후보, 12/16 플라우드 업로드 — 후보자 정보는 적지 않음) → 채용 판단 12/19(e430e8d3e249 P0 진행 중) 그대로 · <b>보수·역할 문서화(c32c63dc8467, 12/17 P1) 당일</b> · 협업안 문서화(12/19)·운영 체계(12/20)·선릉 결정(d5a4fa576884) 변화 없음 · <b>12/19 06:41 기준</b>: 채용 판단(e430e8d3e249, P0 진행 중) 12/19 기한일 · 보수·역할 문서화(c32c63dc8467, 12/17 P1) 기한 지남, 시작 전 · 협업안 문서화(d25e951b08b6, 12/19 P1) 기한일, 시작 전 · 운영 체계(12/20)·선릉 결정(d5a4fa576884) 변화 없음 · 12/18 등록: 키티티 웨딩업체 제휴 계획(e215e9c26f2f, 12/24 P1 — 노션 목표 '사업 외 개인'으로 적혀 있음, 12/31 웨딩 플래너·스드메 제휴처 첫 연결(f82feb289274)과 같은 줄기) · <b>12/21 06:41 기준</b>: 12/20 주간 정리로 보류(P3) 7건 — 인테리어 업체 선정(ff69ad0370d4)·고객 점수표·1차 연락(d2d12c3153f8)·오픈 회원권(d3e0828ecbf7)·웨딩 제휴처(f82feb289274)·정책자금(d181109f5613)·계약서 노무사 검토(ea9b905a17c3)·공동 보드 공유(d8af850aaba0) → 일정·우선순위에서 뺌(이 줄의 노션 링크는 채용 판단 항목으로 교체) · 남은 미완료: 채용 판단(e430e8d3e249 12/19 P0 진행 중, 기한 지남) · 보수·역할 문서화(c32c63dc8467 12/17 P1) · 협업안 문서화(d25e951b08b6 12/19 P1) · 선릉 결정(d5a4fa576884) · 웨딩업체 제휴 계획(e215e9c26f2f 12/24 P1) · 알바 뽑기(d880c8809726 12/27 P1) · <b>12/22 06:41 기준</b>: 12/21 채팅 '그랜드 오픈 현수막 디자인 검토' 등록 3건 — [결정] 현수막은 시안 2 레이아웃 유지, '토탈뷰티샵 전 시술'·'30% 할인'만 포인트 색으로(완료 — 색 후보 3종은 원장님과 선택, 본 출력 전 A4 시편으로 색 확인) · 인쇄 전 확정: 실제 크기·설치 높이·인스타 계정 실재·인쇄용 PDF(fad349e33311 12/27 P0 — 2~3층 외벽이라 현수막엔 QR 빼고 '네이버 「키티티바이지영」' 검색어 크게, QR 추적 링크는 1층 입간판·출입문 스티커·전단으로, 공사·채용 줄 삭제) · '전 시술 30%' 문구 유지 여부·조건을 지영 원장과 결정(df7dd5bc74bd 12/27 P0 — 1월 회원권 선판매·웨딩 할인 규칙·직원 인센티브와 충돌 확인, 30% 유지 시 기간·제외 시술·중복 불가 표기, 대안은 'QR로 오픈 혜택 받기'로 리스트 확보) · 채용 판단(e430e8d3e249 12/19) 사흘째 기한 지남 · <b>12/23 06:41 기준</b>: 12/22 등록 현수막 하단 브랜드 철학 영문 문구 넣기(d0b0df48e8a9 12/27 P0 진행 중 — 편집 툴에 넣고 실제 출력 크기에서 글자 크기 확인) · 현수막 인쇄 전 확정(fad349e33311)·30% 문구(df7dd5bc74bd) 시작 전 · 채용 판단(e430e8d3e249 12/19) 나흘째 기한 지남 · <b>12/24 06:41 기준</b>: 현수막 3건(fad349e33311·df7dd5bc74bd 시작 전·d0b0df48e8a9 진행 중) 그대로 · 채용 판단(e430e8d3e249 12/19) 닷새째 기한 지남 · 플라우드 12/22 23:56 업무 회의(2분): 1월 우선순위 — 키티티 지원사업 요건·일정 집중 검토·KDT SNS 게시 수익·비용 산정 기준(<b>확인 필요</b>)·헤어 파트 채용 조건 재검토 → 노션 새 항목(dbdcaf466da7 1/15 P1), 정책자금 조건 확인은 지영 몫 · 12/22 23:35 회의(11분): 매장 확장 자금 건은 법인 밖(금액 안 적음) · 서울 사무실·교육 공간 구상은 별도 항목(eab1779046dd 1/31 P2) · <b>12/25 06:41 기준</b>: 현수막 3건(fad349e33311·df7dd5bc74bd 시작 전·d0b0df48e8a9 진행 중) 그대로 · 채용 판단(e430e8d3e249 12/19) 엿새째 기한 지남 · 12/24 등록 없음 · <b>12/26 06:41 기준</b>: 12/25 14:37 운영 회의(44분, 원장·이사=루크) → 12/26 00:57 채팅 '키티티 전략 설계·평가' 등록 P0 3건(현수막 시안 전달 cff3fba98614 12/26 · 플레이스 매니저 권한·예약 연동 ce23cd3098de 12/26 · 지원 조건 글로 정하기 d2a81fbd01f5 12/27)+P1 웨딩 제휴 발품(d1390d5a2b31 1/4)+스튜디오 난 미팅(ca46ff23c74f 12/26 진행 중) 갱신 · 이 실행이 이사 몫 4건 추가(채용 공고 지속 게시 1/10 · 안건 추적표 12/31 · 단체 대화방 1/3 · 설 연휴 운영·유급휴가 기준 1/15) · [결정] 오픈 전 제휴는 웨딩 관련만, 오픈 이벤트 핵심은 50% 회원권·선예약 · 채용 판단(12/19) 이레째 기한 지남 — 운영 이사·메이크업·어시스턴트는 정해짐, 헤어 실장·네일 미채용 · 현수막 3건(12/27) 그대로 시작 전 · <b>12/27 06:41 기준</b>: 스튜디오 난 첫 미팅 12/26 완료(ca46ff23c74f — 노션 메모 [결정] 기간 제한 없는 장기 제휴, 1월은 가볍게 시작) → 12/27 채팅 '키티티 전략 설계·평가' 후속 4건(단체 대화방 d774ab173c12 12/28 P0 · 홈페이지 협력사 페이지 eb329ba4cf5e 12/31 진행 중 · 제휴 혜택·예약 확인 ff90ab5ea214 1/6 · 웨딩 샘플 촬영 f258a2846bf6 1/10) + 이 실행이 플라우드 12/26 미팅(54분)에서 운영이사 몫 1건 추가(웨딩홀 방문 전 제안 자료 ef77b8066e59 1/6) · 12/26 P0 현수막 시안(cff3fba98614)·플레이스 권한(ce23cd3098de) 기한 지남, 시작 전 · 지원 조건(d2a81fbd01f5 12/27 P0 현금) 12/27 · 12/27 주간 정리로 토탈샵 줄기 보류 9건(선릉 결정 d5a4fa576884 · 협업안 d25e951b08b6 · 운영 체계 c07712f0ab87 · 운영진 보수 c32c63dc8467 · 오픈 후 점검 d66865cbc2df · 지영 샵 쿠폰·입금·카페·블로그 4) — 운영이사 역할·보상은 끝내 미합의 채로 보류(<b>확인 필요</b>) · 채용 판단(12/19) 여드레째 · <b>12/28 06:41 기준</b>: 스튜디오 난 단체 대화방(d774ab173c12 12/28 P0) 12/28 기한 · 협력사 페이지(eb329ba4cf5e 12/31 P1 진행 중)는 12/27 15:00 직접 보고 '키티티 협력사 전용 페이지 추가'(검색 차단·링크 없음)로 상황판에 올라옴 — 노션은 아직 진행 중(<b>확인 필요</b>) · 12/27 14:36 직접 보고 '스마트플레이스 예약/주문 교육자료 초안'(공개 전) · 현수막 시안·플레이스 권한(12/26)·지원 조건(d2a81fbd01f5 12/27) 기한 지남, 시작 전 · 채용 판단(12/19) 아흐레째 · <b>12/29 06:41 기준</b>: <b>12/28 11:40 임대차·개업 준비 회의</b>(플라우드 80분, 임대인·원장·인테리어 업체 — 이사=루크 참석 추정) — 공과금 정산 완료·정산 잔금 12/28 지급 합의(잔금 이체 항목 e9bc9358ccee 진행 중, 금액은 노션에) · 사업자 1개 이전 후 한 사업자로 플레이스 분리 먼저(한 달 안 안 되면 사업자 분리 검토, 접수 한 달 보류) · 렌트프리 1/30까지·첫 임대료 1/31 · 본공사 1/4 시작, 완료일 미정(2월 예약 시작 — 지연 대응안 필요) · 배관 누수 수리는 임대인 부담 · 간판 1층 두 칸·2층 범위, 시안 1/2 전달 · 기존 임차인 계약 종료 12/30 → 이 실행이 임차인·원장 몫 노션 4건 등록(임대차 후속 1/3 P1 · 간판·공사 조율 1/2 P1 · 플레이스 분리 1/28 P1 · 외관·테라스 개선안 1/31 P2 — 임대인·업체 몫·금액은 넣지 않음) · 단체 대화방(d774ab173c12) 12/28 기한 지남, 시작 전 · 협력사 페이지(eb329ba4cf5e) 노션 진행 중 그대로 · 채용 판단(12/19) 열흘째 · <b>12/30 06:41 기준</b>: 12/29 노션 변화 0건 · 기존 임차인 계약 종료일(12/30, 임대인 몫) · 임대차 후속 4건(fc4871a676f6 1/3 · c7e8a33ef971 간판 시안 1/2 · d984c101ff27 1/28 · f41d39b847e6 1/31) 전부 시작 전 · 단체 대화방(d774ab173c12) 12/28 기한 이틀 지남, 시작 전 · 협력사 페이지(eb329ba4cf5e 12/31 P1) 진행 중 그대로 · 채용 판단(12/19) 열하루째 · <b>12/31 06:41 기준</b>: 12/30 노션 변화 0건 · 기존 임차인 계약 종료일(12/30, 임대인 몫) 지남 — 결과 기록 없음 · 임대차 후속 4건(fc4871a676f6 1/3 · c7e8a33ef971 간판 시안 1/2 · d984c101ff27 1/28 · f41d39b847e6 1/31) 전부 시작 전 · 단체 대화방(d774ab173c12) 12/28 기한 사흘 지남, 시작 전 · 협력사 페이지(eb329ba4cf5e 12/31 P1) 기한 당일, 진행 중 그대로 · 채용 판단(12/19) 열이틀째 · <b>1/1 06:41 기준</b>: 12/31 노션 변화 0건 · 임대차 후속 4건(fc4871a676f6 1/3 · c7e8a33ef971 간판 시안 1/2 · d984c101ff27 1/28 · f41d39b847e6 1/31) 전부 시작 전 — 1/1~3 동파 예방 기간 첫날, 간판 시안 전달(1/2) 하루 전 · 단체 대화방(d774ab173c12) 12/28 기한 나흘 지남, 시작 전 · 협력사 페이지(eb329ba4cf5e 12/31 P1) 기한 하루 지남, 진행 중 그대로 · 채용 판단(12/19) 열사흘째 · <b>1/2 06:41 기준</b>: 1/1 노션 변화 0건 · 임대차 후속 4건(fc4871a676f6 1/3 · c7e8a33ef971 간판 시안 1/2 · d984c101ff27 1/28 · f41d39b847e6 1/31) 전부 시작 전 — 동파 예방 기간 둘째 날, <b>간판 시안 전달(c7e8a33ef971) 기한 당일</b>, 기존 간판 철거 조율은 1층 공사(1/3~4) 전 · 단체 대화방(d774ab173c12) 12/28 기한 닷새 지남, 시작 전 · 협력사 페이지(eb329ba4cf5e 12/31 P1) 이틀 지남, 진행 중 그대로 · 채용 판단(12/19) 열나흘째</div></li>
    <li data-g="platform-director-meeting"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">박종혁 본부장 협업 — 10/9 회의 진행(녹음) → 10월에 정할 세 칸(차감 산정 방식 · 3PL·리셀·프로그램 매출은 6:4 밖 · 총액 인식 일치 — 10/10 다섯 칸에서 축소) 기한 10/16 지남 · 노션 미완료 · 그 전에 물어볼 한 가지: 카페 월 4,000명 만들 당시 광고비(기한 10/14 지남 · 노션 미완료)</div><div class="m">플라우드 10/9 녹음 요약: 초기 3개월 월 300만 고정(용역 형태) 요청 · 수익 6:4(본부장:루크) · 3개월 안에 네이버 카페 신규 회원 3,000명이 지속 여부 기준 · 10/21(수) 근무 시작(노션 [결정] 2건: 사내 활동명 '민트' · 강의 런칭 프로젝트 담당 · 1차 계약기간 2027-01-20까지 / 수익 배분 민트 6:루크 4, 배분 기준액 = 매출 − PG·광고비·외주비 차감 후 B안) · 1차 계약서 17개 조 + 별지 완성(<a href="park-contract/">계약서</a>) — 남은 빈칸은 민트님 인적 사항 넷(기한 10/23 지남 · 노션 미완료) → 변호사 근로자성 검토 → 서명 · 10/23 민트 회의 2건(플라우드 22분·21분): 라이브 마지노선 2027-01-20 확정 · 영상 편당 100만×7~8편 → 계약서 제8·9조 수정(외주 한도 700~800만 · 10/30) · 3,000만은 광고비가 아니라 총 예산(용역 900+광고 900+촬영 800 — 용역비 포함이면 제5조 3항과 충돌, <b>확인 필요</b>) · 10/30 미팅은 진행됐으나(플라우드 112분 — 다마고치 프로젝트 기획 중심) 객단가(180만은 가정값, 메이븐 4기는 285만)·계약서 제8·9조·3,000만 구성 결정은 요약에 없음(10/30 기한 4건 지남 · 노션 미완료, <b>확인 필요</b>) · 촬영팀은 돈벌쥐 PD님 쪽으로([결정] 진행 중) — 10/30 미팅에 PD님 참석 · 민트 건 주간 정기 회의는 매주 수요일 13시 Zoom으로(10/30 미팅), 첫 회 10/28 기획안 검토는 진행 기록 없음(노션 미완료) · <a href="oct23/">10월 23일 세 대화</a> · <a href="cash/">11~2월 현금 흐름</a> · 10/21 미팅 당일 할 일(노션 미완료): 과거 CAC 확정(3,000원 vs 6,000원) · 계정 법인 명의 개설 · 요약본·입력 폼 발송(<a href="park-terms/">발송용</a>) · 10/19 신정현 대표님 회의(플라우드): 수요일 출근에 맞춰 책상 정리·일정 조율·회식(노션 새 항목) · 3개월 총액은 양쪽 숫자가 달라 <b>확인 필요</b>(노션 메모: "천만에 전부 포함" vs "천만 + 광고 900만" — 10/21 계약서 초안의 일곱 칸 중 하나) · 6:4의 분모는 B안(비용 차감 후)으로 확정, 민트님이 A안으로 이해했을 수 있어 서명 전 별지 예시를 같이 읽을 것 · 노션 '10/8 종혁 본부장 미팅'·'3자 미팅 제안서 검토'는 미완료 — 끝났으면 완료 처리, 3자 1:1:1 안과의 관계는 정리 필요 · 시행 전 선행 조건 4가지·계약서 소유 조항(기한 10/13) · 플라우드 Action Item으로 노션 새 항목 3건(좌석·온보딩 10/19 · 유튜브 전략 10/31 · 소싱 자동화·위탁 물류 11/30, 기한은 추정) · <a href="park/">협업 평가</a> · <a href="platform/">전략 페이지</a></div></li>
    <li data-n="https://app.notion.com/p/4220cf8fea048171be43e76a428b4504"><span class="tag p0">P0</span><span class="tag cash">선행 조건</span><div class="t">변경등기 제출은 10/16 완료(노션) → 남은 것: 사업자등록 정정신고 — 노션 기한 10/16 → 10/23(금)으로 바뀜 — 10/23 지남 · 노션 미완료(10/7 취하 건 재신청 · 등기사항전부증명서 첨부) · 4대보험 사업장 소재지 변경신고(10/15 지남 · 노션 미완료) · 사업연도 확인·등록면허세·법인인감카드 사용정지(10/12 · 노션 미완료) · 법무사 10/12 상담 후속(사업자등록증 사본 문자·재방문 · 10/16 · 노션 미완료)</div><div class="m">등기 완료(등기사항전부증명서 발급) 여부는 노션에 기록 없음 — <b>확인 필요</b> · 주식 수 100만 주 권고(법무사 10/12) vs 기존 [결정] 수권주식 100,000주도 어느 쪽으로 접수됐는지 확인 필요 · 정관을 전부개정으로 가므로 '정관 찾기'(10/10)·'정관 원본 본점 조항 확인'(10/9) 항목은 완료 처리 확인 필요 · <a href="registry-forms/">등기 서류</a> · <a href="relocation/">등기 페이지</a> · <b>11/12(목) 14:00 세무사 미팅 진행됨</b>(플라우드 134분 녹음 — 요약은 키티티 토탈샵 사업자 분리·과세유형·노무 중심, 수취 주체 법인 전환·법인 매출 잡는 순서 안건이 다뤄졌는지는 요약에 없음 — <b>확인 필요</b> · 노션 '세무사 미팅' 항목(11/12 P0)은 아직 시작 전 — 끝났으면 완료 처리 대상) · <b>11/24 사업자등록 주소 정정</b>: 홈택스 법인 사업자등록 정정신고 접수 완료(본점이전 반영·제조업 삭제·종업원 0, 노션 e76a428b4504 P0 진행 중 — 기한 11/29 → 12/3로 바뀜(11/25)) → 1~3일 내 처리결과 확인 → 새 사업자등록증 PDF → 전 사무실 임차인·새 사무실·세무사 전달 → 은행·통신판매업·판매채널 주소 변경(법인 명의 리스면 리스사 통보) · <b>11/30 노션 주간 정리</b>: '사업자등록 정정신고'(10/23) 옛 항목은 보류(P3) → 이 줄은 '사업자등록 주소 정정(본점이전 반영)'(12/3 P0 진행 중)에 연결 · <b>12/13 06:41 기준 12/3 기한 지남</b>, 노션 진행 중 그대로 — 처리결과 기록 없음 확인 필요</div></li>
    <li data-n="https://app.notion.com/p/4240cf8fea0481899a31d3141f881fec"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">초월스토리 강사 협업 — 계약서 정산 기준 정리·가을 대표님 성과 숫자·일정 확인(기한 10/11 지남 · 노션 미완료) · 강사 파트너 제안서 전달·의사 확인(10/12) · 10/22까지: 2,200만 산출 근거·광고 예산 확인, 6:4 합의 서면화 (기한 10/22 지남 · 노션 미완료 — [결정 필요] 4건 포함) · 10/23 새 항목: 가을님 정산액 6:4 어느 쪽이 6인지(10/31 · 같은 날 [결정]에서 가을 6:루크 4로 확정, 항목은 미완료) · 손익분기 18명 사전 고지(11/5 지남 · 노션 미완료) · 11월 첫째 주 촬영 일정 확정·공동 기획(11/1) · 협업 모델 옵션(플레이어 vs 공동 빌드업)·배분 초안 확정(10/29 지남 · 노션 미완료) · 3주 런칭 준비(10/28 지남 · 노션 미완료 — 10/28 7기 세션에서 11월부터 강의 준비 착수로 정리) · 10/28 7기 세션(플라우드 32분+12분) Action Item → 노션 새 항목 6건: 코칭 알바 운영안(10/30 지남 · 노션 미완료) · 설치·자동등록 표준 가이드(11/1 지남 · 노션 미완료) · 촬영 장소·채널 분산(11/5) · 프로필 촬영·로드맵 1억(11/10) · 수강생 출연 협의(11/28) · <b>10/31(토) 초월스토리 회의(플라우드 76분, 15:55 KST)</b>: 가을 대표님은 뷰셀님처럼 화장품 콘셉트로 런칭 · 4주 커리큘럼 기본(6주 변형 검토) · 기본반(289만 기준)+심화 프리미엄반(컨설팅·오피스 초빙·대리등록) 이원화 검토 · 정산은 순수익 5:5 + 시스템 전체 이용 시 PG 제외 8%, 단순 강사 소개 4% · 촬영은 11월 둘째 주(프로필·모객 영상, 1회 방문 다회차) · 기수별 유튜브 출연 수강생 2명(40대 이상 여성)·라이브 출연 2명을 설문으로 선발(11/4) · 프로그램 3종(소싱·자동등록·가격관리) 수강생 무상 제공, 자동등록 AI 비용(건당 150~300원)만 실비 → 노션 새 항목 19건(P0 3건: 파트너십 계약서 초안·상호 교환 11/1(지남 · 노션 시작 전, 교환 결과 기록 없음 — <b>확인 필요</b>) · 강의 PPT 초안 → 세일즈 파트 보강 11/7 · 인베이더 최종 종료 미팅·합의서 11/7 — 11/1·11/7은 요약 기재값, 나머지 기한은 추정) · 기존 '11월 첫째 주 촬영 일정 확정'(11/1 지남 · 노션 미완료)은 회의에서 11월 둘째 주로 — 노션 기한 변경 필요 · <b>11/3 가을 대표님 계약서 검토</b>(클로드 페이지 <a href="gaeul-contract/">가을 대표님 계약서 — 괜찮은가</a>: 셀피티클래스 × 정복녀 강사용역계약서를 10/31 녹취 전문과 대조 — 합의에 없던 두 줄(인터뷰 채널 출연 RS 20% · 11.76% 결제 수수료 고정)이 65명 기준 5,022만, 루크 몫 603만 손해 · 계약서 초안은 수령된 것으로 보이나 노션 '계약서 초안·상호 교환'(11/1) 항목은 여전히 시작 전) → 노션 새 항목 10건: P0 6건(11/7 — 출연 RS 20% 변경 금지 조항 · 8% 조항 확인 · RS 20% 누구 몫 · 6:4 법적 형태 · 3층 코칭 용역계약 전환 · RS 20%가 합의에 없던 점 업체 확인) · P1 2건(수수료 요율표 요청 11/10 · 기수 광고·운영비 상한 요구 11/30) · [보류] 2건(최소 보장 강사료 · 8% 재원 회사 50%) · [결정] 3건(제한 조항 수정 없이 수용 · 8%는 광고비 내역으로 계상 · 광고 문구 보증 범위 제외 요청 안 함)</div><div class="m">파일럿 강사는 가을(정복녀) 대표님으로 확정(10/7 · 노션 '파일럿 강사 선정' 완료) · 10/8 노션 새 항목 6건: 가을 대표님 몫 2,200만 산출 근거 확인 · 광고 예산 약 4,500만(역산값 — 초월스토리 확인 전) 확인 + 상한·중단 기준 · 가을 대표님께 손익분기 인원·광고비 리스크 사전 설명 · 6:4 합의 서면화 · [결정 필요] 6:4를 숨길지 공동 기획으로 공개할지(이상 10/22) · PG 수수료 요율·실제 광고비 비율 확보(10/31) · 10/7 원크루 세션 녹음 요약: 11월 초 촬영·11월 말 런칭 언급 — 10/6 회의의 '12월 초 라이브'와 달라 <b>확인 필요</b> · 수락 시 3주 런칭 준비(10/28) · 10/6 회의 구두 합의(노션 [결정]): 루크 수수료 = PG 제외 전체 매출의 8%, 순수익은 초월스토리:강사 5:5, 289만 단일 상품 유력 · [결정 필요] 참여 범위·정산 기준 문서화·원크루 관계 유지(10/22) · 10/23 [결정] 배분: 루크 = 전체 매출 8% + 가을님 정산액에서 가을 6:루크 4(1억 기준 루크 1,634만), 8%의 기준은 10/31 회의에서 'PG사 수수료 제외 후 8%'로 언급(계약서 초안에 반영 확인) · 광고 4,500만 선회수 구조라 18명 아래면 가을님 몫 0원인데 루크 8%는 그 구간에도 나옴 — 촬영 전 직접 설명 · 10/28 세션 요지: 강의 시작 전 한 달 수강생 코칭 알바(1인 30~40분 1만원) → 라포 형성 수강생 4~5명 중 1~2명 출연 · 채널은 인베이더 채널과 분산 · 프로필 촬영은 협력사, 비용은 론칭 후 정산 · 매출 목표 1억(목표값) · 가을님 메인 스토어는 이용 정지 예정 통보를 받아 소명 회신·서브 스토어 상품 이전 진행 중(10/28) · <b>11/8 [결정]</b> 강사님 강의는 3PL이 아니라 '화장품 도매 창고'로 표현 · '가을' 호칭 폐기(내부 호칭이었음 — 새 닉네임 후보 도매언니/창고언니, 11/15 확정) · 타겟 30~40대 여성(경단녀) · 새 P0 7건(11/15): 소량 리셀 직접 시작(11월 3주, 12월 라이브용 본인 기록) · 코칭생 2~3명 동의서 · 12월 컨셉 확정('화장품 도매 창고 + 올려드림') · 도매 창고 4개 룰 → 정원 산출 · 11~12월 수익 모델별 분리 기록(런칭 전 월 500만은 목표값) · 강의 회사 채널 시청자층 확인 · P1 4건(11/30): 유튜브 촬영 플랜 · 라이브 PPT 7구간 · 메이브님과 내부 영역 분리 합의 · 등록 대행 티어·요금 — 본인 기록 없으면 가을님 런칭은 1월로 이월 판단(노션 메모) · 이 페이지의 '가을' 표기는 노션 프로젝트명 기준 · 11/10 운영 회의: 이번 달 촬영 시작·12월 런칭 목표 재확인 · 신규 강사를 한 플랫폼에만 두지 않고 복수 플랫폼 운영 검토(촬영 PD 통해 '타이탄' 측 연결 확인 · 초월스토리·셀피티 전략 논의는 긍정 평가, 다른 쪽 역량·예산은 미확신) → 노션 새 항목 11/30 P1 · <b>11/11 루크 메모</b>(플라우드 26초): 강의 업체 쪽 요청 — 프로필 사진 구글드라이브 업로드 · 유튜브 촬영·수강생 촬영 일정(상대가 정하면 우리가 맞추기로 회신) · 상세페이지 자료(수강생 매출 인증·과거 사진) 정리 전달 → 노션 새 항목 11/15 P0 추정 · <a href="chowol/">초월스토리 페이지</a> · <a href="pilot/">파일럿 강사 결정</a> · <b>11/13 채팅 '정복녀 강사 등록 자료'</b>: 강사 사전조사 시트 2종 완성(내부 정리 + 업체 제출용, 핵심 컨셉 '시크릿 도매몰' — 노션 프로젝트명 '정복녀 강사 런칭', 완료) · <b>11/16 초월스토리 PD님 통화(플라우드 9분, 23:09 KST)</b>: 11/28(토) 10~19시 촬영 — 출연 3인(정복녀 대표님 + 수강생 2, 한 분 연락 안 닿음) · 개별 롱폼 + 3인 축하파티(실제 매출 수치 확인 뒤) + 메타 광고 소재 · 도매사이트(화장품 외 가전·건기식·생활용품 포함 여부)·프로그램(소싱·등록·가격관리) 시연 · 장소는 인천 YK몰 제지 가능성 → 김포 도매창고 대안 → 노션 새 항목 2건(출연자 일정 11/21 P0 추정 · 장소·시연·수치 11/28 P1) · 통화 정리본 전자책(PDF 5쪽)은 11/16 채팅이 제작(노션 완료 — 내부 기획용, 외부 발송 금지) · <b>플라우드 11/18 메이븐 회의</b>에서 정복녀 대표님 라이브 12월 초 예정·촬영 10~19시 롱폼 5개+광고 소재 한 번에(11/28 촬영 건과 같은지 <b>확인 필요</b>) · 강의 4개월(상황 따라 3개월) 주기 · 여러 강사 런칭(가을님·태경 대표 가능성, 민트님 강의·셀피티 결과 보고 단회성 계약 검토)으로 3PL 성장에 연결 — 강사별 계약 조건·성과 기준 미정 · <b>11/21 채팅 2건</b>: 초월스토리 인터뷰 질문지 3인분(정복녀 대표님 + 수강생 2명) 자료 수집+레퍼런스 분석(11/26 P0 진행 중 — PD 필수 5문항·수치·대표 상품 가격 격차, 토요일 불가 수강생 1명 확인) · 촬영 사전 질문지 v4 배포 → 출연자 3명·PD님께 링크(11/21 전달) → 11/26 오전 PD 화면 확인(11/25 P0) · 정복녀 대표님 답변 대본 3버전(A 레퍼런스형 15장면 · B 스토리형 12 · C 숫자·시연형 12, 11/22 발행) → 루크가 고르기/섞기(11/26 P0) · <b>11/24 '다음 주 상품'</b>: 강사 모집(계약금 1,000만 + 순수익 1천 후 6:4) 설계 검토 → 수요 먼저 확인(11/30 P1, ccd34aee47b5) · [결정 11/24] 내년 최대 10명·들어오는 대로·강사마다 강의업체 돌려 배치 · 보완: 배치표·경업금지 확인·주제 분산·한 달 시작 2~3명 · <b>11/26 채팅 '원크루 / 정복녀 무료특강 기획'</b>: 정복녀 대표님 무료특강 기획(11/29 P0 진행 중, 노션 프로젝트명 '정복녀 강의 런칭' — 네 번째 표기) — [결정] 컨셉 A '엄마의 비밀 ○○ 창고' 흐름으로(이름은 흐름 보며 확정) · 전체 흐름 v1 12파트 58장 약 130분 발행(웹페이지 '엄마의 비밀 창고 특강 흐름') → 다음: 루크 흐름 피드백 → 이름 확정 · 특강 날짜·정규 강의 가격·커리큘럼 4회 주제 받기 · 수강생 사례 추가 확보 → 12월 초 무료특강으로 정규 강의(4회) 수강생 모집 · 11/28(토) 촬영(10~19시) — 진행 여부 기록 없음(11/27 녹음 2건에 언급 없음 · 출연 수강생 2명·질문지 3인분·답변 대본(11/26 P0)·김포 창고 상호명·시연 상품(11/28 P1) 노션 전부 미완료 그대로, 11/29 06:41 기준) <b>확인 필요</b> · <b>11/30 노션 주간 정리</b>: '계약서 정산 기준·가을 대표님 성과 숫자'(10/11)는 보류(P3) → 이 줄은 '정복녀 대표님 무료특강 기획'(11/29 P0 진행 중)에 연결 · 11/28 촬영 준비 3건(11/25·11/26 P0 진행 중, 11/28 P1)은 노션 미완료 그대로 — 촬영 진행 여부 기록 없음 · <b>12/5 플라우드 '[OneCrew] 정복녀 대표님 찐초보 7기'(124분, 16:04 KST — 코치=루크 1:1 코칭)</b>: 촬영 지연으로 라이브까지 준비 기간 약 한 달, 라이브는 12월 마지막 주 예상(날짜 미확정) · 핵심 청중 = 투잡·추가 수입이 필요한 30대 후반~40대 초반 초보 여성(경험 많은 언니가 동생에게 말하듯) · 강의안 최신 131쪽(약 400장 PPT 언급도 있어 버전 확인 필요) · 발표 흐름: 재고 질문 → 정답 → 주문 후 매입 원리 → 치킨집 비유 짧게 · 핵심 메시지(창고 이용 vs 리셀 원리) 미정 · 약 2주 뒤 강의 회사와 Zoom 리허설 → <b>노션 새 항목 3건</b>(리허설 12/6 16:30 P0 · 강의안·대본 정리→초월스토리 공유→Zoom 리허설 12/19 P1 추정 · 고가 상품 매일 같이 등록 12/31 P1 추정) · 상반기 강의 정착 뒤 중국 대상 부업 강의 구상은 12/5 채팅 [보류] 2027 항목과 같은 일 · 상담 분담 스텝 고용(상반기)은 항목화 안 함 · 대표님 개인 서사는 싣지 않음 · <b>12/6 노션 주간 정리</b>: 11/28 촬영 준비 3건 보류(P3), 무료특강 기획(11/29 P0 진행 중)은 그대로 · <b>12/6 채팅 '원크루 본론 PPT' 3건</b>: [결정] 본론 ver2 구조 걱정 4개=파트 4개+주제 이름표(146장, 덱 v12·대본 v8) → 도입 '처음 하면 겪는 손해 4가지'+초보자 단어로 교체(덱 v14, 150장) → 파트마다 손해→제 경험→얼마 손해→지금 해결 순서(덱 v16, 164장) → 흐름 점검 완료(덱 v18, 159장, 약 57분) · 루크 몫 2건(12/6 P0): 대표님께 사진 2장(베란다 재고·창고 전경)·파트별 실제 손해 경험·금액 받기 → 일정 추가 · 12/6 16:30 리허설은 진행됨(12/6 17:05 녹음 33분, 12/8 확인) · <b>12/6 회의</b>: 상반기 강의 안정화 우선(대표님 몫), 상급자 강의는 유기적 운영·포지셔닝 검토(노션 새 항목 12/31 P2 추정), 중국 교육 시장 조사는 하반기([보류] 2027 항목과 같은 일) · <b>12/6·12/7 리허설 진행됨(플라우드, 12/8 확인)</b>: 12/6 17:05 KST 33분(대본 '창고' 용어를 상품 조달처 vs 3PL로 구분해 수정 · 네 번째 손해 항목 원고 확인 · 대표님은 외우기보다 감정·억양 연습) → 12/7 14:50 49분(재고·공급처·창고 상품 수익 구조 시연 — 강사 몫: 공개 가능한 수치·사진 받은 뒤 강의안 수정, 수정 정리 담당·반영 시점 미정) → 12/8(화) 14:50 후속 코칭(노션 새 항목 12/8 P0) · 12/7 채팅: 본론 '물건 구하기' 문장 정리 + 창고 이야기 이동(덱 v21, 12/13 P0 진행 중 — 다음: 광고비·시간·재고 파트 같은 기준) · 12/6 리허설 항목(12/6 P0)은 진행됐으니 완료 처리 대상, 루크 몫 2건(사진·손해 금액)은 12/7 코칭에서 '자료 전달' 약속으로 이어짐(노션 시작 전 그대로) · <b>12/13 06:41 기준</b> 12/8 14:50 후속 코칭(리허설 3회차) 진행 기록 없음(12/8 플라우드에 정복녀 녹음 없음, 노션 시작 전) <b>확인 필요</b> · <b>12/9 채팅·플라우드(12/13 06:41 기준)</b>: <b>[결정] 셀피티에 정규강의 혜택 13가지·멱살반 4가지 회신 완료</b>(1:1 코칭 2시간×2회 온·오프+카톡 질문, 우수 3명 2회 추가 · 3PL 3천 원 · 대신 등록 월 100개×3달=300개 · 여러 쇼핑몰 등록 안 함 · 주문 처리 프로그램 불가 · 자동 CS 베타 · 주 수강층 50~70대 · 매주 서울 오프라인+온라인 라이브 1회 더 — 전체 기록은 프로젝트 문서 '셀피티 협의 기록 12/9') · <b>[결정] 본론 PPT: 외워서 말할 내용은 장을 나눠 화면에(17장 추가, 총 190장 · 덱 v26·대본 v21)</b> · 12/9 14:00 읽기 연습 통화 진행됨(플라우드 60분 — 재고·조달 파트 시연, 억양·강조·끊어 읽기 코칭, 대표님 과제 10페이지 녹음·12/10 연락) → 수정 제안 7가지(12/13 P0, 루크 확인 후 반영) · 노션 12/9 등록 P0 4건(12/13): <b>[결정 필요] '창고' 낱말 나누기</b>(조달처=창고, 포장·발송=다른 이름) · 상품 11개 사진·실제 수치 받기 · 본론 PPT를 50~70대 수강층·확정 혜택에 맞게 다시 맞추기(말투·무기 13가지↔혜택 13가지·4년/6년·세일즈 파트 없음 — 루크 결정 필요) · 풀케어반 전용 소싱 도구 결정(주말) + P1 3건('읽어 주기' 12/13 · 특별 경험 혜택 아이디어 12/31 · 판매 스토리 소설 초고 각색 사실 확인 12/31) + 완료 1(대본 페이지 창 크기 수정 v22 — 윈도우 실제 확인 필요) · 노션 프로젝트명 '정복녀 대표님 무료특강 본론 PPT'·'정복녀 대표님 셀피티 강의 런칭'·'정복녀 대표님 강의 런칭'으로 또 갈림 · 12/8 후속 코칭 기록은 여전히 없음 · 플라우드 12/9 박태경 세션에서 '12/28 마곡 라이브 특강' 언급 — 정복녀 라이브 날짜인지 확인 필요 · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: 12/11 채팅 3개(본론 PPT·특강 진행 기획안·원크루 본론): 본론 '손해 피하기' → '이렇게 벌고 아끼기' 4파트 206장(12/13 진행 중, 실제 숫자 교체 대기) · <b>[결정] v3는 캔바 순서 그대로, 공부방 빼기, 디자인 새 톤</b> → v3 270장 게시(12/13 진행 중, 2시간 넘는 분량 줄이기) · 바라클라바 실제 사진(12/31 P1) · 12/11 16시 대표님 통화 플라우드 반영(12/12 — 녹음 없음) · <b>12/12(토) 14시 출연자 특강</b>(진행 중, 라이브 출연 안내 페이지 직접 보고) · 12/9 등록 P0 4건·[결정 필요] 창고 낱말 12/13 시작 전 그대로 · 확인된 숫자는 300만(재고)·6개월뿐 — 나머지 예시 처리 · <b>12/14 06:41 기준</b>: 12/13 기한 본론 뒤집기(c23fa897ed21)·v3 270장(cf6a156fc7d0)·PPT 4건(e879d303bd24)·대본 읽어 주기(c1c507c6f190)·[결정 필요] 창고 낱말(d4391e19748a) 노션 그대로(진행 중/시작 전) — 완료·[결정] 기록 없음, 12/16 라이브 D-2 · <b>12/15 06:41 기준</b>: 12/15 03:40 채팅 '정복녀 대표님 특강 진행 기획안' 노션 3건(12/20 P0, 목표 유입): 대본 '하루 1시간' 표현을 실제 운영 시간과 맞게 정리(e20940a1e45d) · 셀피티에 강조 포인트 3가지 회신(d7c40c2eab81, 진행 중 — 초안 완료, 후킹 1순위 베란다 재고 실패담) · 대표님께 상세페이지 증빙 자료 10종 요청(c4e794519a44 — 코칭생 성과·매출 인증 캡처가 가장 급함) · 12/13 기한 5건(본론 뒤집기·v3·PPT 4건·대본 읽어 주기·[결정 필요] 창고 낱말) 그대로 · 대표님 실제 운영 수치는 노션 메모에만(공개 페이지엔 안 적음) · <b>12/16 06:41 기준</b>: v3 270장(cf6a156fc7d0) 메모 12/15 10:35 KST 갱신 — 대본 페이지·바뀐 장 비교 페이지 포함 게시, 바뀐 장 17개, 사진·캡처는 전부 점선 자리 → 다음: 대표님 캡처·사진 받아 넣기 · 원가 퀴즈 근거 확인 · '셀수다' 뜻 확인 · 270장 분량(2시간 넘음) 셀피티와 줄이기(진행 중 그대로) · 12/15 등록 3건(12/20 P0)·12/13 기한 나머지 4건 변화 없음 · <b>12/17 06:41 기준</b>: 12/16 14:01 '[OneCrew] 정복녀 대표님 찐초보 7기' 강의 녹음(37분) — 강의라 노션 새 항목 없음 · v3 270장(cf6a156fc7d0) 진행 중 그대로 · 12/15 등록 3건(12/20 P0)·12/13 기한 나머지 4건 변화 없음 · <b>12/19 06:41 기준</b>: 정복녀 강사님 리허설 준비+강의안 수정(ead4b8debd11, 12/18 등록 P0 진행 중, 리허설 12/19) — Zoom 리허설(cb311ff7fffa, 12/19 P1 추정)과 같은 일로 보임 · v3 270장(cf6a156fc7d0) 진행 중 그대로 · 12/15 등록 3건(12/20 P0)·12/13 기한 나머지 4건 변화 없음 · <b>12/21 06:41 기준</b>: 정복녀 대표님 라이브 강의안·Zoom 리허설(cb311ff7fffa)·스토어 매출 확대(f374f942bc3f)는 12/20 주간 정리로 보류 · 리허설 준비+강의안 수정(ead4b8debd11 12/18 P0) 진행 중 그대로 — 12/19 리허설 진행 여부 기록 없음(플라우드 녹음 0건)</div></li>
    <li data-n="https://app.notion.com/p/4200cf8fea04812d8070dce13e7dce18"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">인베이더 종료 대비 — 종료 사실(범위·시점·출처) 확인 · 메이브님과 마지막 기수 공동 대응 합의 (기한 10/8 지남 · 노션 미완료) · <b>10/31 초월스토리 회의</b>: 기존 인베이더 협업은 최종 미팅으로 정리하기로 → 최종 종료 미팅 준비·합의서 작성(11/7, 노션 새 항목 P0) · <b>11/5(목) 박○○ 대표님 미팅</b>(플라우드 123분, 11:17 KST — 신규 교육 플랫폼 운영자, 화자 2 = 루크): 인베이더 12월 이후 운영 불확실 → 별도 플랫폼 준비 중(사이트 구축·심사 약 3주, 1월 진행 안은 조율 중 — 확정 아님) · 미활용 수강생 단톡방 150개+ → 무료 챌린지·기초 강의(30~50명)로 묶어 멤버십·DB 연결 모델(상대측 전달 사례의 수익 숫자는 <b>확인 필요</b>) · 광고비는 집행 총액 공개 또는 실비+10~15% 방식 언급 · 강사 육성 — 내년부터 직강 줄이고 수강생 중 강사 발굴·지원 · 신규 기수 냉장·냉동 상품 스티로폼 추가 비용 1,000원 규칙 계획 → 같은 날 노션 [결정] <b>루크·메이브님 현 강의업체 강의 해지(메이브님은 11월 강의 마지막)</b> + 새 항목 4건(프로젝트 '강의업체 이전'): 메이브님과 통화 — 새 수익 모델 설명·상의(11/8 P0) · 돈벌쥐 PD 연결 에이전시 미팅 — 박○○ 대표님 안과 조건 비교(11/30 P1) · 1월 신규 강의 런칭 준비(메이브님, 12/31 P2) · 토요일 상담 통화 — 메이브님이 공유한 상담 희망자, 개선 의지 확인 후 진행 여부(11/7 P0) + 플라우드 루크 Action Item 2건 노션 새 항목(기한 추정): 플랫폼 논의 내용 메시지로 정리해 전달(11/7) · 2주차 강의 뒤 소싱·사입 운영 프로그램 내용 정리 전달(11/15) · 녹음 후반 개인 대화는 어디에도 적지 않음</div><div class="m">계약서의 수강생 명단·콘텐츠·후기 소유 조항 확인(10/11) · 마지막 기수 명단을 자체 채널로 옮기는 동선(10/12) · 사입 재고 처리 가이드라인(10/13) · 10/23 민트님·테디 협의 녹음(플라우드 21분): 인베이더 의장이 수익성 이유로 상품 중심 전환을 언급했고 그만둘 것이라는 소문도 확인 — 루크 "이번 과정 뒤에는 안 하게 될 것 같다" · PPT는 이번에도 네 차례 변경 · 메이븐 기수 수익은 인베이더와 5:5라 끊기면 격달 2,000만(연 1.2억) 바닥에 영향 → 인베이더 없이 돌릴 수 있는지 판단(11/30, 노션 새 항목) · 다른 기획사(PD 소개 매니지먼트)와도 가볍게 만나보기로 · <a href="invader/">인베이더 종료 대비</a> · <b>11/7 [결정] 인베이더 파트너십 종료 확정</b> — 해지계약서 다음 주 수령, 루크 6기(8명)·메이븐 4기(11월)가 마지막, 12월 강의 없음, 대기방 DB(루크 6·메이븐 4)는 우리 귀속 · 새 P0: 6기 8명 수익 계산(11/15) · 해지계약서 검토 후 서명(11/15 — DB 귀속 '우리'에 박○○ 대표님 쪽이 포함되는지 분명히) · 강의업체 이전: 11/7 [결정] 신규 플랫폼(박○○ 대표님)에 메이븐(뷰셀) 1월 런칭 + 적금 모델 → 같은 날 [결정] 금융상품(적금 모델) 건은 내년 메인 수익 축에서 제외(인베이더 종료 뒤 상품명·환급률표 받고 재검토) · 보험·적금 모델 구조 확인(11/30 P0) · 금융상품 제휴 전 수수료 합법 여부 확인(11/30 P1) · 11/10 운영 회의: 금융상품 수익 모델은 원금 손실·민원·평판 리스크로 진행하지 않는 쪽으로 의견 모음(대체 모델 미정) · 계약 해지·해지서 마무리 뒤 상대와 본격 논의 · <b>11/16 녹음 '사업 운영 현안과 파트너십·고객 대응 논의'(18분, 13:43 KST — Speaker 2=루크, 4인 대화)</b>: 의장에게 계약 종료 정중히 통보(감사 인사 + 필요 시 도움, 11/16 P0 — 노션 새 항목) · 정산 지연은 강의 보이콧 없이 지켜보기(강의가 우리 명의와 연결돼 법적·계약적으로 불리) · 다른 PD들도 미정산 — 미정산 규모·'정산 50% 수준' 발언은 회의 발언, 확인 필요 · 외부(신규) 플랫폼 사전 통화 → 조건 확인 후 정식 미팅, 복수 업체 연락을 근거로 정산 조건 협상·미팅 장소 기준(11/30 P1 추정 — 11/5 박○○ 대표님 플랫폼과 같은 곳인지 확인 필요) · 상대 파트너 몫(6개 채널 촬영 이전 제안·수강생 민원 대응)은 안 넣음 · <b>11/21 채팅 '인베이더 정산금 회수 전략'</b>: 11/10 정산이 절반만 입금 → 12/10 전액 회수 목표 — 정산 산정 근거표(11/23, 메이브님과) → 11/24 회사 명의 정산 요청 메일(11/10 미지급분 11/28까지 + 12/10분 확약, 박○○ 대표님 수신·의장님 참조) · 의장님께 마무리 인사·연말 식사 제안(11/22) · 법인·사옥 등기부 열람+증거 정리(11/22) · 현금 Plan B(11/23) · 변호사 상담(11/26~27, 채권 보전·내용증명) · 가압류 검토(11/29) · 의장님 미팅 합의서(12/3) → 노션 P0 8건 · [결정] 내년 강의 런칭 파트너 재선정(11/21, 정산 전 비공개) · 상대측 사정·금액은 안 적음 · 11/22 '빠른 대출 조사': 정책자금 안전판(11/30 P1)·단기 자금 경로(11/29 P0)·급여 지급 계획(11/29 P0) — 조건·금액은 노션에만 · <b>11/23 채팅 '인베이더 정산 확인용 네이버 전자책'</b>: 의장님께 감사 인사 + 네이버 커머스 1년 플레이북 전자책(PDF 42쪽) 발송 완료(11/23 18:25, 노션 완료) → 정산 1차 확인(미정산액·12/10 이전 지급일 서면 회신, 11/29 P0 진행 중) · 11/28까지 회신 없으면 내용증명·가압류 변호사 상담 준비(11/29 P0) · 대응 순서 — 수 메이븐님 감사 인사 / 목 박○○ 대표님 서면 확인(금액·일자·내역서 요청만) / 12/10 이후에만 의장님(11/26 P0) · 의장님 자사몰(건강기능식품) 협업·컨설팅 제안은 12/10 정산 후 검토(12/11 P2) · 11/22 기한 4건(박○○ 대표님 내역서·의장님 인사·등기부·루크 몫 정산 요청)·11/23 근거표·Plan B·11/24 회사 명의 정산 메일은 노션 미완료 — 의장님 인사는 11/23 발송으로 끝난 일(완료 처리 대상), 나머지 진행 여부 <b>확인 필요</b> · <b>11/24 노션 액션보드 개편</b>으로 원래 항목(종료 사실 확인·공동 대응 합의, 10/8 P0)은 상태 '보류' — 이 줄은 정산 1차 확인(11/29 P0 진행 중)에 연결 · <b>12/4 06:41 기준 12/3 의장님 미팅 합의서(d1e1eedb1833) 기한 지남</b>, 노션 시작 전 그대로 — 미팅 진행 여부 기록 없음(12/3 녹음 없음) 확인 필요 · <b>12/4 채팅 '인베이더 내용증명'·'인베이더 가압류'</b>: 미정산금 내용증명(메이브님 명의 — 전액 청구, 일부 수령해도 잔액 포기 아님 명시) 완성본 검토 완료 → 날인 후 우체국 창구 발송(배달증명) · 3기 잔액 즉시 / 4기 12/10 청구([결정] 12/10 연기 합의 없음 → 즉시 청구 유지) · 노션 새 항목 P0 6건(내용증명 발송·메이브님 몫 완성·발송·등기부등본으로 현재 대표이사 확인·루크 몫 미정산금 유무 확인 12/4 · 가압류 변호사 상담 잡기 12/7 · 변호사 확인(지연손해금·12/10 전 가압류·대표 개인 책임) 12/8) · 12/10 미지급 시 가압류·지급명령 · <b>12/13 06:41 기준</b> 12/4 기한 4건 발송 완료 기록 없음(12/13 주간 정리로 보류 — 끝났으면 완료 처리) <b>확인 필요</b> · 의장님 미팅 합의서(12/3)는 여전히 시작 전 · <b>12/13 06:41 기준</b> 12/4 기한 4건 발송 기록 여전히 없음(12/13 보류) · 12/5 정복녀 코칭 녹음에 인베이더 폐업 준비·강의 정산금 미회수 언급(회수 가능성 확인 필요) · 12/7 가압류 변호사 상담 · 12/8 변호사 확인 예정 · <b>12/6 노션 주간 정리</b>: 11/21~22 등록 정산 회수 항목(근거표·Plan B·등기부·의장님 미팅 합의서 12/3 등) 보류(P3) → 일정·우선순위에서 뺌 · <b>12/13 06:41 기준</b> 12/7 가압류 변호사 상담 결과 기록 없음(노션 시작 전) · 12/8 변호사 확인(지연손해금·12/10 전 가압류·대표 개인 책임) 결과 기록 없음(노션 시작 전, 12/8 녹음 없음) → 12/10 2차 지급일 — 미지급 시 가압류·지급명령 <b>확인 필요</b> · 12/13 06:41 기준 12/10 2차 지급일 — <b>[결정] 12/10 인베이더 미입금 → 자체 강의 진행</b>(뷰셀×멘토루크 연말 스페셜 6주 과정 299만, 목표 100명) · 내용증명·가압류 항목은 노션 상태 그대로(발송·가압류 실행 기록 없음) — 미입금 확정이면 지급명령·가압류 실행 여부가 결정 지점 <b>확인 필요</b> · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: 12/11 등록 <b>인베이더 스쿨 대기방(3~4천 명 추정) 라이브 공지 가능 여부 — 해지 계약서 고객 연락·유인 금지 조항 확인(12/12 P0 시작 전)</b> · 12/13 주간 정리로 보류: 내용증명·가압류 6건(c0643f3d5989) · 변호사 확인(ebd869518279) · 의장님 자사몰(c3a63c39c6d2) → 미입금 이후 회수 조치가 전부 보류 — 포기인지 보류인지 <b>확인 필요</b> · <b>12/14 06:41 기준</b>: 대기방 공지 조항 확인(d5dada02d40b, 12/12) 시작 전 그대로, 그 밖에 변화 없음 · <b>12/16 06:41 기준</b>: 대기방 공지 조항 확인(d5dada02d40b, 12/12) 시작 전 그대로 — 12/16 라이브, 대기방 공지 여부 기록 없음 · 회수 조치 보류 그대로 · <b>12/17 06:41 기준</b>: 대기방 공지 조항 확인(d5dada02d40b, 12/12) 시작 전 그대로 — 12/16 라이브 뒤에도 공지 여부 기록 없음 · 회수 조치 보류 그대로 · <b>12/25 06:41 기준</b>: 12/24 [결정] 인베이더 미정산금은 실제로 받았을 때만 나눔 — 못 받으면 루크도 받지 않음(c0533b433411, 메이븐님과 미수금 위험 공동 부담) · 4기 환불 대납 사실을 글로 남기고 정산에 더해 달라 요청(daf03ba937ec 12/31 P1, 받으면 메이븐 6 : 루크 4) · 회수 조치 보류·대기방 공지 조항 확인(d5dada02d40b) 그대로</div></li>
    <li data-n="https://app.notion.com/p/42c0cf8fea048122ac3ef0532f1afca0"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">키티티 토탈샵 — 10/8(목) 임대차·권리양수도 계약 체결(노션 완료) → 인테리어 승인 별첨 문서 준비 · 특약 수정안 협상 마무리 확인 (기한 10/11 지남 · 노션 미완료)</div><div class="m">플라우드 10/8 녹음 3건 요약: 2·3층 임대차 계약 서명·날인, 권리양수도 계약 함께 진행, 잔금일 12/31, 렌트프리 1개월, 1월 말 가오픈 계획 · 노션 '키티티 계약'은 완료 처리됨 · '특약 수정안 협상'은 '진행 중', '인테리어 승인 별첨 문서'는 '시작 전' — 끝났으면 완료 처리 필요 · 금액은 녹음 요약끼리 맞지 않는 숫자가 있어 싣지 않음(<b>확인 필요</b>) · 3층 창문 처리 방안은 인테리어 업체와 정해 임대인에게 전달(임차인 측 할 일) · <b>11/30 노션 주간 정리</b>: '인테리어 승인 별첨·특약 수정안'(10/11)은 보류(P3) → 이 줄은 '토탈샵 인테리어 견적 전 원장 결정·전달 사항'(11/25 P0)에 연결 · <b>12/6 노션 주간 정리</b>: 견적 전 원장 결정(11/25)도 보류(P3) → 이 줄은 보증금·권리금 잔금일·지영 보유 현금·기존 매장 보증금 회수액 확인(12/6 P0)에 연결 — 금액은 싣지 않음</div></li>
    <li data-n="https://app.notion.com/p/43a0cf8fea04818c9dabead4b8debd11"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">원크루 두 대표님 — 최은봉 7회차 자료 발행(10/18, 맥에서 배포) · 네이버 정품 소명 기한 10/21 전 신규 스토어 상품 DB 이관 지원(복제 API 오류 시 대응) · 정복녀 대표님 추가 강의 링크 전달(10/20) → 10/23(금) 7기 세션 진행(플라우드 45분: 한 카테고리 두 달 집중·주 100개 등록·리뷰 이벤트 유지·실마진 산출) → 11월 첫째 주 촬영 일정·콘셉트·스크립트 공동 기획(11/1 지남 · 노션 미완료 — 10/31 초월스토리 회의에서 촬영은 11월 둘째 주로, 노션 기한 변경 필요) · 10/24 클로드 코드: 정복녀 7회차(10/23 통화) 교육자료 발행·푸시 완료(노션 완료) · 최은봉 8회차(일본 직판) 자료 작성·push 완료 → 맥 배포만 남음(기한 10/26 지남, 노션 진행 중 — 배포했으면 완료 처리) · 10/26(월)부터 매주 월요일 정기 무료 특강 라이브 + 과제 첨삭 운영 시작(10/19 회의 Action Item, 기한은 추정 · 첫 회 진행 기록 없음, 노션 미완료) · 박태경 대표님 성과 평가·외부 도움 전환 결정(10/27 지남 · 노션 미완료, 결과 기록 없음) → 공동 상품 찾기 2시간 세션(10/28 지남 · 플라우드 녹음 없음, 노션 미완료 — 진행 여부 <b>확인 필요</b>) · 10/28 최은봉 세션(플라우드 24분): 정품 소명 건은 플랫폼 회수·환불로 종결 · 개인정보 위수탁 소명 연장(10/30) 요청 회신 대기(10/31 기준 결과 기록 없음) · 천안 비상주 사무실 신규 사업자등록 발급 · 일본 야구 유니폼 직판은 토요일 재무·원가 강의 뒤 지속 여부 결정(노션 메모의 11/1은 일요일 — 10/31 플라우드에 해당 강의 녹음 없음, <b>확인 필요</b>) → 루크 몫: 9회차 교육자료 발행(10/29 지남 · 노션 시작 전) · 회사소개서 개선안(11/4, 추정) · <b>11/4 세션 3건(플라우드)</b>: 정복녀 대표님 7기(58분, 17:59 KST) — 오전 9~11:30 소싱 시간 고정·하루 10건 등록·발주/CS는 오후(대표님 과제) · 가을 대표님 3주 코칭(신청 47명 → 최종 후보 5명 중 2명): 루크가 후보 3명 연락처·참여 각오 전달(11/4 약속 → 11/5) → 코칭 진행 가이드(평일 5일·하루 2시간·3주, 어려운 CS는 확인 후 응답) 정리 전달(11/9, 추정) · 스토어 소명자료 검토(11/7, 추정) · 프로필 사진은 전문 촬영(60~100만) 대신 스마트폰 촬영(11/8까지)+루크 AI 보정 — 기존 '프로필 사진 촬영·메이크업 예약'(11/10) 계획 변경 · 9회차 교육자료 발행·푸시 완료(노션 완료) · 박태경 대표(108분, 16:48 KST) — 하루 10개 소싱·일일 기록·가격관리 프로그램 매일 로그인·달바 정품 소명·리뉴얼 공지(대표님 과제) · 강의 런칭: 한 달 상담 예행연습(하루 2~3시간, 신청자 47명 중) → 기본 틀·기획안은 강사가, 협력 업체는 미팅 후 선정, 런칭 12월 말~1월 잠정, 유튜브 출연·온라인 세팅·리허설·초기 2기수 지원 → 노션 새 항목 3건(기한 추정) · 8회차 교육자료 발행 완료(노션 완료) · 노션 '강의 런칭 제안 가부 회신 대기'(11/9 진행 중) · 최은봉 대표님(30분, 14:30 KST) — 해외직판 초기 자금·인력 계획, 위수탁·정가품 소명 대응·판매처 이전 실무 논의 — 루크 Action Item 없음(과제는 대표님 몫) · 9회차 교육자료는 노션에 2건(10/29 시작 전 · 11/4 '맥 배포 필요' 진행 중) — 같은 일, 한쪽 정리 · 회사소개서 초안 검토(11/4) 결과 기록 없음</div><div class="m">플라우드 10/16 녹음 2건(정복녀 7기 · 최은봉) · 최은봉: 라로슈포제 리셀 가품 이슈로 네이버가 정품 소명 요구 — 11번가 통화 녹취는 불인정, 소명 기한 10/21 → 플라우드 10/21 세션: 장문 소명 메일 발송(수신 확인됨, 결과 미정 · 10월 말까지 연장 요청) · 비상주 사무실로 천안 사업자등록 신청 10/21(세무서 검토 중) · 개인정보 도용 신고 건 소명도 요구받음 · 일본직판(티쿤) 교육 내용은 전자책으로 7회차 참고자료에 편입(맥 배포 대기) · 10/28 세션에서 일본 야구 유니폼 직판 구조 점검: 티쿤 일본 법인 자사몰·월 정산 후 15일 지급(자금 회수 최장 45일), 일본인 직원 채용 권고 — 마진·고정비 숫자는 추산값이라 싣지 않음 · 내부 분장: 기존 스토어 운영은 직원, 사입·정식 위탁 모델 개발은 다른 직원, 대표는 일본 직판 총괄 · 박태경: 10/21 세션 2건 — 이번 주 상품 100개 등록 목표(10/25) → 성과 평가 10/27 · 공동 상품 찾기 세션 10/28 · 허위 송장 벌점 6점 · 개인사업자 소재지 분리로 사업자 3개까지·사업자당 스토어 3개 · 정복녀: 월·화 작업 공백이 주간 피크를 놓침 → 작업 일지·주 100개 등록·최저가 불일치 상품 단계 인상 후 삭제 · 7회차 자료는 10/16 발행 완료(노션) · 기한 10/20·10/23은 추정 · <b>11/7 대정리</b>: 기한 지난 코칭 후속(박태경·최은봉·정복녀 10월분)은 노션에서 정리됨 — 남은 것: 최은봉 9회차 교육자료(11/8 P0 진행 중) · 박태경 자료 회신(11/9) · 정복녀 후보 3명 연락처(11/5 지남)·2차 상담(11/9) · 신정현 자료실(11/11) · <b>11/18 박태경 세션(플라우드 2건, 15:14 60분 · 16:14 35분)</b>: 주력 카테고리 3주 지연 → 화장품 주력·가전 보조로 · 자동 소싱 엑셀 하단 누적 상품 누락 → 상·하단 확인 절차 · 재고 10~20% 지속 정리 · 공급처(책임판매업체·총판) 대량 구매 문의(대표님, 11/18) · 꼬리물기 키워드를 자동 소싱에 입력, 중단 일주일 넘기지 않기 · 교육 1~4차시 순차 공개·선행 가이드 개선안(대표님 → 강사 검토) · 다음 상담 11/27(금) → 노션 새 항목 2건(11/27 P1) · 9회차(11/4 복기)·10회차 사전·10회차(11/11 복기, 7주 추이 그래프) 교육자료 발행 완료(다른 세션, 노션 완료 3건) · 수강생 개인 사정·외부 구매 문의 건은 싣지 않음 · <b>11/20 채팅</b>: 박태경 대표님께 라이브 특강 4장 사례 소개 동의 한 줄 요청(11/21 P0 — 익명 사례, 기간은 회차 기록 실제 주 수) · <b>12/6 노션 주간 정리</b>: 최은봉 9회차(11/8)·박태경 후속 2건(11/27) 보류(P3) → 이 줄은 정복녀 대표님 강의안 정리→Zoom 리허설(12/19 P1, 추정)에 연결 · 12/5 코칭 요지는 위 초월스토리 줄 · <b>12/7 채팅 '수강생 화장품법 소장 분석'</b>: 우○○ 대표님 일십백천 1:1 컨설팅(노션 프로젝트 '일십백천 1:1 컨설팅 - 우○○ 대표님') — 1차 시장조사 35개 분석 → 추천 3개(생강청·치아씨드·도라지청, 차순위 구기자·작두콩차) 전달, 다음 주 금 20:00 컨설팅에서 공급처(위탁/사입/OEM) 확정 후 1개 진입(12/11 P0 진행 중, 목표 월 3000~5000만) · 대표님 과제: 공급처 후보 2곳씩·건당 이익 계산 · 루크: 규칙 점검·타깃 7곳 추적·리뷰 50 설계 · <b>플라우드 12/9 박태경 대표님 세션 2건(59분 16:00 · 37분 16:48 KST)</b>: 상품 등록·판매 코칭(주간 지표 9월 이후 성장 흐름 — 회의 발언, 일별 편차 큼 · 가격 관리 프로그램 업데이트 후 약 6시간 멈춤 · 일별 기록·시간대별 점검(정오·15·18·21·자정) 제안 · 화장품 업체 제안 메일) + 강사 런칭 준비(2027년 2월 중순~말 출시, 1월 촬영, 온라인/서울 오프라인/집중 케어반) → 노션 새 항목 3건(12/16 P1 · 12/20 P1 · 1/9 P1 추정) · 수강생 매출 수치·과거 이력은 싣지 않음 · 11/27 후속 2건(보류)은 이 3건으로 대체 · 12/9 09:30 원격 상담 수강생(이름 없음, 63분) → 12/12 09:00 점검 노션 새 항목 1건 · <b>12/13 06:41 기준</b>: 12/10 08:40 원크루 가입 희망 상담(39분, 상담자=루크 — 상품 판매 매출 정체·공급 차질·반품 상담 + 본인 전문 분야 강의 런칭 2027년 3~4월 구상 → 1월 참여 희망, 안내 자료 12/11 P0) — 노션 12/10 등록 '1월 예약 1명' 항목과 같은 건, 새 항목 없음 · 상담자 개인 이력·건강·자금 사정은 적지 않음 · 통화 녹음은 크루 자료실 교육자료로 배포됨(직접 보고) · <b>12/13 06:41 기준(12/12 실행 없음, 이틀치)</b>: 12/11 신규 크루 OT 48분(상담자=루크) → 노션 1건(정기 코칭 1회차 12/16 P1, 12/12 실행이 등록) · 대표님 과제(일과 기록·인력별 업무·채널별 매출)는 대표님 몫 · 12/9 09:30 원격 상담 수강생 12/12 09:00 점검(e24b7381a93e) 기록 없음(노션 시작 전) · 박태경 대표님 3건 그대로 · <b>12/21 06:41 기준</b>: 이 줄의 노션 링크(cb311ff7fffa)가 보류로 바뀌어 리허설 준비 항목(ead4b8debd11)으로 교체 · 박태경 대표님: 12/20 원크루 능력치 화면·관리자 승인 기능 배포(d31816b35351 완료, 직접 보고 2건) → 박태경 대표 초안 검토·승인(ef48acadefe8 12/27 P0, 공개 전 — 통화 12번 근거, 능력 9개 10점 기준) · [결정] 크루원 화면은 등급 글자 대신 별 다섯 개와 칸(fa5ea7a540a7) · 나머지 크루원 초안은 [보류](d038710806a8 P3, 첫 초안 확인 전 시작 안 함) · 등급·이유·근거는 비공개 보관함에만 · <b>12/22 06:41 기준</b>: 능력치 박태경 대표 초안 승인(ef48acadefe8 12/27 P0) 시작 전 그대로 · 리허설 준비(ead4b8debd11) 진행 중 그대로(1주차 영상 타임라인 페이지 12/21 완료 보고 → 1회차 진행된 것으로 보임, 확인 필요) · <b>12/23 06:41 기준</b>: 12/22 등록 크루원 2회차 준비 글 검토하고 같이 볼지 정하기(e5f479dcc5f3 12/23 P0 — 관리자 화면 비공개, 자동화·강의 후보는 클로드가 먼저 적은 안) · 12/22 직접 보고 1건: 「함께 살펴볼 이야기」 만남마다 한 편씩 따로 보관(e81f0c0af133 완료) · 능력치 초안 승인(ef48acadefe8 12/27 P0) 시작 전 그대로 · 12/22 [결정] 채널 분리 — 공방은 자동화·프로그램, 원크루 사이트는 교육 자료·전자책·VOD·등급(d561ae753480) · [보류] 교육 자료 이사·등급제·다른 강사 VOD는 1월(fda2c063a9e5 P3) · <b>12/24 06:41 기준</b>: 플라우드 12/23 이○○ 대표님 2회차 컨설팅(11:02, 155분, 대면)·박태경 대표님 13회차 통화(16:53, 114분) → 크루 자료실 교육자료 두 편 완료(d315a8096a35, 직접 보고 2건) · 12/23 등록 2건: 12/28(월) 11시 보문 만남 자리·주차 안내(e175a955e8a8 12/27 P0) · 통화 세 가지 — 스탭 활동 비용 정리·반품 회수 접수 2건·강사님 라이브 보여 드리기(f8b54d936ffb 12/27 P0) · 12/24 등록: 만남 전 공식몰 vs 쿠팡 위너 가격 비교 프로그램 틀·프롬프트 준비(da5380ad98be 12/27 P0) · 12/23 입고 수량 대조·미출고 확인(dcf843dbba7c 12/23 P0) · 시스템 안건 5건(c49c0d980396)·교육 운영 규칙(ed6fea7d8f64) 12/31 P1 · 능력치 초안 승인(ef48acadefe8 12/27 P0)·크루원 2회차 준비 글(e5f479dcc5f3 12/23) 시작 전 그대로 · 원크루 준비 글 링크 로그인 처리 완료(e6630d688978) · 필터 3: 2회차 핵심이 '대표님이 AI로 직접 고치는 가격 비교 프로그램' — 루크 시간이 빠지는 방향, 다만 12/28 2시간은 루크 대면 · <b>12/25 06:41 기준</b>: 12/23 입고 대조(dcf843dbba7c)·크루원 2회차 준비 글(e5f479dcc5f3) 12/23 기한 이틀 지남, 시작 전 · 12/28 만남 준비 2건(자리·주차 안내 e175a955e8a8 · 가격 비교 프로그램 틀 da5380ad98be, 12/27 P0)·통화 세 가지(f8b54d936ffb) 시작 전 · 플라우드 12/24 녹음 없음 · 12/24 직접 보고 0건 · <b>12/26 06:41 기준</b>: 12/28(월) 11시 보문 만남 이틀 전 — 자리·주차 안내(e175a955e8a8)·가격 비교 프로그램 틀(da5380ad98be)·통화 세 가지(f8b54d936ffb) 전부 12/27 P0 시작 전 · 플라우드 12/25 녹음은 키티티 운영 회의 1건뿐, 원크루 직접 보고 0건 · <b>12/27 06:41 기준</b>: 12/28(월) 11시 보문 만남 하루 전 — 자리·주차 안내(e175a955e8a8)·가격 비교 프로그램 틀(da5380ad98be)·통화 세 가지(f8b54d936ffb) 전부 12/27 P0 시작 전(12/27 기한) · 12/27 주간 정리로 이○○ 코칭 1회차(dacf6fad4c10)·잔금 P1 중복(f81b7d70d343) 보류, 잔금 P0(c79be24caa52 12/23) 여전히 시작 전 · 새 크루 희망 박○○ 대표님: 12/26 14시 첫 만남(플라우드 114분 — 준비 글 완료 edd999891080) → 사전 대화 PDF(fea9f72a2d7c 진행 중)·조건 글 정리(d40aa854bc82 1/10 P0)·[결정 필요] 1월 현금 계획(c85aab7a752a) — 금액·결제 이야기는 녹음에 없음 · <b>12/28 06:41 기준</b>: 12/28 11시 보문 만남 — 자리·주차 안내(e175a955e8a8)·가격 비교 프로그램 틀(da5380ad98be)·통화 세 가지(f8b54d936ffb) 12/27 P0 기한 하루 지남, 전부 시작 전(만남 전 처리 여부 <b>확인 필요</b>) · 박○○ 대표님 전용 페이지 발행(ef9212c078fe 12/28 P0, 12/27 07:35 등록) 12/28 기한 · 잔금 P0(c79be24caa52 12/23) 닷새 지남 · 11:30 코칭 재조정(e2af27bbee15 12/27 P0) 시작 전 · <b>12/29 06:41 기준</b>: 12/28 08:54 보문 만남 진행(플라우드 '고객 상담: 쿠팡 위탁판매 자동화·상품 소싱·지식재산권 증빙' 120분, 컨설턴트=루크, 고객=이○○ 대표님) — 주문·구매처 비교·정산·반품·상품 등록 수작업의 단계별 자동화, 품절/역마진 취소 기준, 지식재산권 소명 증빙(실제 거래 근거만), 매장 소싱 수요 테스트, 클로드 설치·연동·확장 프로그램 → 컨설턴트 몫 후속 2건 등록(2회차 후속 1/10 P1 · 녹화본·설치 마무리 12/31 P1, 기한 추정) · 준비 3건(e175a955e8a8·da5380ad98be·f8b54d936ffb) 노션 시작 전 그대로 — 만남은 진행됐으니 완료 처리 대상 · 박○○ 대표님 페이지 발행(ef9212c078fe) 12/28 기한 지남, 시작 전 · 11:30 코칭 재조정(e2af27bbee15) 시작 전 · <b>12/30 06:41 기준</b>: 12/29 노션 변화 0건 — 준비 3건(e175a955e8a8·da5380ad98be·f8b54d936ffb) 시작 전 그대로(만남은 진행됐으니 완료 처리 대상) · 박○○ 대표님 페이지 발행(ef9212c078fe) 12/28 기한 이틀 지남, 시작 전 · 11:30 코칭 재조정(e2af27bbee15) 시작 전 · 이○○ 대표님 녹화본·설치 마무리(eb9b8afb4cb3 12/31 P1) 기한 하루 전, 시작 전 · <b>12/31 06:41 기준</b>: 12/30 노션 변화 0건 — 준비 3건(e175a955e8a8·da5380ad98be·f8b54d936ffb) 시작 전 그대로(만남은 진행됐으니 완료 처리 대상) · 박○○ 대표님 페이지 발행(ef9212c078fe) 12/28 기한 사흘 지남, 시작 전 · 11:30 코칭 재조정(e2af27bbee15) 시작 전 · 이○○ 대표님 녹화본·설치 마무리(eb9b8afb4cb3 12/31 P1) 기한 당일, 시작 전 · <b>1/1 06:41 기준</b>: 12/31 노션 변화 0건 — 준비 3건(e175a955e8a8·da5380ad98be·f8b54d936ffb) 시작 전 그대로(만남은 진행됐으니 완료 처리 대상) · 박○○ 대표님 페이지 발행(ef9212c078fe) 12/28 기한 나흘 지남, 시작 전 · 11:30 코칭 재조정(e2af27bbee15) 시작 전 · 이○○ 대표님 녹화본·설치 마무리(eb9b8afb4cb3 12/31 P1) 기한 하루 지남, 시작 전 · 12/31 새 항목: 원크루 사이트 채팅에 환불 문의 통화 대응 교육 프롬프트 붙여 넣기(da9a2184c09c 1/4 P1, 목표 L3 — 강사·운영진이 같은 기준으로 환불 문의 통화를 받게) · <b>1/2 06:41 기준</b>: 1/1 노션 변화 0건 — 준비 3건(e175a955e8a8·da5380ad98be·f8b54d936ffb) 시작 전 그대로(만남은 진행됐으니 완료 처리 대상) · 박○○ 대표님 페이지 발행(ef9212c078fe) 12/28 기한 닷새 지남, 시작 전 · 11:30 코칭 재조정(e2af27bbee15) 시작 전 · 이○○ 대표님 녹화본·설치 마무리(eb9b8afb4cb3 12/31 P1) 이틀 지남, 시작 전 · 환불 문의 대응 교육 프롬프트(da9a2184c09c 1/4 P1) 이틀 전, 시작 전</div></li>
    <li data-g="3pl-resale"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">3PL 수강생 재고 당근·외부 판매 첫 등록</div><div class="m">동의서(수수료 15~20%) → 재고 시트 판매 열 + 사진 → 당근 비즈프로필 → 30개 등록 · 통신판매업 신고 사업자 명의 필수 · 기한 10/1 지남(노션 미완료)</div></li>
    <li data-g="dino-12weeks"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">디노(미니쌤) 12주 빌드업 합의 → 10/5 1주차 시작</div><div class="m">기한 10/4·10/5 지남(노션 진행 중) — 합의·시작 여부 확인 필요 · AI 셀러 실무 교육 · 1달 90 / 2달 200 / 3달 350만 기준 · 상품별 배분 비율 확정</div></li>
    <li data-g="onecrew-inquiry"><span class="tag p0">P0</span><span class="tag cash">현금</span><div class="t">원크루·툴박스 문의 대응 — 가격 안내 후 상담 통화</div><div class="m">원크루 정가 3,900만 / 수강생 출신 3,300만 · 일십백천 990만 · 툴박스 사전 신청 안내 문구 확정 · 10/2 평생컨설팅 문의(뷰셀 수강생)에 답장 발송 → 회신 오면 진단 상담 일정 확정(기한 10/3) · 10/3 원크루 상담(홍○○ 대표님) 리포트 링크 발송(기한 10/4) → 10/17 재문의 여부 확인 · <b>11/10 상담</b>(플라우드 30분, 13:02 KST — 신규 상담 한 분): 유료 등록 전 무료 자료로 도매꾹 중심 소싱·상품 등록을 직접 해보고 재상담하기로, 전업 진입은 경계 · 네이버 정산 7일·빠른 정산 3개월 후, 쿠팡 빠른 정산 수수료 약 0.3%(강사 설명) → 재상담 확인 3가지 노션 새 항목(11/30 P2 추정) · 상담자 개인 사정은 적지 않음 · <b>11/16 채팅 '현금 5일 작전'</b>: 원크루 공지(11/18 P0 — 사이트 무료 자료 공개가 제목, 모집은 마지막 문단, 인원 제한 명시, 유료 광고 금지 · 지난 공지 뒤 7~10일 내 1~2명 실적, 마지막 공지 약 3개월 전) · 수강생 대상 1:1 소싱 진단 30만×6명 즉시 상품 공지(11/17 화 공지 → 수~토 진행, 원크루·일십백천과 가격 충돌 없는 소액 단품) · <a href="onecrew-push/">원크루 — 이번 주 2명</a> · <a href="cash-week/">현금 5일 작전</a> · <b>11/17 '원크루 5일 작전'</b>(11/17 정오 → 11/22 밤 마감 · 이벤트는 수단, 결제가 목적): 값·정원 두 숫자 확정 뒤 1:1 카톡 8통(11/17) → 수 오전 사이트 수정(11/18) → 자료 드립 화·목·토(각 공지는 전용 사이트로, 수요일 신청 20명) → 금 라이브 끝 5분 원크루 한 장 → 월 11/23 라이브 끝에 문 하나(두 줄 문의 5명) → 화~목 상담·결제 → 11/26(목) 마감, 결제 2~3명 목표 · 이번 주 결제는 1:1 12명에서만, 저렴한 출구는 다다음 주(11/30~) · <a href="onecrew-5day/">원크루 5일 작전</a> · <b>11/20 채팅</b>: 1:1·값·공지가 11/17~20 미실행 → 금 라이브 예고 → 밤 값·정원 → 토 오전 공지 → 토·일 1:1 12통(11/22 P0) · 월 11/23 라이브 자료는 원크루 사이트 /live(목차+1~3장 공개, 4장 대기) · <b>11/21~22</b>: 11/21 공지·회원 로그인 테스트·유튜브 예약·1:1 12통(P0 진행 중) · 월 11/23 22:00 라이브(유튜브 비공개) → 화~목 통화 12칸 → 목 밤 마감 · 결제 방법·주체·세금계산서(11/22) · 계약서 한 장(11/23) · 3번째 결제 희망자 응대 [결정 필요](11/24) · 전환 추정 대조(11/24) · <a href="live-d1/">라이브 D-1</a> · <a href="room-msg/">단톡방 메시지 7통</a> · <b>11/23 월 라이브 22:00 진행됨</b>(직접 보고 '라이브 종료 반영 · 다시보기는 후기를 남긴 분만' 11/24 01:03 — 노션 '월 11/23 라이브' P0는 미완료, 완료 처리 대상) · 11/23 채팅 등록 P0: 가격·인원 [결정 필요](3,300만×3명 vs 3,500만·2명, 라이브 전 확정 대상 — 결정 기록 없음) · 2차 홍보 단톡방 19시 · 강의안 연결 수정 프롬프트(<a href="lecture-review/">강의안 점검</a>) · 라이브 후 자료 순서 화 다시보기+'내 칸 진단' 폼 / 수 묻고 답하기 / 목 마감(11/24) · 통화 순서 화~목 12칸, 목 마감 전 문의 4~6건 목표(11/26) · 입금 배분표 세금 통장 먼저(11/26) · 11/23~24 직접 보고 26건: 온도표 결제 확률·관심 점수·9시 연락 반응 · 소개 화면 본 사람 수 · 모집 팝업·배너·카드 뉴스 · 다시보기·질문 게시판 · 후기 받기 · 신청자 유튜브 라이브 단추 — 참석·문의·결제 숫자는 노션에 기록 없음(<b>확인 필요</b>) · <b>11/24 채팅</b>: 온도표 기준 1:1 — 매우 뜨거움 15명(A 문구, 새벽 이후 7명 먼저)·뜨거움 14명(B 문구)(11/24 16:00) · 결제 준비 약정서(환불·평생·범위)+네이버 결제 링크+할부 안내(11/24 20:00, 첫 통화 전) · 단톡방 화 17시 다시보기+두 줄+마감 / 수 크루 한마디 / 목 마감 D-day(11/26) · 문의 4~6건이면 2명 기대, 매일 밤 문의 누적 수 확인 · 라이브 정리본(/live/recap, 온도별 화면·PDF) 11/24 완료 → 단톡방 발송 · 금 1회 컨설팅(30분 15만) 제안은 목 마감 뒤에만(11/27 P0) · 자동등록 프로그램 결제 눌러 본 5명 1:1 후속(11/25 P0) → 노션 P0 5건 · 11/24 직접 보고: 다시보기 화면(공방 회원만)·정리본 특강 후기·전자책 132쪽·최근 24시간 접속 그래프 · 1:1 실행 여부·문의 수는 기록 없음 <b>확인 필요</b> · <b>11/28 06:41 기준</b>: 11/26 마감(e666847cff26)·단톡방·배분표·통화 순서, 11/27 금 1회 컨설팅 제안·환불 논의·박태경 상담 2건 전부 노션 미완료 그대로 — 결제·문의 숫자 기록 없음 <b>확인 필요</b> · <b>11/28 채팅 '강태욱 대표 통화 가이드'</b> → 노션 P0(11/28 13:00, 프로젝트 '일십백천', 목표 L1 법인 매출): 강○○ 대표님 통화 → 일십백천 1차 세션 날짜 확정(기대: 신청 의사 + 12/5(토) 1차 세션, 1주 내 결제) — 통화 전 가격·구성 한 줄 확정 · 메이븐님과 소개 수익 배분 합의 · 법인 계좌로 결제 · 원크루는 앵커로만(3,500만에 열지 않음) · <b>11/29 06:41 기준</b> 노션 시작 전(통화 결과 기록 없음) <b>확인 필요</b> · 11/26 마감·11/27 금 컨설팅 제안 등 11/24~27 기한 원크루 P0는 여전히 노션 미완료, 결제·문의 숫자 기록 없음 · 11/30 06:41 기준: 11/28 강○○ 대표님 통화(일십백천) 노션 시작 전 그대로(결과 기록 없음) · 11/29 기한 P0 7건(정산 1차 확인·내용증명·가압류·급여 지급 계획·단기 운영자금·[결정] 액션보드 개편·정복녀 무료특강 기획) 전부 노션 미완료 — 이번 주(11/30~12/6) 확인 필요 · <b>11/30 채팅 '특강 일정 기획'·'온도표 1주 분석'</b>: [결정] 강사 모집 특강 12/7(월) 밤 10시 '고부가가치 만드는 법'·1차 마감 12/14 — CTA 원크루 3,500만(일십백천+강사 런칭+모든 강의+평생 1:1) / 대안 강사 런칭 1,000만(6:4 동일), CTA 3번+15분 상담 QR → 노션 P0 6건(소개·신청 페이지 오픈 11/30 진행 중 · 12명 개인 초대 12/2 · 1주차 준비 12/5 · 온도표 규칙 12/5 · 강의안·리허설 12/6 · 무료 자료 6종 12/1~12/6) + P1 상담 주간·12/14 마감 · [보류] 강의업체 1곳 합의(지금은 안 정함, 초보용 하향 상품도 이번엔 안 함) · 온도표 새 규칙 적용(매우 뜨거움 18→9, 실제 월매출 1,000만+ 확인은 133명 중 3명) · 11/30 직접 보고 3건: 신청자 온도 1주일 평가 · 12/7 특강 소개·신청 화면+회원가입+관리자 신청자 화면 · 12/7 화면 「고부가가치 워크숍」 컨퍼런스 형식 개편(루크 편지·타임테이블·연사·FAQ·입장권) — 전부 완료, 막힘 0 · 12/1 06:41 기준 11/24~27 원크루 P0·11/29 P0 7건·11/28 일십백천 통화 전부 노션 미완료 · 12/1 직접 보고 6건: 12/7 워크숍 신청 화면 손질(문구·신청서 문항·행사 페이지·타임테이블·연사 소개) 전부 완료 · 12/2 06:41 기준 12/2 기한 온도표 12명 개인 초대 시작 전, 11/24~27 원크루 P0·11/29 P0 7건·11/28 일십백천 통화 여전히 노션 미완료 · 12/3 06:41 기준: 12/2 워크숍 화면 직접 보고 5건 완료, 노션 12/2 등록 P0 3건(개론·해금 자료 오픈 12/3 · 롱폼 편집·업로드 12/4 · 맞춤 결과지 틀 12/6) · 12/2 온도표 개인 초대·11/24~27 원크루 P0·11/28 일십백천 통화 전부 노션 미완료, 숫자 기록 없음 · 12/4 06:41 기준: 12/3 노션 새 항목·직접 보고 0, 12/2 등록 P0 3건 중 개론·해금 오픈(12/3) 기한 지남·롱폼 편집(12/4) 시작 전, 온도표 개인 초대·11/24~27 원크루 P0·11/29 P0 7건·11/28 일십백천 통화 여전히 노션 미완료 · 12/13 06:41 기준: 12/4 직접 보고 4건(워크숍 참여코드 팝업·강의안 목차(확인 대기)·강의안 76화면·영상 4편 연결) 완료 · 노션 (전)수강생 약 100명 초대 발송 12/5 P0 시작 전 · 12/4 롱폼·12/3 개론·해금 오픈·12/2 온도표 초대·11/24~27 원크루 P0·11/29 P0 7건·11/28 일십백천 통화 여전히 노션 미완료 · 12/13 06:41 기준: 12/7 특강은 밤 9시로 앞당겨 진행(직접 보고 13건, 21:10 참석 링크) → 12/8~12/9 무료 상담 주간(상담 신청 마감 12/9 자정 · 일정 규칙: 12/8 09~12시·19~23시, 12/9 09~12시·19~22시 상담 통화 블록) → 12/14 1차 마감 — 참석·상담 신청 수 기록 없음 · 12/13 06:41 기준: 12/8 상담 통화 진행 — 플라우드 상담 녹음 2건(이○○ 대표님 20:00 60분 → 합류 의사·계약서 12/9 발송·분납 협의 / 정○○ 대표님 21:00 62분 → 하루 검토 뒤 메시지 회신), 통화 중 '그날 여덟 번째 상담' 발언 · 노션 12/8 등록: 문의 11건 통화(진행 중) · 상담 전 질문지 직접 보고 4건 배포 · 상담 신청 마감 12/9 자정 · 신청·참석·결제 수 기록 여전히 없음 · 12/13 06:41 기준: 상담 신청 마감(12/9 자정) 지남 — 검토 중 1명 [결정] 불합류(12/9), 신규 1명 계약서·분납(12/9 P0) 시작 전, 문의 11건 통화 진행 중, 원크루 안내 페이지 12/9 직접 보고 12건으로 배포(노션 12/9 P0 진행 중 — 완료 처리 대상), 신규 문의 1명 통화 12/10 08:00 · 12/9 09:30 원격 상담 1건(수강생, 63분 — 12/12 09:00 점검 노션 새 항목) · 결제 수·금액 기록 없음 · 12/13 06:41 기준: 12/10 08:40 신규 문의 상담 39분(1월 참여 희망, 안내 자료 12/11) · 신규 1명 1차 1,000만 결제 시작·OT 12/11 09:00·잔금 2,000만 12/23 · 12/10 저녁 [결정] 자체 6주 과정 299만·목표 100명, 12/16 무료 라이브 → 12/11 공방 소개 페이지·대기방·1차 홍보 · 결제 수 기록: 원크루 1명(1차) · 12/13 06:41 기준: 원크루 결제 수 1명(1차) 그대로 · 12/11 OT 진행 · 강사 모집 열람 65·지원 0 · 무료 라이브 신청 60(12/12 07시) · 12/14 06:41 기준: 결제 수 원크루 1명(1차) 그대로 · 12/13 노션 변화 없음, 무료 라이브 신청 수 새 기록 없음(12/12 07시 60명이 마지막) · 12/15 06:41 기준: 결제 수 원크루 1명(1차) 그대로 · 12/14 노션 변화 없음, 무료 라이브 신청 수 새 기록 없음(12/12 07시 60명이 마지막) — 12/15 밤 500/250 판단 항목(d2f16f3a3fcc) 당일 · 12/16 06:41 기준: 결제 수 원크루 1명(1차) 그대로 · 12/15 밤 500/250 판단 항목(d2f16f3a3fcc) 시작 전 그대로 — 신청 수 새 기록 없음(12/12 07시 60명이 마지막), 12/16 라이브 · 12/17 06:41 기준: 결제 수 원크루 1명(1차) 그대로 · 500/250 판단 항목(d2f16f3a3fcc) 시작 전 그대로 — 12/16 라이브 참석·결제 기록 없음 · 12/16 등록 [결정 대기] 자동 컨설팅 사이트(ff0d8bcc6727): 선행 질문 '원크루 3,300만 위에 뭐가 있는가' · 12/19 06:41 기준: 결제 수 원크루 1명(1차) 그대로 · 12/18 13:10 신규 상담 9분(초보 수강생 — 스토어 소명 대응·교육 요청, 상담자=루크) → 노션 새 항목 1건(2027년 1월 오프라인 무료 특강 여부·일정 12/31 P1), 소명 자료는 같은 날 툴박스 완료 2건으로 전달된 것으로 보임 · 12/18 채팅 등록: 수강생 법적 대응 지원 — 의견서 검토 후 전달(e32d22d7722f, 12/23 P0 진행 중) · 500/250 판단 항목(d2f16f3a3fcc) 시작 전 그대로 · 12/21 06:41 기준: 결제 수 원크루 1명(1차) 그대로 · 12/20 등록 이○○ 대표님 원크루 잔금 입금 확인(c79be24caa52 12/23 P0) — 기존 12/23 P1 '원크루 신규 1명 잔금 입금 확인'(f81b7d70d343 진행 중)과 같은 건으로 보임(<b>확인 필요</b>) · 김○○ 대표님 12/14 상담 후속(cf39b4b44998 12/21 P1) 기한일 · 플라우드 12/19~12/20 녹음 0건 · 의견서(e32d22d7722f 12/23 P0) 진행 중 · 500/250 판단 항목(d2f16f3a3fcc) 시작 전 그대로 · <b>12/23 06:41 기준</b>: 이○○ 대표님 잔금 12/23 2건(c79be24caa52 P0·f81b7d70d343 P1) 기한일 — 중복 정리 여부 <b>확인 필요</b> · 의견서(e32d22d7722f 12/23 P0) 기한일 · 12/22 등록 법인 명의 결제 수단(f0f98820d636 12/24 P0) · 플라우드 12/21 연말특별반 1:1 상담 16건 → 노션 새 항목 9건(허브 결제 마감 주간 줄) — 그중 원크루 상담 잘못 신청 1건 취소 대상(e2af27bbee15 12/27 P0) · <b>12/24 06:41 기준</b>: 이○○ 대표님 잔금 2건(c79be24caa52 P0·f81b7d70d343 P1) 12/23 기한 지남 — 중복 정리 여부 <b>확인 필요</b> · 의견서(e32d22d7722f 12/23 P0) 기한 지남, 진행 중 · 법인 명의 결제 수단(f0f98820d636 12/24 P0) 기한일 · 플라우드 12/22~12/23 녹음 13건 → 노션 새 항목 9건(허브 결제 마감 주간·원크루 두 대표님·토탈샵 줄) · <b>12/25 06:41 기준</b>: 이○○ 대표님 잔금 2건(c79be24caa52 P0·f81b7d70d343 P1) 12/23 기한 이틀 지남 — 중복 정리 여부 <b>확인 필요</b> · 의견서(e32d22d7722f 12/23 P0) 진행 중 · 법인 명의 결제 수단(f0f98820d636 12/24 P0) 기한 지남 · 플라우드 12/24 녹음 0건 · <b>12/27 06:41 기준</b>: 잔금 P1 중복(f81b7d70d343)은 주간 정리로 보류 — P0 c79be24caa52 12/23 기한 나흘 지남, 시작 전 · 법인 명의 결제 수단(f0f98820d636) 사흘 지남 · 플라우드 12/26 녹음 2건(박○○ 대표님 첫 만남 114분 · 스튜디오 난 54분) · <b>12/28 06:41 기준</b>: 잔금 P0(c79be24caa52) 12/23 기한 닷새 지남 · 법인 명의 결제 수단(f0f98820d636) 나흘 지남 · 플라우드 12/27 녹음 0건 · <b>12/29 06:41 기준</b>: 잔금 P0(c79be24caa52) 12/23 기한 엿새 지남 · 법인 명의 결제 수단(f0f98820d636) 닷새 지남 · 플라우드 12/28 녹음 2건(보문 상담 120분 · 임대차 회의 80분) → 노션 새 항목 6건 · <b>12/30 06:41 기준</b>: 잔금 P0(c79be24caa52) 12/23 기한 이레 지남 · 법인 명의 결제 수단(f0f98820d636) 엿새 지남 · 플라우드 12/29 녹음 0건 · <b>12/31 06:41 기준</b>: 잔금 P0(c79be24caa52) 12/23 기한 여드레 지남 · 법인 명의 결제 수단(f0f98820d636) 이레 지남 · 플라우드 12/30 녹음 0건 · <b>1/1 06:41 기준</b>: 잔금 P0(c79be24caa52) 12/23 기한 아흐레 지남 · 법인 명의 결제 수단(f0f98820d636) 여드레 지남 · 플라우드 12/31 녹음 0건 · <b>1/2 06:41 기준</b>: 잔금 P0(c79be24caa52) 12/23 기한 열흘 지남 · 법인 명의 결제 수단(f0f98820d636) 아흐레 지남 · 플라우드 1/1 녹음 0건</div></li>
    <li data-g="free-live"><span class="tag p0">P0</span><div class="t">10/25(일) 6기 무료 라이브 진행됨(플라우드 4시간 47분 녹음, 19:29 시작) — 참석자 수·전환·7일 이용권 지급 결과는 기록 없음(<b>확인 필요</b>) · 라이브에서 안내한 정규 4주 과정: 11/6(금) 19시 시작·매주 금 라이브(3~5시간)·녹화본 12개월 · 선착순 약 30명 혜택(1:1 과외 5회·원격 설치·자동화 3종 영구 무료) · 수강료 269만(정가 319만, 12개월 무이자) · 수익 보장 환불제(3개월 과제 수행 후 무매출 시 전액 환불) · 52주 키워드표 12월 공개 예정 → 10/30(금) 저녁 6기 1주차 강의 진행(녹화 4시간 29분 → 캔바 덱 ①~⑧ 8개 영상 분할 + 유튜브 챕터 83개, 루나 · 통영상 챕터 적용 완료 · 덱별 영상 8개 업로드는 루크 몫, P0 · ⑦-2 꼬리물기는 2주차로) · 10/31 편집본 8개 완성(루나) → 강의 사이트 업로드만 남음 · 무료 공개용 5분 영상 3편 완성 — 어디에 올릴지 결정 대기(P 없음) — 라이브에서 안내한 11/6 시작과 날짜가 달라 <b>확인 필요</b> · 10/30 강의 서포트 페이지(/class) 공개: 설치 파일·1:1 상담 신청·강의 주소는 끝나면 다시보기로(클로드 코드 직접 보고 7건, 모두 완료) · [결정] ⑥ 시연 구간 메일 주소 노출은 그대로 두기(10/31) · 신규 수강생 한 분 환영 메시지 발송(10/31, P1) → <b>11/3</b> 6기 1주차: 재생목록 대표 이미지·쇼츠 5편(셀러들의 수다 채널 유입) 완료 · 「1주차 강의 정리」 페이지(영상 8편 요약 + 유튜브 편집본 8편 탭 + 이번 주 할 일 + 주문 임시 5단계) 마이페이지 맨 위 · 11/3 21:31 강의(플라우드 179분): 1주차(11/3~8) 자동등록·프로그램 작동 연습 → 2주차(11/9~15) 수동 소싱·작업지시서·옵션 변경·자동등록 연동 · 등록 비용 건당 170원 · 강사가 자동소싱 주소값 오류 수정 약속(노션 새 항목 11/9 P0) · 수강 신청자 사전 확인 절차(노션 새 항목 11/15 P1) · '6기 1주차 덱별 영상 업로드'·'편집본 업로드' 노션 항목은 여전히 미완료 — 유튜브 재생목록·강의 정리 페이지가 올라갔으니 완료 처리하면 빠짐</div><div class="m">10/25 기한 라이브 관련 노션 항목(특강 진행 · 단톡방 입장자 7일 이용권 세팅 · 가을 대표님 게스트 10분 · 테라피님 가격관리 실사용 확인)은 모두 미완료 — 끝났으면 완료 처리 · 라이브 전 클로드 코드 직접 보고 12건(방송용 임시 계정·아이디 로그인·52주 추천상품 페이지·CS 답변 템플릿 24가지·설치 무료자료·컴퓨터 생존 수첩·마이페이지 카드 등, 모두 완료) · 10/27 클로드 코드 직접 보고 6건(가입 예약 명단 · 기수별 자료 잠금 · 처음 오신 분 '파는 자리 열기' 화면 · 새 기수 분류 · 찐초보 6기 수강생 3분 등록 → 6기 5분 · 재수강 1분 처리, 모두 완료) · 남은 루크 확인(P 없음): CS 템플릿 문구 검토 · 제미나이·네이버 발급처 주소 · PDF 표지 문구 「6기 수강생 전용 자료」 · 방송 계정 카드 문구 · 설치·사용 영상 클립 7개(진행 중) · 10/27 노션 새 항목(P·기한 없음): 금요일 본강의 뒤 6기 자료 열기(같은 항목이 2건 등록 — 10/30인지 11/6인지 <b>확인 필요</b>) · 설치·사용 영상 구간 7개 올릴 곳 정하기 · 재수강 한 분 자동 처리(진행 중) · 이전 미확정 사항(신청 링크·7일 이용권 배포 채널·창고 대행 절차·마진 하한선·CS SLA·269만 환급 조건·인베이더 측 장표 수정본 수령·10/23 리허설 진행 여부)은 결과 기록 없음 · <a href="status/?p=루크 툴박스">상황판</a></div></li>
  </ul>
</div>

<h2>페이지</h2>
<div class="grid nav">
  <a href="y27-438bd141e5d8/"><b>2027 연간 계획 — 강사 10명·53번 런칭</b><span>12/20 [결정] 1년 고정 · 최소 목표 9억 8,008만 · 월요일 누적 점검 · <a href="p27-79e03ae34f2e/">수익 구간 1번 초안</a></span></a>
  <a href="engine/"><b>식스 엔진 — 6개 수익 프로젝트</b><span>하루 하나씩 점화 · 수익 모델 · 주간 로테이션 · 90일 타임라인</span></a>
  <a href="map/"><b>지금 어디 있는가</b><span>과거·현재·미래 · 1주/1달/분기/반기/1년에 얻어야 하는 결과</span></a>
  <a href="ilsip/"><b>일십백천 — 유지할 것과 바꿀 것</b><span>간판은 바꾸고 커리큘럼은 지킨다 · 500명 중 8명을 집어내는 장치</span></a>
  <a href="review/"><b>전략 재점검 — 남에게 가르친 것과 자기 회사</b><span>플라우드 3인 대화 · 광고비 2배 충돌 · 전문가 6인 비평</span></a>
  <a href="park-contract/"><b>민트(박종혁) — 1차 계약서</b><span>서명 가능한 완성본 · 민트 6:루크 4 · 제가 정한 일곱 가지</span></a>
  <a href="cash/"><b>11월 ~ 2월 — 들어올 돈과 나갈 돈</b><span>월별 순현금 · 민트 건 첫 수익은 2/22 · 계약서 수정 2건</span></a>
  <a href="oct23/"><b>10월 23일 — 세 대화</b><span>민트·메이븐·돈벌쥐 PD · 3,000만의 정체 · 인베이더 리스크</span></a>
  <a href="pd/"><b>조윤호 PD — 장기 파트너십 설계</b><span>보상 3층 구조 · 구간별 정액 · 채널 소유는 법인</span></a>
  <a href="pd-long/"><b>채널 운영 — 비용을 어떻게 잡나</b><span>유튜브 6:4 검토 · 애드센스는 PD 100% · 장기 %는 미루기</span></a>
  <a href="recap-design/"><b>정리본 온도별 화면 — 설계</b><span>입구는 공방, 방은 원크루 · 프롬프트 2개</span></a>
  <a href="lecture-review/"><b>라이브 강의안 점검 — 끊기는 곳</b><span>연결 5곳 · 마무리 페이지 · 얇은 3장 · 프롬프트</span></a>
  <a href="site-audit/"><b>원크루 사이트 점검 — 손볼 곳 목록</b><span>라이브 전 7 · 화요일 전 4 · 확인 5 · 붙여넣기 프롬프트</span></a>
  <a href="room-msg/"><b>단톡방 메시지 7통</b><span>일 2 · 월 4 · 직후 1 — 복사 버튼</span></a>
  <a href="live-d1/"><b>라이브 D-1 — 남은 준비 전부</b><span>결제 방법·계약서·통화 순서 · 단톡방 메시지 4통</span></a>
  <a href="live-forecast/"><b>월요일 라이브 — 몇 명이 오고, 몇 명이 사나</b><span>v2 · 접속 100~150 · 문의 12~25 · 결제 기대값 약 1.6명</span></a>
  <a href="live-plan/"><b>월요일 라이브 — 구성안 v1</b><span>6꼭지 150분 배치 · 사례는 23:30 전에 · 원크루는 네 번</span></a>
  <a href="review-system/"><b>후기 자산 시스템 — 이번 특강부터</b><span>신청은 가볍게 · 후기는 선택+보상 · 동의 문구 · 오늘 보낼 세 통</span></a>
  <a href="today-1118/"><b>오늘 — 11/18 (수)</b><span>값·정원 → 1:1 12통 → 자료 공지 → 사이트 값 넣기 → 저녁 3통</span></a>
  <a href="onecrew-5day/"><b>원크루 5일 작전 — 이벤트로 2~3명</b><span>목 20:00 라이브 · 1:1은 초대로 · 일요일 밤 마감</span></a>
  <a href="today-1117/"><b>오늘 — 11/17 (화)</b><span>메이븐 1통 → 값·정원 → 1:1 8통 → PD·민트 확인</span></a>
  <a href="onecrew-push/"><b>원크루 — 이번 주 2명, 데이터로 본 길</b><span>63명이 봤고 9명이 값을 물었다 · 1:1 먼저, 공지는 수요일</span></a>
  <a href="cash-week/"><b>이번 주 — 현금 5일 작전</b><span>메이븐님께 1,300만 요청 · 원크루 3개월 만 공지 · 12/3 촬영비</span></a>
  <a href="exit300/"><b>300억 엑시트 — 가능한가</b><span>2년 내 300억 역산 · 활성 셀러 2,000명 · 법인 장부가 먼저</span></a>
  <a href="meetings/"><b>스스로 월백 회의록 (공유용)</b><span>민트님·PD님과 함께 보는 외부용 · 10/30 킥오프 · 11/4 정기회의</span></a>
  <a href="pd-cost/"><b>PD 촬영비 — 민트님께 드릴 내용</b><span>11/2 조윤호 PD 통화 · 인당 30~35만 · RS는 턴키 매출 %</span></a>
  <a href="gaeul-contract/"><b>가을 대표님 계약서 — 괜찮은가</b><span>10/31 녹취 대조 · 합의에 없던 두 줄이 5,022만 · 루크님 몫 603만</span></a>
  <a href="park-terms/"><b>협업 조건 정리 (민트님 발송용)</b><span>외부용 · 입력란과 메일 발송 버튼 포함</span></a>
  <a href="roadmap/"><b>돈 버는 로드맵</b><span>수익 줄 · 3단계 · 원칙</span></a>
  <a href="priority/"><b>우선순위</b><span>P0 → P3 · 보류 목록</span></a>
  <a href="people/"><b>사람별 현황</b><span>메이브님·디노·뿌요·지영</span></a>
  <a href="schedule/"><b>일정 도식</b><span>10월 타임라인 · 마일스톤</span></a>
  <a href="invader/"><b>인베이더 종료 대비</b><span>10/6 들은 이야기 · 마지막 기수에 챙길 것</span></a>
  <a href="corp/"><b>힐링디어스 → 셀러들의 수다</b><span>경기 창고형 매장은 지금 · 서울 빌딩은 2027-03-16 이후</span></a>
  <a href="relocation/"><b>10/16 등기 — 등기부 확인 끝</b><span>중임은 완료 · 본점이전 + 상호 + 목적 + 수권주식</span></a>
  <a href="money/"><b>재정 정리 — 무엇부터 털어야 하나</b><span>대환 우선순위 · 금리 순서 · 시트는 26년 5월 기준</span></a>
  <a href="credit/"><b>신용점수 — KCB 622 / NICE 750</b><span>농협 카드 거절 이유 · 꼬마빌딩 대출 심사와의 연결</span></a>
  <a href="crew-prompt/"><b>크루원 사업 구조화 — 프롬프트</b><span>기존 흐름에 얹는 짧은 버전 · 이름·충돌·노출만</span></a>
  <a href="jiyoung-prompt/"><b>지영 원장 빌드업 페이지 — 프롬프트</b><span>새 저장소로 만들 때 복사해 쓸 프롬프트</span></a>
  <a href="jiyoung-survey/"><b>지영 설문지 발표 — 쪽마다 할 말</b><span>받은 피드백 → 고친 것 → 안 고친 이유</span></a>
  <a href="vault/"><b>셀프 등기 · 정관 찾기 · 서류 보관</b><span>법무사를 쓸지, 정관은 어디서 찾는지</span></a>
  <a href="registry-forms/"><b>등기 서류 — 다 만들어 뒀습니다</b><span>서류 8장 · 준비물·비용·동선 전부 · 대표이사 쟁점</span></a>
  <a href="registry-prep/"><b>등기 변경 — 준비물 체크리스트</b><span>금요일에 할 것 · 신정현 대표님 준비물 · 기한 10/16(페이지 안 10/15 표기는 옛 기한)</span></a>
  <a href="iros/"><b>등기부 열람 — 클릭 순서</b><span>인터넷등기소에서 중임 기록 확인하기 (700원)</span></a>
  <a href="pilot/"><b>파일럿 강사 결정</b><span>가을 대표님으로 확정 (10/7) · 결정 근거</span></a>
  <a href="park/"><b>박종혁 본부장 협업 — 평가</b><span>10/10 수정판 · 네 가지 철회 · 남은 세 칸과 밀도 지표</span></a>
  <a href="chowol/"><b>초월스토리 강사 협업</b><span>10/6 계약 조건 · 12월 런칭 · 어긋나는 숫자</span></a>
  <a href="maven/"><b>메이브님 공동 액션 플랜</b><span>10/6 회의 — 구독·스토어·오프라인 3축</span></a>
  <a href="trademark/"><b>키티티바이지영 상표 출원 설계안</b><span>키프리스 0건 · 44+41류 · 유리한 근거 7가지 · 견적 준비물 (10/29 v2)</span></a>
  <a href="totalshop-license/"><b>토탈샵 전환 — 영업신고·사업자등록</b><span>원장 면허 병목 · 서비스별 업종 · 샵인샵 3경로 · 위생과 질문 (10/29)</span></a>
  <a href="universe/"><b>사업 유니버스</b><span>지금 돌아가는 것 전부 — 지도</span></a>
  <a href="philosophy/"><b>삼각 파이프라인</b><span>원크루 · 일십백천 · 불씨 이론</span></a>
  <a href="platform/"><b>강의 플랫폼 전략</b><span>유입 · 락인 · 플레이어 3자 구도</span></a>
  <a href="guides/"><b>할 일 설명서</b><span>항목별 어떻게 하는지 단계별</span></a>
  <a href="status/"><b>상황판</b><span>모든 채팅·코드의 완료·진행 보고</span></a>
  <a href="grants/"><b>정부지원사업</b><span>키티티·메이브님·디노·뿌요 2026 → 2027</span></a>
  <a href="sources/"><b>출처·갱신</b><span>기록 근거 · 업데이트 방법</span></a>
</div>

<script>
const EVENTS = __EVENTS__;
const P = {P0:'p0',P1:'p1',P2:'p2',P3:'p3'};
function ymd(d){const z=n=>String(n).padStart(2,'0');return d.getFullYear()+'-'+z(d.getMonth()+1)+'-'+z(d.getDate());}
const now = new Date(); const today = ymd(now);
const days=['일','월','화','수','목','금','토'];
document.getElementById('today').textContent = today.replace(/-/g,'.')+' ('+days[now.getDay()]+')';
const dayN = s=>Math.round((new Date(s+'T00:00:00')-new Date(today+'T00:00:00'))/86400000);
const PR = {P0:0,P1:1,P2:2,P3:3};
const byPri = (a,b)=>(PR[a.p]-PR[b.p])||((b.cash?1:0)-(a.cash?1:0))||(a.d<b.d?1:-1);
const over = EVENTS.filter(e=>dayN(e.d)<0 && dayN(e.d)>=-14).sort(byPri);
const older = EVENTS.filter(e=>dayN(e.d)<-14).length;
const td = EVENTS.filter(e=>e.d===today).sort(byPri);
const up = EVENTS.filter(e=>dayN(e.d)>0 && dayN(e.d)<=3).sort((a,b)=>(a.d<b.d?-1:a.d>b.d?1:byPri(a,b)));
const TOP = 7;
function li(e,label){return '<li data-n="'+(e.n||'')+'" data-g="'+(e.g||'')+'"><span class="tag '+P[e.p]+'">'+e.p+'</span>'+(e.cash?'<span class="tag cash">현금</span>':'')+(label?'<span class="tag">'+label+'</span>':'')+'<div class="t">'+e.t+'</div><div class="m">'+e.who+' · '+e.d.slice(5).replace('-','/')+'</div></li>';}
let html='';
if(td.length) html+='<h3>오늘</h3><ul class="list tasks">'+td.map(e=>li(e)).join('')+'</ul>';
if(over.length){
  html+='<h3 style="margin-top:12px">지난 기한 '+over.length+'건 (P0·현금부터)</h3><ul class="list tasks">'+over.slice(0,TOP).map(e=>li(e,'D'+dayN(e.d))).join('')+'</ul>';
  if(over.length>TOP) html+='<details class="donebox"><summary>지난 기한 나머지 '+(over.length-TOP)+'건 펼치기</summary><ul class="list tasks" style="margin-top:8px">'+over.slice(TOP).map(e=>li(e,'D'+dayN(e.d))).join('')+'</ul></details>';
}
if(up.length) html+='<h3 style="margin-top:12px">다가오는 3일</h3><ul class="list tasks">'+up.map(e=>li(e,'D+'+dayN(e.d))).join('')+'</ul>';
if(older) html+='<div class="warn">2주 넘게 밀린 항목 '+older+'건은 <a href="schedule/">일정 도식</a> 아래에 접어 두었습니다. 끝난 일이면 노션에서 완료로 바꾸면 다음 갱신 때 빠집니다.</div>';
if(!html) html='<div class="empty">오늘 잡힌 기한이 없습니다. 이번 주 최우선 5개 중 위에서부터.</div>';
html += '<div class="note">추천 순서: 현금에 가까운 P0 → 기한 지난 것 → 오늘 기한 → 3일 내. 데이터는 노션 액션보드·플라우드 녹음·클로드 대화에서 정리(갱신일 기준).</div>';
document.getElementById('todayBox').innerHTML = html;
const rhythm=['주간 정리','파이프라인 점검','물류 피크 대응','대본 검토','배치 촬영','발주·공지','컨설팅 자료'];
document.getElementById('week').innerHTML = days.map((d,i)=>'<div class="'+(i===now.getDay()?'on':'')+'"><b>'+d+'</b>'+rhythm[i]+'</div>').join('');
</script>
""".replace("__EVENTS__", json.dumps(EVENTS, ensure_ascii=False))

# ---------------------------------------------------------------- 로드맵
ROADMAP = """
<h1>돈 버는 로드맵</h1>
<p class="note">강의·컨설팅은 이미 뽑을 만큼 뽑았다고 보고 독립 유지, 그와 무관한 신규 파이프라인으로 2~3개월 내 월 순수익 3,000~4,000만을 만드는 것이 9월 중순의 결정입니다. 여기에 9/29 메이브님과 논의한 '신규 강의 플랫폼'이 더해졌습니다.</p>

<h2>4분기 내부 방향 <small>10/8 업무지시</small></h2>
<div class="card accent">
  <p style="margin:0 0 10px">10~12월을 팀에 공유한 네 줄입니다. <b>위 두 줄은 지금 있는 것을 키우는 일이고, 아래 두 줄은 새로 여는 일</b>입니다.</p>
  <ul class="list">
    <li><div class="t">물류 시스템 보완</div><div class="m">아래 세 줄의 선행 조건입니다. 리나님 시간 기록 시트가 여기에 붙어 있습니다</div></li>
    <li><div class="t">유통 채널 판매량 키우기</div><div class="m">메이븐 스토어 4분기 목표(월 순수익 1,000만·일 200건)와 같은 줄입니다</div></li>
    <li><div class="t">신규채널 수익화 — <b>거인의 도구공방 사이트 판매 시작</b></div><div class="m">자체 사이트에서 직접 파는 첫 채널. 플랫폼 수수료와 노출 규칙 밖에 있습니다</div></li>
    <li class="big"><div class="t">오프라인 판매 시작</div><div class="m">'물류가 좀 정리되면' 조건이 붙어 있습니다. <b>1번이 늦으면 이 줄이 같이 밀립니다</b></div></li>
  </ul>
  <div class="note">네 줄 모두 <b>강의·컨설팅이 아닌 쪽</b>입니다. 9월 중순에 정한 '강의와 무관한 신규 파이프라인' 방향과 같은 방향이고, 같은 분기에 초월스토리 강의 건이 따로 돌아갑니다 — 12월에 두 축이 겹칩니다.</div>
</div>

<h2>돈이 나오는 줄 <small>지금 → 3개월</small></h2>
<div class="card wrapx">
<table>
<tr><th>줄</th><th>내용</th><th style="text-align:right">월 기대</th></tr>
<tr><td>원크루</td><td>평생 컨설팅 · 정가 3,900만 / 수강생 출신 3,300만 · 추석 특강 100명 → 1~2명 전환</td><td class="num">3,300만+/건</td></tr>
<tr><td>신규 강의 플랫폼</td><td>메이브님과 3인 구도(강사 / 기획·커뮤니티 / 모객). 250만×20명 = 5,000만, 광고 1,000만 제외 4,000만. 25명이면 각 1,300만</td><td class="num">1,300만+</td></tr>
<tr><td>특강 + 컨설팅</td><td>진단 20만 / 4주 60~90만, 메이브님 수강생 포함, 슬롯 주5·동시5 (배분 사전 합의)</td><td class="num">500만+</td></tr>
<tr><td>300만 툴킷 프로그램</td><td>자동등록+소명서+연출컷 1년 + 8주 코칭 + 파일 구독 = 300만 · 1기 8명 목표</td><td class="num">2,400만/기</td></tr>
<tr><td>구독 창립멤버</td><td>연 10만, 100명 한정, 스마트스토어 연간권 선판매</td><td class="num">1,000만</td></tr>
<tr><td>루크 툴박스</td><td>월 19,900 / 연 199,000 · 12월 500명 → 3월 1,000명 → 6월 월 3,000만</td><td class="num">12월 1,000만</td></tr>
<tr><td>AI 스튜디오 맞춤</td><td>지인 10명 영업 → 첫 3건 반값(75~100만) · 2주 안에 생존 판단</td><td class="num">225~300만</td></tr>
<tr><td>3PL 재고 외부 판매</td><td>수강생 재고를 회사가 당근·번개장터·네이버에서 판매, 수수료 15~20%</td><td class="num">재고 회전×수수료</td></tr>
<tr><td>키티티 컨설팅</td><td>월 고정 자문 + 매출 연동 (자문 계약서로 유료 전환)</td><td class="num">50~100만</td></tr>
<tr><td>유튜브 멤버십</td><td>4,900원, 특강 풀버전·월 상품 브리핑 (파일 X)</td><td class="num">35~100만</td></tr>
<tr><td>메이크업헬퍼 위탁</td><td>원크루 최은봉 대표 건 · 12주 테스트, 광고 상한 약 189만, 11월 말 판정</td><td class="num">판정 후</td></tr>
</table>
<div class="note">숫자는 모두 루크 본인 기록(9/14~9/29 노션·녹음) 기준의 계획값이며 실적이 아닙니다.</div>
</div>

<h2>3단계</h2>
<div class="card">
  <div class="steps">
    <div><b>1단계</b>지금~10월<br>현금 회수</div>
    <div><b>2단계</b>11~12월<br>구독·플랫폼 세우기</div>
    <div><b>3단계</b>2027 1분기<br>확장·이전</div>
  </div>
  <ul class="list">
    <li><div class="t">1단계 · 지금~10월 — 현금 회수</div><div class="m">원크루 1~2명 · 3PL 재고 판매 첫 등록 · 디노 12주 시작 · 툴박스 결제 심사 통과 후 사전 신청 → 창립멤버 · 10월 말 무료 라이브로 신규 리스트 · 10/8 본부장 미팅으로 플랫폼 3자 구도 확정</div></li>
    <li><div class="t">2단계 · 11~12월 — 구독·플랫폼 세우기</div><div class="m">툴박스 500명 · 신규 강의 플랫폼 1기 모집 · 메이크업헬퍼 11월 말 판정 · 3PL 판매 실적 정리 · 300만 툴킷 1기</div></li>
    <li><div class="t">3단계 · 2027 1분기 — 확장·이전</div><div class="m">회사 자체 강의(3PL 재고 판매와 연계) · 툴박스 1,000명 · 서울 이전 검토(현 사무실은 창고·물류 거점) · 키티티 샵 2월 오픈 · 지영 정부지원사업 3월 집중</div></li>
  </ul>
</div>

<h2>신규 강의 플랫폼 <small>9/29 메이브님 회의</small></h2>
<div class="card gold">
  <dl class="kv">
    <dt>구도</dt><dd>강사(플레이어) / 기획·커뮤니티 운영 / 모객 채널 — 3각. 커뮤니티 전담자 포함 1:1:1 배분</dd>
    <dt>수치</dt><dd>1인 250만 · 20명 = 5,000만 − 광고 약 1,000만 = 4,000만. 3인이면 25명 모집 시 각 1,300만</dd>
    <dt>후보</dt><dd>초이스토리 PD(인력 풀·채널 보유, 먼저 접촉) → 종혁 본부장(기획·판 키우기, 10/8 미팅)</dd>
    <dt>반면교사</dt><dd>인베이더 실패: 큰돈 위주 광고 집행, 폐쇄적 채널 확장, 상담 인력 부재, 관료적 강사 검증</dd>
    <dt>장기</dt><dd>내년 초 서울 이전(사무실·강의장), 현 사무실은 창고·물류 · 월 렌트 300~500만 넘으면 건물 매입 검토</dd>
  </dl>
</div>

<h2>원칙 · 하지 않기로 한 것</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">하지 않는다</div><div class="m">사입 확장(사무실 전체가 이미 사입 중) · 브랜드↔셀러망 공급 플랫폼 · B2B 운영 대행 · 고단가 강의 프로그램 신설</div></li>
    <li><div class="t">보류 (10월 정산 확인 전)</div><div class="m">새 사이트·앱 개발 · 새 강의 시리즈 기획 · 셀러 OS · 액션아이템 자동 수집 앱</div></li>
    <li><div class="t">돈 원칙</div><div class="m">재고·개발 0원, 보유 현금은 런칭 광고에만 · 선매입 금지 · 수강생에겐 도구 기본판 무료(강의 후킹), 외부·맞춤·구독은 유료</div></li>
    <li><div class="t">일 원칙</div><div class="m">루크는 녹화·협상·규칙 승인만, 운영은 사람과 자동화에 · 시스템 먼저, 사람 나중 · 정리해주는 선배 톤</div></li>
  </ul>
</div>
"""

# ---------------------------------------------------------------- 우선순위
PRIORITY = """
<h1>우선순위</h1>
<p class="note"><b>11/7 액션보드 대정리</b>: 루크가 노션 미완료 896건 중 329건을 휴지통으로 옮김(30일 복구 가능 · '나중에 할 안건' 페이지 95건) — 이 페이지와 일정에서 해당 항목 239건을 11/8에 뺐음. 기준: 현금에 가깝고 다른 일의 선행 조건일수록 위. 기한은 노션 액션보드 기준. [결정]은 완료로, [보류]는 P3로. <b>11/24 액션보드 개편</b>: 노션 상태에 '보류'가 생겨 보류로 바뀐 항목(<b>11/30 기준 기한 있는 보류 397건</b> — 11/29 주간 정리 203건에서 11/30 06:41 사이 397건으로 다시 늘어남(루크가 '🧹 일괄 정리 대상' 뷰를 추가로 보류한 것으로 보임 — 확인 필요), 기한 없는 보류 218건 별도 · 12/5 06:41 기준 398건·220건 · <b>12/6 06:41 기준 456건·244건</b>(12/6 05:23 일요일 주간 정리로 기한 있는 보류 +58·기한 없는 보류 +24 — 일정 53건·이 페이지 27줄 제거, 허브 묶음 줄 5개는 같은 일의 살아 있는 항목으로 연결) · 12/7 06:41 기준 456건·244건(변동 없음) · 12/8 06:41 기준 456건·244건(변동 없음) · 12/9 06:41 기준 456건·244건(변동 없음) · 12/10 06:41 기준 456건·245건([보류] 토스페이먼츠 1건 추가) · 12/11 06:41 기준 455건·245건(토탈샵 매니저 면접 1건 보류 해제 → 일정에 다시 넣음) · <b>12/13 06:41 기준 494건·257건</b>(12/13 05:23 일요일 주간 정리로 기한 있는 보류 +39·기한 없는 보류 +12 — 일정 38건·이 페이지 17줄 제거, 허브 [결정 필요] 2줄은 보류 표기, 허브 묶음 줄 2개는 살아 있는 항목으로 연결 · 12/12 실행 없음) · <b>12/17 06:41 기준 494건·257건</b>(보류 변동 없음 — 12/16 완료 13건은 툴박스 11·박태경 매출 분석 1·[결정] LV1 1, 기한 있는 새 항목 7건 + 플라우드 1건 → 일정 162 → 170건, [보류] 토스페이먼츠 P3 줄은 노션 보류로 바뀌어 뺌) · <b>12/21 06:41 기준 518건·259건</b>(12/20(일) 주간 정리로 보류 +24·+2 — 일정에 있던 19건 보류 → 뺌, 12/19~12/20 새 항목 29건 중 기한 있는 사업 10건 추가 → 일정 183 → 174건 · 완료 15건은 툴박스 9·능력치 배포 1·[결정] 5) · <b>12/24 06:41 기준 518건·261건</b>(변동 없음 — 12/23 새 항목 6건 중 기한 있는 사업 2건(원크루 채팅) · <b>12/25 06:41 기준 518건·261건</b>(변동 없음 — 12/24 새 항목 10건 중 기한 있는 사업 6건 전부 연말특별반·인베이더 정산 → 일정 205 → 211건, 완료 2는 [실적] 1·[결정] 1, 사업 외 개인 2 제외) · <b>12/27 06:41 기준 549건·266건</b>(12/27 05:25 일요일 주간 정리 '[주간정리 2026-12-27] 자동 보류'로 +31·+5 — 일정에서 보류 31건+완료 1건(스튜디오 난 미팅) 제거, 이 페이지 일반 줄 20줄·새 항목 1줄(토탈샵 협업안) 제거 · 12/26 새 항목 15건 중 기한 있는 사업 10건(박○○ 대표님 6·스튜디오 난 후속 4) + 플라우드 12/26 미팅 1건 추가, 완료 5([결정] 1·툴박스 3·준비 글 1)) · <b>1/2 06:41 기준 549건·266건</b>(변동 없음 — 1/1 노션 보드 편집 0건(상태 변화·새 항목 0), 플라우드 1/1 녹음 0건, 유니버스 0건 → 일정 213건 그대로 · 새 항목 창 12/26~: 12/25 등록 2줄(통장 묶인 돈 P0 · 12/25 등록 P1 사업 4건) 일반 줄로 이동, 새 줄 0) · <b>1/1 06:41 기준 549건·266건</b>(변동 없음 — 12/31 노션 상태 변화 0건, 새 항목 1건(원크루 사이트 환불 문의 통화 대응 교육 프롬프트 1/4 P1 → 일정 212 → 213건·이 페이지 P1 새 항목 1줄), 플라우드 12/31 녹음 0건, 유니버스 0건 · P1 제목 ~12/31 → ~1/31) · <b>12/31 06:41 기준 549건·266건</b>(변동 없음 — 12/30 노션 상태 변화 0건, 새 항목 0건, 플라우드 12/30 녹음 0건, 유니버스 0건 → 일정 212건 그대로) · <b>12/30 06:41 기준 549건·266건</b>(변동 없음 — 12/29 노션 상태 변화 0건, 새 항목 0건, 플라우드 12/29 녹음 0건 → 일정 212건 그대로) · <b>12/29 06:41 기준 549건·266건</b>(변동 없음 — 12/28 노션 상태 변화 0건, 새 항목 사업 1·사업 외 개인 1, 플라우드 6건은 이 실행이 등록 → 일정 205 → 212건) · <b>12/28 06:41 기준 549건·266건</b>(변동 없음 — 12/27 노션 상태 변화 0건, 새 항목 1건(박○○ 대표님 페이지 발행 12/28 P0)·완료 0) · <b>12/26 06:41 기준 518건·261건</b>(변동 없음 — 12/25 새 항목 31건 중 기한 있는 사업 10건(키티티 토탈샵 5·현금흐름 보드/원크루 사이트 3·법인 수익 집중 1·강사 런칭 1) + 플라우드 12/25 운영 회의 이사 몫 4건 → 일정 211 → 225건 · 완료 13(원크루 사이트 3·대화 화면 2·지출 분석기·템플릿 링크·[결정] 5 중 사업 2) · 사업 외 개인 6 제외(개인 재정·데이트) · [보류] 2(현금흐름 보드 크루 확장·변호사 확인)는 P3 보류) + 플라우드 12/22~12/23 녹음 13건 → 노션 9건 추가 → 일정 194 → 205건 · 완료 4건은 툴박스 2·원크루 2) · <b>12/23 06:41 기준 518건·261건</b>(기한 있는 보류 변동 없음, 기한 없는 보류 +2 — 12/22 등록 [보류] 맥북 교체·교육 자료 이사 — 12/22 새 항목 18건 중 기한 있는 사업 8건 + 플라우드 12/21 연말특별반 상담 9건 추가 → 일정 177 → 194건 · 완료 7건은 툴박스 2·원크루 1·[결정] 3(사업 외 개인 1 제외) · 사업 외 개인 2 제외) · <b>12/22 06:41 기준 518건·259건</b>(보류 변동 없음 — 12/21 새 항목 8건 중 기한 있는 사업 3건 추가 → 일정 174 → 177건 · 완료 4건은 툴박스 3·[결정] 현수막 1 · 사업 외 개인 1 제외) · <b>12/19 06:41 기준 494건·257건</b>(보류 변동 없음, 12/18 06:41 기준도 변동 없음 — 12/18 완료 5건은 P 없는 툴박스, 기한 있는 새 항목 사업 7건 + 플라우드 1건 → 일정 175 → 183건, 사업 외 개인 5건 제외) · <b>12/16 06:41 기준 494건·257건</b>(변동 없음 — 12/15 완료 5건은 모두 P 없는 툴박스 항목, 일정 162건 그대로) · <b>12/15 06:41 기준 494건·257건</b>(변동 없음 — 12/14 완료 1건은 P 없는 툴박스 항목, 보류 변화 0) · <b>12/14 06:41 기준 494건·257건</b>(변동 없음 — 12/13 노션 상태 변화 0건, 새 항목은 사업 외 개인 7·툴박스 완료 1) · 보류된 항목은 우선순위도 P3로 바뀜)은 일정·이 페이지에서 뺐음(11/29 일정 147건·이 페이지 76줄, 11/30 일정 186건·이 페이지 93줄 제거). 아래 P3 구간의 노션 보류 항목은 그대로 둠. <span class="tag">새 항목</span>은 최근 7일(12/26~) 안에 노션에 생긴 미완료 항목입니다.</p>

<h2>P0 · 이번 주 <small>~1/3</small></h2>
<div class="card red">
  <ul class="list tasks">
    <li data-g="developer-accounts"><span class="tag cash">선행 조건</span><div class="t">개발자 계정 3종 등록 — Apple Developer / Google Play / Microsoft Store</div><div class="m">기한 10/2 지남(노션 미완료) · 앱 배포(툴박스 PWA→앱, 영상공장, 블로그타이퍼) 전부의 앞단. 루크가 "제일 높은 등급"으로 지정(9/30)</div></li>
    <li data-g="platform-director-meeting"><span class="tag cash">현금</span><div class="t">박종혁 본부장 협업 — 10/9 회의 진행(녹음) → 10월에 정할 세 칸(10/16 · 다섯 칸에서 축소)</div><div class="m">월 300만 고정 3개월·수익 6:4·카페 3,000명 목표(녹음 요약, 계약 미확정 · 총액 확인 필요) · 노션 '10/8 종혁 본부장 미팅'은 미완료 — 완료 처리 확인 필요 · <a href="../park/">협업 평가</a> · <a href="../platform/">전략 페이지</a></div></li>
    <li><span class="tag cash">현금</span><div class="t">3PL 수강생 재고 당근·외부 판매 — 2주 내 첫 등록</div><div class="m">기한 10/1 지남(노션 미완료) · 동의서 → 시트·사진 → 당근 비즈프로필 → 30개 등록 → 광고 10만 테스트</div></li>
    <li><span class="tag cash">현금</span><div class="t">디노 12주 빌드업안 전달·합의 (10/4) → 10/5 1주차</div><div class="m">상품별 배분 비율 확정 · 1주차 콘셉트 3안 중 선택</div></li>
    <li><span class="tag cash">현금</span><div class="t">원크루 문의(오픈채팅) 가격 안내 + 상담 통화</div><div class="m">3,900만 / 3,300만 · 신한카드 네이버페이 60개월 '세팅 가능'으로 표현</div></li>
    <li><span class="tag cash">현금</span><div class="t">툴박스 구독권 오픈일·가격·사전 신청 안내 문구</div><div class="m">토스페이먼츠 심사 전이라 사전 신청 형태</div></li>
    <li><div class="t">10/25(일) 6기 무료 라이브 — 시간·신청 링크</div><div class="m">날짜는 10/4 노션 [결정]으로 확정 · 시간 19:00는 10/2 녹음 언급값, 신청 링크 확인 필요 · 록터뷰 2회차 영상에 링크</div></li>
    <li><div class="t">뷰셀 유튜브 2화 — 대본 9/30 · 촬영 10/2 · 공개 10/7</div><div class="m">담당 메이브님 · 3화는 실제 상품 마진 계산</div></li>
    <li><div class="t">물류 안정화 — 책임자 단일화(9/30), 삭제/무효화 임시 규칙(10/1), 프로세스 맵(10/2), 운영 가이드(10/4)</div><div class="m">입고 미처리 상태에서 운송장 출력되는 오류 긴급 대응</div></li>
    <li><div class="t">수강생 화장품법 소송 초동 대응 지원 (10/6)</div><div class="m">답변서 기한·변호사 연결 · 대응 전자책 20쪽 완성됨 · 9/30 컨설팅에서 대응 선택지 논의(결정은 수강생 몫)</div></li>
    <li data-n="https://app.notion.com/p/40e0cf8fea04815e9d9efd7107fd5765"><div class="t">300억 엑시트(11/4 클로드 페이지 /exit300/) P0 3건 — 수강생 → 활성 셀러 전환율 실측(11/9) · 모든 수취 주체를 힐링디어스 법인으로 전환(11/30) · 메이븐·디노와 주주간계약 체결(11/30)</div><div class="m">11/4 노션 4건(11/4 등록, 목표 칸 비어 있음) · 2년째 법인 매출이 거의 없음 — 인수자는 법인의 반복 가능한 수익을 삼 · 전환율이 300억 가능 여부를 가르는 지표(풀 5,400명 기준 37%면 288억, 10%면 78억 — 가정값) · 베스팅 4년+1년 클리프 전원 적용, 변호사 작성 · 세무사 확인 필요</div></li>
    <li data-n="https://app.notion.com/p/4110cf8fea0481bc9957e923998c0439"><span class="tag cash">현금</span><div class="t">300억 엑시트 11/7 후속 P0 — [결정 필요] 수익을 힐링디어스 법인으로 모으는 전환 계획(11/30) · [결정 필요] 물류 수익에 루크·법인 몫이 없는 구조 — 배분 전에 법인 매출 경로 먼저(11/30)</div><div class="m">11/7 낮 채팅에서 노션 등록(11/7 등록) · 노션 메모: 법인 2년째 매출 거의 없음, 수익이 개인으로 흩어짐 — 300억 목표보다 선행, 세무사와 같이 볼 것 · 같은 날 [결정] 디노 합류(물류 책임자)</div></li>
    <li data-n="https://app.notion.com/p/4110cf8fea048130812ed113351546f8"><span class="tag cash">현금</span><div class="t">셀러 멤버십 파일럿 설계 확정(11/30) — 9월 '멤버십+공급형' 기획서 v0.1 기반, 12월 창립 멤버 50명(대기방 10개 · 월 2.9만 · 주간 공급 상품 10개 + 프로그램 + 3PL 옵션 · 노코드) · 위너/슬롯 규칙·반사입 원칙·KPI(3개월 유지율 70%) · [결정 필요] 멤버십과 스월백 강의 판매 충돌 해소 규칙(11/15)</div><div class="m">11/7 낮 채팅에서 노션 등록(11/7 등록) · 선행: 통판 신고·토스 운영 키 · 기대 결과: 반복층의 첫 상품, 3월 300명 월 2,000만 목표 · 충돌 규칙: 강의=평생 소유 / 멤버십=월 임대, 스월백 유입자는 1/20 라이브 다음 날 다운셀로만, 12월 파일럿은 인베이더 대기방만</div></li>
    <li data-n="https://app.notion.com/p/41c0cf8fea0481cca041d9da1bd8c7d9"><div class="t">물류 운영 방식(전담 운영 vs 수익 배분) 비용 산정 기준 정리 — 공간·시스템 사용료·관리비, 이용자 수/입출고 건수 기준 단가 · 현재 물량(주 약 200건)·인력 기준 비용 + 물량 증가 시 인원 · 입고·출고·CS 담당 인원·근무 시간 → 주말 정리본 공유(11/23), 2주 안(12/2) 기준 검토</div><div class="m">플라우드 11/18 '메이븐 11-18 사업 운영 회의: 3PL 물류·인력·마케팅 전략'(129분, 18:00 KST, 3인 — Speaker 1=메이브님·Speaker 3=루크) 후속 조치 묶음 → 노션 새 항목(11/19 등록, 기한 추정) · [결정 필요] 물류 수익 구조(11/30)와 이어짐 · 주 200건 중 별도 처리 50~80건의 기준은 불명확(확인 필요) · 파트타임 채용안·급여 수치·개인 관계 내용은 싣지 않음</div></li>
    <li data-n="https://app.notion.com/p/41e0cf8fea048103b836f87e15fb57fe"><div class="t">[결정 필요] 원크루 라이브 특강 4장(사례) — 비공개 검토표 보고 표시 · 당사자 동의 한 줄 · 소개 화면 값 한 줄 알려주기(P0 진행 중, 기한 없음)</div><div class="m">11/20 노션(11/20 등록) · 11/20 직접 보고 '막힘'(사이트 구조 확인·질문 목록)의 남은 결정 → 허브 [결정 필요] 맨 위 · 4장·60분 진행표는 비공개 아티팩트, 시간·플랫폼은 빈칸</div></li>
    <li data-n="https://app.notion.com/p/4200cf8fea04812d8070dce13e7dce18"><span class="tag cash">현금</span><div class="t">인베이더 정산 P0 3건 — 정산 1차 확인: 감사 메시지+플레이북 전자책 발송 → 미정산액·지급일 서면 회신(11/29, 진행 중 — 11/23 의장님께 감사 인사+전자책 발송 완료) · 미회신 대비 내용증명 초안·가압류 변호사 상담 준비(11/29) · 대응 순서 수 메이븐님 / 목 박○○ 대표님 서면 확인 / 12/10 이후 의장님(11/26)</div><div class="m">11/23 채팅 '인베이더 정산 확인용 네이버 전자책' 등록(프로젝트 '인베이더 종료·정산', 목표 9월 현금) · 의장님 자사몰 협업 검토는 P2(12/11) (11/23 등록)</div></li>
    <li data-n="https://app.notion.com/p/4220cf8fea048171be43e76a428b4504"><div class="t">힐링디어스 사업자등록 주소 정정(본점이전 반영) — 11/24 홈택스 정정신고 접수 완료 → 처리결과 확인 → 새 사업자등록증 PDF → 전 사무실 임차인·새 사무실·세무사 전달 → 은행·통신판매업·판매채널 주소 변경(12/3 P0 진행 중 — 기한 11/29 → 12/3)</div><div class="m">11/24 채팅 '힐링디어스 사업자 주소변경' 등록(프로젝트 '힐링디어스 법인 정리') · 접수번호·주소는 노션에만 (11/24 등록)</div></li>
    <li data-n="https://app.notion.com/p/4240cf8fea0481899a31d3141f881fec"><span class="tag cash">현금</span><div class="t">정복녀 대표님 무료특강 기획 — 컨셉·날짜·가격·혜택 확정(11/29 P0, 진행 중): [결정] 컨셉 A '엄마의 비밀 ○○ 창고' 흐름으로(이름은 흐름 보며 확정) · 전체 흐름 v1 12파트 58장 약 130분 발행 → 루크 흐름 피드백 → 이름 확정 · 특강 날짜·정규 강의 가격·커리큘럼 4회 주제 받기 · 수강생 사례 추가 확보</div><div class="m">11/26 채팅 '원크루 / 정복녀 무료특강 기획' 등록(프로젝트 '정복녀 강의 런칭' — 기존 '정복녀 강사 런칭'·'가을 대표님 강의 런칭'과 같은 사람, 표기 통일 확인 필요) · 12월 초 무료특강으로 정규 강의(4회) 수강생 모집 (11/26 등록)</div></li>
    <li data-n="https://app.notion.com/p/4260cf8fea0481f28a10cecb48689955"><div class="t">강○○ 대표님 통화 → 일십백천 1차 세션 날짜 확정(11/28 13:00 P0, 시작 전) — 통화 전 가격·구성 한 줄 확정 · 메이븐님과 소개 수익 배분 합의 · 법인 계좌로 결제 · 원크루는 앵커로만(3,500만에 열지 않음) · 통화 후 30분 안에 요약 카톡</div><div class="m">11/28 채팅 '강태욱 대표 통화 가이드' 등록(프로젝트 '일십백천', 목표 L1 법인 매출·이익 확보, 출처 컨설팅) · 기대: 신청 의사 + 12/5(토) 1차 세션 확정, 1주 내 결제 · 11/29 06:41 기준 통화 결과 기록 없음 (11/28 등록)</div></li>
    <li data-n="https://app.notion.com/p/4280cf8fea048122ba8ecbaafe99ad92"><div class="t">12/7(월) 밤 10시 고부가가치 특강 — P0 6건: 소개·신청 페이지 오픈+단톡방 카톡(11/30, 진행 중) · 온도표 순서표 12명 개인 초대(12/2) · 강사 모집 1주차 준비 — 수요 조사·매출 인증·강의업체 2~3곳·계약서 초안(12/5) · 온도표 규칙 수정(12/5, 진행 중) · 강의안·가치 스택·상담 QR + 리허설 후 12/6 밤 진행 여부 점검(12/6) · 무료 자료 6종 매일 발송(12/1~12/6)</div><div class="m">11/30 채팅 '특강 일정 기획'·'온도표 1주 분석' 노션 등록(프로젝트 '12/7 고부가가치 특강', 목표 L1) · [결정] 11/30: 특강 12/7 밤 10시, 1차 마감 12/14, 오늘 공지, 매일 무료 자료 1개 · CTA 원크루 3,500만 / 강사 런칭 1,000만 · 기대 신청 120명 (11/30 등록)</div></li>
    <li data-n="https://app.notion.com/p/42a0cf8fea0481d08af9c666f087a734"><div class="t">12/7 특강 12/2 채팅 등록 P0 3건 — 원크루 사이트 '3파이프라인 개론' 단독 자료 + 완독 후 해금 자료 4종 오픈(12/3 · 기존 '무료 자료 6종 매일 발송' 대체) · 11/23 특강 공개용 롱폼(약 30분) 편집·유튜브 업로드 + 해금용 클립 3개(12/4, 공개 전 비밀번호·실명·투자 조언 구간 삭제) · 무료 1:1 상담 '맞춤 결과지' 틀(주제 5종 공통 3~5쪽, 12/6)</div><div class="m">12/2 채팅 '특강 사전 자료 설계'·'특강 영상 편집 기획'·'특강 신청서 설계' 노션 등록(프로젝트 '12/7 고부가가치 특강', 목표 L1) · 12/2 직접 보고 5건으로 제목 '고부가가치 설계 워크숍'·무료 상담 신청·단톡방 자동 연결·개론→해금 자료 4개 완성(노션 개론 항목은 시작 전 — 완료 처리 대상) · 기존 무료 자료 6종 항목은 보류로 바뀜 (12/2 등록)</div></li>
    <li data-n="https://app.notion.com/p/42c0cf8fea0481e0b636e554eafdcb98"><div class="t">공방 '(전)수강생' 등급 + 옛 수강생 약 100명에게 11/23 특강 1편 영상·12/7 워크숍 초대 링크 발송(12/5 P0) — 첫 화면 단추 3개(시즌2 강의 신청(할인가) / 12/7 워크숍 / 무료 1:1 상담) · 확정 필요: 이용 기간·환불 규정·할인 마감일, 결제는 법인 계좌</div><div class="m">12/4 채팅 '전수강생 계정 설계' 노션 등록(프로젝트 '12/7 고부가가치 특강', 목표 L1) · 등급·초대 가입·첫 화면·영상 카드 배포는 12/4 노션 툴박스 완료 (12/4 등록)</div></li>
    <li data-n="https://app.notion.com/p/42c0cf8fea0481d8ba93c5130f621635"><div class="t">다마고치(스스로 월백 리턴즈) 프로젝트 정리(12/6 P0, 진행 중) — 광고 중단 → 계약서 중도 종료·잔여 지급 조항 확인 → 민트님 통화 → 종료 합의 서면화(종료일·최종 지급액·채널·광고 계정·신청자 명단·촬영 원본 이관)</div><div class="m">12/4 채팅 '다마고치 종료 검토' 노션 등록(목표 L0) · 12/4 루크 결정: 빨리 정리, 이번 정산은 약속대로 지급·추가 지출은 어려움 · PD님은 따로 정리 · 신청자 5명은 12/7 워크숍 초대 (12/4 등록)</div></li>
    <li data-n="https://app.notion.com/p/42c0cf8fea0481e6a15dd83fdb1c49ba"><span class="tag cash">현금</span><div class="t">키티티 토탈샵 전략 설계 12/4 채팅 P0 14건 — 현황 질문 12개 답변(12/6, 진행 중) · 오픈 멤버 입사 확정(12/6) · 운전자금 3개월분 확보 방안(12/6, 진행 중) · 초기 자금 숫자 확인(12/6) · 지영 미수금 대응 조사(12/6, 진행 중) · 오픈멤버 공고 수정(12/6, 진행 중)·원장 결정 받기(12/6)·공고 재게시(12/6)·매니저 면접(12/6) · 공동 보드 공유(12/6) · 세무사 회원권 과세 확인(12/11) · 광고 발송 수단(12/11) · 3층 영업신고 구조(12/13) · 회원권 설계안 v2 확정(12/13, 진행 중)</div><div class="m">12/4 채팅 '토탈샵 전략 설계·평가'·'키티티 오픈 회원권 설계'·'오픈멤버 채용 공고 진단·모집 전략' 노션 등록(프로젝트 '키티티 토탈샵', 목표 L1·월 3000~5000만 구조) · [결정] 전략 설계·평가 전용 채팅 운영 시작 · [결정] 지영 전달용 페이지는 별도 저장소에 배포 · [보류] 루크 보상 구조 확정은 P3 · 1월 말 프리오픈 목표 · 계약·자금 수치는 싣지 않음 (12/4 등록)</div></li>
    <li data-n="https://app.notion.com/p/42d0cf8fea0481bd928dec4ea0d95a5c"><div class="t">키티티 12/5 채팅 등록 P0 4건 — 네이버 예약 할인 쿠폰 노출 확인(12/6 12시 이후)+리뷰 답글+카페 등업(12/6) · '최고 피부관리사 모임' 다음 카페 등업 확인(12/6, 진행 중) · '수노아저씨의 미용구인구직' 카페 가입·등업(12/7, 진행 중 — 등업되면 오픈멤버 공고) · '손톱나라' 카페 가입·등업(12/12, 진행 중 — 휴대폰 본인인증 대기)</div><div class="m">12/5 채팅 '토탈샵 전략 설계·평가'·'키티티 카페 등업'·'수노아저씨 카페 가입'·'손톱나라 카페 가입' 노션 등록(12/13: 쿠폰 항목 보류 → 손톱나라 등업 항목으로 연결)(프로젝트 '키티티 토탈샵'·'키티티'·'키티티바이지영' 세 가지 표기) · 직접 보고 3건(12/5 17:09~17:14) 같은 내용 (12/5 등록)</div></li>
    <li data-n="https://app.notion.com/p/42c0cf8fea04818ebb72e430e8d3e249"><div class="t">토탈샵 면접 후보 채용 여부 결정·연락 — 12/10 면접 2건 완료, 12/15(화) 추가 면접까지 보고 판단(12/19 P0 진행 중 — 12/13 제목·기한 변경 반영)</div><div class="m">12/4 등록 항목이 12/6 보류 → 12/10 P0 진행 중으로 되살아남(12/11 06:41 기준) · 플라우드 12/10 면접 녹음 2건(후보 개인 정보는 적지 않음) (12/10 갱신)</div></li>
    <li data-n="https://app.notion.com/p/42d0cf8fea0481a2a3ebfea3e57ce618"><div class="t">정복녀 대표님 강의 리허설 12/6(토) 16:30 — PPT 함께 읽으며 전달 태도·표현 연습 · '세 가지 강조점' 내용 정하기(12/6 P0)</div><div class="m">플라우드 12/5 '[OneCrew] 정복녀 대표님 찐초보 7기'(124분) 코치 Action Item → 노션 새 항목 (12/6 등록)</div></li>
    <li data-n="https://app.notion.com/p/42e0cf8fea04818386a2db831a1dd72f"><div class="t">정복녀 대표님 무료특강 PPT 12/6 채팅 루크 몫 2건 — 대표님께 사진 2장(베란다 재고 박스·창고 전경) 받기 · 파트별 실제 손해 경험·금액(재고 금액·물건 못 구한 기간·날린 광고비·상품 하나 올리는 시간 + 사진) 받기(12/6 P0)</div><div class="m">12/6 채팅 '원크루 본론 PPT' 노션 등록(프로젝트 '정복녀 원크루 무료특강 PPT', 목표 L1) · 같은 채팅 [결정] 3건(본론 ver2 구조·손해 4가지 도입·파트별 손해→해결 순서)은 최근 [결정]에 · 12/6 16:30 PPT 같이 읽기 때 요청 예정이었음 (12/6 등록)</div></li>
    <li data-n="https://app.notion.com/p/42e0cf8fea04818ca579c72d0ffb57dd"><div class="t">물류 12/6 회의 P0 2건 — 현장 처리 역량 점검: 12/7(월) 디노님 단독 처리 CAPA 확인 → 12/10~11(목·금) 루크 현장 동행(12/11 P0) · [결정 필요] 디노님 보상·수익 배분 조건 최종 합의 → 계산 기준·지급 예시 문서화(12/12 P0, 추정)</div><div class="m">플라우드 12/6 '회의: 강의 사업·상품 판매·물류 운영 및 보상'(35분) → 노션 새 항목 2건(프로젝트 '물류·3PL', 목표 L3) · 처리량 약 150건 추정 vs 목표 500건은 회의 발언 · 보상 수치는 싣지 않음 (12/7 등록)</div></li>
    <li data-n="https://app.notion.com/p/42f0cf8fea048127a6e9ded2f73c01ef"><div class="t">12월 현금 12/7 채팅 P0 3건 — 메이븐님과 특강 수익 배분·디노님 보상 글로 확정(12/9) · 뷰셀 무료 특강(12/15) 가격표·결제 수단 확정(12/10 — 카드·현금 가격 차이, 스마트스토어 결제는 세무사·정책 확인 후) · 모집 공지 4회 12/11~12/14 + 회차별 무료 자료 배정(12/14)</div><div class="m">12/7 채팅 '12월 현금 정리'·일정 규칙 노션 등록(목표 L0) · [결정] 12월 수익 줄기 3개 · [결정] 뷰셀 특강 단일가·결제 루크 직접·루크 개인 명의(법인 밖 수익 — 확인 필요) · 12/9 배분·보상 건은 [결정] 디노님 퇴사·특강 수익 5:5로 완료 처리 (12/7 등록)</div></li>
    <li data-n="https://app.notion.com/p/42f0cf8fea0481f08c56c7b60a36ef48"><div class="t">정복녀 대표님 무료특강 본론 '물건 구하기' 문장 정리 + 창고 이야기 이동(덱 v21, 12/13 P0 진행 중) — 다음: 광고비·시간·재고 파트도 같은 기준, 파트 첫 장 '이렇게 손해 봐요' 제목 구체화</div><div class="m">12/7 채팅 '원크루 본론 PPT / 문장 명확하게' 노션 등록(프로젝트 '정복녀 원크루 무료특강 PPT', 목표 L1) (12/7 등록)</div></li>
    <li data-n="https://app.notion.com/p/42f0cf8fea048115b94bd30c804782ec"><span class="tag cash">현금</span><div class="t">우○○ 대표님 일십백천 1:1 컨설팅 — 1차 시장조사 35개 → 추천 3개(생강청·치아씨드·도라지청) 전달, 다음 주 금 20:00 공급처 확정 후 1개 진입(12/11 P0 진행 중)</div><div class="m">12/7 채팅 노션 등록(프로젝트 '일십백천 1:1 컨설팅', 목표 월 3000~5000만) · 루크: 규칙 점검·타깃 7곳 추적·리뷰 50 설계·재검색 (12/7 등록)</div></li>
    <li data-n="https://app.notion.com/p/42f0cf8fea0481cd8b06ed7973cc29e9"><div class="t">정복녀 대표님 후속 코칭(리허설 3회차) 12/8(화) 14:50 — 12/7 리허설 표현 수정 의견 강의안 반영 · 공개 가능한 수치·사진 반영 · 수정 정리 담당·반영 시점 확정(12/8 P0)</div><div class="m">플라우드 12/6(33분)·12/7(49분) '[OneCrew] 정복녀 대표님 찐초보 7기' 강사 Action Item → 노션 새 항목(프로젝트 '정복녀 강의 런칭') · 대표님 몫(속도·텐션 연습)은 넣지 않음 (12/8 등록)</div></li>
    <li data-n="https://app.notion.com/p/4300cf8fea0481bba58edafbc2bb70a6"><div class="t">원크루 12/8 상담 후속 P0 3건 — 워크숍 문의자 상담 전 질문지(유형별) + 문의 11건 통화(12/9, 진행 중) · 신규 1명 계약서 발송·설명 통화 + 정식 결제 수단·분납 일정 확정(12/9 — 상품 바꿔 등록하는 카드 결제는 쓰지 않기) · 검토 중 1명 답변 확인(하루 검토 약속) + 합류 시 재정 부담 기준(12/9)</div><div class="m">12/8 노션 등록(목표 L0, 프로젝트 없음) · 플라우드 12/8 상담 녹음 2건(각 60분)과 같은 건 · 질문지·개인 링크·답 조회는 12/8 직접 보고 4건으로 배포 (12/8 등록)</div></li>
    <li data-n="https://app.notion.com/p/4300cf8fea0481e68eadf47d396ce3d4"><div class="t">강사 런칭 12/8 등록 P0 3건 — [결정] 조건: 계약금 1천만·최종수익 6:4(강사 6)·지원 12가지·1회차 수익 없으면 전액 환불(완료) · 계약서 조항 정리(수익 정의·환불 조건·계약 기간·강사 의무) 후 변호사 확인(12/13) · 소개 페이지(원크루 사이트, 12/8 진행 중 — 직접 보고 완료) · 공방 다시보기 팝업+마이페이지 원크루 소개 연결(12/9 — 툴박스 완료 항목과 같은 일로 보임)</div><div class="m">12/8 노션 등록(목표 L1·L0, 프로젝트 없음) · 환불 조건부 계약금은 확정 매출 아님 — 세무사·변호사 확인 지점 (12/8 등록)</div></li>
    <li data-n="https://app.notion.com/p/4310cf8fea048146a2d0d4391e19748a"><div class="t">[결정 필요] 본론 PPT '창고' 낱말 나누기 — 싸게 떼어 오는 곳 = 창고, 포장·발송해 주는 곳 = 다른 이름(물류대행 등) → 이름 정해지면 '창고가 보내요' 화면 한꺼번에 교체(12/13 P0)</div><div class="m">12/9 채팅 '원크루 본론 PPT / 강사 만들기 강의안' 노션 등록(프로젝트 '정복녀 원크루 무료특강 PPT', 목표 L1) · 12/6 통화에서 루크가 '물류대행 등 다른 말로' 고민하기로 (12/9 등록)</div></li>
    <li data-n="https://app.notion.com/p/4310cf8fea048153af54e879d303bd24"><span class="tag cash">현금</span><div class="t">정복녀 대표님 무료특강 PPT 12/9 채팅 P0 4건 — 대표님께 상품 11개 사진·실제 수치 받기(12/13) · 12/9 읽기 연습 통화 기반 수정 제안 7가지 루크 확인 후 반영(12/13) · 본론 PPT를 50~70대 수강층·확정 혜택에 맞게 다시 맞추기(루크 결정 필요, 12/13) · 풀케어반 전용 소싱 도구 새로 만들지/기존 창고 사이트 묶을지 주말 결정(12/13)</div><div class="m">12/9 채팅 노션 등록(프로젝트 '정복녀 대표님 무료특강 본론 PPT'·'…셀피티 강의 런칭', 목표 L1·월 3000~5000만) · 같은 날 [결정] 2건(셀피티 혜택 13가지·멱살반 4가지 회신 · 본론 PPT 190장)은 최근 [결정]에 · 완료 1(대본 페이지 창 크기 v22) (12/9 등록)</div></li>
    <li data-n="https://app.notion.com/p/4310cf8fea0481d0bff7ebce0baa2873"><div class="t">12/15 뷰셀×멘토루크 특강 12/9 채팅 P0 4건 + 카드결제 1건 — 12/10 21:00 정산금 입금 확인 → 진행 최종 확정·새 대기방(12/10) · 6주 목차 주차 배분 메이브님과(12/12) · 259만 과정 환불 규정 변호사 확인 + 단비페이 심사·입금 계좌(12/13, 진행 중) · 도매·시연·가격 자료 + 12/14 23:00 리허설·송출 도구(12/14) · 단비페이 카드결제 실테스트(12/13, 진행 중)</div><div class="m">12/9 채팅 '12/15 특강 준비물'·'단비페이 카드결제 가능 여부' 노션 등록(프로젝트 '12/15 뷰셀×멘토루크 특강'·'카드결제 수단 구축', 목표 L1) · [결정] 단비페이 단기 브릿지·개인 계좌 입금(법인 매출 아님 — 필터 2) · [보류] 토스페이먼츠·대체 PG는 P3 (12/9 등록)</div></li>
    <li data-n="https://app.notion.com/p/4310cf8fea0481d986bae1bbf94eda5e"><div class="t">원크루 12/9 등록 P0 3건 — 원크루 안내 페이지(12/9, 진행 중 — 직접 보고 12건으로 배포됨) · 신규 문의 1명 통화 12/10 08:00, 통화 전 안내·질문지 발송(12/10) · 원크루 사이트 채팅에 '배포해 줘'+'0005_crew_deep_notes 실행해 줘'(심화 16 강사 만들기 강의안 + 느낀 점 자리, 12/13)</div><div class="m">12/9 노션 등록(목표 L0·L2) · 검토 중 1명은 [결정] 이번에 합류하지 않음(12/9) · 신규 문의 1명 통화 12/10 08:40 진행 39분 → 완료 처리(12/11 06:41 기준), 이 줄의 노션 주소는 사이트 채팅 배포 항목으로 (12/9 등록)</div></li>
    <li data-n="https://app.notion.com/p/4310cf8fea048143a652e5b5b9c6a66e"><div class="t">강사 런칭 3종 페이지 만들기 — ①혜택·과정·수익(공개) ②비용·정산·환불(공개) ③강사 교육자료(크루 전용)(12/11 P0 진행 중)</div><div class="m">12/9 노션 등록(목표 L1, 프로젝트 없음) · 12/9 직접 보고 3건(안내 세 부분 배포·아홉 가지 수정·문장 세 곳)으로 ①② 일부 배포 (12/9 등록)</div></li>
    <li data-n="https://app.notion.com/p/4310cf8fea0481b3a56ae454c4a57f76"><div class="t">물류 입고·출고 아르바이트 2명 채용 공고(오전 입고 1·오후 출고 1) — 인력 이탈 공백 대응 · 안정 뒤 전체 관리 인력 1명 추가 여부 검토(12/12 P0, 추정)</div><div class="m">플라우드 12/9 '신정현 대표님 10기'(3분) → 노션 새 항목(프로젝트 '물류·3PL', 목표 L3) · 담당 루크/메이브님 확인 필요 · [결정] 디노님 12/9 퇴사 (12/10 등록)</div></li>
    <li data-n="https://app.notion.com/p/4320cf8fea048133987cefc69b20a286"><div class="t">뷰셀×멘토루크 연말 스페셜 12/10 저녁 채팅 P0 — 공방 강의 소개 페이지+새 대기방+1차 홍보(12/11 오전) · 라이브 전 결제 테스트 1건(카드·계좌)+옛 수강생 페이지 265만 정리(12/14) · 1회차 강의안(12/19) 화요일까지(12/15) · [결정] 인베이더 미입금 → 자체 강의 6주 299만·목표 100명(완료) · [결정] 무료 라이브 12/16(수) 저녁, 앵콜 12/17·18, 1회차 12/19(토)(완료)</div><div class="m">12/10 노션 등록(목표 L0, 프로젝트·채팅 없음) · 툴박스 /viewcell-luke 소개 페이지+관리자 배포 완료 · 12/15 특강 12/9 등록 4건은 12/16 변경에 맞춰 정리 대상 (12/10 등록)</div></li>
    <li data-n="https://app.notion.com/p/4320cf8fea0481048d64e30c0f74a7ac"><div class="t">원크루 신규·예약 12/10 P0 3건 — 신규 1명 OT 12/11 09:00 + 100문 100답 개인 페이지(배포됨) / 1월 예약 1명 계약서 발송(12/11, 진행 중) · 1월 예약 1명 안내 자료 발송+금액 3,000만·납부 시점 글로 확인(12/11) · 신규 1명 잔금 2,000만 입금 확인(12/23 P1 진행 중, 1차 1,000만 결제 시작)</div><div class="m">12/10 노션 등록(목표 L0, 출처 컨설팅) · 12/10 08:40 상담 통화(39분)가 1월 예약 1명 건 · 12/9 등록 신규 1명 계약서·분납 항목은 완료 처리 대상 (12/10 등록)</div></li>
    <li data-n="https://app.notion.com/p/4320cf8fea0481668437e3ab06eea497"><div class="t">강사 런칭 12/10 등록 P0 2건 — 원크루 → 강사 런칭 전환 조건 정하기(계약금·6:4·환불 보장 적용 여부, 런칭 전 통과 기준, 동시 진행 인원, 12/13) · 셀피티 강사 계약서 확인(독점·경업금지 조항이 자체 강의와 부딪히는지)+가을님 강의안 수정(12/13)</div><div class="m">12/10 노션 등록(목표 L1, 출처 강의) · 셀피티 계약서는 12/10 [결정] 자체 강의 진행과 직결 — 변호사 확인 지점 (12/10 등록)</div></li>
    <li data-n="https://app.notion.com/p/4330cf8fea048153bd4ac04179469828"><div class="t">뷰셀×멘토루크 12/16 무료 라이브 12/11 채팅 P0 9건 — 주제 고르기 파트별 60분(12/13, 진행 중) · 화요일 공지 자료 고르기(12/13) · 신청 페이지 날짜별 자료 0시 공개(12/11) · 인베이더 대기방 공지 가능 여부 해지 계약서 확인(12/12) · 판매 구간 확정 메이븐님과(12/14) · 6주 과정 수강 신청 페이지 /viewcell-luke/apply(12/14) · 6주 과정 소개(등록) 페이지(12/15) · 소개 파트너 조건 10% 한 장+추천인 칸(12/15) · 12/15 밤 신청 수 확인 500/250 기준(12/15) + 신청 60명 → 일요일 밤 150명 목표(12/13, 진행 중)</div><div class="m">12/11 채팅 '12/15 특강 준비물' 노션 등록(프로젝트 '12/16 뷰셀×멘토루크 무료 라이브', 목표 L1) · 같은 채팅 [결정] 12/16 라이브 22:00 가격 공개·299만 단일가·정원 30명·12/18(금) 자정 마감·6주 1~3주 뷰셀/4~6주 루크 · 결제 전 필수: 통신판매업 신고·판매자 정보·수강료 259/299 확정·환불 기준 · 12/12 신청 감시 켬(첫날 밤 누적 60명) · 12/12 실행 없음 → 12/13 반영</div></li>
    <li data-n="https://app.notion.com/p/4330cf8fea048128b376c23fa897ed21"><div class="t">정복녀 대표님 특강 12/11 채팅 P0 4건 — 본론 '손해 피하기' → '이렇게 벌고 아끼기' 뒤집기 4파트 206장, 실제 숫자 교체 대기(12/13, 진행 중) · 무료특강 PPT v3 셀피티 캔바 가이드판 270장(12/13, 진행 중) · 12/11 16시 통화 플라우드 업로드 후 기획안 반영(12/12 — 플라우드에 녹음 없음) · 12/12(토) 14시 출연자 특강 진행(12/12, 진행 중)</div><div class="m">12/11 채팅 '정복녀 대표님 원크루 / 본론 PPT'·'특강 진행 기획안' 노션 등록 · [결정] v3는 캔바 순서 그대로, 공부방 빼기, 디자인 새 톤 · 바라클라바 실제 사진(12/31 P1)은 P1 구간</div></li>
    <li data-n="https://app.notion.com/p/4330cf8fea0481f697baf1d91666cfa9"><div class="t">강사 공개 모집 12/11 등록 P0 2건 — 모집 페이지(원크루 사이트)+수강생 공지 '제2의 뷰셀 강사를 초대합니다'(12/11, 진행 중 — 직접 보고로 /instructor/recruit 배포) · 열람 65명·지원 0건(12/12 07시) → 원크루 안내 클릭한 4명 개별 연락 + 지원서 문턱(문항 수·계약금 노출 시점) 점검(12/13)</div><div class="m">12/11 노션 등록(목표 L1, 프로젝트 '원크루 강사 모집') · 강사 모집은 매출 높은 수강생 10명에게 직접 연락(12/13 진행 중 항목에 포함) · 이름은 적지 않음</div></li>
    <li data-n="https://app.notion.com/p/4360cf8fea048186b46af7e516385a07"><div class="t">수요일(12/16) 라이브 1교시(뷰셀 리셀) 강의안 재구축 — 공방 채팅에 프롬프트 넣고 기획안 확인(12/15 P0 진행 중)</div><div class="m">12/14 13:48 노션 등록(프로젝트·채팅 칸 비어 있음, 목표 L0, 출처 강의) · 12/16 무료 라이브 1교시용 (12/14 등록)</div></li>
    <li data-n="https://app.notion.com/p/4360cf8fea048130a7d4e20940a1e45d"><div class="t">정복녀 대표님 특강 12/15 채팅 P0 3건 — 대본 '하루 1시간' 표현을 실제 운영 시간과 맞게 정리(주문 처리 1시간 / 전체 운영 시간 구분, 12/20) · 셀피티에 강조 포인트 3가지 회신(12/20, 진행 중 — 초안 완료, 후킹 1순위 베란다 재고 실패담·첫 강의 혜택 자동 등록 프로그램 7일권) · 대표님께 상세페이지 증빙 자료 10종 요청·수집(12/20 — 코칭생 2~3명 성과·매출 인증 캡처가 가장 급함)</div><div class="m">12/15 03:40 채팅 '정복녀 대표님 특강 진행 기획안' 노션 등록(프로젝트 '정복녀 대표님 강의 런칭', 목표 유입·리스트 확보, 출처 강의) · 자료 목록은 클로드 문서 '부업 강의 상세페이지 조사' · 대표님 실제 운영 수치는 노션 메모에만 (12/15 등록)</div></li>
    <li data-n="https://app.notion.com/p/4380cf8fea0481118f0fedd1947bd67a"><div class="t">12/16 라이브 강의안·결제 12/16 등록 P0 4건 — 2교시(도매→카탈로그) 강의안 공방 업로드·【확인】 12곳·시연 상품(12/20 주간 정리로 보류) · 2교시 v3 【확인】 장·캡처(진행 중) · 3교시 세일즈 강의안 v1 가격·혜택(진행 중) · 결제 상세페이지 결제 링크·환불 규정(진행 중) — 모두 12/16 기한</div><div class="m">12/16 노션 등록(출처 강의, 목표 L0·L1, 프로젝트 없음) · 같은 날 툴박스 완료 11건(2교시 deck-2 56장 → v3 60장 · 3교시 deck-3 27장+참석자 혜택 장 · 집중반 10명 한정 3장+6주 과정 결제 페이지 공개 · 6주 일정 매주 토 14시 12/19~1/23 · 3교시 새 디자인 · 발표 화면 새 창) · 라이브 결과(참석·결제 수·결제 경로) 기록 없음 (12/16 등록)</div></li>
    <li data-n="https://app.notion.com/p/4380cf8fea0481aa919fe4e8a75f0b1e"><div class="t">박태경 대표 12/16 채팅 P0 2건 — 네이버 커머스 API 키 재발급(12/17) · 12월 매출 분석 피드백 전달: 원가 누락 정리·손해 상품 중단·저마진 구간·고가 품목 소싱 방향(12/20)</div><div class="m">12/16 채팅 '박태경 대표 12월 매출 분석' 노션 등록(프로젝트 '박태경 대표 1인 유통 컨설팅', 목표 운영 효율·L1) · [완료] 12월 매출 분석(12/1~16) 1건 · 대표님 매출·마진 수치는 싣지 않음 · 플라우드 12/16 16:02 세션(52분)은 Action Item 전부 대표님 몫 → 노션 새 항목 없음 (12/16 등록)</div></li>
    <li data-n="https://app.notion.com/p/4380cf8fea0481b181dbed71b70fdacf"><div class="t">5일 무료 체험판 2건 — 자동상품등록 체험판 서버 올리고 나눠 주기(P0 진행 중, 기한 없음, 담당 미기재) · 도매꾹 수집기 체험판 실제 시험 후 배포(P0 진행 중, 기한 없음)</div><div class="m">12/16 노션 등록(프로젝트 '셀수다 자동상품등록'·'도매꾹 카탈로그 수집기', 출처 개발) · 남은 것: 다른 번호 가입 막힘 확인·시험 기록·설명서·배포 파일·동의·경고 문구 전문가 확인 · 같은 날 [결정] LV1 수집기 v4.16 마진>매입원가 '확인 필요' 표시 (12/16 등록)</div></li>
    <li data-n="https://app.notion.com/p/4390cf8fea0481fc878ed5928626f4c5"><span class="tag cash">현금</span><div class="t">뷰셀×멘토루크 6주 과정 결제 마감 12/17 등록 P0 5건 — 6주 과정 결제자 입금·승인 한 명씩 확인(12/17) · 집중반(10명 한정) 남은 자리 숫자 고치고 10명 차면 결제 닫기(12/17) · 재방송 링크 + 289만 원 마감(12/17 23:59) 안내 발송(12/17 — 12/11 [결정] 299만 원과 금액 다름, 확인 필요) · 앵콜 라이브 강의안 공방 프롬프트·도매꾹 소싱 캡처(12/17, 진행 중) · 집중반 납품 계획: 코치 지정·등록 담당·계정 권한(12/20, 목표 L3)</div><div class="m">12/17 01:43 노션 등록(출처 강의, 프로젝트·채팅 칸 비어 있음) · 같은 날 툴박스 완료 보고 7건(결제 페이지 공개·일반반/집중반 설명·카페24 결제 주소·무료 체험 단추 2개·앵콜 deck-4 130장·deck-5 40장) · 결제 수 기록 없음 · 결제는 개인 명의(12/7 [결정]) — 필터 2 위반</div></li>
    <li data-n="https://app.notion.com/p/43a0cf8fea04812eb369f4d54924ff99"><div class="t">12/18 등록 P0 5건 — 도매 소싱 프로그램 완성 토요일(12/19)까지(진행 중) · 정복녀 강사님 리허설 준비+강의안 수정, 리허설 12/19(12/18, 진행 중) · 6주 과정 1주차 강의안 신정현 강사님께 제공, 1회차 12/19(토) 14시(12/18, 진행 중) · 월 500만 원 사무실 자리 상품(3명 한정) 공방 페이지 → 12월 안 오픈(12/21, 진행 중, 목표 L2 반복매출) · 수강생 법적 대응 지원: 의견서 루크 검토 후 대표님께 전달, 수요일(12/23)까지 약속(진행 중)</div><div class="m">12/18 20:02 노션 일괄 등록 13건(채팅·프로젝트 칸 비어 있음 — 사업 외 개인 5건은 제외, 키티티 웨딩 제휴는 P1 구간) + 12/18 20:59 채팅 등록 1건(프로젝트 '수강생 법적 대응 지원' — 수강생 이름·사건 내용은 적지 않음) · 같은 날 툴박스 완료 5건(6주 결제 페이지 다시보기 2편 · 2차 앵콜 다시보기·3편 주제 · 공방 소명자료 ⑧ 위수탁 위반 소명서 예시문 · 개별 소명서 · 공방 /desk 1월 사무실 동행 3자리 상품 페이지+관리 화면) · 사무실 자리 상품은 필터 4(반복매출) 통과, 3명 차면 월 1,500만 — 결제가 법인으로 들어오는지(필터 2) 기록 없음 · 12/18 자정 6주 과정 결제 마감 결과(결제 수·입금) 기록 없음 (12/18 등록)</div></li>
    <li data-n="https://app.notion.com/p/43c0cf8fea048145b2adc79be24caa52"><div class="t">12/20 등록 P0 5건(사업) — 이○○ 대표님 원크루 잔금 입금 확인(12/23) · 연말특별반 정산 확정: 부가세 포함 여부·실제 수수료·소개 수수료 10% 대상자·정산 방식(12/27) · 원크루 능력치 박태경 대표 초안 검토·승인, 공개 전(12/27) · 미라클 모닝 10일(1/4 시작) 시작 시각·이름 확정하고 모집 공지(12/27, 목표 L2) · 맥북 프로 16 법인 명의 구매(12/27 — 부가세 환급은 세무사 확인)</div><div class="m">12/20 23:05~12/21 04:52 노션 등록(채팅 칸은 능력치 'onecrew-site / main'·맥북 '맥북 프로 구매 상담'만, 나머지 비어 있음 · 출처 컨설팅·강의·콘텐츠·사업) · 같은 날 [결정] 4건(2027 연간 계획 확정·최소 목표·1번 초안 저장·능력치 별 표시)은 최근 [결정]에 · 사업 외 개인 P0 1건(다낭 eSIM) 제외 · 12/20 06:41 실행이 없어 이틀치 (12/20 등록)</div></li>
    <li data-n="https://app.notion.com/p/43d0cf8fea0481e595cffad349e33311"><span class="tag cash">현금</span><div class="t">키티티 토탈샵 그랜드 오픈 현수막 12/21 등록 P0 2건 — 인쇄 전 확정: 크기·설치 높이·QR 링크·인스타 계정·인쇄용 PDF(12/27) · '전 시술 30%' 문구 유지 여부·조건을 지영 원장과 결정(12/27, 목표 월 3000~5000만 구조)</div><div class="m">12/21 14:59 채팅 '그랜드 오픈 현수막 디자인 검토' 노션 등록(프로젝트 '키티티 토탈샵', 출처 사업, 목표 유입·리스트 확보 / 월 3000~5000만 구조) · 같은 채팅 [결정] 시안 2 레이아웃 유지·포인트 색만 변경(완료 — 최근 [결정]) · 현수막은 2~3층 외벽이라 QR 빼고 네이버 검색어 크게, QR 추적 링크는 1층 입간판·스티커·전단으로 · 30% 유지 시 기간·제외 시술·중복 불가 조건 표기, 회원권 혜택이 30%보다 커야 함 · 필터 1·5: 유입(리스트 확보) 단계, 토탈샵 오픈 줄기 (12/21 등록)</div></li>
    <li data-n="https://app.notion.com/p/43e0cf8fea0481198ce7c50ac121de4b"><span class="tag cash">현금</span><div class="t">12/22 등록 P0 사업 7건 — 가을님 대본 쓰기 12/28 라이브·1/3 런칭용(12/22, 진행 중) · 크루원 2회차 준비 글 검토·같이 볼지 정하기(12/23, 목표 월 3000~5000만) · 원크루 사이트 법인 명의 결제 수단: 연내 법인 계좌 입금, PG 1월(12/24, 목표 L0) · 가을 대표님 런칭 정산 배분율 8%인지 18%인지 확인(12/27) · 세무사에게 1/25 부가세 납부 예상액(12/27, 목표 L0) · 현수막 하단 영문 문구(12/27, 진행 중) · 연내 VOD 1개·전자책 1개 원크루 사이트 판매 시작(12/27, 목표 L2)</div><div class="m">12/22 07:35~14:24 노션 등록(채팅 '1,000억 자산가 달성 (12/22)'·'현수막 하단 영문 문구'·'onecrew-site / main', 프로젝트 강사 런칭·원크루 교육관·키티티 토탈샵·원크루 운영 사이트) · 같은 날 [결정] 2건(원크루 사이트 결제 전부 법인 매출 · 채널 분리)은 최근 [결정]에 · 사업 외 개인 3건(개인 자금 정리 2·[결정] 1)·[보류] 2건(맥북 교체·교육 자료 이사) 제외 · 완료 3(툴박스 2·원크루 살펴볼 이야기 1) (12/22 등록)</div></li>
    <li data-n="https://app.notion.com/p/43e0cf8fea0481fb8639c5ec1cba8be7"><div class="t">연말특별반 1:1 상담(플라우드 12/21, 16건) 상담자 후속 P0 7건 — 12/22 설치 지원 2건 결과 확인(12/22) · 서○○ 대표님 사무실 방문 세팅 13:00(12/23) · 안내 자료 4종: 52주 상품 등록 절차·역마진 기준, '오늘의 찜' 사용법, KC·판매제한·건강기능식품 체크리스트, 꼬리물기 실습(12/26) · 집중반 주간 소싱 12/26 개시·첫 주 100개 등록 지원(12/26, 목표 L3) · 자동소싱 네이버 접속 차단 완화 수정(12/27) · 특강 무료 강의 링크 단체방 공유(12/27) · 12/28 11:30 코칭 재조정 + 원크루 상담 오신청 취소(12/27)</div><div class="m">플라우드 12/21 13:00~23:00 KST 연말특별반 1:1 상담 16건(상담자=루크) → 12/23 실행이 노션 등록 9건(채팅 '10억 대시보드 매일 갱신 (2026-12-23)', 프로젝트 '연말특별반 1:1 코칭', 기한 추정 포함) · 수강생 몫(설치·스토어 개설·등록 연습)은 넣지 않음 · 상담 중 언급 '집중반 약 10명 + 일반 약 19명'은 확인 필요 (12/23 등록)</div></li>
    <li data-n="https://app.notion.com/p/43f0cf8fea048109b041e175a955e8a8"><div class="t">12/23 등록 P0 사업 2건(원크루 채팅) — 12/28(월) 11시 보문 만남 자리·주차할 곳 크루원께 보내기(12/27) · 12/23 통화에서 루크가 하겠다고 한 세 가지: 스탭 활동 비용 정리해 알리기·반품 회수 접수 2건 확인·이번 강사님 라이브 보여 드리기(12/27)</div><div class="m">12/23 15:02 노션 등록(프로젝트 '원크루 운영 사이트', 채팅 'onecrew-site / main (2026-12-24)', 출처 컨설팅, 목표 없음) · 같은 채팅 완료 2: 원크루 준비 글 링크 로그인 처리 · 크루 자료실 12/23 교육자료 두 편(2회차 컨설팅·13회차 정리) · 툴박스 완료 2: 공방 공지 올리기 관리자 화면 · 12/22 통화 9건 플라우드 제목 정리 (12/23 등록)</div></li>
    <li data-n="https://app.notion.com/p/43f0cf8fea0481deaef4da5380ad98be"><div class="t">플라우드 12/22~12/23 녹음 13건 → 상담자·컨설턴트 후속 P0 4건 — 이○○ 대표님 12/28 만남 전 공식몰 vs 쿠팡 위너 가격 비교 프로그램 틀·프롬프트 준비(12/27) · 12/23 입고 수량 대조·시트 회신·미출고 건 물류 확인(12/23) · 연말특별반 12/22 상담 기술 지원 3건: 원격 점검·설치 3종·프로그램 다운로드(12/27) · '오늘의 할인' 갱신 주기·메뉴·실제 순마진 정리 공유+특강 기획(12/27, 목표 L3)</div><div class="m">플라우드 12/23 이○○ 대표님 2회차 컨설팅(155분)·12/22 연말특별반 1:1 상담 9건 → 12/24 실행 노션 등록(프로젝트 '이○○ 대표님 코칭'·'연말특별반 1:1 코칭', 노션에만 실명) · 수강생 몫·개인 사정·목표 금액은 싣지 않음 (12/24 등록)</div></li>
    <li data-n="https://app.notion.com/p/4400cf8fea0481b8bd21e68b0d2fff7a"><div class="t">연말특별반 정산 12/24 등록 P0 4건(채팅 '1,000억 자산가 달성') — 정산 시트 확인 2건: 환불 대납분 합산 여부·31번째 결제 금액(12/27) · 메이븐님께 정산 차액 받기(12/27 — 12/27 주간 정리가 '받을 돈 합계' 항목과 중복으로 보류 처리) · 메이븐님께 받을 돈 합계 정산 요청: 차액+3기 남은 돈+4기 환불 대납 60%(12/27) · 뷰셀님께 카페24 수수료율·정산 주기·실제 정산 내역 받기 — 시트 4%는 추정값(12/27)</div><div class="m">12/24 16:08~17:20 노션 등록(프로젝트 '뷰셀 × 멘토루크 6주 과정', 출처 강의, 목표 L1, 담당 루크) · 같은 채팅 [실적] 2026-12 연말특별반 31건(12/20 27건 → 12/25 31건, 시트 기준 — 완료)·[결정] 인베이더 미정산금은 받았을 때만 나눔(최근 [결정]) · 금액은 노션에만 · 사업 외 개인 2건(정산금 운용 3안·12/24 개인 일정) 제외 · 필터 2: 결제는 개인 명의(12/7 [결정]) → 정산금이 법인 밖, 12/20 등록 '정산 확정'(d783d253df06 12/27)과 같은 줄기 — 중복 정리 확인 필요 (12/24 등록)</div></li>
    <li data-n="https://app.notion.com/p/4410cf8fea048153bda0f8100a0ca335"><div class="t">통장 잔액 중 이미 주인이 있는 돈 적기(부가세 1/25·파트너 정산 몫·사업 이체 예정액) → 자유로운 현금 크기 확정, 고금리 대출 상환 여부 결정(12/31 P0, 목표 L5~L7)</div><div class="m">12/25 13:01 채팅 '원크루 재정관리 기획' 노션 등록(프로젝트 '현금흐름 보드', 출처 기타) · 같은 채팅의 개인 재정 항목 10건(카드 출금 정체·단비페이·주거래 통장·월 파일 3개·신세계 VIP 등)은 목표 '사업 외 개인'이라 제외, [결정] 2건(월세·차량 할부)도 개인이라 제외 · 사업과 닿는 부분만: 부가세·파트너 정산 몫을 먼저 빼야 자유 현금이 나옴 → 12/27 P0 '정산금 운용 3안'(개인, 제외)의 선행 · 중도상환 수수료·조기상환 조건은 확인 지점, 금액·금리는 노션에만 · 필터: 순자산에 직접(이자 지출 제거) — 다만 L5 100억까지는 거리가 멀어 '잃지 않는 선' 항목 (12/26 등록)</div></li>
__NEW_P0__
  </ul>
</div>

<h2>P1 · 이달 <small>~1/31</small></h2>
<div class="card gold">
  <ul class="list tasks">
    <li><div class="t">300만 툴킷 프로그램 구성안 확정 (툴킷 3개 + 8주 + 파일 구독)</div></li>
    <li><div class="t">AI 스튜디오 — 포트폴리오·가격표 랜딩 + 시연 쇼츠 3개 + 지인 10명 영업</div></li>
    <li><div class="t">툴박스 공개용 문구·주소 채우기 (루크가 줄 것 6가지: 채널 주소·문의 주소·컨설팅 설명·상세 검토·연간가·사진)</div></li>
    <li><div class="t">키티티 — 자문 계약서 · 교육상품 가격 확정 · 상담 사이트 원장님 확인 · 미용 단톡방 200명</div></li>
    <li><div class="t">지영 — 인스타 캘린더(10/1) · 대시보드(10/7) · 10/8 미팅 · 조달 마일스톤(10/15)</div></li>
    <li><div class="t">메이크업헬퍼 — 계약 원안대로 체결(9/30 녹음) → 당근 광고 테스트 3만~10만 → 부진하면 토스로 이동</div><div class="m">10/1 당근 등록·광고 시작 · 중간 결과 리뷰 미팅 · 10/20 2주 판정 · 기준: 광고비 대비 수익 본전 이상</div></li>
    <li><div class="t">리나님 시간 기록 시트 2주 시범 → 크롬 확장 설계</div></li>
    <li><div class="t">영상공장 API 키 5개 + 목소리 녹음 → 첫 실제 영상</div></li>
    <li><div class="t">인스타 크리에이터 계정 전환 + 마케팅 업체 채널 인계 (유튜브 편집자 권한·틱톡 신규 계정)</div></li>
    <li><div class="t">디노 AI 영상(힉스필드) 학습 기록 → 무료 전자책 → 유료 전자책 파이프라인</div></li>
    <li data-n="https://app.notion.com/p/4360cf8fea048103a6aacf39b4b44998"><div class="t">김○○ 대표님 12/14 상담 후속 — 2% 마진·10원 단위 가격 계산 사례 설명 · 역마진 시 클레임·판매 지속·주문 처리 기준 안내 · 다음 상담에서 프로그램 미해결 질문·주간 점검 기록 확인(12/21 P1, 추정)</div><div class="m">플라우드 12/14 21:33 '역마진 프로세스 및 수익모델' 60분 상담 담당자 Action Item → 노션 새 항목(프로젝트 '김○○ 대표님 코칭', 목표 L1, 출처 컨설팅) · 대표님 몫(역마진 내역 정리·주간 점검 기록·상품 100개 등록·가격 관리 프로그램 실행 확인)은 다음 상담에서 확인 · 수강생 매출·역마진 금액은 싣지 않음 (12/15 등록)</div></li>
    <li data-n="https://app.notion.com/p/4380cf8fea0481f09e19ff0d8bcc6727"><div class="t">[결정 필요] 수강생용 자동 컨설팅 사이트 — 지을지, 3단계 MVP 경로 결정(12/31 P1) — ① 박태경 대표 혼자 로컬 자동화(1~2주) → ② 원크루 5~10명 파일럿(브라우저 전용, 서버에 키 없음) → ③ SaaS는 네이버 파트너 승인·보안 감사·ISMS 뒤</div><div class="m">12/16 채팅 '원크루 / 자동 컨설팅 타당성' 노션 등록(프로젝트 '자동 컨설팅 SaaS', 목표 운영 효율) · 기술 OK · 보안 리스크 중대(수천 명 × Secret) · 비즈니스 역설(자동화 = 가치 1/100) · 선행 질문: 원크루 위에 상위 상품이 있는가 · 필터 5: 새 불씨 — 엔진 3개 제한, 넣으려면 뺄 것 하나 (12/16 등록)</div></li>
    <li data-n="https://app.notion.com/p/4380cf8fea0481328b64fdcb6f874c12"><div class="t">이○○ 대표님 코칭 1회차(12/16) 후속 — 지침·자료 정리해 전달(자료실) · 강의 자료 정리 전달 · 2회차 일정 조율 · 다음 상담에서 월별 매출·비용 정리본·채널별 정산 흐름 확인(12/19 P1, 추정)</div><div class="m">플라우드 12/16 11:03 '사업 상담: 온라인 판매 수익·운영 위험·사업 방향'(133분, 상담자=루크) 후속 조치 중 상담자 몫 → 노션 새 항목(프로젝트 '이○○ 대표님 코칭', 출처 컨설팅, 목표 L0) · 대표님 몫·개인 사정·수치는 싣지 않음 (12/17 등록)</div></li>
    <li data-n="https://app.notion.com/p/43a0cf8fea048113b1e6d880c8809726"><div class="t">12/18 등록 P1 2건 — 알바 뽑기(상품 등록·검증 보조) 여부 결정(12/27, 목표 L3 루크 없이 운영) · 키티티 웨딩업체 제휴 계획(12/24 — 12/31 웨딩 플래너·스드메 제휴처 첫 연결 항목과 같은 줄기, 노션 목표 '사업 외 개인'으로 적혀 있어 확인 필요)</div><div class="m">12/18 20:02 일괄 등록 · 알바 여부는 필터 3(루크가 빠져도 돌아가는가) 직결 — 등록·검증을 넘기면 루크 시간 확보, 비용은 노션에 없음 (12/18 등록)</div></li>
    <li data-n="https://app.notion.com/p/43a0cf8fea0481599e6df9db35bac3a5"><div class="t">2027년 1월 오프라인 무료 특강 진행 여부·일정 확정 → 초보 수강생에게 안내(12/31 P1, 추정)</div><div class="m">플라우드 12/18 13:10 신규 상담(9분, 김○○ 대표님 — 12/14 상담 수강생과 다른 분으로 보임, 상담자=루크) Action Item 3건 중 1건 → 노션 새 항목(프로젝트 '상담', 출처 컨설팅, 목표 유입·리스트 확보) · 나머지 2건은 새로 만들지 않음: 소명 자료 전달 → 12/18 툴박스 완료 2건(위수탁 위반 소명서 예시문·개별 소명서)으로 처리된 것으로 보임 · 12/17 특강 재방 안내 → 재방송 안내 항목(12/17 등록)에 포함 · 수강생 판매 수량·수익은 적지 않음 (12/19 등록)</div></li>
    <li data-n="https://app.notion.com/p/43c0cf8fea04816a84e7e6a0e0f668dd"><div class="t">12/20 등록 P1 5건 — [결정 필요] 2027년 전략 축: 루크는 상품 설계·라이브 판매, 납품은 강사·스탭·프로그램으로 넘기는 구조 검토(12/31, 노션 [결정] 시작 전) · 2027 계획 1번 초안 '정할 것 5가지' 답하기(12/31) · 컨설팅권 1시간·2시간 제공 내용·가격 확정 후 공방에 올리기(12/31) · 영상 담당 직원 1명 채용 — 업무 범위·급여 정하고 공고(1/10, 목표 L3) · [결정] 주간 매출왕 상금 주 50만 원·1등 1명·전체 수강생·1월 4주 시험(12/31, 진행 중)</div><div class="m">12/20 23:05~12/21 04:59 노션 등록(프로젝트·채팅 칸 비어 있음, 출처 사업·컨설팅·강의) · 전략 축 [결정]은 상태가 시작 전이라 일정엔 넣지 않고 허브 [결정 필요]에 올림 · 주간 매출왕 행사 페이지는 12/21 05:19 툴박스 완료 보고 있음 (12/20 등록)</div></li>
    <li data-n="https://app.notion.com/p/43d0cf8fea0481d3b181e9bfcd9b0516"><div class="t">설화수 자음생크림 원가·비용 구조 교육자료 강의에 반영(12/31 P1 진행 중)</div><div class="m">12/21 12:25 채팅 '설화수 크림 원가 구조 교육자료' 노션 등록(프로젝트 '화장품 원가 구조 교육자료', 출처 강의, 목표 유입·리스트 확보) · 웹페이지 초안 완성(공시 비율·수수료 조사 기반) · 다음: 강의 슬라이드/대본에 넣고 '추정치' 표기 확인 · 기대: 수강생이 브랜드 화장품 최저가 위탁판매의 한계와 자체상품 비용 구조를 이해 (12/21 등록)</div></li>
    <li data-n="https://app.notion.com/p/43e0cf8fea048106a45dc16ddea78bc4"><div class="t">크몽 기사송출 업체 3곳 중 선택·구매(12/31 P1) — 구매 전 매체 목록·네이버 뉴스 검색 노출·미게재 시 재송출/환불·업종별 가격 확인 → 작은 언론사 기사 1건 게재·링크 확보</div><div class="m">12/22 18:52 채팅 '크몽 뉴스 기사 발행 업체 추천' 노션 등록(프로젝트 '언론 기사 송출', 출처 콘텐츠, 목표 유입·리스트 확보) · 업체명은 노션에만 · 필터 1: 기사 링크 = 신뢰 자산(IP), 금액은 노션에 없음 (12/22 등록)</div></li>
    <li data-n="https://app.notion.com/p/43e0cf8fea04817c8faadffb337a6f3e"><div class="t">연말특별반 1:1 상담 후속 P1 2건 — 코칭 일정 조정 4건: 1월 코칭 시작 기록·주말 대면 코칭 확정·다음 상담 2(12/31) · 교육 개선 4건: 수수료·배송비 반영 손익 기준 · 리셀↔도매 과정 연결 순서 · 코칭 지원 범위 안내문 · 하루 2시간 운영 시간 배분안+사입/위탁·창고/직접포장 기준(12/31, 목표 L3)</div><div class="m">플라우드 12/21 상담 Action Item → 12/23 실행 노션 등록(프로젝트 '연말특별반 1:1 코칭', 기한 추정) · 교육 개선은 필터 3: 같은 질문이 자료로 해결되면 1:1 코칭 시간이 줄어듦 (12/23 등록)</div></li>
    <li data-n="https://app.notion.com/p/43f0cf8fea0481048555c49c0d980396"><div class="t">플라우드 12/22~12/23 후속 P1 4건 — 원크루 시스템 안건 5건: 내부 몰·찜 해제·KC 인증 자동 확인·판매 제한 브랜드 제외·키워드 성과 데이터 소싱 제외(12/31, 툴박스) · 교육 운영 규칙: 코칭 요청 형평성·긴급 문의 1시간 기준·판매량 추적·오프라인 교육·커리큘럼, 박태경 대표님 런칭 2월 말~3월 잠정(12/31, 목표 L3) · 연말특별반 12/22 상담 후속 연락·코칭 일정 5건(12/31) · 1월 우선순위 3건: 키티티 지원사업·KDT 수익 구조(확인 필요)·헤어 채용 조건(1/15)</div><div class="m">플라우드 12/23 박태경 대표님 13회차 통화(114분)·12/22 상담 9건·12/22 업무 회의(2분) → 12/24 실행 노션 등록(프로젝트 '루크 툴박스'·'박태경 대표 1인 유통 컨설팅'·'연말특별반 1:1 코칭'·'키티티 토탈샵') · 기한 전부 추정 · 필터 3: 시스템 안건·운영 규칙은 루크 통화를 줄이는 쪽 (12/24 등록)</div></li>
    <li data-n="https://app.notion.com/p/4400cf8fea0481788540c288adb710b4"><div class="t">연말특별반·인베이더 정산 12/24 등록 P1 2건 — 소개 수수료(RS 10%) 13명 지급: 세무사 원천징수 확인 후, 1/1 결제 예정 1명분은 입금 뒤(12/31) · 인베이더에 4기 환불 대납 사실 글로 남기고 정산에 더해 달라 요청, 이체 내역 첨부 — 받으면 메이븐 6 : 루크 4(12/31)</div><div class="m">12/24 16:17·18:01 노션 등록(프로젝트 '뷰셀 × 멘토루크 6주 과정'·'인베이더 정산', 출처 강의, 목표 L1) · 금액은 노션에만 · 12/24 [결정] 인베이더 미정산금은 실제로 받았을 때만 나눔 — 못 받으면 루크도 받지 않음(미수금 위험 공동 부담) (12/24 등록)</div></li>
    <li data-n="https://app.notion.com/p/4410cf8fea0481d39fdee418ad3d21e4"><div class="t">12/25 등록 P1 사업 4건 — 지출 분석기를 원크루 사이트에 연결(12/31, 진행 중 · 로그인한 루크만 보이는 메뉴, 브라우저 안 계산) · 자산관리 교육자료: 뱅크샐러드 가입~엑셀 받기 폰 화면 기록 → 원크루 사이트 안내 페이지 조립(12/31, 진행 중) · 스마트스토어 정산 통장이 법인인지 개인인지 확인 — 세무사(12/31, 목표 L0) · 6기 강의안 넘기기 전 사용 범위 글로 남기기(12/31, 목표 L1)</div><div class="m">12/25 채팅 '원크루 재정관리 기획'(프로젝트 '원크루 사이트'·'법인 수익 집중', 출처 개발·사업·콘텐츠)과 '1,000억 자산가 달성'(프로젝트 '강사 런칭', 출처 강의) 노션 등록 · 완료 2건 같이 생김: 지출 분석기 1차(브라우저 안에서만 계산, 공개 저장소 가능) · 6기 강의안 템플릿 링크 46개(4주·1,815장) 프로젝트 문서 저장 · 교육자료 영상에 본인 확인·잔액 화면 포함 → 가림 후 사용, 원본 외부 공유 금지 · 필터 2: 스토어 정산이 개인 통장이면 12월 급증분도 법인 숫자 밖 · 필터 3: 교육자료·분석기는 크루원이 스스로 쓰는 쪽 (12/26 등록)</div></li>
__NEW_P1__
  </ul>
</div>

<h2>P2 · 다음 달 말</h2>
<div class="card">
  <ul class="list tasks">
    <li><div class="t">사진 기반 입고/검수 자동화 (설계 10/8 → 프로토타입 10/15)</div></li>
    <li><div class="t">물류 권한 재설계·감사 로그 · 선반·라벨링 · CS 스크립트</div></li>
    <li><div class="t">전화 상담 AI — 100건 통화 녹음 분석 (내 목소리 엔진 연계)</div></li>
    <li data-n="https://app.notion.com/p/43b0cf8fea0481f9b478e10bb4139d57"><div class="t">Claude Code 서브에이전트 3개(리서처·크리에이터·비평가) 시범 구축 후 2주 검증(1/31 P2) — 12개 전부가 아니라 3개만, 새 핵심 엔진으로 올리지 않음, 트레이딩 자동매매는 제외(파산 리스크)</div><div class="m">12/19 10:13 채팅 '울트론 에이전트 질문' 노션 등록(프로젝트 '운영 자동화', 목표 L3 루크 없이 운영, 출처 개발) · 기대: 콘텐츠 기획·초안 작업에서 루크 시간 주당 몇 시간 절감 여부 (12/19 등록)</div></li>
    <li data-n="https://app.notion.com/p/43f0cf8fea0481b590d3eab1779046dd"><div class="t">서울 사무실·오프라인 교육 공간 구상 정리(1/31 P2, 추정) — 메인 사무실+소규모 강의실·학습·상담 공간·상주 스태프 1명 운영안, 시기 기준 확정(2027 하반기 vs 연말 언급) · 물류는 기존 공간 유지·확장+아르바이트 채용 · 물류 공간 앞 주차장 소방 규정 확인</div><div class="m">플라우드 12/22 23:35 회의(11분, 매장 운영 파트너·루크로 추정) → 12/24 실행 노션 등록(프로젝트 '서울 사무실·교육 공간', 목표 L3) · 파트너 매장 확장 자금 건은 법인 밖이라 넣지 않음(금액 안 적음) · 임대·인력 비용 대비 반복매출 기여 추정 없음 — 필터 1·2 미확인 (12/24 등록)</div></li>
__NEW_P2__
  </ul>
</div>

<h2>P3 · 보류</h2>
<div class="card">
  <ul class="list">
    <li><span class="tag p3">보류</span><div class="t">새 사이트·앱 개발, 새 강의 시리즈, 셀러 OS — 10월 정산 확인 전까지</div></li>
    <li><span class="tag p3">보류</span><div class="t">개발자 채용 — 구독자 수 기준으로 판단, 우선 PWA</div></li>
    <li><span class="tag p3">보류</span><div class="t">사업가·자기계발용 핸드폰 앱(동기부여) — 6개월 후 단독 구독 검토</div></li>
    <li><span class="tag p3">보류</span><div class="t">깃허브 저장소 전부 Private 전환 (Pages 유지하려면 Pro 필요)</div></li>
    <li data-n="https://app.notion.com/p/3ec0cf8fea048104bdd0da8356e9bc11"><div class="t">[공개 직전] 헤메네일 — 도메인 hemenail.kr 선점 · 상표 35류 출원 · 기술 작업 7가지(가격제보·리뷰 이식, 검색노출, 약관 등)</div><div class="m">공개 직전에 할 일 · 기한 없음 (10/1 등록 3건)</div></li>
    <li data-n="https://app.notion.com/p/3ee0cf8fea0481ef8c22d7f5a93de94e"><div class="t">[공개 직전] 헤메네일 업종별 정보 페이지 테마 (헤어·메이크업·네일 별도 톤)</div><div class="m">공개 직전에 할 일 · 기한 없음 (10/3 등록)</div></li>
    <li data-n="https://app.notion.com/p/3ef0cf8fea0481bfaf94d3c15ebbf9b9"><div class="t">[공개 직전] 헤메네일 — 개인정보 보호책임자 이름·이메일 정하기 · 도메인 연결 뒤 검색 등록(구글 서치콘솔·네이버 서치어드바이저) · 카카오 링크 도메인 등록 후 '카카오톡으로 보내기' 버튼 켜기</div><div class="m">공개 직전에 할 일 · 기한 없음 (10/5 등록 3건)</div></li>
    <li data-n="https://app.notion.com/p/3f10cf8fea0481d09753d0013e1c7bd7"><span class="tag cash">현금</span><div class="t">[보류] 뿌요 파일럿 강사 기용 — 앞(강사)과 뒤(상담·운영) 자리 분리</div><div class="m">기한 없음 · <a href="../pilot/">파일럿 강사 결정</a> (10/7 등록)</div></li>
    <li data-n="https://app.notion.com/p/3f40cf8fea0481b48dedebc3ae86c46d"><div class="t">2028년 3월 중임등기 — 루크·감사 임기 만료</div><div class="m">기한 없음 · 등기부 기준 2025-03-16 중임이라 2028년 3월 전후 만료, 놓치면 과태료(500만원 이하) · 캘린더에 넣어 둘 것 (10/9 등록)</div></li>
    <li data-n="https://app.notion.com/p/40d0cf8fea0481e69828e262820d9434"><div class="t">[보류] 가을 대표님 최소 보장 강사료 도입(기수당 300~500만, 재원은 회사 50%) · [보류] 루크 8% 재원을 회사 50%에서 충당 — 기한 없음</div><div class="m">11/3 채팅 '가을 대표님 계약서 검토'(11/3 등록) · 루크가 대신 운영하는 구조라 현재는 불필요, 1기 실적이 20~30명에서 멈추면 다시 · 8%는 '1층 계약서 보호 문구' 항목으로 흡수</div></li>
    <li data-n="https://app.notion.com/p/4110cf8fea0481d3a6e1cdc7b3fc282c"><div class="t">youtube-agent-skill 설치 후 /yt-comment·/yt-shorts·/yt-chapters 내 채널에 테스트 — 먼저 내 영상 3편 자막으로 voice.md 생성 (P3, 기한 없음)</div><div class="m">11/7 낮 채팅에서 노션 등록(11/7 등록) · 댓글 답장·쇼츠 구간 추출 시간 절감 여부 확인</div></li>    <li data-n="https://app.notion.com/p/41a0cf8fea04811e9a53c797d070332c"><div class="t">[보류] 민트님께 정산 지연 사실 공유(11/17) — 루크 판단 '굳이 안 해도 됨', 메이븐 돈이 들어오면 할 이유 없음 · 대신 민트 지급일(20일 vs 21일) 정확히 확인</div><div class="m">11/16 채팅 '현금 5일 작전' → 노션 P3 (11/16 등록)</div></li>
    <li data-n="https://app.notion.com/p/4210cf8fea0481eb9c2ce12b36a7cf0f"><div class="t">[보류] 구글(유튜브) 광고 집행 — 이의신청 결과까지 본인·팀원·업체 계정 모두 중단(기한 없음)</div><div class="m">11/23 채팅 '구글 애즈 계정 정지' · 재개 조건: 옛 계정+현 계정 이의신청 승인, 그 전 유입은 메타·네이버·카카오·자체 커뮤니티 (11/23 등록)</div></li>
    <li data-n="https://app.notion.com/p/4210cf8fea0481dea6a3d9532f0c319d"><div class="t">[보류] 상표 청년 감면 확인(기한 없음) — 11/24 루크 결정: 가이드북에서 감면 내용 제외</div><div class="m">11/24 채팅 '상표 가이드북 큰틀 분석' 등록(프로젝트 '키티티 상표 출원') (11/24 등록)</div></li>
    <li data-n="https://app.notion.com/p/42d0cf8fea048166b29ad029b2636fb8"><div class="t">[보류] 2027 구상 2건 — 하반기 가을 대표님과 중국 관련 부업 강의(상반기 강의 안정화 전제 · 주제 후보: 중국 본토 대상 한국 상품 판매 / 알리바바 위탁 타오바오 판매 · 홍보 채널 후보 샤오홍슈) · 미용 분야 진출: 재료 유통 + 마케팅·컨설팅(시작 전 확인: 유통사 품목·단가·물량·결제 조건, 재고 안 떠안는 발주 방식, 품목별 등록 요건)</div><div class="m">12/5 채팅 '2027 구상' 노션 등록(P3, 기한 없음 — 루크: 내년 계획으로 반영, 목표 L1·L2) (12/5 등록)</div></li>
    <li data-n="https://app.notion.com/p/42f0cf8fea0481568b25cc19d7e0222c"><div class="t">2027 사회적기업 창업지원사업 지원 여부 결정(P3, 기한 없음) — 패스 vs 시니어 셀러 자회사 · 2027 공고 미발표(2026 기준 3월 말 추정) · 힐링디어스(2022-03-16 설립)는 3/16 이후 공고 시 초기창업형 불가 · 인증 시 이윤 2/3 재투자·청산 시 잔여재산 2/3 기부 → 엑시트 법인 정관에 넣지 말 것 · 1월 통합공고에서 초창패 사회연대경제 트랙 중복 규정 확인</div><div class="m">12/7 채팅 '2027 사회적기업 창업지원사업 자료' 노션 등록(목표 L1) · 한다면 엔진 하나 빼고 별도 법인·2인 팀 (12/7 등록)</div></li>
    <li data-n="https://app.notion.com/p/43c0cf8fea048139b6afd038710806a8"><div class="t">[보류] 원크루 능력치 — 나머지 크루원 초안 만들기(P3, 기한 없음) — 첫 초안(박태경 대표) 확인 전에는 시작하지 않음, 루크가 정한 차례 3번</div><div class="m">12/21 00:38 노션 등록(프로젝트 '원크루 운영 사이트', 채팅 'onecrew-site / main (2026-12-21)', 목표 운영 효율) (12/20 등록)</div></li>
__NEW_P3__
  </ul>
</div>

<h2>최근 [결정] <small>노션 완료 항목 중 최신 6개</small></h2>
<div class="card accent">
  <ul class="list">
    <li><span class="tag done">결정</span><div class="t">박○○ 대표님(원크루 가입 희망, 12/26 첫 만남 114분): 원크루 결제는 1월, 필명·브랜드명으로 활동, 기업 내부 점검(조사) 상품 포함 — 전략 방향 확정, 이후는 빈틈 메우기(변호사 확인 2건 · 경력·수익 방식 엑셀 · 조건 글) · 같은 채팅 [결정 필요] 1월 현금 계획에서 이 결제 제외 (12/27)</div></li>
    <li><span class="tag done">결정</span><div class="t">네이버 검색은 naver_view 도구로 통일 + 길잡이 훅 — 크롬·WebFetch 대신 검색 탭 7개·결과 링크·카페 글 본문까지(쇼핑 탭·플레이스는 네이버가 계속 막음 → 통합검색 쇼핑 칸으로 대신) · 어느 채팅에서 네이버를 찾아도 막히지 않게 (12/25)</div></li>
    <li><span class="tag done">결정</span><div class="t">재정관리 도구는 루크 개인용으로만 구축 — 마이데이터·회원 저장 제외, 통장 내역 수집·지출 정리부터(인터넷뱅킹 ID·비번 저장 안 함, 엑셀 내려받기로 시작) · 크루 확장·변호사 확인은 [보류], 한 달 이상 쓴 뒤 재검토 (12/25)</div></li>
    <li><span class="tag done">결정</span><div class="t">인베이더 미정산금은 실제로 받았을 때만 나눔 — 못 받으면 루크도 받지 않음(메이븐님과 미수금 위험을 같이 짐) · 같은 채팅 [실적] 2026-12 연말특별반 31건 기록(12/20 27건 → 12/25 31건, 금액은 노션에만) (12/25)</div></li>
    <li><span class="tag done">결정</span><div class="t">원크루 사이트 결제는 전부 힐링디어스(주) 법인 매출로 — 교육 상품 매출이 법인 숫자로 쌓임(필터 2 통과 첫 강의 줄기) · 결제 수단은 12/24 P0(연내 법인 계좌 입금, PG 1월) (12/22)</div></li>
    <li><span class="tag done">결정</span><div class="t">채널 분리 — 공방은 자동화·프로그램, 원크루 사이트는 교육 자료·전자책·VOD·등급 · 도구 손님과 교육 손님이 섞이지 않고 마지막 단계가 크루원이 되는 구조 · 교육 자료 이사·등급제·다른 강사 VOD는 1월 [보류] (12/22)</div></li>
  </ul>
</div>
"""

# 최근 7일(12/26~) 안에 노션 액션보드에 새로 생긴 미완료 항목 — 우선순위 페이지 각 P 구간 끝에 붙는다.
# (할 일, 메모, 노션 url 또는 "", 현금 여부). 기존 줄에 이미 있는 항목은 넣지 않음.
_N = "https://app.notion.com/p/"
NEW_ITEMS = {
 "P0": [
  ("키티티 토탈샵 12/25 운영 회의 → 12/26 등록 P0 3건(채팅 '키티티 전략 설계·평가') — 현수막 시안 정리해 인테리어 업체에 전달(12/26) · 플레이스 매니저 권한 받고 예약 연동 방식 확인(12/26) · 지원 조건을 잔금 전에 글로 정하기(12/27, 목표 월 3000~5000만) + 스튜디오 난 제휴 미팅 준비(12/26 완료 — 미팅 진행, 후속 4건은 12/27 등록 줄) · 12/27 06:41 기준 현수막 시안·플레이스 권한 기한 지남, 시작 전", "12/25 14:37 플라우드 운영 회의(44분, 원장·이사=루크: 얼리 예약 프로모션·플레이스·사진작가/웨딩 제휴·제휴업체 발굴·채용·설 연휴·단체 대화방)를 12/26 00:57 채팅이 노션에 등록(프로젝트 '키티티 토탈샵', 출처 사업, 목표 유입·리스트 확보 / 운영 효율) · [결정] 오픈 전 제휴는 웨딩 관련 집중, 오픈 이벤트 핵심은 50% 회원권·선예약 · 지원 조건은 빌려주기 / 상한 있는 수익 나눔 / 계속 받는 몫 중 하나 — 12/12 고정 급여·5대5 요구와 겹치지 않게, 세무사 확인 지점 · 필터 2: 키티티 수익은 루크 법인 밖 — 지원 조건이 '계속 받는 몫'이어도 법인으로 들어오지 않으면 엑시트 가치 0 · 금액은 노션에 (12/26 등록)", _N+"4410cf8fea0481c9acb9cff3fba98614", True),
  ("박○○ 대표님(원크루 가입 희망) 12/26 첫 만남 → 12/26~12/27 등록 P0 3건(채팅 '1,000억 자산가 달성') — 사전 대화: 지식창업 큰 그림 PDF 전달, 먼저 내세울 분야 1개·첫 상품·목표 날짜(12/26, 진행 중) · 원크루 조건을 글로 정리: 금액·지급 방식·루크가 해 주기로 한 일의 범위(1/10) · [결정 필요] 원크루 결제를 1월 현금 계획에서 빼고 다시 짜기(1/3)", "12/26 14:04 첫 만남(플라우드 114분, 컨설턴트=루크 — 의료기관·기업 조사·부동산 경험을 자문 서비스로 구성, 희망 소득·시한 미정) → 12/26 13:56·12/27 05:07~05:13 노션 등록(프로젝트는 대표님 이름(공개 페이지는 익명), 출처 컨설팅, 목표 L1) · 같은 채팅 [결정] 결제는 1월·필명 활동·기업 점검 상품 포함 · 녹음에 금액·결제 이야기 없음 · 필터 3: 사무실 자리·미팅 동행·자료 조사는 루크 시간 — 범위를 글로 먼저 · 사업 외 개인 사정은 어디에도 안 적음 (12/27 등록)", _N+"4420cf8fea04816fbe22fea9f72a2d7c", False),
  ("스튜디오 난 단체 대화방 만들기(작가·대표 원장·운영이사)(12/28 P0) — 12/26 첫 미팅에서 운영이사가 개설하기로, 작가 번호는 미팅에서 받음, 다낭 출발(12/29) 전", "12/26 스튜디오 난 미팅(플라우드 54분, 목록 시각 18:24 — 시간대 확인 필요, 사진작가·원장·운영이사=루크) → 12/27 04:13 채팅 '키티티 전략 설계·평가' 노션 등록(프로젝트 '키티티 토탈샵', 출처 사업, 목표 유입·리스트 확보) · 미팅 [결정] 기간 제한 없는 장기 제휴, 1월은 가볍게 시작(ca46ff23c74f 완료 메모) · 제휴 상품 가격·할인은 녹음 기준 제안값이라 적지 않음 (12/27 등록)", _N+"4420cf8fea048167b1bcd774ab173c12", False),
  ("박○○ 대표님 전용 페이지 발행(12/28 P0) — 원크루 사이트 채팅에 정리 프롬프트를 붙여 넣어 발행, 12/26 만남 내용이 대표님 전용 페이지로 올라가 1월 작업의 기준이 됨", "12/27 07:35 노션 등록(채팅 '1,000억 자산가 달성 (12/27)', 프로젝트는 대표님 실명 — 공개 페이지엔 가림, 목표 L1, 출처 비어 있음) · 같은 대표님 줄기 P0 2건(사전 대화 PDF fea9f72a2d7c 12/26 진행 중 · 조건 글 정리 d40aa854bc82 1/10)과 묶어 보기 · 다낭 출발(12/29) 전 마지막 날 (12/27 등록)", _N+"4420cf8fea0481fd94d4ef9212c078fe", False),
  ("잔금 이체 — 은행 지점 방문해 이체 한도 해결(12/28 P0 진행 중)", "12/28 08:58 채팅 '잔금 이체 한도 문의' 노션 등록(프로젝트 '잔금 지급', 출처 기타, 목표 없음, 담당 루크) · 노션 메모에 어떤 건의 잔금인지 없음 — 같은 날 11:40 플라우드 임대차 회의에서 '정산 잔금 12/28 지급'을 합의해 같은 건으로 보임, 확인 필요 · 금액은 노션에만 · 필터 2: 키티티 잔금이면 루크 법인 밖 지출 (12/28 등록)", _N+"4430cf8fea0481a1a5fde9bc9358ccee", False),
 ],
 "P1": [
  ("키티티 웨딩 제휴 발품 — 웨딩홀·드레스·한복(종로) 후보 목록(1/4 P1) → 1/4~6 원장과 선정 → 1/7·1/14 미팅", "12/26 00:57 채팅 '키티티 전략 설계·평가' 노션 등록(12/25 운영 회의 반영, 프로젝트 '키티티 토탈샵', 목표 유입·리스트 확보) · [결정] 오픈 전 제휴는 웨딩 관련만, 헬스·연기 아카데미·승무원 학원은 오픈 이후 · 웨딩홀은 강북 한정 않고 강남 방향 중간 지점까지, 이동 거리 확인 · 업체 연락에 수강생 겸 아르바이트생 활용 안 — 테스트 통화 2~3건 녹음을 원장에게 확인받은 뒤, 미팅 성사 보상 기준 미정 · 12/18 등록 '웨딩업체 제휴 계획'(d880c8809726 12/24)과 같은 줄기 (12/26 등록)", _N+"4410cf8fea0481b386fad1390d5a2b31", False),
  ("플라우드 12/25 운영 회의 → 이사 몫 후속 P1 4건(12/26 등록, 기한 추정) — 채용 공고 지속 게시(기존 카페 구인 글, 헤어·네일 우선)·면접·제휴 연락 담당 정리(1/10, 목표 L3) · 회의 안건 번호별 추적표(12/31) · 단체 대화방 1/3 메이크업·운영진 방 개설, 파트별 방 6개·첫 만남·회식 조율(1/3) · 설 연휴 운영·직원별 휴무·파트별 인력 배치 + 정직원 5명 초과 시 유급휴가 기준 → 근로계약서 반영(1/15, 노무사 확인 지점)", "플라우드 12/25 14:37 '운영 회의: 오픈 준비·예약 프로모션·제휴·채용'(44분) 요약의 이사님·담당 미기재 Action Item 중 12/26 채팅이 등록하지 않은 것(프로젝트 '키티티 토탈샵', 출처 사업, 채팅 '10억 대시보드 매일 갱신 (2026-12-26)') · 원장 몫(파트별 가격·예약 세팅, 얼리 프로모션 등록, 특정 디자이너 후속 연락, 근로계약서 일정)은 넣지 않음 · 할인율·멤버십 가격·알바 보상액은 미정 · 필터 3: 채용·대화방·운영 규칙은 루크(운영이사) 시간이 매장에 묶이는 쪽 — 키티티는 루크 법인 밖(필터 2) (12/26 등록)", _N+"4410cf8fea048167bf29dd30a66d46e9", False),
  ("박○○ 대표님 후속 P1 3건(채팅 '1,000억 자산가 달성' 12/26·12/27 등록) — 시작 전 변호사 확인: 병원 분야 의료 광고 표현·부동산 투자 강의가 교육 범위인지(1/10) · 경력·수익 방식 엑셀 정리본 받기 + 병원 자문 1개 상품 범위·가격표 초안(1/10) · 기업 점검 상품 변호사 1회 확인: 조정 관여 범위·회수액 연동 성과금·'회계 감사' 명칭(1/31)", "12/26 13:56·12/27 05:13·05:28 노션 등록(프로젝트는 대표님 이름(익명), 출처 컨설팅, 목표 L1) · 플라우드 12/26 후속 조치 중 컨설턴트 몫은 이 3건+P0 3건으로 전부 등록돼 있음(새로 만든 것 없음) · 규정 위반에 루크 이름이 같이 걸리는 일을 막는 게 목적 (12/27 등록)", _N+"4420cf8fea0481249014f077f86df117", False),
  ("스튜디오 난 제휴 12/26 첫 미팅 → 12/27 등록 P1 3건 + 플라우드 후속 1건 — 키티티 홈페이지 '협력사-스튜디오 난' 페이지(12/31, 진행 중 — 홈페이지 채팅에 프롬프트·파일 넘겨 /partners/studio-naan/ 배포, 메뉴 비노출·검색 차단) · 제휴 혜택·예약 확인 방법 정하기(1/6, 1/7 식사 전) · 웨딩 샘플 촬영 일정(1/10 — 커플 두 팀, 1월 우선·안 되면 2월, 작가 1/9·1/16 불가) · 웨딩홀 방문(1/7·1/14) 전 제휴 제안 자료: 사진·헤어·메이크업·드레스·한복·영상 연계 범위 협의 → 제안 자료(1/6, 이 실행이 등록)", "12/27 04:13 채팅 '키티티 전략 설계·평가' 노션 등록 3건(프로젝트 '키티티 토탈샵', 출처 사업·개발) + 플라우드 12/26 '스튜디오 난 새로운 노트'(54분) 실행 항목 중 운영이사 몫 1건을 이 실행이 등록(채팅 '10억 대시보드 매일 갱신 (2026-12-27)', 기한 추정) · 키티티 쪽 혜택은 미팅에서 정해지지 않음(원장이 1월 가격표 재세팅 후) · 작가 몫(상품·단가 정리, 커플 섭외, 채널 정비)·원장 몫(가격표, 대표 사진 전달)은 넣지 않음 · 필터 2: 키티티 제휴 매출은 루크 법인 밖 (12/27 등록)", _N+"4420cf8fea048119aba8eb329ba4cf5e", False),
  ("플라우드 12/28 녹음 2건 → 이 실행이 등록한 P1 5건 — 이○○ 대표님 2회차(보문) 후속: 자동화 파일럿 범위 제안·취소 기준·지식재산권 소명 체크리스트·수집/등록 범위·이미지 기준(1/10) · 테스트 녹화본 받아 강의 자료 구간 정리 + 설치·연동 마무리(12/31) · 키티티 토탈샵 임대차 후속: 사업자 이전·영업신고·소화기·세금계산서 자료·1/1~3 동파 예방·첫 임대료 1/31(1/3) · 간판 시안 1/2 전달·기존 간판 철거 조율·공사 완료 목표일·배관 견적(1/2) · 플레이스 분리: 한 사업자로 먼저, 한 달 안 안 되면 사업자 분리 검토(1/28)", "플라우드 12/28 08:54 보문 상담(120분, 컨설턴트=루크)·11:40 임대차·개업 준비 회의(80분, 임대인·원장·인테리어) 실행 항목 중 컨설턴트·임차인(원장·이사) 몫을 이 실행이 노션 등록(프로젝트 '이○○ 대표님 코칭'·'키티티 토탈샵 오픈 준비' — 노션엔 실명, 채팅 '10억 대시보드 매일 갱신 (2026-12-29)', 기한 추정 포함) · 고객 몫(업무 흐름 정리·자료 수집·거래명세서 문의·매장 테스트)·임대인·업체 몫·정산·임대료 금액은 넣지 않음 · 필터 2·3: 키티티는 루크 법인 밖, 임대차 후속은 원장이 직접 처리하는 쪽으로 (12/29 등록)", _N+"4440cf8fea048102a693e5b7291ea5f7", False),
  ("원크루 사이트 채팅에 '환불 문의 통화 대응 교육' 프롬프트 붙여 넣기(1/4 P1, 목표 L3 루크 없이 운영) — 강사·운영진이 루크 없이도 환불 문의 통화를 같은 기준으로 받게 됨", "12/31 17:54 채팅 '1,000억 자산가 달성 (12/31)' 노션 등록(프로젝트 '원크루 사이트', 출처 강의, 담당 루크) · 프롬프트 본문은 프로젝트 문서 claude/원크루-환불대응-교육-프롬프트.md에 저장됨 — 사이트 채팅에 붙여 넣는 일만 남음 · 필터 3(루크가 빠져도 돌아가는가) 직결 (12/31 등록)", _N+"4470cf8fea04819ebec6da9a2184c09c", False),
 ],
 "P2": [
  ("키티티 토탈샵 외관·테라스 개선안 — 개선안·견적·수익성 검토해 임대인 측에 제안(1/31 P2, 추정) · 난간 영상 스크린은 하중·보강 확인 후 · 지하 임대 시 철거 가능한 가벼운 자재 · 데크 수리 제안서는 임대인 검토 대기", "플라우드 12/28 임대차 회의 — 임대인은 추가 비용 지원에 원칙적 부정적, 데크 삐걱거림 수리는 임대인 부담 · 금액·비용 부담 비율은 적지 않음 · 필터 1·2: 매장 외관 투자는 루크 법인 밖 자산 (12/29 등록)", _N+"4440cf8fea0481c88b84f41d39b847e6", False),
 ],
 "P3": [
 ],
}

def new_items_html(p):
    out = []
    for t, m, n, cash in NEW_ITEMS[p]:
        attr = f' data-n="{n}"' if n else ""
        tags = '<span class="tag">새 항목</span>' + ('<span class="tag cash">현금</span>' if cash else "")
        memo = f'<div class="m">{m}</div>' if m else ""
        out.append(f'    <li{attr}>{tags}<div class="t">{t}</div>{memo}</li>')
    return "\n".join(out)

for _p in ("P0", "P1", "P2", "P3"):
    PRIORITY = PRIORITY.replace(f"__NEW_{_p}__", new_items_html(_p))


# ---------------------------------------------------------------- 사람별
PEOPLE = """
<h1>사람별 현황</h1>
<p class="note">같이 돈을 만드는 사람 순. 관계·현재 상태·돈 흐름·다음 할 일만 적었습니다. 개인사는 뺐습니다.</p>

<h2>메이브님 · 뷰셀 (신정현)</h2>
<div class="card accent">
  <dl class="kv">
    <dt>관계</dt><dd>협력 계약(직원 아님), 같은 사무실. 현재 매출을 만들어주는 핵심 인력. 스토어 물류는 수희</dd>
    <dt>돈 흐름</dt><dd>강사 런칭(인베이더) 실효 수취율 GMV의 20% · 메이브님 수강생이 루크 수강생보다 훨씬 많이 유입 중 → 컨설팅 판매 배분 사전 합의 필요</dd>
    <dt>지금</dt><dd>9/29 신규 강의 플랫폼 회의: 3자 구도(강사/기획·커뮤니티/모객), 1:1:1 배분, 인베이더 반면교사, 내년 초 서울 이전 논의 · 뷰셀 유튜브 2화 진행(촬영 10/2, 공개 10/7)</dd>
    <dt>다음</dt><dd>초이스토리 PD 화상 미팅 → 10/8 종혁 본부장 미팅 · 캔바 재결제·클로드 유료 전환 · 가격관리 프로그램 스크롤 버그</dd>
  </dl>
</div>

<h2>디노 · 미니쌤 (김수민)</h2>
<div class="card">
  <dl class="kv">
    <dt>관계</dt><dd>협력 계약, 같은 사무실. 첫 런칭 부진 후 반사입 모델로 전환한 사례. 30대 중후반</dd>
    <dt>지금</dt><dd>9월 초 관계·계약 재정리 논의 → 9/28 멘토링에서 긍정적 변화 확인. 독립적인 신규 수익 모델 원함: <b>3개월 내 월 300만</b></dd>
    <dt>플랜</dt><dd>『미니쌤, 12주의 지도』— AI 셀러 실무 교육 (파일럿 2.9만 → 키트 2.9만/원데이 4.9만 → 실무반 39만, 대행 15만/건) · 1달 90 / 2달 200 / 3달 350만 · 10/5 1주차</dd>
    <dt>병행</dt><dd>힉스필드 등 AI 영상 학습을 인스타 '공부 N일차'로 기록 → 무료 전자책 → 유료 전자책 · 디노 전용 AI 서비스·프로그램 판매 사이트(루크가 구축)</dd>
    <dt>다음</dt><dd>린 MVP 테스트(7~10일 주기, 광고 10만) 반복 · 아이템 100개 리스트 · 시간 기록</dd>
  </dl>
</div>

<h2>뿌요 (최근영)</h2>
<div class="card">
  <dl class="kv">
    <dt>관계</dt><dd>디노 쪽 스태프이자 물류·코칭 담당. 물류 업데이트/운영 책임자 후보(9/30 지정)</dd>
    <dt>돈 흐름</dt><dd>발주(시간당 2만, 월 150만 수준) + 코칭/컨설팅(일 최대 12건) → 월 450만대 구조 목표. 발주는 금요일부터</dd>
    <dt>포지션</dt><dd>직함 '교육실장'으로 통일, 병원 상담실장급 톤앤매너 · 컨설팅 40분 표준 + 20분 정비</dd>
    <dt>다음</dt><dd>연휴 이후 컨설팅 오픈 안내 · 프로세스 맵(10/2) · 피크일 운영안·금요일 사전 공지(10/4) · 선반·라벨링(10/10) · 3기 종료 후 이미지 메이킹 지원(루크)</dd>
  </dl>
</div>

<h2>윤지영 · 키티티바이지영</h2>
<div class="card">
  <dl class="kv">
    <dt>관계</dt><dd>성신여대 인근 메이크업샵 컨설팅. 유료 자문(월 고정 + 매출 연동)으로 전환 예정</dd>
    <dt>지금</dt><dd>1인샵 월 450~1,100만 매출 · 웨딩 중심 프리미엄 토탈샵 확장 계획(헤어·메이크업·에스테틱) · 초기 고정비 약 1.1억, 부족분 약 5,000만 조달 방안 미정 · 정부지원사업으로 내년 최소 1억 조달 목표(2027-03~)</dd>
    <dt>만든 것</dt><dd>모바일 상담 사이트 v1 · 네이버 플레이스 카드뉴스 5종 · 블로그 타이퍼(키워드 전략 재검토: '데일리메이크업' 등 시술명 중심)</dd>
    <dt>다음</dt><dd>상표권 출원(지영 명의 전자출원 진행 중 · 10/4) · 인스타 주간 캘린더(10/1) · 상담 사이트 원장 확인(10/5) · 대시보드(10/7) · 10/8 미팅(지원사업 후보 3개·사업계획서 초안) · 조달 마일스톤(10/15) · 샵 2월 오픈</dd>
  </dl>
</div>

<h2>그 외</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">루나</div><div class="m">콘텐츠 제작·발행 총괄. 3PL 재고 사진 촬영 담당. 가장 레버리지 큰 팀원</div></li>
    <li><div class="t">리나님 (물류)</div><div class="m">시간 기록 시트 2주 시범(9/29~10/12) → 크롬 확장 설계 · 10/8 지시: 물동량 많으면 미리 도움 요청, 문제점·일정 스프레드시트 공유</div></li>
    <li><div class="t">박태경 대표 (원크루)</div><div class="m">9/30 세션 진행 · 다음은 5회차(준비 10/7) · 루크가 줄 것: 사입 재고 스프레드시트(10/2), 상품·가격 체크리스트(10/4), 안내 템플릿 3종(10/5) · 100문100답 세션 내 공동 작성 · 결정 규칙표·손절 규칙표</div></li>
    <li><div class="t">최은봉 대표 (원크루) — 메이크업헬퍼</div><div class="m">계약 원안대로 체결(9/30 녹음) · 당근 광고 테스트 3만~10만, 팩트 중심 세트 · 부진하면 토스로 이동 · 매주 수요일 14:00 미팅(노션에는 10/8로 기록 — 날짜 확인 필요) · 10/20 2주 판정</div></li>
    <li><div class="t">종혁 본부장 / 초이스토리 PD</div><div class="m">신규 강의 플랫폼 협업 후보. PD 먼저, 본부장 10/8</div></li>
  </ul>
</div>
"""

# ---------------------------------------------------------------- 일정
def _tl_li(e):
    cls = "big" if e["cash"] else ""
    d = datetime.date.fromisoformat(e["d"])
    wd = "월화수목금토일"[d.weekday()]
    return f'<li class="{cls}"><div class="d">{e["d"][5:].replace("-","/")} ({wd}) · {e["who"]} · {e["p"]}</div><div class="t">{e["t"]}</div></li>'

def _tl_split():
    # 갱신일 기준 14일보다 더 밀린 항목은 접어서 보여준다
    cut = (datetime.date.fromisoformat(UPDATED) - datetime.timedelta(days=14)).isoformat()
    return [e for e in EVENTS if e["d"] < cut], [e for e in EVENTS if e["d"] >= cut]

def timeline_html():
    return "\n".join(_tl_li(e) for e in _tl_split()[1])

def timeline_old_html():
    return "\n".join(_tl_li(e) for e in _tl_split()[0])

SCHEDULE = f"""
<h1>일정 도식</h1>
<p class="note">노션 액션보드에서 미완료이고 기한이 있는 것 + 회의에서 정한 기한. 금색 점은 현금에 직접 닿는 일(노션 목표 기준). 날짜가 없는 일은 <a href="../priority/">우선순위</a>에. 기한이 지났는데 남아 있는 줄은 노션 상태가 아직 완료가 아니라는 뜻입니다.</p>

<h2>하루 슬롯 <small>6시간 × 4</small></h2>
<div class="card">
  <div class="slots">
    <div><b>슬롯 1</b>딥워크<br>개발·대본</div>
    <div><b>슬롯 2</b>사람<br>컨설팅·미팅</div>
    <div><b>슬롯 3</b>실행<br>운영·촬영·발주</div>
    <div><b>슬롯 4</b>정리<br>기록·다음날</div>
  </div>
  <div class="note">한 슬롯 = 한 산출물. 고인지 작업은 앞 슬롯, 소통·실행은 뒤 슬롯. 슬롯 사이에 종료-준비-시작 리추얼(9/29 메모). 7일 파일럿 후 영상으로.</div>
</div>

<h2>타임라인 <small>최근 2주 밀린 것 → 앞으로</small></h2>
<div class="card">
  <ul class="tl">
    {timeline_html()}
  </ul>
</div>
<div class="card">
  <details class="donebox"><summary>2주 넘게 밀린 항목 {len(_tl_split()[0])}건 (노션 상태 정리 필요)</summary>
  <ul class="tl" style="margin-top:10px">
    {timeline_old_html()}
  </ul></details>
</div>

<h2>마일스톤</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">10/8 · 신규 강의 플랫폼 3자 구도 결정</div><div class="bar"><i style="width:30%"></i></div><div class="m">PD 접촉 → 본부장 미팅 → 배분안 합의 · 10/8 본부장 미팅 진행 여부·결과 확인 필요</div></li>
    <li><div class="t">10월 말 · 무료 라이브 → 신규 리스트</div><div class="bar"><i style="width:20%"></i></div><div class="m">록터뷰 2회차 촬영 완료 · 날짜 10/25(일)는 10/4 노션 [결정]으로 확정 · 시간 19:00는 10/2 녹음 언급값, 신청 링크 확인 필요</div></li>
    <li><div class="t">11월 말 · 메이크업헬퍼 9주차 판정</div><div class="bar"><i style="width:15%"></i></div><div class="m">계약 체결 완료(9/30 녹음) · 10/1 당근 광고 테스트 시작 예정이었음(시작 여부 확인 필요) · 10/20 2주 판정</div></li>
    <li><div class="t">12월 · 툴박스 500명</div><div class="bar"><i style="width:10%"></i></div><div class="m">사이트 구축 완료, 결제 심사·공개 문구 남음</div></li>
    <li><div class="t">2027 2월 · 키티티 샵 오픈</div><div class="bar"><i style="width:25%"></i></div><div class="m">상표권 출원 10/1이 마지노선이었음 — 지영 명의 전자출원 '진행 중'(노션 기한 10/4) · 10/8 토탈샵 임대차 계약 체결(플라우드 녹음 기준), 1월 말 가오픈 계획</div></li>
    <li><div class="t">2027 1분기 · 서울 이전 검토 · 회사 자체 강의</div><div class="bar"><i style="width:5%"></i></div><div class="m">플랫폼 안정화가 전제</div></li>
  </ul>
  <div class="note">진행 막대는 기록 기준의 대략적 감각값입니다(측정치 아님).</div>
</div>
"""


# ---------------------------------------------------------------- 철학 (원크루·일십백천)
PHILOSOPHY = """
<h1>삼각 파이프라인</h1>
<p class="note">루크가 원크루에서 가르치고, 일십백천에서 그중 '브랜딩'을 집중하는 수익 구조의 설명서. 다른 채팅에서 판매 페이지·강의안을 만들 때 이 페이지를 먼저 읽히면 됩니다. 이름은 '3 파이프 체이닝'을 다듬은 <b>삼각 파이프라인(Tri-Pipe)</b> — 세 줄이 서로를 떠받쳐서 하나가 흔들려도 무너지지 않는 구조.</p>

<h2>한 문장</h2>
<div class="card accent">
  <p style="font-size:17px;font-family:'Gowun Dodum',sans-serif;margin:0"><b>서로 연결된 세 개의 수익 줄</b>을 만들어, 한 줄이 휘청여도 다른 두 줄이 받쳐주고, 각 줄의 손님이 다른 줄로 흘러가게 하는 것.</p>
  <p class="note">독립된 파이프 세 개는 부업 세 개일 뿐입니다. 연관된 파이프 세 개가 사업입니다.</p>
</div>

<h2>도식 <small>가정의학 의사 예시</small></h2>
<div class="card">
  <svg viewBox="0 0 560 330" width="100%" role="img" aria-label="삼각 파이프라인 도식" style="font-family:'Noto Sans KR',sans-serif">
    <defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--muted)"/></marker></defs>
    <line x1="280" y1="70" x2="120" y2="255" stroke="var(--muted)" stroke-width="2" marker-end="url(#ar)" marker-start="url(#ar)"/>
    <line x1="280" y1="70" x2="440" y2="255" stroke="var(--muted)" stroke-width="2" marker-end="url(#ar)" marker-start="url(#ar)"/>
    <line x1="120" y1="255" x2="440" y2="255" stroke="var(--muted)" stroke-width="2" marker-end="url(#ar)" marker-start="url(#ar)"/>
    <g><rect x="190" y="10" width="180" height="70" rx="14" fill="var(--accent)"/><text x="280" y="38" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">① 채널 · 브랜딩</text><text x="280" y="60" text-anchor="middle" fill="#fff" font-size="12">다이어트 영상 → 신뢰·채널 수익</text></g>
    <g><rect x="20" y="240" width="200" height="70" rx="14" fill="var(--gold)"/><text x="120" y="268" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">② 지식 · 책/강의</text><text x="120" y="290" text-anchor="middle" fill="#fff" font-size="12">책·강의 → 지식창업 + 신규 유입</text></g>
    <g><rect x="340" y="240" width="200" height="70" rx="14" fill="var(--blue)"/><text x="440" y="268" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">③ 상품 · 유통</text><text x="440" y="290" text-anchor="middle" fill="#fff" font-size="12">다이어트 단백질 → 매출 + 유입</text></g>
    <text x="280" y="180" text-anchor="middle" fill="var(--muted)" font-size="12">손님이 세 줄 사이를 돈다</text>
    <text x="280" y="198" text-anchor="middle" fill="var(--muted)" font-size="12">한 줄이 꺼져도 두 줄이 받친다</text>
  </svg>
  <div class="note">화살표가 양방향인 것이 핵심. 영상 보던 사람이 책을 사고, 책 독자가 단백질을 사고, 단백질 산 사람이 채널을 구독합니다.</div>
</div>

<h2>세 줄이 하는 일</h2>
<div class="card wrapx">
<table>
<tr><th>줄</th><th>역할</th><th>돈</th><th>다른 줄로 보내는 것</th></tr>
<tr><td><b>채널·브랜딩</b></td><td>신뢰를 만든다. 사람이 나를 알게 되는 입구</td><td>채널 수익(광고·멤버십)</td><td>책·강의 구매자, 상품 첫 고객</td></tr>
<tr><td><b>지식·책/강의</b></td><td>신뢰를 돈으로 바꾸고, 검색·서점에서 새 사람을 데려온다</td><td>책·강의·컨설팅</td><td>채널 구독자, 상품 재구매 고객</td></tr>
<tr><td><b>상품·유통</b></td><td>반복 매출. 신뢰가 없어도 상품 자체로 유입이 생긴다</td><td>판매 마진·공급</td><td>후기 → 채널 콘텐츠, 고객 → 강의 수강생</td></tr>
</table>
</div>

<h2>루크 자신의 삼각형 <small>지금 돌아가는 것</small></h2>
<div class="card gold">
  <div class="steps">
    <div><b>채널</b>유튜브 1만 · 카톡 1천 · 카페 · 뷰셀</div>
    <div><b>지식</b>강의 · 원크루 · 일십백천 · 툴박스</div>
    <div><b>상품·유통</b>3PL · 재고 판매 · 위탁 · 자동등록 도구</div>
  </div>
  <div class="note">가르치는 구조를 본인이 먼저 돌리고 있다는 것이 원크루의 증거 자료입니다.</div>
</div>

<h2>원크루 (ONE CREW)</h2>
<div class="card">
  <dl class="kv">
    <dt>무엇</dt><dd>평생 파트너십 컨설팅. 한 사람의 삼각 파이프라인을 <b>같이 설계하고 세우는 것</b>이 목표</dd>
    <dt>가격</dt><dd>정가 3,900만 원 · 루크 수강생 출신 3,300만 원 · 네이버페이 할부(신한카드 최대 60개월 세팅 가능)</dd>
    <dt>누구</dt><dd>이미 한 줄(대부분 스마트스토어 판매)로 돈을 벌어본 사람. 두 번째·세 번째 줄을 세우려는 사람</dd>
    <dt>방식</dt><dd>1:1 세션 + 세션 사이 과제. 100문100답(돈·시간·결정의 철학 점검) → 숫자 점검(매출·결제 건수 그래프) → 결정 규칙표·손절선·현금흐름 캘린더를 세션 안에서 같이 작성. 세션마다 교육자료 페이지·PDF 전자책으로 정리해 전달</dd>
    <dt>실제 사례</dt><dd>박태경 대표(스토어 운영 점검 → 객단가·결정 규칙) · 최은봉 대표(위탁판매 → 당근·토스 신규 채널 → 자체 브랜드·정부지원 구상까지 12주 계획) · 김종진 대표(정체 진단 → '자기만의 것' 탐색 일지)</dd>
  </dl>
</div>

<h2>일십백천</h2>
<div class="card">
  <dl class="kv">
    <dt>무엇</dt><dd>삼각형 중 <b>'브랜딩' 한 축에 집중</b>하는 브랜드 인큐베이팅 프로그램. 약 400개 영상 강의 + 1:1 컨설팅</dd>
    <dt>가격</dt><dd>정가 990만 원 (할인가는 안내하지 않음)</dd>
    <dt>이름 뜻</dt><dd>1 → 10 → 100 → 1,000 — 매출 계단을 한 단씩 올라가는 로드맵</dd>
    <dt>브랜딩의 세 형태</dt><dd><b>아이템</b>(햇반처럼 제품 자체가 브랜드) · <b>회사</b>(다이슨·샤오미) · <b>사람</b>(인플루언서·유튜버). 어느 것이 될지는 탐색해봐야 안다</dd>
    <dt>원크루와의 관계</dt><dd>일십백천 = 한 축을 세우는 것. 원크루 = 세 축을 잇는 것. 일십백천 수료자가 원크루로 올라오는 사다리</dd>
  </dl>
</div>

<h2>불씨 이론 <small>아이템·사업을 고르는 법</small></h2>
<div class="card accent">
  <ol class="tl" style="margin-top:6px">
    <li><div class="t">불씨를 확인하려면 새로운 자극을 탐험해야 한다</div><div class="d">안 가본 카페, 안 뛰어본 코스, 박람회, 낯선 사람에게 말 걸기 — 실제로 내준 과제들</div></li>
    <li><div class="t">불씨를 키우려면 AI와 대화하며 확인한다</div><div class="d">"이게 맞나, 호기심이 이어지나" — 소개팅 일지처럼 기록. 계속 생각나는 아이템이 내 것일 확률이 높다</div></li>
    <li><div class="t">꺼지면 넘어간다 — 선택·집중·빠른 피벗</div><div class="d">7~10일 단위 린 테스트, AI로 2~3일 만에 MVP(전자책·상품 페이지), 광고 10만 원. 재미도 성과도 없으면 미련 없이 다음</div></li>
    <li class="big"><div class="t">보이기 시작하면 난로처럼 관리한다</div><div class="d">불씨 3~5개, 길어야 30개 안에 내 것이 보인다. 그때부터는 오래, 크게 — 큰 불이 된다</div></li>
  </ol>
  <p class="note" style="margin-top:4px"><b>피벗의 진짜 뜻:</b> 하나에 매달리지 않고 확인하고 넘어가는 것. 결혼을 전제로 연애하면 시작조차 못 한다. 성실함은 억지로 만드는 게 아니라 내 것을 만났을 때 저절로 나온다.</p>
</div>

<h2>코칭에서 반복해서 나오는 원칙</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">시간을 돈으로 환산해서 결정한다</div><div class="m">월 1,000만이면 24시간 내내 시간당 약 14,000원. 그 가치가 안 나오는 만남·일은 미룬다</div></li>
    <li><div class="t">완벽한 관리보다 손실을 감수하는 운영</div><div class="m">주문 5건 15분, 3~5분 안에 못 찾으면 역마진 처리, 표본 검사 3~4건. 디테일을 다 붙드는 것은 경영이 아니다</div></li>
    <li><div class="t">CS는 최대 만족이 아니라 불만 최소화</div><div class="m">브랜드가 아니면 필요악. 톡톡·게시판 중심, 필요한 정보를 한 번에 요청</div></li>
    <li><div class="t">선매입 금지 · 반사입부터</div><div class="m">팔린 뒤 사입. 재고 리스크가 모든 모델의 최대 위험</div></li>
    <li><div class="t">전쟁이 아니라 평시 전략</div><div class="m">영끌·채찍질이 아니라 성장 동력을 찾는 시기. 지속 가능한 모델만 살아남는다</div></li>
    <li><div class="t">시간을 돈으로 바꾸는 단계 → 가치를 돈으로 바꾸는 단계</div><div class="m">먼저 시간당 과금으로 안정, 그다음 마진율·강의·브랜드</div></li>
    <li><div class="t">규칙·손절선·책임분담을 글로 남긴다</div><div class="m">"10년 전에 없었던 세 가지". 결정 규칙표, 손절 규칙표, 현금흐름 캘린더</div></li>
    <li><div class="t">쉬는 것도 투자다</div><div class="m">번아웃은 버티기로 안 풀린다. 혼자·낯선 곳·연락 차단으로 비워내고 온다</div></li>
  </ul>
</div>

<h2>다른 채팅에 넘길 때</h2>
<div class="card gold">
  <p style="font-size:14px;margin:0">"<b>https://yoo-mideum.github.io/luke-1b/philosophy/</b> 읽고 원크루(또는 일십백천) 판매 페이지 만들어줘" 라고 하면 됩니다. 톤은 '정리해주는 선배' — 설득이 아니라 정리. 보장형 문장("누구나 월 100")은 쓰지 않습니다.</p>
</div>

<div class="src" style="margin-top:14px">근거: 9/27 김종진 대표 멘토링 · 9/28 디노 멘토링 · 9/10 박태경 원크루 1회차 · 9/16 최은봉 원크루 · 9/11·9/16 뿌요 상담 · 9/25 특강 '순수익 300만원을 위한 시간 운영과 사입' · 9/26 오픈채팅 문의 답변(가격) · 9/30 루크 설명(삼각 파이프라인·불씨)</div>
"""


# ---------------------------------------------------------------- 강의 플랫폼 전략
PLATFORM = """
<h1>강의 플랫폼 전략</h1>
<p class="note">9/29 메이브님 회의 + 9/30 루크 정리. 인베이더 없이 우리끼리 강의 플랫폼을 돌리기 위한 3자 구도. 이름·역할은 루크 구두 기준이며 상대방과 아직 합의 전입니다.</p>

<h2>구도 한눈에</h2>
<div class="card">
  <svg viewBox="0 0 360 470" width="100%" role="img" aria-label="유입-락인-플레이어 구도" style="font-family:'Noto Sans KR',sans-serif;max-width:360px;display:block;margin:0 auto">
    <defs><marker id="ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--muted)"/></marker></defs>
    <text x="180" y="24" text-anchor="middle" fill="var(--ink)" font-size="15" font-weight="700">수익 1 : 1 : 1 (3자 배분)</text>
    <text x="180" y="44" text-anchor="middle" fill="var(--muted)" font-size="12">250만 × 20명 = 5,000만 − 광고 1,000만 = 4,000만</text>
    <rect x="30" y="62" width="300" height="96" rx="16" fill="var(--blue)"/>
    <text x="180" y="92" text-anchor="middle" fill="#fff" font-size="18" font-weight="700">① 유입 · 모객</text>
    <text x="180" y="116" text-anchor="middle" fill="#fff" font-size="14">초이스토리 PD</text>
    <text x="180" y="138" text-anchor="middle" fill="#fff" font-size="12">보유 채널·인력 풀로 특강 신청자 모집</text>
    <line x1="180" y1="160" x2="180" y2="186" stroke="var(--muted)" stroke-width="2.5" marker-end="url(#ar2)"/>
    <rect x="30" y="190" width="300" height="96" rx="16" fill="var(--gold)"/>
    <text x="180" y="220" text-anchor="middle" fill="#fff" font-size="18" font-weight="700">② 락인 · 커뮤니티</text>
    <text x="180" y="244" text-anchor="middle" fill="#fff" font-size="14">종혁 본부장</text>
    <text x="180" y="266" text-anchor="middle" fill="#fff" font-size="12">챌린지 영상 · 네이버 카페 · 광고 운영(같이)</text>
    <line x1="180" y1="288" x2="180" y2="314" stroke="var(--muted)" stroke-width="2.5" marker-end="url(#ar2)"/>
    <rect x="30" y="318" width="300" height="96" rx="16" fill="var(--accent)"/>
    <text x="180" y="348" text-anchor="middle" fill="#fff" font-size="18" font-weight="700">③ 플레이어 · 강사</text>
    <text x="180" y="372" text-anchor="middle" fill="#fff" font-size="14">루크 · 메이브님</text>
    <text x="180" y="394" text-anchor="middle" fill="#fff" font-size="12">강의 · 컨설팅 · 프로그램 · 강사 교육</text>
    <path d="M330,366 C356,366 356,110 332,110" fill="none" stroke="var(--muted)" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ar2)"/>
    <text x="180" y="446" text-anchor="middle" fill="var(--muted)" font-size="12">수강생 성과·후기 → 다시 모객 소재로 (점선)</text>
  </svg>
</div>

<h2>역할표</h2>
<div class="card wrapx">
<table>
<tr><th>축</th><th>누가</th><th>하는 일</th><th>책임 지표</th></tr>
<tr><td><b>유입·모객</b></td><td>초이스토리 PD</td><td>보유 채널·인력 풀로 무료 특강 신청자 모집, 런칭 때 트래픽 공급</td><td>특강 신청자 수, 신청당 비용</td></tr>
<tr><td><b>락인·커뮤니티</b></td><td>종혁 본부장</td><td>챌린지 형식 영상 운영, 네이버 카페 운영으로 수강생 묶어두기, 광고 운영 설계(루크와 같이)</td><td>카페 활동률, 재등록·추천율, 환불률</td></tr>
<tr><td><b>플레이어·강사</b></td><td>루크 · 메이브님</td><td>강의·컨설팅·프로그램 제공, 신규 강사 교육·검증, 커리큘럼 관리</td><td>결제 전환율, 수강생 성과, 강사 배출</td></tr>
</table>
</div>

<h2>왜 이 구도인가 <small>인베이더에서 배운 것</small></h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">작은 수의 싸움을 할 사람이 있어야 한다</div><div class="m">인베이더는 부동산식 큰돈 집행에 익숙해 만 원·오천 원 단위 광고 효율을 못 봤다 → 광고 운영은 본부장·루크가 숫자로 같이 본다</div></li>
    <li><div class="t">모객을 안에서만 키우면 돈이 샌다</div><div class="m">자사 채널만 키우는 폐쇄적 운영이 실패 원인 → 이미 채널·인력 풀이 있는 PD를 모객 축으로</div></li>
    <li><div class="t">커뮤니티 전담이 없으면 강사가 현업과 운영을 동시에 못 한다</div><div class="m">수강생을 '다마고치'처럼 관리하는 전담 축이 필수 → 락인 축을 별도 인물로 분리하고 배분에 포함</div></li>
    <li><div class="t">상담 인력·강사 검증이 관료적이면 안 된다</div><div class="m">상담은 뿌요(교육실장) 라인, 강사 검증은 루크·메이브님이 직접</div></li>
  </ul>
</div>

<h2>순서</h2>
<div class="card">
  <ol class="tl" style="margin-top:6px">
    <li><div class="d">이번 주</div><div class="t">초이스토리 PD 화상 미팅</div><div class="d">트래픽 유지엔 커뮤니티 운영이 필수라는 점 설명 → 커뮤니티 전담 포함 3자 모델 제안 → 긍정이면 다음 단계</div></li>
    <li><div class="d">10/8</div><div class="t">종혁 본부장 미팅</div><div class="d">락인 축(챌린지 영상·카페·광고) 역할과 1:1:1 배분안 제시. PD 반응을 들고 감</div></li>
    <li><div class="d">10월 중</div><div class="t">역할·배분·기간·IP 귀속을 문서 1장으로</div><div class="d">인베이더 때 못 한 것: 광고비 분담 명문, 콘텐츠·채널·수강생 DB 소유, 환불 시 정산 차감, 기간 2~3년</div></li>
    <li class="big"><div class="d">11~12월</div><div class="t">1기 런칭 (250만 × 20~25명)</div><div class="d">특강 무료 → 7일 다시보기 → 본강의. 광고 상한 1,000만, D+45 손익 리뷰</div></li>
  </ol>
</div>

<h2>미팅 전에 정할 것 <small>루크·메이브님</small></h2>
<div class="card accent">
  <ul class="list">
    <li><div class="t">배분 기준선</div><div class="m">1:1:1이 기본. 광고비를 누가 선부담하고 어느 시점에 차감하는지(선차감 후 배분 권장)</div></li>
    <li><div class="t">커뮤니티 전담자</div><div class="m">본부장이 직접 하는지, 본부장이 사람을 붙이는지. 후자면 그 인건비는 락인 축 몫에서</div></li>
    <li><div class="t">소유권</div><div class="m">카페·채널·수강생 DB는 누구 명의로 — 회사(힐링디어스) 명의 원칙</div></li>
    <li><div class="t">첫 상품</div><div class="m">1기는 메이브님 강의로 갈지, 루크 시그니처로 갈지, 둘 다인지</div></li>
    <li><div class="t">거절 기준</div><div class="m">PD가 '트래픽만 대고 배분은 더 달라'고 하면 어디까지 양보하는지 미리 정해두기</div></li>
  </ul>
</div>
<div class="src" style="margin-top:14px">근거: 9/29 메이븐 회의 녹음(플랫폼 구상·인베이더 분석·수치) · 9/30 루크 구두(역할 배정: PD=모객, 본부장=락인·챌린지·카페·광고, 루크·메이브님=플레이어·강사 교육) · 7월 10억 전략 대화(계약 조항). 이름 표기는 녹음 기준(초이스토리 PD·종혁 본부장) — 실명 확인 필요</div>
"""


# ---------------------------------------------------------------- 초월스토리 강사 협업
CHOWOL = """
<h1>초월스토리 강사 협업</h1>
<p class="note">10/6 두 건의 녹음에서 정리했습니다 — 16:30 촬영(온라인 셀러 자동화·성장 전략, 42분)과 17:22 메이브님·초월스토리 회의(신규 강사 협업 모델·런칭 계획, 48분). <a href="../invader/">인베이더가 접는다는 이야기</a>를 들은 당일에 그 자리를 대신할 틀이 잡힌 셈입니다.</p>

<h2>합의된 것</h2>
<div class="card accent">
  <dl class="kv">
    <dt>루크가 하는 일</dt><dd>강사 섭외 · 강의 기획 · PPT 제작 지원 · 라이브 코칭 · 프로그램 공유</dd>
    <dt>초월스토리가 하는 일</dt><dd>운영·모객·채널. 소수 정예로 임팩트 있는 강의를 지향</dd>
    <dt>루크 수수료</dt><dd><b>PG 수수료를 제외한 전체 매출의 8% 고정</b></dd>
    <dt>강사 배분</dt><dd>광고비 등 <b>모든 비용을 뺀 순수익을 초월스토리 : 강사 5:5</b>. 회의에서 광고비 비율은 숫자로 나오지 않았습니다 — 앞서 적었던 '총매출의 8%'는 제 오독이었고 지웠습니다</dd>
    <dt>강사 몫 재분할</dt><dd><b>가을 대표님 6 : 루크 4</b> — 10/8 루크 구두. 기준은 초월스토리가 가을 대표님께 제시할 약 2,200만이고 그중 4를 루크님이 받습니다. <b>초월스토리는 모르는 별도 계약</b>이며, 10/6 회의 녹음에는 이 비율이 없습니다</dd>
    <dt>PG 요율</dt><dd>회의에서 숫자 언급 없음 — <b>4% 가정</b>(10/8 루크)</dd>
    <dt>광고비</dt><dd>회의에서 숫자 언급 없음. 강사 제시액 2,200만에서 역산하면 <b>약 4,500만, 매출의 44.6%</b>(ROAS 2.24) — 초월스토리 확인 필요</dd>
    <dt>상품</dt><dd><b>289만 원 단일 프로젝트</b>가 유력 — 과거 사례에서 구성 차이가 전환율에 큰 영향이 없었음</dd>
    <dt>강사에게 제시한 수익</dt><dd>2,200만 ~ 3,200만 원</dd>
    <dt>역제안</dt><dd>초월스토리가 영입한 신규 강사의 역량이 부족하면, <b>최소 2개월 준비 기간</b>을 주면 프로그램 개발까지 지원</dd>
    <dt>강사 종료 기준</dt><dd>성과가 미흡하면 <b>2회 시도 후 협업 종료</b></dd>
  </dl>
</div>

<h2>런칭 계획 <small>5주 주기</small></h2>
<div class="card">
  <ol class="tl" style="margin-top:6px">
    <li><div class="d">10월 말~11월 초</div><div class="t">촬영 시작</div><div class="d">출연자 1명 포함 촬영 기획안을 초월스토리가 전달</div></li>
    <li><div class="d">런칭 3주 전부터</div><div class="t">고연령 성과자·성과 수강생 영상 각 4편 업로드</div><div class="d">온드 채널만으로는 모자라서 신뢰도 높은 얼굴을 앞에 세우는 것</div></li>
    <li><div class="d">11~12월</div><div class="t">메타·구글 유료 광고 병행</div><div class="d">유튜브 라이브 시청자 400~600명 확보가 목표</div></li>
    <li class="big"><div class="d">12월 초</div><div class="t">라이브 — 정규 4회 + 보너스 1회</div><div class="d">전환율 10%로 30~40명 모집이 초기 목표</div></li>
  </ol>
  <div class="note">이와 별개로 <b>10/25 무료 라이브 특강</b>은 루크 자체 건으로 확정됐습니다 (4종 자판기 전체 사용법 + 저가 소싱 노하우, 고정 댓글 단톡방 입장자 전원에게 자동 등록 자판기 7일 무료 이용권).</div>
</div>

<h2>배분 구조 — 녹음으로 다시 맞췄습니다</h2>
<div class="card red">
  <p style="margin:0 0 10px">10/6 17:22 회의 녹음 48분, 발화 225개를 처음부터 끝까지 다시 확인했습니다. <b>루크님 말이 맞고, 제가 쓴 것 중 두 개가 틀렸습니다.</b></p>
  <ul class="list">
    <li><div class="t">맞은 것 — 8%는 선차감입니다</div><div class="m">초월스토리 발언 그대로: "<b>전체 매출의 PG 수수료만 제외하고 CRM이나 이런 운영비 다 포함 안하고 그냥 PG 수수료만 제외한 매출의 8%를 고정적으로 계속 드리는 거</b>". 비용을 빼기 전에 떼는 게 맞습니다. 제안한 쪽도 초월스토리입니다</div></li>
    <li><div class="t">틀린 것 ① — <b>광고비 8%는 회의에 없었습니다</b></div><div class="m">제가 '광고비 8%(추정)'로 한 줄을 더 뺐는데, 녹음에 그런 말이 없습니다. 실제 발언은 27:31의 "<b>그 정산표에 그러면 8%는 그냥 광고비로 넣는 게 좋을 것 같아요</b>" — 이건 <b>루크님 수수료를 장부에서 광고비 항목으로 계상하자</b>는 말입니다. 별개의 광고비가 아닙니다. <b>같은 8%를 제가 두 번 뺐습니다.</b> 광고비 실제 비율은 회의에서 한 번도 숫자로 나오지 않았습니다 — 다만 <b>강사 제시액에서 역산은 됩니다</b>(아래 '광고비 역산')</div></li>
    <li class="big"><div class="t">틀린 것 ② — <b>6:4는 이 녹음에 없습니다. 있을 이유도 없었습니다</b></div><div class="m">비율이 나오는 발언은 '5대5'와 '8%'뿐입니다. 10/8에 확인한 결과 <b>6:4는 루크님과 가을 대표님 사이의 별도 계약이고 초월스토리는 모르는 내용</b>이었습니다. 그래서 회의 녹음에 없는 게 당연합니다 — 제가 녹음에서 찾으려 한 것 자체가 번지수가 틀렸습니다</div></li>
  </ul>
  <div class="note"><b>'나는 2번 받는다'는 구조 자체는 성립합니다.</b> ① PG 제외 매출의 8% ② 가을 대표님 몫에서 다시 나누는 몫. 아래는 그 구조로 다시 계산한 것입니다.</div>
</div>

<h2>순서대로 쌓으면 이렇게 됩니다</h2>
<div class="card accent">
  <ol class="tl" style="margin-top:2px">
    <li><div class="t">매출에서 <b>PG 수수료</b>만 먼저 뺀다</div><div class="m">회의에서 PG 요율은 숫자로 나오지 않았습니다. 아래 표는 <b>3.5%로 가정</b>했습니다 — 실제 요율을 알려주시면 다시 계산합니다</div></li>
    <li><div class="t">그 금액의 <b>8%를 루크님이 먼저 가져간다</b></div><div class="m">여기까지는 비용과 무관하게 확정입니다. 인원이 적어도 줄기만 하고 사라지지 않습니다</div></li>
    <li><div class="t">남은 돈에서 <b>광고비와 나머지 비용</b>을 뺀다</div><div class="m">"다 차감하고"가 루크님 발언입니다. 항목 목록이 없는 게 지금 가장 큰 구멍입니다</div></li>
    <li><div class="t">남은 순수익을 <b>초월스토리 : 가을 대표님 = 5:5</b></div><div class="m">초월스토리 발언: "강사분이랑은 그러면 5대5로 하면 좋겠죠?"</div></li>
    <li class="big"><div class="t">가을 대표님 몫을 <b>루크님과 다시 6:4</b></div><div class="m">근거가 이 녹음에 없어서, 누가 6인지는 아래에서 양쪽 다 계산했습니다</div></li>
  </ol>
</div>

<h2>확정 — 가을 대표님이 6, 루크님이 4</h2>
<div class="card accent">
  <p style="margin:0 0 10px">10/8 확인: <b>기준점은 초월스토리가 가을 대표님께 제시할 약 2,200만</b>이고, <b>그 2,200만에서 루크님이 4</b>입니다. 어제 제가 역산으로 "가을 대표님이 6인 쪽이 맞다"고 쓴 것과 방향이 같습니다.</p>
  <div class="wrapx"><table>
  <tr><th>기준이 되는 가을 대표님 몫</th><th>루크 4</th><th>가을 6</th><th>루크 합계 (8% 892만 + 4)</th></tr>
  <tr><td><b>초월스토리 제시 하단 2,200만</b></td><td class="num"><b>880만</b></td><td class="num">1,320만</td><td class="num"><b>1,772만</b></td></tr>
  <tr><td>초월스토리 제시 상단 3,200만</td><td class="num">1,280만</td><td class="num">1,920만</td><td class="num">2,172만</td></tr>
  <tr><td>역산한 36명·광고 4,500만 기준 2,201만</td><td class="num">880만</td><td class="num">1,321만</td><td class="num">1,655만</td></tr>
  </table></div>
  <div class="note">2,200만은 초월스토리가 "1억 기준으로 생각해볼까요"라며 던진 하단값이고 <b>계산식은 회의에서 설명되지 않았습니다.</b> 그래서 거꾸로 풀었습니다 — 아래 '광고비 역산'에서 <b>그 2,200만이 광고비 약 4,500만을 전제로 한 숫자</b>라는 게 나옵니다. 역산값으로 다시 내려오면 5:5 몫이 2,201만, 루크님 4가 880만입니다. <b>세 줄 중 맨 아래가 지금 가장 현실에 가까운 줄입니다.</b></div>
</div>

<h2>초월스토리가 모르는 계약이라는 점 <small>10/8 확인</small></h2>
<div class="card red">
  <p style="margin:0 0 12px">6:4는 루크님과 가을 대표님 사이의 별도 계약이고 <b>초월스토리는 모른다</b>고 하셨습니다. 가을 대표님은 당사자니까 알고 서명합니다. 그러면 리스크는 한 곳에만 몰립니다 — <b>초월스토리가 나중에 알게 되는 경우</b>입니다. 판단은 루크님이 하실 일이고, 저는 어디서 드러나는지만 적어 둡니다.</p>
  <ul class="list">
    <li><div class="t">8%는 '소개 수수료'로 제안된 돈입니다</div><div class="m">녹음에서 초월스토리가 먼저 "<b>그러면 그 소개 수수료를 한 8% 혹시 한번 제안 드려</b>"라고 꺼냈습니다. 루크님을 <b>강사를 소개하는 사람</b>으로 보고 책정한 금액이라는 뜻입니다. 강사 몫의 40%를 또 받는 걸 알게 되면 8%의 전제가 흔들립니다</div></li>
    <li><div class="t">드러나는 경로는 정산 숫자입니다</div><div class="m">초월스토리는 가을 대표님께 2,200만을 드린다고 알고 있는데 실제 손에 남는 건 1,320만입니다. 초월스토리는 강사와 직접 소통합니다 — 단톡방·촬영·라이브. <b>약속한 금액이 지켜졌는지 묻는 대화 한 번이면 드러납니다</b></div></li>
    <li><div class="t">2회 종료 조건이 걸려 있습니다</div><div class="m">"성과가 미흡하면 2회 시도 후 협업 종료"가 이미 합의돼 있습니다. 성과 심사 시점과 겹치면 <b>종료의 명분이 하나 더 생깁니다</b></div></li>
    <li class="big"><div class="t">880만을 받는 서류가 남습니다</div><div class="m">가을 대표님이 받은 돈에서 루크님께 보내려면 가을 대표님은 전액을 소득으로 신고하고 880만을 비용으로 처리해야 합니다. 그러려면 <b>루크님이 세금계산서를 끊거나 원천징수가 들어갑니다.</b> 현금으로 받으면 법인 대표 개인의 미신고 소득이 됩니다 — <b>지금 KCB 622에 꼬마빌딩 대출을 앞둔 상황에서 가장 피해야 할 구간</b>입니다</div></li>
  </ul>
</div>

<h2>6:4는 '순수익의 20%'와 완전히 같은 금액입니다</h2>
<div class="card gold">
  <p style="margin:0 0 10px">계산을 정리하다 알았습니다. <b>가을 대표님 몫의 4를 받는 것은, 순수익의 20%를 받는 것과 수학적으로 똑같습니다.</b> 가을 대표님 몫이 순수익의 절반이니 그 40%는 0.5 × 0.4 = 0.2, 그대로 20%입니다.</p>
  <div class="wrapx"><table>
  <tr><th></th><th>루크 합계<br><small>36명·광고 4,500만 기준</small></th><th>초월스토리가 알고 있나</th></tr>
  <tr><td>숨긴 6:4</td><td class="num">1,655만</td><td>모름</td></tr>
  <tr><td>공개 — 순수익의 10% 추가</td><td class="num">1,214만</td><td>계약서에 있음</td></tr>
  <tr><td>공개 — 순수익의 15% 추가</td><td class="num">1,434만</td><td>계약서에 있음</td></tr>
  <tr><td><b>공개 — 순수익의 20% 추가</b></td><td class="num"><b>1,655만</b></td><td><b>계약서에 있음</b></td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>맨 위와 맨 아래가 같은 숫자입니다. 1원도 차이가 없습니다.</b> 그러면 숨기는 쪽을 택할 이유가 금액으로는 설명되지 않습니다. 남는 이유는 하나뿐입니다 — <b>'순수익의 20%를 달라'고 말했을 때 초월스토리가 거절할 것 같다</b>는 판단. 그건 협상의 문제이고, 거절당하면 그때 6:4로 돌아가도 됩니다. <b>순서를 바꾸는 것만으로 리스크가 사라집니다.</b></p>
  <div class="note">말할 근거도 이미 있습니다. 루크님이 하는 일이 섭외에서 끝나지 않습니다 — 강의 기획·PPT·라이브 코칭·프로그램 공유까지 다 하기로 돼 있고, <b>그건 소개자의 일이 아니라 공동 기획자의 일입니다.</b> 회의에서 결론이 안 난 다섯 가지 중 1번이 바로 '루크의 참여 범위 — 단순 플레이어인가, 공동 기획인가'이고, 10/22에 배분 초안을 만들기로 했습니다. <b>말을 꺼낼 자리가 이미 잡혀 있습니다.</b><br><br>그리고 가을 대표님은 원크루 크루원입니다. 이미 큰 돈을 낸 사람의 첫 강사 수익에서 또 40%를 가져가는 구조는 금액과 별개로 설명이 필요한 모양이 됩니다. 물론 기획·PPT·코칭을 전부 붙여 주는 대가이니 공짜가 아닙니다 — <b>그 대가를 가을 대표님도 같은 뜻으로 이해하고 있는지</b>만 서면으로 남겨 두시면 됩니다.</div>
</div>

<h2>광고비 역산 — 약 4,500만, 매출의 45%</h2>
<div class="card gold">
  <p style="margin:0 0 10px">2,200만을 물어보신 이유가 이거였다고 하셔서, 루크님 숫자(280만 × 36명 = 1억 80만, PG 4%)로 끝까지 풀었습니다.</p>
  <div class="wrapx"><table>
  <tr><td>매출 (280만 × 36명)</td><td class="num">1억 80만</td></tr>
  <tr><td>− PG 수수료 4%</td><td class="num">403만</td></tr>
  <tr><td>= PG 제외 매출</td><td class="num">9,677만</td></tr>
  <tr><td><b>− 루크 수수료 8%</b></td><td class="num"><b>774만</b></td></tr>
  <tr><td>= 비용 빼기 전 남은 돈</td><td class="num">8,903만</td></tr>
  <tr><td>− 강사 2,200만 + 채널 2,200만</td><td class="num">4,400만</td></tr>
  <tr><td><b>= 남는 자리 = 광고비</b></td><td class="num"><b>약 4,500만</b></td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>매출의 44.6%입니다. ROAS로 치면 2.24.</b> 1억을 벌기 위해 4,500만을 태운다는 뜻이고, 36명을 데려오는 데 1인당 125만 — 280만 상품에서 획득비가 <b>44.6%</b>입니다. 고가 라이브 퍼널에서 불가능한 숫자는 아니지만 <b>여유가 거의 없습니다.</b></p>
  <div class="note">검산도 맞습니다 — 광고비를 4,500만으로 두고 다시 내려오면 5:5 몫이 <b>2,201만</b>으로 나옵니다. 초월스토리가 말한 2,200만과 1만 원 차이입니다. <b>하단값 하나로 그쪽이 머릿속에 둔 광고 예산이 그대로 드러났습니다.</b></div>
</div>

<h2>광고비가 움직이면 누가 얼마나 흔들리나</h2>
<div class="card">
  <p style="margin:0 0 10px">36명을 고정하고 광고비만 바꿔봤습니다. 초월스토리 가정은 4,500만 줄입니다.</p>
  <div class="wrapx"><table>
  <tr><th>광고비</th><th>5:5 몫<br><small>초월이 말하는 금액</small></th><th>루크 4</th><th>가을 실수령<br><small>6:4 후</small></th><th>루크 합계<br><small>8% + 4</small></th></tr>
  <tr><td>3,000만</td><td class="num">2,951만</td><td class="num">1,181만</td><td class="num">1,771만</td><td class="num">1,955만</td></tr>
  <tr><td>4,000만</td><td class="num">2,451만</td><td class="num">981만</td><td class="num">1,471만</td><td class="num">1,755만</td></tr>
  <tr><td><b>4,500만 (초월 가정)</b></td><td class="num"><b>2,201만</b></td><td class="num"><b>880만</b></td><td class="num"><b>1,321만</b></td><td class="num"><b>1,655만</b></td></tr>
  <tr><td>5,000만</td><td class="num">1,951만</td><td class="num">781만</td><td class="num">1,171만</td><td class="num">1,555만</td></tr>
  <tr><td>5,500만</td><td class="num">1,701만</td><td class="num">681만</td><td class="num">1,021만</td><td class="num">1,455만</td></tr>
  </table></div>
  <p style="margin:14px 0 8px"><b>광고비가 1,000만 더 나가면 이렇게 나눠집니다.</b></p>
  <div class="wrapx"><table>
  <tr><th></th><th>부담</th><th>비율</th><th>광고 집행 권한</th></tr>
  <tr><td>초월스토리</td><td class="num">−500만</td><td class="num">50%</td><td>있음</td></tr>
  <tr><td><b>가을 대표님</b></td><td class="num"><b>−300만</b></td><td class="num"><b>30%</b></td><td><b>없음</b></td></tr>
  <tr><td>루크님</td><td class="num">−200만</td><td class="num">20%</td><td>없음</td></tr>
  </table></div>
  <div class="note"><b>루크님 자리는 구조적으로 단단합니다.</b> 8% 774만은 광고비가 어떻게 되든 그대로 들어옵니다. 광고비에 노출된 건 4를 받는 부분뿐이라 <b>전체 리스크의 20%만 지십니다.</b> 반대로 <b>가을 대표님은 30%를 지는데 광고에 아무 권한이 없습니다.</b> 이건 미리 말해 두셔야 할 부분입니다.</div>
</div>

<h2>손익분기 18명 — 이게 이 구조의 급소입니다</h2>
<div class="card red">
  <p style="margin:0 0 10px">광고비 4,500만을 먼저 태우고 나서 나눕니다. 그래서 인원이 줄 때 <b>누가 먼저 0이 되는지가 순서로 정해져 있습니다.</b></p>
  <div class="wrapx"><table>
  <tr><th>인원</th><th>매출</th><th>순수익</th><th>5:5 몫</th><th>가을 실수령</th><th>루크 합계</th></tr>
  <tr><td>36명</td><td class="num">1억 80만</td><td class="num">4,403만</td><td class="num">2,201만</td><td class="num">1,321만</td><td class="num">1,655만</td></tr>
  <tr><td>30명</td><td class="num">8,400만</td><td class="num">2,919만</td><td class="num">1,459만</td><td class="num">876만</td><td class="num">1,229만</td></tr>
  <tr><td>24명</td><td class="num">6,720만</td><td class="num">1,435만</td><td class="num">718만</td><td class="num">431만</td><td class="num">803만</td></tr>
  <tr><td><b>18명</b></td><td class="num">5,040만</td><td class="num"><b>0원</b></td><td class="num"><b>0원</b></td><td class="num"><b>0원</b></td><td class="num"><b>387만</b></td></tr>
  <tr><td>12명</td><td class="num">3,360만</td><td class="num">−1,532만</td><td class="num">적자</td><td class="num">0원</td><td class="num">258만</td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>손익분기가 18명입니다.</b> 그 아래로는 강사도 채널도 0원이고 <b>루크님만 8%를 받습니다.</b> 그런데 같은 회의에서 루크님이 "얘는 진짜 3% 전환율만 하더라도"라고 하셨고, 과거 기록(DB 3,000개 → 라이브 유입 18~20% → 전환 3%)으로 계산하면 <b>16~18명</b> — <b>정확히 손익분기 지점</b>입니다.</p>
  <div class="note"><b>초월스토리의 2,200만은 전환율 10%가 그대로 맞았을 때의 숫자이고, 과거 실적대로 가면 0원입니다. 가운데가 거의 없습니다.</b> 24명이어도 가을 대표님 실수령은 431만입니다. 이 구조에서 가장 큰 변수는 인원 자체가 아니라 <b>광고비를 먼저 태운다는 순서</b>입니다 — 광고비가 뒤에 있으면 손실을 나눠 지지만, 앞에 있으면 광고비가 다 채워진 뒤에야 사람 몫이 생깁니다.</div>
</div>

<h2>그래서 물어볼 것과 말할 것</h2>
<div class="card accent">
  <p style="margin:0 0 10px"><b>초월스토리에</b></p>
  <ul class="list">
    <li><div class="t">광고비 4,500만이 맞나 — 본인 입으로 확인</div><div class="m">역산한 값이니 확인이 필요합니다. "2,200만이면 광고를 4,500만 정도 보시는 거죠?" 한 줄로 끝납니다</div></li>
    <li><div class="t">광고비 상한을 정할 수 있나</div><div class="m">상한이 없으면 가을 대표님과 루크님 몫이 집행하는 쪽 판단에 그대로 노출됩니다. <b>상한선 한 줄이 정산 열람권보다 실질적입니다</b></div></li>
    <li><div class="t">ROAS가 2.24 아래로 떨어지면 멈추는 기준이 있나</div><div class="m">지금은 '2회 후 종료'만 있고 <b>한 회차 안에서 멈추는 기준이 없습니다.</b> 그 안에서 광고비가 다 타면 아무도 못 받습니다</div></li>
    <li class="big"><div class="t">이 예산을 전환율 10%로 짰나, 과거 3%로 짰나</div><div class="m">10%로 짰다면 4,500만은 낙관 가정 위에 세운 예산입니다. 3%였다면 애초에 이 예산이 나올 수 없습니다 — <b>어느 쪽이냐가 가을 대표님께 할 말을 결정합니다</b></div></li>
  </ul>
  <p style="margin:14px 0 10px"><b>가을 대표님께</b></p>
  <ul class="list">
    <li><div class="t">2,200만은 전환율 10%가 맞았을 때의 숫자</div><div class="m">36명이면 2,201만, 18명이면 0원입니다. 중간이 거의 없습니다</div></li>
    <li class="big"><div class="t">광고비 리스크의 30%를 지는데 권한이 없다</div><div class="m">0원이 나온 뒤에 설명하는 것보다 지금 말하는 게 훨씬 쉽습니다. 그 자리에서 <b>루크님은 8%로 보호받고 가을 대표님은 안 그렇다는 사실</b>도 같이 드러나니, 먼저 꺼내시는 편이 낫습니다</div></li>
  </ul>
  <div class="note"><b>바닥을 깔아 두는 방법이 있습니다 — 최소 보장액.</b> 인원과 무관하게 강사에게 500만을 보장하고 그 이상은 5:5로 가는 식입니다. 광고 집행 권한이 초월스토리에 있으니 <b>바닥을 깔 책임도 그쪽에 있다</b>고 말할 근거가 됩니다. 가을 대표님이 첫 강사이고 성과자 영상 4편까지 겸하기로 돼 있으니 요구할 명분은 충분합니다. 이게 들어가면 6:4를 공개로 돌리기도 쉬워집니다 — <b>루크님이 가을 대표님 쪽 바닥을 받아내 준 사람이 되니까요.</b></div>
</div>

<h2>그래서 10/22 전에 닫을 다섯 칸</h2>
<div class="card">
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">2,200만의 계산식 — 비용을 무엇으로 5,600만 잡았는지</div><div class="m">여기가 루크님 4의 크기를 결정합니다. 비용 가정이 과했다면 880만이 1,590만이 됩니다</div></li>
    <li><span class="tag p0">2</span><div class="t">8%를 초월스토리 비용으로 부담하는지 — 446만</div><div class="m">계약서 한 줄. 지금 '그렇게 해주셔도 됩니다'로 열려 있습니다</div></li>
    <li><span class="tag p0">3</span><div class="t">'다 차감'의 항목 목록</div><div class="m">광고비·PG·PD 인건비·제작비·CRM 중 무엇이 들어가고 누가 부담하는가. 5:5는 비율이고 <b>분모를 정하는 것이 실제 계약</b>입니다</div></li>
    <li><span class="tag p0">4</span><div class="t">광고비 상한과 중단 기준 — 역산값 4,500만</div><div class="m">이게 없으면 위 표의 어느 줄에 앉게 될지를 집행하는 쪽이 정합니다. <b>가을 대표님 최소 보장액도 여기서 같이</b></div></li>
    <li class="big"><span class="tag p0">5</span><div class="t">6:4를 숨길지, 공동 기획으로 공개할지</div><div class="m">금액 차이는 작고 리스크 차이는 큽니다. 10/22가 공개로 돌릴 수 있는 마지막 자리입니다 — 그 자리를 지나 계약서가 나오면 되돌리기 어렵습니다</div></li>
  </ul>
</div>

<h2>결론이 안 난 다섯 가지</h2>
<div class="card gold">
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">루크의 참여 범위 — 단순 플레이어인가, 공동 기획인가</div><div class="m">여기에 따라 수익 배분이 달라집니다. 10/22·10/29에 옵션 정리와 배분 초안을 만들기로 했습니다</div></li>
    <li><span class="tag p0">2</span><div class="t">상품 최종 확정</div><div class="m">289만 단일로 갈지, 1:1 컨설팅반을 넣을지, 목표 객단가는 얼마인지</div></li>
    <li><span class="tag done">3</span><div class="t">파일럿 강사 — <b>가을(정복녀) 대표님으로 정해졌습니다</b></div><div class="m">10/7 기준으로 가을 대표님이 초월스토리와 함께 <b>강의 기획에 들어갔습니다.</b> 후보 비교는 <a href="../pilot/">파일럿 강사 결정</a>에 남겨 두었습니다. 남은 것은 사람 고르기가 아니라 <b>성과 숫자 확보와 11~12월 일정 확정</b>(기한 10/11)입니다</div></li>
    <li><span class="tag p1">4</span><div class="t">운영 부담</div><div class="m">강사가 늘면 단톡방·커뮤니케이션이 같이 늘어납니다. PD 위임 기준과 강사에게 기획 의도를 전달하는 방식을 정해야 합니다</div></li>
    <li><span class="tag p1">5</span><div class="t">퍼널이 안 먹힐 때의 대비가 없다</div><div class="m">전환율이 떨어졌을 때 쓸 대체 퍼널·A/B 로드맵이 비어 있습니다</div></li>
  </ul>
</div>

<h2>날짜가 잡힌 것</h2>
<div class="card wrapx">
<table>
<tr><th>날짜</th><th>할 일</th><th>누가</th></tr>
<tr><td>10/17</td><td>채널별 리드 소스 태깅 · UTM 표준화</td><td>초월스토리</td></tr>
<tr><td>10/19·10/25</td><td>PD 역할·권한 정의와 위임 기준</td><td>초월스토리</td></tr>
<tr><td>10/20</td><td>5주 런칭 캘린더 + 정규 4회·보너스 1회 편성표</td><td>초월스토리</td></tr>
<tr><td>10/20</td><td>라이브 단계별(등록→참여→체류→구매) 지표 정의·리포트 템플릿</td><td>초월스토리</td></tr>
<tr><td>10/21·10/23</td><td>단톡방 운영 프로토콜 · 파일럿 2회 성과 기준과 종료 조건 문서화</td><td>초월스토리</td></tr>
<tr><td>10/22·10/29</td><td><b>협업 모델 옵션(플레이어 vs 공동 빌드업) + 수익 배분 초안</b></td><td>루크·초월스토리</td></tr>
<tr><td>10/24</td><td>메타·구글애즈 캠페인 설계 + 라이브 모객 400~600명 KPI</td><td>초월스토리</td></tr>
<tr><td>10월 말~11월 초</td><td>출연자 1명 포함 촬영 기획안 전달</td><td>초월스토리</td></tr>
<tr><td>11월 초</td><td>첫 촬영 <span class="tag">담당 미지정</span></td><td>—</td></tr>
<tr><td>11/8</td><td>라이브 시청자 코호트(400/600/1000명)별 전환율 비교</td><td>초월스토리</td></tr>
<tr><td>12월 초</td><td>라이브 방송 <span class="tag">잠정</span></td><td>—</td></tr>
<tr><td>상시</td><td>적합한 강사 소개 · 강의 기획 · PPT · 라이브 코칭 지원</td><td>루크</td></tr>
<tr><td>상시</td><td>유튜브·라이브 출연 성과자 섭외 (불가 시 초월스토리가 별도 준비)</td><td>루크</td></tr>
</table>
</div>

<h2>이게 왜 중요한가</h2>
<div class="card blue">
  <ul class="list">
    <li><div class="t">인베이더가 하던 역할이 초월스토리로 넘어가는 그림</div><div class="m">기수를 돌리고 사람을 모아주던 자리입니다. 다만 조건이 다릅니다 — 인베이더는 수취율 20%였고, 여기서는 루크가 <b>받는</b> 쪽(8%)에 더해 강사 5:5까지 들어갑니다</div></li>
    <li><div class="t">루크의 자리가 '강사'에서 '강사를 공급하는 사람'으로 바뀐다</div><div class="m">직접 가르치는 대신 강사를 소개하고 기획·PPT·코칭을 붙여 수수료를 받는 구조. 시간을 덜 쓰고 반복 가능하다는 점에서 <a href="../philosophy/">원크루에서 가르치는 구조</a>를 본인에게 적용하는 것이기도 합니다</div></li>
    <li><div class="t">10/25 무료 라이브가 이 계획의 리허설이 된다</div><div class="m">유튜브 라이브 → 단톡방 → 무료 이용권 동선을 12월 런칭 전에 한 번 돌려보는 자리입니다. 여기서 나온 유입률·단톡방 반응이 400~600명 목표의 근거가 됩니다</div></li>
    <li><div class="t">그래도 11~12월 건이다</div><div class="m">촬영 11월, 라이브 12월. <b>10~11월 현금은 여전히 원크루 전환과 마지막 기수</b>에서 나옵니다</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거: 10/6 17:22 메이븐·초월스토리 회의 녹음 — <b>2026-10-08에 48분 전사 225개 발화 전체를 재확인</b>했습니다. 확정 인용: 8% 기준은 "전체 매출의 PG 수수료만 제외하고 CRM이나 이런 운영비 다 포함 안하고 그냥 PG 수수료만 제외한 매출의 8%"(초월스토리 제안, 05:49·06:02) · "그 정산표에 그러면 8%는 그냥 광고비로 넣는 게 좋을 것 같아요"(초월스토리, 27:31)와 이에 대한 루크 "그렇게 해주셔도 됩니다"(27:43) · "강사분이랑은 그러면 5대5로 하면 좋겠죠?"(초월스토리, 27:24) · "1억 기준으로 생각해볼까요… 2,200, 3200 정도 편차 될 것 같습니다 / 3200 너무 높게 잡은 것 같긴 한데"(초월스토리, 40:28~42:20) · "전환율을 10% 기준으로 잡아도 될까요… 최소한 30명에서 40명은 나오고"(초월스토리, 28:16) · "얘는 진짜 3% 전환율만 하더라도"(루크, 24:14) · "네 프로젝트 289만원으로 해야 될 것 같긴 해요… 단일 프로젝트로 가도 될 것 같긴 해요"(초월스토리, 41:56). <b>녹음에 없는 것</b>: 광고비 비율, PG 요율, '6대4'라는 표현(같은 날 16:30 촬영 녹음 42분·15:00 신정현 녹음에도 없음). 6:4는 2026-10-08 루크 구두가 출처입니다 — <b>가을 대표님 6 : 루크 4</b>, 기준은 가을 대표님 몫 약 2,200만이며 <b>루크님과 가을 대표님 사이의 별도 계약으로 초월스토리는 모르는 내용</b>입니다. 2,200만의 산출 근거는 초월스토리가 회의에서 설명하지 않았습니다. 위 표의 금액은 2026-10-08 루크가 제시한 가정(280만·36명·PG 4%)으로 클로드가 계산한 <b>계획값이며 실적이 아닙니다.</b> 광고비 약 4,500만은 초월스토리의 강사 제시액 2,200만에서 역산한 값으로 <b>초월스토리가 확인한 숫자가 아닙니다.</b> 계약 조건은 구두 합의 단계이며 문서화 전입니다. 표의 계산은 회의에 나온 수치(289만 · 8% · 5:5 · 30~40명)를 그대로 넣어 클로드가 맞춰본 것으로, 비용 항목이 확정되지 않아 실제와 다를 수 있습니다. 계약 조건은 구두 합의 단계이며 문서화 전입니다.</div>
"""

# ---------------------------------------------------------------- 파일럿 강사 결정
PILOT = """
<h1>파일럿 강사 — 누구로 갈 것인가</h1>
<div class="card accent" style="margin-bottom:14px"><p style="margin:0"><span class="tag done">결정</span> <b>10/7 — 가을(정복녀) 대표님으로 정해졌습니다.</b> 초월스토리와 함께 강의 기획에 들어갔습니다. 아래 비교는 왜 이 결정이 맞는지의 근거로 남겨 둡니다. 다음 할 일은 <b>성과 숫자 확보와 11~12월 일정 확인</b>(기한 10/11), 그리고 <a href="../chowol/">40명 기준 수익 배분</a> 정리입니다.</p></div>
<p class="note">후보는 두 분이었습니다 — <b>가을(정복녀) 대표님</b>(40대 주부·원크루) 또는 <b>뿌요(최근영)</b>(30대 중후반). <a href="../chowol/">초월스토리 협업</a>에서 결론이 안 난 다섯 가지 중 3번이고, <b>12월 초 라이브를 지키려면 가장 먼저 닫아야 하는 칸</b>입니다. 11월 초에 촬영이 들어가야 하니 실제로 남은 시간은 3주입니다.</p>

<h2>먼저, 이 자리가 요구하는 것 <small>회의에서 나온 조건 그대로</small></h2>
<div class="card accent">
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">289만 원을 파는 얼굴</div><div class="m">단일 고가 상품입니다. 기능 설명이 아니라 <b>"저 사람처럼 되고 싶다"</b>가 전환을 만듭니다</div></li>
    <li><span class="tag p0">2</span><div class="t">초월스토리가 요청한 것은 '고연령 성과자'</div><div class="m">런칭 3주 전부터 고연령 성과자 영상 4편 + 성과 수강생 영상 4편. 타깃이 50~60대 비중이 높은 초보층이라 그렇습니다</div></li>
    <li><span class="tag p0">3</span><div class="t">11월 초 촬영 · 12월 초 라이브 4+1회</div><div class="m">촬영일·라이브 5회를 비울 수 있는 사람이어야 합니다. 주말 포함</div></li>
    <li><span class="tag p1">4</span><div class="t">콘텐츠를 혼자 만들 필요는 없다</div><div class="m">강의 기획·PPT·라이브 코칭은 루크가 붙입니다. 필요한 건 제작 능력보다 <b>서사와 카메라 앞에서의 신뢰</b></div></li>
    <li><span class="tag p1">5</span><div class="t">2회 시도 후 종료 조건이 붙은 자리</div><div class="m">성과가 미흡하면 협업을 종료합니다. 강사 본인에게도 리스크가 있는 자리라는 뜻입니다</div></li>
    <li><span class="tag p1">6</span><div class="t">보상은 2,200만~3,200만 (계산상 3,641만~4,855만)</div><div class="m">적은 돈이 아닙니다. 제안을 받는 쪽 입장에서도 <b>인생 계획이 흔들리는 금액</b>이라는 걸 전제해야 합니다</div></li>
  </ul>
</div>

<h2>두 분을 같은 기준에 올려보면</h2>
<div class="card wrapx">
<table>
<tr><th>기준</th><th>가을(정복녀) 대표님</th><th>뿌요 (최근영)</th></tr>
<tr><td>나이·배경</td><td>40대 · 주부 → 대표</td><td>30대 중후반</td></tr>
<tr><td>타깃(50~60대 초보)과의 거리</td><td><b>가깝다</b> — 주부에서 시작한 서사</td><td>멀다 — 세대가 한 칸 아래</td></tr>
<tr><td>루크와의 관계</td><td>원크루 수강생(고객)</td><td>조직 안의 실무자 (교육실장·3PL 운영)</td></tr>
<tr><td>성과 숫자 기록</td><td><span class="tag">기록에 없음</span></td><td>현재 수익 월 400만 미만 (9/11 상담)</td></tr>
<tr><td>성과의 출처</td><td>본인 사업 <span class="tag">확인 필요</span></td><td>상당 부분이 <b>루크 쪽 용역·코칭 보수</b></td></tr>
<tr><td>가르친 경험</td><td><span class="tag">기록에 없음</span></td><td>1:1 코칭·컨설팅 일 6건 수행 중 (강단 강의 이력은 없음)</td></tr>
<tr><td>카메라·채널</td><td><span class="tag">기록에 없음</span></td><td>짠테크 유튜브 제작 중 (1~3화, 루크가 대본)</td></tr>
<tr><td>11~12월 가용 시간</td><td><span class="tag">확인 필요</span></td><td><b>이미 꽉 차 있음</b> — 오전 스토어 3시간 + 코칭 10~12건 목표 + 발주 + 물류 안정화</td></tr>
<tr><td>본인 의향</td><td><span class="tag">확인 필요</span></td><td><b>강사 준비를 미루기로 함</b> — 단기 수입 확보 우선 (9/11 상담)</td></tr>
<tr><td>12월에 걸려 있는 것</td><td>없음</td><td><b>12/10 90일 결산 — 거취 결정</b></td></tr>
</table>
<div class="note">가을님 칸이 비어 있는 건 적합하지 않다는 뜻이 아니라, <b>아직 확인한 기록이 없다</b>는 뜻입니다. 플라우드에는 8/15 이후 가을·정복녀 이름의 녹음이 없습니다.</div>
</div>

<h2>가을 대표님 — 역할과 모양이 맞습니다</h2>
<div class="card blue">
  <ul class="list">
    <li><div class="t">주부 → 대표라는 서사 자체가 상품이다</div><div class="m">50~60대 초보에게 가장 세게 작동하는 문장은 숫자가 아니라 <b>"나와 비슷한 사람이 해냈다"</b>입니다. 289만 원짜리 결정을 움직이는 건 이쪽입니다</div></li>
    <li><div class="t">초월스토리가 요청한 '성과 수강생' 요건을 본인이 충족한다</div><div class="m">영상 4편을 따로 섭외할 필요 없이 강사가 그 역할을 겸합니다 — 촬영 리소스가 한 번에 줄어듭니다</div></li>
    <li><div class="t">원크루를 통과했으니 커리큘럼 언어를 이미 공유한다</div><div class="m">루크가 강의 기획·PPT·라이브 코칭을 붙이는 구조에서, 같은 말을 쓰는 사람과 붙는 게 3주 안에 가능한 유일한 조건입니다</div></li>
    <li><div class="t">성과의 출처가 본인 사업이다</div><div class="m">"이 방법으로 이렇게 됐다"가 성립합니다. 조직 내부에서 받은 보수가 성과로 보이면 라이브에서 가장 먼저 무너지는 지점이 이쪽입니다</div></li>
  </ul>
  <div class="note">다만 <b>확인된 성과 숫자가 아직 없습니다.</b> 아래 '확인 필요'를 채우기 전까지는 후보이지 확정이 아닙니다.</div>
</div>

<h2>뿌요 — 지금 올리면 네 가지가 걸립니다</h2>
<div class="card red">
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">본인이 강사를 미루겠다고 말했다</div><div class="m">9/11 상담에서 <b>"장기 목표인 강사 준비는 잠시 미루고 단기 수입 확보에 집중"</b>으로 정리했습니다. 의향이 반대 방향인 사람을 2회 실패 시 종료 조건이 붙은 자리에 세우는 건 순서가 뒤집힌 것입니다</div></li>
    <li><span class="tag p0">2</span><div class="t">12/10 거취 결정이 12월 초 라이브와 겹친다</div><div class="m">90일 결산으로 300만 달성 여부와 거취를 정하는 날입니다. <b>거취가 안 정해진 사람을 12월 상품의 얼굴로 세우면, 결산이 나쁘게 나올 때 상품까지 같이 흔들립니다</b></div></li>
    <li><span class="tag p0">3</span><div class="t">시간이 이미 없다</div><div class="m">오전 9~12시 스토어 운영 + 코칭 일 10~12건 목표 + 금요일 발주 + 3PL 물류 안정화. 번아웃 관리가 이미 과제로 올라와 있는 상태에서 촬영·라이브 5회를 얹는 것입니다. <b>강사를 올리면 상담·물류 자리가 빕니다</b></div></li>
    <li><span class="tag p1">4</span><div class="t">서사가 타깃과 어긋난다</div><div class="m">30대 중후반이고, 만들고 있는 채널은 <b>짠테크(절약)</b>입니다. 셀러 교육 타깃과 다른 결이라 자산으로 합산되지 않습니다. 또 본인이 자기 홍보 성격의 업무에 거부감이 있다고 말한 기록이 있어 라이브 판매석과 상성이 좋지 않습니다</div></li>
  </ul>
  <div class="note">뿌요가 부족하다는 뜻이 아닙니다. 코칭을 실제로 하루 6건 돌리는 사람은 흔하지 않고, 그건 <b>다른 자리의 강점</b>입니다 — 아래를 보세요.</div>
</div>

<h2>그래서 — 둘 중 하나를 고르는 문제가 아닙니다</h2>
<div class="card gold">
  <p style="margin:0 0 10px">이 런칭에는 자리가 두 개 있습니다. 같은 사람에게 둘을 다 맡기려다 선택이 막힌 것일 수 있습니다.</p>
  <div class="wrapx"><table>
  <tr><th>자리</th><th>필요한 것</th><th>맞는 사람</th></tr>
  <tr><td><b>앞</b> — 라이브에서 289만을 파는 강사</td><td>서사 · 권위 · 카메라 신뢰 · 타깃과의 거리</td><td class="num">가을 대표님</td></tr>
  <tr><td><b>뒤</b> — 들어온 30~40명을 받는 상담·운영</td><td>세션 표준화 · 응대 톤 · 처리량</td><td class="num">뿌요 (이미 하는 일)</td></tr>
  </table></div>
  <p class="note" style="margin-top:10px">뿌요를 앞으로 올리면 뒤가 비고, 그 자리를 또 채워야 합니다. 반대로 가을님을 앞에 세우면 <b>두 사람이 각자 잘하는 자리에 그대로 있습니다.</b> 2회 종료 조건이 붙은 자리에 조직 내부 인력을 올리지 않는 것도 리스크 관리로 맞습니다 — 실패하면 강사 한 명이 아니라 운영 인력까지 같이 잃습니다.</p>
</div>

<h2>권고 <small>조건부</small></h2>
<div class="card accent">
  <p style="font-size:17px;font-family:'Gowun Dodum',sans-serif;margin:0 0 8px"><b>가을 대표님으로 가되, 아래 네 가지를 확인한 다음에 확정하세요.</b></p>
  <ol class="tl" style="margin-top:6px">
    <li><div class="d">이번 주</div><div class="t">성과 숫자를 받는다</div><div class="d">월 매출·순수익·시작 시점·판매 품목. 라이브에서 쓸 수 있는 숫자가 하나라도 나와야 강사가 성립합니다. 없으면 후보에서 내려야 합니다</div></li>
    <li><div class="d">이번 주</div><div class="t">본인 의향과 11~12월 일정을 확인한다</div><div class="d">촬영 1일 + 라이브 5회(주말 포함)를 비울 수 있는지. 주부시라면 가족 일정이 실제 제약입니다 — 금액보다 이걸 먼저 묻는 게 맞습니다</div></li>
    <li><div class="d">이번 주</div><div class="t">카메라 앞에 한 번 세워본다</div><div class="d">10/25 무료 라이브가 리허설입니다. 게스트로 10분만 붙여보면 3주 뒤 촬영에서 알게 될 것을 지금 알 수 있습니다</div></li>
    <li class="big"><div class="d">계약 전</div><div class="t">실패했을 때 원크루 관계는 분리한다</div><div class="d">본인의 고객을 2회 종료 조건이 붙은 자리에 세우는 것입니다. <b>"강사 협업이 끝나도 원크루 관계는 그대로"</b>를 먼저 말로 못 박아야 합니다. 이걸 안 하면 실패 시 수강생 한 명과 평판을 같이 잃습니다</div></li>
  </ol>
</div>

<h2>같이 짚어야 할 것</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">40대는 초월스토리가 말한 '고연령'이 아닐 수 있다</div><div class="m">타깃이 50~60대라면 고연령 성과자 영상 4편은 <b>별도로</b> 필요합니다. 원크루에 박태경·최은봉 대표님이 있지만 연령은 기록에 없습니다 — 강사와 별개로 영상 출연자 명단을 따로 만드는 게 맞습니다</li>
    <li><div class="t">강사에게 제시할 금액을 먼저 확정하라</div><div class="m">제시값 2,200만~3,200만과 계산값 3,641만~4,855만이 1,400~1,600만 차이 납니다 (<a href="../chowol/">근거</a>). <b>비용 항목 목록을 못 박기 전에 사람에게 숫자를 말하면 안 됩니다</b> — 나중에 내리는 건 불가능합니다</div></li>
    <li><div class="t">2개월 준비 기간 옵션을 쓸 수 있다</div><div class="m">회의에서 "역량이 부족하면 최소 2개월 준비 기간을 주면 프로그램 개발까지 지원"하기로 했습니다. 가을님이 숫자는 좋은데 전달이 약하다면, <b>12월을 밀고 2개월 붙이는 선택</b>이 열려 있습니다. 12월 날짜를 지키려고 사람을 억지로 맞출 필요는 없습니다</div></li>
    <li><div class="t">뿌요 거취 결정은 이것과 별개로 이번 주에 닫아야 한다</div><div class="m">강사로 안 가더라도 역할·수익 구조는 여전히 미결입니다 (<a href="../maven/">10/6 회의</a>). 12/10 결산 전에 정리해 두면 그날 선택지가 넓어집니다</div></li>
  </ul>
</div>

<h2>확인 필요 <small>가을 대표님 — 기록이 비어 있는 칸</small></h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">성함 표기</div><div class="m">'가을'이 활동명인지, '정복녀'가 본명인지. 영상·포스터·계약서에 들어갈 표기를 먼저 정해야 합니다</div></li>
    <li><div class="t">원크루 진행 상황</div><div class="m">몇 회차까지 왔는지, 상담 기록이 어디에 있는지. 플라우드에 8/15 이후 녹음이 없습니다</div></li>
    <li><div class="t">사업 내용과 성과</div><div class="m">업종·품목·시작 시점·월 매출·순수익. '대표님'의 사업체 형태(개인/법인)도</div></li>
    <li><div class="t">말하는 사람인지</div><div class="m">강의·발표·라이브·영상 경험. 없어도 되지만 그러면 준비 기간이 필요합니다</div></li>
    <li><div class="t">보유 채널</div><div class="m">유튜브·인스타·블로그 유무와 규모. 있으면 런칭 퍼널에 그대로 더해집니다</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거: 10/6 17:22 메이븐·초월스토리 회의 녹음(강사 조건·2회 종료·2개월 준비·고연령 성과자 영상 4편) · 9/11 상담 녹음 최근영(뿌요) 63분(월 400만 미만·시급 2만·코칭 일 6건→10~12건·강사 준비 보류·오전 9~12시 스토어·자기 홍보 거부감) · 9/17 [뿌요] 운영 최적화 노트(교육실장 직함·컨설팅 40분 표준) · 프로젝트 일정표(12/10 뿌요 90일 결산·거취 결정, 짠테크 유튜브 1~3화). <b>가을(정복녀) 대표님에 관한 내용은 10/7 루크 구두 2줄(40대 주부·원크루 대표)이 전부이며, 플라우드 2026-08-15 이후 녹음·기존 페이지에서 해당 이름을 찾지 못했습니다.</b> 위 '맞는 이유'는 그 두 줄에서 도출한 판단이며 확인된 사실이 아닙니다.</div>
"""

# ---------------------------------------------------------------- 법인 사업장 이전 신고
RELOCATION = """
<h1>10/16 등기 — 등기부 확인 끝</h1>
<p class="note">2026-10-07 열람한 등기사항전부증명서(말소사항 포함) 기준으로 다시 썼습니다. 추측이 아니라 <b>등기부에 적힌 그대로</b>입니다. 전략 판단은 <a href="../corp/">힐링디어스 → 셀러들의 수다</a>에 있습니다.</p>
<div class="card gold" style="margin-bottom:14px"><p style="margin:0"><b>기한이 10/16(금)으로 하루 늦춰졌습니다.</b> 이 페이지는 이전일을 10/1로 보고 10/15라고 적었는데, 사무실 시설사용 계약서의 계약기간이 <b>2026년 10월 2일</b>부터였습니다. 그래서 상법 제182조 2주 기한은 <b>10월 16일(금)</b>입니다. 아래 10/15 표기는 전부 10/16으로 읽으세요. 서류는 <a href="../registry-forms/"><b>등기 서류 — 다 만들어 뒀습니다</b></a>에 완성본이 있고, 법무사 대신 셀프로 가도 되게 7장 전부 작성해 뒀습니다.</p></div>

<h2>10/7 구리세무서 문자 — 거부가 아니라 순서입니다</h2>
<div class="card red">
  <p style="margin:0 0 10px">구리세무서 재산법인세과에서 <b>사업장 이전 신고가 취하될 예정</b>이라는 문자가 왔습니다. 사유는 <b>"법인등기상 사업장 소재지와 이전된 소재지 상이"</b>입니다.</p>
  <p style="margin:0 0 10px">신고가 잘못된 게 아니라 <b>순서가 뒤바뀐 것</b>입니다. 법인은 등기부상 본점이 기준이라, 등기를 안 고친 채로 세무서에 새 주소를 내면 두 주소가 안 맞아서 받아주지 않습니다. 등기부상 본점은 아직 <b>갈매순환로 188 스칸센</b>으로 돼 있습니다.</p>
  <p style="margin:0"><b>순서는 등기 → 등기사항전부증명서 발급 → 사업자등록 정정 재신청입니다.</b> 등기만 끝내면 자동으로 풀립니다. 사업자등록 정정에는 법정 기한이 없으니 취하돼도 과태료는 없습니다.</p>
  <div class="note">덕분에 확인된 것 하나 — <b>세무서에 이미 새 주소를 내셨다는 건 주소가 정해졌다는 뜻</b>입니다. 등기도 <b>세무서에 낸 그 주소 그대로</b> 넣으셔야 합니다. 다르면 같은 사유로 또 반려됩니다.</div>
</div>

<h2>순서 재확인 — 등기가 먼저가 맞습니다</h2>
<div class="card blue">
  <p style="margin:0 0 10px">10/7에 따로 확인했습니다. 두 곳의 안내가 같은 순서를 말합니다.</p>
  <ol class="tl" style="margin-top:6px">
    <li><div class="t">이사 결정서 (이사 1명이라 이사회 불요)</div></li>
    <li><div class="t">본점이전등기 신청 + 등록면허세 납부</div></li>
    <li><div class="t">등기 완료 후 <b>변경된 등기사항전부증명서 발급</b></div></li>
    <li class="big"><div class="t">그 증명서를 첨부해 사업자등록 정정 신고</div></li>
  </ol>
  <p style="margin:12px 0 0"><b>이유는 서류 하나입니다.</b> 법인의 사업자등록 정정에는 <b>변경된 법인등기부등본이 필수 첨부</b>입니다. 그 서류는 등기가 끝나야 나옵니다. 그래서 등기를 건너뛰고 세무서에 먼저 가면 낼 서류가 없고, 등기부 주소와 신고 주소가 달라 10/7에 받으신 것 같은 사유로 막힙니다.</p>
  <div class="note">참고로 같은 구리시 안이면 <b>관내이전</b>이라 정관 변경이 필요 없고 등기소도 한 곳입니다. 관할이 바뀌는 관외이전이었다면 주주총회 특별결의까지 필요했을 겁니다.</div>
</div>

<h2>그래서 등기를 10/15보다 당기세요</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">등기는 접수 즉시 끝나지 않습니다</div><div class="m">접수 후 완료까지 며칠 걸리고, 그다음에 등기사항전부증명서를 떼서 세무서에 다시 내야 합니다. 10/15에 아슬아슬하게 접수하면 세무서 재신청이 더 밀립니다</div></li>
    <li><div class="t">세무서에 전화 한 통 해두세요</div><div class="m">"법인등기 변경을 진행 중이고, 완료되면 바로 재신청하겠다"고 담당자에게 알려두면 됩니다. 취하는 어차피 되지만 사정이 기록에 남습니다</div></li>
    <li class="big"><div class="t">법무사에게 이 문자를 그대로 보여주세요</div><div class="m">세무서가 이미 한 번 막았다는 건 <b>급하다는 근거</b>입니다. 일정을 앞당겨 달라고 말하기 좋습니다</div></li>
  </ul>
</div>

<h2>걱정했던 두 가지 — 둘 다 괜찮습니다</h2>
<div class="card blue">
  <ul class="list">
    <li><div class="t">중임등기, 이미 하셨습니다</div><div class="m">사내이사와 감사 모두 <b>2025년 3월 16일 중임, 3월 24일 등기</b>. 만료일(3/16)로부터 8일 만에 접수하셨으니 2주 기한도 지켰습니다. <b>다음 만료는 2028년 3월 16일</b>이라 한참 남았습니다</div></li>
    <li><div class="t">해산간주도 위험 없습니다</div><div class="m">최후 등기가 <b>2025년 3월 24일</b>이라 5년이 되는 건 2030년입니다. 제가 "최후 등기가 설립등기일 수 있다"고 했던 건 틀렸습니다</div></li>
  </ul>
  <div class="note">받으셨다는 임원 임기 안내는 <b>2025년 3월 중임 때의 안내</b>였을 가능성이 높습니다. 그래서 기억에 남으신 것 같습니다.</div>
</div>

<h2>그래서 10/15에 꼭 해야 하는 건 하나입니다</h2>
<div class="card red">
  <p style="font-size:18px;font-family:'Gowun Dodum',sans-serif;margin:0 0 8px"><b>본점이전등기 — 10월 15일(목)까지</b></p>
  <p style="margin:0">등기부상 본점은 아직 <b>경기도 구리시 갈매순환로 188, 제7층(갈매동, 힐스테이트 갈매역 스칸센)</b>입니다. 2023년 12월 1일 변경, 12월 12일 등기된 주소고, 그 사무실에서 10/1에 나오셨으니 이전등기 대상입니다.</p>
  <div class="note">같은 구리시 안으로 옮기셨고 정관의 본점 조항이 '경기도 구리시'로만 적혀 있다면 정관 변경이 필요 없고, 이사가 1명이라 <b>이사 결정서</b>로 처리됩니다. 공과금은 142,000원.</div>
</div>

<h2>등기부에서 새로 보인 것 — 다섯 가지</h2>
<div class="card gold">
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">수권주식 200주를 <b>전부 발행</b>한 상태입니다</div><div class="m">"발행할 주식의 총수 200주"인데 "발행주식의 총수"도 200주입니다. <b>지금 상태로는 신주를 한 주도 더 못 찍습니다.</b> 지분을 증자로 주시려면 정관을 고쳐 수권주식 수부터 늘려야 합니다 — 주주총회 특별결의가 필요하니 10/15 등기에 묶을 수 있습니다</div></li>

    <li><span class="tag p0">2</span><div class="t">목적에 <b>교육업·창고업·소프트웨어</b>가 없습니다</div><div class="m">반대로 <b>부동산 매매업 및 임대업은 이미 들어 있습니다</b> — 꼬마빌딩용으로 따로 추가할 필요가 없습니다. 전자상거래 및 통신판매업도 있습니다. 셀러들의 수다로 가시려면 <b>교육서비스업 · 창고업·물류대행업 · 소프트웨어 개발 및 공급업</b> 정도를 넣으세요</div></li>

    <li><span class="tag p1">3</span><div class="t">자본금이 <b>100만 원</b>입니다 (200주 × 5,000원)</div><div class="m">꼬마빌딩을 사고 대출을 받을 법인 치고는 작습니다. 심사에서 불리하게 볼 수 있어서, 증자는 지분 문제와 별개로 한 번 생각해 보실 거리입니다. 참고로 <b>51 / 26 / 23은 200주 기준 102주 / 52주 / 46주</b>로 정확히 떨어집니다</div></li>

    <li><span class="tag p1">4</span><div class="t">공고방법이 <b>"수원시 내에서 발행하는 일간 경기신문"</b>입니다</div><div class="m">본점은 구리인데 공고는 수원 신문으로 되어 있습니다. 설립 때 서식 그대로 간 것 같습니다. 나중에 증자·합병 같은 걸 하면 <b>실제로 신문에 광고를 내야 하고 비용이 듭니다.</b> 이번에 <b>"회사 인터넷 홈페이지에 게재한다"</b>로 바꿔두면 그 비용이 사라집니다 — 정관 변경 사항이라 어차피 여는 주주총회에 같이 올리면 됩니다</div></li>

    <li><span class="tag p1">5</span><div class="t">대표이사 주소가 2024년 4월에 변경 등기돼 있습니다</div><div class="m">그 뒤로 이사하셨다면 그것도 2주 내 변경등기 대상입니다. <b>지금 사시는 곳과 같은지</b>만 확인하세요 — 다르면 이것도 밀려 있는 겁니다</div></li>
  </ul>
</div>

<h2>이번 등기 최종 체크리스트</h2>
<div class="card wrapx">
<table>
<tr><th></th><th>항목</th><th>정관 변경</th><th>판단</th></tr>
<tr><td class="num">1</td><td><b>본점 이전</b></td><td>같은 시면 불필요</td><td class="num"><b>10/15까지 필수</b></td></tr>
<tr><td class="num">2</td><td><b>상호 변경</b> (셀러들의 수다)</td><td>필요</td><td class="num">같이 권장</td></tr>
<tr><td class="num">3</td><td><b>사업목적 추가</b> (교육·창고·소프트웨어)</td><td>필요</td><td class="num">같이 권장</td></tr>
<tr><td class="num">4</td><td><b>수권주식 수 증가</b></td><td>필요</td><td class="num">증자로 가실 거면 같이</td></tr>
<tr><td class="num">5</td><td><b>공고방법 변경</b> (홈페이지)</td><td>필요</td><td class="num">같이 하면 공짜</td></tr>
<tr><td class="num">—</td><td>임원 중임</td><td>—</td><td class="num"><b>이미 완료</b> (2028-03까지)</td></tr>
<tr><td class="num">—</td><td>신정현님 임원 선임</td><td>불필요</td><td class="num">세무사 확인 후 별도</td></tr>
<tr><td class="num">—</td><td>지분 51/26/23</td><td>—</td><td class="num">등기 아님 (주주명부)</td></tr>
</table>
<div class="note">2~5는 전부 <b>정관 변경</b>이라 주주총회 특별결의가 필요한데, 루크님이 100% 주주시라 <b>서면결의 한 장</b>으로 끝납니다. 어차피 여는 결의에 항목만 늘리는 거라 추가 부담이 거의 없습니다. 한 신청서로 묶을 때 등록면허세가 어떻게 계산되는지만 법무사에게 확인하세요.</div>
</div>

<h2>영문 상호도 같이 보세요</h2>
<div class="card">
  <p style="margin:0">등기부에 영문 상호가 <b>HEALING THE EARTH Co.,Ltd.</b>로 올라가 있습니다. 한글 상호를 '셀러들의 수다'로 바꾸시면 <b>영문도 같이 정하셔야</b> 합니다 — 안 바꾸면 한글과 영문이 전혀 다른 회사처럼 남습니다.</p>
</div>

<h2>지분은 여전히 등기 사항이 아닙니다</h2>
<div class="card blue wrapx">
<table>
<tr><th></th><th>주식 양도</th><th>신주발행(증자)</th></tr>
<tr><td>돈이 가는 곳</td><td class="num">루크 개인</td><td class="num"><b>법인</b></td></tr>
<tr><td>등기</td><td class="num">불필요</td><td class="num"><b>필요</b></td></tr>
<tr><td>선행 조건</td><td class="num">없음</td><td class="num"><b>수권주식 증가(정관 변경)</b></td></tr>
<tr><td>세금</td><td class="num">양도소득세 + 증권거래세</td><td class="num">등록면허세 (5년 내면 3배 중과)</td></tr>
</table>
<div class="note">양도로 가시면 루크님 200주 중 <b>52주를 신정현님께, 46주를 제3자에게</b> 넘기면 51 / 26 / 23이 됩니다. 증자로 가시면 수권주식부터 늘려야 하니 10/15 등기에 4번 항목이 들어갑니다.</div>
</div>

<h2>등기 말고 같이</h2>
<div class="card wrapx">
<table>
<tr><th>무엇</th><th>어디</th><th>기한</th></tr>
<tr><td><b>사업자등록 정정</b></td><td>세무서 / 홈택스</td><td class="num">지체 없이 (등기 직후)</td></tr>
<tr><td>4대보험 소재지 변경</td><td>공단</td><td class="num">해당 없음 <span class="tag">직원·유급임원 없음</span></td></tr>
<tr><td>등록면허세</td><td>관할 지자체</td><td class="num">등기 신청 시</td></tr>
<tr><td>주소·상호 교체</td><td>세금계산서·법인 통장·카드·거래처</td><td class="num">상호까지 바뀌니 함께</td></tr>
</table>
</div>

<h2>남은 확인 필요</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">정관의 본점 조항이 '경기도 구리시'까지만인지</div><div class="m">번지까지 적혀 있으면 같은 시 안이어도 정관 변경이 필요합니다</div></li>
    <li><div class="t">새 본점 주소 확정</div><div class="m">구리 시내 비상주 사무실</div></li>
    <li><div class="t">대표이사 현재 거주지가 등기부와 같은지</div></li>
    <li><div class="t">구리 관할에 '셀러들의 수다' 동일 상호가 있는지</div><div class="m">관할은 의정부지방법원 남양주지원 등기과입니다</div></li>
    <li><div class="t">지분을 양도로 줄지 증자로 줄지</div><div class="m">증자면 10/15 등기에 수권주식 증가가 들어갑니다</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거: 2026-10-07 확인 — 법인 사업장 이전은 본점이전등기 → 등기 완료 후 등기부등본 재발급 → 그 등기부등본을 첨부해 사업자등록 정정 순서이며, 사업자등록 정정 시 변경된 법인등기부등본이 필수 첨부(스마트워킹스페이스 및 법인 주소변경 절차 안내 2건에서 동일 확인). 2026-10-07 열람한 힐링디어스 주식회사 등기사항전부증명서(말소사항 포함, 열람 700원) — 회사성립 2022-03-16 · 본점 경기도 구리시 갈매순환로 188 제7층(2023-12-01 변경, 2023-12-12 등기) · 1주 금액 5,000원 · 발행할 주식의 총수 200주 · 발행주식의 총수 200주 · 자본금 100만 원 · 공고방법 수원시 내 발행 일간 경기신문 · 목적에 부동산 매매업 및 임대업, 전자상거래 및 통신판매업 포함(2023-01-09 다수 추가) · 사내이사·감사 2025-03-16 중임, 2025-03-24 등기 · 관할 의정부지방법원 남양주지원 등기과. 그 외: 상법 제182조(본점 이전등기 2주) · 상법 제383조(이사 임기 3년) · 상법 제520조의2(최후 등기 후 5년 해산간주) · 본점이전 공과금 142,000원(같은 관할). <b>여러 변경을 한 신청서로 묶을 때의 등록면허세 계산, 증자 등록면허세 세율은 확인하지 못했습니다 — 법무사 확인 후 진행하세요.</b></div>
"""
# ---------------------------------------------------------------- 등기부 열람 가이드
IROS = """
<h1>등기부 열람 — 클릭 순서</h1>
<p class="note">힐링디어스(주) 등기사항전부증명서를 인터넷등기소에서 직접 보는 방법입니다. <b>열람 700원, 5분이면 끝납니다.</b> 확인할 것은 세 가지 — 중임 기록 · 임원 취임일 · 최후 등기일. 왜 봐야 하는지는 <a href="../relocation/">10/15 등기 체크리스트</a>에 있습니다.</p>

<h2>시작하기 전에</h2>
<div class="card">
  <dl class="kv">
    <dt>주소</dt><dd><a href="https://www.iros.go.kr" target="_blank" rel="noopener"><b>www.iros.go.kr</b></a> — 대법원 인터넷등기소</dd>
    <dt>준비물</dt><dd>카드·계좌이체·휴대폰 결제 중 하나. <b>공동인증서는 없어도 됩니다</b></dd>
    <dt>법인등록번호</dt><dd>모르셔도 상호로 찾을 수 있습니다. 알고 계시면 더 빠릅니다 — <b>법인 사업자등록증</b>에 적혀 있습니다</dd>
    <dt>비용</dt><dd>열람 700원 / 발급 1,000원</dd>
  </dl>
</div>

<h2>화면 순서</h2>
<div class="card accent">
  <ol class="tl" style="margin-top:6px">
    <li><div class="d">1단계</div><div class="t">iros.go.kr 접속 → 상단 <b>[법인등기]</b> → <b>[열람/발급(출력)]</b></div><div class="d">부동산등기가 아니라 <b>법인등기</b>입니다. 메뉴가 나란히 있어서 헷갈리기 쉽습니다</div></li>

    <li><div class="d">2단계</div><div class="t">검색 조건 입력</div><div class="d">
      <b>관할등기소</b> — '전체'로 두세요 (구리 관할을 모르셔도 됩니다)<br>
      <b>법인구분</b> — 주식회사<br>
      <b>등기상태</b> — <b>살아있는 등기</b><br>
      <b>본지점구분</b> — 본점<br>
      <b>상호</b> — <b>힐링디어스</b> 입력 후 검색
    </div></li>

    <li><div class="d">3단계</div><div class="t">검색 결과에서 우리 회사 고르기</div><div class="d">같은 상호가 여러 개 뜰 수 있습니다. <b>본점 주소</b>를 보고 고르세요 — 등기부상으로는 아직 <b>경기도 구리시 갈매순환로 154 A408호</b>로 되어 있을 겁니다</div></li>

    <li class="big"><div class="d">4단계 — 여기가 핵심</div><div class="t">등기기록 유형에서 <b>'말소사항 포함'</b> 선택</div><div class="d">
      '전부'를 고르고, 그 안에서 <b>말소사항 포함</b>을 선택하세요.<br>
      <b>'현재 유효사항'만 고르면 과거 중임 기록이 안 보입니다.</b> 지금 확인하려는 게 바로 그 과거 기록이라, 여기서 잘못 고르면 헛수고가 됩니다
    </div></li>

    <li><div class="d">5단계</div><div class="t">주민등록번호 공개 여부 → <b>미공개</b></div><div class="d">본인 확인용이니 공개할 필요가 없습니다</div></li>

    <li><div class="d">6단계</div><div class="t">결제 → 화면에서 바로 열람</div><div class="d">열람 700원. 결제하면 바로 화면에 뜹니다</div></li>
  </ol>
</div>

<h2>열리면 세 군데를 보세요</h2>
<div class="card wrapx">
<table>
<tr><th>어디를</th><th>무엇을 찾나</th><th>어떻게 읽나</th></tr>
<tr><td><b>① 임원에 관한 사항</b></td><td>"사내이사 유믿음 2022년 3월 16일 취임" 밑에 <b>"○년 ○월 ○일 중임"</b>이 있는지</td><td><b>있으면</b> 그 날 + 3년이 다음 만료일 → 지금은 괜찮음<br><b>없으면</b> 2025-03경 만료 → 밀려 있음</td></tr>
<tr><td><b>② 같은 란의 감사</b></td><td>어머니 취임일과 중임 기록</td><td>감사는 임기 계산이 달라(상법 제410조) 이사와 만료일이 어긋납니다. 따로 보세요</td></tr>
<tr><td><b>③ 가장 아래 등기 날짜</b></td><td>마지막으로 등기한 날</td><td>이게 <b>해산간주 5년</b>의 기산점입니다. 2022-03-16(설립) 그대로면 2027년이 위험 구간</td></tr>
</table>
<div class="note">중임 기록은 보통 <b>취소선이 그어진 줄 바로 아래</b>에 새 줄로 나타납니다. 말소사항 포함으로 떼야 그 취소선 줄까지 보입니다.</div>
</div>

<h2>막히기 쉬운 곳</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">부동산등기 메뉴로 들어갔다</div><div class="m">상단에 [부동산등기]와 [법인등기]가 나란히 있습니다. <b>법인등기</b>로 들어가세요</div></li>
    <li><div class="t">검색 결과가 안 나온다</div><div class="m">상호를 '힐링디어스'까지만 넣어보세요. '(주)'나 '주식회사'를 붙이면 안 걸릴 수 있습니다. 그래도 안 되면 <b>법인등록번호</b>로 검색하세요 — 사업자등록증에 있습니다</div></li>
    <li><div class="t">'현재 유효사항'으로 떼버렸다</div><div class="m">과거 기록이 안 보입니다. 700원이 아깝지만 <b>말소사항 포함으로 다시 떼세요</b></div></li>
    <li><div class="t">법무사에게 줄 건데 열람으로 떼었다</div><div class="m">열람 화면에서 출력한 것은 <b>제출용으로 효력이 없습니다.</b> 제출하실 거면 발급 1,000원으로 다시 받으세요. 직접 보기만 할 거면 열람으로 충분합니다</div></li>
  </ul>
</div>

<h2>다 보시고 나면</h2>
<div class="card blue">
  <ul class="list">
    <li><div class="t">중임 기록이 있었다</div><div class="m">임원 쪽은 깨끗합니다. 10/15 등기는 <b>본점이전 + 상호변경 + 목적추가</b> 셋만 하면 됩니다</div></li>
    <li><div class="t">중임 기록이 없었다</div><div class="m">1년 반 밀려 있는 겁니다. <b>중임등기를 같이 넣으세요.</b> 어차피 상호·목적 때문에 주주총회를 여실 거라 결의를 한 번에 올리면 됩니다</div></li>
    <li class="big"><div class="t">최후 등기일이 2022-03-16 그대로였다</div><div class="m">해산간주 시계가 2027년 3월에 5년이 됩니다. <b>10/15 등기로 리셋되니 더더욱 미루면 안 됩니다</b></div></li>
  </ul>
  <div class="note">어느 경우든 화면을 캡처해서 법무사에게 보내시면 통화가 훨씬 빨라집니다. 받으셨다는 임원 임기 안내 우편물도 같이요.</div>
</div>

<div class="src" style="margin-top:14px">근거(2026-10-07 확인): 대법원 인터넷등기소 법인등기 열람·발급 절차(메뉴 [법인등기] → [열람/발급(출력)], 검색 조건으로 관할등기소·법인구분·등기상태·본지점구분·상호, 주민등록번호 공개 여부 선택, 열람 700원·발급 1,000원, 열람 화면 출력물은 제출용 효력 없음) · 상법 제383조(이사 임기 최대 3년) · 상법 제410조(감사 임기) · 상법 제520조의2(최후 등기 후 5년 해산간주). <b>화면 문구와 버튼 위치는 사이트 개편에 따라 달라질 수 있습니다.</b> 이 대화는 루크님 컴퓨터에 연결돼 있지 않아 제가 직접 열어서 보여드릴 수는 없었습니다.</div>
"""

# ---------------------------------------------------------------- 법인 서류와 등기 방식
VAULT = """
<h1>셀프 등기 · 정관 찾기 · 서류 보관</h1>
<p class="note">10/7에 주신 세 가지 질문에 대한 답입니다. 힐링디어스(주) 기준 — 자본금 100만 원, 주주 루크 100%, 이사 1명(대표이사), 감사 1명, 관할 의정부지방법원 남양주지원 등기과. 저는 법무사가 아닙니다.</p>

<h2>① 혼자 할까, 법무사를 쓸까</h2>
<div class="card accent">
  <p style="font-size:17px;font-family:'Gowun Dodum',sans-serif;margin:0 0 8px"><b>이번 건은 법무사를 쓰세요. 다음부터 단건은 혼자 하셔도 됩니다.</b></p>
  <p style="margin:0">셀프등기가 불가능해서가 아닙니다. 오히려 힐링디어스는 <b>셀프에 가장 유리한 조건</b>을 다 갖추고 있습니다. 문제는 이번 건의 성격입니다.</p>
</div>

<div class="card blue">
  <p style="margin:0 0 10px"><b>셀프에 유리한 조건 — 자본금 10억 미만 소규모 회사 특례</b></p>
  <ul class="list">
    <li><div class="t">정관·의사록 공증이 필요 없습니다</div><div class="m">자본금 10억 미만이면 인증 의무가 없습니다. 공증 사무소에 갈 일이 없습니다</div></li>
    <li><div class="t">주주총회를 실제로 열 필요가 없습니다</div><div class="m">주주 전원 동의로 소집절차를 생략할 수 있고 <b>서면결의</b>로 대체됩니다. 루크님이 100% 주주시니 <b>서류 한 장</b>으로 끝납니다</div></li>
    <li><div class="t">이사가 1명이라 이사회가 없습니다</div><div class="m">본점이전은 <b>이사 결정서</b>로 처리됩니다</div></li>
  </ul>
</div>

<div class="card red">
  <p style="margin:0 0 10px"><b>그런데 이번 건은 이렇습니다</b></p>
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">8일 남았고, 반려되면 되돌릴 시간이 없습니다</div><div class="m">상호 중복, 첨부서면 누락, 결의서 형식 — 처음 하면 한 번은 걸립니다. 보정하는 동안 10/15가 지나가면 과태료가 붙습니다</div></li>
    <li><span class="tag p0">2</span><div class="t">정관 원본이 아직 없습니다</div><div class="m">상호·목적·수권주식·공고방법을 바꾸려면 <b>지금 정관이 무엇인지부터 알아야</b> 합니다. 아래 ②번이 선행 조건인데, 등기소 열람·등사는 법무사가 대신 해줄 수 있습니다</div></li>
    <li><span class="tag p0">3</span><div class="t">앞으로 2년간 등기할 일이 줄줄이 있습니다</div><div class="m">지분 이전, 신정현님 임원 선임, 증자, 창고형 매장 지점 설치까지. <b>거래 법무사를 한 명 만들어 두는 게 전체 비용을 낮춥니다</b> — 매번 처음부터 설명하지 않아도 되니까요</div></li>
  </ul>
</div>

<div class="card wrapx">
<table>
<tr><th></th><th>혼자</th><th>법무사</th></tr>
<tr><td>공과금</td><td class="num">142,000원</td><td class="num">142,000원</td></tr>
<tr><td>수수료</td><td class="num">0원</td><td class="num"><span class="tag">확인 필요</span></td></tr>
<tr><td>정관 찾기</td><td class="num">직접</td><td class="num">대행 가능</td></tr>
<tr><td>반려 시</td><td class="num"><b>기한 초과 위험</b></td><td class="num">법무사가 보정</td></tr>
<tr><td>걸리는 시간</td><td class="num">처음이면 반나절~하루</td><td class="num">서류 전달만</td></tr>
</table>
<div class="note">법무사 수수료는 사무소마다 다릅니다 — <b>2~3곳에 전화해서 "본점이전 + 상호변경 + 목적추가 + 수권주식 증가 + 공고방법 변경, 자본금 100만 원 1인 회사"로 견적을 받아보세요.</b> 묶어서 하면 단건보다 유리한 경우가 많습니다.</div>
</div>

<div class="card gold">
  <p style="margin:0 0 8px"><b>다음부터 혼자 하셔도 되는 것</b></p>
  <ul class="list">
    <li><div class="t">대표이사 주소 변경</div><div class="m">결의도 필요 없고 서류가 단순합니다</div></li>
    <li><div class="t">같은 관할 안에서의 단순 본점이전</div><div class="m">이사 결정서 한 장</div></li>
    <li><div class="t">임원 중임등기</div><div class="m">2028년 3월에 또 오는 일입니다. 이번에 법무사가 하는 걸 옆에서 보고 서식을 받아두시면 다음엔 혼자 하실 수 있습니다</div></li>
  </ul>
  <div class="note">이번에 법무사에게 <b>이번 건의 첨부서면 일체를 PDF로 받아두세요.</b> 다음에 같은 걸 할 때 그게 교재가 됩니다.</div>
</div>

<h2>② 정관 — 새로 만들기 전에 찾으세요</h2>
<div class="card accent">
  <p style="margin:0 0 10px">정관은 <b>'새로 만드는' 게 아니라 '고치는' 문서</b>입니다. 설립 때 만든 원시정관이 법적으로 존재하고, 그걸 주주총회 결의로 변경해 온 이력이 있습니다. 어딘가에 반드시 있습니다 — 정관은 전산망에 등록되지 않고 <b>회사가 직접 보관</b>하는 문서라서 '발급'이 안 될 뿐입니다.</p>
  <ol class="tl" style="margin-top:6px">
    <li><div class="t">등기를 맡겼던 법무사</div><div class="d">세 번의 등기가 있었습니다 — <b>설립(2022-03), 목적 대량 추가(2023-01), 중임(2025-03).</b> 각각 다른 사무소일 수도 있습니다. 가장 가능성 높은 경로입니다</div></li>
    <li><div class="t">세무사</div><div class="d">기장을 맡기면서 법인 서류 일체를 넘기셨을 수 있습니다. 어차피 수입금액 때문에 전화하실 거니 같이 물어보세요</div></li>
    <li class="big"><div class="t">관할 등기소 열람·등사 — 가장 확실합니다</div><div class="d"><b>의정부지방법원 남양주지원 등기과.</b> 등기 신청 때 제출한 정관이 편철돼 있고, <b>5년 이내 제출분</b>은 열람·등사를 신청할 수 있습니다. 설립(2022-03)도 목적변경(2023-01)도 모두 5년 안이라 지금은 됩니다. <b>5년이 지나면 폐기되니 올해 안에 받아두세요</b></div></li>
    <li><div class="t">공증 사무소</div><div class="d">설립 때 공증을 받았다면 그쪽에도 사본이 있습니다. 다만 자본금 10억 미만이라 공증을 안 했을 가능성이 높습니다</div></li>
    <li><div class="t">외장하드·메일 검색</div><div class="d">검색어는 <b>'정관', '힐링디어스', '발기인'</b>. 기간은 2022년 2~3월과 2023년 1월 전후</div></li>
  </ol>
</div>

<div class="card blue">
  <p style="margin:0 0 8px"><b>그래도 못 찾으면 — 어렵지 않습니다</b></p>
  <p style="margin:0">주주총회에서 <b>'정관 전부개정'</b> 결의를 하면 됩니다. 1인 주주라 서면결의로 가능하고 공증도 필요 없습니다. 등기부에 적힌 내용(상호·본점·목적·주식·공고방법)과 일치하게 재작성하는 작업이고, 법무사가 늘 하는 일입니다.</p>
  <div class="note">사실 이번에 <b>상호·목적·수권주식·공고방법 네 군데를 다 바꾸실 거라</b>, 원본을 찾아도 어차피 대폭 고칩니다. <b>처음부터 전부개정으로 가는 게 더 깔끔할 수 있습니다</b> — 법무사에게 이 선택지를 물어보세요.</div>
</div>

<h2>③ 서류 보관 — 지금은 목록 한 장이면 됩니다</h2>
<div class="card gold">
  <p style="margin:0 0 10px">프로그램을 만들 일은 맞는데 지금은 아닙니다. 외장하드 뒤지실 때 이 목록을 체크리스트로 쓰세요. <b>상법상 본점에 비치할 의무가 있는 것</b>부터 적었습니다.</p>
  <div class="wrapx"><table>
  <tr><th>문서</th><th>왜 필요한가</th><th>상태</th></tr>
  <tr><td><b>정관</b> (최신 + 변경 이력)</td><td>본점 비치 의무. 모든 등기의 출발점</td><td class="num"><b>찾는 중</b></td></tr>
  <tr><td><b>주주명부</b></td><td>본점 비치 의무. 지분 51/26/23의 근거가 될 문서</td><td class="num">확인 필요</td></tr>
  <tr><td><b>주주총회 의사록</b> 전부</td><td>본점 비치 의무. 정관 변경 이력의 증거</td><td class="num">확인 필요</td></tr>
  <tr><td>이사 결정서 / 이사회 의사록</td><td>본점이전 등 결의 기록</td><td class="num">확인 필요</td></tr>
  <tr><td>등기사항전부증명서</td><td>10/7 열람 완료</td><td class="num">확보</td></tr>
  <tr><td>법인인감증명서 · 인감카드</td><td>등기 신청에 필요</td><td class="num">확인 필요</td></tr>
  <tr><td>사업자등록증</td><td>법인등록번호 확인, 정정신고에 필요</td><td class="num">확인 필요</td></tr>
  <tr><td>설립 서류 일체</td><td>발기인총회 의사록, 주식인수증, 잔고증명 등</td><td class="num">확인 필요</td></tr>
  <tr><td>법인세·부가세 신고서, 재무제표</td><td>수입금액 확인, 빌딩 대출 심사</td><td class="num">세무사 보관</td></tr>
  <tr><td>임대차계약서</td><td>사업자등록 정정에 필요</td><td class="num">확인 필요</td></tr>
  </table></div>
  <div class="note">보관은 거창할 필요 없습니다 — <b>클라우드에 '법인/힐링디어스' 폴더 하나</b> 만들고 위 순서대로 넣으세요. 파일명 앞에 날짜를 붙이면(2022-03-16_정관.pdf) 그것만으로 이력이 됩니다. 프로그램은 넣을 서류가 다 모인 다음에 만들어도 늦지 않습니다.</div>
</div>

<h2>이번 주 순서</h2>
<div class="card">
  <ol class="tl" style="margin-top:6px">
    <li><div class="d">오늘~내일</div><div class="t">법무사 2~3곳 견적 + 정관 보유 여부 확인</div><div class="d">설립을 맡겼던 곳이 있으면 거기부터. "정관 가지고 계신가요"를 먼저 물어보세요</div></li>
    <li><div class="d">같은 전화에</div><div class="t">세무사에게 수입금액 + 정관 보유 여부</div></li>
    <li><div class="d">둘 다 없으면</div><div class="t">등기소 열람·등사 신청 (또는 법무사에게 대행 요청)</div></li>
    <li class="big"><div class="d">10/15까지</div><div class="t">본점이전 + 상호 + 목적 + 수권주식 + 공고방법 접수</div><div class="d">정관이 안 나오면 <b>전부개정</b>으로 진행</div></li>
  </ol>
</div>

<div class="src" style="margin-top:14px">근거(2026-10-07 확인): 자본금 10억 원 미만 소규모 주식회사 특례 — 정관 공증 의무 없음, 이사 1~2명 가능(3명 미만이면 이사회 불요), 감사 임의, 주주총회 소집통지 10일, 주주 전원 동의 시 소집절차 생략 및 서면결의 가능(상법 제292조·제318조·제363조·제383조·제409조 관련) · 정관 분실 시 ① 설립 대행 법무사·변호사 ② 공증 사무소 ③ 관할 등기소 열람·등사(등기 신청 시 정관을 제출한 건에 한하며 <b>5년 경과 후 폐기</b>) · 상법 제396조(정관·주주총회 의사록은 본점과 지점에, 주주명부는 본점에 비치) · 본점이전 공과금 142,000원(같은 관할). <b>법무사 수수료는 사무소별로 달라 확인하지 못했습니다. 등기소 열람·등사의 구체적 신청 방법과 수수료도 확인 필요입니다.</b></div>
"""

# ---------------------------------------------------------------- 지영 페이지 프롬프트
JYPROMPT = """
<h1>지영 원장 빌드업 페이지 — 프롬프트</h1>
<p class="note">키티티바이지영(윤지영 원장)용 수익모델 빌드업 페이지를 새 세션에서 만들 때 쓰실 프롬프트입니다. 아래 버튼으로 복사해서 새 클로드 코드 세션에 그대로 붙여넣으세요.</p>

<h2>붙여넣기 전에 — 두 가지만</h2>
<div class="card red">
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">luke-1b에 넣지 마세요. 새 저장소로 가세요</div><div class="m">luke-1b는 루크님 사업 전체가 담긴 페이지입니다. 지영 원장에게 링크를 주면 <b>인베이더·초월스토리·법인 정리·수익 배분까지 다 보입니다.</b> 저장소를 따로 만드셔야 합니다 — 프롬프트에 <b>kittiti-jiyoung</b>으로 넣어 뒀습니다. 저장소 생성과 Pages 켜기는 루크님이 직접 하셔야 합니다</div></li>
    <li><span class="tag p0">2</span><div class="t">꿈 사진은 공개 페이지에 올리지 않는 쪽이 낫습니다</div><div class="m">"개인 소장용"과 <b>공개 URL에 게시</b>하는 것은 다릅니다. 매물 사진·자동차 사진·브랜드 이미지를 가져다 올리면 저작권 문제가 생길 수 있고, 저도 브랜드 로고나 특정 차량 디자인을 코드로 재현하지는 않습니다. 대신 <b>코드로 그린 원본 일러스트 + 실제 가격 숫자</b>로 가도록 프롬프트에 넣었습니다</div></li>
  </ul>
</div>

<div class="card blue">
  <p style="margin:0 0 8px"><b>그리고 이게 더 세게 작동할 겁니다</b></p>
  <p style="margin:0">루크님 10억 페이지가 힘이 있는 건 사진이 아니라 <b>숫자와 날짜</b> 때문입니다. 지영 원장 페이지도 마찬가지로 — 성북구 고급 주택이 얼마고, 3층 건물이 얼마고, 차가 얼마인지 <b>실제 시세를 찾아 합계를 내고, 거기까지 필요한 연 순이익을 역산</b>하는 게 사진 열 장보다 셉니다. 프롬프트가 그렇게 시키도록 써 뒀습니다.</p>
</div>

<h2>프롬프트</h2>
<div class="card">
  <button class="cpy" data-t="p1" style="font:inherit;font-weight:700;padding:10px 16px;border-radius:10px;border:0;background:var(--ac,#5b8def);color:#fff;cursor:pointer;margin-bottom:10px">프롬프트 복사</button>
  <pre id="p1" style="white-space:pre-wrap;word-break:break-word;font-size:13px;line-height:1.65;margin:0;font-family:inherit">키티티바이지영(윤지영 원장)의 '수익모델 빌드업' 페이지를 만들어줘.
내 '내 연봉 10억 만들기' 대시보드(github.com/Yoo-Mideum/luke-1b)와 같은 형식이고, 지영 원장에게 공유할 페이지야.

[0] 저장소
- 새 저장소 kittiti-jiyoung 에 만들어줘. 저장소 생성과 Pages 켜기는 내가 직접 할 테니 필요하면 알려줘.
- luke-1b에는 절대 넣지 마. 내 다른 사업 내용이 지영 원장에게 보이면 안 돼.
- clone해서 작업하고 git push로 배포해줘. 기기 인증(device code) 방식은 이 환경에서 막혀 있으니 시도하지 마.
  push가 403이면 우회하지 말고 바로 알려줘. 내가 권한 열어줄게.
- 배포 후 링크는 ?v=1 처럼 숫자를 붙여서 줘.

[1] 페이지 규칙
- self-contained HTML 한 파일. CSS와 JS는 인라인, 외부는 구글 폰트만.
- 폴더 구조는 /항목명/index.html, 루트 index.html이 전체 목록 허브.
- 모바일 우선 max-width 600px, Gowun Dodum + Noto Sans KR, prefers-color-scheme 다크모드.
- 전부 build.py 하나에서 생성되게 해줘.
- 코드 고칠 때 한 줄 핀포인트 수정 말고 파일 전체를 새로 써줘.
- 커밋 메시지는 한글로, 바뀐 것을 목록으로.

[2] 먼저 자료를 모아줘 — 플라우드
Plaud MCP로 아래를 읽고 지영 원장 관련 사실을 뽑아줘.
- list_files로 '지영', '키티티', '메이크업'을 각각 검색해줘. 제목만 매칭되고 page_size는 최소 10이야.
- 이미 아는 파일 ID:
  of_b4b445dd8d81e2e5131aa0e66145580c   지영이 확장 미팅 / 갈매 (2026-09-08, 134분) — 가장 중요
  of_6a420befadc2996a3637c2a2c2817142   09-04 지영 뷰티 사업의 오프라인 및 디지털 현금흐름 구축 전략 회의 (20분)
  of_0c2012402fb03a930015fd5f60266c06   09-26 상담: 지영 - 정부지원사업을 통한 사업 확장
  of_d07e5712e0711ed74016d48d50f873da   9월 19일 박초희 교수님 - 지영이 레포트 피드백
- get_note(file_id=...)로 읽어줘. 본문이 길면 서브에이전트에 맡겨서 요약만 받아와 — 내 컨텍스트를 아끼고 싶어.
- 뽑을 것: 현재 매출과 객단가, 시술 종류별 비중, 고객 수와 재방문율, 확장 계획(샵 규모·인력·아카데미),
  정부지원사업 진행 상황, 자금 계획과 부족분, 원장이 직접 말한 목표와 걱정, 결정된 것과 아직 미결인 것.
- 녹음에 없는 건 지어내지 말고 '확인 필요'로 남겨줘.

[3] 페이지 구성
루트 허브 아래 이렇게 만들어줘.
1. 수익모델 — 지금 돈이 어디서 오는가. 시술별 매출·객단가·회전율, 각 축이 어디서 막히는가, 다음 축 후보.
2. 목표 — 세 가지 꿈을 숫자로.
   가) 성북구 고급 주택
   나) 3층 건물 '키티티바이지영' 메이크업샵 (원장 본인 소유 꼬마빌딩)
   다) 맥라렌 스파이더 (정확한 모델명은 원장에게 확인 필요로 표시)
   각각 실제 가격대를 검색해서 확인하고, 세 개 합계와 거기까지 가는 데 필요한 연 순이익을 역산해줘.
   못 찾으면 '확인 필요'라고 적고 그럴듯하게 채우지 마.
3. 경로 — 지금 매출에서 그 숫자까지 가는 단계. 1년 / 3년 / 5년으로 나누고,
   각 단계에서 무엇이 바뀌어야 하는지(객단가, 좌석 수, 인력, 아카데미, 온라인)를 적어줘.
4. 사업 유니버스 — 별자리 지도.
   luke-1b의 /universe/ 와 같은 방식으로 만들어줘. SVG와 인라인 JS, 노드와 엣지, 3D 회전, 전체화면.
   노드는 '지금 하는 것 / 준비 중 / 구상 중'으로 구분하고, 서로 어떻게 이어지는지 선으로 그려줘.
   luke-1b 저장소의 build.py에 있는 universe_html() 함수를 참고해도 좋아.
5. 일정 — 확정된 날짜만. 추정이면 '잠정'이라고 표시.
6. 출처 — 어느 녹음·자료에서 나온 내용인지 작게.

[4] 이미지 규칙 — 중요
- 이 페이지는 공개 URL이야. 남의 사진(매물 사진, 자동차 사진, 브랜드 이미지)을 가져다 올리지 마.
  개인 소장과 공개 게시는 다른 문제야.
- 브랜드 로고나 특정 차량 디자인을 코드로 재현하지도 마.
- 대신 이렇게 해줘.
  · 분위기는 코드로 그린 원본 일러스트(SVG 또는 CSS)로. 예를 들어 빛이 켜진 창이 있는 집 실루엣,
    3층 건물 단면도, 속도감을 주는 추상적인 선 같은 것.
  · 꿈은 사진보다 숫자로 보여줘. 가격, 필요한 연수, 월 순이익 목표가 사진보다 훨씬 세게 작동해.
  · 꼭 사진이 필요한 자리가 있으면 상업적 이용이 가능한 무료 이미지 출처만 알려줘. 내가 직접 넣을게.

[5] 톤과 범위
- 지영 원장이 직접 볼 페이지야. 내 수수료, 수익 배분, 내 다른 사업 이야기는 넣지 마.
- 원장을 평가하거나 훈계하는 투로 쓰지 마. 숫자와 선택지를 보여주고 결정은 원장이 하게 해줘.
- 주민번호, 계좌번호, 집 주소 같은 민감한 개인정보는 어디에도 쓰지 마.

[6] 사실 확인
- 숫자, 날짜, 가격, 법과 제도, 고유명사는 지어내지 말고 실제로 검색해서 확인한 것만 써줘.
- 확인이 안 되면 그냥 '확인 필요'라고 적어. 그럴듯하게 채우지 마.
- 링크는 실제로 열리는 것만. 검색어를 URL에 끼워넣은 가짜 링크는 금지.
- 출처가 있으면 페이지 안에 작게 남겨줘.

[7] 다 되면
공유 링크 하나와 짧은 요약만 줘. 작업 중계는 필요 없어.
내가 결정해야 할 게 있으면 그것만 짧게 물어봐.</pre>
</div>

<h2>원장에게 먼저 물어볼 것</h2>
<div class="card gold">
  <p style="margin:0 0 8px">프롬프트를 돌리기 전에 이 네 가지를 받아두시면 페이지가 훨씬 단단해집니다. 녹음에 없을 가능성이 높은 것들입니다.</p>
  <ul class="list">
    <li><div class="t">월 매출과 월 순이익, 그리고 본인이 가져가는 돈</div><div class="m">세 개가 다 다릅니다. 역산의 출발점이라 이게 없으면 목표 숫자가 공중에 뜹니다</div></li>
    <li><div class="t">성북구 어디쯤, 몇 평대를 생각하는지</div><div class="m">'고급 주택'만으로는 가격을 못 찾습니다. 동네와 평형이 있어야 실거래가를 뒤질 수 있습니다</div></li>
    <li><div class="t">꼬마빌딩은 사는 것인지 짓는 것인지</div><div class="m">매입과 신축은 금액이 완전히 다릅니다. 3층을 다 쓸 건지 일부는 임대할 건지도</div></li>
    <li><div class="t">맥라렌 모델명</div><div class="m">'스파이더'는 오픈카 라인업 이름이라 모델에 따라 가격 차이가 큽니다</div></li>
  </ul>
  <div class="note">그리고 이 페이지를 만드는 목적도 한 번 정하고 가세요 — <b>원장을 설득하려는 것인지, 원장이 스스로 보면서 쓰는 것인지</b>에 따라 톤이 달라집니다. 전자면 '지금 이대로면 몇 년'이 들어가야 하고, 후자면 '이번 달에 뭘 바꾸면 되는지'가 앞에 와야 합니다.</div>
</div>

<div class="src" style="margin-top:14px">근거: 2026-10-07 루크 구두(지영 원장의 세 가지 목표 — 성북구 고급 주택, 3층 키티티바이지영 건물, 맥라렌) · 플라우드 녹음 제목 4건(2026-09-04, 09-08, 09-19, 09-26) · luke-1b 페이지 제작 규칙. <b>목표 가격대, 원장의 현재 매출, 모델명은 아직 확인되지 않았습니다.</b> 저작권 관련 판단은 공개 게시를 전제로 한 일반적인 주의이며 법률 자문이 아닙니다.</div>

<script>
document.querySelectorAll('.cpy').forEach(function(b){
  b.addEventListener('click', function(){
    var t = document.getElementById(b.getAttribute('data-t')).innerText;
    navigator.clipboard.writeText(t).then(function(){
      var o = b.textContent; b.textContent = '복사됨';
      setTimeout(function(){ b.textContent = o; }, 1500);
    });
  });
});
</script>
"""

# ---------------------------------------------------------------- 크루원 페이지 범용 프롬프트
CREWPROMPT = """
<h1>크루원 사업 구조화 페이지 — 프롬프트</h1>
<p class="note">이미 돌아가는 발행·게시 흐름에 <b>얹기만 하는</b> 짧은 버전입니다. 자료 수집·페이지 구성·사실확인은 기존 방식 그대로 두고, 사람이 늘어날 때 실제로 사고가 나는 세 가지만 넣었습니다 — <b>이름 충돌 · 동시 작업 충돌 · 노출</b>.</p>

<h2>크루원 프로젝트 채팅용</h2>
<div class="card">
  <button class="cpy" data-t="c1" style="font:inherit;font-weight:700;padding:10px 16px;border-radius:10px;border:0;background:var(--ac,#5b8def);color:#fff;cursor:pointer;margin-bottom:10px">프롬프트 복사</button>
  <pre id="c1" style="white-space:pre-wrap;word-break:break-word;font-size:13px;line-height:1.65;margin:0;font-family:inherit">[채워 넣기]
크루원 이름: OOO
슬러그: ooo-slug          (영문 소문자와 하이픈만. 사람을 알아볼 수 있게)
저장소: onecrew-ooo-slug  (슬러그와 같게)
플라우드 검색어: OOO, (상호명), (사업 키워드)

위 사람의 사업 구조화 페이지를 만들어줘.
형식과 구성은 루크의 '내 연봉 10억 만들기'(github.com/Yoo-Mideum/luke-1b)와 같게,
자료는 플라우드 녹음과 기존 상담 기록에서 모아줘. 본인에게 공유할 페이지야.

[1] 이름 — 이것만 어기면 다른 사람 작업과 부딪혀
- 슬러그는 위에 적은 것만 써. 네가 임의로 줄이거나 바꾸지 마.
- 같은 슬러그를 저장소 이름, 폴더 이름, 페이지 주소에 전부 똑같이 써줘.
- site, page, new, test, temp, crew1 같은 일반 명사 단독은 쓰지 마.
- 만들기 전에 Yoo-Mideum 계정에 같은 이름의 저장소나 폴더가 이미 있는지 확인해줘.
  있으면 멈추고 나에게 물어봐. 절대 덮어쓰지 마.
- 저장소 생성과 Pages 켜기는 내가 직접 할게. 필요하면 알려줘.

[2] 배포 — 다른 세션이 같은 저장소를 건드릴 수 있어
- 작업을 시작할 때와 push 직전에 git pull --rebase 를 꼭 해줘.
- 충돌이 나면 build.py만 수동으로 합치고 나머지 HTML은 다시 빌드해서 풀어줘.
- 기기 인증(device code) 방식은 이 환경에서 막혀 있으니 시도하지 마.
  push가 403이면 우회하지 말고 바로 알려줘. 내가 권한 열어줄게.
- 배포 후 링크는 ?v=1 처럼 숫자를 붙여서 줘.

[3] 넣지 말 것 — 공개 URL이야
- 다른 크루원의 이름, 매출, 목표는 절대 넣지 마.
- 내 수수료, 수익 배분, 내 다른 사업 이야기도 넣지 마.
- 주민번호, 계좌번호, 집 주소, 전화번호는 어디에도 쓰지 마.
- 남의 사진(매물, 자동차, 브랜드 이미지)을 가져다 올리지 마. 개인 소장과 공개 게시는 달라.
  브랜드 로고나 특정 제품 디자인을 코드로 재현하지도 마.
  분위기가 필요하면 코드로 그린 원본 일러스트로 하고, 목표는 사진보다 숫자로 보여줘.

[4] 나머지는 기존 방식대로
- 페이지 규칙, 자료 수집 방식, 사실 확인 기준은 늘 하던 대로 해줘.
- 확인 안 된 숫자는 '확인 필요'로 남기고 그럴듯하게 채우지 마.

[5] 끝나면
- 공유 링크 하나와 짧은 요약만 줘.
- 마지막에 '원크루 사이트 채팅에 보낼 한 줄'을 적어줘. 크루원 이름과 저장소 이름이 들어가야 해.
- 내가 결정할 게 있으면 그것만 짧게 물어봐.</pre>
</div>

<h2>원크루 사이트 채팅에는</h2>
<div class="card blue">
  <p style="margin:0 0 8px">이미 한 번 해보셨으니 길게 쓸 필요 없습니다. 위 [5]에서 나온 한 줄을 그대로 던지시면 됩니다.</p>
  <button class="cpy" data-t="c2" style="font:inherit;font-weight:700;padding:9px 14px;border-radius:10px;border:0;background:var(--ac,#5b8def);color:#fff;cursor:pointer;margin-bottom:10px">복사</button>
  <pre id="c2" style="white-space:pre-wrap;word-break:break-word;font-size:13px;line-height:1.65;margin:0;font-family:inherit">OOO 사업 구조화 페이지를 onecrew-ooo-slug 에 푸시했어. 원크루 사이트 자료실에 걸어줘.
같은 사람 항목이 이미 있으면 새로 만들지 말고 내용만 갱신해줘.</pre>
</div>

<h2>왜 세 가지만 남겼나</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">이름 — 사람이 늘수록 반드시 겹칩니다</div><div class="m">겹치면 저장소 생성이 실패하거나, 더 나쁘게는 남의 폴더를 덮어씁니다. 슬러그 하나를 정해 전부 같은 값으로 쓰게 하는 게 가장 싼 예방입니다</div></li>
    <li><div class="t">pull --rebase — 세션이 여러 개라 생기는 사고</div><div class="m">오늘도 일정 파일에서 한 번 충돌이 났습니다. 한 줄이면 막힙니다</div></li>
    <li class="big"><div class="t">노출 — 깃허브 페이지는 주소를 알면 누구나 봅니다</div><div class="m">크루원끼리 서로의 매출이 보이는 건 되돌릴 수 없는 사고입니다. 로그인 뒤로 숨기려면 원크루 사이트 4단계가 먼저 끝나야 합니다</div></li>
  </ul>
  <div class="note">자료 수집·페이지 구성·사실확인은 이미 하시던 방식이 있으니 프롬프트에서 뺐습니다. 지시가 길수록 기존 방식과 충돌해서 오히려 결과가 나빠집니다.</div>
</div>

<div class="src" style="margin-top:14px">근거: 2026-10-07 루크 구두(크루원·원크루 페이지 동기화는 이미 한 번 해본 상태, 저장소·페이지 이름 충돌 주의, 개인 프로젝트 채팅에서 발행·푸시 → 원크루 사이트 채팅에서 게시하는 흐름) · luke-1b 배포 규칙 · 2026-10-07 작업 중 실제 발생한 git 충돌 1건.</div>

<script>
document.querySelectorAll('.cpy').forEach(function(b){
  b.addEventListener('click', function(){
    var t = document.getElementById(b.getAttribute('data-t')).innerText;
    navigator.clipboard.writeText(t).then(function(){
      var o = b.textContent; b.textContent = '복사됨';
      setTimeout(function(){ b.textContent = o; }, 1500);
    });
  });
});
</script>
"""
# ---------------------------------------------------------------- 신용점수 KCB NICE
CREDIT = """
<h1>신용점수 — KCB 622 / NICE 750</h1>
<p class="note">낮은 편입니다. 다만 두 점수를 평균 내서 볼 게 아니라 <b>KCB 622 하나만 문제</b>입니다. NICE 750은 보통 수준이고, 농협 카드가 거절된 것도 KCB 쪽에서 걸린 것으로 보입니다.</p>

<h2>지금 위치</h2>
<div class="card red">
  <div class="wrapx">
  <table>
    <thead><tr><th>구분</th><th>점수</th><th>등급 환산</th><th>위치</th></tr></thead>
    <tbody>
      <tr><td>NICE</td><td class="num">750</td><td>5등급 (750~804)</td><td>중신용 · 보통</td></tr>
      <tr><td><b>KCB(올크레딧)</b></td><td class="num"><b>622</b></td><td><b>7등급 (530~629)</b></td><td><b>저신용 구간 진입</b></td></tr>
    </tbody>
  </table>
  </div>
  <p style="margin:12px 0 0">금융위 등급 환산 기준으로 <b>7등급은 아래에서 약 14% 안에 들어가는 구간</b>입니다. NICE 750은 흔한 점수인데 KCB 622는 흔하지 않습니다. <b>128점 차이는 단순 기관 차이로 설명되는 폭이 아닙니다.</b></p>
  <div class="note">참고 — NICE 750은 하필 5등급의 <b>맨 아래 칸(750점이 시작점)</b>입니다. 1점만 떨어지면 6등급으로 내려갑니다. 올랐다고 안심할 자리가 아닙니다.</div>
</div>

<h2>왜 128점이 벌어졌나</h2>
<div class="card gold">
  <p style="margin:0 0 10px">두 회사가 보는 항목의 <b>비중이 다릅니다.</b></p>
  <div class="wrapx">
  <table>
    <thead><tr><th>평가 항목</th><th>KCB</th><th>NICE</th></tr></thead>
    <tbody>
      <tr><td><b>신용거래형태</b> (어디서 어떤 식으로 빌렸나)</td><td class="num"><b>38%</b></td><td class="num">30%</td></tr>
      <tr><td>부채수준</td><td class="num">24%</td><td class="num">26%</td></tr>
      <tr><td>상환이력 (연체했나)</td><td class="num">21%</td><td class="num">31%</td></tr>
      <tr><td>신용거래기간</td><td class="num">9%</td><td class="num">13.3%</td></tr>
    </tbody>
  </table>
  </div>
  <p style="margin:12px 0 0"><b>해석은 하나로 모입니다.</b> NICE가 750으로 버티는 건 <b>연체가 없다는 뜻</b>입니다(상환이력 31%가 안 깎였으니까). 그런데 KCB가 622인 건 <b>빌린 방식이 안 좋다는 뜻</b>입니다 — KCB가 38%를 걸어둔 항목이 그겁니다.</p>
  <ul class="list" style="margin-top:10px">
    <li><div class="t">카드 현금서비스 · 카드론</div><div class="m">KCB가 가장 세게 깎는 항목입니다. 한 번 쓰면 금액이 작아도 거래 형태 자체가 기록됩니다</div></li>
    <li><div class="t">2금융권 · 캐피탈 · 저축은행 대출</div><div class="m">같은 금액이어도 1금융권보다 불리하게 들어갑니다</div></li>
    <li class="big"><div class="t">여러 곳에서 동시에 빌린 상태 (다중채무)</div><div class="m">건수가 많을수록 금액과 별개로 깎입니다</div></li>
  </ul>
  <div class="note">연체는 없으신 것으로 보입니다. 그래서 고칠 게 더 명확합니다 — <b>갚는 습관이 아니라 빌린 경로</b>를 정리하는 문제입니다.</div>
</div>

<h2>농협 카드 거절 — 왜 거절인지</h2>
<div class="card">
  <p style="margin:0 0 10px">카드 발급 자격은 카드사 재량이 아니라 <b>금융당국 모범규준으로 하한선이 정해져 있습니다.</b> 아래 둘을 다 넘겨야 합니다.</p>
  <ol class="tl" style="margin-top:6px">
    <li><div class="t">월 가처분소득 50만 원 이상</div></li>
    <li class="big"><div class="t">개인신용평점 <b>상위 누적구성비 93% 이하</b> 또는 장기연체가능성 0.65% 이하</div><div class="m">점수 몇 점이라는 식이 아니라 '전체에서 몇 번째냐'로 끊습니다</div></li>
  </ol>
  <p style="margin:12px 0 0"><b>KCB 622는 이 93% 선에 걸릴 가능성이 높습니다.</b> 7등급 이하가 전체의 약 14%니까, 7등급 중간쯤이면 상위 누적 93%를 넘어갑니다. 확정은 올크레딧에서 본인 비율을 직접 봐야 합니다.</p>
  <p style="margin:10px 0 0">그리고 농협은 <b>NICE와 KCB를 둘 다 참고</b>하는 곳으로 알려져 있습니다. 두 점수가 벌어져 있으면 <b>낮은 쪽이 기준이 됩니다.</b> NICE 750만 보고 판단하면 계속 거절됩니다.</p>
  <div class="note">하한선을 넘겨도 카드사가 따로 보는 항목이 11개 더 있습니다 — 소득 안정성, 직업 안정성, 재산, 금융거래 실적, 연체정보, <b>복수카드 사용</b>, <b>카드대출 과다</b>, <b>대출 다중채무</b>, <b>최근 신용카드 과다발급</b>, 국내인 여부, 연금 수급. 굵게 표시한 네 개가 KCB 622와 같은 원인을 가리킵니다.</div>
</div>

<h2>순서대로 이것만</h2>
<div class="card blue">
  <ol class="tl" style="margin-top:2px">
    <li><div class="t">올크레딧(KCB)에 로그인해 <b>'상위 누적 비율'과 '하락 사유'</b>를 직접 확인</div><div class="m">점수만 보고 추측할 일이 아닙니다. KCB는 무엇 때문에 깎였는지 항목으로 알려줍니다. 이걸 보기 전에는 어디를 고칠지 정할 수 없습니다. <b>본인 조회는 점수에 영향 없습니다</b></div></li>
    <li><div class="t">현금서비스 · 카드론이 남아 있으면 그것부터 정리</div><div class="m">KCB 38% 항목을 직접 건드립니다. 금액이 크지 않아도 효과가 가장 큽니다</div></li>
    <li><div class="t">카드 재신청은 지금 하지 마세요</div><div class="m">심사 항목에 '최근 신용카드 과다발급'이 있습니다. 거절 직후 다른 카드사에 연달아 넣으면 그 자체가 불리하게 쌓입니다</div></li>
    <li><div class="t">비금융정보(통신비 · 건강보험 · 국민연금 성실납부) 제출</div><div class="m">올크레딧과 나이스지키미에서 직접 넣습니다. 다만 <b>누구나 몇 점씩 오르는 건 아닙니다</b> — 개인차가 있고, 위 2번만큼 확실하지 않습니다. 공짜니까 해두는 정도</div></li>
    <li class="big"><div class="t">두 점수를 같이 보되 <b>낮은 쪽을 내 점수로 두고</b> 관리</div><div class="m">NICE가 올라도 KCB가 7등급이면 KCB를 보는 금융사에서 계속 막힙니다. 국민·카카오뱅크·우리·케이뱅크가 KCB를 보는 쪽으로 알려져 있습니다</div></li>
  </ol>
</div>

<h2>이게 사업 일정과 겹칩니다</h2>
<div class="card accent">
  <p style="margin:0 0 10px">카드 한 장 문제로 끝나지 않습니다. <b>2년 안에 꼬마빌딩 매입</b>을 보고 계시고, 취득세 중과를 피하려면 2027-03-16 이후 잔금이어야 합니다. 그 시점에 담보대출 심사를 받습니다.</p>
  <ul class="list">
    <li><div class="t">법인 담보대출 심사는 <b>대표자 개인 신용도</b>를 봅니다</div><div class="m">특히 자본금 100만 원 · 매출 실적이 얇은 법인은 법인 재무로 심사가 안 되니 대표자 쪽을 더 봅니다. 은행이 보는 건 보통 ① 대표자 소득 ② 대표자 신용도 ③ 법인 당기순이익 세 가지입니다</div></li>
    <li class="big"><div class="t">지금이 고칠 수 있는 유일한 구간입니다</div><div class="m">신용은 몇 달 단위로 움직입니다. 잔금 치를 때 올리려 하면 늦습니다. 2027년 봄까지 1년 반 — 지금 손대면 충분한 시간이고, 내년에 손대면 빠듯합니다</div></li>
  </ul>
  <div class="note">신정현 대표님과 지분을 나눠 '셀러들의 수다'로 가실 거라면, <b>공동 대표 구성 자체가 심사에 쓸 수 있는 카드</b>입니다. 두 사람 중 신용이 나은 쪽을 대표로 세우는 구조도 선택지에 있습니다. 지금 결정할 일은 아니지만 등기 설계할 때 기억해두시면 좋습니다.</div>
</div>

<h2>확인 필요</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">올크레딧 상위 누적 비율 — 93% 안인지 밖인지</div><div class="m">거절 원인이 신용평점인지 다른 항목인지가 여기서 갈립니다</div></li>
    <li><div class="t">현재 남아 있는 현금서비스 · 카드론 · 2금융권 대출 건수와 잔액</div></li>
    <li><div class="t">법인 명의 대출·카드가 대표자 개인 신용에 얹혀 있는지</div><div class="m">대표자 연대보증으로 들어간 법인 채무는 개인 쪽에도 잡힙니다</div></li>
    <li><div class="t">농협이 밝힌 구체적 거절 사유</div><div class="m">카드사에 요청하면 사유 구분을 알려줍니다. 신용평점 때문인지 소득 증빙 때문인지가 다릅니다</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거 · 2026-10-07 확인: 금융위 신용점수 등급 환산 기준(NICE 5등급 750~804 / 7등급 600~664, KCB 5등급 698~767 / 7등급 530~629, 7등급 이하 약 14%) · KCB·NICE 평가항목 반영비중(KCB 신용거래형태 38%·부채수준 24%·상환이력 21%·신용거래기간 9% / NICE 상환이력 31%·신용거래형태 30%·부채수준 26%·신용거래기간 13.3%)과 은행별 채택 평가사(국민·카카오뱅크·우리·케이뱅크 KCB, 신한 NICE, 농협·기업·토스 양쪽) — 뱅크샐러드 · 신용카드 발급 자격(월 가처분소득 50만원 이상 + 개인신용평점 상위 누적구성비 93% 이하 또는 장기연체가능성 0.65% 이하, 결제능력 심사 11개 항목) — BC카드 신용카드 업무처리 안내 · 비금융정보 제출 효과는 개인차가 있으며 일률적 가점이 아님 · 신설·소규모 법인 담보대출 심사에서 대표자 소득·신용도·법인 당기순이익을 본다는 점 — 한국경제 랜드밸류업. 일부 블로그가 카드 발급 최소선을 KCB 621·NICE 720으로 적고 있으나 <b>공식 기준이 아니어서 쓰지 않았습니다</b>. 본인 상위 누적 비율은 올크레딧에서 직접 확인이 필요합니다.</div>
"""

# ---------------------------------------------------------------- 재정 정리 대환 우선순위
MONEY = """
<h1>재정 정리 — 무엇부터 털어야 하나</h1>
<div class="card red"><p style="margin:0 0 10px"><b>먼저 정정합니다 — 이 시트는 2026년 5월 시점 자료입니다 (10/7 루크 확인).</b> 처음에 저는 탭 이름의 '10월'을 올해 10월로 읽고 '9월 대비 카드 여유가 819만 줄었다, 두 달 더 가면 막힌다'고 썼습니다. <b>그 문장은 틀렸고 지웠습니다.</b> 탭 이름의 월과 실제 시점이 어긋나 있어, 각 숫자가 정확히 어느 달인지는 시트만으로 확정할 수 없습니다.</p><p style="margin:0 0 10px"><b>남는 것과 사라지는 것을 나누면 이렇습니다.</b></p><div class="wrapx"><table><tr><th>살아남는 결론</th><th>무효가 된 결론</th></tr><tr><td>금리 순서 — 19.5% &gt; 17.3% &gt; 16% &gt; 10.62% &gt; 5.79%</td><td>9월→10월 카드 여유 819만 감소 추세</td></tr><tr><td>어떤 <b>종류</b>의 빚이 KCB를 깎는지 (카드사 대출·저축은행·다중채무)</td><td>롯데 한도 290만 하향과 농협 카드 거절이 같은 흐름이라는 해석</td></tr><tr><td>학자금 5.79%는 먼저 갚지 말 것</td><td>월 고정지출 1,012만이라는 현재값</td></tr><tr><td>햇살론 자격·금리 조건</td><td>3개월 계획의 금액 (988만 × 3)</td></tr><tr><td>대환보다 자격 만들기가 먼저라는 순서</td><td>연말 부채 3,600~4,500만 전망</td></tr></table></div><p style="margin:12px 0 0"><b>구조는 그대로 쓰셔도 됩니다. 금액은 쓰지 마세요.</b> 대출 5건의 현재 잔액과 카드 7장의 현재 이용금액만 알려주시면 같은 틀에 넣어 다시 계산하겠습니다. 어제 KCB 622를 보셨고 오늘 농협이 거절했으니, <b>지금 숫자가 5월보다 나빠졌을 가능성이 높고</b> 그렇다면 순서가 달라집니다.</p></div>
<p class="note">아래 금액은 모두 <b>2026년 5월 시점</b>입니다. 시트 내부 계산은 맞습니다 — 시트가 적어둔 '이번달 총지출 ₩10,123,029'와 제 합산이 1원 차이 없이 일치하고, 카드 총이용금액 ₩35,834,331도 맞습니다. 틀린 건 시트가 아니라 제가 읽은 시점입니다.</p>

<h2>두 달 사이에 있었던 일 <small>시점은 미확정</small></h2>
<div class="card">
  <p style="margin:0 0 10px">시트의 연속한 두 탭 사이에 이런 변화가 찍혀 있습니다. <b>언제인지는 확정할 수 없지만 무엇이 일어났는지는 분명합니다.</b></p>
  <div class="wrapx">
  <table>
    <thead><tr><th></th><th>앞 탭</th><th>뒤 탭</th><th>변화</th></tr></thead>
    <tbody>
      <tr><td>카드 총이용금액</td><td class="num">2,918만</td><td class="num">3,583만</td><td class="num"><b>+665만</b></td></tr>
      <tr><td>가능한도 합</td><td class="num">2,532만</td><td class="num">1,713만</td><td class="num"><b>-819만</b></td></tr>
      <tr><td>롯데카드 총한도</td><td class="num">2,820만</td><td class="num">2,530만</td><td class="num"><b>-290만</b></td></tr>
    </tbody>
  </table>
  </div>
  <p style="margin:12px 0 0"><b>롯데 한도가 290만 내려간 것은 카드사가 먼저 움직였다는 뜻입니다.</b> 시트에도 '한도 하향 270만'이라고 적어두셨죠. 고객이 요청하지 않은 한도 하향은 보통 카드사가 위험 신호를 봤을 때 나옵니다. 어제 보신 KCB 622와 같은 원인을 가리킵니다 — 다만 <b>이게 최근 일인지, 다섯 달 전 일인지는 확인이 필요합니다.</b></p>
  <div class="note">이 흐름이 지금도 이어지고 있다면 남은 여유가 더 줄었을 겁니다. 반대로 그 뒤에 정리를 하셨다면 나아졌을 수도 있습니다. <b>어느 쪽인지가 대환 순서를 바꿉니다.</b></div>
</div>

<h2>빚의 전체 모습 <small>2026년 5월 기준</small></h2>
<div class="card">
  <p style="margin:0 0 10px"><b>① 원금성 대출</b> — 금리 높은 순</p>
  <div class="wrapx">
  <table>
    <thead><tr><th>항목</th><th>잔액</th><th>금리</th><th>판단</th></tr></thead>
    <tbody>
      <tr><td>현대카드 장기카드대출</td><td class="num">2,166만</td><td class="num"><b>19.50%</b></td><td><b>1순위 — 가장 비싸고 가장 큼</b></td></tr>
      <tr><td>신한저축은행 사잇돌2</td><td class="num">360만</td><td class="num"><b>17.30%</b></td><td><b>즉시 완제 — 작고 비쌈</b></td></tr>
      <tr><td>하나 장기카드대출</td><td class="num">2,000만?</td><td class="num">16%</td><td><b>확인 필요 — 아래 참조</b></td></tr>
      <tr><td>BNK 경남은행</td><td class="num">1,000만</td><td class="num">10.62%</td><td>유지 (5년 균등상환)</td></tr>
      <tr><td>학자금대출</td><td class="num">416만</td><td class="num">5.79%</td><td><b>절대 먼저 갚지 마세요</b></td></tr>
    </tbody>
  </table>
  </div>
  <p style="margin:14px 0 10px"><b>② 카드 이용금액</b> — 한도 소진율</p>
  <div class="wrapx">
  <table>
    <thead><tr><th>카드</th><th>이용</th><th>한도</th><th>소진율</th></tr></thead>
    <tbody>
      <tr><td><b>롯데</b></td><td class="num">2,285만</td><td class="num">2,530만</td><td class="num"><b>90%</b></td></tr>
      <tr><td>국민</td><td class="num">137만</td><td class="num">200만</td><td class="num"><b>68%</b></td></tr>
      <tr><td>삼성</td><td class="num">226만</td><td class="num">340만</td><td class="num">66%</td></tr>
      <tr><td>신한</td><td class="num">643만</td><td class="num">1,010만</td><td class="num">64%</td></tr>
      <tr><td>농협</td><td class="num">110만</td><td class="num">200만</td><td class="num">55%</td></tr>
      <tr><td>현대</td><td class="num">113만</td><td class="num">300만</td><td class="num">38%</td></tr>
      <tr><td>하나</td><td class="num">69만</td><td class="num">780만</td><td class="num">9%</td></tr>
      <tr><td><b>합계</b></td><td class="num"><b>3,583만</b></td><td class="num"><b>5,360만</b></td><td class="num"><b>67%</b></td></tr>
    </tbody>
  </table>
  </div>
  <p style="margin:14px 0 0"><b>③ 가족</b> — 어머니 2,200~2,500만 (시트에 없음) · 아버지 1,000만 <b>완료</b></p>
  <div class="note">합산하면 <b>금융권 7,525만 + 가족 약 2,350만 = 약 9,900만</b>입니다. 하나 장기카드대출 2,000만이 살아 있으면 <b>약 1억 1,900만</b>. 이 2,000만의 생사가 지금 가장 큰 미지수입니다.</div>
</div>

<h2>어제 보신 KCB 622가 여기서 설명됩니다</h2>
<div class="card gold">
  <p style="margin:0 0 10px">KCB가 38%를 걸어둔 '신용거래형태' 항목에, 지금 상태가 거의 교과서처럼 들어맞습니다.</p>
  <ul class="list">
    <li><div class="t">카드사 장기카드대출 2건 (현대 + 하나)</div><div class="m">KCB가 가장 세게 깎는 종류입니다. 금액도 4,100만대</div></li>
    <li><div class="t">저축은행 대출 1건</div><div class="m">업권 자체가 불리하게 들어갑니다</div></li>
    <li><div class="t">카드 7장 전체 이용률 67%, 롯데는 90%</div><div class="m">부채수준 24% 항목까지 같이 건드립니다</div></li>
    <li class="big"><div class="t">금융사 7곳 이상에 걸친 다중채무</div><div class="m">금액과 별개로 건수만으로 깎입니다</div></li>
  </ul>
  <div class="note">반대로 보면 <b>NICE가 750을 유지하는 건 연체가 한 번도 없다는 뜻</b>입니다. 시트의 상환완료 칸이 거의 다 채워져 있는 게 증거입니다. 갚는 능력은 증명돼 있고, <b>구조만 비싼 상태</b>입니다. 그래서 고칠 수 있습니다.</div>
</div>

<h2>월 고정지출 1,012만 원 — 어디로 나가나 <small>2026년 5월 기준</small></h2>
<div class="card">
  <div class="wrapx">
  <table>
    <thead><tr><th>항목</th><th>월</th><th>비중</th></tr></thead>
    <tbody>
      <tr><td>롯데카드 결제</td><td class="num">240만</td><td class="num">24%</td></tr>
      <tr><td><b>아우디</b></td><td class="num">115만</td><td class="num">11%</td></tr>
      <tr><td><b>보험료</b></td><td class="num">110만</td><td class="num">11%</td></tr>
      <tr><td>신한카드</td><td class="num">102만</td><td class="num">10%</td></tr>
      <tr><td>현대카드 (원리금 포함)</td><td class="num">101만</td><td class="num">10%</td></tr>
      <tr><td>월세 2건 (709호 44 + 테라 55)</td><td class="num">99만</td><td class="num">10%</td></tr>
      <tr><td>관리비 2건 (테라 29 + 스칸센 28)</td><td class="num">58만</td><td class="num">6%</td></tr>
      <tr><td>삼성카드</td><td class="num">56만</td><td class="num">6%</td></tr>
      <tr><td>농협 · KB · 하나 · BNK</td><td class="num">85만</td><td class="num">8%</td></tr>
      <tr><td>신한저축은행</td><td class="num">11만</td><td class="num">1%</td></tr>
      <tr><td>학자금 4건</td><td class="num">10만</td><td class="num">1%</td></tr>
      <tr><td>힐링 부가세</td><td class="num">26만</td><td class="num">3%</td></tr>
      <tr><td><b>합계</b></td><td class="num"><b>1,012만</b></td><td class="num">—</td></tr>
    </tbody>
  </table>
  </div>
  <p style="margin:12px 0 0">4개월 평균도 거의 같습니다 — 7월 1,378만 · 8월 924만 · 9월 738만 · 10월 1,012만, <b>평균 1,013만</b>. 월 1,000만이 기준선입니다.</p>
  <div class="note">여기엔 <b>식비·주유·통신 같은 생활비가 빠져 있습니다.</b> 시트는 고정 결제만 담고 있으니, 실제 월 유출은 1,200만 안팎으로 보시는 게 안전합니다.</div>
</div>

<h2>대환 — 순서가 핵심입니다</h2>
<div class="card red">
  <p style="margin:0 0 10px"><b>지금 당장 대환 신청을 하면 거절될 가능성이 높습니다.</b> KCB 622로는 1금융권 대환 심사를 통과하기 어렵고, 농협 카드가 이미 거절됐습니다. 그래서 <b>대환 자격을 만드는 2개월이 대환보다 먼저</b>입니다.</p>
  <ol class="tl" style="margin-top:6px">
    <li><div class="t">10월 — 신한저축은행 360만 완제</div><div class="m">17.3%에 잔액이 360만밖에 안 됩니다. <b>제2금융권 대출 1건이 통째로 사라집니다.</b> 비용 360만으로 KCB 38% 항목을 직접 건드리는 가장 싼 수단입니다. 월 11만도 같이 사라집니다</div></li>
    <li><div class="t">10월 — 남는 628만을 전부 롯데에 상환</div><div class="m">90% → 약 56%. 카드 전체 이용률 67% → 55%. 한도 하향이 더 오는 걸 막는 게 이 단계의 목적입니다</div></li>
    <li><div class="t">11월 — 다시 롯데, 그리고 올크레딧 재조회</div><div class="m">롯데 30%대, 전체 이용률 40%대. 이 시점에 KCB가 움직였는지 확인합니다. 신용은 보통 몇 달 단위로 반응합니다</div></li>
    <li class="big"><div class="t">11~12월 — 현대카드 19.50% 2,166만을 대환 신청</div><div class="m">여기가 본 게임입니다. 2,166만을 10%로 옮기면 <b>연 200만 가까이 절약</b>됩니다. 아래 햇살론 항목 참고</div></li>
  </ol>
  <div class="note"><b>학자금 5.79%는 손대지 마세요.</b> 가장 싼 돈입니다. 월 10만밖에 안 나가는데 이걸 갚으면 19.5%짜리를 그만큼 더 오래 안고 가게 됩니다. 같은 이유로 BNK 10.62%도 지금은 유지입니다.</div>
</div>

<h2>햇살론 — 자격이 맞을 수 있습니다</h2>
<div class="card blue">
  <p style="margin:0 0 10px">2026년 개편된 햇살론 일반보증 조건을 확인했습니다. <b>신용점수 쪽 조건은 지금 상태가 오히려 맞습니다.</b></p>
  <dl class="kv">
    <dt>신용 조건</dt><dd>연소득 3,500만~4,500만이면 <b>개인신용평점 하위 20%(KCB 약 700점 이하)</b> — KCB 622는 충족. 연소득 3,500만 이하면 신용평점 무관</dd>
    <dt>한도</dt><dd>최대 1,500만 원</dd>
    <dt>금리</dt><dd>연 6.0~10.0%</dd>
    <dt>중도상환수수료</dt><dd>면제</dd>
    <dt>용도</dt><dd>고금리 대출 대환 가능</dd>
  </dl>
  <p style="margin:12px 0 0"><b>현대카드 19.50% 중 1,500만을 8%로 옮기면 연 170만 정도가 남습니다.</b> 금리 조건으로 보면 지금 가장 현실적인 카드입니다.</p>
  <div class="note"><b>확인 필요 — 자격의 소득 쪽입니다.</b> 법인 대표가 햇살론 일반보증 대상에 들어가는지, 그리고 대표이사 급여를 어떻게 책정해 두셨는지에 따라 갈립니다. 이건 추측하면 안 되는 부분이라 <b>서민금융진흥원(1397)에 직접 확인</b>하시는 게 맞습니다. 사잇돌2를 이미 쓰고 계시니 상담 이력도 있을 겁니다.</div>
</div>

<h2>아우디와 건강보험료 — 이것도 고칩니다</h2>
<div class="card gold">
  <p style="margin:0 0 12px">이 두 줄을 '줄일 수 있는 고정비 월 225만'으로 적었는데 <b>둘 다 틀렸습니다.</b></p>

  <h3 style="margin:0 0 8px">아우디 월 115만 — 건드리면 손해입니다</h3>
  <p style="margin:0 0 8px">만기가 <b>약 16개월 뒤</b>이고 그때 <b>3,000만 원을 돌려받는</b> 구조라고 하셨습니다. 그러면 계산이 뒤집힙니다.</p>
  <div class="wrapx"><table>
  <tr><td>남은 기간 더 내는 돈 (115만 × 16)</td><td class="num">1,840만</td></tr>
  <tr><td>만기에 돌려받는 돈</td><td class="num">3,000만</td></tr>
  <tr><td><b>차액</b></td><td class="num"><b>+1,160만</b></td></tr>
  </table></div>
  <p style="margin:10px 0 0">월 115만의 상당 부분이 <b>비용이 아니라 묶여 있는 돈</b>이라는 뜻입니다. 중도 해지하면 그 3,000만을 포기하거나 깎이고 위약금까지 붙습니다. <b>끝까지 타시는 게 맞습니다.</b> 처분을 권한 앞 문단은 구조를 모르고 쓴 것이라 지웠습니다.</p>
  <div class="note"><b>오히려 시점이 좋습니다.</b> 16개월 뒤면 2028년 초입니다. 꼬마빌딩을 '빨라야 2년 이내'로 보고 계시고 취득세 중과가 풀리는 건 2027-03-16입니다. <b>자기자본이 필요한 구간에 3,000만이 도착합니다.</b><br><br><b>확인 한 가지</b> — 그 3,000만이 리스·유예할부의 <b>보증금 환급</b>이면 위 계산이 맞습니다. 그런데 만기에 차를 <b>반납하거나 팔아서 받는 값</b>이라면 얘기가 반대가 됩니다. 중고차는 16개월 더 타면 그만큼 감가되니, 그 경우엔 지금 파는 쪽이 유리할 수 있습니다. 계약서의 만기 조항 한 줄만 확인해 주세요.</div>

  <h3 style="margin:18px 0 8px">건강보험료 월 110만 — 이건 줄일 수 있습니다</h3>
  <p style="margin:0 0 8px">생명보험이 아니라 <b>건강보험료</b>라고 하셨습니다. 해지할 수 없는 법정 부담금이지만, <b>기준이 되는 보수월액은 바꿀 수 있습니다.</b></p>
  <p style="margin:0 0 8px">2026년 요율로 역산해 봤습니다. 건강보험 7.19% + 장기요양 0.9448%, 합쳐 보수월액의 약 8.13%입니다. 대표 1인 법인이면 가입자분·사업장분을 결국 본인이 다 내시는 셈이니 110만을 전액으로 보면,</p>
  <div class="wrapx"><table>
  <tr><td>월 110만에 해당하는 보수월액</td><td class="num">약 1,352만</td></tr>
  <tr><td>연 환산</td><td class="num">약 1억 6,200만</td></tr>
  <tr><td>다른 탭의 10만에 해당하는 보수월액</td><td class="num">약 123만</td></tr>
  </table></div>
  <p style="margin:10px 0 0"><b>자본금 100만 원 법인에서 보수월액 1,352만은 앞뒤가 맞지 않습니다.</b> 게다가 바로 앞 탭에는 이 줄이 0원입니다. 그래서 110만은 매달 나가는 돈이 아니라 <b>정산 소급분이 한 번에 부과된 것</b>일 가능성이 높습니다. 어느 쪽인지에 따라 월 고정지출이 1,012만인지 902만인지가 갈립니다.</p>
  <div class="note"><b>매달 110만이 맞다면 보수월액 변경신청으로 줄입니다.</b> 4대보험 연계센터(4insure.or.kr)에서 신청하고, <b>신청한 달의 다음 달부터 적용되며 소급은 안 됩니다.</b> 다음해 6월까지 적용된 뒤 과세자료로 사후정산되니 <b>없어지는 돈이 아니라 시점을 뒤로 미루는 것</b>입니다. 지금처럼 현금이 급한 구간에서는 그것만으로도 의미가 있습니다. 10/1 사업장 이전 신고와 같이 처리하시면 한 번에 끝납니다.</div>
</div>

<h2>그래서 실제로 줄일 수 있는 건</h2>
<div class="card accent">
  <ul class="list">
    <li><div class="t">건강보험료 — 성격 확인 후, 매달이면 보수월액 조정</div><div class="m">최대 월 110만. 다만 사후정산되므로 영구 절감이 아니라 시점 이동입니다</div></li>
    <li class="big"><div class="t">공간 3곳 — 709호 44만 + 테라 55만 + 관리비 58만 = 월 157만</div><div class="m">사업장을 이전하신 참이라 지금이 정리하기 좋은 시점입니다. <b>여기가 실제로 영구히 줄일 수 있는 유일한 큰 줄</b>입니다 — 세 군데가 지금도 다 필요한지가 핵심입니다</div></li>
  </ul>
  <div class="note">아우디는 빠집니다. 대환으로 아끼는 돈보다 큰 고정비를 찾자고 했는데, 실제로 남는 건 <b>공간 157만</b> 하나입니다.</div>
</div>

<h2>들어올 돈으로 계산하면 <small>고정지출은 5월 값이라 재계산 필요</small></h2>
<div class="card">
  <div class="wrapx">
  <table>
    <thead><tr><th></th><th>수입</th><th>고정지출</th><th>여유</th><th>쓸 곳</th></tr></thead>
    <tbody>
      <tr><td>10월</td><td class="num">2,000만</td><td class="num">1,012만</td><td class="num"><b>988만</b></td><td>저축은행 완제 360 + 롯데 628</td></tr>
      <tr><td>11월</td><td class="num">2,000만</td><td class="num">1,012만</td><td class="num"><b>988만</b></td><td>롯데 잔여 + 올크레딧 재조회</td></tr>
      <tr><td>12월</td><td class="num">2,000~3,000만</td><td class="num">1,012만</td><td class="num"><b>988~1,988만</b></td><td>현대카드 19.5% 공략</td></tr>
      <tr><td><b>3개월 누적</b></td><td class="num">6,000~7,000만</td><td class="num">3,036만</td><td class="num"><b>2,964~3,964만</b></td><td></td></tr>
    </tbody>
  </table>
  </div>
  <p style="margin:12px 0 0"><b>이 계산이 맞으면 연말에 금융권 부채가 7,525만 → 약 3,600~4,500만으로 내려갑니다.</b> 1년 반 뒤 꼬마빌딩 담보대출 심사를 생각하면 나쁘지 않은 궤도입니다.</p>
  <div class="note"><b>다만 세 가지가 이 표를 흔듭니다.</b> ① 2,000만이 세전인지 세후인지, 법인 수령인지 개인 수령인지 — 개인으로 받으면 소득세·건강보험이 붙고 법인으로 받으면 개인 부채 상환에 바로 못 씁니다. ② 생활비가 빠져 있어 여유는 988만보다 작습니다. ③ <b>1월 부가세와 5월 종소세</b>가 이 표 밖에 있습니다. 시트에도 '12월에는 2번 납부'라고 적어두셨습니다.</div>
</div>

<h2>1달 안에 수익을 만들고 싶다 — 숫자 기준만</h2>
<div class="card gold">
  <p style="margin:0 0 10px">신정현 대표님 쪽 2,000만은 <b>'느낌'이라고 하셨습니다.</b> 그 돈이 늦어지거나 줄면 이 계획 전체가 멈춥니다. 그래서 자력으로 덮어야 하는 금액을 숫자로 두면 이렇습니다.</p>
  <dl class="kv">
    <dt>생존선</dt><dd>월 <b>1,012만</b> — 고정 결제만. 이걸 못 넘기면 카드로 메우게 되고 이용률이 다시 올라갑니다</dd>
    <dt>현실선</dt><dd>월 <b>1,200만</b> — 생활비 포함</dd>
    <dt>탈출선</dt><dd>월 <b>1,500만</b> — 고정비를 덮고 월 300~500만씩 원금을 깎는 속도</dd>
  </dl>
  <p style="margin:12px 0 0"><b>한 달 안에 현금이 되는 것과 안 되는 것은 성격이 다릅니다.</b> 이미 손에 있는 것 — 수강생 명단, 3PL 창고에 쌓인 재고, 진행 중인 컨설팅 — 은 한 달 안에 현금이 됩니다. 새로 만드는 것 — 구독 사업, 신규 플랫폼 — 은 아무리 빨라도 한 달로는 안 됩니다. <b>지금 필요한 건 신규가 아니라 회수입니다.</b></p>
  <div class="note">구체적으로 어디서 얼마를 뽑을지는 숫자가 더 필요합니다 — 재고 금액, 재구매 가능한 수강생 수, 컨설팅 단가. 말씀해 주시면 월 1,500만이 가능한 조합인지 따로 계산해 드리겠습니다.</div>
</div>

<h2>확인 필요</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">하나 장기카드대출 2,000만 — 살아 있나</div><div class="m">2025년 5월 시트에는 '하나 장기카드대출 2,000만 / 36개월 / 25년 4월 시작 / 16%'로 적혀 있는데, 10월 시트의 대출내역에는 없습니다. 하나카드 총한도는 430만 → 780만으로 오히려 늘었습니다. 상환 완료인지 시트 누락인지에 따라 <b>총부채가 2,000만 달라집니다.</b> 이게 1순위</div></li>
    <li><div class="t">롯데 2,285만의 성격</div><div class="m">시트에 '미확정 금액 / 분할신청'이라고만 적혀 있습니다. 일시불인지 할부인지 리볼빙인지에 따라 수수료율이 전혀 다릅니다. 리볼빙이면 <b>현대카드 19.5%보다 비쌀 수 있어 1순위가 바뀝니다</b></div></li>
    <li><div class="t">핀다 대출 — 시트에 '₩500.00'</div><div class="m">입력 오류로 보입니다. 실제 잔액 확인 필요</div></li>
    <li><div class="t">대출 5건 현재 잔액 · 카드 7장 현재 이용금액</div><div class="m">이게 1순위입니다. 2026년 5월 숫자로는 대환 순서를 확정할 수 없습니다</div></li>
    <li><div class="t">건강보험료 110만 — 매달인지 정산 소급분인지</div><div class="m">매달이면 보수월액이 1,352만으로 신고돼 있다는 뜻이라 조정 대상이고, 소급분이면 월 고정지출이 902만으로 내려갑니다. 고지서 한 장이면 갈립니다</div></li>
    <li><div class="t">아우디 만기 3,000만의 성격 — 보증금 환급인지 차량 반납·처분가인지</div><div class="m">전자면 끝까지 타는 게 맞고, 후자면 지금 파는 쪽이 유리할 수 있습니다. 계약서 만기 조항</div></li>
    <li><div class="t">BNK 금리 — 6.64%인가 10.62%인가</div><div class="m">9월·8월 시트는 6.64%, 10월 시트는 10.62%로 적혀 있습니다. 8/4 연장 때 바뀐 것이라면 10.62%가 맞고, 그러면 우선순위가 학자금보다 위로 올라갑니다</div></li>
    <li><div class="t">어머니 차용금 — 2,200만인지 2,500만인지, 상환 약속이 있는지</div><div class="m">시트에 아예 없습니다. 금리가 없으니 숫자상으로는 후순위지만, 금융 상환과 별도로 시점을 정해두시는 게 좋습니다</div></li>
    <li><div class="t">신정현 대표님 입금 — 계약·일정·세전/세후, 법인 수령인지 개인 수령인지</div></li>
    <li><div class="t">햇살론 일반보증에 법인 대표가 해당되는지 (서민금융진흥원 1397)</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거 · 재정 수치는 2026-10-07 공유된 루크 본인 재정 시트(10월·09월·08월·07월·2025년 5월 탭, 카드 이용금액은 10/02 기준)에서 직접 합산. 월 고정지출 합계 ₩10,123,029는 시트의 '이번달 총지출' 값과 일치. 어머니 차용금 2,200~2,500만과 아버지 1,000만 완제는 2026-10-07 루크 구두(시트 미반영). 신정현 대표님 경유 10~12월 입금은 루크 표현 그대로 '느낌' 단계로 확정 아님. · <b>2026-10-07 루크 구두 정정</b>: 공유된 시트는 2026년 5월 시점 자료이며 최신본이 아님(탭 이름의 월과 실제 시점이 어긋나 각 수치의 월을 확정할 수 없음). '보험료' 줄은 건강보험료. 아우디는 약 16개월 뒤 만기에 3,000만 원을 돌려받는 구조. · 2026-10-07 확인: 2026년도 건강보험료율 7.19%(보수월액 기준, 가입자·사용자 각 50% 부담), 장기요양보험료율 0.9448% — 국민건강보험공단 2026년도 보험료율 인상 안내. 보수월액 1,352만은 110만을 전액 부담으로 보고 합산요율 8.13%로 역산한 <b>추정치이며 공단 고지 금액이 아님</b>. 보수월액 변경신청은 4대보험 연계센터에서 하고 신청일이 속한 달의 다음 달부터 적용·소급 불가, 다음해 6월까지 적용 후 과세자료로 사후정산 — 택슬리 4대보험 보수월액 변경신청 안내. · 2026-10-07 확인: 2026년 개편 햇살론 일반보증 — 연소득 3,500만 이하는 신용평점 무관, 3,500만~4,500만은 개인신용평점 하위 20%(KCB 약 700점 이하), 한도 최대 1,500만 원, 금리 연 6.0~10.0%, 중도상환수수료 면제, 고금리 대출 대환 용도 사용 가능 / 사잇돌2는 사업소득자 기준 사업 4개월 이상·연소득 600만 원 이상, 한도 최대 3,000만 원, 금리 연 8.9~19.9% — 폴리시노트 2026 서민금융 대개편 비교. 햇살론 일반보증에 <b>법인 대표가 해당되는지는 확인되지 않았습니다</b>. KCB·NICE 평가 비중과 카드 발급 기준은 <a href="../credit/">신용점수 페이지</a>의 근거와 같습니다.</div>
"""

# ---------------------------------------------------------------- 등기 서류 준비
PREP = """
<h1>등기 변경 — 준비물 체크리스트</h1>
<p class="note">서류는 전부 만들어 뒀습니다 — <a href="../registry-forms/"><b>등기 서류 — 다 만들어 뒀습니다</b></a>에 전부 넣어 두었습니다. 10/1 이전이니 <b>본점이전등기 기한은 10/15</b>입니다. 그런데 금요일(10/9)은 한글날이라 <b>주민센터·등기소가 쉽니다.</b> 그래서 금요일에 할 수 있는 것과 연휴 끝나고 해야 하는 것을 갈라 놨습니다.</p>

<div class="card red">
  <p style="margin:0 0 10px"><b>먼저 — 금요일에는 관공서 서류를 못 뗍니다.</b></p>
  <ul class="list">
    <li><div class="t">개인 인감증명서 — 주민센터 창구만 (600원)</div><div class="m">무인발급기로는 <b>개인 인감증명서가 발급되지 않습니다.</b> 정부24 온라인은 2024-09-30부터 무료로 열렸지만 <b>'일반용' 일부만</b>이고 등기·금융 제출용은 제한됩니다. 등기 제출용은 창구가 안전합니다</div></li>
    <li><div class="t">법인인감증명서 — 인터넷 발급 자체가 없습니다</div><div class="m">무인발급기(법인인감카드 + 비밀번호, 1,000원)나 등기소 창구(1,200원 / 인터넷 예약 1,100원)뿐이고, 둘 다 통상 <b>평일 9~18시</b>입니다</div></li>
  </ul>
  <p style="margin:12px 0 0"><b>남은 평일은 10/12(월)~10/15(목) 나흘입니다.</b> 금요일에 서류 작성과 정관 확인을 끝내 두면, 연휴 뒤에는 떼고 접수만 하면 됩니다. 그게 지금 할 수 있는 최선입니다.</p>
</div>

<h2>이번 등기에 들어가는 것</h2>
<div class="card accent">
  <div class="wrapx"><table>
  <tr><th>항목</th><th>필요한 결의</th><th>정관 변경</th></tr>
  <tr><td><b>본점이전</b> (구리 → 구리, 관내)</td><td>이사결정서<br><small>이사 1명이라 이사회 불요</small></td><td>원칙적으로 불필요<br><small>단 아래 확인</small></td></tr>
  <tr><td><b>상호변경</b> 힐링디어스 → 셀러들의 수다</td><td>주주총회 <b>특별결의</b></td><td><b>필요</b></td></tr>
  <tr><td><b>이사 선임</b> 신정현 대표님</td><td>주주총회 보통결의</td><td>불필요</td></tr>
  <tr><td><b>목적 추가</b> 교육업 · 창고업</td><td>주주총회 <b>특별결의</b></td><td><b>필요</b></td></tr>
  <tr><td>공고방법 변경 <span class="tag">선택</span></td><td>주주총회 <b>특별결의</b></td><td><b>필요</b></td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>루크님이 지분 100%라 주주총회가 간단합니다.</b> 자본금 10억 미만 소규모 회사는 <b>의사록 공증이 면제</b>되고 <b>주주 전원 서면결의서</b>로 갈음할 수 있습니다. 주주가 한 명이니 루크님 서명 하나로 끝납니다.</p>
  <div class="note"><b>공고방법은 지금 같이 하시는 걸 권합니다.</b> 등기부상 공고방법이 '수원시 내에서 발행하는 일간 경기신문'인데 본점은 구리입니다. 나중에 증자나 합병처럼 공고가 필요한 일이 생기면 수원 신문에 광고를 내야 합니다. 어차피 정관을 여는 등기이니 이번에 홈페이지 공고로 바꿔 두면 그 비용이 통째로 없어집니다.</div>
</div>

<h2>이번 등기에 안 들어가는 것 — 지분 23%</h2>
<div class="card gold">
  <p style="margin:0 0 10px"><b>신정현 대표님 지분 23%는 등기사항이 아닙니다.</b> 주주는 등기부에 올라가지 않습니다. 등기부에 올라가는 건 '이사 신정현'이라는 직위뿐이고, 지분은 <b>주주명부</b>에서 움직입니다. 그래서 금요일 서류 준비에서 분리하셔야 합니다.</p>
  <ul class="list">
    <li><div class="t">주식 양도로 준다면 — 등기와 무관</div><div class="m">주식양수도계약서 + 주주명부 변경 + 양도소득세 신고. 등기소에 갈 일이 없습니다. 루크님이 100%니까 본인 주식 일부를 넘기는 것이고, <b>액면가와 양도가액 차이에서 세금이 생깁니다</b></div></li>
    <li class="big"><div class="t">증자(신주 발행)로 준다면 — 정관을 먼저 고쳐야 합니다</div><div class="m">등기부상 <b>발행할 주식의 총수 200주가 전부 발행</b>돼 있습니다. 새로 찍을 주식이 없으니 정관의 '발행할 주식의 총수'를 먼저 올려야 하고, 그건 <b>주주총회 특별결의 + 정관변경 등기</b>입니다. 그 다음에 증자등기를 또 합니다 — 2단계입니다</div></li>
  </ul>
  <div class="note"><b>어느 쪽으로 가실지 정하지 않았다면, 이번 등기에는 넣지 마세요.</b> 본점이전 기한(10/15)에 맞춰 네 건을 먼저 끝내고, 지분은 따로 처리하는 쪽이 안전합니다. 다만 <b>'발행할 주식의 총수'를 이번에 미리 넉넉히 올려 두면</b> 나중에 증자할 때 등기를 한 번만 하면 됩니다 — 어차피 정관을 여니까요.</div>
</div>

<h2>금요일에 할 수 있는 것 <small>집·사무실에서</small></h2>
<div class="card blue">
  <ol class="tl" style="margin-top:2px">
    <li class="big"><div class="t">정관 원본 찾기 — <b>제일 중요합니다</b></div><div class="m">본점 조항이 <b>'경기도 구리시'까지만</b> 적혀 있으면 이사결정서로 끝납니다. <b>번지까지</b> 적혀 있으면 정관 변경이 되고 주주총회 특별결의가 필요합니다. 어차피 상호·목적 때문에 특별결의를 하실 거라 절차는 같지만, <b>개정 정관에 새 주소를 넣어야 하는지가 갈립니다.</b> 이것만 확인되면 나머지 서류가 한 번에 확정됩니다</div></li>
    <li><div class="t">'셀러들의 수다' 상호 중복 확인</div><div class="m">인터넷등기소 법인 상호검색은 24시간 됩니다. <b>같은 관할(의정부지방법원 남양주지원) 안에 동일 상호가 있으면 등기가 반려됩니다.</b> 유사 상호도 같이 보세요</div></li>
    <li><div class="t">서류 작성 — 공증이 없으니 전부 집에서 됩니다</div><div class="m">주주 전원 서면결의서(상호·목적·공고방법·이사 선임) · 이사결정서(본점이전) · 개정 정관 · 주주명부 · 주식회사변경등기신청서 · 신정현 대표님 취임승낙서</div></li>
    <li><div class="t">신정현 대표님께 준비물 전달</div><div class="m">여기가 병목입니다. 본인만 발급받을 수 있는 서류가 있어서 <b>연휴 중에 미리 말해 두셔야 10/12에 움직입니다.</b> 아래 목록 그대로 보내시면 됩니다</div></li>
    <li><div class="t">법인인감카드 위치 확인</div><div class="m">이게 없으면 무인발급기도 등기소 창구도 안 됩니다. 분실했으면 재발급부터 해야 하니 <b>금요일에 있는지 확인</b>해 두세요</div></li>
  </ol>
</div>

<h2>신정현 대표님께 보낼 목록</h2>
<div class="card">
  <p style="margin:0 0 10px">이사로 등기되는 분이라 <b>본인이 직접 준비해야 하는 것</b>이 있습니다. 그대로 복사해 보내시면 됩니다.</p>
  <div class="card" style="background:rgba(127,127,127,.08);margin:0">
  <ul class="list">
    <li><div class="t">개인 인감증명서 1부</div><div class="m">주민센터 창구. 무인발급기로는 안 됩니다</div></li>
    <li><div class="t">개인 인감도장</div><div class="m">인감증명서와 같은 도장이어야 합니다. 인감 미신고 상태면 신고부터 해야 하는데 그건 본인이 직접 방문해야 합니다</div></li>
    <li><div class="t">주민등록초본 1부</div><div class="m">주소와 주민등록번호가 나오는 것. 정부24 온라인·무인발급기 모두 가능합니다</div></li>
    <li><div class="t">취임승낙서에 서명 + 인감 날인</div><div class="m">서식은 루크님이 만들어 드리면 됩니다</div></li>
  </ul>
  </div>
  <div class="note"><b>인감을 신고해 두지 않았을 가능성을 먼저 물어보세요.</b> 인감 신고는 온라인이 안 되고 대리도 안 돼서, 10/12에 주민센터부터 가야 하는 경우가 생깁니다. 그러면 기한이 빡빡해집니다. 대안으로 <b>본인서명사실확인서</b>가 인감증명서를 대체할 수 있는지 등기소에 확인해 두시면 보험이 됩니다 — 그건 수수료가 2028-12-31까지 면제입니다.</div>
</div>

<h2>연휴 끝나고 — 10/12(월)부터</h2>
<div class="card">
  <ol class="tl" style="margin-top:2px">
    <li><div class="t">법인인감증명서 1~2부</div><div class="m">무인발급기(법인인감카드+비밀번호, 1,000원) 또는 남양주지원 등기과 창구(1,200원). 인터넷 예약하면 1,100원이고 <b>예약한 등기소에서만 수령</b>됩니다</div></li>
    <li><div class="t">루크님 개인 인감증명서 1부 + 인감도장</div><div class="m">주민센터 600원. 주주 겸 이사라 서면결의서와 신청서 양쪽에 들어갑니다</div></li>
    <li><div class="t">등록면허세 납부 — WETAX</div><div class="m">서울이 아니니 <b>WETAX</b>입니다. 본점이전은 112,500원, 상호·목적·임원 같은 '그 밖의 등기'는 건당 40,200원 + 지방교육세 20% 기준입니다. <b>금액은 WETAX가 계산해 주는 값을 따르시면 됩니다</b> — 아래 확인 필요 참고</div></li>
    <li><div class="t">등기신청수수료</div><div class="m">전자 6,000원. 방문 접수면 등기소 안 은행에서 납부합니다</div></li>
    <li class="big"><div class="t">남양주지원 등기과 접수 — 늦어도 10/15</div><div class="m">관할은 <b>의정부지방법원 남양주지원 등기과</b>입니다(등기번호 037104). 결과는 보통 2~3일 뒤에 나옵니다</div></li>
  </ol>
</div>

<h2>등기가 끝난 뒤에 따라오는 것</h2>
<div class="card accent">
  <ol class="tl" style="margin-top:2px">
    <li><div class="t">변경된 등기사항전부증명서 발급</div><div class="m">다음 단계의 필수 첨부입니다</div></li>
    <li class="big"><div class="t">사업자등록 정정 — 구리세무서</div><div class="m">10/7에 받으신 취하 통지가 이것 때문이었습니다. <b>등기가 끝나야 낼 서류가 나옵니다.</b> 부가가치세법 제8조⑧에 따라 지체 없이</div></li>
    <li><div class="t">법인인감 재제작 + 개인(改印)신고</div><div class="m">법인인감에 상호가 새겨져 있으면 '셀러들의 수다'로 다시 만들어 등기소에 신고해야 합니다. <b>그 전까지는 기존 인감이 유효</b>하니 등기 서류에는 지금 인감을 쓰시면 됩니다</div></li>
    <li><div class="t">통장·카드·계약서 명의</div><div class="m">법인 계좌와 카드의 상호, 거래처 계약서, 세금계산서 발행 정보. 거래처가 많지 않으니 한 번에 정리하기 좋은 시점입니다</div></li>
  </ol>
</div>

<h2>확인 필요</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">정관의 본점 조항 — '구리시'까지인가 번지까지인가</div><div class="m">금요일 1순위. 이것만으로 개정 정관 문안이 정해집니다</div></li>
    <li><div class="t">신정현 대표님 인감 신고 여부</div><div class="m">미신고면 10/12에 주민센터부터 — 일정이 하루 밀립니다</div></li>
    <li><div class="t">등록면허세 중과 여부 — 112,500원인가 337,500원인가</div><div class="m">구리시는 과밀억제권역이지만 중과(3배) 대상은 '대도시 <b>안으로의</b> 전입'입니다. 구리 안에서 옮기는 관내이전은 전입이 아니라 중과 제외로 보는 것이 일반적이나, <b>제가 확인하지 못했습니다.</b> WETAX에서 계산되는 금액을 따르시고, 애매하면 구리시청 세무과에 물어보세요. 차이는 22만 5천 원이라 일정을 흔들 금액은 아닙니다</div></li>
    <li><div class="t">목적에 넣을 업종 문구</div><div class="m">교육업·창고업을 어떤 문구로 넣을지. 참고로 <b>지방세법 시행령 제26조①의 취득세 중과 제외 업종에 창고업·물류터미널은 들어가고 교육업은 들어가지 않습니다</b> — 꼬마빌딩 매입 때 영향이 있으니 문구를 넉넉히 적어 두는 쪽이 낫습니다</div></li>
    <li><div class="t">'발행할 주식의 총수'를 이번에 올려 둘지</div><div class="m">200주 전부 발행 상태입니다. 나중에 증자하려면 어차피 올려야 하니 이번에 같이 할지 결정</div></li>
    <li><div class="t">신정현 대표님을 사내이사로 할지 공동대표이사로 할지</div><div class="m">직위에 따라 서류와 권한이 달라집니다. 공동대표면 거래 때마다 두 사람 인감이 필요해집니다</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거 · 2026-10-08 확인: 본점이전등기는 실제 이전일로부터 2주 내 신청, 관내이전은 이사회 결의(소규모 법인은 이사결정서로 대체)이며 정관 변경 불필요·관외이전은 주주총회 특별결의와 정관 변경 필요, 등록면허세 112,500원(과밀억제권역 이전 시 337,500원), 자본금 10억 원 미만 법인은 의사록 공증 면제 — 헬프미 법인 본점 이전 등기 안내. 변경등기 공통 서류(변경등기신청서·주주총회 의사록 또는 주주 전원 서면결의서·개정 정관·등록면허세영수필확인서·등기신청수수료 영수증·법인인감증명서·법인인감도장, 대리인 신청 시 위임장)와 '그 밖의 등기' 등록면허세 40,200원 + 지방교육세 8,040원, 등기신청수수료 6,000원, 서울 외 지역은 WETAX 납부 — ZUZU 목적 변경 셀프 등기 안내. 임원 취임등기는 선임 임원당 선임승낙서·개인인감증명서·주민등록등(초)본 각 1부 — ZUZU 임원 취임 셀프 등기 안내. 개인 인감증명서는 무인민원발급기로 발급되지 않고 주민센터 창구 600원이며, 정부24 온라인 무료 발급(2024-09-30 시행)은 일반용 일부로 제한되고 부동산 등기 목적·금융기관 제출용은 제외·본인만 신청 가능, 본인서명사실확인서는 2028-12-31까지 수수료 면제 — 인감증명서 발급 방법 정리. 법인인감증명서는 인터넷 발급이 불가하며 무인발급기(RF 또는 마그네틱 인감카드+비밀번호, 1,000원) 또는 등기소 창구(인터넷 예약 1,100원·미예약 1,200원), 통상 평일 09~18시 운영 — 헬프미 법인인감증명서 발급 방법. 관할 등기소·등기번호·발행주식 총수 200주·공고방법은 2026-10-07 열람한 힐링디어스 주식회사 등기사항전부증명서. <b>등록면허세 중과 적용 여부와 정관의 본점 조항 기재 수준은 확인하지 못했습니다.</b> 이 페이지는 법률 자문이 아닙니다.</div>
"""

# ---------------------------------------------------------------- 등기 서류 양식
FORMS = """
<h1>등기 서류 — 다 만들어 뒀습니다</h1>
<p class="note">출력할 서류 여섯 장은 <b>안내 글자가 한 글자도 없습니다.</b> 열어서 바로 인쇄하고 도장만 찍으면 됩니다. <b>법무사에게 맡기신다면 목록이 달라지니 아래 첫 칸부터 보세요.</b></p>

<h2>법무사에게 맡기면 — 목록이 바뀝니다</h2>
<div class="card red">
  <p style="margin:0 0 10px"><b>줄어듭니다. 대신 하나가 늘어납니다 — 위임장과 법인인감증명서.</b></p>
  <div class="wrapx"><table>
  <tr><th></th><th>법무사에게 줄 것</th><th>누가</th></tr>
  <tr><td>1</td><td><b>등기 위임장</b> — 법무사 양식에 <b>법인인감</b> 날인<small><br>법무사가 양식을 보내줍니다</small></td><td>루크님</td></tr>
  <tr><td>2</td><td><b>법인인감증명서</b> 1~2부<small><br>위임장에 찍은 법인인감을 증명하는 서류<br><b>→ 법무사가 대리 발급 가능</b></small></td><td>법무사<small> 또는 루크님</small></td></tr>
  <tr><td>3</td><td>루크님 개인 인감증명서 1부</td><td>루크님</td></tr>
  <tr><td>4</td><td>루크님 주민등록표 초본 1부</td><td>루크님</td></tr>
  <tr><td>5</td><td>신정현 님 취임승낙서 (인감 날인)</td><td>신정현 님</td></tr>
  <tr><td>6</td><td>신정현 님 개인 인감증명서 1부</td><td>신정현 님</td></tr>
  <tr><td>7</td><td>신정현 님 주민등록표 초본 1부</td><td>신정현 님</td></tr>
  <tr><td>8</td><td><b>결의 내용 확정본</b> — 1번·7번 문서<small><br>목적 41개 · 대표이사 선임 · 정관 전부개정</small></td><td>루크님</td></tr>
  </table></div>
  <p style="margin:14px 0 8px"><b>법인인감증명서는 법무사가 대신 떼옵니다.</b> 직접 접수할 때는 신청서에 찍은 법인인감을 등기소가 인감대지와 대조하면 끝이라 증명서가 필요 없었습니다. 위임을 하면 <b>위임장의 법인인감이 진짜라는 증명</b>이 필요해지는데, 법인인감증명서는 <b>대리인도 발급받을 수 있습니다</b> — 법인인감이 날인된 위임장과 대리인 신분증만 있으면 됩니다. 그래서 루크님이 할 일은 <b>위임장에 법인인감도장을 찍는 것 하나</b>입니다. 그 도장 하나로 등기 위임과 인감증명서 발급 대리가 같이 처리됩니다.</p><p style="margin:0 0 8px">직접 떼실 경우에만 등기소 창구에서 <b>법인인감도장 + 신분증</b>으로 1,200원입니다(인감카드 불필요). <b>월요일에 한 줄 물어보세요</b> — "법인인감증명서는 그쪽에서 떼주시나요, 제가 떼서 드려야 하나요?"</p>
  <p style="margin:0 0 8px"><b>법무사가 알아서 하는 것</b></p>
  <p style="margin:0">변경등기신청서 작성 · 등록면허세 신고납부 · 접수 · 보정 대응. 그래서 <b>WETAX 납부와 신청서 양식은 루크님이 안 하셔도 됩니다</b> — 다만 "등록면허세도 대신 내주시나요"는 확인하세요. 실비로 청구하는 곳도, 미리 받는 곳도 있습니다.</p>
</div>

<h2>그래서 오늘은 — 출력만, 날인은 월요일</h2>
<div class="card gold">
  <p style="margin:0 0 10px"><b>법무사는 보통 자기 양식으로 다시 씁니다.</b> 그게 정상이고 그 편이 안전합니다 — 그 사무소가 관할 등기소에서 통과시켜 본 양식이니까요. 그러면 루크님이 오늘 인감도장을 찍은 서류는 쓰이지 않게 됩니다.</p>
  <p style="margin:0 0 8px"><b>그래도 출력은 하세요.</b> 제가 만든 1번·7번은 '양식'이 아니라 <b>내용 확정본</b>으로서 값이 있습니다. 이게 없으면 법무사가 월요일 통화에서 이렇게 막힙니다 —</p>
  <ul class="list">
    <li><div class="t">"사업목적 뭐 넣으실래요?"</div><div class="m">41개 전문이 7번 문서에 있습니다. 기존 29개를 등기부 원문 그대로 옮겨 둔 것이 핵심입니다</div></li>
    <li><div class="t">"정관 주세요"</div><div class="m">분실입니다. 전부개정으로 간다는 판단과 완성본이 7번 문서에 있습니다</div></li>
    <li class="big"><div class="t">"신정현 님 사내이사로 올리면 되죠?"</div><div class="m">여기서 <b>"대표이사도 같이 선임해 주세요"</b>라고 말하실 수 있어야 합니다. 상법 제383조 제6항 때문입니다. 법무사가 먼저 짚어주면 좋은 사무소이고, 안 짚으면 루크님이 짚으셔야 합니다</div></li>
  </ul>
  <div class="note"><b>월요일 오전 통화에서 한 줄만 물어보세요</b> — "서류는 제가 내용까지 다 만들어 뒀는데, 그쪽 양식으로 다시 쓰실 건가요, 제 걸 쓰셔도 되나요?" 답에 따라 날인 대상이 정해집니다. <b>인감도장은 그 통화 뒤에 찍으세요.</b></div>
</div>

<h2>오늘 밤에 할 일은 사실 하나입니다</h2>
<div class="card accent">
  <p style="margin:0 0 10px;font-size:16px;font-family:'Gowun Dodum',sans-serif"><b>신정현 님께 메시지 보내기</b></p>
  <p style="margin:0 0 10px">법무사를 쓰든 직접 하든 <b>신정현 님 서류 세 가지는 똑같이 필요하고, 가장 오래 걸립니다.</b> 인감 신고가 안 돼 있으면 본인이 평일에 주민센터에 가야 하고, 그게 월요일 오전을 다 먹습니다.</p>
  <p style="margin:0 0 10px"><a href="https://docs.google.com/document/d/1HStgazPdISVboIepxlCnqx_uqeIdcHs-nsgXQr6b3i0/edit"><b>10. 신정현 님께 보낼 메시지 →</b></a> 복사해서 그대로 보내시고, <a href="https://docs.google.com/document/d/1fVeIL6ApZ_255eJ34vcspLi9IaLNfc733lxUHHpQsLY/edit"><b>4. 취임승낙서</b></a>를 PDF로 같이 보내세요.</p>
  <div class="note">그리고 <b>법무사 사무소에 오늘 밤 메일 한 통</b>을 넣어 두시면 월요일 오전이 빨라집니다 — 등기사항전부증명서와 1번·7번 문서를 PDF로 붙이고 "본점이전·상호변경·목적추가·수권주식수·사내이사 취임·대표이사 선임 여섯 건, 기한 10/16입니다. 월요일 오전에 전화드립니다" 두 줄이면 됩니다.</div>
</div>

<h2>지금 출력할 여섯 장 — 바로 누르세요</h2>
<div class="card accent">
  <p style="margin:0 0 12px"><b>안내 글자를 한 글자도 넣지 않았습니다.</b> 열어서 바로 인쇄하고 도장만 찍으시면 됩니다. 편집할 것 없습니다.</p>
  <div class="wrapx"><table>
  <tr><th></th><th>문서</th><th>분량</th><th>찍을 도장</th></tr>
  <tr><td>1</td><td><a href="https://docs.google.com/document/d/1X6D8BlA5qchLLfgK9ae7uyD3JUSD5jzknZI44YYTv4M/edit"><b>주주 전원의 서면결의서</b></a></td><td class="num">4장</td><td><b>개인</b> + 간인</td></tr>
  <tr><td>2</td><td><a href="https://docs.google.com/document/d/1vc-CA7dUbKG-XoLlJZu39L0mCDtYGfOjod959unsh9M/edit"><b>이사결정서 (본점이전)</b></a></td><td class="num">1장</td><td><b>법인</b></td></tr>
  <tr><td>3</td><td><a href="https://docs.google.com/document/d/1Kw2gcbSwQkHEV02ApnajJrWBYTCWv5MYnvcdM6EUbpA/edit"><b>주주명부</b></a></td><td class="num">1장</td><td><b>법인</b></td></tr>
  <tr><td>4</td><td><a href="https://docs.google.com/document/d/1AdOznYRsfb9zblBe8LCjiIVWft3-q5fozYDwUbPoulA/edit"><b>신정현 님께 보낼 것</b></a><small><br>1쪽 취임승낙서 + 준비 안내<br><b>루크님은 출력 안 하셔도 됩니다</b></small></td><td class="num">—</td><td>신정현 본인</td></tr>
  <tr><td>5</td><td><a href="https://docs.google.com/document/d/1aFzYMIRD7iC9z7VlfhrJG03FfopTA3el8Ti25IhVS6A/edit"><b>취임승낙서 — 유믿음</b></a><small><br>대표이사</small></td><td class="num">1장</td><td><b>개인</b></td></tr>
  <tr><td>7</td><td><a href="https://docs.google.com/document/d/1juqQSdMT2BCvAVmp8Pq4ugkQZ5MXAZMvv2CjSLX4_Ss/edit"><b>전부개정 정관</b></a><small><br>목적 41개</small></td><td class="num">5장</td><td><b>법인</b> + 간인</td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>A4 세로, 배율 100%.</b> 각 2부씩 뽑아 두시면 도장이 번져도 다시 안 뽑습니다. 제출은 1부씩입니다.</p>
  <div class="note"><b>같이 열어 둘 문서</b> — <a href="https://docs.google.com/document/d/1qGTITR-dxkSQWbByY00-bG1UnQ5KdlD18Z2HTCP1p6s/edit"><b>9. 날인 위치 + 준비물</b></a>(들고만 보는 문서). 그리고 <b>신정현 님께는 위 4번 링크 하나만</b> 보내시면 됩니다 — 승낙서와 안내가 한 문서에 들어 있고, 다른 서류는 보이지 않습니다.</div>
</div>

<h2>도장은 두 개뿐입니다</h2>
<div class="card">
  <div class="wrapx"><table>
  <tr><th>문서</th><th>어디에</th><th>어느 도장</th></tr>
  <tr><td>1 서면결의서</td><td>마지막 장 '주 주 유 믿 음' 옆 (인)<br><small>+ 장 사이 겹친 자리에 간인</small></td><td><b>루크님 개인 인감</b></td></tr>
  <tr><td>2 이사결정서</td><td>'사 내 이 사 유 믿 음' 옆 (인)</td><td><b>법인인감</b></td></tr>
  <tr><td>3 주주명부</td><td>'사 내 이 사 유 믿 음' 옆 (인)</td><td><b>법인인감</b></td></tr>
  <tr><td>4 취임승낙서 (신정현)</td><td>—</td><td>신정현 님 본인</td></tr>
  <tr><td>5 취임승낙서 (유믿음)</td><td>'성 명 유 믿 음' 옆 (인)</td><td><b>루크님 개인 인감</b></td></tr>
  <tr><td>7 정관</td><td>마지막 장 '대 표 이 사' 옆 (인)<br><small>+ 장 사이 겹친 자리에 간인</small></td><td><b>법인인감</b></td></tr>
  </table></div>
  <p style="margin:14px 0 0"><b>개인 인감은 인감증명서와 같은 그 도장</b>이어야 합니다. 다르면 반려됩니다. <b>법인인감은 현재 '힐링디어스' 것</b>을 씁니다 — 새 상호 도장은 등기가 끝난 뒤에 만듭니다.</p>
  <div class="note"><b>간인 찍는 법.</b> 장을 조금씩 어긋나게 겹쳐 놓고 겹친 경계선 위에 도장을 한 번 찍습니다. 한 번 찍으면 두 장에 반씩 걸립니다. 5장이면 4군데입니다. 스테이플러로 묶고 찍어도 됩니다.</div>
</div>

<h2>준비물 — 루크님</h2>
<div class="card blue">
  <p style="margin:0 0 8px"><b>오늘 (10/9 · 관공서 휴무)</b></p>
  <ul class="list">
    <li><div class="t">서류 6장 출력 → 날인</div></li>
    <li class="big"><div class="t">신정현 님께 10번 문서 전송 + "인감 신고 하신 적 있어요?"</div><div class="m">월요일 일정이 이 한 마디에서 갈립니다</div></li>
    <li><div class="t">상호 중복 확인 — 인터넷등기소 법인 상호검색</div><div class="m">온라인이라 오늘 됩니다. 키프리스에서 상표도 같이</div></li>
    <li><div class="t">사업연도 확인 — 홈택스 법인세 신고내역의 과세기간 한 줄</div><div class="m">작년에 3월에 신고했으면 1/1~12/31 맞습니다</div></li>
    <li><div class="t">변경등기신청서 양식 받아 작성</div></li>
    <li><div class="t">인감카드 사용정지 — 인터넷등기소</div><div class="m">분실하셨으니 정지만 걸어 두세요. 재발급은 등기 후에</div></li>
  </ul>
  <p style="margin:14px 0 8px"><b>월요일 (10/12)</b></p>
  <ul class="list">
    <li><div class="t">개인 인감증명서 1부 — 주민센터 창구 600원</div><div class="m">전국 어디서나. <b>무인발급기 불가.</b> 3개월 이내</div></li>
    <li><div class="t">주민등록표 초본 1부 — 정부24 무료</div><div class="m"><b>주민등록번호 전체 표시</b> 선택 필수</div></li>
    <li><div class="t">등록면허세 납부 — WETAX</div><div class="m">구리시청 세무과에 중과 여부 먼저 확인</div></li>
    <li><div class="t">신정현 님 서류 3종 수령 (원본)</div></li>
    <li><div class="t">법인인감증명서 1~2부 — 등기소 창구 1,200원</div><div class="m">법인인감도장 + 신분증. 인감카드 없어도 됩니다. <b>법무사에게 맡기면 법무사가 대리 발급하므로 루크님은 위임장에 법인인감만 찍으면 됩니다</b></div></li>
    <li class="big"><div class="t">1544-0770 통화 — 네 가지를 한 번에</div><div class="m">① 서면결의서로 가능한지 ② '그 밖의 등기'가 1건인지 4건인지 ③ 본인서명사실확인서를 받아주는지 ④ 신청서를 법인인감 대신 개인 인감으로 낼 수 있는지</div></li>
    <li><div class="t">의정부지방법원 남양주지원 등기과 접수</div><div class="m">수수료 6,000원은 등기소 안 은행에서</div></li>
  </ul>
  <p style="margin:14px 0 8px"><b>들고 갈 것</b></p>
  <p style="margin:0">루크님 개인 인감도장 · 법인인감도장 · 신분증 · 날인 끝낸 서류 6장 · 신정현 님 서류 3종 · 등록면허세 영수필확인서 · 현금 · 클리어파일</p>
</div>

<h2>준비물 — 신정현 님</h2>
<div class="card red">
  <p style="margin:0 0 10px">받아야 할 것 세 가지. <b>전부 원본</b>입니다. 사본·사진은 반려됩니다.</p>
  <ul class="list">
    <li><div class="t">취임승낙서 — 자필 성명 + 인감도장 날인</div><div class="m">내용은 이미 다 채워져 있습니다. 주민번호·주소까지</div></li>
    <li><div class="t">개인 인감증명서 1부</div><div class="m">주민센터 창구 600원 · 본인 · 신분증. <b>무인발급기 불가.</b> 3개월 이내</div></li>
    <li><div class="t">주민등록표 초본 1부</div><div class="m">정부24 무료. <b>주민등록번호 전체 표시</b> 선택 필수</div></li>
  </ul>
  <p style="margin:14px 0 8px"><b>인감 신고를 한 적이 없으면</b></p>
  <p style="margin:0 0 10px">도장과 신분증을 들고 <b>주민등록지 관할 주민센터(남양주시 화도읍)에 본인이 직접</b> 가셔야 합니다. 지문을 찍고 신고한 뒤 그 자리에서 발급됩니다. <b>온라인도 대리도 안 되고 평일만</b> 됩니다.</p>
  <p style="margin:0 0 8px"><b>신정현 님이 안 해도 되는 것</b></p>
  <ul class="list">
    <li><div class="t">법인인감 신고 — 대표권이 없으므로 필요 없습니다</div></li>
    <li><div class="t">등기소 방문 — 루크님이 혼자 접수합니다</div></li>
    <li><div class="t">주소 공개 걱정 — 등기부에 성명과 주민등록번호만 올라갑니다</div><div class="m">상법 제317조 제2항. 주소가 등기되는 것은 대표이사뿐입니다</div></li>
  </ul>
  <div class="note"><b>도장이 없거나 시간이 없으면 본인서명사실확인서.</b> 인감증명서와 같은 효력이고 도장 없이 바로 발급됩니다. 이 경우 승낙서에는 도장 대신 <b>자필 서명</b>만 합니다. 등기소 수용 여부는 1544-0770에 확인하세요.</div>
</div>

<h2>서류를 받으면 네 가지만 대조하세요</h2>
<div class="card">
  <ul class="list">
    <li class="big"><div class="t">초본의 주민등록번호가 990115-1017613과 같은지</div><div class="m">한 자리라도 다르면 나중에 정정등기를 해야 합니다. <b>제가 받은 값이라 반드시 원본과 대조하세요</b></div></li>
    <li><div class="t">인감증명서 발급일이 3개월 이내인지</div></li>
    <li><div class="t">초본의 주민번호 뒷자리가 가려지지 않았는지</div></li>
    <li><div class="t">취임승낙서의 도장이 인감증명서의 도장과 같은지</div></li>
  </ul>
</div>

<h2>먼저 — 신정현 님도 단독으로 회사를 대표하게 됩니다</h2>
<div class="card red">
  <p style="margin:0 0 12px"><b>상법 제383조 제6항</b></p>
  <p style="margin:0 0 12px;padding:12px 14px;border-radius:10px;background:rgba(127,127,127,.09);font-size:14px;line-height:1.75">"자본금 10억 원 미만으로 이사를 1명 또는 2명 둔 회사에서는 <b>각 이사(정관에 따라 대표이사를 정한 경우에는 그 대표이사)가 회사를 대표한다.</b>"</p>
  <p style="margin:0 0 10px">신정현 님을 사내이사로만 올리면 이사가 2명이 됩니다. <b>대표이사를 정하지 않으면 법에 따라 신정현 님도 단독으로 회사를 대표합니다.</b> 회사 명의 계약·대출·법인인감 사용을 혼자 할 수 있게 됩니다.</p>
  <p style="margin:0 0 12px"><b>루크님이 지분 51%를 가지고 있어도 막히지 않습니다.</b> 지분은 주주총회에서 쓰는 힘이고, 대표권은 그것과 별개인 대외적 권한입니다. 51%로는 나중에 해임할 수 있을 뿐, 그 전에 체결된 계약은 유효합니다.</p>
  <p style="margin:0 0 8px"><b>그래서 두 가지를 넣었습니다.</b></p>
  <ul class="list">
    <li><div class="t">1번 서면결의서에 제7호 의안 — 루크님을 대표이사로 선임</div></li>
    <li><div class="t">7번 정관 제25조 — 대표이사 1명만 대표권을 갖고, 대표이사가 아닌 이사는 회사를 대표하지 않는다</div><div class="m">법이 "정관에 따라 대표이사를 정한 경우"라고 열어 둔 문을 쓰는 것입니다</div></li>
  </ul>
  <div class="note"><b>신정현 님께도 이편이 낫습니다.</b> 상법 제317조 제2항은 '회사를 대표할 이사'만 주소까지 등기하고(제9호), 그 밖의 이사는 성명과 주민등록번호만 등기합니다(제8호). 대표이사를 정해 두면 <b>신정현 님 주소는 등기부에 올라가지 않습니다.</b> 등기부는 누구나 열람할 수 있습니다. 각자 대표로 가면 주소가 공개되고 법인인감도 따로 신고해야 합니다.</div>
</div>

<h2>등기부의 수수께끼가 이것으로 풀립니다</h2>
<div class="card">
  <p style="margin:0 0 10px">등기부에 루크님이 <b>'사내이사'인데도 주소가 등기되어 있습니다.</b> 감사 김인숙 님은 성명과 주민등록번호만 있고 주소가 없습니다. 처음엔 왜 다른지 몰랐는데, 제383조 제6항을 보고 나니 설명이 됩니다 — <b>이사가 1명이어서 상법상 대표권이 있었고, 그래서 제317조 제2항 제9호에 따라 주소가 등기된 것</b>입니다.</p>
  <div class="wrapx"><table>
  <tr><th></th><th>등기부 기재</th><th>대표권</th></tr>
  <tr><td>사내이사 유믿음</td><td>성명 · 주민번호 · <b>주소</b></td><td><b>있음</b> (이사 1명)</td></tr>
  <tr><td>감사 김인숙</td><td>성명 · 주민번호</td><td>없음</td></tr>
  <tr><td colspan="3" style="padding-top:12px"><b>이번 등기 후</b></td></tr>
  <tr><td><b>대표이사 유믿음</b></td><td>성명 · 주민번호 · <b>주소</b></td><td><b>있음</b></td></tr>
  <tr><td>사내이사 신정현</td><td>성명 · 주민번호</td><td>없음</td></tr>
  <tr><td>감사 김인숙</td><td>성명 · 주민번호</td><td>없음</td></tr>
  </table></div>
  <p style="margin:12px 0 0">직함이 '대표이사'로 바뀌는 것은 <b>덤으로 따라오는 이득</b>입니다. 은행·거래처·입찰이 요구하는 직함이 '대표이사'이고, 지금은 등기부에 '사내이사'로만 적혀 있어 설명이 필요한 상태였습니다.</p>
</div>

<h2>서류 8장 — 폴더에 있습니다</h2>
<div class="card accent">
  <p style="margin:0 0 12px;font-size:15px"><a href="https://drive.google.com/drive/folders/1jxacOh1iNNmkaA0VJmq8D9QFz9g_WucH"><b>힐링디어스 등기 변경 서류 2026-10 →</b></a></p>
  <div class="wrapx"><table>
  <tr><th></th><th>문서</th><th>할 일</th></tr>
  <tr><td>0</td><td>먼저 읽어주세요</td><td>읽기</td></tr>
  <tr><td>1</td><td>주주 전원의 서면결의서<br><small>상호·목적·공고방법·수권주식수·정관개정·사내이사·<b>대표이사</b> — 의안 7개</small></td><td><b>출력·날인</b></td></tr>
  <tr><td>2</td><td>이사결정서<br><small>본점이전. 날짜 10/2</small></td><td><b>출력·날인</b></td></tr>
  <tr><td>3</td><td>주주명부</td><td><b>출력·날인</b></td></tr>
  <tr><td>4</td><td>취임승낙서 <b>2장</b> + 전달 메시지<br><small>신정현 님(사내이사) · 루크님(대표이사)</small></td><td><b>전송 + 출력</b></td></tr>
  <tr><td>6</td><td>정관 원본 찾는 법</td><td>참고<small> (못 찾아도 됩니다)</small></td></tr>
  <tr><td>7</td><td>전부개정 정관 완성본<small> — 목적 41개</small></td><td><b>출력·날인·간인</b></td></tr>
  <tr><td><b>8</b></td><td><b>준비물 전체 체크리스트</b><br><small>도장·증명서·비용·동선·등기 후 10가지</small></td><td><b>이게 핵심</b></td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>8번이 "서류 말고 뭘 더 준비해야 하나"에 대한 답입니다.</b> 아래는 그 요약입니다.</p>
</div>

<h2>등기소에 내는 것 — 12가지</h2>
<div class="card">
  <p style="margin:0 0 10px">전부 <b>원본</b>이어야 합니다. 사본·사진은 반려됩니다.</p>
  <div class="wrapx"><table>
  <tr><th></th><th>서류</th><th>부수</th><th>날인</th></tr>
  <tr><td>1</td><td>주식회사 변경등기신청서<small> — 인터넷등기소 양식</small></td><td class="num">1</td><td>법인인감</td></tr>
  <tr><td>2</td><td>주주 전원의 서면결의서<small> (문서 1)</small></td><td class="num">1</td><td>루크 개인인감</td></tr>
  <tr><td>3</td><td>이사결정서<small> (문서 2)</small></td><td class="num">1</td><td>루크</td></tr>
  <tr><td>4</td><td>주주명부<small> (문서 3)</small></td><td class="num">1</td><td>법인인감</td></tr>
  <tr><td>5</td><td>전부개정 정관<small> (문서 7)</small></td><td class="num">1</td><td>법인인감 + 간인</td></tr>
  <tr><td>6</td><td>취임승낙서<small> (문서 4) — 신정현 1장 + 루크 1장</small></td><td class="num">2</td><td>각 본인 인감</td></tr>
  <tr><td>7</td><td><b>신정현 님 개인 인감증명서</b></td><td class="num">1</td><td>—</td></tr>
  <tr><td>8</td><td><b>신정현 님 주민등록표 초본</b></td><td class="num">1</td><td>—</td></tr>
  <tr><td>9</td><td><b>루크님 개인 인감증명서</b></td><td class="num">1</td><td>—</td></tr>
  <tr><td>10</td><td><b>루크님 주민등록표 초본</b></td><td class="num">1</td><td>—</td></tr>
  <tr><td>11</td><td>등록면허세 영수필확인서<small> — WETAX</small></td><td class="num">1</td><td>—</td></tr>
  <tr><td>12</td><td>등기신청수수료 영수필확인서<small> — 등기소 내 은행</small></td><td class="num">1</td><td>—</td></tr>
  </table></div>
  <p style="margin:14px 0 8px"><b>세 가지 함정</b></p>
  <ul class="list">
    <li><div class="t">초본은 '주민등록번호 전체 표시'로 떼야 합니다</div><div class="m">뒷자리가 가려진 초본은 반려됩니다. 발급할 때 체크하는 항목입니다</div></li>
    <li><div class="t">인감증명서는 발급일로부터 3개월 이내</div><div class="m">상업등기규칙. 초본도 같은 기준으로 보시면 안전합니다</div></li>
    <li class="big"><div class="t">도장과 서명을 섞으면 안 됩니다</div><div class="m">인감 날인 서류에는 <b>인감증명서</b>, 자필 서명 서류에는 <b>본인서명사실확인서</b>. 날인해야 할 곳에 서명만 하면 보정명령이 나옵니다</div></li>
  </ul>
  <div class="note"><b>법인인감증명서는 제출 목록에 없습니다.</b> 본인이 직접 신청하면 신청서에 날인한 법인인감을 등기소가 인감대지와 대조합니다. 다만 실무가 다를 수 있고 <b>어차피 세무서·은행에서 쓰게 되니</b> 1~2부 떼 두시면 헛걸음이 없습니다. <b>대리인이 접수하면 등기 위임장이 추가로 필요합니다.</b></div>
</div>

<h2>들고 갈 물건 — 서류 말고</h2>
<div class="card gold">
  <ul class="list">
    <li class="big"><div class="t">법인인감도장 — 지금 '힐링디어스' 것</div><div class="m">이번 등기까지는 이 도장을 씁니다. 새 상호 도장은 <b>등기가 끝난 뒤</b>에 만듭니다. 미리 만들면 쓸 데가 없습니다</div></li>
    <li><div class="t">루크님 개인 인감도장</div><div class="m">인감증명서와 <b>같은 도장</b>이어야 합니다. 다르면 반려됩니다</div></li>
    <li><div class="t">루크님 신분증</div></li>
    <li><div class="t">법인인감카드 + 비밀번호 — <b>없어도 됩니다</b></div><div class="m">카드는 <b>무인발급기 전용</b>입니다. 등기소 창구에서는 <b>법인인감도장과 신분증</b>만 있으면 법인인감증명서가 나옵니다(1,200원). 어차피 월요일에 등기소에 가시니 거기서 떼시면 됩니다. <b>카드를 분실하셨다면 아래 칸을 보세요</b></div></li>
    <li><div class="t">현금</div><div class="m">등기신청수수료는 등기소 안 은행에서 냅니다</div></li>
    <li><div class="t">클리어파일</div><div class="m">12가지를 순서대로. 창구에서 순서가 섞이면 시간이 갑니다</div></li>
  </ul>
</div>

<h2>법인인감카드를 분실했을 때 — 등기는 안 막힙니다</h2>
<div class="card gold">
  <p style="margin:0 0 10px"><b>이번 등기에 인감카드는 필요하지 않습니다.</b> 카드는 등기소·법원의 <b>무인발급기에서 법인인감증명서를 뽑는 매체</b>이고, 창구에서 빠르게 처리하는 수단입니다. 창구에서는 <b>법인인감도장 또는 인감카드 중 하나</b>만 있으면 되고, 법인인감증명서는 애초에 등기 제출 목록에도 없습니다.</p>
  <div class="wrapx"><table>
  <tr><th>없는 것</th><th>이번 등기</th><th>해야 할 일</th></tr>
  <tr><td>인감카드</td><td class="num"><b>지장 없음</b></td><td>사용정지 → 재발급</td></tr>
  <tr><td><b>법인인감도장</b></td><td class="num"><b>막힙니다</b></td><td>개인(改印)신고 먼저</td></tr>
  </table></div>
  <p style="margin:14px 0 8px"><b>그래서 먼저 확인할 것은 도장입니다.</b> 설립 때 받은 서류 뭉치(정관·주주명부·등기필증·사업자등록증) 옆에 보통 같이 있습니다. 도장이 있으면 전부 해결됩니다.</p>
  <p style="margin:0 0 8px"><b>카드 분실 — 오늘 할 것</b></p>
  <ul class="list">
    <li class="big"><div class="t">인터넷등기소에서 사용정지 요청</div><div class="m">[신청] → [지원관리] → [인감카드 관리]에서 카드를 찾아 <b>카드번호와 비밀번호를 넣고 정지</b>. <b>이게 급합니다</b> — 분실한 카드로 누군가 법인인감증명서를 뽑으면 회사 명의로 뭐든 할 수 있습니다. 카드번호를 모르시면 월요일에 등기소 창구에서 처리하세요</div></li>
    <li><div class="t">월요일 등기소에서 재발급</div><div class="m">인감카드 재발급신청서(등기소 비치) + <b>법인인감도장</b> + 신분증 + 수수료. 비밀번호 6자리를 새로 등록하고 현장에서 바로 받습니다. 대리인은 법인인감 날인 위임장 추가</div></li>
    <li><div class="t">다만 — 상호가 바뀌니 순서를 생각하세요</div><div class="m">등기가 끝나면 '셀러들의 수다' 법인인감을 새로 만들어 개인(改印)신고를 하게 됩니다. <b>그때 카드도 같이 새로 만드는 게 한 번에 끝납니다.</b> 지금 급하게 재발급하면 2주 뒤에 또 바꿔야 합니다. 나중에 카드를 찾으면 등기소에 반납해야 합니다</div></li>
  </ul>
  <p style="margin:14px 0 8px"><b>도장까지 없을 때 — 개인(改印)신고</b></p>
  <p style="margin:0 0 8px">본점 관할 등기소에서 합니다. 분실한 인감을 폐지하고 새 인감을 등록하는 절차입니다.</p>
  <ul class="list">
    <li><div class="t">개인(改印) 신고서</div><div class="m">등기소 비치 또는 인터넷등기소 양식. <b>대표이사 개인 인감</b>으로 날인합니다</div></li>
    <li><div class="t">대표이사 개인 인감증명서 1부</div><div class="m">발행 3개월 이내. 이번 등기용으로 어차피 떼십니다</div></li>
    <li><div class="t">대표이사 개인 인감도장 + 신분증</div></li>
    <li><div class="t">새 법인인감도장 실물 + 인감대지</div><div class="m">기존 인감과 혼동되지 않게 모양·글꼴을 다르게 하는 편이 좋습니다</div></li>
  </ul>
  <div class="note"><b>도장이 없으면 일정이 꼬일 수 있습니다.</b> 등기부상 상호가 아직 '힐링디어스'라서, 지금 새로 만드는 인감도 <b>'힐링디어스' 이름</b>이어야 합니다. 그러면 2주 뒤 상호변경이 끝난 다음 '셀러들의 수다' 인감을 또 만들어 개인신고를 한 번 더 해야 합니다 — <b>도장 두 번, 신고 두 번</b>입니다. 그래서 <b>변경등기신청서를 법인인감 대신 대표이사 개인 인감으로 낼 수 있는지</b>를 1544-0770에 같이 물어보셔야 합니다. 된다면 개인신고를 등기 후로 미루고 한 번에 끝낼 수 있습니다. <b>저는 이 부분을 확인하지 못했습니다.</b></div>
</div>

<h2>신정현 님이 준비하실 것 — 오늘 꼭 물어볼 한 가지</h2>
<div class="card red">
  <p style="margin:0 0 10px"><a href="https://docs.google.com/document/d/1AdOznYRsfb9zblBe8LCjiIVWft3-q5fozYDwUbPoulA/edit"><b>이 링크 하나만 신정현 님께 보내세요 →</b></a> 1쪽이 취임승낙서, 그 아래가 준비 안내입니다. <b>다른 서류는 들어 있지 않습니다.</b> 요청하는 건 세 가지입니다.</p>
  <ul class="list">
    <li><div class="t">취임승낙서 — 자필 성명 + 인감도장 날인</div><div class="m">내용은 이미 다 채워져 있습니다. 주민번호·주소까지</div></li>
    <li><div class="t">개인 인감증명서 1부</div><div class="m">주민센터 창구 600원. 본인·신분증. <b>무인발급기로는 안 나옵니다</b></div></li>
    <li><div class="t">주민등록표 초본 1부</div><div class="m">정부24 온라인 무료. 주민번호 전체 표시 선택</div></li>
  </ul>
  <p style="margin:14px 0 8px"><b>★ 오늘 꼭 물어보세요 — "인감 신고 하신 적 있으세요?"</b></p>
  <p style="margin:0 0 10px">안 하셨으면 <b>도장과 신분증을 들고 주민등록지 관할 주민센터(남양주시 화도읍)에 본인이 직접</b> 가셔야 합니다. 지문을 찍고 신고한 뒤 그 자리에서 인감증명서가 나옵니다. <b>온라인도 대리도 안 되고 평일만 됩니다.</b> 이게 월요일 일정을 가장 크게 흔드는 변수입니다.</p>
  <div class="note"><b>도장이 없을 때의 탈출구 — 본인서명사실확인서.</b> 인감증명서와 같은 효력이고(본인서명사실 확인 등에 관한 법률), 도장 없이 주민센터에서 바로 발급됩니다. 이 경우 승낙서에는 도장 대신 <b>자필 서명</b>만 합니다. 대리 발급은 안 됩니다. 다만 <b>이번 등기에서 받아주는지는 1544-0770에 확인</b>해야 합니다 — 가능하면 인감증명서가 가장 확실합니다.</div>
</div>

<h2>떼야 하는 증명서 — 어디서, 얼마에</h2>
<div class="card blue">
  <div class="wrapx"><table>
  <tr><th></th><th>어디서</th><th>비용</th></tr>
  <tr><td>개인 인감증명서</td><td>주민센터 창구<br><small>전국 어디서나 · <b>무인발급기 불가</b><br>정부24 온라인은 일반용 일부로 제한</small></td><td class="num">600원</td></tr>
  <tr><td><b>인감 신고·변경</b></td><td><b>주민등록지 관할</b> 주민센터<br><small>본인만 · 도장 + 신분증 + 지문<br><b>대리·온라인 불가</b></small></td><td class="num">—</td></tr>
  <tr><td>주민등록표 초본</td><td>정부24 온라인<br><small>집에서 출력 · 주민번호 전체 표시</small></td><td class="num">무료</td></tr>
  <tr><td>법인인감증명서</td><td>등기소·법원 무인발급기<br><small>법인인감카드 + 비밀번호</small></td><td class="num">1,000원</td></tr>
  <tr><td></td><td>등기소 창구<small> / 인터넷 예약</small></td><td class="num">1,200원<small> / 1,100원</small></td></tr>
  </table></div>
  <div class="note"><b>법인인감증명서는 인터넷 발급이 안 됩니다.</b> 평일 09~18시에 직접 가셔야 합니다. 개인 인감증명서는 반대로 <b>무인발급기가 안 됩니다.</b> 둘을 헷갈려서 헛걸음하는 경우가 많습니다.</div>
</div>

<h2>비용 — 약 19만 원</h2>
<div class="card">
  <div class="wrapx"><table>
  <tr><td>등록면허세 — 본점이전등기</td><td class="num">112,500원</td></tr>
  <tr><td>지방교육세 (20%)</td><td class="num">22,500원</td></tr>
  <tr><td>등록면허세 — 그 밖의 등기<small><br>상호·목적·주식수·임원</small></td><td class="num">40,200원</td></tr>
  <tr><td>지방교육세 (20%)</td><td class="num">8,040원</td></tr>
  <tr><td>등기신청수수료 (창구)</td><td class="num">6,000원</td></tr>
  <tr><td>개인 인감증명서 2부</td><td class="num">1,200원</td></tr>
  <tr><td>법인인감증명서 1부</td><td class="num">1,000원</td></tr>
  <tr><td>주민등록초본 2부</td><td class="num">0원</td></tr>
  <tr><td><b>합계</b></td><td class="num"><b>약 191,500원</b></td></tr>
  </table></div>
  <p style="margin:14px 0 8px"><b>납부 전에 확인할 두 가지 — 금액이 크게 움직입니다</b></p>
  <ul class="list">
    <li class="big"><div class="t">'그 밖의 등기' 40,200원이 1건인가 4건인가</div><div class="m">상호·목적·주식수·임원을 한 신청서에 묶으면 보통 1건으로 보지만 등기소·지자체 실무가 다릅니다. <b>4건이면 등록면허세가 약 19만 원으로 올라갑니다.</b> 1544-0770에 물어보세요</div></li>
    <li class="big"><div class="t">등록면허세 중과 3배(337,500원) 해당 여부</div><div class="m">구리시는 수도권정비계획법상 <b>과밀억제권역</b>입니다. 그런데 지방세법 제28조 제2항의 중과 요건은 <b>'대도시 밖에 있는 법인의 본점을 대도시로 전입'</b>하는 경우입니다. 구리시 → 구리시는 대도시 <b>안에서의 이동</b>이라 전입이 아니므로 중과 대상이 아닐 것으로 보입니다. 다만 차액이 20만 원을 넘으니 <b>WETAX 납부 전에 구리시청 세무과에</b> 한 줄 물어보세요 — "본점을 구리시 안에서 구리시 안으로 옮기는데 중과 대상입니까?"</div></li>
  </ul>
</div>

<h2>과거 지방세 체납이 있어도 등기는 안 막힙니다</h2>
<div class="card">
  <p style="margin:0 0 10px"><b>등기관이 보는 것은 이번 건의 등록면허세 영수필확인서 하나입니다.</b> 지방세징수법 제5조가 납세증명서를 반드시 내라고 정한 경우는 네 가지뿐입니다 — ① 국가·지자체·정부관리기관에서 대금을 받을 때 ② 지방세 납세의무가 있는 외국인이 출국할 때 ③ 내국인이 해외이주·1년 초과 체류 목적으로 거주목적 여권을 신청할 때 ④ 신탁을 원인으로 부동산 소유권을 수탁자에게 이전하는 등기를 신청할 때. <b>법인 변경등기는 여기에 없습니다.</b></p>
  <p style="margin:0 0 10px">등록면허세는 <b>신고납부</b> 세목이라 WETAX에서 이번 건만 따로 신고하고 결제할 수 있습니다. 과거 체납이 있어도 그 결제가 막히지는 않습니다. 다만 <b>WETAX에 로그인하면 미납·체납 내역이 같이 보입니다</b> — 보이는 것과 같이 내야 하는 것은 다릅니다.</p>
  <p style="margin:14px 0 8px"><b>그래도 이번에 같이 확인하실 이유 두 가지</b></p>
  <ul class="list">
    <li class="big"><div class="t">체납이 있으면 지방세 납세증명서가 안 나옵니다</div><div class="m">납세증명서는 '다른 체납액이 없다'는 증명이라, 징수유예·회생파산 관련이 아닌 체납이 있으면 증명이 안 됩니다. <b>정부지원사업·관급계약·대출 심사에서 바로 막히는 서류</b>입니다. 지원사업을 보고 계시니 이게 등기보다 실질적입니다</div></li>
    <li><div class="t">가산금이 계속 붙고, 오래 가면 법인 예금이 압류됩니다</div></li>
  </ul>
</div>

<h2>지방교육세 단독 체납은 없습니다 — 어디에 붙은 건지가 핵심</h2>
<div class="card gold">
  <p style="margin:0 0 10px"><b>지방교육세는 독립 세목이 아니라 다른 세금에 얹히는 부가세입니다.</b> 취득세·등록면허세·주민세·재산세·자동차세·담배소비세·레저세에 붙습니다. 그래서 "지방교육세를 안 냈다"면 <b>본세를 같이 안 낸 것</b>이고, 어느 본세인지가 금액을 결정합니다.</p>
  <div class="wrapx"><table>
  <tr><th>후보</th><th>가능성</th><th>왜</th></tr>
  <tr><td><b>주민세 사업소분</b></td><td class="num"><b>높음</b></td><td>고지서가 안 오는 <b>신고납부</b> 세목</td></tr>
  <tr><td>과거 등기의 등록면허세</td><td class="num">낮음</td><td>영수필확인서 없이는 등기가 안 됨</td></tr>
  <tr><td>자동차세·재산세</td><td class="num">낮음</td><td>고지서가 날아옴</td></tr>
  </table></div>
  <p style="margin:14px 0 8px"><b>주민세 사업소분 — 법인이 가장 자주 빠뜨립니다</b></p>
  <ul class="list">
    <li><div class="t">과세기준일 매년 7월 1일, 신고납부 8월 1일~31일</div><div class="m">사업소를 둔 법인은 매출이 0이어도 납세의무자입니다. <b>고지서가 오지 않고 스스로 신고하는 세목</b>이라 모르고 넘어가기 쉽습니다</div></li>
    <li><div class="t">법인 기본세액 5만 / 10만 / 20만 원 — 자본금 규모별</div><div class="m">자본금 100만 원이면 <b>5만 원</b>입니다. 연면적이 330㎡를 넘으면 1㎡당 250원이 더 붙지만 비상주 사무실 1.7㎡는 해당 없습니다</div></li>
    <li><div class="t">여기에 지방교육세가 얹힙니다</div><div class="m">기본세액의 10%, 인구 50만 이상 시는 25%가 적용될 수 있습니다. <b>루크님이 기억하시는 '지방교육세'가 이것일 가능성이 가장 큽니다</b></div></li>
    <li class="big"><div class="t">설립이 2022년 3월이면 2022·2023·2024·2025·2026 다섯 번이 지나갔습니다</div><div class="m">한 해에 5만 원대라 전부 밀려 있어도 <b>원금은 30만 원 안쪽</b>입니다. 가산금이 붙어도 감당 가능한 금액이고, 지금 털어 두면 납세증명서가 깨끗해집니다</div></li>
  </ul>
  <div class="note"><b>관할이 두 곳일 수 있습니다.</b> 등기부상 본점 이력이 남양주시 별내동 → 구리시 갈매동 → 구리시이므로, <b>남양주시 분과 구리시 분이 따로 남아 있을 수 있습니다.</b> WETAX는 전국이 통합 조회되니 한 번에 보입니다(서울만 ETAX 별도).</div>
</div>

<h2>지금 5분 — 체납이 있는지 확인하는 가장 빠른 방법</h2>
<div class="card accent">
  <ul class="list">
    <li class="big"><div class="t">WETAX에서 '지방세 납세증명서' 발급을 시도해 보세요</div><div class="m"><b>나오면 체납 없음, 안 나오면 체납 있음</b>입니다. 미납내역을 하나하나 뒤지는 것보다 빠른 판별법입니다. 법인 로그인에는 법인 공동인증서가 필요합니다</div></li>
    <li><div class="t">안 나오면 WETAX 미납내역 조회로 세목·연도·금액을 확인</div><div class="m">세목이 '주민세 사업소분'이면 위 설명대로입니다</div></li>
    <li><div class="t">월요일 구리시청 세무과 통화에 한 줄 추가</div><div class="m">등록면허세 중과를 물어볼 때 <b>"우리 법인 지방세 체납 있나요? 주민세 사업소분 신고가 빠진 해가 있나요?"</b>를 같이. 남양주시 분이 따로 있으면 남양주시청에도 한 통</div></li>
  </ul>
  <div class="note">이번 등기와는 <b>별개로 처리하시면 됩니다.</b> 등록면허세는 이번 건만 신고·납부하고 접수하시고, 체납은 등기 끝난 뒤에 정리해도 됩니다. 순서를 섞어서 등기 기한(10/16)을 놓치는 것이 훨씬 비쌉니다.</div>
</div>

<h2>남은 확인 하나 — 사업연도</h2>
<div class="card gold">
  <p style="margin:0 0 10px">전부개정 정관 제29조에 <b>매년 1월 1일 ~ 12월 31일</b>로 적었습니다. 등기부에 나오지 않는 항목이라 <b>제가 가장 흔한 값으로 쓴 것</b>입니다.</p>
  <p style="margin:0 0 8px"><b>혼자 1분 안에 확인하는 방법 — 작년에 법인세를 몇 월에 신고했는지만 보세요.</b> 법인세 신고기한은 사업연도 종료일로부터 3개월 이내라서 역산이 됩니다.</p>
  <div class="wrapx"><table>
  <tr><th>신고한 달</th><th>결산일</th><th>사업연도</th></tr>
  <tr><td><b>3월</b></td><td>12월 31일</td><td class="num"><b>1/1~12/31 — 맞습니다</b></td></tr>
  <tr><td>6월</td><td>3월 31일</td><td class="num">4/1~3/31</td></tr>
  <tr><td>9월</td><td>6월 30일</td><td class="num">7/1~6/30</td></tr>
  </table></div>
  <p style="margin:12px 0 0">홈택스 법인세 신고내역을 열면 과세기간이 <b>"2025-01-01 ~ 2025-12-31"</b> 식으로 찍혀 있습니다. 그 한 줄만 보시면 끝입니다. 기장 세무사무소에 한 줄 보내는 것도 같은 속도입니다.</p>
  <div class="note"><b>왜 맞춰야 하나.</b> 실제가 다른데 1/1~12/31로 적으면 이 정관이 '사업연도를 변경한 문서'가 됩니다. 사업연도 변경은 주주총회 특별결의와 세무서 신고가 따로 필요한 별건이라, 신고 없이 정관만 바꾸면 <b>정관과 세무신고가 어긋난 상태로 남습니다.</b> 그러면 정기주주총회 시기(정관상 사업연도 종료 후 3개월 이내)와 재무제표 승인 시점도 실제와 안 맞게 됩니다. <b>등기에는 지장이 없습니다</b> — 등기관은 사업연도를 보지 않습니다. 새로 쓰는 정관에 틀린 한 줄을 영구히 남기지 않기 위한 확인입니다. 다르면 7번 문서 제29조의 날짜만 고치세요.</div>
</div>

<h2>오늘 (10/9 · 한글날 — 관공서 휴무)</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">사업연도 확인</div><div class="m">홈택스 과세기간 한 줄, 또는 세무사무소에 카톡 한 줄</div></li>
    <li class="big"><div class="t">신정현 님께 4번 문서 전송 + "인감 신고 하셨어요?" 확인</div><div class="m">안 하셨으면 월요일 오전이 주민센터로 먼저 갑니다. 오늘 알아야 일정이 안 깨집니다</div></li>
    <li><div class="t">상호 중복 확인 — 인터넷등기소 법인 상호검색</div><div class="m">온라인이라 오늘 됩니다. 같은 관할(의정부지방법원 남양주지원)에 동일 상호가 있으면 등기가 안 됩니다. <b>상표권은 별개입니다</b> — '셀러들의 수다'가 타인의 등록상표면 상호 등기는 되더라도 사용에서 다툼이 생깁니다. 키프리스에서 같이 검색해 두세요</div></li>
    <li><div class="t">문서 1·2·3·7 출력 → 날인</div><div class="m">루크님 개인 인감도장 + 법인인감도장. 정관은 간인까지</div></li>
    <li><div class="t">인터넷등기소에서 변경등기신청서 양식 받아 작성</div></li>
    <li><div class="t">법인인감카드 위치 확인</div></li>
  </ul>
</div>

<h2>월요일 (10/12)</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">주민센터 — 루크님 인감증명서 1부</div><div class="m">600원. 전국 어디서나 됩니다</div></li>
    <li><div class="t">정부24 — 루크님 주민등록초본 1부</div><div class="m">무료. 집에서 출력</div></li>
    <li class="big"><div class="t">1544-0770 통화 — 세 가지를 한 번에</div><div class="m">① 서면결의서로 가능한지 ② '그 밖의 등기' 등록면허세 건수 ③ 본인서명사실확인서 수용 여부 <b>④ 변경등기신청서를 법인인감 대신 대표이사 개인 인감으로 낼 수 있는지</b>(인감도장을 못 찾았을 때를 대비)</div></li>
    <li><div class="t">구리시청 세무과 — 등록면허세 중과 여부</div></li>
    <li><div class="t">WETAX에서 등록면허세 납부 → 영수필확인서 출력</div><div class="m">서울이 아니라 WETAX입니다</div></li>
    <li><div class="t">신정현 님 서류 수령 — 원본</div></li>
    <li><div class="t">법인인감증명서 1~2부</div></li>
    <li><div class="t">의정부지방법원 남양주지원 등기과 접수</div><div class="m">등기신청수수료 6,000원은 등기소 안 은행에서</div></li>
  </ul>
  <div class="note">월요일에 다 못 해도 됩니다. <b>기한은 10/16(금)</b>입니다. 다만 보정명령이 나올 여유를 두려면 월·화 접수가 안전합니다 — 보정은 보통 며칠 안에 고칠 수 있지만, 금요일에 접수했다가 보정이 나오면 기한을 넘깁니다.</div>
</div>

<h2>등기가 끝난 뒤 — 순서가 중요합니다</h2>
<div class="card accent">
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">등기사항전부증명서 발급</div><div class="m">새 상호·새 본점·새 임원이 찍힌 것</div></li>
    <li class="big"><span class="tag p0">2</span><div class="t">사업자등록 정정 — 구리세무서, 이전일 10/2로</div><div class="m">이 순서를 지켜야 합니다. <b>등기 → 등기사항전부증명서 → 사업자등록 정정.</b> 10/7에 정정이 취하된 건 등기가 아직 안 돼 있었기 때문입니다. 필요: 등기사항전부증명서, 사업자등록증 원본, 사무실 계약서, 법인인감증명서</div></li>
    <li><span class="tag p0">3</span><div class="t">법인인감 재제작 → 개인(改印)신고</div><div class="m">상호가 바뀌므로 필수입니다. 등기소에 신고한 뒤 새 법인인감증명서를 받으세요</div></li>
    <li class="big"><span class="tag p1">4</span><div class="t">리카 공유오피스에 상호 변경 통지</div><div class="m">놓치기 쉽습니다. 계약서에 <b>"우편물 수취 후 1달 경과 시 폐기"</b> 조항이 있습니다. 사무실 측이 '힐링디어스'만 알고 있으면 <b>'셀러들의 수다' 명의 우편물을 반송하거나 폐기</b>할 수 있습니다. 등기소 보정명령과 세무서 안내가 이 주소로 갑니다</div></li>
    <li><span class="tag p1">5</span><div class="t">4대보험 사업장 소재지·상호 변경</div><div class="m">건강보험 EDI 또는 공단 지사</div></li>
    <li><span class="tag p1">6</span><div class="t">법인 통장·카드 상호 변경 — 은행 방문</div><div class="m">등기사항전부증명서 + 사업자등록증 + 법인인감증명서 + 법인인감도장 + 대표 신분증</div></li>
    <li><span class="tag p1">7</span><div class="t">통신판매업 변경신고 — 구리시청</div><div class="m">목적에 전자상거래 및 통신판매업이 있습니다. 상호·소재지가 바뀌면 변경신고 대상입니다</div></li>
    <li><span class="tag p1">8</span><div class="t">스마트스토어·오픈마켓 사업자 정보 수정</div><div class="m">홈페이지·쇼핑몰의 사업자정보 표시도 같이</div></li>
    <li><span class="tag p1">9</span><div class="t">거래처 통지 + 세금계산서 발행 정보 수정</div></li>
    <li class="big"><span class="tag p2">10</span><div class="t">2027-10-01을 지금 캘린더에 등록</div><div class="m">사무실 계약만료(2027-11-01) 1개월 전. 계약서 위임장에 <b>"연락 부재로 1개월 경과 시 대리인이 세무서에 사업자등록 말소를 위임한다"</b>는 조항에 서명하셨습니다</div></li>
  </ul>
</div>

<h2>이번 등기에 안 들어가는 것</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">지분 51 : 26 : 23</div><div class="m">주주는 등기부에 올라가지 않습니다. 200주로 102 / 52 / 46주가 정확히 나눠지니 <b>양도로 가면 등기소에 갈 일이 없고</b>, 증자로 가면 정수가 안 맞습니다</div></li>
    <li><div class="t">감사 김인숙 님</div><div class="m">변경이 없어 서류에 등장하지 않습니다. 2025.03.16 중임이라 다음 만료는 2028년 3월 전후입니다</div></li>
    <li><div class="t">자본금 100만 원</div><div class="m">이번에 바뀌지 않습니다. 올리는 것은 '발행할 주식의 총수' 한도뿐입니다</div></li>
    <li class="big"><div class="t">취득세 중과 — 등록면허세 중과와 전혀 다른 세금입니다</div><div class="m">설립일 2022-03-16 + 5년 = <b>2027-03-16 이후</b>에 부동산을 사야 유리합니다. 7번 정관의 <b>창고업·물류터미널 운영업</b> 두 줄이 그때 세금을 가릅니다 — 지방세법 시행령 제26조 제1항의 중과 제외 업종에 이 둘은 들어가고 <b>교육업은 안 들어갑니다</b></div></li>
  </ul>
</div>

<h2>2028년 3월을 미리 적어 두세요</h2>
<div class="card">
  <p style="margin:0">루크님과 감사 김인숙 님은 <b>2025.03.16 중임</b>이라 다음 만료가 2028년 3월 전후입니다. 신정현 님은 2026.10.12 취임이라 2029년 10월입니다. <b>만료 시점이 갈라집니다</b> — 2028년 3월에 중임등기를 한 번 더 해야 하고, 그걸 놓치면 상법 제635조에 따라 과태료(500만 원 이하)가 나옵니다. 지금 캘린더에 넣어 두시는 게 가장 쌉니다.</p>
</div>

<div class="src" style="margin-top:14px">근거 · 회사 정보(등기번호 037104 · 등록번호 284111-0371040 · 상호 힐링디어스 주식회사 · 본점 경기도 구리시 갈매순환로 188 제알토 현대클러스터동 제7층 제에이에이07-0009호 · 1주 5,000원 · 발행할 주식의 총수 200주 · 발행주식총수 200주 · 자본금 1,000,000원 · 공고방법 수원시 내에서 발행하는 일간 경기신문 · 목적 29개와 부대사업 일체 · 사내이사 유믿음(주소 등기)과 감사 김인숙(주소 미등기) 2025.03.16 중임 · 회사성립 2022.03.16 · 본점 이력 3회 · 관할 의정부지방법원 남양주지원 등기과)는 <b>2026-10-07 06:17 열람 등기사항전부증명서(말소사항 포함)</b>. 신정현 님 주민등록번호·주소는 2026-10-09 루크님 제공. 새 본점과 계약 조건은 리카 공유오피스 구리점 사무실 시설사용 계약서. <b>상법 제383조 제6항</b> — 자본금 10억 원 미만으로 이사를 1명 또는 2명 둔 회사에서는 각 이사(정관에 따라 대표이사를 정한 경우에는 그 대표이사)가 회사를 대표하며 이사회 기능도 이사 또는 대표이사가 담당, 2026-10-09 확인. <b>상법 제317조 제2항 제9호</b> — 회사를 대표할 이사 또는 집행임원의 성명·주민등록번호 및 주소를 등기, 2026-10-09 확인. 상법 제182조(본점이전 2주)·제183조·제396조·제635조, 제289조 제2항과 제437조의 4배 제한 삭제(각 2011년·1995년 개정) — 2026-10-08 확인. 자본금 10억 원 미만 소규모회사의 의사록 공증 면제·주주 전원 서면결의 갈음·이사 1~2명 가능 — 2026-10-08 확인. 임원 취임등기 제출서류(변경등기신청서·의사록 또는 서면결의서·취임승낙서·취임 임원당 개인인감증명서 1부·주민등록등(초)본 1부·정관·등록면허세영수필확인서·등기신청수수료 6,000원, 대리 접수 시 위임장)와 법인인감증명서·주주 인감증명서가 등기 제출목록에 없다는 점 — 2026-10-09 확인(ZUZU 임원 셀프등기 안내, 헬프미 임원 취임등기 안내). 등기 제출용 인감증명서는 발행일로부터 3개월 이내(상업등기규칙) — 2026-10-09 확인. 본인서명사실확인서는 인감증명서와 같은 효력(본인서명사실 확인 등에 관한 법률)이며 대리 발급 불가, 인감 날인 서류에 서명만 하면 보정명령 가능 — 2026-10-09 확인. 개인 인감증명서 600원·무인발급기 불가, 인감 신고는 주민등록지 관할 주민센터에서 도장·신분증·지문으로 본인만 가능, 법인인감증명서는 무인발급기 1,000원(법인인감카드+비밀번호)·창구 1,200원·인터넷 예약 1,100원이며 인터넷 발급 불가 — 2026-10-08~09 확인. 등록면허세 본점이전 112,500원·그 밖의 등기 40,200원·지방교육세 20%, 서울 외 지역은 WETAX — 2026-10-08 확인. 지방세법 제28조 제2항의 중과 요건이 '대도시 밖에 있는 법인의 본점을 대도시로 전입'하는 경우라는 점 — 2026-10-09 확인(대법원 2019.1.10. 선고 2017두31538 판결 보도자료). 법인세 신고기한은 사업연도 종료일로부터 3개월 이내이고 사업연도 변경에는 주주총회 특별결의와 세무서 신고가 필요하며 사업연도는 등기사항이 아니라는 점 — 2026-10-09 확인. 지방세법 제13조 제2항과 같은 법 시행령 제26조 제1항의 취득세 중과 제외 업종에 창고업·물류터미널이 포함되고 교육업은 미포함 — 2026-10-07 확인. 지방세징수법 제5조 제1항의 납세증명서 제출 대상은 ① 국가·지방자치단체·정부관리기관으로부터 대금을 받을 때 ② 지방세 납세의무가 있는 외국인의 출국 ③ 내국인의 해외이주 또는 1년 초과 체류 목적 거주목적 여권 신청 ④ 신탁을 원인으로 한 부동산 소유권 이전등기 신청 네 가지이며 법인등기 신청은 포함되지 않고, 납세증명서는 징수유예·회생파산 관련을 제외한 다른 체납액이 없다는 증명이라는 점 — 2026-10-09 확인. 지방교육세 과세대상에 취득세·등록면허세·주민세·재산세·자동차세 등이 포함된다는 점, 주민세 사업소분의 과세기준일 7월 1일·신고납부기간 8월 1~31일·사업소를 둔 법인은 납세의무자·법인 기본세액 자본금 규모별 5만/10만/20만 원·연면적 330㎡ 초과분 1㎡당 250원·기본세액에 지방교육세 10%(인구 50만 이상 시 25%) 부가 — 2026-10-09 확인(2차 자료 기준이므로 금액과 가산세 특례는 구리시청 세무과 확인 필요). <b>확인하지 못한 것 — 등록면허세 중과 해당 여부, '그 밖의 등기' 건수 계산, 관할 등기소의 서면결의서·본인서명사실확인서 수용 여부, 변경등기신청서를 대표이사 개인 인감으로 낼 수 있는지, 전자신청 시 수수료 할인액, 인감카드 재발급 수수료, 주민세 사업소분 가산세 면제 특례의 적용 범위, 이 법인의 실제 지방세 체납 유무. 위 서류는 실무 안내와 법령을 바탕으로 클로드가 작성한 초안이며 법률 자문이 아닙니다.</b></div>
"""

# ---------------------------------------------------------------- 박종혁 본부장 협업 평가
PARK = """
<h1>박종혁 본부장 협업 — 평가</h1>
<p class="note">10/9 회의 녹음 <b>119분 424개 발언 전체</b>를 읽고 썼고, <b>10/10 루크님 반론을 받아 네 군데를 고쳤습니다.</b> 손익분기는 수강생 21~33명입니다. 숫자는 넉넉히 넘습니다 — <b>남은 쟁점은 금액이 아니라 타이밍 하나와 정의 하나</b>입니다.</p>
<div class="card accent" style="margin-bottom:14px">
  <p style="margin:0 0 10px"><b>10/10 — 제가 접는 네 가지</b></p>
  <ul class="list">
    <li><div class="t">"박종혁 본인의 실적 숫자가 없다" — 철회합니다</div><div class="m">루크님이 <b>첫 강의를 같이 만들면서 성과를 함께 냈다</b>고 하셨습니다. 그건 녹음에 적힌 숫자보다 강한 증거입니다. 제가 "녹음에 없다"를 "모른다"로 번역한 게 과했습니다</div></li>
    <li><div class="t">"고정급의 성질이 미정" — 닫혔습니다</div><div class="m">첫 3개월은 선투자, 4개월째부터 차감. 이미 합의하신 내용이었습니다</div></li>
    <li><div class="t">"비대칭을 모르고 계실 것" — 틀렸습니다</div><div class="m">과거 성과에 대한 존중과 의사결정권 이전의 대가로 <b>알고 선택한 구조</b>였습니다. 숫자는 그대로 두되 해석을 고쳤습니다</div></li>
    <li><div class="t">"매출이 안 날 위험" — 동의합니다</div><div class="m">제 계산에서도 손익분기 전환율이 1% 안쪽이고 루크님 과거 전환율은 3%입니다. <b>모객이 되면 매출은 납니다.</b> 위험은 전환이 아니라 모객입니다</div></li>
  </ul>
</div>

<h2>먼저 — 기억하시는 것과 녹음이 다른 한 가지</h2>
<div class="card red">
  <p style="margin:0 0 10px">"1월달에 1번 쉬고 내 보자"로 기억하고 계신데, <b>녹음에 '쉰다'는 말은 없습니다.</b></p>
  <p style="margin:0 0 10px;padding:12px 14px;border-radius:10px;background:rgba(127,127,127,.09);font-size:14px;line-height:1.75"><b>[61:28] 박종혁</b> — "지금부터 삼 개월이면 일월이에요. 내년. 1월은 그래도 첫 시작이니까 가장 기대할 만한 수치잖아요. <b>1월달에 어느 정도 3개월 동안 모객을 한 다음에 1월달에 터트린다</b>는 생각을 가지고 있거든요."</p>
  <p style="margin:0"><b>10~12월은 쉬는 기간이 아니라 가장 바쁜 3개월입니다.</b> 그리고 그 3개월의 주연은 루크님입니다 — 다마고치 채널이 "멘토는 똑같고 멘티만 바뀌는" 포맷이라, 매주 촬영에 들어가셔야 합니다. '쉬고'로 잡아 두면 10월 일정이 바로 깨집니다.</p>
</div>

<h2>돈 — 루크님이 3개월에 얼마를 쓰나</h2>
<div class="card">
  <div class="wrapx"><table>
  <tr><th></th><th>월</th><th>3개월</th><th>근거</th></tr>
  <tr><td>박종혁 고정급</td><td class="num">300만</td><td class="num">900만</td><td><small>[76:49] "현재는 300이긴 합니다"</small></td></tr>
  <tr><td>광고비</td><td class="num">300만</td><td class="num">900만</td><td><small>[60:41] "한 달에 300은 태워야"</small></td></tr>
  <tr><td>PD 외주</td><td class="num">미정</td><td class="num"><b>미정</b></td><td><small>[54:56] "제가 부담할 순 없어요"</small></td></tr>
  <tr><td><b>합계</b></td><td class="num"><b>600만+</b></td><td class="num"><b>1,800만+</b></td><td></td></tr>
  </table></div>
  <p style="margin:14px 0 8px"><b>그런데 1,000만원이라는 숫자가 두 가지 뜻으로 쓰였고, 정정되지 않았습니다.</b></p>
  <div class="wrapx"><table>
  <tr><th></th><th>말한 내용</th><th>3개월 총액</th></tr>
  <tr><td>박종혁 [56:35]</td><td>"3개월 기준으로 천만 원" — <b>PD 인건비 + 본인 고정비 + 구글·메타 광고비 전부 포함</b></td><td class="num">1,000만</td></tr>
  <tr><td>루크님 [75:24]</td><td>"운영 비용이 한 1,000만원에 광고비는 한 달에 300만원 정도, 그러면 한 달에 제가 내야 되는 돈이 600, 700만원"</td><td class="num">1,900만</td></tr>
  <tr><td><b>실제 산술</b></td><td><b>고정급만 900만이라 1,000만 안에 광고비·PD가 들어갈 자리가 없습니다</b></td><td class="num"><b>1,800만 + PD</b></td></tr>
  </table></div>
  <div class="note"><b>박종혁이 1,000만을 말한 3분 뒤에 광고비 300을 따로 말하고, 20분 뒤에 고정급 300을 또 따로 말했습니다.</b> 루크님이 75:24에서 "그럼 월 600~700이네요"로 다시 계산했을 때 <b>박종혁은 정정하지 않았습니다.</b> 즉 두 분이 서로 다른 총액을 머릿속에 두고 악수했을 가능성이 큽니다. <b>2월에 "원래 1,000만이라고 하셨잖아요"가 나오는 지점입니다.</b> PD 단가가 안 정해진 것도 같은 구멍입니다 — 월 100만이냐 250만이냐에 따라 3개월에 300만~750만이 움직입니다.</div>
</div>

<h2>손익분기 — 21명이냐 33명이냐</h2>
<div class="card gold">
  <p style="margin:0 0 10px">강의가 180만([58:33]), PG 4%, 비용 2,250만(고정급 900 + 광고 900 + PD 450 가정) 기준입니다. <b>6:4의 분모가 무엇이냐에 따라 손익분기가 12명 벌어집니다.</b></p>
  <div class="wrapx"><table>
  <tr><th></th><th>A안 — 매출의 6:4<br><small>비용은 전부 루크님</small></th><th>B안 — 비용 차감 후 6:4<br><small>광고·PD를 먼저 빼고 나눔</small></th></tr>
  <tr><td><b>루크님 손익분기</b></td><td class="num"><b>33명</b></td><td class="num"><b>21명</b></td></tr>
  <tr><td>필요 매출</td><td class="num">5,940만</td><td class="num">3,780만</td></tr>
  <tr><td>필요 전환율<small><br>카페 3,000명 기준</small></td><td class="num">1.1%</td><td class="num">0.7%</td></tr>
  </table></div>
  <p style="margin:14px 0 8px"><b>인원별 루크님 손익</b></p>
  <div class="wrapx"><table>
  <tr><th>수강생</th><th>매출</th><th>A안 루크</th><th>B안 루크</th><th>박종혁<small><br>A안 + 고정급</small></th></tr>
  <tr><td>0명</td><td class="num">0</td><td class="num">−2,250만</td><td class="num">−1,440만</td><td class="num"><b>+900만</b></td></tr>
  <tr><td><b>21명</b></td><td class="num">3,780만</td><td class="num">−798만</td><td class="num"><b>+12만</b></td><td class="num">+3,077만</td></tr>
  <tr><td>30명</td><td class="num">5,400만</td><td class="num">−176만</td><td class="num">+634만</td><td class="num">+4,010만</td></tr>
  <tr><td><b>33명</b></td><td class="num">5,940만</td><td class="num"><b>+31만</b></td><td class="num">+841만</td><td class="num">+4,321만</td></tr>
  <tr><td>60명</td><td class="num">1억 800만</td><td class="num">+1,897만</td><td class="num">+2,707만</td><td class="num">+7,121만</td></tr>
  <tr><td>90명</td><td class="num">1억 6,200만</td><td class="num">+3,971만</td><td class="num">+4,781만</td><td class="num">+1억 221만</td></tr>
  <tr><td>300명<small><br>박종혁 목표</small></td><td class="num">5억 4,000만</td><td class="num">+1억 8,486만</td><td class="num">+1억 9,296만</td><td class="num">+3억 2,004만</td></tr>
  </table></div>
  <div class="note"><b>맨 윗줄과 21명 줄을 같이 보세요.</b> 하나도 안 팔리면 박종혁은 +900만이고 루크님은 −2,250만입니다. <b>루크님이 겨우 본전인 21명 지점에서 박종혁은 이미 3,077만을 가져갑니다.</b> 루크님 철학대로 "책임지는 사람이 6"인 건 알겠는데, <b>이 구조에서 현금 리스크를 지는 사람은 루크님이고 책임의 방향과 반대입니다.</b></div>
</div>

<h2>구조를 숫자 없이 한 장으로</h2>
<div class="card red">
  <div class="wrapx"><table>
  <tr><th></th><th>박종혁</th><th>루크님</th></tr>
  <tr><td>하방</td><td><b>보호됨</b> — 고정급 900만</td><td><b>노출됨</b> — 1,800만+ 전액</td></tr>
  <tr><td>상방</td><td><b>60%</b></td><td>40%</td></tr>
  <tr><td>현금 투입</td><td class="num">0원</td><td class="num">1,800만+</td></tr>
  <tr><td>전력 투구</td><td><b>겸업 자유</b><small><br>[80:05] 루크님: "투잡을 하든 쓰리잡을 하시든 아예 상관없거든요"</small></td><td>본인 사업 + 촬영 주연</td></tr>
  </table></div>
  <p style="margin:14px 0 0"><b>이건 알고 선택한 구조입니다.</b> 루크님이 [82:44]에서 직접 말한 그대로고요 — "수익을 많이 드리는 거는 최종적으로 결정하시는 거에 대한 자유도 드리는 거라서, 여태까지 해오셨던 퍼포먼스나 결과물들에 대한 존중의 의미." 10/10에 덧붙이신 근거도 같은 방향입니다 — <b>첫 강의를 같이 만들며 함께 성과를 냈고, 그가 만들어준 수익이 컸으니 선투자로 본다.</b> 과거 실적에 값을 매겨 선투자하는 건 일관된 판단이고, 비대칭의 크기도 알고 택하신 겁니다. <b>그래서 이 표는 "고쳐야 할 문제"가 아니라 "석 달 동안 어디까지 버틸 수 있는지를 재는 자"으로 보시면 됩니다.</b></p>
  <div class="note"><b>한 가지만 짚어 두면 — 초월스토리 건과 정확히 반대 포지션입니다.</b> 거기서는 루크님이 8% 수수료로 하방을 보호받고 광고비 리스크의 20%만 졌습니다. 여기서는 하방 보호가 없고 리스크 100%를 집니다. 각각은 합리적인데 <b>같은 석 달에 겹치면 현금이 한 방향으로만 흐릅니다.</b> 10~12월에 나가는 1,800만원이 여기고, 초월스토리 쪽 회수는 12월 런칭 뒤입니다.</div>
</div>

<h2>박광진 모델과의 비교 — 루크님 판단은 절반만 맞습니다</h2>
<div class="card">
  <p style="margin:0 0 10px">"박광진 쪽은 단독 키워드 상품 판매라 수요가 말랐고, 리셀은 더 초보 대상이라 내가 더 잘할 수 있다" — 이 판단을 녹음과 대조했습니다.</p>
  <p style="margin:0 0 8px"><b>맞는 부분</b></p>
  <ul class="list">
    <li><div class="t">시장 크기는 루크님이 큽니다</div><div class="m">"재고 없이 시작"은 40~60대 초보에게 가장 강한 후크입니다. 키워드 단독 판매는 이미 한 번 해본 사람을 대상으로 하니 모집단이 작습니다</div></li>
    <li class="big"><div class="t">박종혁이 박광진을 못 쓰는 이유를 본인이 말했습니다 — 루크님이 가진 것</div><div class="m">[81:49] "<b>자기 커머스 매출은 없고 다 수강생 그걸로만, 전문 강사로서만 활동</b>" / [82:17] "<b>유튜브 채널에 일단 나갈 수가 없어요</b>" — 즉 박광진은 ① 실제 커머스 실적이 없어 플랫폼이 안 받아주고 ② 노출 수단이 막혀 있습니다. 루크님은 3PL 물동량(월 2,000~5,000건)과 수강생 3,000명이라는 <b>증명 가능한 실물</b>이 있습니다. 이게 이 협업의 진짜 자산입니다</div></li>
  </ul>
  <p style="margin:14px 0 8px"><b>위험한 부분 — 이쪽이 더 중요합니다</b></p>
  <ul class="list">
    <li class="big"><div class="t">초보가 많다는 건 성공 사례가 적게 나온다는 뜻입니다</div><div class="m">박종혁 전략의 심장은 <b>실증 사례 채널</b>입니다 — [51:28] "실제로 대표님이 어떻게 사람들을 가르치는지를 옆에서 보면서 각각의 사람들의 스토리를 잘 푸는 채널". 그런데 <b>성과 스토리가 가장 안 나오는 집단이 초보</b>입니다. 중도 이탈이 많고 매출 그래프가 안 그려집니다. 전략의 연료가 가장 희박한 곳에 전략을 세우는 모양입니다</div></li>
    <li><div class="t">박광진의 약점을 루크님도 일부 공유합니다</div><div class="m">"본인 커머스 매출이 없다"는 지적 — 루크님의 현재 수익도 강의와 3PL이 중심이고, <b>본인 스마트스토어의 최근 매출은 녹음에서 언급되지 않았습니다.</b> 3PL 물동량은 수강생 것이고 루크님 매출이 아닙니다. 다마고치 채널에서 "나는 지금도 팔고 있다"를 보여줄 수 있느냐가 박광진과 갈라지는 지점입니다</div></li>
    <li><div class="t">박종혁도 이 시장을 하락 국면으로 봅니다</div><div class="m">[37:07] "<b>앞으로 1년 정도는 더 될 수 있다</b>고 생각을 하는데 결과적으로는 그 방식 자체에 사람들이 피로감을 많이 느끼고 있어서 차별성이 없잖아요." — 리셀이 박광진보다 수요가 크다는 건 맞지만, <b>1년짜리 창을 보고 들어가는 것</b>입니다. 3개월 테스트가 그 창의 4분의 1입니다</div></li>
  </ul>
</div>

<h2>모객 숫자가 유일한 검증 대상입니다</h2>
<div class="card blue">
  <p style="margin:0 0 10px">박종혁이 제시한 성공 기준 — [58:33] "<b>카페가 3개월 이내에 3천명 정도 들어오면 프로젝트 성공</b>", [59:29] "<b>한 달에 천 명씩은 들어와야</b>". 이걸 광고 효율로 환산했습니다.</p>
  <div class="wrapx"><table>
  <tr><th></th><th></th></tr>
  <tr><td>광고비 월 300만 ÷ 카페 월 1,000명</td><td class="num"><b>가입 1명당 3,000원</b></td></tr>
  <tr><td>전환 10%<small> (박종혁 가정)</small> → 유료 1명당</td><td class="num">3만원 · ROAS 60배</td></tr>
  <tr><td>전환 3%<small> (루크님 과거 실적)</small> → 유료 1명당</td><td class="num">10만원 · ROAS 18배</td></tr>
  <tr><td>전환 1.1%<small> (A안 손익분기)</small> → 유료 1명당</td><td class="num">27만원 · ROAS 6.6배</td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>광고 효율은 걱정할 지점이 아닙니다.</b> 손익분기 전환율이 1% 안쪽이고 루크님 과거 전환율이 3%니까, <b>카페에 3,000명이 실제로 모이기만 하면 돈은 남습니다.</b> 전부 <b>"3,000원에 카페 가입 1명"이 되느냐</b>에 걸려 있습니다.</p>
  <div class="note"><b>그런데 그 숫자의 출처가 약합니다.</b> [59:58] "박광진 대표랑 일을 했을 때는 진짜 <b>한 달에 4천 명씩</b> 들어오게 만드는 적도 있었기 때문에" — 바로 다음 문장이 "<b>근데 그거는 광고비를 많이 태웠어요</b>"입니다. 월 300만으로 1,000명이 되는 근거는 녹음에 없습니다. <b>그때 광고비가 얼마였는지를 물어보시면 3,000원이 현실적인지 바로 나옵니다.</b> 이 질문 하나가 1,800만원의 운명을 가릅니다.</div>
</div>

<h2>실적 — 제가 틀렸고, 하나만 남습니다</h2>
<div class="card gold">
  <p style="margin:0 0 10px">어제 저는 "119분에 그가 직접 만든 숫자가 하나도 없다"를 근거로 실적 확인을 요구했습니다. <b>그 요구는 철회합니다.</b> 루크님이 <b>첫 강의를 같이 만들면서 성과를 함께 낸 당사자</b>라면, 녹음에 적힌 숫자보다 직접 겪은 쪽이 훨씬 강한 증거입니다. 녹음에 없다는 사실을 "검증되지 않았다"로 옮긴 게 제 잘못입니다 — 그가 루크님 앞에서 자기 실적을 숫자로 읊지 않은 건 <b>이미 아는 사람끼리 안 하는 말</b>이었을 뿐입니다.</p>
  <p style="margin:0 0 10px"><b>다만 하나는 신뢰와 무관하게 남습니다 — 박광진 건의 광고비.</b> 이건 사람에 대한 질문이 아니라 산수에 대한 질문입니다.</p>
  <div class="wrapx"><table>
  <tr><th>당시 광고비가</th><th>카페 1명당</th><th>월 300만으로</th><th>3개월</th></tr>
  <tr><td>월 1,000만</td><td class="num">2,500원</td><td class="num">1,200명</td><td class="num">3,600명 <b>달성</b></td></tr>
  <tr><td>월 2,000만</td><td class="num">5,000원</td><td class="num">600명</td><td class="num">1,800명 <b>미달</b></td></tr>
  <tr><td>월 3,000만</td><td class="num">7,500원</td><td class="num">400명</td><td class="num">1,200명 <b>크게 미달</b></td></tr>
  </table></div>
  <p style="margin:12px 0 0">[59:58] "한 달에 4천 명씩 들어오게 만드는 적도 있었기 때문에" 바로 다음 문장이 [60:19] "<b>광고비를 많이 태웠어요</b>"입니다. 월 4,000명을 만든 광고비를 모르면 <b>월 300만으로 월 1,000명</b>이 가능한 숫자인지 알 수 없고, 그러면 <b>성공 기준 3,000명 자체가 근거 없는 선</b>이 됩니다.</p>
  <div class="note">이 질문은 "당신 실력을 못 믿겠다"가 아니라 <b>"그 성과를 지금 예산으로 재현할 수 있나"</b>입니다. 묻는 방식도 그렇게 하시면 됩니다 — "그때 월 4천 명 나올 때 광고비가 얼마였어요? 그 단가면 지금 300만으로 몇 명 나올까요?" <b>그가 바로 답할 수 있는 질문이고, 답이 나오면 10월 첫 주에 목표선을 다시 그릴 수 있습니다.</b></div>
</div>

<h2>클래식 전략에 3개월 시한을 붙인 게 유일한 구조적 모순입니다</h2>
<div class="card red">
  <p style="margin:0 0 10px">"유행을 쫓다가 결국 안정적이고 클래식한 쪽으로 온다" — <b>이 테제에 저도 동의합니다.</b> 그리고 중요한 건, <b>박종혁도 같은 테제를 갖고 있다는 게 녹음에 있습니다.</b></p>
  <p style="margin:0 0 12px;padding:12px 14px;border-radius:10px;background:rgba(127,127,127,.09);font-size:14px;line-height:1.75"><b>[35:37] 박종혁</b> — "라이브는 긴박하고 뭘 팔아야 되고 약간 이러니까 <b>여기서 가치가 다 깎이는 것 같은 거예요.</b>" / <b>[34:59]</b> — "<b>대표님을 좀 만나기 어려운 사람으로 브랜딩을 했으면 좋겠다</b>는 생각을 했어요."</p>
  <p style="margin:0 0 10px"><b>두 분의 테제가 같다는 것이 이 협업의 가장 단단한 근거입니다.</b> 손익분기 21명보다 이게 중요합니다. 숫자가 맞는 협업은 많지만 세계관이 맞는 협업은 드뭅니다.</p>
  <p style="margin:0 0 10px"><b>그런데 클래식 전략의 비용은 돈이 아니라 시간입니다.</b> 그리고 박종혁 본인이 그 시간을 계산해 뒀습니다 —</p>
  <p style="margin:0 0 12px;padding:12px 14px;border-radius:10px;background:rgba(127,127,127,.09);font-size:14px;line-height:1.75"><b>[52:34] 박종혁</b> — "이거의 전체적인 과정을 가는데 저는 <b>6개월 정도는 걸릴 거라고 생각을 해요.</b> 6개월 정도 걸리는 시간 동안에 물론 세팅은 빠르면 빠를수록 좋으니까 하겠지만 <b>보수적으로 봐야 되는 건 맞고요.</b>"</p>
  <p style="margin:0"><b>본인 입으로 6개월이라고 한 전략에 3개월 시한과 매출 기준을 붙였습니다.</b> 이게 이 설계의 유일한 구조적 모순입니다. 1월 매출이 기대 이하로 나왔을 때 <b>"클래식 전략이 안 통한다"가 아니라 "클래식 전략을 3개월 만에 측정했다"일 가능성이 큽니다.</b> 그러면 맞는 전략을 조급하게 죽이게 됩니다.</p>
</div>

<h2>그래서 3개월 지표를 머릿수에서 밀도로 바꾸시는 게 낫습니다</h2>
<div class="card blue">
  <p style="margin:0 0 10px">박종혁이 만들고 싶다고 한 것은 회원 수가 아니라 <b>문화</b>입니다. 본인 표현이 그렇습니다 —</p>
  <p style="margin:0 0 12px;padding:12px 14px;border-radius:10px;background:rgba(127,127,127,.09);font-size:14px;line-height:1.75"><b>[52:34] 박종혁</b> — "저희가 그때 잘했던 거는 <b>스스로 월백에서 문화를 만들었어요.</b> 실제로 <b>내가 직접 해보고 그걸 글로 남기고</b> 다른 사람들한테 가서 다른 사람들이 어떻게 하는지 보고, 저는 <b>이 사이클의 문화를 네이버 카페를 통해서 만들면</b> 되게 좋겠다."</p>
  <p style="margin:0 0 10px"><b>그런데 성공 기준은 "3개월에 3,000명"으로 머릿수만 잡혔습니다.</b> 카페 가입자 3,000명은 광고비로 살 수 있고, 밀도는 살 수 없습니다. 그리고 1월에 돈이 되는 건 머릿수가 아니라 밀도입니다.</p>
  <div class="wrapx"><table>
  <tr><th></th><th>지금 기준</th><th>바꾸면</th></tr>
  <tr><td>모객</td><td>신규 회원 3,000명</td><td>신규 3,000명 <b>그대로</b></td></tr>
  <tr><td><b>밀도</b></td><td class="num">없음</td><td><b>글을 한 번이라도 쓴 사람 수</b></td></tr>
  <tr><td><b>반복</b></td><td class="num">없음</td><td><b>2회 이상 글 쓴 사람 수</b></td></tr>
  <tr><td><b>자산</b></td><td class="num">없음</td><td><b>촬영 완료한 멘티 편수</b></td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>"글을 두 번 이상 쓴 사람"이 1월 전환의 실제 모집단입니다.</b> 3,000명 중 그게 100명이면 1월은 됩니다. 3,000명인데 20명이면 머릿수만 산 것이고, 그건 광고를 끄면 사라집니다. <b>이 지표를 10월에 정해 두면 1월에 "됐다/안 됐다"를 다투지 않고 "어디까지 왔다"를 같이 볼 수 있습니다.</b></p>
  <div class="note">다마고치 편수도 같이 세어 두세요. 매출이 0이어도 <b>멘티 12편이 쌓였으면 그건 1월 이후에도 계속 일하는 자산</b>입니다. 반대로 매출이 조금 났는데 편수가 3편이면 1월에 쓸 탄약이 없습니다. <b>클래식 전략에서 3개월짜리 성과는 매출이 아니라 쌓인 자산입니다.</b></div>
</div>

<h2>1월에 두 가지가 겹칩니다</h2>
<div class="card red">
  <p style="margin:0 0 10px">[111:55] "인베이더랑 강의를 12월까지 할 거예요. <b>정산이 1월달까지는 나오니까</b>" — 그리고 새 프로젝트의 첫 매출 목표도 1월입니다.</p>
  <div class="wrapx"><table>
  <tr><th></th><th>10월</th><th>11월</th><th>12월</th><th>1월</th></tr>
  <tr><td>인베이더 정산</td><td class="num">들어옴</td><td class="num">들어옴</td><td class="num">들어옴</td><td class="num"><b>마지막</b></td></tr>
  <tr><td>이 프로젝트</td><td class="num">−600만+</td><td class="num">−600만+</td><td class="num">−600만+</td><td class="num"><b>첫 매출</b></td></tr>
  <tr><td>신정현 입금<small><br>"느낌"</small></td><td class="num">2,000만?</td><td class="num">2,000만?</td><td class="num">2~3,000만?</td><td class="num">—</td></tr>
  </table></div>
  <p style="margin:12px 0 0"><b>10~12월 세 달 동안 1,800만원이 나가고 들어오는 게 없습니다.</b> 그 구멍을 신정현 님 입금으로 메우는 구조인데, 루크님이 쓰신 표현이 "<b>들어올 것 같은 느낌</b>"이었습니다. <b>그 입금이 한 달 밀리면 이 프로젝트가 현금을 조입니다.</b> KCB 622에 대환을 검토하는 상황이라 여유가 두껍지 않습니다.</p>
  <div class="note"><b>제안 — 고정급을 월 300 고정이 아니라 "선급금"으로 두는 방법.</b> 루크님이 [75:59]에서 이미 꺼내셨습니다 — "만약에 한 달이 꾸준히 가게 되면 그때부터는 그냥 거기 나오는 돈으로 급여를" 하지만 <b>박종혁의 동의 발언이 녹음에 없습니다.</b> 즉 4개월째부터 고정급을 계속 주는지도 안 정해졌습니다. 1월 매출에서 선급 900만을 회수하고 그 뒤를 6:4로 돌리면, 루크님 하방이 −2,250만에서 −1,350만으로 줄고 박종혁의 상방은 그대로입니다.</div>
</div>

<h2>남은 것은 세 칸입니다 — 그중 하나는 타이밍입니다</h2>
<div class="card accent">
  <ul class="list">
    <li class="big"><span class="tag p0">1</span><div class="t">차감 규칙은 <b>1월이 아니라 10월에</b> 정해야 합니다</div><div class="m">"첫 3개월은 선투자, 뒤에부터 차감" — 방향은 이미 합의되셨습니다. 그런데 <b>차감 방식을 1기 결과를 본 뒤에 정하면 그건 합의가 아니라 협상이 됩니다.</b> 결과가 좋으면 서로 자기에게 유리한 해석을 들고 오고, 나쁘면 서로 상대 쪽 부담을 말합니다. <b>지금 정하면 둘 다 결과를 모르니 공정하고, 1월에 정하면 숫자를 쥔 상태의 흥정이 됩니다.</b> 오래 알던 사이가 깨지는 지점이 정확히 거기입니다 — <b>"신뢰하니까 나중에"가 아니라 "신뢰하니까 지금"</b>입니다. 종이 한 장이면 됩니다: 4개월째부터 광고비·PD비를 먼저 빼고 6:4, 고정급은 그 시점에 종료 또는 매출에서 회수 — 어느 쪽이든 <b>지금 한 줄</b></div></li>
    <li class="big"><span class="tag p0">2</span><div class="t">3PL · 리셀 · 프로그램 매출은 6:4 밖이라고 한 줄</div><div class="m">이것도 신뢰와 무관합니다. <b>분쟁 조항이 아니라 정의 조항</b>이기 때문입니다. 박종혁이 데려온 수강생이 루크님 3PL을 쓰고 프로그램을 삽니다. 그게 6:4 안이냐 밖이냐를 아무도 말하지 않았는데, <b>성공할수록 그 금액이 커집니다.</b> 지금은 1초면 합의되고, 물동량이 월 5,000건이 된 뒤에는 둘 다 양보하기 어려워집니다</div></li>
    <li><span class="tag p1">3</span><div class="t">총액 인식을 맞추는 메시지 한 통</div><div class="m">박종혁은 [56:35]에서 "3개월 천만 원에 PD·고정비·광고비 전부 포함"이라고 했고, 루크님은 [75:24]에서 "천만 + 광고 900만"으로 계산하셨습니다. <b>그가 아직 '총 1,000만'으로 알고 있으면, 루크님이 1,900만을 쓰는 걸 "약속보다 두 배를 써준 것"으로 인식하지 못합니다.</b> 선투자의 값이 절반으로 깎여서 전달되는 셈입니다. "3개월 동안 고정급 900 + 광고 900 + PD 별도로 제가 부담합니다" 한 줄이면 <b>같은 돈으로 더 큰 신뢰가 전달됩니다.</b> PD 월 단가도 이때 같이</div></li>
  </ul>
  <div class="note"><b>어제 다섯 칸에서 두 칸이 빠졌습니다.</b> 고정급의 성질(이미 합의)과 매출 기준 중단선(3개월은 투자금으로 확정하셨으니 중단선을 둘 자리가 아님) — 둘 다 접습니다. 대신 <b>밀도 지표</b>를 위 섹션에 새로 넣었습니다. 그게 중단선보다 쓸모가 있습니다.</div>
</div>

<h2>종합 — 10/10 수정판</h2>
<div class="card">
  <p style="margin:0 0 12px"><b>하세요. 어제보다 더 분명하게 하세요.</b> 어제는 "다섯 칸을 닫고"였는데, 루크님 설명을 듣고 나니 <b>남은 건 세 칸이고 그중 둘은 종이 한 장</b>입니다.</p>
  <p style="margin:0 0 10px"><b>판단의 근거가 숫자가 아니라는 걸 인정하는 게 정확합니다.</b> 손익분기 21명은 쉽게 넘는 선이고, 루크님 말대로 "사람이 들어왔는데 매출이 안 나는 것"은 두 분 경력에서 일어나기 어렵습니다. 진짜 근거는 세 가지입니다 — ① 첫 강의를 같이 만들며 함께 성과를 낸 이력 ② <b>세계관이 같다는 것</b>(라이브의 긴박함이 가치를 깎는다는 인식을 두 분이 공유합니다) ③ 1월 인베이더 종료 이후 자체 유입 경로가 필요하다는 시점. <b>이 세 가지면 2,000만원은 비싸지 않습니다.</b></p>
  <p style="margin:0 0 10px"><b>제가 어제 놓친 것.</b> 저는 녹음에 있는 것만 보고 "검증이 없다"고 썼습니다. 그런데 루크님에게는 <b>녹음 밖의 3년</b>이 있었습니다. 숫자로 확인할 수 없는 신뢰를 "미확인 리스크"로 분류한 건 제 틀이 좁았던 겁니다. 다만 그 반대도 참입니다 — <b>신뢰가 두꺼울 때 가장 안 적는 것이 정의와 타이밍</b>이고, 그 둘이 1월에 터집니다. 그래서 남긴 세 칸은 전부 "서로를 못 믿어서"가 아니라 <b>"믿는 사이에 생기는 종류의 사고"를 막는 것</b>입니다.</p>
  <p style="margin:0"><b>가장 값싼 한 수.</b> 박광진 건 광고비를 묻는 전화 5분. 신뢰 문제가 아니라 <b>같은 성과를 지금 예산으로 재현할 수 있는지</b>의 산수이고, 답에 따라 10월 첫 주에 목표선을 다시 그릴 수 있습니다. 3,000명이 처음부터 무리한 선이었다면 1월에 "실패"로 적지 않아도 됩니다.</p>
  <div class="note"><b>그리고 10월 일정을 비워 두지 마세요.</b> "1월에 터트린다"는 설계에서 10~12월 모객의 주연은 루크님입니다. 등기(10/16), 인베이더 마지막 기수(12월), 초월스토리 가을 대표님 건(12월 런칭), 이 프로젝트의 주간 촬영이 같은 석 달에 겹칩니다. 박종혁은 [54:18]에서 본인 업무량을 "하루 3~4시간, 플랫폼 구축이면 6~8시간"까지 계산해 뒀는데 <b>루크님 쪽 투입 시간은 녹음에 한 번도 나오지 않습니다.</b> "3개월 동안 제가 주당 몇 시간을 써야 하나요"를 숫자로 받아 두시면, 1월에 "루크님이 덜 움직였다"와 "그런 얘기 없었다"가 부딪히지 않습니다.</div>
</div>

<div class="src" style="margin-top:14px">근거 · 모든 인용은 2026-10-09 녹음(Plaud, 전사 424개 발언, 종료 약 119분 38초)의 전사에서 그대로 옮긴 것이고 대괄호 안은 타임스탬프입니다. 발언자는 전사의 화자 분리를 따랐습니다. 녹음 중 하이라이트 버튼 기록(mark_memo)은 이 파일에 없습니다. <b>녹음에 없어서 계산에 가정을 넣은 것 —</b> PD 외주 월 150만(3개월 450만)은 제 가정입니다. 녹음에는 PD 단가가 전혀 없습니다. PG 수수료 4%도 가정이며 녹음에 없습니다. 강의가 180만은 박종혁의 [58:33] 발언이고 확정이 아닙니다("이건 근데 제 생각이라서"). 전환율 3%는 루크님의 과거 실적(DB 3,000개 → 라이브 유입 18~20% → 전환 3%, 2026-10-08 확인)이고 이 프로젝트의 수치가 아닙니다. 수강생 1인당 실수령 172.8만원(180만 − PG 4%)으로 계산했습니다. <b>녹음에 명확히 없는 것 —</b> 6:4가 매출 기준인지 순이익 기준인지, 1,000만원에 광고비·PD가 포함인지, 매출 목표 수치, 목표 미달 시 중단·환수 규칙, 기수당 모집 인원, PD 단가와 인원, 계약 형식(박종혁은 [43:20] "용역 계약"이라 했고 루크님은 [111:55] "직원 계약"이라 표현), 박종혁 본인이 만든 과거 매출·수강생 수·ROAS, 박광진 건의 광고비, 3PL·리셀 매출의 귀속, 4개월째 이후 고정급의 존속, "3개월 안에 브랜딩을 완료한다"는 단정 발언. <b>저는 세무사도 변호사도 아니고, 위 손익 계산은 녹음에 나온 숫자와 명시한 가정만으로 만든 것입니다.</b></div>
"""

# ---------------------------------------------------------------- 힐링디어스 폐업 vs 유지
CORP = """
<h1>힐링디어스 → 셀러들의 수다</h1>
<p class="note">10/7 확인된 조건: <b>설립 2022-03-16</b> · 지분 루크 100% · 임원은 대표이사 루크 + 감사 어머니(지분 없음, 무보수) · 직원 없음 · 매출 없었던 것으로 추정(확인 필요), 기장은 계속 · 구상 지분 <b>루크 51 / 신정현 26 / 제3자 23</b> · 부동산은 둘 — <b>서울 꼬마빌딩</b>(사무실·여러 사업 용도, 일부 임대, 물류창고로는 안 씀)과 <b>경기 외곽 창고형 매장 3~5곳</b>. 저는 세무사도 변호사도 아닙니다. 실행 전에 세무사 확인이 필요합니다.</p>

<h2>결론 — 두 부동산은 완전히 다른 건입니다</h2>
<div class="card accent">
  <div class="wrapx"><table>
  <tr><th></th><th>어디</th><th>취득세 중과</th><th>언제</th></tr>
  <tr><td><b>창고형 매장 3~5곳</b></td><td>경기 외곽<br><span class="tag">권역 밖인지 확인</span></td><td class="num"><b>없음</b></td><td class="num"><b>지금 가능</b></td></tr>
  <tr><td><b>꼬마빌딩</b></td><td>서울 (과밀억제권역)</td><td class="num">5년 이내면 4%→8%</td><td class="num"><b>2027-03-16 이후</b></td></tr>
  </table></div>
  <p style="margin:10px 0 0">중과는 <b>과밀억제권역 안의 부동산</b>을 살 때만 걸립니다(지방세법 제13조②). 경기 외곽이 권역 밖이면 <b>창고형 매장은 5년과 무관하게 지금 사도 됩니다.</b> 묶여 있는 건 서울 건물 하나뿐이고, 거기까지 <b>160일</b> 남았습니다.</p>
  <div class="note">본점이 권역 안(구리)에 있어도 권역 밖 부동산 취득은 중과 대상이 아닙니다. 다만 경기도에도 과밀억제권역이 있습니다 — <b>의정부·구리·하남·고양·수원·성남·안양·부천·광명·과천·의왕·군포</b>와 시흥·남양주 일부. 후보지가 이 목록에 없는지만 확인하세요.</div>
</div>

<h2>서울 건물은 "용도 설계"로 피할 수 없습니다</h2>
<div class="card red">
  <p style="margin:0 0 10px">중과를 피하는 길은 <b>설립 5년</b>과 <b>중과 제외 업종에 직접 사용</b> 두 개인데, 서울 건물에서는 두 번째가 닫힙니다.</p>
  <ul class="list">
    <li><span class="tag p0">1</span><div class="t">창고로 안 쓰시면 제외 업종 카드가 없습니다</div><div class="m">목록에 있는 건 창고업·물류터미널·유통산업 쪽이고, <b>교육업은 목록에 없습니다.</b> 사무실로 쓰는 것은 제외 사유가 아닙니다</div></li>
    <li><span class="tag p0">2</span><div class="t">용도를 섞으면 오히려 불리합니다</div><div class="m">제외 업종을 겸용하면 <b>면적으로 안분</b>해 그 부분만 빼주는 식으로 다툼이 됩니다. "여러 용도로 쓴다"는 면제 근거가 아니라 분쟁 거리입니다</div></li>
    <li><span class="tag p1">3</span><div class="t">임대는 더 어렵습니다</div><div class="m">임대한 매장도 '직접 사용'으로 본 대법원 판결(2019-09-10)이 있지만 <b>유통산업(매장)</b> 사안입니다. 사무실을 세놓는 데 그대로 적용된다고 보기 어렵습니다</div></li>
  </ul>
  <div class="note">5년 이내에 사면 <b>용도와 무관하게</b> 중과입니다. 취득세 4% → 8%, 20억 기준 약 8,000만 원.</div>
</div>

<h2>5년을 넘기면 고민이 통째로 사라집니다</h2>
<div class="card blue">
  <div class="wrapx"><table>
  <tr><th></th><th>2027-03-16 전</th><th>2027-03-16 후</th></tr>
  <tr><td>취득세</td><td class="num">8% (중과)</td><td class="num"><b>4% (일반)</b></td></tr>
  <tr><td>사무실·일부 임대·용도 변경</td><td class="num">상관없이 중과</td><td class="num"><b>전부 자유</b></td></tr>
  </table></div>
  <p style="margin:10px 0 0">중과 제외 업종으로 빠지는 길은 '직접 사용' 상태를 몇 년 유지해야 하고 중간에 용도를 바꾸거나 임대로 돌리면 추징됩니다. <b>유연하게 쓰실 계획이라면 애초에 맞지 않는 길</b>입니다. 5년을 넘기면 그 뒤로는 아무것도 신경 쓰지 않아도 됩니다.</p>
  <div class="note">매입 후 <b>증축</b>을 하면 별도 조항(제13조①, 본점 사업용 부동산 신축·증축)이 5년과 무관하게 걸릴 수 있습니다. 리모델링 계획이 있으면 이것도 확인하세요.</div>
</div>

<h2>창고형 매장을 먼저 깔면 생기는 것</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">법인에 '사업 실적'이 생깁니다</div><div class="m">휴면법인 6호의 첫 조건이 "2년 이상 사업 실적이 없고"입니다. 창고형 매장이 돌기 시작하면 이 조건이 깨져서 <b>휴면법인 논의 자체가 끝납니다</b></div></li>
    <li><div class="t">창고업이 사업목적에 실제로 들어갑니다</div><div class="m">서울 건물에서는 못 쓰는 카드지만, 경기 쪽 매장에는 쓸 일이 생길 수 있습니다. 10/15 등기 때 목적에 넣어 두세요</div></li>
    <li><div class="t">순서가 자연스럽습니다</div><div class="m">경기 창고형 매장(지금) → 서울 빌딩(2027-03) 순서면 기다리는 시간을 비워 두지 않아도 됩니다</div></li>
  </ul>
</div>

<h2>지분 51 / 26 / 23 — 맞습니다</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">누구도 50%를 넘기지 않습니다</div><div class="m">루크님이 51%로 지배권 유지. 휴면법인 '인수'로 보기 어렵고, 부동산 보유 법인의 주식이 넘어갈 때 붙는 <b>과점주주 간주취득세</b>도 피합니다</div></li>
    <li><div class="t">49% 한 명보다 쪼개는 게 유리합니다</div><div class="m">상법상 <b>특별결의는 3분의 2</b>라 34% 이상을 가진 주주 한 명이면 단독으로 막습니다. 26·23은 둘 다 34% 미만</div></li>
    <li class="big"><div class="t">지분 이전은 부동산을 사기 전에 끝내세요</div><div class="m">창고형 매장이든 빌딩이든, <b>법인에 부동산이 들어온 뒤</b> 주식을 옮기면 주식 가치가 올라 양도세가 커지고 간주취득세 문제도 생깁니다. 경기 매장을 먼저 사실 거라면 <b>지분 정리가 더 급해집니다</b></div></li>
  </ul>
  <div class="note">제3자가 신정현님과 특수관계인이면 지분이 합산될 수 있습니다 — 합쳐도 49%라 과점주주는 아니지만 특별결의 거부권은 생깁니다.</div>
</div>

<h2>휴면법인 — 임원만 안 바꾸면 됩니다</h2>
<div class="card">
  <div class="wrapx"><table>
  <tr><th>시행령 제27조①6호</th><th>상태</th></tr>
  <tr><td>인수일 이전 <b>2년 이상 사업 실적이 없고</b></td><td>걸릴 가능성 높음 <span class="tag">수입금액 확인 필요</span></td></tr>
  <tr><td>인수일 전후 1년 이내 <b>임원의 50% 이상 교체</b></td><td class="num"><b>안 만들면 됨</b></td></tr>
  </table></div>
  <p style="margin:10px 0 0">두 조건을 <b>모두</b> 충족해야 성립합니다. 임원이 지금 두 분이라 <b>한 분만 바꿔도 50%</b>입니다. 어머니를 감사에서 빼거나 대표이사를 바꾸는 건 피하시고, 신정현님·제3자는 <b>이사로 추가</b> 선임하세요.</p>
  <div class="note">기장료 같은 지출만 있는 것은 '사업 실적'으로 보기 어려울 가능성이 높습니다 — 여기 기대지 마세요. <b>지난 2년 수입금액을 세무사에게 물어보는 게 가장 싼 확인</b>입니다. 이사가 3명 이상이 되면 상법상 이사회를 두게 되어 본점 이전 같은 것도 이사회 결의를 거칩니다.</div>
</div>

<h2>순서</h2>
<div class="card accent">
  <ol class="tl" style="margin-top:6px">
    <li><div class="d">10/8</div><div class="t">세무사에게 지난 2년 수입금액 확인</div><div class="d">전화 한 통. 매출이 있었으면 휴면법인 논의가 바로 끝납니다</div></li>
    <li><div class="d">10/15까지</div><div class="t">본점이전 + 상호변경 + 사업목적을 한 신청서로</div><div class="d">기한이 있는 건 본점이전입니다. 늦어지면 <b>본점이전만 먼저</b>. 목적에는 교육서비스업 · 전자상거래·도소매업 · <b>창고업·물류대행업</b> · 부동산임대업</div></li>
    <li><div class="d">부동산 사기 전</div><div class="t">임원 설계 확정 + 51/26/23 지분 이전</div><div class="d">두 분 유임 + 추가 선임. 경기 매장을 먼저 사실 거라면 이게 먼저입니다</div></li>
    <li><div class="d">지분 정리 후</div><div class="t">경기 외곽 창고형 매장 — 권역 밖이면 바로 진행</div><div class="d">후보지가 과밀억제권역 목록에 없는지만 확인하세요</div></li>
    <li class="big"><div class="d">2027-03-16 이후</div><div class="t">서울 꼬마빌딩 매입</div><div class="d">취득일은 <b>잔금일과 등기일 중 빠른 날</b>. 계약은 먼저 해도 되지만 <b>잔금을 3/16 이후로</b> 맞추세요</div></li>
  </ol>
</div>

<h2>세무사에게 물어보실 것</h2>
<div class="card">
  <ol class="tl" style="margin-top:6px">
    <li><div class="t">"힐링디어스의 최근 2년 수입금액이 0입니까?"</div></li>
    <li><div class="t">"대표이사·감사를 유임하고 이사 두 명을 <b>추가</b> 선임하면 시행령 제27조①6호의 '임원 50% 이상 교체'에 해당하지 않습니까?"</div></li>
    <li><div class="t">"51 / 26 / 23 구조면 휴면법인 '인수'도, 과점주주 간주취득세도 해당하지 않습니까?"</div></li>
    <li><div class="t">"본점이 구리인 법인이 <b>과밀억제권역 밖</b> 경기도에 창고형 매장을 매입하면 취득세 중과가 없는 게 맞습니까? 후보지 ○○시가 권역 밖입니까?"</div></li>
    <li><div class="t">"2027-03-16 이후 서울 건물을 사면 사무실·임대 등 <b>용도와 무관하게</b> 일반 세율이 맞습니까?"</div></li>
    <li class="big"><div class="t">"매입 후 증축이나 대수선을 하면 제13조① 본점 사업용 부동산 중과가 별도로 걸립니까?"</div></li>
  </ol>
</div>

<h2>확인 필요</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">창고형 매장 후보지 3~5곳이 과밀억제권역 밖인지</div><div class="m">경기도에도 권역이 있습니다 — 의정부·구리·하남·고양·수원·성남·안양·부천·광명·과천·의왕·군포, 시흥·남양주 일부</div></li>
    <li><div class="t">창고형 매장을 매입할지 임차할지</div><div class="m">임차면 취득세 논의가 없습니다</div></li>
    <li><div class="t">최근 2년 수입금액</div></li>
    <li><div class="t">제3자가 누구인지 · 신정현님과 특수관계인지</div></li>
    <li><div class="t">서울 빌딩 매입 시점이 2027년 3월 이후로 가능한지 · 리모델링·증축 계획</div></li>
    <li><div class="t">새 본점 주소(구리 시내 비상주 사무실) · 상호 '셀러들의 수다' 확정</div><div class="m">10/15 등기에 들어갈 내용</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거(2026-10-07 확인): 지방세법 제13조②(대도시=과밀억제권역 내 법인 설립·전입 후 5년 이내 <b>그 권역 내</b> 부동산 취득 시 중과, 승계취득 4% → 8%) · 본점이 권역 내여도 권역 밖 취득분은 중과 제외 · 지방세법 제13조①(본점 사업용 부동산 신축·증축 중과) · 시행령 제27조①6호(인수일 이전 2년 이상 사업 실적이 없고, 인수일 전후 1년 이내 임원의 100분의 50 이상 교체) — 조세심판례 인용분 · 시행령 제26조①의 중과 제외 업종에 유통산업·물류터미널사업·창고업 포함, 교육업 미포함(법무 서비스 업체 정리 기준) · 중과·제외 업종 겸업 시 안분 관련 조세심판례 존재 · 임대 매장도 '직접 사용'으로 본 대법원 2019-09-10 판결(유통산업 사안) · 과밀억제권역 범위(수도권정비계획법 시행령 별표1, 중소벤처기업부 온라인법인설립시스템 안내) · 상법상 특별결의 3분의 2 · 설립 2022-03-16 → 5년 충족일 2027-03-16. <b>확인하지 못한 것: '사업 실적'의 유권해석, 임원 '추가 선임'이 '교체'인지, 휴면법인 '인수'의 지분 비율 기준, 과점주주 간주취득세의 정확한 요건, 증축·대수선 시 제13조① 적용 범위, 개별 후보지의 권역 포함 여부. 세무사 확인 전에는 실행하지 마세요.</b> 금액은 본세만 단순 곱한 예시입니다.</div>
"""
# ---------------------------------------------------------------- 메이브님 공동 액션 플랜
MAVEN = """
<h1>메이브님 공동 액션 플랜</h1>
<p class="note">10/6 15:00 메이브님(신정현) 회의 녹음(30분)에서 뽑은 것입니다. 인베이더 종료 이야기를 들은 바로 그날 잡은 회의라, <a href="../invader/">강의 수입이 줄 때 무엇으로 받칠 것인가</a>가 사실상 이 회의의 주제였습니다.</p>

<h2>한 줄로</h2>
<div class="card accent">
  <p style="font-size:17px;font-family:'Gowun Dodum',sans-serif;margin:0">강의에서 나오던 돈을 <b>① 프로그램 구독 ② 메이븐 스토어 ③ 오프라인·가격비교</b> 세 곳으로 옮긴다.</p>
  <p class="note">셋 다 이미 있던 것입니다. 새로 벌이는 게 아니라 <b>일회성을 반복으로, 취미 규모를 생계 규모로</b> 바꾸는 작업입니다.</p>
</div>

<h2>① 프로그램을 구독으로 <small>루크 툴박스 구체화</small></h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">[결정] 일회성 판매 → 구독으로 전환</div><div class="m">유지보수 이슈 때문. 한 번 팔고 끝나면 고칠 때마다 손해가 납니다</div></li>
    <li><div class="t">사이트 구성</div><div class="m">셀러용 자동화 프로그램이 중심 · 부업 콘텐츠 · <b>수강생 전용 라운지</b> · 토스 연동 결제</div></li>
    <li><div class="t">배포는 깃허브로</div><div class="m">자동 업데이트·설치. 사람이 설치 안내할 일이 없어야 구독이 돈다</div></li>
    <li><div class="t">비수강생 대상 오픈</div><div class="m">지금까지 수강생 안에서만 돌던 도구를 밖으로. 강의 유입이 줄어도 도는 쪽</div></li>
    <li><div class="t">1인 사업자용 별도 사이트</div><div class="m">블로그·카톡 자동화 등 마케팅 도구 묶음. 셀러가 아닌 시장</div></li>
    <li><div class="t">수익 분배는 개발자별 차등 <span class="tag">검토 중</span></div><div class="m">만든 사람에 따라 비율을 다르게 — 기준 미정</div></li>
    <li><div class="t">홍보는 유튜브로 <span class="tag">루크·메이브님</span></div><div class="m">"프로그램이 이렇게 많다"를 보여주는 것이 목적</div></li>
  </ul>
</div>

<h2>② 메이븐 스토어를 생계 규모로 <small>숫자가 분명한 유일한 축</small></h2>
<div class="card blue wrapx">
<table>
<tr><th></th><th>지금</th><th>목표</th></tr>
<tr><td>월 순수익</td><td class="num">80~100만</td><td class="num">1,000만 <small>(4분기)</small></td></tr>
<tr><td>물동량</td><td class="num">월 2,300건 <small>(이번 달 예상)</small></td><td class="num">일 200 · 월 6,000건</td></tr>
</table>
<ul class="list" style="margin-top:10px">
  <li><div class="t">물동량을 올리는 이유가 두 개</div><div class="m">① 택배비 협상력 ② 보라 대표 인건비 충당. 매출 자체보다 <b>구조를 버티게 하는 숫자</b>입니다</div></li>
  <li><div class="t">방법</div><div class="m">스토어 재정비(이번 주) · 집중 품목 선정 · 사입 비중 확대 · 수강생 보유 재고 위탁판매</div></li>
  <li><div class="t">역할 분담</div><div class="m">메이브님은 스토어 수익에 집중 / 루크는 <b>매출 상위 상품 링크를 받아</b> 추가 판매 전략을 짬</div></li>
</ul>
<div class="note">80~100만에서 1,000만은 10배입니다. 물동량 목표(2,300 → 6,000)는 2.6배이므로, 나머지는 객단가·마진에서 나와야 합니다 — 집중 품목 선정이 그래서 핵심입니다. 달성 가능성은 계획값이며 검증 전입니다.</div>
</div>

<h2>③ 오프라인·가격비교 <small>지영 원장과</small></h2>
<div class="card">
  <ul class="list">
    <li><div class="t">헤어·메이크업 가격비교 사이트 + 커뮤니티 — 구축 중</div><div class="m">지도에서 '구상'이던 것이 '세우는 중'으로 올라갔습니다. 모델은 강남언니 벤치마킹</div></li>
    <li><div class="t">[결정] 가격은 공지된 것만 쓴다</div><div class="m">수집의 법적 이슈를 피하기 위해. 쿠팡 가격비교 쪽 크롤링은 플랫폼 정책 위반 가능성이 지적돼 <b>법적 검토 전에는 개발 보류</b></div></li>
    <li><div class="t">사무실 이전 — 보류했다가 재검토</div><div class="m">추가 보증금 부담으로 한 번 접었으나, 더 나은 상권을 위해 서울 시내 빌딩으로 재검토 중. <b>공동 투자자 물색</b> 중이며 자금 조달 계획은 아직 없음</div></li>
    <li><div class="t">돈벌쥐 PD 오프라인 사업 수익 구조화</div><div class="m">회의에서 과제로 나왔으나 범위·형태 확인 필요</div></li>
  </ul>
</div>

<h2>수강생 사입 재고 — 규칙을 만든다 <small>가장 즉시 효과 나는 것</small></h2>
<div class="card accent">
  <p style="margin:0 0 8px">수강생이 사입 재고 부담을 크게 느끼는 것이 사입 참여를 막고 있습니다. 회의에서 나온 해법:</p>
  <ol class="tl" style="margin-top:6px">
    <li><div class="t">50일 경과 미판매 재고는 마진을 낮춰 원금 회수</div><div class="d">기간 기준을 주는 것만으로 "언제까지 안 팔리면 어떡하지"가 사라집니다</div></li>
    <li><div class="t">원금 회수도 어려우면 강사에게 재고 처리 신청</div><div class="d">3PL·재고 외부 판매와 그대로 이어집니다 — 이미 있는 창고와 판매 경로를 쓰는 것</div></li>
    <li><div class="t">신청 목록을 관리하며 순차 처리</div><div class="d">전부 즉시 받아주면 감당이 안 되므로 대기열로. 받아주는 속도가 곧 약속</div></li>
    <li class="big"><div class="t">'사입으로 수익 낸 사례' 특강을 계속 연다</div><div class="d">안전장치를 만들고 성공 사례를 보여주는 두 가지가 같이 가야 사입이 돕니다</div></li>
  </ol>
  <div class="note">이 규칙은 원크루·일십백천 판매에도 그대로 쓰입니다 — "최악이어도 재고는 회수된다"는 문장이 생기기 때문입니다.</div>
</div>

<h2>액션 플랜</h2>
<div class="card wrapx">
<table>
<tr><th>언제</th><th>무엇</th><th>누가</th></tr>
<tr><td><b>이번 주</b></td><td>스토어 재정비 완료 + 집중 품목 선정</td><td>메이브님</td></tr>
<tr><td><b>이번 주</b></td><td>사입 재고 처리 가이드라인 수립 (50일 규칙 · 신청 접수 · 대기열 운영)</td><td>루크</td></tr>
<tr><td><b>이번 주</b></td><td>토스 연동 + 깃허브 자동 업데이트·설치 세팅</td><td>루크</td></tr>
<tr><td><b>이번 주</b></td><td>뿌요 역할·수익 구조 결정 <span class="tag p0">미결</span></td><td>루크·메이브님</td></tr>
<tr><td><b>이번 주</b></td><td>세무사 상의 — 2,000만 지출 처리 방식 결정 <span class="tag p0">미결</span></td><td>루크</td></tr>
<tr><td>10월</td><td>프로그램 구독 사이트 구축 (수강생 라운지·부업 콘텐츠 포함)</td><td>루크</td></tr>
<tr><td>10월</td><td>헤어·메이크업 가격비교 사이트 + 커뮤니티 완성</td><td>루크·지영 원장</td></tr>
<tr><td>10월</td><td>스토어 불필요 프로세스 정리 / 물량 증가 대응 시스템</td><td>보라 대표</td></tr>
<tr><td>10월</td><td>매출 우수 상품 발견 시 즉시 링크 공유 → 판매 전략 세팅</td><td>메이브님 → 루크</td></tr>
<tr><td>10~12월</td><td>스토어 월 순수익 1,000만 / 일 200건·월 6,000건</td><td>메이브님</td></tr>
<tr><td>10~12월</td><td>비수강생 대상 구독 사이트 오픈 · 유튜브로 프로그램 홍보</td><td>루크·메이브님</td></tr>
<tr><td>미정</td><td>서울 빌딩 후보 정보 수집 + 공동 투자자 <span class="tag">자금 계획 없음</span></td><td>루크</td></tr>
<tr><td>미정</td><td>돈벌쥐 PD 오프라인 사업 수익 구조화 <span class="tag">범위 확인 필요</span></td><td>루크</td></tr>
</table>
</div>

<h2>결론이 안 난 것 네 가지 <small>이번 주에 닫아야 하는 것</small></h2>
<div class="card red">
  <ul class="list">
    <li><div class="t">뿌요의 역할과 수익 구조</div><div class="m">한 달 알바 형태로 약 450만 지급 논의가 있었으나, 이후 역할·배분 비율·자생 방안이 모두 미확정입니다. 사람 문제는 미루면 비용이 복리로 붙습니다 — <b>장기 거취부터 정하고 그다음 금액</b></div></li>
    <li><div class="t">세무 처리 — 2,000만 지출</div><div class="m">1,000만을 루크에게 지급하는 방식 vs 2,000만 유지. 세무사와 상의 후 결정하기로 했으나 아직 미결. 분기 마감 전에 닫는 게 깔끔합니다</div></li>
    <li><div class="t">사무실 이전 자금</div><div class="m">보증금 조달 계획이 "공동 투자자 물색" 외에 없습니다. <b>투자자를 찾을 것인지, 이전을 미룰 것인지</b> 둘 중 하나를 고르는 게 먼저</div></li>
    <li><div class="t">쿠팡 가격비교 크롤링</div><div class="m">수강생 내부용이라도 플랫폼 정책 위반 가능성이 있습니다. 헤어·메이크업 쪽에서 쓰기로 한 '공지된 가격만' 원칙을 여기에도 그대로 적용할지 결정 필요</div></li>
  </ul>
</div>

<h2>인베이더 건과 어떻게 맞물리는가</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">타이밍이 맞아떨어졌다</div><div class="m">강의 유입이 줄어드는 바로 그 시점에 구독·스토어·오프라인 세 축을 올리는 회의였습니다. 우연이지만 순서는 맞습니다</div></li>
    <li><div class="t">다만 셋 다 '씨 뿌리기'다</div><div class="m">구독 사이트·가격비교·스토어 10배는 전부 11~12월에야 돈이 됩니다. <b>10~11월 현금은 여전히 원크루 전환과 마지막 기수에서 나옵니다</b> — 그쪽을 비우면 안 됩니다</div></li>
    <li><div class="t">수강생 재고 규칙이 둘을 잇는다</div><div class="m">사입 안전장치는 지금 당장 원크루 상담에서 쓸 수 있는 문장이면서, 동시에 3PL 재고 판매의 물건을 모아줍니다 — 이번 주 항목 중 가장 수지가 맞습니다</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거: 10/6 15:00 메이브님(신정현) 회의 녹음 요약 노트(30분). 금액·목표는 회의에서 나온 계획값이며 실적이 아닙니다. '돈벌쥐 PD'는 녹음에 '돈블지PD'로 표기됨 · '뿌요'는 '뿌연'으로 표기됨 — 표기 확인 필요. 세 번째 사람 '보라 대표'는 이 회의에서 처음 나온 이름으로, 역할 확인 필요.</div>
"""

# ---------------------------------------------------------------- 인베이더 종료 대비
INVADER = """
<h1>인베이더 종료 대비</h1>
<p class="note">10/6 루크가 들은 이야기 기준입니다. <b>확정된 사실이 아니라 전해 들은 것</b>이고, 아래 판단은 그 전제 위에서 세운 대비안입니다. 뒤집히면 그때 지우면 됩니다.</p>

<h2>들은 것 <small>10/6</small></h2>
<div class="card red">
  <ul class="list">
    <li><div class="t">인베이더가 강의를 접을 것 같다</div><div class="m">전해 들은 이야기 · 시점·범위 확인 필요</div></li>
    <li><div class="t">뷰셀(메이브님)은 이번 <b>4기가 마지막</b></div><div class="m">기수 일정 확인 필요</div></li>
    <li><div class="t">루크는 이번 <b>6기가 마지막일 확률이 높다</b></div><div class="m">기수 일정 확인 필요</div></li>
    <li><div class="t">이번 기수는 <b>광고비를 쓰지 않고 유튜브 채널에만 의존</b>해서 운영</div><div class="m">인베이더 쪽 방침</div></li>
  </ul>
</div>

<h2>이미 있던 전조 <small>기록에서</small></h2>
<div class="card">
  <ul class="list">
    <li><div class="t">10/2 — 인베이더 관련 촬영이 한꺼번에 끊겼다</div><div class="m">돈벌쥐 PD 인터뷰에서 나온 이야기. 외부 채널 촬영이 전부 빠지면서 여러 사람이 생계 타격을 체감했고, 타이탄이 인베이더에서 분리된 것 같다는 말도 함께 나왔습니다 — 광고·제작비부터 줄인 흐름</div></li>
    <li><div class="t">9/29 — 인베이더 없이 가는 플랫폼을 이미 설계 중</div><div class="m">메이브님과의 회의에서 3자 구도(모객·락인·플레이어)를 짜고 10/8 본부장 미팅까지 잡아둔 상태. <a href="../platform/">전략 페이지</a></div></li>
    <li><div class="t">원칙에 이미 적혀 있던 것</div><div class="m">"인베이더를 통한 수취율 20%는 매출 엔진이 아니라 <b>리스트 확보 엔진</b>이다. 자체 런칭(50%)이 물량 엔진이고 직접 고가(90% 마진)가 마진 엔진이다"</div></li>
  </ul>
</div>

<h2>그래서 무엇이 끊기는가</h2>
<div class="card wrapx">
<table>
<tr><th>인베이더가 해주던 것</th><th>끊기면</th><th>대체</th></tr>
<tr><td><b>신규 명단</b> — 광고로 사람을 모아 특강에 앉혀주던 것</td><td>가장 큰 손실. 매출보다 <b>리스트 유입</b>이 끊긴다</td><td>유튜브·카톡·카페 자체 리스트 + 신규 플랫폼 모객 축</td></tr>
<tr><td><b>광고비 집행</b> — 돈을 대신 태워주던 자리</td><td>이번 기수부터 이미 없음(유튜브만)</td><td>자체 광고 상한 설정 · 1기 1,000만 선</td></tr>
<tr><td><b>판 깔기</b> — 기수 운영·결제·고객 응대 틀</td><td>우리가 직접 짜야 함</td><td>신규 플랫폼 3자 구도(락인 축이 담당)</td></tr>
<tr><td>수취율 20%</td><td>안 떼이는 게 이득</td><td>자체 런칭은 배분 1/3, 직접 판매는 거의 전부</td></tr>
</table>
<div class="note">핵심은 돈이 아니라 <b>사람이 들어오던 입구</b>가 닫힌다는 것입니다.</div>
</div>

<h2>이번 기수가 마지막이라면, 반드시 챙길 것 <small>순서대로</small></h2>
<div class="card accent">
  <ol class="tl" style="margin-top:6px">
    <li><div class="t">수강생 명단을 우리 쪽으로 옮긴다</div><div class="d">인베이더 기수가 끝나면 그 명단은 남의 것입니다. 카톡 오픈채팅·네이버 카페·유튜브 멤버십 중 <b>최소 한 곳</b>에 들어오게 하는 동선을 이번 기수 안에 넣어야 합니다. 자료 배포·질의응답·사례집을 미끼로. 개인정보 수집은 동의 받고.</div></li>
    <li><div class="t">마지막 기수를 증거로 남긴다</div><div class="d">신규 플랫폼 1기를 모집할 때 필요한 것은 말이 아니라 숫자입니다. 6기·4기 수강생의 성과·후기·비포애프터를 <b>지금</b> 모아두세요. 끝나고 나면 연락이 안 됩니다.</div></li>
    <li><div class="t">PD·본부장 미팅을 앞당긴다</div><div class="d">10/5 초이스토리 PD · 10/8 종혁 본부장이 잡혀 있습니다. 인베이더가 접는다는 이야기는 이 미팅의 <b>명분이자 타이밍</b>입니다 — "그 자리가 비니 우리가 한다"가 설득 한 줄이 됩니다. 다만 들은 이야기이므로 단정해서 말하지는 마세요.</div></li>
    <li class="big"><div class="t">강사·촬영 인력이 흩어지기 전에 잡는다</div><div class="d">10/2 녹음대로라면 인베이더 라인의 영상 PD·강사들이 이미 일감이 끊긴 상태입니다. 신규 플랫폼에 필요한 사람을 지금 데려오기 가장 싼 때입니다.</div></li>
  </ol>
</div>

<h2>광고 없이 유튜브만으로 가면 <small>숫자가 어떻게 달라지나</small></h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">신청자 수는 준다 — 각오할 것</div><div class="m">광고로 밀어 넣던 인원이 빠집니다. 추석 특강 100명 신청 같은 규모는 기대하기 어렵습니다 (감소 폭은 예측 불가 · 확인 필요)</div></li>
    <li><div class="t">대신 들어오는 사람의 질은 올라간다 — 루크 본인이 한 말</div><div class="m">"광고 보고 바로 결제했지만 영상도 충분히 안 본 수강생은 신뢰가 낮아 관리가 어렵다. 영상을 많이 보고 비교·연구를 거쳐 들어온 사람은 신뢰도가 높다" (10/2 녹음). 유튜브만 남으면 뒤쪽만 들어옵니다</div></li>
    <li><div class="t">그러니 이번 기수는 '수'가 아니라 '전환'으로 본다</div><div class="m">신청자 수가 절반이 되어도 원크루 전환이 같으면 손해가 아닙니다. 애초에 목표가 1~2명(3,300~3,900만) 전환입니다</div></li>
    <li><div class="t">영상 쪽에 더 실어야 한다</div><div class="m">유입이 유튜브 하나로 좁아지면 업로드 주기와 영상 설명란 동선이 그대로 매출선이 됩니다. <b>10월 말 무료 라이브 신청 링크</b>가 더 중요해졌습니다</div></li>
  </ul>
</div>

<h2>대체 입구 세 개 <small>어디로 사람을 받을 것인가</small></h2>
<div class="card">
  <ul class="list">
    <li><span class="tag p0">P0</span><div class="t">신규 강의 플랫폼 — 10/8 본부장 미팅</div><div class="m">인베이더 자리를 그대로 대신하는 구조. 모객(PD) · 락인(본부장) · 플레이어(루크·메이브님). 250만×20명 = 5,000만 · <a href="../platform/">전략</a></div></li>
    <li><span class="tag p0">P0</span><div class="t">10월 말 무료 라이브 — 자체 리스트 만들기</div><div class="m">남의 명단이 아니라 내 명단을 만드는 유일한 직접 경로. 10/25(일) 19:00 언급 · 확정 여부 확인 필요 · <a href="../guides/free-live/">설명서</a></div></li>
    <li><span class="tag p1">P1</span><div class="t">원크루 직접 판매</div><div class="m">기수 모집 없이도 문의 하나가 3,300만. 유튜브·블로그 검색 유입에서 바로 상담으로 가는 동선을 이번 달에 손보는 게 수지가 맞습니다</div></li>
  </ul>
</div>

<h2>지금 확인해야 할 것</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">인베이더 종료가 사실인지, 어느 범위인지</div><div class="m">강의 사업만인지 전체인지 · 언제까지인지 · 누구에게서 들은 이야기인지</div></li>
    <li><div class="t">6기·4기 일정</div><div class="m">모집 시작·종료, 강의 기간. 명단 확보 동선을 넣을 수 있는 마지막 시점이 언제인지</div></li>
    <li><div class="t">계약 조건</div><div class="m">수강생 명단·콘텐츠·후기의 소유가 계약서에 어떻게 적혀 있는지. 명단을 우리 쪽으로 받는 것이 가능한 조건인지</div></li>
    <li><div class="t">메이브님과 입을 맞출 것</div><div class="m">4기·6기를 같이 마지막으로 치른다면, 두 사람이 같은 동선으로 명단을 모아야 합치는 의미가 있습니다</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거: 10/6 루크 구두(인베이더 종료 전망·4기/6기·광고 없이 유튜브 의존 — 전해 들은 이야기, 미확정) · 10/2 돈벌쥐 PD 인터뷰 녹음(인베이더 촬영 중단, 타이탄 분리설, 광고 유입 수강생의 신뢰도) · 9/29 메이브님 회의 녹음(인베이더 실패 분석·3자 구도·10/8 미팅) · 프로젝트 원칙(수취율 20% = 리스트 엔진). 감소 폭·전환율 등 숫자는 예측이며 실적이 아닙니다.</div>
"""

# ---------------------------------------------------------------- 사업 유니버스 지도
UNI_REGIONS = [
 {"id":"ch","no":"①","name":"채널·브랜딩","sub":"신뢰 → 유입","color":"#4fd1a5","ax":90,"ay":130,
  "desc":"사람이 나를 알게 되는 입구. 이 구역이 꺼지면 나머지 구역의 신규 유입이 멈춥니다.",
  "nodes":[
   {"id":"yt","n":"유튜브 1만","full":"유튜브 멘토루크","st":"on","big":1,"d":"구독자 약 1만 명. 주 1개 공개 강의 업로드 유지. 멤버십 4,900원(특강 풀버전·월 상품 브리핑) 개설 예정."},
   {"id":"cafe","n":"네이버 카페","full":"네이버 카페","st":"on","d":"선판매·공지 라인. 신규 강의 플랫폼에서는 이 역할을 '락인 축'이 맡는 구조로 설계 중."},
   {"id":"kakao","n":"카톡 1천","full":"카카오톡 커뮤니티","st":"on","d":"약 1,000명. 특강 공지와 선판매가 여기서 돕니다."},
   {"id":"vcell","n":"뷰셀 채널","full":"뷰셀 채널 (메이브님)","st":"on","d":"화장품 쪽 유입. 2화 촬영 완료, 10/7 공개 예정."},
   {"id":"live","n":"무료 라이브","full":"10/25 무료 라이브 특강","st":"build","d":"10/6 촬영에서 확정 — 4종 자판기 전체 시스템 사용법과 저가 소싱 노하우를 공개하고, 고정 댓글 링크로 단톡방에 들어온 시청자 전원에게 자동 등록 자판기 7일 무료 이용권을 지급. 남의 명단이 아니라 내 명단을 만드는 자리이자 12월 초월스토리 런칭 퍼널의 리허설. 시각은 10/25(일) 19:00로 언급됨 — 재확인 필요.","href":"../guides/free-live/","hl":"설명서"},
   {"id":"mktg","n":"마케팅 대행","full":"SNS 채널 운영 대행","st":"build","exp":1,"d":"유튜브·인스타그램·틱톡 채널 운영(영상 업로드 포함)을 마케팅 업체에 맡기는 협업. 유튜브는 업체가 운영 전반을 맡는 구조라 '편집자' 권한으로, 틱톡은 기존 개인 계정 대신 브랜드용 신규 계정을 새로 만들어 넘기기로 결정.","from":"마케팅 업체와의 협의 (9/14)"},
   {"id":"blog","n":"멘토루크 블로그","full":"멘토루크 블로그","st":"build","exp":1,"d":"플라우드 녹음을 자동 수집해 글감으로 쓰는 루크 전용 블로그. 글 틀과 발화 분석(내 말 비율·상대 발화 수)까지 붙어 있음.","from":"클로드 코드 작업 보고 (10/4)"},
   {"id":"commu","n":"고객 커뮤니티 사이트","full":"고객 커뮤니티 사이트","st":"idea","exp":1,"d":"정보 게시 중심의 자체 커뮤니티 사이트. 9/28 회의에서 루크가 개발하려는 세 사이트 중 하나로 언급됨.","from":"9/28 회의 (메이브님·디노)"},
   {"id":"trade","n":"개인 트레이드 채널","full":"개인 트레이드 채널","st":"idea","exp":1,"d":"9/29 메이브님 회의에서 루크 개인 과제로 나온 신규 채널. 다루는 내용과 플랫폼은 아직 기록이 없어 확인 필요.","from":"9/29 메이브님 회의"},
  ]},
 {"id":"kn","no":"②","name":"지식·교육","sub":"신뢰 → 매출","color":"#e3b04b","ax":280,"ay":180,
  "desc":"신뢰를 돈으로 바꾸고, 검색·추천으로 새 사람을 데려오는 줄. 금액은 모두 계획값이며 실적이 아닙니다.",
  "nodes":[
   {"id":"onecrew","n":"원크루","full":"원크루 (ONE CREW)","st":"on","big":1,"d":"평생 파트너십 컨설팅. 정가 3,900만 / 루크 수강생 출신 3,300만. 한 사람의 삼각 파이프라인을 같이 설계하고 세우는 것이 목표.","href":"../philosophy/","hl":"삼각 파이프라인"},
   {"id":"ilsip","n":"일십백천","full":"일십백천","st":"on","d":"990만. 삼각형 중 '브랜딩' 한 축에 집중하는 브랜드 인큐베이팅. 약 400개 영상 강의 + 1:1. 수료자가 원크루로 올라오는 사다리.","href":"../philosophy/","hl":"삼각 파이프라인"},
   {"id":"plat","n":"강의 플랫폼","full":"신규 강의 플랫폼","st":"build","big":1,"d":"메이브님과 3자 구도(모객 / 락인 / 플레이어). 250만×20명 = 5,000만, 광고 약 1,000만 제외 4,000만. 3인이면 25명에 각 1,300만. 10/5 PD 미팅 → 10/8 종혁 본부장 미팅.","href":"../platform/","hl":"전략 페이지"},
   {"id":"toolkit","n":"300만 툴킷","full":"300만 툴킷 프로그램","st":"idea","d":"자동등록+소명서+연출컷 1년 + 8주 코칭 + 파일 구독 = 300만. 1기 8명 목표."},
   {"id":"dino","n":"디노 12주","full":"디노(미니쌤) 12주 빌드업","st":"build","d":"AI 셀러 실무 교육 라인. 1달 90 / 2달 200 / 3달 350만 기준, 상품별 배분 비율 확정 필요. 10/5 1주차 시작.","href":"../guides/dino-12weeks/","hl":"설명서"},
   {"id":"kititi","n":"키티티 컨설팅","full":"키티티바이지영 컨설팅","st":"on","d":"윤지영 원장(성신여대 인근 메이크업 샵)의 브랜딩·확장 자문. 상표 출원 진행 중, 2월 샵 오픈 목표, 상담 사이트 운영. 월 고정 자문 + 매출 연동으로 유료 전환이 과제.","href":"../grants/","hl":"정부지원사업 정리"},
   {"id":"sudan","n":"셀러들의 수다","full":"셀러들의 수다 (신규 교육회사)","st":"idea","exp":1,"d":"메이브님(신정현)과 운영하려는 교육회사 — 교육에 3PL을 묶은 형태. 신규 법인 설립 vs 힐링디어스 상호 변경 후 이사 선임 사이에서 고민 중이고, 이사로 들이면 기존 재무가 보일 수 있어 신규 설립 쪽으로 기울어 있음.","from":"메이브님과의 법인 논의 (10/2)"},
   {"id":"own","n":"자체 강의 2027","full":"회사 자체 강의 (2027)","st":"idea","exp":1,"d":"내년에 회사 이름으로 직접 강의를 열고, 3PL 재고 판매와 연계하려는 구상.","from":"3PL 수익 구상 (9월)"},
   {"id":"chowol","n":"초월스토리","full":"초월스토리 (강사 협업)","st":"build","exp":1,"d":"10/6 구두 합의 — 루크가 강사 섭외·강의 기획·PPT·라이브 코칭·프로그램 공유를 맡고, 초월스토리는 PG 수수료를 제외한 전체 매출의 8%를 고정 수수료로 지급. 강사와는 모든 비용을 뺀 순수익을 5:5. 289만 단일 상품이 유력하고 12월 초 유튜브 라이브로 30~40명 모집이 초기 목표. 문서화 전이며 비용 정의·참여 범위가 미확정.","from":"10/6 초월스토리 회의","href":"../chowol/","hl":"협업 조건 페이지"},
   {"id":"gaeul","n":"가을 강의 40명","full":"가을(정복녀) 대표님 강의 — 초월스토리","st":"build","big":1,"exp":1,"d":"10/7 루크 구두 — 가을 대표님이 초월스토리와 함께 강의 기획에 들어감. 후보 둘 중 미결이던 파일럿 강사가 사실상 확정된 것. 루크는 두 번 받는 구조다 — ① PG 제외 매출의 8%를 비용 차감 전에 먼저, ② 초월스토리:가을 5:5로 나눈 가을 몫에서 다시 6:4. 40명·289만·PG 3.5% 가정이면 ①이 892만이다. ②는 가을 대표님 6 : 루크 4이고 기준은 초월스토리가 제시할 약 2,200만이라, 루크 4는 880만·루크 합계 1,772만이 된다. 기준을 제시 상단 3,200만으로 두면 2,172만, 내 계산값 3,975만으로 두면 2,482만까지 올라간다 — 2,200만의 산출 근거를 초월스토리가 설명하지 않았으므로 그 비용 가정을 먼저 물어야 한다. 6:4는 초월스토리가 모르는 별도 계약이라 10/6 회의 녹음에는 없다. 모두 계획값.","from":"10/7 루크 구두","href":"../pilot/","hl":"파일럿 강사 결정"},
   {"id":"invader","n":"인베이더","full":"인베이더 (기수 강의 제휴)","st":"off","d":"지금까지 기수 강의로 신규 명단을 대 주던 제휴처. 수취율 20%는 매출 엔진이 아니라 리스트 확보 엔진이었습니다. 10/6에 '강의를 접을 것 같다'는 이야기를 들었고, 뷰셀은 4기·루크는 6기가 마지막일 확률이 높으며 이번 기수는 광고 없이 유튜브에만 의존해 돈다고 합니다. 모두 전해 들은 이야기로 미확정.","from":"10/6 루크 구두 (전해 들은 이야기)","href":"../invader/","hl":"종료 대비 페이지","exp":0},
   {"id":"callai","n":"전화 상담 AI","full":"전화 상담 AI","st":"idea","exp":1,"d":"'이거 괜찮은 겁니까' 유형의 계약 문의 전화가 매우 많고 녹음이 100건 넘게 있음(한 통 10~30분). 이 사례들을 분석해 해당 유형만이라도 AI가 답하게 만들려는 구상.","from":"상담 전화 자동화 논의 (9/17)"},
  ]},
 {"id":"pr","no":"③","name":"상품·유통","sub":"반복 → 회전","color":"#8fb0ff","ax":268,"ay":600,
  "desc":"신뢰가 없어도 상품 자체로 유입이 생기는 줄. 채널이 쉬어도 돈이 끊기지 않게 받쳐주는 자리입니다.",
  "nodes":[
   {"id":"tpl","n":"3PL 물류","full":"3PL 물류 대행","st":"on","big":1,"d":"수강생 재고 보관·출고 대행. 뿌요가 운영. 입고 미처리 상태에서 운송장이 나가는 오류를 잡는 안정화가 진행 중.","href":"../guides/logistics-stabilize/","hl":"설명서"},
   {"id":"resale","n":"재고 판매","full":"수강생 재고 외부 판매","st":"build","d":"창고에 잠든 수강생 재고를 회사가 당근·번개장터·네이버에서 판매하고 수수료 15~20%. 동의서 → 재고 시트 → 당근 비즈프로필 → 30개 등록 순서. 10/6 회의에서 규칙 합의 — 사입 50일이 지나도 안 팔리면 마진을 낮춰 원금 회수, 그래도 어려우면 강사에게 재고 처리를 신청하고 신청 목록을 대기열로 순차 처리.","href":"../guides/3pl-resale/","hl":"설명서"},
   {"id":"store","n":"창고형 매장","full":"오프라인 창고형 매장","st":"idea","exp":1,"d":"창고 재고를 오프라인에서 직접 파는 구조. 고정비가 낮은 오픈데이+온라인 판매 모델을 더 무거운 대안보다 먼저 두기로 한 기록이 있음. 위치·평수·운영 인력·취급 품목은 아직 미정 — 확인 필요.","from":"3PL 수익 구상 (10월)"},
   {"id":"toolbox","n":"루크 툴박스","full":"루크 툴박스","st":"build","big":1,"d":"월 19,900 / 연 199,000, 오프라인샵 팩 +9,900. 아래 도구들을 하나의 구독으로 묶어 파는 자리. 12월 500명 → 3월 1,000명 목표. 개발자 계정 3종 등록이 모든 배포의 앞단. 10/6 메이브님 회의에서 구체화 — 일회성 판매 대신 구독으로 전환(유지보수 때문), 토스 연동 결제, 깃허브 자동 업데이트·설치, 수강생 전용 라운지와 부업 콘텐츠를 같이, 비수강생에게도 열어 신규 유치, 1인 사업자용 마케팅 도구 사이트는 따로, 수익은 개발자별 차등 분배 검토 중.","href":"../guides/developer-accounts/","hl":"개발자 계정 설명서"},
   {"id":"mvstore","n":"메이븐 스토어","full":"메이븐 스토어 (신정현)","st":"on","d":"메이브님이 직접 돌리는 스마트스토어. 지금 월 순수익 80~100만, 이번 달 물동량 2,300건 예상. 4분기 목표는 월 순수익 1,000만과 일 200건·월 6,000건 — 물동량을 올리는 이유는 매출보다 택배비 협상력과 보라 대표 인건비 충당. 스토어 재정비·집중 품목 선정·사입 비중 확대·수강생 재고 위탁판매로 간다.","from":"10/6 메이브님 회의","exp":1},
   {"id":"consign","n":"위탁판매","full":"위탁판매 (메이크업헬퍼)","st":"build","d":"원크루 최은봉 대표 건. 위수탁계약서 기준(사입 아님). 국내는 토스·당근 등 브랜드사 미입점 플랫폼·폐쇄몰·공동구매, 해외는 쇼피·큐텐재팬·이베이. 12주 테스트, 광고 상한 약 189만, 11월 말 판정."},
   {"id":"giant","n":"거인의 도구공방","full":"거인의 도구공방 (신규 판매 채널)","st":"build","big":1,"exp":1,"d":"10/8 루크 업무지시 — 4분기 '신규채널 수익화'로 거인의 도구공방 사이트 판매를 시작한다. 자체 사이트에서 직접 파는 첫 채널이라, 스마트스토어·오픈마켓과 달리 플랫폼 수수료와 노출 규칙에서 벗어나 있다. 같은 분기에 오프라인 판매도 '물류가 좀 정리되면' 시작할 계획이어서 두 줄이 물류 보완에 함께 걸려 있다. 취급 품목·가격·사이트 구축 상태·오픈 시점은 아직 기록이 없어 확인 필요.","from":"10/8 루크 업무지시"},
   {"id":"beauty","n":"미용 가격비교","full":"헤어·메이크업 가격비교 사이트","st":"build","exp":1,"d":"지영 원장과 함께 구축 중. 가격 수집의 법적 이슈를 피해 공지된 가격만 쓰기로 했고, 커뮤니티를 함께 붙여 강남언니식 플랫폼 수익 구조를 벤치마킹할 계획. 쿠팡 가격비교 쪽 크롤링은 플랫폼 정책 위반 가능성이 지적돼 법적 검토 전까지 보류.","from":"10/6 메이브님 회의"},
  ]},
 {"id":"base","no":"④","name":"기반·자금","sub":"받치는 땅","color":"#b79cff","ax":78,"ay":560,
  "desc":"세 줄을 떠받치는 바닥. 돈을 버는 줄은 아니지만 여기가 흔들리면 위의 셋이 같이 흔들립니다.",
  "nodes":[
   {"id":"grant","n":"정부지원사업","full":"정부지원사업","st":"build","d":"루크 본인은 해당 없고 지영 원장·메이브님·디노·뿌요가 대상. 2026년 해당분 정리와 2027년 도전 리스트(지원금·자격·과제·경쟁률)를 따로 모아 뒀습니다.","href":"../grants/","hl":"정부지원사업 페이지"},
   {"id":"corp","n":"힐링디어스(주)","full":"힐링디어스(주)","st":"on","d":"설립 후 매출 없이 유지된 업력 약 5년 법인. 스칸센 A동 709호는 9/30부로 계약 종료, 새 본점은 비과밀억제권역을 피해 구리 시내 비상주 사무실로 알아보기로 함."},
   {"id":"seoul","n":"서울 이전·건물","full":"서울 이전 · 건물 매입","st":"idea","exp":1,"d":"내년 초 사무실·강의장을 서울로, 현 사무실은 창고·물류 거점으로. 월 렌트가 300~500만을 넘어가면 자체 건물 매입을 검토. 10/6 기준 — 추가 보증금 부담으로 한 번 보류했다가 더 나은 상권을 위해 서울 시내 빌딩으로 재검토 중이며 공동 투자자를 물색. 자금 조달 계획은 아직 없음.","from":"9/29 · 10/6 메이브님 회의"},
  ]},
 {"id":"tool","no":"⑤","name":"도구·자동화","sub":"만들어서 묶어 판다","color":"#ff9f7a","ax":180,"ay":760,
  "desc":"직접 만들어 쓰고, 수강생에게 기본판을 무료로 풀어 강의 후킹으로 쓰고, 외부·맞춤·구독은 유료로 받는 자리. 이것들이 모여 루크 툴박스 구독이 됩니다.",
  "nodes":[
   {"id":"margin","n":"마진메이커","full":"마진메이커","st":"build","exp":1,"d":"상품소싱 마진 자동계산 크롬 확장. 구매처 가격을 자동 계산하고, 모르는 사이트는 사용자가 캡처 영역을 지정해 OCR로 읽으며, 사이트별 할인 규칙을 서버에 쌓아 점점 정확해지게 하기로 결정.","from":"도구 개발 논의 (10월)"},
   {"id":"cut","n":"연출컷메이커","full":"연출컷메이커","st":"on","exp":1,"d":"AI 상품 연출컷 생성 크롬 확장. Gemini API를 BYOK(키는 사용자 것) 방식으로 써서 수강생에게 배포.","from":"도구 개발"},
   {"id":"typer","n":"블로그타이퍼","full":"블로그타이퍼","st":"build","exp":1,"d":"네이버 블로그에 붙여넣기가 아니라 사람이 키보드로 치듯 한 글자씩 입력하는 자동화. Claude Code + Playwright 방식으로 결정.","from":"블로그 자동화 논의 (8/30)"},
   {"id":"soam","n":"소명서 메이커","full":"정가품 소명서 메이커","st":"build","exp":1,"d":"네이버 정가품 소명서를 자동 생성하는 프로그램. Vercel claim·Drive OAuth 클라이언트 ID·실제 API 키 테스트 3건이 마무리로 남아 있음.","from":"수강생 대응 도구"},
   {"id":"videof","n":"영상공장","full":"영상공장 (동영상 자동 제작)","st":"build","exp":1,"d":"동영상을 자동으로 만드는 서비스. 9/28 회의에서 개발하려는 세 사이트 중 하나로 나왔고, API 키 5개 발급과 목소리 1~3분 녹음이 다음 단계.","from":"9/28 회의 (메이브님·디노)"},
   {"id":"voice","n":"내 목소리 엔진","full":"내 목소리 엔진","st":"idea","exp":1,"d":"유료 서비스를 쓰지 않고 직접 만들어, 본인 목소리만 특화 학습해 재현. AI API는 텍스트만 만들고 출력은 프로그램이 루크 목소리로. 텍스트를 넣으면 오디오 파일을 만드는 쪽도 함께 원함.","from":"음성 프로그램 구상 (9/8)"},
   {"id":"bsj","n":"배수진","full":"배수진 (목표달성 앱)","st":"idea","exp":1,"d":"돈을 걸고 목표를 달성하는 앱. 프로토타입 검토 단계. 셀러에 국한하지 않는 파이프라인을 원한다는 방향과 맞닿아 있음.","from":"앱 구상"},
   {"id":"autoreg","n":"자동등록","full":"자동 상품등록 프로그램 (등록 자판기)","st":"build","exp":1,"d":"4종 ‘자판기’ 프로그램 중 하나. 상품 선택 → 담기 → 등록 시작 3번 클릭으로 끝나고, 제미나이 연동으로 상품명·대표 사진·상세페이지를 3~5분 안에 자동 생성. 글자 추출(OCR)은 확장 프로그램 단에서 하고 AI는 추출된 텍스트로 상세페이지만 만드는 구조가 낫다고 봄. 네이버 API 정책·키·IP 차단으로 등록 실패가 나던 건의 원인 진단이 남아 있음.","from":"9/28 회의 · 도구 개발"},
  ]},
]

# (a, b, 관계 설명) — 확인되지 않은 연결은 설명에 '확인 필요'를 남김
UNI_EDGES = [
 ("luke","onecrew","1:1 세션을 루크가 직접 진행"),
 ("luke","plat","플레이어·강사 교육을 루크·메이브님이 맡는 구도"),
 ("luke","toolbox","프로그램 기획·개발이 루크 손에 있음"),
 ("luke","kititi","원장 자문을 루크가 직접"),
 ("luke","tpl","운영은 뿌요, 규칙 승인은 루크"),
 ("luke","yt","촬영·녹화가 루크 시간의 큰 몫"),
 ("luke","trade","9/29 회의에서 루크 개인 과제로 나온 신규 채널"),
 ("yt","live","영상 설명란·고정댓글에 라이브 신청 링크"),
 ("yt","onecrew","영상 보고 들어온 문의가 상담으로"),
 ("yt","toolbox","수강생에겐 도구 기본판 무료 → 외부·구독은 유료"),
 ("yt","mktg","유튜브 채널 운영을 업체에 '편집자' 권한으로 위임"),
 ("live","onecrew","라이브 참석자 → 상담 → 전환"),
 ("kakao","live","카톡 1천에 특강·라이브 공지"),
 ("cafe","kakao","같은 선판매·공지 라인"),
 ("cafe","plat","플랫폼의 락인 축이 카페 운영을 맡는 구조"),
 ("cafe","commu","네이버 카페 역할을 자체 사이트로 옮기는 구상"),
 ("vcell","plat","뷰셀 채널이 플랫폼 모객 자산"),
 ("vcell","consign","화장품 유입과 메이크업헬퍼가 같은 상품군"),
 ("blog","typer","사람처럼 치는 자동 입력 프로그램이 블로그를 돌림"),
 ("blog","yt","같은 녹음·강의 내용을 글로 다시 씀"),
 ("chowol","plat","강의 플랫폼 3자 구도에서 모객 축이 실제 계약으로 구체화된 자리"),
 ("chowol","invader","인베이더가 하던 기수 운영·모객 자리를 대신하는 그림"),
 ("chowol","yt","유튜브 라이브가 런칭 퍼널의 중심 — 시청자 400~600명 목표"),
 ("chowol","live","10/25 무료 라이브가 12월 런칭 퍼널의 리허설"),
 ("chowol","onecrew","강사를 공급하는 자리 — 루크가 가르치는 구조를 본인에게 적용"),
 ("gaeul","chowol","초월스토리 협업의 첫 실물 — 파일럿 강사 자리가 채워진 것"),
 ("gaeul","onecrew","원크루를 통과한 사람이 강사가 되는 첫 사례 — 사다리의 맨 윗칸"),
 ("gaeul","live","10/25 무료 라이브에 게스트 10분으로 카메라 테스트"),
 ("gaeul","yt","12월 라이브와 사전 영상 4편의 얼굴"),
 ("giant","tpl","물류가 정리돼야 오프라인·사이트 판매가 같이 열린다 — 4분기 선행 조건"),
 ("giant","resale","자체 사이트는 수강생 재고를 플랫폼 수수료 없이 돌릴 수 있는 출구"),
 ("invader","yt","이번 기수는 광고 없이 유튜브 채널로만 모객한다고 들음"),
 ("invader","onecrew","인베이더 기수 수강생이 원크루 전환 후보 풀이었다"),
 ("invader","vcell","뷰셀도 같은 라인 — 4기가 마지막이라고 들음"),
 ("invader","plat","여기가 닫히는 자리를 신규 강의 플랫폼이 대신한다"),
 ("invader","live","명단이 끊기면 자체 무료 라이브가 유일한 직접 입구"),
 ("mvstore","resale","수강생 재고를 메이븐 스토어가 위탁으로 받아 판다"),
 ("mvstore","tpl","물동량이 늘면 3PL 물류가 그만큼 받아야 한다"),
 ("mvstore","vcell","같은 사람의 채널과 스토어 — 콘텐츠가 곧 상품 홍보"),
 ("mvstore","luke","매출 상위 상품 링크를 받아 루크가 추가 판매 전략을 짠다"),
 ("beauty","kititi","지영 원장과 함께 구축 중 — 샵의 실제 가격·시술 데이터가 바탕"),
 ("onecrew","ilsip","일십백천 수료자가 원크루로 올라오는 사다리"),
 ("ilsip","kititi","키티티가 브랜딩 축 컨설팅의 실제 사례"),
 ("onecrew","consign","최은봉 대표(원크루) 건이 메이크업헬퍼 위탁"),
 ("onecrew","tpl","수강생 재고가 3PL 창고로 들어옴"),
 ("onecrew","callai","계약 문의 전화 녹음 100건+가 AI 학습 재료"),
 ("plat","onecrew","플랫폼 수강생이 원크루 후보 풀"),
 ("plat","sudan","메이브님과 같이 세우는 교육 축이라 한 몸으로 움직임"),
 ("sudan","corp","신규 법인 설립 vs 힐링디어스 상호 변경 사이에서 고민 중"),
 ("sudan","tpl","교육에 3PL을 묶은 형태의 회사 구상"),
 ("own","resale","자체 강의를 3PL 재고 판매와 연계하려는 구상"),
 ("own","sudan","자체 강의를 어느 회사 이름으로 할지와 맞물림 (확인 필요)"),
 ("toolkit","toolbox","툴킷에 들어가는 프로그램이 툴박스 구독 상품과 같은 것"),
 ("toolkit","autoreg","툴킷 구성의 자동등록 1년 이용권"),
 ("toolkit","soam","툴킷 구성의 소명서 1년 이용권"),
 ("toolkit","cut","툴킷 구성의 연출컷 1년 이용권"),
 ("dino","corp","디노 독립 수익이 서야 사무실 구조가 안정"),
 ("dino","videof","AI 영상 제작을 디노 라인에서 먼저 돌려봄"),
 ("tpl","resale","창고에 잠든 재고가 외부 판매 물건"),
 ("resale","store","창고형 매장이 재고를 오프라인으로 빼는 다음 칸 (확인 필요)"),
 ("tpl","store","같은 창고를 쓰는 구조인지 확인 필요"),
 ("resale","yt","팔린 실적이 다시 영상·강의 소재"),
 ("resale","cut","판매용 상품 사진을 연출컷으로 만드는 흐름 (확인 필요)"),
 ("grant","kititi","지영 원장이 2027 도전 대상"),
 ("grant","dino","디노 폐업·업력 시나리오를 같이 검토"),
 ("grant","vcell","메이브님도 지원사업 대상"),
 ("corp","tpl","통신판매업 신고·명의가 법인"),
 ("corp","seoul","본점 주소·이전 등기가 서울 이전과 맞물림"),
 ("seoul","store","서울 이전·건물 매입이 오프라인 매장 자리와 겹침 (확인 필요)"),
 ("seoul","plat","플랫폼이 안정되는 시점에 강의장 포함 이전"),
 ("margin","toolbox","툴박스 구독에 묶이는 도구"),
 ("cut","toolbox","툴박스 구독에 묶이는 도구"),
 ("typer","toolbox","툴박스 구독에 묶이는 도구"),
 ("soam","toolbox","툴박스 구독에 묶이는 도구"),
 ("videof","toolbox","툴박스 구독에 묶이는 도구"),
 ("autoreg","toolbox","툴박스 구독에 묶이는 도구"),
 ("bsj","toolbox","셀러에 국한하지 않는 파이프라인 — 툴박스가 가려는 방향"),
 ("margin","yt","수강생에게 기본판을 풀어 강의 후킹으로"),
 ("autoreg","tpl","등록·출고가 물류와 바로 이어짐"),
 ("callai","voice","AI가 루크 목소리로 답하도록 연결하려는 구상"),
 ("voice","videof","텍스트 → 루크 목소리 오디오를 영상에 얹음"),
 ("videof","yt","영상 제작 비용을 줄여 채널 운영을 가볍게"),
 ("beauty","toolbox","오프라인샵 팩과 같은 묶음인지 확인 필요"),
 ("commu","toolbox","자체 사이트·구독 사이트를 같은 스택으로 짓는 구상 (확인 필요)"),
]



# 가능성 연결 — 기록된 사실이 아니라 루크의 자산을 보고 클로드가 검토한 '이을 수 있는 선'
# (a, b, 왜 될 것 같은지, 그러려면 필요한 것, 거리 1=지금 당장 / 2=이번 분기 / 3=내년)
UNI_POSS = [
 ("resale","onecrew","수강생 재고를 회사가 팔아주는 것을 원크루·일십백천 혜택으로 묶으면, 고가 상품을 결제할 때 '최악이어도 재고는 회수된다'는 안전장치가 생긴다. 상담에서 가장 많이 걸리는 지점이 바로 손실 공포다.","판매 수수료와 회수 범위를 상품 설명에 명문화 · 재고 판매 첫 실적 몇 건",1),
 ("bsj","onecrew","컨설팅의 고질병은 숙제를 안 하는 것이다. 배수진(돈 걸고 목표달성)을 원크루·일십백천 과제 이행에 붙이면 실행률 장치가 된다. 내부에서 먼저 쓰고 그 데이터로 앱을 판다.","과제 단위 정의 · 돈을 거는 방식(환급·기부)의 법적 검토",1),
 ("autoreg","resale","재고 판매 상품을 여러 채널에 자동으로 올리면 사람 손 없이 회전한다. 지금 재고 판매가 느린 이유가 등록 노동이라면 바로 풀리는 병목.","자동등록의 네이버 API 차단 원인 해결 · 당근·번개장터 등록 경로 확인",1),
 ("typer","kititi","지영 원장 샵 블로그를 블로그타이퍼로 돌려 첫 외부 고객 사례를 만든다. '오프라인 샵 자동화'를 파는 데 필요한 것은 기능이 아니라 증거 한 건이다.","원장 동의 · 업종 글감 틀 · 네이버 제재 리스크 사전 설명",1),
 ("margin","beauty","가격비교는 '같은 물건이 어디서 얼마인지' 맞추는 같은 기술이다. 마진메이커 엔진을 미용 가격비교에 그대로 쓰면 새 사이트를 처음부터 짓지 않아도 된다.","시술명 표준화(상품명과 달리 표기가 제각각) · 수집 범위 결정",1),
 ("kititi","toolbox","툴박스 오프라인샵 팩(+9,900)의 첫 실사용자. 키티티에서 돌려보고 숫자가 나오면 미용 샵 대상 구독 영업의 레퍼런스가 된다.","샵용 기능 묶음 확정 · 한 달 사용 데이터",2),
 ("callai","toolbox","상담 AI를 '내 전화를 대신 받아주는 AI'로 돌리면 사업자 누구에게나 팔 수 있다. 내부용으로 만들어 외부로 파는 툴박스 공식 그대로.","녹음 100건의 사용 동의·비식별 처리 · 통화 연결 방식",2),
 ("soam","callai","소명·제재 대응 문의도 상담 전화의 큰 축이다. 같은 지식베이스로 묶으면 AI가 두 유형을 함께 답한다.","소명 사례 정리 · 답변 경계(법률 자문이 되지 않도록)",2),
 ("toolkit","dino","디노 12주 수료자가 300만 툴킷 1기의 첫 후보다. 교육 → 도구 묶음으로 올라가는 사다리가 이미 한 줄 있다.","12주 종료 시점과 툴킷 1기 모집 시점 맞추기 · 배분 비율",2),
 ("plat","videof","플랫폼의 챌린지 영상과 광고 소재를 영상공장으로 찍어내면 락인 축의 제작 부담이 크게 준다. 영상 제작비가 인베이더 실패의 한 축이었다.","영상공장 품질이 광고로 쓸 수준인지 1회차 검증",2),
 ("blog","onecrew","유튜브가 못 잡는 검색 수요를 블로그가 잡는다. 상담 사례 글은 '이거 괜찮은 겁니까' 유형이 검색으로 찾는 바로 그 글이다.","사례 공개 동의 · 상담 신청 동선 한 줄",2),
 ("commu","plat","플랫폼 락인 축이 쓸 커뮤니티를 자체 사이트로 지으면 네이버 카페 의존이 줄고 수강생 데이터를 회사가 갖는다. 소유권은 3자 협업에서 가장 중요한 조건이다.","본부장과의 역할·데이터 소유 합의가 먼저",2),
 ("mktg","vcell","채널 운영 대행 역량을 뷰셀에도 붙이면 메이브님 촬영 부담이 준다. 메이브님 시간이 플랫폼 쪽으로 넘어가야 하는 시점과 맞는다.","대행 범위에 뷰셀 포함 재협의 · 비용 분담",2),
 ("store","live","창고형 매장 오픈데이를 라이브 커머스 현장으로 쓰면 재고 소진과 콘텐츠를 한 번에 가져간다. 고정비 낮은 오픈데이 모델과 맞물린다.","매장 개설이 먼저 · 오픈데이 주기 결정",2),
 ("store","consign","메이크업헬퍼 위탁 물량을 오픈데이에서 직접 판다. 브랜드사 미입점 채널·폐쇄몰 조건과 성격이 맞는다 — 다만 계약서 문구 확인 필요.","위수탁계약의 판매 채널 조항 확인 · 매장 개설",3),
 ("voice","ilsip","내 목소리 엔진이 서면 400개 영상 강의의 개정과 재녹음을 다시 찍지 않고 한다. 강의 자산이 많을수록 이득이 커지는 구조.","엔진 품질이 강의로 쓸 수준인지 · 기존 강의 대본화",3),
 ("own","plat","플랫폼 1기는 3자 배분이지만 자체 강의는 전부 회사 몫이다. 플랫폼을 검증 무대로 쓰고 검증된 커리큘럼만 자체로 가져오는 순서가 자연스럽다.","플랫폼 협업 계약에 경업·IP 귀속 조항 정리가 먼저",3),
 ("own","tpl","자체 강의 수강생이 그대로 3PL 고객이 된다. 교육과 물류가 한 회사 안에서 도는 것이 셀러들의 수다 구상의 핵심이다.","법인 정리 · 3PL 수용 능력",3),
 ("grant","sudan","신규 법인은 업력이 짧아 창업 3년 이내 조건의 지원사업 문이 열린다. 힐링디어스(약 5년)로는 막히는 길이다.","대표자 요건·업종 코드 확인 필요 — 같은 업종 재창업으로 보면 제외될 수 있음",3),
 ("grant","store","오프라인 매장·물류 설비는 시설·공간 항목이 있는 지원사업과 맞는 구석이 많다.","사업 계획상 매장 개설 시점 · 해당 공고의 시설비 인정 범위 확인 필요",3),
 ("seoul","live","서울 강의장이 생기면 무료 라이브·특강을 오프라인 병행으로 돌릴 수 있다. 같은 사람을 만나도 전환이 다르다.","서울 이전 · 강의장 규모",3),
 ("trade","bsj","트레이드 채널과 '돈 걸고 목표달성'은 같은 관객(돈·성취)을 본다. 채널이 앱의 첫 사용자 풀이 된다.","트레이드 채널의 내용·플랫폼이 먼저 정해져야 함",3),
]

# 플라우드 최근 30일 녹음에서 센 언급 빈도 (recs=언급된 녹음 수, hits=총 언급 횟수)
BUZZ_WINDOW = "2026-09-06 ~ 2026-10-06"
BUZZ_SCANNED = 56
UNI_BUZZ = {
 "yt":(3,8), "cafe":(1,15), "kakao":(10,19), "vcell":(10,25), "live":(13,27), "mktg":(1,2),
 "blog":(2,6), "commu":(2,9), "trade":(1,1), "onecrew":(13,13), "ilsip":(1,1), "plat":(2,7),
 "toolkit":(0,0), "dino":(7,29), "kititi":(10,49), "sudan":(0,0), "own":(0,0), "callai":(3,6),
 "tpl":(7,23), "resale":(1,2), "store":(2,3), "toolbox":(0,0), "consign":(14,43), "beauty":(1,2),
 "grant":(3,9), "corp":(0,0), "seoul":(2,6), "margin":(0,0), "cut":(0,0), "typer":(0,0),
 "soam":(3,5), "videof":(1,2), "voice":(0,0), "bsj":(0,0), "autoreg":(15,46), "mvstore":(1,9),
 "chowol":(2,22), "invader":(2,14), "gaeul":(3,6), "giant":(1,1),
}
def buzz_score(i):
    r,h = UNI_BUZZ.get(i,(0,0)); return r + h/4.0
def buzz_heat(i):
    sc = buzz_score(i)
    return 3 if sc>=19 else (2 if sc>=10 else (1 if sc>0 else 0))


UNI_ANCHOR = {"ch":(96,180,-130), "kn":(268,250,95), "pr":(266,580,115), "base":(92,540,-75), "tool":(180,660,15)}

def universe_html():
    nodes = [{"id":"luke","n":"루크","full":"루크 (ONE CREW)","st":"on","big":2,"reg":"core","c":"#f0cd84",
              "ax":180,"ay":380,"az":0,"exp":0,"from":"","bz":0,"bh":0,"heat":0,
              "d":"다섯 구역이 전부 루크 한 사람을 지나갑니다. 그래서 구역을 늘리는 것보다 각 구역에 사람을 앉히는 것이 먼저입니다."}]
    for R in UNI_REGIONS:
        A = UNI_ANCHOR[R["id"]]
        for N in R["nodes"]:
            nodes.append({"id":N["id"],"n":N["n"],"full":N["full"],"st":N["st"],"big":N.get("big",0),
                          "reg":R["id"],"c":R["color"],"ax":A[0],"ay":A[1],"az":A[2],"d":N["d"],
                          "exp":N.get("exp",0),"from":N.get("from",""),
                          "bz":UNI_BUZZ.get(N["id"],(0,0))[0],"bh":UNI_BUZZ.get(N["id"],(0,0))[1],
                          "heat":buzz_heat(N["id"]),
                          "href":N.get("href",""),"hl":N.get("hl","")})
    data = {
      "nodes": nodes,
      "edges": [{"a":a,"b":b,"l":l} for a,b,l in UNI_EDGES],
      "poss": [{"a":a,"b":b,"l":l,"need":nd,"w":w} for a,b,l,nd,w in UNI_POSS],
      "buzz": {"window":BUZZ_WINDOW,"scanned":BUZZ_SCANNED},
      "regions": [{"id":R["id"],"no":R["no"],"name":R["name"],"sub":R["sub"],"color":R["color"],"desc":R["desc"]} for R in UNI_REGIONS],
    }
    body = """
<h1>사업 유니버스</h1>
<p class="note">사업·채널·상품·도구를 별로 두고, <b>실제로 이어져 있는 관계만 줄로 묶은 별자리</b>입니다. <b>전체 화면</b>으로 열면 지도만 꽉 차게 보고 그 안에서 바로 상세를 읽을 수 있습니다. <b>입체</b>로 바꾸면 손가락으로 돌려가며 볼 수 있고, <b>홈</b>을 누르면 처음 화면으로 돌아옵니다. <b>＋ 메모·새 별</b>로 지도 위에서 바로 새 사업이나 코멘트를 올릴 수 있습니다. 별을 누르면 그 별과 이어진 것만 남습니다. 사람들과의 대화에서 나온 확장 구상도 함께 올렸고, 어디서 나온 이야기인지 각 별에 적어 뒀습니다.</p>

<div class="uni-split" id="uniStage"><div class="uni-left">
<div class="sky"><svg viewBox="0 0 360 760" id="uniMap" role="img" aria-label="사업 유니버스 별자리" style="font-family:'Noto Sans KR',sans-serif;touch-action:none"></svg></div>
<div class="uniBar">
  <button type="button" id="uni2d" class="on">평면</button>
  <button type="button" id="uni3d">입체</button>
  <button type="button" id="uniHome">홈</button>
  <button type="button" id="uniFull">전체 화면</button>
  <button type="button" id="uniAdd">＋ 메모·새 별</button>
  <button type="button" id="uniDesk">데스크탑</button>
  <button type="button" id="uniPoss" class="on">가능성 선</button>
  <button type="button" id="uniBuzz">최근 많이 나온 별</button>
  <button type="button" id="uniExp">확장 구상만</button>
  <button type="button" id="uniReset">재배치</button>
</div>
<div class="legend" id="uniLeg">
  <span><i style="background:#f0cd84"></i>루크</span>
  <span><a href="#" data-reg="ch"><i style="background:#4fd1a5"></i>채널·브랜딩</a></span>
  <span><a href="#" data-reg="kn"><i style="background:#e3b04b"></i>지식·교육</a></span>
  <span><a href="#" data-reg="pr"><i style="background:#8fb0ff"></i>상품·유통</a></span>
  <span><a href="#" data-reg="base"><i style="background:#b79cff"></i>기반·자금</a></span>
  <span><a href="#" data-reg="tool"><i style="background:#ff9f7a"></i>도구·자동화</a></span>
</div>
<div class="legend uniLeg2" style="margin-top:-8px">
  <span><i style="background:var(--muted)"></i>채움 = 돌아감</span>
  <span><i style="border:2px solid var(--muted);background:transparent"></i>테두리 = 세우는 중</span>
  <span><i style="border:2px dotted var(--muted);background:transparent"></i>점선 = 구상</span>
  <span><svg width="26" height="8" style="vertical-align:-1px"><line x1="1" y1="4" x2="25" y2="4" stroke="#ffcf8a" stroke-width="2" stroke-dasharray="4 4"/></svg> 노란 점선 = 가능성</span>
  <span><i style="border:2px dotted #ff7b6e;background:transparent"></i>빨간 점선 = 종료 예정</span>
  <span>크고 고리가 번지는 별 = 최근 30일 대화에 많이 나온 것</span>
  <span id="uniTip"></span>
</div>

</div><div class="uni-right"><div class="card" id="uniPanel"></div></div></div>

<div class="uniForm" id="uniForm"><div class="box">
  <h3 id="ufTitle">내 메모 · 새 별 추가</h3>
  <p class="note" style="margin-top:4px">이 기기에 바로 저장돼 지도에 흰 별로 올라갑니다. <b>깃허브에 올리기</b>를 누르면 이슈로 접수되고, 다음 날 아침 자동 갱신 때 정식으로 지도에 반영됩니다.</p>
  <label for="ufKind">무엇을 추가할까요</label>
  <select id="ufKind"><option value="node">새 별 — 새 사업·채널·상품·도구</option><option value="comment">코멘트 — 기존 별에 메모</option></select>
  <div id="ufNodeBox">
    <label for="ufName">이름</label><input id="ufName" type="text" placeholder="예: 셀러 전용 중고 장비 마켓" maxlength="30">
  </div>
  <label for="ufTarget">어느 별에 이을까요 <span style="opacity:.7">(코멘트는 대상 별)</span></label>
  <select id="ufTarget"></select>
  <div id="ufLinkBox">
    <label for="ufLink">그 별과 어떤 관계인지 <span style="opacity:.7">(선택)</span></label>
    <input id="ufLink" type="text" placeholder="예: 창고 재고를 이쪽으로 돌린다" maxlength="60">
  </div>
  <label for="ufText">내용</label><textarea id="ufText" placeholder="무엇인지, 왜 하려는지, 지금 걸리는 것"></textarea>
  <div class="row">
    <button type="button" id="ufSave" class="on">지도에 올리기</button>
    <button type="button" id="ufGh">깃허브에 올리기</button>
  </div>
  <div class="row">
    <button type="button" id="ufCopy">클로드에 붙여넣을 글 복사</button>
    <button type="button" id="ufClose">닫기</button>
  </div>
  <div id="ufList"></div>
</div></div>

<div class="card red" style="margin-bottom:16px">
  <div class="t">10/6 — 인베이더가 강의를 접을 것 같다는 이야기</div>
  <div class="m">지도에 <b>인베이더</b> 별을 빨간 점선(종료 예정)으로 올렸습니다. 거기서 끊기는 줄이 어디로 가야 하는지와 마지막 기수에 챙길 것은 <a href="../invader/">인베이더 종료 대비</a>에 정리했습니다. 전해 들은 이야기로 아직 미확정입니다.</div>
</div>

<h2>최근 대화에 많이 나온 것 <small>플라우드 __BZWIN__</small></h2>
<p class="note">녹음 <b>__BZN__건</b>(2분 이상 업무 녹음, 사적인 것 제외)의 요약 노트에서 각 사업이 몇 번 나왔는지 센 결과입니다. 많이 나온 별일수록 지도에서 <b>크고, 고리가 번지고, 거기서 나가는 줄이 밝고 빠르게</b> 흐릅니다.</p>
<div id="uniBuzzList">__BUZZ__</div>

<h2>가능성 선 <small>지금 자산으로 이을 수 있는 것</small></h2>
<p class="note">기록에 있는 사실이 아니라, 지금 가진 것들을 보고 <b>이을 수 있어 보이는 연결</b>을 정리한 것입니다. 지도에서 노란 점선으로 그어 뒀고, 별을 누르면 그 별에서 뻗는 가능성만 모아 보입니다. 아니라고 보시면 지웁니다.</p>
__POSS__

<h2>이 별자리 보는 법</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">줄이 곧 사업</div><div class="m">별 세 개가 따로 있으면 부업 셋입니다. 줄로 엮여야 하나가 흔들려도 나머지가 받칩니다 — <a href="../philosophy/">삼각 파이프라인</a>의 핵심</div></li>
    <li><div class="t">입체로 보면 구역이 앞뒤로 갈라집니다</div><div class="m">같은 색끼리 깊이가 비슷하게 놓여 있어, 돌려 보면 어느 구역이 어디에 몰려 있는지 덩어리로 보입니다</div></li>
    <li><div class="t">가운데 루크에 줄이 몰리는 것이 지금의 병목</div><div class="m">루크에 직접 붙은 줄을 사람에게 넘기는 것이 구역을 늘리는 것보다 먼저입니다</div></li>
    <li><div class="t">⑤ 도구·자동화는 혼자 돈이 되지 않습니다</div><div class="m">만들어서 루크 툴박스 구독으로 묶이거나, 수강생에게 기본판을 풀어 강의 후킹이 될 때 돈이 됩니다. 줄이 툴박스로 모이는 이유</div></li>
    <li><div class="t">'확인 필요'가 붙은 줄</div><div class="m">아직 기록으로 확인되지 않은 연결입니다. 맞는지 알려주시면 확정하거나 지웁니다</div></li>
  </ul>
</div>

<h2>지도 위에서 바로 올리기</h2>
<div class="card accent">
  <ul class="list">
    <li><div class="t">＋ 메모·새 별</div><div class="m">지도 위 버튼(전체 화면 안에서도 됩니다). 새 사업·채널·상품을 올리거나, 고른 별에 코멘트를 답니다</div></li>
    <li><div class="t">지도에 올리기 — 바로 보입니다</div><div class="m">흰 점선 별로 지도에 즉시 올라갑니다. 다만 이 기기(브라우저)에만 저장돼 다른 기기에서는 안 보입니다</div></li>
    <li><div class="t">깃허브에 올리기 — 정식으로 들어갑니다</div><div class="m">깃허브 이슈로 접수됩니다. 매일 아침 6시 40분 자동 갱신이 이슈를 읽어 지도에 정식으로 넣고, 반영했다고 댓글을 달고 이슈를 닫습니다. 그때부터 모든 기기에서 보입니다</div></li>
    <li><div class="t">클로드에 붙여넣을 글 복사</div><div class="m">아침까지 기다리기 싫을 때. 복사해서 클로드 대화에 붙여넣으면 바로 올려 드립니다</div></li>
  </ul>
</div>

<h2>아직 비어 있는 자리</h2>
<div class="card gold">
  <p style="margin:0 0 8px">말씀해주시면 별이든 줄이든 그대로 넣습니다.</p>
  <ul class="list">
    <li><div class="t">오프라인 창고형 매장</div><div class="m">위치·평수·취급 품목·운영 인력·여는 시점. 3PL 재고를 쓰는 건지, 별도 매입인지</div></li>
    <li><div class="t">개인 트레이드 채널</div><div class="m">무엇을 다루는 채널인지, 어느 플랫폼인지</div></li>
    <li><div class="t">10월 말 무료 라이브</div><div class="m">10/25(일) 19:00이 확정인지, 신청 링크</div></li>
    <li><div class="t">빠진 확장 구상</div><div class="m">사람들과 얘기했지만 여기 없는 것. 이름과 한 줄, 누구와 한 이야기인지</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">근거: <a href="../roadmap/">돈 버는 로드맵</a> · <a href="../philosophy/">삼각 파이프라인</a> · <a href="../platform/">강의 플랫폼 전략</a> · <a href="../grants/">정부지원사업</a> · 8/25~10/4 노션 액션보드·플라우드 녹음·클로드 대화 기록. 확장 구상 별에는 어느 대화에서 나온 것인지 적어 두었습니다. 금액은 모두 계획값이며 실적이 아닙니다.</div>

<script>
(function(){
var D = __DATA__;
var VIEWS={
 m:{W:360,H:760,CX:180,CY:380,F:760,L:74,K:2200,PL:120,Z3:0.82,G:0.006,FC:3,FS:9,NR:1,SEP:20,J:110,
    A:{core:[180,380,0],ch:[96,180,-130],kn:[268,250,95],pr:[266,580,115],base:[92,540,-75],tool:[180,660,15],my:[180,250,40]}},
 d:{W:1180,H:710,CX:590,CY:350,F:1500,L:150,K:11500,PL:230,Z3:0.92,G:0.013,FC:6.5,FS:13.5,NR:1.5,SEP:40,J:190,
    A:{core:[590,350,0],ch:[215,170,-130],kn:[960,180,95],pr:[965,505,115],base:[205,515,-75],tool:[590,560,15],my:[590,200,40]}}
};
var VIEW='m', CFG=VIEWS.m;
var W=CFG.W, H=CFG.H, CX=CFG.CX, CY=CFG.CY, F=CFG.F;
var svg=document.getElementById('uniMap'), panel=document.getElementById('uniPanel'), tip=document.getElementById('uniTip');
var NS='http://www.w3.org/2000/svg';
var N={}, nodes=D.nodes, edges=D.edges, regs={};
D.regions.forEach(function(r){regs[r.id]=r;});
regs.core={id:'core',no:'',name:'루크',sub:'',color:'#f0cd84',desc:'다섯 구역이 전부 여기를 지나갑니다.'};
regs.my={id:'my',no:'＋',name:'내 메모',sub:'이 기기에 저장됨',color:'#ffffff',desc:'이 화면에서 직접 올린 것입니다. 지금은 이 기기에만 저장돼 있고, 깃허브에 올리면 다음 갱신 때 정식으로 들어갑니다.'};
var NOTEK='luke1b-uninotes';
function loadNotes(){ try{ return JSON.parse(localStorage.getItem(NOTEK)||'[]'); }catch(e){ return []; } }
function saveNotes(a){ try{ localStorage.setItem(NOTEK, JSON.stringify(a)); }catch(e){} }
var notes=loadNotes();
var byId={}; nodes.forEach(function(n){ byId[n.id]=n; });
notes.forEach(function(nt){
  if(nt.kind==='node'){
    if(byId[nt.id]) return;
    var nn={id:nt.id,n:nt.name,full:nt.name,st:'idea',big:0,reg:'my',c:'#ffffff',
            ax:0,ay:0,az:0,exp:0,from:'내가 '+(nt.ts||'').slice(0,10)+'에 올림',mine:1,
            d:nt.text||'(설명 없음)'};
    nodes.push(nn); byId[nn.id]=nn;
    if(nt.target && byId[nt.target]) edges.push({a:nt.id,b:nt.target,l:nt.link||'내가 이어둔 선',mine:1});
  }
});
notes.forEach(function(nt){
  if(nt.kind==='comment' && byId[nt.target]){
    var t=byId[nt.target]; if(!t.mem) t.mem=[]; t.mem.push(nt);
  }
});
var seed=20261005;
function rnd(){seed=(seed*1103515245+12345)&0x7fffffff;return seed/0x7fffffff;}
var MODE='2d', rotY=0, rotX=0, spin=0, zoom=1;
var HOME={rotY:0.55, rotX:-0.22};

var HEATR={0:1,1:1.10,2:1.34,3:1.62};
var OFFC='#ff7b6e';
function sizeNodes(){
  nodes.forEach(function(n){
    var hm=HEATR[n.heat||0];
    n.r=(n.big===2?15:(n.big===1?7.5:5.8))*CFG.NR*hm;
    n.fs=(n.big?CFG.FS+1:CFG.FS)*(n.heat>=3?1.22:(n.heat>=2?1.1:1));
    n.hw=Math.min(n.n.length*(n.fs*0.52)+4, CFG.W*0.17);
    if(n.t1){ n.t1.setAttribute('font-size',n.fs); n.t1.textContent=n.n; }
  });
}
nodes.forEach(function(n){ N[n.id]=n; n.deg=0; n.adj=[]; });
sizeNodes();
edges.forEach(function(e){
  var a=N[e.a], b=N[e.b]; if(!a||!b) return;
  a.deg++; b.deg++; a.adj.push({id:e.b,l:e.l}); b.adj.push({id:e.a,l:e.l}); e.t=rnd();
});
var poss=D.poss;
nodes.forEach(function(n){ n.pot=[]; });
poss.forEach(function(e){
  var a=N[e.a], b=N[e.b]; if(!a||!b) return;
  a.pot.push({id:e.b,l:e.l,need:e.need,w:e.w}); b.pot.push({id:e.a,l:e.l,need:e.need,w:e.w});
});
function place(){ nodes.forEach(function(n){ n.x=n.ax+(rnd()-0.5)*CFG.J; n.y=n.ay+(rnd()-0.5)*CFG.J; n.z=n.az+(rnd()-0.5)*90; n.vx=0;n.vy=0;n.vz=0; }); }
place();
function tick(k){
  var flat = (MODE==='2d');
  for(var i=0;i<nodes.length;i++){ for(var j=i+1;j<nodes.length;j++){
    var a=nodes[i], b=nodes[j], dx=b.x-a.x, dy=b.y-a.y, dz=b.z-a.z;
    var d2=dx*dx+dy*dy+dz*dz; if(d2<1) d2=1; var d=Math.sqrt(d2);
    var f=CFG.K/d2; if(f>CFG.FC) f=CFG.FC;
    var ux=dx/d, uy=dy/d, uz=dz/d;
    a.vx-=ux*f; a.vy-=uy*f; a.vz-=uz*f; b.vx+=ux*f; b.vy+=uy*f; b.vz+=uz*f;
    var min=a.r+b.r+CFG.SEP;
    if(d<min){ var p=(min-d)*0.5; a.vx-=ux*p; a.vy-=uy*p; a.vz-=uz*p; b.vx+=ux*p; b.vy+=uy*p; b.vz+=uz*p; }
    if(Math.abs(dy)<CFG.FS*1.9 && Math.abs(dz)<70){
      var needx=a.hw+b.hw+8, adx=Math.abs(dx);
      if(adx<needx){ var sg=(dx<0?-1:1), pw=(needx-adx)*0.22;
        a.vx-=sg*pw; b.vx+=sg*pw; a.vy-=(dy<0?-1:1)*0.5; b.vy+=(dy<0?-1:1)*0.5; }
    }
  }}
  edges.forEach(function(e){
    var a=N[e.a], b=N[e.b]; if(!a||!b) return;
    var dx=b.x-a.x, dy=b.y-a.y, dz=b.z-a.z, d=Math.sqrt(dx*dx+dy*dy+dz*dz)||1;
    var f=(d-CFG.L)*0.012, ux=dx/d, uy=dy/d, uz=dz/d;
    a.vx+=ux*f; a.vy+=uy*f; a.vz+=uz*f; b.vx-=ux*f; b.vy-=uy*f; b.vz-=uz*f;
  });
  poss.forEach(function(e){
    var a=N[e.a], b=N[e.b]; if(!a||!b) return;
    var dx=b.x-a.x, dy=b.y-a.y, dz=b.z-a.z, d=Math.sqrt(dx*dx+dy*dy+dz*dz)||1;
    var f=(d-CFG.PL)*0.004, ux=dx/d, uy=dy/d, uz=dz/d;
    a.vx+=ux*f; a.vy+=uy*f; a.vz+=uz*f; b.vx-=ux*f; b.vy-=uy*f; b.vz-=uz*f;
  });
  nodes.forEach(function(n){
    n.vx += (n.ax-n.x)*CFG.G; n.vy += (n.ay-n.y)*CFG.G;
    n.vz += ((flat?0:n.az)-n.z)*(flat?0.14:0.008);
    if(n.id==='luke'){ n.vx += (CX-n.x)*0.05; n.vy += (CY-n.y)*0.05; n.vz += (0-n.z)*0.05; }
    n.vx*=0.80; n.vy*=0.80; n.vz*=0.80;
    n.x+=n.vx*k; n.y+=n.vy*k; n.z+=n.vz*k;
    var mx=Math.max(n.r+10, n.hw+6);
    var xmax=(CFG.XMAX||W);
    if(n.x<mx) n.x=mx; if(n.x>xmax-mx) n.x=xmax-mx;
    var yt=Math.max(60,H*0.155), yb=H-Math.max(46,H*0.125);
    if(n.y<yt) n.y=yt; if(n.y>yb) n.y=yb;
    if(n.z<-150) n.z=-150; if(n.z>150) n.z=150;
  });
}
function settle(){ for(var s=0;s<620;s++) tick(1); }
settle();

function el(t,a){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);return e;}
var defs=el('defs',{});
var rg=el('radialGradient',{id:'uGlow'});
rg.appendChild(el('stop',{offset:'0%','stop-color':'#ffffff','stop-opacity':'.55'}));
rg.appendChild(el('stop',{offset:'100%','stop-color':'#ffffff','stop-opacity':'0'}));
defs.appendChild(rg); svg.appendChild(defs);
var gStar=el('g',{}), gPoss=el('g',{}), gEdge=el('g',{}), gPulse=el('g',{}), gNode=el('g',{});
svg.appendChild(gStar); svg.appendChild(gPoss); svg.appendChild(gEdge); svg.appendChild(gPulse); svg.appendChild(gNode);

var STARS=[];
for(var i=0;i<110;i++){
  var th=rnd()*Math.PI*2, ph=Math.acos(2*rnd()-1), R=640+rnd()*260;
  STARS.push({x:R*Math.sin(ph)*Math.cos(th), y:R*Math.sin(ph)*Math.sin(th)*0.7, z:R*Math.cos(ph),
              s:0.5+rnd()*1.1, ph:rnd()*6.28, el:el('circle',{fill:'#cfe9ff',r:'1'})});
}
STARS.forEach(function(s){ gStar.appendChild(s.el); });

edges.forEach(function(e){
  var A=N[e.a], B=N[e.b];
  e.hot = Math.max((A&&A.heat)||0,(B&&B.heat)||0);
  var col = e.mine ? '#ffffff' : (e.hot>=3?'#bfe9ff':(e.hot>=2?'#9ec6dd':'#7fa8bd'));
  var op  = e.mine ? .6 : (e.hot>=3?.78:(e.hot>=2?.56:.32));
  e.base = {c:col,o:op,w:1+0.35*e.hot};
  e.el = el('line',{'stroke':col,'stroke-width':e.base.w,'stroke-linecap':'round','opacity':op});
  gEdge.appendChild(e.el);
  e.p = el('circle',{'r':1.8+0.45*e.hot,'fill':(e.hot>=2?'#ffffff':'#dff6ef'),'opacity':(e.hot>=2?'.95':'.8')});
  gPulse.appendChild(e.p);
  if(e.hot>=3){ e.p2 = el('circle',{'r':1.8+0.45*e.hot,'fill':'#ffffff','opacity':'.75'}); gPulse.appendChild(e.p2); e.t2=rnd(); }
});
var POPA={1:.62,2:.42,3:.28};
poss.forEach(function(e){
  e.el = el('line',{'stroke':'#ffcf8a','stroke-width':'1.2','stroke-linecap':'round',
                    'stroke-dasharray':(e.w===1?'5 4':(e.w===2?'4 6':'2 7')),
                    'opacity':POPA[e.w],'class':'lu-pflow'});
  gPoss.appendChild(e.el);
});
nodes.forEach(function(n){
  var g=el('g',{'class':'uni-nd','style':'cursor:pointer'});
  var at={'r':n.r,'fill':n.c};
  if(n.st==='build'){at={'r':n.r,'fill':'#0c1a20','stroke':n.c,'stroke-width':'2'};}
  if(n.st==='idea'){at={'r':n.r,'fill':'#0c1a20','stroke':n.c,'stroke-width':'1.6','stroke-dasharray':'2 2.4'};}
  if(n.st==='off'){at={'r':n.r,'fill':'#2a1113','stroke':'#ff7b6e','stroke-width':'2','stroke-dasharray':'1.5 3'};}
  if(n.id==='luke'){at={'r':n.r,'fill':'#ffe9b8','stroke':'#e3b04b','stroke-width':'2'};}
  if(n.mine){at={'r':n.r,'fill':'#0c1a20','stroke':'#ffffff','stroke-width':'2','stroke-dasharray':'3 3'};}
  n.ring = el('circle',{'r':n.r,'fill':'none','stroke':(n.st==='off'?OFFC:n.c),'stroke-width':'1.6','opacity':'0'});
  n.ph = rnd();
  n.glow = el('circle',{'r':n.r*3.2,'fill':'url(#uGlow)','opacity':'.5'});
  n.halo = el('circle',{'r':n.r+7,'fill':n.c,'opacity':'0'});
  n.c1 = el('circle',at);
  n.t1 = el('text',{'text-anchor':'middle','font-size':n.fs,'fill':'#e8eef2','class':'lu-lab'});
  n.t1.textContent=n.n;
  if(n.heat>=3) n.t1.setAttribute('font-weight','700');
  n.hit = el('circle',{'r':Math.max(n.r+10,14),'fill':'transparent'});
  g.appendChild(n.glow); g.appendChild(n.ring); g.appendChild(n.halo); g.appendChild(n.c1); g.appendChild(n.t1); g.appendChild(n.hit);
  gNode.appendChild(g); n.g=g;
});

function proj(x,y,z){
  var dx=x-CX, dy=y-CY, dz=z;
  var cy=Math.cos(rotY), sy=Math.sin(rotY);
  var X=dx*cy+dz*sy, Z=-dx*sy+dz*cy;
  var cx2=Math.cos(rotX), sx2=Math.sin(rotX);
  var Y=dy*cx2-Z*sx2; var Z2=dy*sx2+Z*cx2;
  var d=F/(F+Z2), s=d*zoom;
  return {x:CX+X*s, y:CY+Y*s, s:s, d:d, z:Z2};
}
function projStar(st){
  var cy=Math.cos(rotY), sy=Math.sin(rotY);
  var X=st.x*cy+st.z*sy, Z=-st.x*sy+st.z*cy;
  var cx2=Math.cos(rotX), sx2=Math.sin(rotX);
  var Y=st.y*cx2-Z*sx2; var Z2=st.y*sx2+Z*cx2;
  if(Z2<-F+40) return null;
  var s=F/(F+Z2);
  return {x:CX+X*s*(W/720), y:CY+Y*s*(W/720), s:s};
}
var tms=0;
function draw(){
  tms+=0.016;
  var three = (MODE==='3d');
  STARS.forEach(function(st){
    if(!three){ st.el.setAttribute('opacity','0'); return; }
    var p=projStar(st);
    if(!p){ st.el.setAttribute('opacity','0'); return; }
    st.el.setAttribute('cx',p.x); st.el.setAttribute('cy',p.y);
    st.el.setAttribute('r',Math.max(0.3, st.s*p.s*0.9));
    st.el.setAttribute('opacity', (0.25+0.45*Math.abs(Math.sin(tms*0.7+st.ph)))*Math.min(1,p.s));
  });
  nodes.forEach(function(n){ var p=proj(n.x,n.y,n.z); n.px=p.x; n.py=p.y; n.ps=p.s; n.pd=p.d; n.pz=p.z; });
  poss.forEach(function(e){
    var a=N[e.a], b=N[e.b];
    e.el.setAttribute('x1',a.px); e.el.setAttribute('y1',a.py);
    e.el.setAttribute('x2',b.px); e.el.setAttribute('y2',b.py);
  });
  edges.forEach(function(e){
    var a=N[e.a], b=N[e.b];
    e.el.setAttribute('x1',a.px); e.el.setAttribute('y1',a.py);
    e.el.setAttribute('x2',b.px); e.el.setAttribute('y2',b.py);
    var sp = 0.003*(1+0.85*(e.hot||0));
    e.t += sp; if(e.t>1) e.t-=1;
    e.p.setAttribute('cx', a.px+(b.px-a.px)*e.t); e.p.setAttribute('cy', a.py+(b.py-a.py)*e.t);
    if(e.p2){ e.t2 += sp; if(e.t2>1) e.t2-=1;
      e.p2.setAttribute('cx', a.px+(b.px-a.px)*e.t2); e.p2.setAttribute('cy', a.py+(b.py-a.py)*e.t2); }
    if(three){ var dd=(a.pd+b.pd)/2; e.el.setAttribute('stroke-width', (0.5+1.3*(dd-0.82))*(e.hi?1.9:1)); }
    else e.el.setAttribute('stroke-width', e.hi?1.8:1);
  });
  nodes.forEach(function(n){
    var s=three?n.ps:1;
    n.glow.setAttribute('cx',n.px); n.glow.setAttribute('cy',n.py); n.glow.setAttribute('r',n.r*3.2*s);
    n.glow.setAttribute('opacity', (three?(0.12+0.55*Math.max(0,Math.min(1,(n.pd-0.84)*2.6))):0.42)*(1+0.30*(n.heat||0)));
    n.halo.setAttribute('cx',n.px); n.halo.setAttribute('cy',n.py); n.halo.setAttribute('r',(n.r+7)*s);
    if(n.heat>=2){
      var ph=((tms*0.40+n.ph)%1);
      n.ring.setAttribute('cx',n.px); n.ring.setAttribute('cy',n.py);
      n.ring.setAttribute('r', n.r*s*(1+1.15*ph));
      n.ring.setAttribute('opacity', (n.heat>=3?0.55:0.34)*(1-ph));
    }
    n.c1.setAttribute('cx',n.px); n.c1.setAttribute('cy',n.py); n.c1.setAttribute('r',n.r*s);
    n.hit.setAttribute('cx',n.px); n.hit.setAttribute('cy',n.py); n.hit.setAttribute('r',Math.max(n.r*s+10,14));
    n.t1.setAttribute('x',n.px); n.t1.setAttribute('y',n.py+n.r*s+10*s);
    n.t1.setAttribute('font-size', n.fs*Math.max(0.7,s));
    n.t1.setAttribute('opacity', three? Math.max(0, Math.min(1,(n.pd-0.92)*6)) : 1);
  });
  if(three){
    var order=nodes.slice().sort(function(a,b){return b.pz-a.pz;});
    for(var i=0;i<order.length;i++) gNode.appendChild(order[i].g);
  }
}
var reduce=false;
try{ reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches; }catch(e){}
function loop(){
  if(MODE==='3d' && !dragRot && spin) rotY += 0.0014;
  tick(MODE==='2d'?0.35:0.3); draw();
  if(!reduce) requestAnimationFrame(loop);
}
draw(); if(!reduce) requestAnimationFrame(loop);

var ST={on:['돌아감','p0'],build:['세우는 중','p1'],idea:['구상','p2'],off:['종료 예정','p0']};
var WD={1:'지금 당장',2:'이번 분기',3:'내년'};
var sel=null, filt=null, showP=true;
function apply(){
  var keep=null;
  if(sel){ keep={}; keep[sel]=1; N[sel].adj.forEach(function(a){keep[a.id]=1;}); }
  else if(filt==='exp'){ keep={}; nodes.forEach(function(n){ if(n.exp) keep[n.id]=1; }); keep['luke']=1; }
  else if(filt==='buzz'){ keep={}; nodes.forEach(function(n){ if(n.heat>=2) keep[n.id]=1; }); keep['luke']=1; }
  else if(filt){ keep={}; nodes.forEach(function(n){ if(n.reg===filt) keep[n.id]=1; }); keep['luke']=1; }
  nodes.forEach(function(n){
    var on = !keep || keep[n.id];
    n.g.style.opacity = on? '1':'.1';
    n.halo.setAttribute('opacity', (sel===n.id)?'.35':'0');
  });
  poss.forEach(function(e){
    var on = showP && (sel ? (e.a===sel||e.b===sel) : (!keep || (keep[e.a] && keep[e.b])));
    e.el.setAttribute('opacity', on? (sel?0.95:POPA[e.w]) : 0);
    e.el.setAttribute('stroke-width', (sel && on)? '2':'1.2');
  });
  edges.forEach(function(e){
    var on = sel ? (e.a===sel||e.b===sel) : (!keep || (keep[e.a] && keep[e.b]));
    e.hi = !!(sel && on);
    e.el.setAttribute('opacity', on? (sel?'.9':'.38') : '.04');
    e.el.setAttribute('stroke', (sel && on)? N[sel].c : '#7fa8bd');
    e.p.setAttribute('opacity', on? (e.hot>=2?'.95':'.8'):'0');
    if(e.p2) e.p2.setAttribute('opacity', on? '.75':'0');
    if(!on && e.hot>=2){ e.el.setAttribute('stroke','#7fa8bd'); }
  });
  nodes.forEach(function(n){ if(n.heat<2) return; var kp=!keep||keep[n.id]; if(!kp) n.ring.setAttribute('opacity','0'); });
}
function lk(n){ return '<a href="#" data-go="'+n.id+'">'+n.n+'</a>'; }
function home(){
  sel=null; filt=null; apply();
  var ex=nodes.filter(function(n){return n.exp;});
  var h='<h3>별자리 전체</h3><p class="note" style="margin-top:0">별 '+nodes.length+'개 · 지금 이어진 줄 '+edges.length+'개 · 이을 수 있는 노란 점선 '+poss.length+'개. 대화에서 나온 확장 구상은 '+ex.length+'개입니다 — <a href="#" data-f="exp">확장 구상만 보기</a></p><ul class="list">';
  D.regions.forEach(function(r){
    var ns=nodes.filter(function(n){return n.reg===r.id;});
    h+='<li><div class="t"><a href="#" data-f="'+r.id+'" style="color:'+r.color+'">'+r.no+' '+r.name+'</a></div><div class="m">'+ns.map(lk).join(' · ')+'</div></li>';
  });
  var mine=nodes.filter(function(n){return n.mine;});
  if(mine.length) h+='<li><div class="t" style="color:#fff">＋ 내 메모</div><div class="m">'+mine.map(lk).join(' · ')+'</div></li>';
  var top=nodes.slice().sort(function(a,b){return b.deg-a.deg;}).slice(0,4);
  h+='</ul><div class="note">줄이 가장 많이 몰린 곳: '+top.map(function(n){return lk(n)+' '+n.deg;}).join(' · ')+'</div>';
  var bz=buzzRank().slice(0,5);
  h+='<div class="note">최근 30일 대화에 가장 많이 나온 별: '+bz.map(function(n){return lk(n)+' '+n.bz+'건';}).join(' · ')+' — <a href="#" data-f="buzz">그것만 보기</a></div>';
  panel.innerHTML=h;
}
function buzzRank(){ return nodes.filter(function(n){return n.bz>0||n.bh>0;})
  .sort(function(a,b){ return (b.bz+b.bh/4)-(a.bz+a.bh/4); }); }
function showBuzz(){
  sel=null; filt='buzz'; apply();
  var r=buzzRank();
  var h='<h3>최근 많이 나온 별 <small style="color:var(--muted);font-weight:400">'+D.buzz.window+'</small></h3>'+
    '<p class="note" style="margin-top:0">플라우드 녹음 '+D.buzz.scanned+'건(2분 이상 업무 녹음, 사적인 것 제외)의 요약 노트에서 각 사업이 몇 번 나왔는지 센 것입니다. 많이 나온 별일수록 크고, 고리가 번지고, 거기서 나가는 줄이 밝고 빠릅니다.</p><ul class="list">';
  r.slice(0,14).forEach(function(n,i){
    h+='<li><span class="tag '+(n.heat>=3?'p0':(n.heat>=2?'p1':'p2'))+'">'+(i+1)+'위</span>'+
       '<div class="t"><a href="#" data-go="'+n.id+'" style="color:'+n.c+'">'+n.full+'</a></div>'+
       '<div class="m">녹음 '+n.bz+'건 · '+n.bh+'번 언급</div></li>';
  });
  h+='</ul><p class="note"><a href="#" data-go="home">← 별자리 전체</a></p>';
  panel.innerHTML=h;
}
function showExp(){
  sel=null; filt='exp'; apply();
  var h='<h3>확장 구상 <small style="color:var(--muted);font-weight:400">대화에서 나온 것</small></h3>'+
        '<p class="note" style="margin-top:0">사람들과 얘기하면서 나왔지만 아직 돈이 되는 줄로 서지 않은 것들입니다. 어디서 나온 이야기인지 함께 적었습니다.</p><ul class="list">';
  D.regions.forEach(function(r){
    var ns=nodes.filter(function(n){return n.reg===r.id && n.exp;});
    if(!ns.length) return;
    h+='<li><div class="t" style="color:'+r.color+'">'+r.no+' '+r.name+'</div><div class="m">';
    h+=ns.map(function(n){return '<a href="#" data-go="'+n.id+'">'+n.full+'</a> <span style="opacity:.7">— '+ST[n.st][0]+(n['from']?' · '+n['from']:'')+'</span>';}).join('<br>');
    h+='</div></li>';
  });
  h+='</ul><p class="note"><a href="#" data-go="home">← 별자리 전체</a></p>';
  panel.innerHTML=h;
}
function showReg(rid){
  var r=regs[rid]; if(!r) return home();
  sel=null; filt=rid; apply();
  var ns=nodes.filter(function(n){return n.reg===rid;});
  var h='<h3 style="color:'+r.color+'">'+r.no+' '+r.name+' <small style="color:var(--muted);font-weight:400">'+r.sub+'</small></h3>';
  h+='<p class="note" style="margin-top:0">'+r.desc+'</p><ul class="list">';
  ns.forEach(function(n){
    h+='<li><span class="tag '+ST[n.st][1]+'">'+ST[n.st][0]+'</span><div class="t"><a href="#" data-go="'+n.id+'">'+n.full+'</a></div><div class="m">'+n.d+'</div></li>';
  });
  h+='</ul><p class="note"><a href="#" data-go="home">← 별자리 전체</a></p>';
  panel.innerHTML=h;
}
function show(id){
  var n=N[id]; if(!n) return home();
  sel=id; filt=null; apply();
  var r=regs[n.reg];
  var h='<span class="tag '+ST[n.st][1]+'">'+ST[n.st][0]+'</span><span class="tag" style="color:'+r.color+';border-color:'+r.color+'">'+(r.no?r.no+' ':'')+r.name+'</span>';
  h+='<h3 style="margin-top:8px">'+n.full+'</h3><p style="margin-bottom:8px">'+n.d+'</p>';
  if(n.bz||n.bh) h+='<div class="note" style="margin-bottom:8px">최근 30일 대화 언급: 녹음 <b>'+n.bz+'건</b> · <b>'+n.bh+'번</b>'+(n.heat>=3?' — 가장 많이 나온 축':(n.heat>=2?' — 자주 나오는 축':''))+'</div>';
  if(n['from']) h+='<div class="note" style="margin-bottom:8px">어디서 나온 이야기: '+n['from']+'</div>';
  if(n.mem && n.mem.length){
    h+='<h3 style="margin-top:12px">내 메모 '+n.mem.length+'개</h3><ul class="list">';
    n.mem.forEach(function(m){ h+='<li><div class="m" style="opacity:.75">'+(m.ts||'').slice(0,10)+'</div><div class="t" style="font-weight:400">'+m.text+'</div></li>'; });
    h+='</ul>';
  }
  h+='<p class="note" style="margin-bottom:8px"><a href="#" data-add="'+n.id+'">＋ 이 별에 메모 달기</a></p>';
  if(n.href) h+='<p style="margin-bottom:8px"><a href="'+n.href+'">'+n.hl+' →</a></p>';
  h+='<h3 style="margin-top:12px">이어진 것 '+n.adj.length+'개</h3><ul class="list">';
  n.adj.forEach(function(a){
    var m=N[a.id];
    h+='<li><div class="t"><a href="#" data-go="'+a.id+'" style="color:'+m.c+'">'+m.full+'</a></div><div class="m">'+a.l+'</div></li>';
  });
  h+='</ul>';
  if(n.pot.length){
    h+='<h3 style="margin-top:12px">이어질 수 있는 것 '+n.pot.length+'개 <small style="color:var(--muted);font-weight:400">가능성</small></h3><ul class="list">';
    n.pot.slice().sort(function(a,b){return a.w-b.w;}).forEach(function(a){
      var m=N[a.id];
      h+='<li><span class="tag '+(a.w===1?'p0':(a.w===2?'p1':'p2'))+'">'+WD[a.w]+'</span><div class="t"><a href="#" data-go="'+a.id+'" style="color:'+m.c+'">'+m.full+'</a></div><div class="m">'+a.l+'</div><div class="m" style="opacity:.75">필요한 것: '+a.need+'</div></li>';
    });
    h+='</ul>';
  }
  h+='<p class="note"><a href="#" data-f="'+n.reg+'">← '+r.name+'</a> · <a href="#" data-go="home">별자리 전체</a></p>';
  panel.innerHTML=h;
}
function route(e){
  var ad=e.target.closest?e.target.closest('[data-add]'):null;
  if(ad){ e.preventDefault(); openForm('comment', ad.getAttribute('data-add')); return; }
  var a=e.target.closest?e.target.closest('[data-go],[data-f],[data-reg]'):null;
  if(!a) return; e.preventDefault();
  var g=a.getAttribute('data-go'), f=a.getAttribute('data-f')||a.getAttribute('data-reg');
  if(g==='home') home(); else if(g) show(g);
  else if(f==='exp') showExp(); else if(f==='buzz') showBuzz(); else if(f) showReg(f);
  panel.scrollIntoView({block:'nearest'});
}
panel.addEventListener('click',route);
document.getElementById('uniLeg').addEventListener('click',route);
['uniPossList','uniBuzzList'].forEach(function(id){ var q=document.getElementById(id); if(q) q.addEventListener('click',function(e){
  var a=e.target.closest?e.target.closest('[data-go]'):null; if(!a) return; e.preventDefault(); show(a.getAttribute('data-go'));
  var sk=document.querySelector('.sky'); if(sk) sk.scrollIntoView({block:'start',behavior:'smooth'}); }); });
var pl=document.getElementById('uniPossList');
if(pl) pl.addEventListener('click',function(e){
  var a=e.target.closest?e.target.closest('[data-go]'):null;
  if(!a) return; e.preventDefault(); show(a.getAttribute('data-go'));
  var sk=document.querySelector('.sky'); if(sk) sk.scrollIntoView({block:'start',behavior:'smooth'});
});
var b2=document.getElementById('uni2d'), b3=document.getElementById('uni3d');
function setMode(m){
  MODE=m; spin=(m==='3d')?1:0;
  if(m==='3d'){ rotY=HOME.rotY; rotX=HOME.rotX; zoom=CFG.Z3; } else { rotY=0; rotX=0; zoom=1; }
  b2.className = (m==='2d')?'on':''; b3.className=(m==='3d')?'on':'';
  tip.textContent = (m==='3d')?'손가락으로 끌어 돌리기 · 두 손가락으로 확대':'';
  draw();
}
b2.addEventListener('click',function(){setMode('2d');});
b3.addEventListener('click',function(){setMode('3d');});
document.getElementById('uniHome').addEventListener('click',function(){
  setMode('2d'); seed=20261005; place(); settle(); showP=true; bp.className='on'; home(); draw();
});
var bd=document.getElementById('uniDesk');
function setView(v){
  VIEW=v; CFG=VIEWS[v];
  W=CFG.W; H=CFG.H; CX=CFG.CX; CY=CFG.CY; F=CFG.F;
  svg.setAttribute('viewBox','0 0 '+W+' '+H);
  nodes.forEach(function(n){ var a=CFG.A[n.reg]||CFG.A.core; n.ax=a[0]; n.ay=a[1]; n.az=a[2]; });
  sizeNodes();
  document.body.classList.toggle('uni-wide', v==='d');
  if(v!=='f'){ bd.className=(v==='d')?'on':''; bd.textContent=(v==='d')?'모바일':'데스크탑'; }
  if(MODE==='3d') zoom=CFG.Z3;
  seed=20261005; place(); settle(); draw();
  if(v!=='f'){ try{ localStorage.setItem('luke1b-uniview', v); }catch(e){} }
}
bd.addEventListener('click',function(){ setView(VIEW==='d'?'m':'d'); });
var bp=document.getElementById('uniPoss');
bp.addEventListener('click',function(){ showP=!showP; bp.className=showP?'on':''; apply(); });
document.getElementById('uniBuzz').addEventListener('click',function(){showBuzz();panel.scrollIntoView({block:'nearest'});});
document.getElementById('uniExp').addEventListener('click',function(){showExp();panel.scrollIntoView({block:'nearest'});});
document.getElementById('uniReset').addEventListener('click',function(){
  seed=20261005; place(); settle(); draw();
});

var drag=null, dragRot=false, moved=0, lastP=null, pt=svg.createSVGPoint(), pts={};
function loc(ev){ pt.x=ev.clientX; pt.y=ev.clientY; var m=svg.getScreenCTM(); return m?pt.matrixTransform(m.inverse()):{x:0,y:0}; }
function hitNode(p){
  var best=null, bd=1e9;
  nodes.forEach(function(n){ var rr=Math.max((n.r*(MODE==='3d'?n.ps:1))+10,14);
    var d=(n.px-p.x)*(n.px-p.x)+(n.py-p.y)*(n.py-p.y); if(d<rr*rr && d<bd){bd=d;best=n;} });
  return best;
}
svg.addEventListener('pointerdown',function(ev){
  pts[ev.pointerId]={x:ev.clientX,y:ev.clientY};
  var p=loc(ev), n=hitNode(p); moved=0; lastP={x:ev.clientX,y:ev.clientY};
  if(n && MODE==='2d'){ drag=n; n.drag=1; }
  else { dragRot=true; }
  try{svg.setPointerCapture(ev.pointerId);}catch(e){}
  ev.preventDefault();
});
svg.addEventListener('pointermove',function(ev){
  if(pts[ev.pointerId]) pts[ev.pointerId]={x:ev.clientX,y:ev.clientY};
  var ids=Object.keys(pts);
  if(MODE==='3d' && ids.length>=2){
    var a=pts[ids[0]], b=pts[ids[1]];
    var d=Math.hypot(a.x-b.x,a.y-b.y);
    if(svg._pd) zoom = Math.max(0.5, Math.min(2.2, zoom*(d/svg._pd)));
    svg._pd=d; moved+=20; return;
  }
  if(drag){ var p=loc(ev); moved+=Math.abs(p.x-drag.x)+Math.abs(p.y-drag.y); drag.x=p.x; drag.y=p.y; draw(); ev.preventDefault(); return; }
  if(dragRot && lastP){
    var dx=ev.clientX-lastP.x, dy=ev.clientY-lastP.y;
    moved+=Math.abs(dx)+Math.abs(dy);
    if(MODE==='3d'){ rotY += dx*0.008; rotX = Math.max(-1.1, Math.min(1.1, rotX + dy*0.006)); draw(); }
    lastP={x:ev.clientX,y:ev.clientY};
    ev.preventDefault();
  }
});
function endPtr(ev){
  delete pts[ev.pointerId]; if(Object.keys(pts).length<2) svg._pd=0;
  if(drag){ var n=drag; n.drag=0; drag=null; if(moved<6) show(n.id); }
  else if(dragRot){ dragRot=false; if(moved<6){ var p=loc(ev), n2=hitNode(p); if(n2) show(n2.id); } }
  lastP=null;
  try{svg.releasePointerCapture(ev.pointerId);}catch(e){}
}
svg.addEventListener('pointerup',endPtr);
svg.addEventListener('pointercancel',endPtr);
svg.addEventListener('wheel',function(ev){
  if(MODE!=='3d') return; ev.preventDefault();
  zoom = Math.max(0.5, Math.min(2.2, zoom*(ev.deltaY>0?0.94:1.06))); draw();
},{passive:false});

// ---------------- 전체 화면 ----------------
var stage=document.getElementById('uniStage'), bf=document.getElementById('uniFull'), prevView='m';
function fullCfg(w,h){
  var n=nodes.length, xm=(w>900? w-398 : w);
  var L=Math.max(86, Math.sqrt(xm*h/n)*0.90);
  return {W:w,H:h,XMAX:xm,CX:xm/2,CY:h/2,F:Math.max(w,h)*1.25,L:L,K:L*L*0.5,PL:L*1.55,Z3:0.9,
    G:0.013,FC:6.5,FS:Math.max(10,Math.min(16,L*0.095)),NR:Math.max(1,Math.min(1.9,L/100)),
    SEP:L*0.27,J:L*1.25,
    A:{core:[xm*0.50,h*0.50,0],ch:[xm*0.19,h*0.24,-130],kn:[xm*0.81,h*0.25,95],
       pr:[xm*0.82,h*0.74,115],base:[xm*0.18,h*0.75,-75],tool:[xm*0.50,h*0.86,15],
       my:[xm*0.50,h*0.30,40]}};
}
function sizeFull(){
  var r=stage.getBoundingClientRect();
  VIEWS.f=fullCfg(Math.max(320,Math.round(r.width)), Math.max(360,Math.round(r.height)));
  setView('f');
}
function enterFull(){
  if(VIEW!=='f') prevView=VIEW;
  stage.classList.add('full'); document.body.classList.add('uni-full');
  bf.className='on'; bf.textContent='화면 닫기';
  try{ if(stage.requestFullscreen) stage.requestFullscreen(); }catch(e){}
  try{ localStorage.setItem('luke1b-unifull','1'); }catch(e){}
  setTimeout(sizeFull, 60);
}
function exitFull(){
  stage.classList.remove('full'); document.body.classList.remove('uni-full');
  bf.className=''; bf.textContent='전체 화면';
  try{ if(document.fullscreenElement && document.exitFullscreen) document.exitFullscreen(); }catch(e){}
  try{ localStorage.removeItem('luke1b-unifull'); }catch(e){}
  setView(prevView==='f'?'m':prevView);
}
bf.addEventListener('click',function(){ if(stage.classList.contains('full')) exitFull(); else enterFull(); });
document.addEventListener('fullscreenchange',function(){
  if(!document.fullscreenElement && stage.classList.contains('full')) exitFull();
});
document.addEventListener('keydown',function(ev){
  if(ev.key==='Escape'){ if(form.classList.contains('on')) closeForm(); else if(stage.classList.contains('full')) exitFull(); }
});
var rsT=null;
window.addEventListener('resize',function(){
  if(!stage.classList.contains('full')) return;
  clearTimeout(rsT); rsT=setTimeout(sizeFull,180);
});

// ---------------- 메모 · 새 별 ----------------
var form=document.getElementById('uniForm'), ufKind=document.getElementById('ufKind'),
    ufName=document.getElementById('ufName'), ufTarget=document.getElementById('ufTarget'),
    ufLink=document.getElementById('ufLink'), ufText=document.getElementById('ufText'),
    ufNodeBox=document.getElementById('ufNodeBox'), ufLinkBox=document.getElementById('ufLinkBox'),
    ufList=document.getElementById('ufList');
function fillTargets(){
  var h='<option value="">(선택 안 함)</option>';
  D.regions.forEach(function(r){
    h+='<optgroup label="'+r.no+' '+r.name+'">';
    nodes.filter(function(n){return n.reg===r.id;}).forEach(function(n){ h+='<option value="'+n.id+'">'+n.full+'</option>'; });
    h+='</optgroup>';
  });
  h+='<optgroup label="루크"><option value="luke">루크 (ONE CREW)</option></optgroup>';
  var mine=nodes.filter(function(n){return n.mine;});
  if(mine.length){ h+='<optgroup label="＋ 내 메모">'; mine.forEach(function(n){ h+='<option value="'+n.id+'">'+n.full+'</option>'; }); h+='</optgroup>'; }
  ufTarget.innerHTML=h;
}
function syncKind(){
  var k=ufKind.value;
  ufNodeBox.style.display = (k==='node')?'':'none';
  ufLinkBox.style.display = (k==='node')?'':'none';
  document.getElementById('ufTitle').textContent = (k==='node')?'새 별 추가':'코멘트 달기';
}
ufKind.addEventListener('change',syncKind);
function renderNoteList(){
  if(!notes.length){ ufList.innerHTML='<p class="note" style="margin-top:14px">아직 올린 것이 없습니다.</p>'; return; }
  var h='<h3 style="margin-top:18px">올려둔 것 '+notes.length+'개</h3><ul class="list">';
  notes.slice().reverse().forEach(function(nt){
    var who = nt.kind==='node' ? ('새 별 · '+nt.name) : ('코멘트 · '+(nt.targetName||''));
    h+='<li><div class="t" style="font-size:14px">'+who+'</div><div class="m">'+(nt.text||'')+'</div>'+
       '<div class="m"><a href="'+ghUrl(nt)+'" target="_blank" rel="noopener">깃허브에 올리기</a> · <a href="#" data-del="'+nt.key+'">지우기</a></div></li>';
  });
  ufList.innerHTML=h+'</ul>';
}
ufList.addEventListener('click',function(e){
  var a=e.target.closest?e.target.closest('[data-del]'):null;
  if(!a) return; e.preventDefault();
  var k=a.getAttribute('data-del');
  notes=notes.filter(function(x){return x.key!==k;}); saveNotes(notes);
  location.reload();
});
function openForm(kind,target){
  fillTargets(); ufKind.value=kind||'node'; syncKind();
  ufName.value=''; ufLink.value=''; ufText.value='';
  ufTarget.value = target || (sel||'');
  renderNoteList();
  form.classList.add('on'); setTimeout(function(){ (kind==='comment'?ufText:ufName).focus(); },30);
}
function closeForm(){ form.classList.remove('on'); }
document.getElementById('uniAdd').addEventListener('click',function(){ openForm('node', sel||''); });
document.getElementById('ufClose').addEventListener('click',closeForm);
form.addEventListener('click',function(e){ if(e.target===form) closeForm(); });
function nameOf(id){ var n=N[id]||byId[id]; return n?n.full:''; }
function collect(){
  var k=ufKind.value, t=ufTarget.value, txt=(ufText.value||'').trim();
  var nm=(ufName.value||'').trim();
  if(k==='node' && !nm){ alert('이름을 적어주세요.'); return null; }
  if(k==='comment' && !t){ alert('어느 별에 다는 코멘트인지 골라주세요.'); return null; }
  if(!txt){ alert('내용을 적어주세요.'); return null; }
  var ts=new Date().toISOString();
  return {key:'k'+Date.now(), kind:k, id:'my-'+Date.now(), name:nm, target:t,
          targetName:nameOf(t), link:(ufLink.value||'').trim(), text:txt, ts:ts};
}
function ghUrl(nt){
  var title, body;
  if(nt.kind==='node'){
    title='[유니버스] 새 별: '+nt.name;
    body='종류: 새 별 (사업·채널·상품·도구)\\n이름: '+nt.name+'\\n설명: '+nt.text+
         '\\n이을 곳: '+(nt.targetName||'(없음)')+'\\n관계: '+(nt.link||'(없음)')+'\\n적은 때: '+nt.ts+
         '\\n\\n사업 유니버스 페이지에서 보냄 — 다음 갱신 때 지도에 반영해 주세요.';
  }else{
    title='[유니버스] 코멘트: '+(nt.targetName||'');
    body='종류: 코멘트\\n대상 별: '+(nt.targetName||'')+'\\n내용: '+nt.text+'\\n적은 때: '+nt.ts+
         '\\n\\n사업 유니버스 페이지에서 보냄 — 다음 갱신 때 지도에 반영해 주세요.';
  }
  return 'https://github.com/Yoo-Mideum/luke-1b/issues/new?labels=universe&title='+
         encodeURIComponent(title)+'&body='+encodeURIComponent(body);
}
function asText(nt){
  if(nt.kind==='node') return '유니버스에 새 별 추가\\n이름: '+nt.name+'\\n설명: '+nt.text+'\\n이을 곳: '+(nt.targetName||'(없음)')+'\\n관계: '+(nt.link||'(없음)');
  return '유니버스 코멘트\\n대상 별: '+(nt.targetName||'')+'\\n내용: '+nt.text;
}
document.getElementById('ufSave').addEventListener('click',function(){
  var nt=collect(); if(!nt) return;
  notes.push(nt); saveNotes(notes);
  try{ if(stage.classList.contains('full')) localStorage.setItem('luke1b-unifull','1'); }catch(e){}
  location.reload();
});
document.getElementById('ufGh').addEventListener('click',function(){
  var nt=collect(); if(!nt) return;
  notes.push(nt); saveNotes(notes);
  window.open(ghUrl(nt),'_blank','noopener');
  renderNoteList();
});
document.getElementById('ufCopy').addEventListener('click',function(){
  var nt=collect(); if(!nt) return;
  var t=asText(nt);
  try{ navigator.clipboard.writeText(t); alert('복사했습니다. 클로드 대화에 붙여넣으면 지도에 넣어 드립니다.'); }
  catch(e){ prompt('복사해서 클로드에 붙여넣으세요', t); }
});

home();
(function(){
  var v=null;
  try{ v=localStorage.getItem('luke1b-uniview'); }catch(e){}
  if(!v) v = (window.innerWidth>=1040) ? 'd' : 'm';
  if(v==='d') setView('d'); else { bd.textContent='데스크탑'; }
  var wasFull=null; try{ wasFull=localStorage.getItem('luke1b-unifull'); }catch(e){}
  if(wasFull==='1'){ prevView=(v==='d'?'d':'m'); stage.classList.add('full'); document.body.classList.add('uni-full');
    bf.className='on'; bf.textContent='화면 닫기'; setTimeout(sizeFull,60); }
})();
})();
</script>
"""
    NAME = {}
    for R in UNI_REGIONS:
        for Nn in R["nodes"]:
            NAME[Nn["id"]] = (Nn["full"], R["color"])
    NAME["luke"] = ("루크 (ONE CREW)", "#f0cd84")
    WLBL = {1:("지금 당장","p0"), 2:("이번 분기","p1"), 3:("내년","p2")}
    cards = []
    for w, cls in [(1,"accent"), (2,"gold"), (3,"")]:
        rows = [x for x in UNI_POSS if x[4]==w]
        if not rows: continue
        cards.append('<h3 style="margin:16px 0 8px">%s <small style="color:var(--muted);font-weight:400">%d개</small></h3>' % (WLBL[w][0], len(rows)))
        cards.append('<div class="card %s"><ul class="list">' % cls)
        for a,b,l,nd,_w in rows:
            an,ac = NAME[a]; bn,bc = NAME[b]
            cards.append('<li><div class="t"><a href="#" data-go="%s" style="color:%s">%s</a> <span style="color:var(--muted)">↔</span> <a href="#" data-go="%s" style="color:%s">%s</a></div><div class="m">%s</div><div class="m" style="opacity:.75">필요한 것: %s</div></li>' % (a,ac,an,b,bc,bn,l,nd))
        cards.append('</ul></div>')
    NM = {}
    for R in UNI_REGIONS:
        for Nn in R["nodes"]:
            NM[Nn["id"]] = (Nn["full"], R["color"])
    rank = sorted([i for i in UNI_BUZZ if UNI_BUZZ[i][0] or UNI_BUZZ[i][1]], key=lambda i:-buzz_score(i))
    rows = []
    tier = {3:("가장 많이 나온 축","accent"),2:("자주 나오는 축","gold"),1:("가끔 나오는 축","")}
    for t in (3,2,1):
        ids = [i for i in rank if buzz_heat(i)==t and i in NM]
        if not ids: continue
        rows.append('<h3 style="margin:16px 0 8px">%s <small style="color:var(--muted);font-weight:400">%d개</small></h3><div class="card %s"><ul class="list">' % (tier[t][0], len(ids), tier[t][1]))
        for i in ids:
            r,hh = UNI_BUZZ[i]; nm,cl = NM[i]
            rows.append('<li><div class="t"><a href="#" data-go="%s" style="color:%s">%s</a></div><div class="m">녹음 %d건 · %d번 언급</div></li>' % (i, cl, nm, r, hh))
        rows.append('</ul></div>')
    zero = [NM[i][0] for i in UNI_BUZZ if not (UNI_BUZZ[i][0] or UNI_BUZZ[i][1]) and i in NM]
    rows.append('<div class="card"><div class="t">최근 30일 녹음에 한 번도 안 나온 것 %d개</div><div class="m">%s</div>'
                '<div class="note">말이 안 나온다고 중요하지 않은 것은 아닙니다 — 혼자 만들고 있어서 대화에 안 올라오는 것(도구 쪽)과, 정말 멈춰 있는 것을 구분해 보세요.</div></div>' % (len(zero), " · ".join(zero)))
    rows.append('<div class="src">세는 법: 녹음 요약 노트에서 각 사업의 이름과 별칭이 나온 횟수. 제목에만 나오고 본문에 없으면 그대로 집계했고(원크루 13건이 그런 경우), \'법인\'처럼 다른 뜻으로 쓰인 말은 빼고, \'당근\'은 거래처 상품 판매 맥락과 수강생 재고 재판매 맥락을 나눠서 뒤쪽만 셌습니다. 사적인 녹음 18건과 2분 미만 23건은 제외했습니다. 사람이 말한 횟수이지 매출이나 중요도가 아닙니다.</div>')
    body = body.replace("__BUZZ__", "".join(rows)).replace("__BZWIN__", BUZZ_WINDOW).replace("__BZN__", str(BUZZ_SCANNED))
    body2 = body.replace("__POSS__", '<div id="uniPossList" class="uniPossGrid">' + "".join(cards) + '</div>')
    return body2.replace("__DATA__", json.dumps(data, ensure_ascii=False))

# ---------------------------------------------------------------- 할 일 설명서
GUIDES = [
 {"slug":"report-protocol","title":"보고 프로토콜 — 다른 채팅·코드가 상황판에 보고하는 법","p":"P1","due":"상시","why":"흩어진 채팅의 결과를 한 곳(상황판)에서 보려면 모든 채팅이 같은 형식으로 남겨야 한다. 클로드 채팅의 GitHub 커넥터는 읽기 전용이라 깃허브에 직접 못 쓴다 → 노션 액션보드에 남기고, 매일 06:40 갱신이 상황판으로 옮긴다.",
  "prep":["각 채팅·세션에 아래 '공통 지시문' 붙여넣기 (프로젝트 지침에 넣어두면 매번 안 붙여도 됨)","클로드 코드 세션은 선택적으로 add_repo(Yoo-Mideum/luke-1b, push)로 직접 push 가능 — 그러면 즉시 반영"],
  "steps":[
   ("언제","루크가 준 명령 하나가 최종 완료됐을 때, 또는 루크 결정이 필요해 막혔을 때. 중간 진행은 평소처럼 노션만."),
   ("무엇을","노션 액션보드에 항목 1개: 할 일 = \"[보고] <프로젝트> — <제목>\" · 상태 = 완료/진행 중/시작 전(막힘)/보류 · 프로젝트 = 같은 프로젝트는 같은 이름 · 기대 결과 = 한 줄 요약 · 메모 = \"다음: … | 결과물: <URL> | 채팅: <URL 또는 빈칸> | 출처: claude 또는 claude-code | 상세: …\" · 채팅 = \"상황판 보고 (날짜)\" · 막힘이면 메모 맨 앞에 \"[막힘] 루크 결정 필요: …\""),
   ("상황판 반영","매일 06:40 갱신이 [보고] 항목을 reports/index.json으로 옮기고(노션 페이지 id로 중복 방지) 상황판에 표시. 막힘은 허브 최우선 맨 위로 승격."),
   ("클로드 코드 세션 (선택)","즉시 반영이 필요하면 add_repo로 luke-1b 추가 → clone → reports/index.json 맨 앞에 객체 추가 → push. 노션 [보고]도 같이 남기면 중복은 갱신 때 id로 걸러짐."),
   ("채팅 답변은","세 줄: ①완료/막힘 한 줄 ②결과물 링크 ③\"노션 반영: n건 (보고 포함)\". 긴 설명은 메모 '상세'에."),
   ("링크 규칙","클로드 코드 원격 세션은 세션 URL(claude.ai/code/session_…)을 채팅 칸에. 클로드 채팅은 자기 URL을 모를 수 있음 → 루크가 주소를 주면 넣고, 아니면 빈칸. 로컬 터미널 세션은 프로젝트 폴더 경로."),
  ],
  "done":"노션에 [보고] 항목이 있고, 다음 날 06:40 이후 상황판(status/)에 카드가 보임.",
  "src":["노션 액션보드 2836c774… · 이 저장소 reports/index.json · status/index.html"]},
 {"slug":"developer-accounts","title":"개발자 계정 3종 등록","p":"P0","due":"10/2","why":"툴박스·영상공장·블로그타이퍼를 아이폰·갤럭시·맥·윈도우로 배포하려면 스토어 계정이 먼저다. Apple은 심사에 며칠 걸리므로 가장 먼저 시작.",
  "prep":["힐링디어스(주) 사업자등록증 · 대표자 신분증 · 법인카드 또는 개인 신용카드","회사 이메일(개인 지메일 X) · 2단계 인증 가능한 폰","법인으로 등록하려면 D-U-N-S 번호 (Apple 필수) — 없으면 개인 명의로 먼저 시작해도 됨"],
  "steps":[
   ("Apple Developer Program — 연 $99","https://developer.apple.com/programs/enroll/ 에서 Apple ID로 로그인 → 개인(Individual) 또는 조직(Organization) 선택. 조직은 D-U-N-S 번호 필수(정부기관 제외). 결제 후 승인 대기. 아이폰 앱과 맥 앱 공증(notarization) 둘 다 이 계정 하나로 됨."),
   ("Google Play Console — $25 1회","https://play.google.com/console 에서 Google 계정으로 가입 → 본인 법적 이름의 국가 발급 신분증 + 신용카드로 신원 확인 → $25 결제. 신규 개인 계정은 앱 게시 전 테스트 요구사항이 있음(테스터 수·기간은 Play 고객센터에서 확인 필요)."),
   ("Microsoft Store — 무료","https://storedeveloper.microsoft.com 에서 '무료로 시작' → 개별 개발자 또는 회사 선택 → 정부 발급 신분증 + 셀카로 신원 확인 → 파트너 센터 대시보드. 개별→회사 전환은 안 되니 회사로 낼 거면 처음부터 회사 계정."),
   ("윈도우 설치파일 '바이러스' 경고 대책","스토어 밖 exe 배포(셀수다 자동등록 등)에서 나는 SmartScreen 경고는 코드 서명 인증서가 별도로 필요. 비용·발급처는 확인 필요 — 이번 주는 계정 3종만 끝내고 이건 다음 항목으로."),
   ("등록 정보 한 곳에 기록","계정 이메일·결제일·갱신일(Apple 1년)·팀 ID를 노션 액션보드 메모 또는 비밀번호 관리자에. 갱신 놓치면 앱이 스토어에서 내려감."),
  ],
  "done":"세 계정 모두 대시보드 로그인이 되고, Apple은 '승인 대기' 이상 상태.",
  "src":["Apple: developer.apple.com/programs/enroll — $99/년, 조직은 D-U-N-S 필수","Google: support.google.com/googleplay/android-developer/answer/6112435 — $25 1회, 신분증+신용카드","Microsoft: learn.microsoft.com … partner-center-developer-account — 등록 무료, 신분증+셀카"]},
 {"slug":"platform-pd-meeting","title":"초이스토리 PD 화상 미팅 (모객 축 제안)","p":"P0","due":"10/5","why":"3자 구도의 첫 단추. PD가 모객을 맡아주면 10/8 본부장 미팅에서 완성형을 제시할 수 있다.",
  "prep":["<a href='../../platform/'>강의 플랫폼 전략</a> 페이지 한 번 읽기","메이브님과 배분 기준선(1:1:1, 광고비 선차감) 합의","우리 쪽 숫자: 추석 특강 100명 신청, 뷰셀 유튜브, 원크루 사례 2~3개"],
  "steps":[
   ("미팅 잡기","PD에게 카톡: '강의 플랫폼 3자 협업 건으로 30분 화상 가능하실까요' + 날짜 2개 제시. 메이브님 동석."),
   ("10분: 우리 그림","인베이더 없이 가는 이유(수취율 20% → 직접 하면 배분 1/3), 3축 구도 그림 보여주기(전략 페이지 도식 화면 공유)."),
   ("10분: PD 역할 제안","'모객·유입을 맡아주시면 좋겠다' — 보유 채널·인력 풀로 특강 신청자 모집. 책임 지표는 신청자 수와 신청당 비용."),
   ("5분: 커뮤니티 전담의 필요성","트래픽은 락인 없이는 새는 물. 그래서 커뮤니티 전담 축을 따로 두고 배분에 포함한다는 점을 먼저 설명(본부장 이름은 PD 반응 본 뒤)."),
   ("5분: 다음 단계","긍정이면 '10/8 이후 3자 미팅' 제안. 유보면 '무엇이 걸리는지' 하나만 묻고 마무리. 통화는 플라우드 녹음."),
  ],
  "done":"PD의 참여 의사(예/유보/아니오)와 걸리는 조건 1~2개가 노션 메모에 적혀 있음.",
  "src":["9/29 메이븐 회의 녹음 — PD 먼저 접촉 후 본부장 순서 결정"]},
 {"slug":"platform-director-meeting","title":"10/8 종혁 본부장 미팅 (락인 축 제안)","p":"P0","due":"10/8","why":"락인·커뮤니티 축을 맡길 사람. 챌린지 영상·네이버 카페·광고 운영을 같이 설계할 파트너.",
  "prep":["PD 미팅 결과","1:1:1 배분안 + 광고비 선차감 원칙 문서 1장","인베이더 실패 분석 3줄(큰돈 광고·폐쇄적 채널·상담 인력 부재)"],
  "steps":[
   ("역할 제안","챌린지 형식 영상 운영 + 네이버 카페 운영으로 수강생 락인 + 광고 운영을 루크와 같이. 책임 지표: 카페 활동률·재등록률·환불률."),
   ("배분 제안","커뮤니티 전담 포함 1:1:1. 본부장이 사람을 붙이면 그 비용은 락인 축 몫에서."),
   ("소유권 원칙","카페·채널·수강생 DB는 회사 명의. 콘텐츠 2차 활용권 명시. 기간 2~3년."),
   ("광고 운영 원칙 합의","광고 상한(1기 1,000만), 주간 숫자 리뷰, 신청당 비용 기준선 — '작은 수의 싸움'을 같이 하자는 프레임."),
   ("마무리","10월 중 3자 문서 1장 작성 일정 잡기. 녹음."),
  ],
  "done":"본부장의 참여 의사 + 배분·소유권에 대한 반응이 기록되고, 3자 문서 작성 날짜가 잡힘.",
  "src":["9/29 메이븐 회의 녹음 — 10/8 미팅 예정, 1:1:1","9/30 루크 구두 — 본부장 = 챌린지 영상·카페·광고"]},
 {"slug":"3pl-resale","title":"3PL 수강생 재고 당근·외부 판매 첫 등록","p":"P0","due":"10/1","why":"창고에 잠든 수강생 재고를 회사가 팔아 수수료(15~20%)를 만들고, 내년 자체 강의의 증거 자료로 쓴다.",
  "prep":["3PL 재고 시트 최신본","통신판매업 신고된 사업자(회사 명의) — 개인 계정 판매 금지","루나(사진 촬영) 시간 확보"],
  "steps":[
   ("동의서 1장","수강생에게 받을 것: 위탁 위임 · 수수료율(15~20%) · 정산 주기 · 희망가 · 미판매 시 처리. 카톡으로 배포, 동의한 사람만 진행."),
   ("시트에 열 3개 추가","'위탁 여부 / 희망가 / 사진'. 동의 재고부터 루나가 촬영해 링크 넣기."),
   ("당근 비즈프로필 개설","사업자 명의로. 프로필에 '수강생 재고 위탁 판매' 명시."),
   ("첫 30개 등록","동의 재고 중 회전 빠를 것 30개. 제목·가격은 시트 기준, 광고 10만 원 테스트."),
   ("정산 규칙","판매 즉시 시트에 기록, 월 1회 수강생 정산. 회사 수수료는 별도 계좌."),
  ],
  "done":"당근에 30개 이상 올라가 있고, 동의서·시트·정산 규칙이 한 폴더에 있음.",
  "src":["노션 액션보드 '3PL 수강생 재고 당근·외부 판매' (9/17)"]},
 {"slug":"dino-12weeks","title":"디노(미니쌤) 12주 빌드업 합의 → 10/5 시작","p":"P0","due":"10/4","why":"디노의 독립 수익(3개월 월 300만)이 서야 사무실 구조가 안정된다. PDF는 이미 완성됨.",
  "prep":["『미니쌤, 12주의 지도』 PDF","상품별 배분 비율 초안","1주차 콘셉트 3안"],
  "steps":[
   ("PDF 전달 + 30분 통화","목표 숫자(1달 90 / 2달 200 / 3달 350만)와 주차별 일정표를 같이 보며 '할 수 있겠나' 확인."),
   ("배분 비율 확정","파일럿 2.9만 / 키트 2.9만 / 원데이 4.9만 / 실무반 39만 / 대행 15만 — 각 상품의 디노:회사 비율을 숫자로."),
   ("1주차 콘셉트 선택","3안 중 루크가 고르고 디노가 동의. 첫 MVP(전자책 또는 상품 페이지) 2~3일 안에."),
   ("매일 8시간 일정표 붙이기","시간 기록 시트 공유. 주 1회 15분 점검 일정 고정."),
   ("10/5 시작 알림","디노 인스타 '공부 1일차' 첫 게시 확인."),
  ],
  "done":"디노가 12주 일정표에 동의했고, 1주차 콘셉트와 배분 비율이 노션에 적혀 있음.",
  "src":["노션 '디노(미니쌤) 인스타+AI 셀러 실무 교육 12주 빌드업안' (9/28)","9/28 디노 멘토링 녹음"]},
 {"slug":"onecrew-inquiry","title":"원크루·툴박스 문의 대응","p":"P0","due":"즉시","why":"문의 하나가 3,300만 원. 답이 늦거나 흔들리면 식는다.",
  "prep":["가격표: 원크루 정가 3,900만 / 수강생 출신 3,300만 · 일십백천 990만(할인가 언급 X) · 툴박스는 사전 신청","<a href='../../philosophy/'>삼각 파이프라인</a> 페이지 링크"],
  "steps":[
   ("1차 답변(당일)","정가만 안내 + '30분 통화로 상황 듣고 맞는지 같이 보자' 제안. 할부는 '네이버페이 신한카드 최대 60개월 세팅 가능'으로만(보장 X)."),
   ("통화 전","상대 스토어·매출 단계 1분 확인. 삼각형 중 몇 번째 줄까지 있는지 그림에 대입."),
   ("통화(30분)","현재 줄 → 다음 줄 → 원크루가 세워줄 것 순서. 마지막에 '결정은 며칠 뒤에' — 압박 X, 정리해주는 선배 톤."),
   ("후속","통화 요약 + 관련 사례 1개 카톡. 노션에 상태 기록."),
  ],
  "done":"문의자마다 '1차 답변 → 통화 → 후속' 3단계가 노션에 남아 있음.",
  "src":["노션 '오픈채팅 문의자 가격 안내' (9/26)","9/26 오픈채팅 문의 답변 다듬기 대화"]},
 {"slug":"free-live","title":"10월 말 무료 라이브 확정","p":"P0","due":"10/25(일) 확정 · 시간·링크 확인 필요","why":"록터뷰 2회차 영상에 신청 링크가 들어가야 신규 리스트가 생긴다. 날짜가 없으면 영상 설명란도 못 쓴다.",
  "prep":["10월 마지막 주 저녁 중 비는 날 2개","네이버 폼 또는 기존 신청 폼 템플릿(추석 특강 때 naver.me 링크 방식)"],
  "steps":[
   ("날짜·시간 확정","10월 마지막 주 평일 저녁 1회(예비 1회). 캘린더에 박기."),
   ("신청 폼 만들기","추석 특강 폼 복제 → 제목·날짜만 교체. 연락처 필수."),
   ("링크 배치","록터뷰 영상 설명란·고정댓글, 카톡방, 카페 공지, 인스타 프로필."),
   ("흐름 유지","라이브 당일 무료 → 7일 다시보기 → 이후 유튜브 멤버십 전용."),
  ],
  "done":"날짜·폼 링크가 노션에 있고 록터뷰 영상 설명란에 들어감.",
  "src":["노션 '10월 말 무료 라이브 날짜·시간·신청 링크 확정' (9/28)","플라우드 10/2 인터뷰 녹음 2건 — 10월 25일 저녁 7시 무료 라이브 특강, 참석자에게 자동 등록 프로그램 7일 이용권·소싱처 전자책 (확정 여부 확인 필요)"]},
 {"slug":"logistics-stabilize","title":"물류 안정화 — 책임자 단일화·이슈 보드·임시 규칙","p":"P0","due":"9/30~10/4","why":"입고 미처리 상태에서 운송장이 나가는 오류는 CS 폭탄. 책임자가 둘이면 아무도 안 고친다.",
  "prep":["9/28 주간 회의 노트","잔디 개인 채널"],
  "steps":[
   ("9/30 책임자 지정","업데이트/운영 책임자를 뿌요 또는 대표 한 명으로. 역할·권한 한 줄로 공지."),
   ("9/30 이슈 보드","현안 목록을 체크오프 보드로(잔디 스레드 1개 = 이슈 1개, 상태 태그)."),
   ("10/1 삭제/무효화 임시 규칙","요청 템플릿 → 승인 → 롤백 로그. 핸드오버 체크리스트도 같은 날."),
   ("10/2 프로세스 맵","전산-물류 전체 흐름 한 장 + 병목 표시(뿌요)."),
   ("10/4 운영 가이드 + 피크 운영안","월·화 택배 우선·검수 후순위, 금요일 사전 공지."),
   ("매일 30분","업무 시작 전 이슈 리뷰 + 대표 PC 로그 확인."),
  ],
  "done":"책임자 1명, 이슈 보드 가동, 임시 규칙 문서, 프로세스 맵, 운영 가이드 — 5개가 잔디에 있음.",
  "src":["9/28 주간 회의 녹음(업무 프로세스 효율화·물류 안정화)"]},
 {"slug":"kititi-trademark","title":"키티티바이지영 상표권 출원","p":"P0","due":"10/1","why":"등록까지 1년 이상. 2월 샵 오픈 역산하면 지금이 마지노선.",
  "prep":["공동인증서","로고 파일 — 문자만 vs 도형 포함 결정"],
  "steps":[
   ("KIPRIS 선행검색","kipris.or.kr 에서 '키티티' '키티티바이지영' 동일·유사 상표 확인."),
   ("상품류 확정","미용업·메이크업 서비스(44류)와 교육(41류) 등 — 정확한 류는 특허로 안내 확인 필요."),
   ("출원인코드 발급 → 출원서 제출","patent.go.kr(특허로). 원장 명의인지 회사 명의인지 먼저 결정."),
   ("접수번호 기록","노션 메모에. 심사 통지 오면 대응."),
  ],
  "done":"특허로 접수번호가 노션에 있음.",
  "src":["노션 '키티티바이지영 상표권 출원' (9/29)"]},
 {"slug":"lawsuit-support","title":"수강생 화장품법 소송 초동 대응 지원","p":"P0","due":"10/6","why":"답변서 기한(송달일+30일)을 넘기면 불리. 대응 전자책은 이미 만들어 둠.",
  "prep":["소장 대응 전자책 PDF(20쪽)","송달일·총 판매 수량 — 수강생에게 확인"],
  "steps":[
   ("송달일·판매 수량 받기","이 둘이 와야 답변서 빈칸이 채워짐."),
   ("판매 중단 확인","해당 상품 전 채널 판매 중지 캡처."),
   ("변호사 연결","전자책의 예시 답변서·합의 제안서를 들고 변호사 검토 1회."),
   ("전자소송 가입·답변서 제출","ecfs.scourt.go.kr, 조정 희망 기재. 원고 대리인에 합의 제안서 병행."),
  ],
  "done":"답변서가 기한 내 제출되고 합의 제안서가 발송됨.",
  "src":["노션 '수강생 화장품법 소송 초동 대응 지원' (9/29)"]},
 {"slug":"toolbox-presignup","title":"툴박스 사전 신청 안내 문구","p":"P0","due":"이번 주","why":"결제 심사 전이라 돈은 못 받지만 '기다리는 사람'은 지금 모을 수 있다.",
  "prep":["툴박스 사이트 가입 페이지(luke-toolbox.vercel.app)","창립멤버 조건(연 10만, 100명 한정) 확정 여부"],
  "steps":[
   ("문구 3줄","무엇(프로그램 구독) · 언제(결제 오픈 예정, 심사 후) · 지금 할 일(가입해두면 오픈 알림+창립가)."),
   ("사전 신청 = 회원가입","별도 폼 대신 사이트 가입으로 통일. 가입자 수가 곧 대기자 수."),
   ("오픈채팅 답변 + 고정 공지","문의자에게 먼저 보내고, 카톡방 공지로 올리기."),
   ("결제 심사 상태 확인","토스페이먼츠 심사 진행 상황 주 1회 체크."),
  ],
  "done":"안내 문구가 카톡방 공지에 있고, 가입자 수를 매주 기록.",
  "src":["노션 '구독권 오픈일·가격·사전 신청 방식 확정' (9/26)"]},
]

def guide_index_html():
    items=[]
    for g in GUIDES:
        items.append(f'<li data-g="{g["slug"]}"><span class="tag {g["p"].lower()}">{g["p"]}</span><span class="tag">{g["due"]}</span><div class="t"><a href="{g["slug"]}/">{g["title"]}</a></div><div class="m">{g["why"]}</div></li>')
    return f"""
<h1>할 일 설명서</h1>
<p class="note">각 항목을 '어떻게' 하는지 단계별로. 허브·일정·우선순위의 '설명서 →' 링크가 여기로 옵니다. 완료 체크는 설명서 안에서도 됩니다.</p>
<div class="card"><ul class="list tasks">{''.join(items)}</ul></div>
"""

def guide_page_html(g):
    prep=''.join(f'<li>{x}</li>' for x in g["prep"])
    steps=''.join(f'<li><div class="t">{i+1}. {t}</div><div class="d">{d}</div></li>' for i,(t,d) in enumerate(g["steps"]))
    src=''.join(f'<li>{x}</li>' for x in g["src"])
    return f"""
<div class="top" style="margin-top:-8px"><a href="../">← 설명서 목록</a><span></span></div>
<h1>{g["title"]}</h1>
<p><span class="tag {g["p"].lower()}">{g["p"]}</span><span class="tag">기한 {g["due"]}</span></p>
<div class="card accent"><h3>왜 지금</h3><p style="margin:0;font-size:14px">{g["why"]}</p></div>
<h2>준비물</h2>
<div class="card"><ul style="margin:0;padding-left:18px;font-size:14px">{prep}</ul></div>
<h2>순서</h2>
<div class="card"><ol class="tl" style="margin-top:6px">{steps}</ol></div>
<h2>끝난 기준</h2>
<div class="card gold"><p style="margin:0;font-size:14px">{g["done"]}</p></div>
<div class="card"><ul class="list"><li data-g="{g["slug"]}"><div class="t">{g["title"]}</div><div class="m">여기서 체크하면 허브에서도 완료로 보입니다</div></li></ul></div>
<div class="src"><b>근거</b><ul>{src}</ul></div>
"""

# ---------------------------------------------------------------- 정부지원사업
GRANTS = """
<h1>정부지원사업</h1>
<p class="note">루크 본인은 나이(만 39세 초과)·법인 대표권 때문에 창업 지원 대부분이 해당 없음. 이 페이지는 <b>키티티(윤지영 원장)·메이브님·디노·뿌요</b>가 받을 수 있는 것을 정리한 것. 2026-10-01 기준, 공고 원문에서 확인한 것만 [확인], 언론·정리글은 [2차], 못 찾은 것은 "확인 필요". 경쟁률은 공식 수치가 없으면 추정이라고 표시.</p>

<h2>먼저 알아야 할 규칙 <small>창업의 법적 정의</small></h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">업력은 '최초 개업일' 기준</div><div class="m">개인사업자는 사업자등록증 개업연월일. 기존 사업을 계속하면서 새 사업자를 또 내면 새 사업자는 '창업'으로 안 쳐준다(시행령 제2조 2호) [확인]</div></li>
    <li><div class="t">폐업 후 같은 업종 재창업은 1년 지나야 창업</div><div class="m">2026년 9월 시행 개정으로 3년 → 1년으로 단축 [2차: 아시아투데이·아시아경제 2026-08-25]. 중기부 보도자료 원문 확인 필요</div></li>
    <li><div class="t">제외 사유를 7년 안에 해소하면 해소한 날부터 창업 인정</div><div class="m">2026-01-01 시행 개정 [확인: 중기부 공지]</div></li>
    <li><div class="t">같은 해 창업사업화 사업 2개 동시 수행 불가, 누적 3회 선정 시 제외</div><div class="m">국세·지방세 체납, 채무불이행도 제외 [확인: 초창패 2026 공고]</div></li>
  </ul>
  <div class="src">법령: <a href="https://www.law.go.kr" target="_blank">law.go.kr</a> 중소기업창업 지원법 시행령 제2조 · 해설 <a href="https://cert.k-startup.go.kr/usr/info/policyInfo.do?tempValue=0102" target="_blank">창업기업확인시스템</a> · 개정 공지 <a href="https://www.mss.go.kr/site/smba/ex/bbs/View.do?cbIdx=86&bcIdx=1064087&parentSeq=1064087" target="_blank">mss.go.kr</a></div>
</div>

<h2>윤지영 원장 — 2026년에 지원할 수 있었던 것</h2>
<p class="note">전제: 1998년생(만 28세) 여성 · 서울 성북구 1인 메이크업샵(개인사업자, 업력 3년 이내, 오프라인 매출) · 대학원생 · 인스타 1,000+ · 2027년 2월 웨딩 중심 토탈샵 오픈 예정. <b>개업연월일 확인이 선행 과제</b> — 2027년 1~3월 공고 기준일에 3년을 넘으면 초기 트랙에서 빠진다.</p>

<div class="card">
  <h3>① 청년창업사관학교 16기 (중기부·중진공) <span class="tag p0">사업화자금</span></h3>
  <dl class="kv">
    <dt>자격</dt><dd>만 39세 이하 대표, 창업 3년 이내(기본과정) · 예비창업자 포함 [확인]</dd>
    <dt>지원</dt><dd>최대 1억(총사업비 70% 이내, 평균 0.7억) + 사무공간·코칭·판로 [확인] · 자부담 30% [2차]</dd>
    <dt>과제</dt><dd>서류 → 발표심사 → 협약 → 1년 입교 과정 [확인]</dd>
    <dt>2026 접수</dt><dd>1/30 ~ 2/13 · 기본 650 + 심화 300명 [2차: 아시아경제]</dd>
    <dt>경쟁률</dt><dd><b>5.5:1</b> (2025년 15기, 850명 모집·4,671명 지원, 중진공 발표) [확인]</dd>
    <dt>맞는 이유</dt><dd>나이·업력 충족. 토탈샵 확장 자금으로 가장 큼. 단 '혁신성' 평가라 레슨 VOD·웨딩 패키지 등 서비스 모델로 포장 필요</dd>
    <dt>링크</dt><dd><a href="https://www.k-startup.go.kr/web/contents/bizpbanc-ongoing.do?pbancClssCd=PBC010&schM=view&pbancSn=176107" target="_blank">K-Startup 공고</a> · <a href="https://start.kosmes.or.kr/yh_mbi011_001.do" target="_blank">사업소개</a> · 경쟁률 <a href="https://www.asiae.co.kr/article/2025032620465864400" target="_blank">아시아경제</a></dd>
  </dl>
</div>

<div class="card">
  <h3>② 초기창업패키지 일반형 (중기부·창업진흥원) <span class="tag p0">사업화자금</span></h3>
  <dl class="kv">
    <dt>자격</dt><dd>2023-01-23 ~ 2026-01-22 개업 · 나이 제한 없음 [확인]</dd>
    <dt>지원</dt><dd>평균 5천만, 최대 1억, 10개월 · <b>수도권 자부담 현금 30%</b> [확인: 공고 제2026-38호]</dd>
    <dt>과제</dt><dd>서류(2배수) → 심층인터뷰 → 발표. 평가 = 문제인식·실현가능성·성장전략·팀(PSST) [확인]</dd>
    <dt>2026 접수</dt><dd>1/23 ~ 2/13 · 400개사 내외 [확인]</dd>
    <dt>경쟁률</dt><dd>공식 수치 없음 · 추정 5~8:1 (청창사와 지원자 풀 겹치고 나이 제한 없음)</dd>
    <dt>링크</dt><dd><a href="https://www.kised.or.kr/menu.es?mid=a10205020000" target="_blank">창업진흥원</a> · <a href="https://www.k-startup.go.kr" target="_blank">K-Startup</a></dd>
  </dl>
</div>

<div class="card accent">
  <h3>③ 소상공인 도약 지원사업 (舊 강한소상공인 + 로컬크리에이터) <span class="tag p0">2027 1순위</span></h3>
  <dl class="kv">
    <dt>자격</dt><dd>정상 영업 중인 소상공인 · 업력·나이 무관 · 유형: 로컬기업 육성(초기) / 강한소상공인(성장) [확인]</dd>
    <dt>지원</dt><dd>1단계 300만 → 로컬 최대 5,000만 / 강한소상공인 최대 1억 · 자부담 20% 이상 [확인: 공고 전문]</dd>
    <dt>과제</dt><dd>서류 → 성장지원 1,000개사 → 권역 오디션 540개사 → 전국 오디션 [확인]</dd>
    <dt>2026 접수</dt><dd>4/1 ~ 5/6 (연장) [확인] · 가점: 신사업창업사관학교 수료 2점 등</dd>
    <dt>경쟁률</dt><dd>공식 수치 없음 · 추정 4~6:1 (성장지원 단계)</dd>
    <dt>맞는 이유</dt><dd>'라이프스타일·뷰티' 소상공인이 정확히 타깃. 오프라인 매출 있는 점포가 유리. 1인샵 → 웨딩 토탈샵 확장이 '성장' 서사 그대로</dd>
    <dt>링크</dt><dd><a href="https://www.bizinfo.go.kr/sii/siia/selectSIIA200Detail.do?pblancId=PBLN_000000000120120" target="_blank">기업마당 공고</a> · 접수 소상공인24</dd>
  </dl>
</div>

<div class="card">
  <h3>④ 소상공인 스마트상점 기술보급 (소진공)</h3>
  <dl class="kv">
    <dt>자격</dt><dd>정상 영업 점포 · 미용업은 제외 업종 아님 [확인: 공고문]</dd>
    <dt>지원</dt><dd>구입형 700만 한도(국비 70%) / 보편형 500만(50%) / 렌탈 연 350만 / S/W 연 30만(100%) [확인]</dd>
    <dt>2026 접수</dt><dd>3/13 ~ 4/1 · 서면평가 [확인] · 경쟁률 확인 필요(추정 2~3:1)</dd>
    <dt>맞는 이유</dt><dd>새 매장 예약·키오스크·CRM 설비 시점과 맞물림</dd>
    <dt>링크</dt><dd><a href="https://www.sbiz.or.kr/smst/main.do" target="_blank">sbiz.or.kr 스마트상점</a></dd>
  </dl>
</div>

<div class="card">
  <h3>⑤ 소상공인 온라인판로 지원 (판판대로) · ⑥ 서울시 소상공인 온라인 판로개척</h3>
  <dl class="kv">
    <dt>⑤</dt><dd>상세페이지·콘텐츠 제작, 라이브커머스 제작·운영, SNS 마케팅 메뉴판 신청 · 2차 접수 5/27~6/10 [확인] · 금액·자부담 메뉴별 확인 필요 · <a href="https://www.bizinfo.go.kr/sii/siia/selectSIIA200Detail.do?pblancId=PBLN_000000000122456" target="_blank">공고</a> · <a href="https://www.fanfandaero.kr" target="_blank">판판대로</a></dd>
    <dt>⑥</dt><dd>서울 소재 소상공인 약 300개사, 진단→전략→판로 개설 · 접수 ~5/25 [확인] · <a href="https://news.seoul.go.kr/economy/archives/572407" target="_blank">서울시 공고</a></dd>
    <dt>맞는 이유</dt><dd>레슨 VOD·전자책을 온라인 상품화할 때 콘텐츠 제작비·라이브커머스가 바로 연결</dd>
  </dl>
</div>

<div class="card">
  <h3>⑦ 여성창업경진대회 제27회 (여성기업종합지원센터) <span class="tag p1">상금·가점</span></h3>
  <dl class="kv">
    <dt>자격</dt><dd>창업 7년 미만 여성 창업팀 + 예비 · 분야에 <b>K-뷰티</b> 명시 [확인]</dd>
    <dt>지원</dt><dd>44팀 포상 총 1.1억 · 3년 미만 상위 13팀 '도전! K-스타트업' 예선 진출 [확인]</dd>
    <dt>2026 접수</dt><dd>3/23 ~ 4/16 [확인]</dd>
    <dt>경쟁률</dt><dd><b>39:1</b> (1,712팀 지원 / 44팀 포상, 센터 발표) [확인: 아시아경제 2026-04-28]</dd>
    <dt>링크</dt><dd><a href="https://www.bizinfo.go.kr/sii/siia/selectSIIA200Detail.do?pblancId=PBLN_000000000120559" target="_blank">공고</a> · <a href="https://www.wbiz.or.kr" target="_blank">wbiz.or.kr</a></dd>
  </dl>
</div>

<div class="card">
  <h3>⑧ 학생 창업유망팀 300+ (교육부) · ⑨ 창업중심대학 · ⑩ 성북구 창업챌린지</h3>
  <dl class="kv">
    <dt>⑧</dt><dd>구성원 전원 학생(대학원생 포함 여부 확인 필요) · 멘토링·시제품·교육부장관 인증서(타 사업 가점) · 접수 4/2~4/27 [확인] · <a href="https://www.bizinfo.go.kr/sii/siia/selectSIIA200Detail.do?pblancId=PBLN_000000000121096" target="_blank">공고</a> · <a href="https://u300.kr" target="_blank">u300.kr</a></dd>
    <dt>⑨</dt><dd>예비~7년 이내, 지역기반 평균 5천·최대 1억, 청년 60% 우선, 기창업자 자부담 30% [2차] · 접수 3/3~3/23 [확인] · 서울 권역 담당 대학 확인 필요 · 추정 5:1</dd>
    <dt>⑩</dt><dd>성북구 3년 이내 창업자, 5개사 × 약 600만 + 성신여대 등 6개 대학 창업지원단 인큐베이팅 · 접수 ~4/6 [2차: 서울신문] · ICT 접목 우대 · <a href="https://go.seoul.co.kr/news/newsView.php?id=20260324500168" target="_blank">기사</a></dd>
  </dl>
</div>

<div class="card">
  <h3>⑪ 서울뷰티위크 비즈니스 밋업 피칭 · ⑫ SBA 크리에이티브포스(뷰티) · ⑬ 서울창업허브</h3>
  <dl class="kv">
    <dt>⑪</dt><dd>예비~7년 이내 뷰티·웰니스·플랫폼, 9팀, 총 상금 2,000만(대상 1,000만), 접수 5/26~6/26 [확인] · 제품·테크 중심이라 VOD 플랫폼 모델로 접근해야 가능성 · <a href="https://news.seoul.go.kr/economy/archives/572984" target="_blank">공고</a></dd>
    <dt>⑫</dt><dd>서울 1인 창작자, 뷰티 트랙은 채널 6개월·K-뷰티 콘텐츠 10개 이상(2024 기준), 완주 시 제작비 500만 [2차] · 2026 공고 확인 필요 · <a href="https://creativeforce.sba.kr" target="_blank">creativeforce.sba.kr</a></dd>
    <dt>⑬</dt><dd>공덕 입주(7년 이내, 4/6~4/20), AI 솔로창업단(1인 창업자, 6/29~7/15) [2차] · 투자형 스타트업 지향이라 지금 모델과는 거리 · <a href="https://www.startup-plus.kr" target="_blank">startup-plus.kr</a></dd>
  </dl>
</div>

<div class="card">
  <h3>⑭ 대출 — 보조금보다 현실적인 '보증금·인테리어' 재원</h3>
  <dl class="kv">
    <dt>서울시 창업기업자금</dt><dd>서울신용보증재단 창구, 최대 1억, 이차보전 1.8%(4년), 상시 접수 [2차: 복지로 요약] · <a href="https://www.seoul.go.kr/news/news_notice.do?nttNo=465395" target="_blank">서울시 공고</a> · <a href="https://www.seoulshinbo.co.kr" target="_blank">서울신보</a></dd>
    <dt>청년고용연계자금</dt><dd>만 39세 이하 대표, 한도 7천만, 기준금리(가산 없음), 거치 2년+상환 3년, 미용업 가능 [확인: 공고 제2025-656호] · 분기별 접수 · <a href="https://www.bizinfo.go.kr/web/lay1/bbs/S1T122C128/AS/74/view.do?pblancId=PBLN_000000000117021" target="_blank">공고</a> · <a href="https://ols.semas.or.kr" target="_blank">소진공 OLS</a></dd>
    <dt>청년전용창업자금</dt><dd>중진공, 만 39세 이하·업력 3년 미만, 한도 1억, 연 2.5% 고정 [2차] · 2026 공고 원문 확인 필요 · <a href="https://www.gov.kr/portal/service/serviceInfo/142000000099" target="_blank">정부24</a></dd>
  </dl>
</div>

<div class="card">
  <h3>2026년에 자격이 안 됐던 것</h3>
  <p style="font-size:14px;margin:0">예비창업패키지(사업자 미보유자만, 3/6~3/24) · 신사업창업사관학교(예비창업자 대상) · 생애최초 청년창업(만 29세 이하 예비창업자)</p>
</div>

<h2>윤지영 원장 — 2027년 도전 리스트</h2>
<div class="card red">
  <p style="font-size:14px;margin:0 0 8px"><b>2027년 2월 새 샵 오픈이 업력에 미치는 영향:</b> 기존 사업자를 유지한 채 새 사업자를 추가해도, 폐업하고 동종 사업자를 새로 내도 업력은 <b>최초 개업일 기준</b>. 가장 단순한 길은 <b>같은 사업자에 사업장 이전 + 업종 추가(헤어·에스테틱)</b> — 지원사업상 불이익 없음.</p>
</div>
<div class="card wrapx">
<table>
<tr><th>사업</th><th>2027 자격</th><th>공고 시기</th><th>금액</th></tr>
<tr><td><b>소상공인 도약 지원</b></td><td>유지(업력 무관) — 1순위</td><td>4월</td><td class="num">~1억</td></tr>
<tr><td>청년창업사관학교 17기</td><td>만 29세 · 업력 3년 이내면 기본, 넘으면 심화(7년)</td><td>1월 말~2월</td><td class="num">~1억</td></tr>
<tr><td>초기창업패키지</td><td>업력 3년 이내일 때만</td><td>1월 말~2월</td><td class="num">~1억</td></tr>
<tr><td>창업중심대학</td><td>유지(7년 이내)</td><td>3월</td><td class="num">~1억</td></tr>
<tr><td>스마트상점 기술보급</td><td>유지 — 새 매장 설비와 맞물림</td><td>3월</td><td class="num">~700만</td></tr>
<tr><td>온라인판로(판판대로)</td><td>유지</td><td>3~4월 / 5~6월</td><td class="num">메뉴별</td></tr>
<tr><td>서울시 온라인 판로개척</td><td>유지</td><td>4~5월</td><td class="num">확인 필요</td></tr>
<tr><td>여성창업경진대회</td><td>유지(7년 미만)</td><td>3월 중순~4월</td><td class="num">상금</td></tr>
<tr><td>서울뷰티위크 피칭</td><td>유지(7년 이내)</td><td>5~6월</td><td class="num">~1,000만</td></tr>
<tr><td>학생 창업유망팀 300+</td><td>대학원 재학 중이면</td><td>4월</td><td class="num">인증·멘토링</td></tr>
<tr><td>성북구 창업챌린지</td><td>성북구 내 유지 시</td><td>3~4월</td><td class="num">~600만</td></tr>
<tr><td>서울신보 창업자금 / 청년고용연계 / 청년전용창업</td><td>유지(청년전용은 업력 3년 미만)</td><td>연중·분기</td><td class="num">7천만~1억</td></tr>
</table>
<div class="note">같은 해에 중앙정부 창업사업화(청창사·초창패·창업중심대학) 2개 동시 수행 불가 → 하나 고르고, 소상공인 도약·스마트상점·판로는 별도 축이라 병행 가능(확인 필요).</div>
</div>

<h2>2027년 일정 역산 <small>지금부터</small></h2>
<div class="card">
  <ol class="tl" style="margin-top:6px">
    <li><div class="d">10월</div><div class="t">개업연월일 확인 · 사업자 하나로 갈지 결정 · 매출 증빙 정리(월별 카드·현금영수증)</div></li>
    <li><div class="d">11월</div><div class="t">PSST 사업계획서 초안 — 문제(웨딩 준비 동선 분산) / 해결(토탈샵+레슨 VOD) / 성장(교육·전자책·플랫폼) / 팀</div></li>
    <li><div class="d">12월</div><div class="t">K-Startup 회원가입·기업정보 등록, 세금 체납 0 확인, 인스타 콘텐츠 10개 이상 정리(크리에이티브포스용)</div></li>
    <li class="big"><div class="d">1월 말~2월</div><div class="t">청창사 17기 또는 초창패 중 하나 접수 (둘 다 넣고 한 곳만 수행 가능)</div></li>
    <li><div class="d">3월</div><div class="t">스마트상점 · 창업중심대학 · 여성창업경진대회 · 성북구 챌린지</div></li>
    <li class="big"><div class="d">4월</div><div class="t">소상공인 도약 지원 (1순위) · 학생 창업유망팀 300+</div></li>
    <li><div class="d">5~6월</div><div class="t">온라인판로 2차 · 서울시 판로개척 · 서울뷰티위크 피칭</div></li>
  </ol>
</div>

<h2>디노 — 9년 사업자 폐업하고 1년 사업자만 두면?</h2>
<div class="card gold">
  <ul class="list">
    <li><div class="t">지금(두 사업자 병행) 상태로는 1년 사업자가 '창업'이 아니다</div><div class="m">기존 사업을 계속하면서 새로 낸 사업 → 시행령 제2조 2호. 청창사·초창패 신청 불가(또는 9년 기준) [확인]</div></li>
    <li><div class="t">9년 사업자를 폐업하면 → 폐업일(해소일)부터 1년 사업자가 창업기업으로 인정</div><div class="m">2026-01-01 개정 "제외 사유 해소 시 해소일부터 창업 인정" [확인]. 단 업력 기산점이 1년 사업자 개업일인지 해소일인지는 공고 FAQ 확인 필요</div></li>
    <li><div class="t">두 사업자가 같은 업종(온라인 판매)이면 '폐업 후 동종 계속' 논점 추가</div><div class="m">1년 사업자의 업종코드가 9년 사업자와 다른지 먼저 확인. 같으면 폐업 후 1년 경과 기준이 걸릴 수 있음(확인 필요)</div></li>
    <li><div class="t">폐업 후 가능 후보</div><div class="m">청년창업사관학교(만 39세 이하면) · 초기창업패키지(3년 이내) · 창업중심대학(7년 이내) · 소상공인 도약·온라인판로(소상공인이면 폐업 무관) · 재도전성공패키지는 '재창업이 폐업보다 먼저'라 자격 해석 불확실 → 주관기관 문의</div></li>
    <li><div class="t">폐업 전 체크</div><div class="m">9년 사업자의 창업사업화 선정 이력(누적 3회 제한) · 세금 체납 0 · 폐업 시점이 2027년 1~2월 공고 기준일 <b>이전</b></div></li>
  </ul>
  <div class="src">재도전성공패키지 2026(폐업 후 재창업 7년 이내, 최대 1억, 접수 2/11~3/4) · 희망리턴패키지 재창업 성장형(폐업 후 재창업 1년 이내, 최대 2,000만) <a href="https://www.bizinfo.go.kr/sii/siia/selectSIIA200Detail.do?pblancId=PBLN_000000000117934" target="_blank">공고</a> · 서울형 다시서기 <a href="https://news.seoul.go.kr/economy/archives/573571" target="_blank">서울시</a></div>
</div>

<h2>메이브님 · 뿌요 — 바로 볼 것</h2>
<div class="card">
  <dl class="kv">
    <dt>메이브님</dt><dd>업력·나이 확인 필요. 3년 이내면 청창사(39세 이하)·초창패, 3~7년이면 창업도약패키지·창업중심대학. 소상공인 도약 지원은 업력 무관. 뷰셀 유튜브가 있으니 콘텐츠 제작비 쪽(온라인판로·크리에이티브포스)도 해당</dd>
    <dt>뿌요</dt><dd>사업자 유무·나이 확인 필요. 예비창업자면 예비창업패키지(3월)·신사업창업사관학교·생애최초 청년창업(만 29세 이하). 사업자 있으면 위 윤지영 표와 동일 기준</dd>
    <dt>루크</dt><dd>해당 없음(만 39세 초과 + 법인 대표). 힐링디어스 법인 설립일 기준 3년 이내면 초창패, 7년 이내면 디딤돌 R&D(소명서·효율 계산기 등 프로그램을 기술개발 과제로) 가능성만 남음 — 설립일 확인 필요</dd>
  </dl>
</div>

<h2>공통 준비물</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">PSST 사업계획서</div><div class="m">문제인식 · 실현가능성 · 성장전략 · 팀. K-Startup 공고 첨부 양식, 온라인 접수만 [확인]</div></li>
    <li><div class="t">자기부담금</div><div class="m">초창패 수도권 현금 30% · 청창사 30% · 창업중심대학 기창업 30% · 소상공인 도약 20% · 스마트상점 30~50% · 예비창업자는 100% 지원 가능 · VAT는 미지원 [2차]</div></li>
    <li><div class="t">가점 만들기</div><div class="m">여성창업경진대회 수상, 학생창업유망팀 인증서, 신사업창업사관학교 수료(도약 지원 2점) — 2026년 안에 하나라도 따두면 2027 본게임에 가점</div></li>
    <li><div class="t">공통 제외</div><div class="m">세금 체납 · 채무불이행 · 창업사업화 3회 이상 · 동일연도 중복 수행 · 환수금 미반환</div></li>
  </ul>
</div>

<div class="src" style="margin-top:14px">원문 접근 실패로 '확인 필요'로 남긴 것: K-Startup 공고 본문(빈 페이지), law.go.kr 조문, 중진공·소진공 사이트, 2026 신사업창업사관학교 공고, 서울시 육성자금 첨부. 세부 요건은 매년 바뀌니 2027년 공고는 반드시 원문으로. 조사: 2026-10-01 클로드 웹 리서치.</div>
"""


# ---------------------------------------------------------------- 상황판
STATUS = """
<h1>상황판</h1>
<p class="note">다른 클로드 채팅·클로드 코드가 작업을 끝내면 노션 액션보드에 <b>[보고]</b> 항목을 남기고, 매일 06:40 갱신이 그걸 <code>reports/index.json</code>으로 옮겨 이 페이지에 보여줍니다(클로드 코드 세션은 직접 push하면 즉시). 보고 규칙은 <a href="../guides/report-protocol/">보고 프로토콜</a>.</p>
<div class="card" style="padding:10px 12px">
  <div class="btnrow" style="margin:0" id="filters"></div>
</div>
<div id="statusBody"><div class="card"><div class="empty">불러오는 중…</div></div></div>
<script>
(async function(){
  const root=(window.LUKE_ROOT||'../');
  let data=[];
  try{ const r=await fetch(root+'reports/index.json?t='+Date.now()); data=await r.json(); }catch(e){ document.getElementById('statusBody').innerHTML='<div class="card"><div class="empty">reports/index.json 을 읽지 못했습니다.</div></div>'; return; }
  data.sort((a,b)=>a.date<b.date?1:-1);
  const q=new URLSearchParams(location.search); let proj=q.get('p')||'전체'; const rid=q.get('r');
  const projects=['전체',...Array.from(new Set(data.map(d=>d.project))).sort()];
  const F=document.getElementById('filters');
  F.innerHTML=projects.map(p=>'<button class="btn '+(p===proj?'pri':'')+'" data-p="'+p+'">'+p+'</button>').join('');
  F.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;proj=b.dataset.p;history.replaceState(null,'','?p='+encodeURIComponent(proj));F.querySelectorAll('button').forEach(x=>x.classList.toggle('pri',x.dataset.p===proj));render();});
  const S={'진행 중':'p1','완료':'done','보류':'p3','막힘':'p0'};
  const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  function links(d){let h='';if(d.deploy_url)h+='<a class="btn" href="'+esc(d.deploy_url)+'" target="_blank">결과물 열기</a>';if(d.chat_url)h+='<a class="btn" href="'+esc(d.chat_url)+'" target="_blank">'+(d.source==='claude-code'?'클로드 코드 세션':'클로드 채팅')+' 열기</a>';if(d.notion_url)h+='<a class="btn" href="'+esc(d.notion_url)+'" target="_blank">노션</a>';return h?'<div class="btnrow">'+h+'</div>':'';}
  function card(d,open){return '<div class="card'+(d.status==='막힘'?' red':'')+'" id="r-'+esc(d.id)+'"><div><span class="tag '+(S[d.status]||'')+'">'+esc(d.status)+'</span><span class="tag">'+esc(d.project)+'</span><span class="tag">'+esc(d.date.slice(5).replace('-','/'))+'</span><span class="tag">'+(d.source==='claude-code'?'코드':'채팅')+'</span></div><h3 style="margin-top:6px">'+esc(d.title)+'</h3><p style="font-size:14px;margin:4px 0">'+esc(d.summary)+'</p>'+(d.next?'<div class="m" style="font-size:13px;color:var(--muted)">다음: '+esc(d.next)+'</div>':'')+(d.detail?'<details'+(open?' open':'')+' style="margin-top:8px"><summary style="font-size:13px;color:var(--muted);cursor:pointer">자세히</summary><div style="font-size:14px;margin-top:6px">'+d.detail+'</div></details>':'')+links(d)+'</div>';}
  function render(){
    const rows=data.filter(d=>proj==='전체'||d.project===proj);
    const groups=[['막힘','막힘 — 루크 결정 필요'],['진행 중','진행 중'],['완료','완료 (최근 30건)'],['보류','보류']];
    let h='';
    const byProj={}; rows.forEach(d=>{(byProj[d.project]=byProj[d.project]||{}); byProj[d.project][d.status]=(byProj[d.project][d.status]||0)+1;});
    if(proj==='전체'){h+='<h2>프로젝트별 <small>'+rows.length+'건</small></h2><div class="card wrapx"><table><tr><th>프로젝트</th><th>진행 중</th><th>완료</th><th>막힘</th><th>마지막 보고</th></tr>'+Object.keys(byProj).sort().map(p=>{const last=rows.find(d=>d.project===p);return '<tr><td><a href="?p='+encodeURIComponent(p)+'">'+esc(p)+'</a></td><td class="num">'+(byProj[p]['진행 중']||0)+'</td><td class="num">'+(byProj[p]['완료']||0)+'</td><td class="num" style="color:var(--red)">'+(byProj[p]['막힘']||0)+'</td><td>'+esc(last.date.slice(5).replace('-','/'))+'</td></tr>';}).join('')+'</table></div>';}
    for(const [st,label] of groups){let g=rows.filter(d=>d.status===st); if(st==='완료')g=g.slice(0,30); if(!g.length)continue; h+='<h2>'+label+' <small>'+g.length+'</small></h2>'+g.map(d=>card(d,d.id===rid)).join('');}
    document.getElementById('statusBody').innerHTML=h||'<div class="card"><div class="empty">보고가 없습니다.</div></div>';
    if(rid){const el=document.getElementById('r-'+rid); if(el) el.scrollIntoView();}
  }
  render();
})();
</script>
"""

# ---------------------------------------------------------------- 출처
SOURCES = """
<h1>출처 · 갱신 방법</h1>

<h2>이 페이지의 근거</h2>
<div class="card src">
  <p>모든 숫자·날짜·이름은 루크 본인의 기록에서 가져왔습니다. 외부 검색으로 확인한 사실은 없으며, 계획값은 실적이 아닙니다.</p>
  <h3>플라우드 녹음 (요약 노트)</h3>
  <ul>
    <li>1-1 녹음 0건(1/2 06:41 조회, 12/31~1/2 범위 0건 — 1/1 새 녹음 없음, 늦은 업로드 없음) → 노션 새 항목 0건</li>
    <li>12-31 녹음 0건(1/1 06:41 조회, 12/30~1/1 범위 0건 — 12/31 새 녹음 없음, 늦은 업로드 없음) → 노션 새 항목 0건</li>
    <li>12-30 녹음 0건(12/31 06:41 조회, 12/29~12/31 범위 0건 — 12/30 새 녹음 없음, 늦은 업로드 없음) → 노션 새 항목 0건</li>
    <li>12-29 녹음 0건(12/30 06:41 조회, 12/28~12/30 범위 1건 — 12/28 임대차 회의로 12/29 반영 완료, 12/29 새 녹음 없음) → 노션 새 항목 0건</li>
    <li>12-28 녹음 2건(12/29 06:41 조회, 12/27~12/29 범위 2건 — 12/27 녹음 없음): ① 12/28 08:54 KST '고객 상담: 쿠팡 위탁판매 자동화·상품 소싱·지식재산권 증빙'(120분, 컨설턴트=루크, 고객=이○○ 대표님 — 12/28 11시 보문 만남으로 보임, 목록 시각은 UTC 기준 환산) — 쿠팡 계정 3개·시트 수작업(주문·구매처 비교·정산·반품·상품 등록)을 단계별 자동화, 품절/역마진 취소 기준·판매자 점수, 지식재산권 소명 증빙(실제 거래 근거만), 매장 소싱 수요 테스트, 클로드 설치·확장 프로그램·API 키 안내 → 컨설턴트·상담자 몫 노션 새 항목 2건(2회차 후속 1/10 P1 · 녹화본·설치 마무리 12/31 P1) — 고객 몫·순익 언급·등록 단가는 넣지 않음 ② 12/28 11:40 KST '임대차·미용실 개업 준비 회의: 공사, 배관, 간판 및 운영 조율'(80분, 임대인·원장·인테리어 업체 — 키티티 토탈샵) — 공과금 정산·정산 잔금 12/28 지급, 사업자 1개 이전 후 플레이스 분리 우선(한 달 안 안 되면 사업자 분리 검토, 접수 한 달 보류), 렌트프리 1/30·첫 임대료 1/31·세금계산서 자료, 본공사 1/4 시작·1/1~3 동파 예방, 가벽 철거 전 소방·하중·배관 확인, 배관 누수 수리 임대인 부담(견적 뒤 방식 결정), 간판 1층 두 칸·2층 범위·시안 1/2·기존 간판 철거, 외관·테라스·데크·난간 스크린, 음식물 쓰레기통 경계, 기존 임차인 계약 종료 12/30 → 임차인·원장 몫 노션 새 항목 4건(임대차 후속 1/3 P1 · 간판·공사 조율 1/2 P1 · 플레이스 분리 1/28 P1 · 외관 개선안 1/31 P2) — 금액(정산·임대료·관리비)·임대인·업체 몫은 넣지 않음 → 노션 새 항목 6건</li>
    <li>12-27 녹음 0건(12/28 06:41 조회, 12/26~12/28 범위 2건 — 둘 다 12/26 녹음으로 12/27 반영 완료, 12/27 새 녹음 없음) → 노션 새 항목 0건</li>
    <li>12-26 녹음 2건(12/27 06:41 조회, 12/25~12/27 범위 3건 — 12/25 운영 회의는 12/26 반영 완료): ① 12/26 14:04 KST '사업 상담: 전문성의 수익화와 지속 가능한 서비스 설계'(114분, 컨설턴트=루크, 고객=원크루 가입 희망 박○○ 대표님 — 요약은 고객명을 '확인 필요'로 적음) — 의료기관·기업 조사·부동산 경험을 자문·강의 서비스로 구성, 업무 범위·요금·성과보수 법적 범위 검토, 웹사이트·명함·예약 페이지, 사무실 자리·정기 소통 제안(시작 시점 미정), 2027년 1월 후속 논의 → 컨설턴트 몫 후속 조치는 12/26~12/27 채팅 '1,000억 자산가 달성'이 이미 6건 등록(사전 대화 PDF·조건 글·변호사 확인 2·엑셀 정리본+상품 범위·[결정 필요] 1월 현금) + [결정] 1건 → 이 실행 새 항목 0건 · 사업 외 개인 사정은 넣지 않음, 온라인 판매 물류 안내는 설명 자료 ② 12/26 '스튜디오 난 새로운 노트'(54분, 목록 시각 18:24 — 시간대 확인 필요, 사진작가·대표 원장·운영이사=루크) — 제휴 상품(증명·프로필 할인, 키링 증정 이벤트), 1월 졸업 상품 홍보, 웨딩 제휴·토탈 상품(웨딩홀 1/7·1/14 방문 전 제안 자료), 웨딩 샘플 촬영 커플 두 팀(1월, 작가 1/9·1/16 불가), 외국인 한복 촬영·한옥 스테이 연계(아이디어), 스튜디오 채널 정비 → 운영이사 몫 중 12/27 04:13 채팅 '키티티 전략 설계·평가'가 이미 등록한 4건(단체 대화방·홈페이지 페이지·제휴 혜택·샘플 촬영) 제외, 노션 새 항목 1건(웨딩홀 방문 전 제휴 제안 자료 1/6 P1, 기한 추정) · 제안 가격·할인은 녹음 기준 제안값이라 공개 페이지엔 안 적음, 작가 월세 등 사정은 넣지 않음</li>
    <li>12-25 녹음 1건(12/26 06:41 조회, 12/24~12/26 범위 1건): 12/25 14:37 KST '운영 회의: 오픈 준비·예약 프로모션·제휴·채용'(44분, 키티티 토탈샵 — 원장·이사=루크) — 얼리 예약 프로모션(1월 예약 2월 이후 시술 50%·2월 접수 30%·1년 선결제 멤버십 검토)·플레이스 메뉴 추가·예약 분리 여부·바디텐, 사진작가 졸업 이벤트·웨딩 제휴, 제휴업체 발굴(오픈 전은 웨딩 관련만, 1/7·1/14 미팅, 수강생 겸 알바 연락), 채용(헤어·네일 미채용)·설 연휴 운영·유급휴가 기준, 단체 대화방 6개·플레이스 매니저 권한 → 이사 몫 중 12/26 00:57 채팅 '키티티 전략 설계·평가'가 이미 등록한 4건(현수막 시안·플레이스 권한·스튜디오 난·웨딩 발품) 제외, 노션 새 항목 4건(채용 공고 지속 게시 1/10 · 안건 추적표 12/31 · 단체 대화방 1/3 · 설 연휴 운영·근로계약 기준 1/15, 기한 전부 추정) · 원장 몫·특정 디자이너 이름·직원 처우 숫자는 넣지 않음</li>
    <li>12-24 녹음 0건(12/25 06:41 조회, 12/23~12/25 범위 2건 — 둘 다 12/23 녹음(이○○ 대표님 2회차 컨설팅·박태경 대표님 13회차 통화)으로 12/24 실행에서 반영 완료, 늦은 업로드 없음) → 노션 새 항목 0건</li>
    <li>12-22~12-23 녹음 13건(12/24 06:41 조회, 12/22~12/24 범위 13건): 12/22(화) 연말특별반 1:1 상담 9건(13:30~22:00 KST, 7~31분 — 모두 '○○○ 대표님_261222_HHMM', 상담자=루크) — 소싱 시작 전 상태 점검·자동 소싱 프로그램 문제·초기 설치·스마트스토어 개설·'오늘의 할인' 마진 질문 → 노션 새 항목 3건(기술 지원 3건 12/27 P0 · 오늘의 할인 갱신 주기·메뉴·실제 마진 정리+특강 12/27 P0 · 후속 연락·코칭 일정 5건 12/31 P1) · 12/22 23:35 회의 11분(매장 확장 자금·서울 사무실·교육 공간 운영 — 서울 공간 구상 1/31 P2 1건, 파트너 매장 자금 건은 법인 밖) · 12/22 23:56 업무 회의 2분(1월 강의안·지원사업·자금·채용 — 1월 우선순위 3건 1/15 P1 1건) · 12/23 11:02 이○○ 대표님 2회차 컨설팅 155분(쿠팡 위너·가격 비교 자동화·인력 효율·물류 입고 대조 — 12/28 만남 전 프로그램 틀 준비 12/27 P0 · 12/23 입고 대조·미출고 확인 P0 2건) · 12/23 16:53 박태경 대표님 13회차 통화 114분(꼬리물기 성과·사입 원칙·CS·시스템 안건·강사 런칭 2월 말~3월 잠정·교육 운영 규칙 — 시스템 안건 5건 12/31 P1 · 교육 운영 규칙 12/31 P1 2건; 스탭 비용·반품 2건·라이브는 12/23 등록 항목에 이미 있음) → 노션 새 항목 9건 · 수강생·크루원 몫, 개인 사정·개인 자금·목표 금액·제3자 매장 금액은 어디에도 적지 않음</li>
    <li>12-21 녹음 16건(12/23 06:41 조회, 12/21~12/23 범위 16건 — 12/22 녹음 없음): 연말특별반 1:1 상담 16건(13:00~23:00 KST, 12~25분씩 — 모두 '○○○ 대표님_261221_HHMM', 13:00 김○○ 대표님 자동등록 오류 원격 점검 + 15:30 같은 분 2회차 포함, 상담자=루크) — 1주차 설치·스토어 개설·커머스 API·등록 연습 지원, 다음 주 상품 발굴 강의 안내, 집중반 300개 등록 대행·10주 과정 안내 → 상담자 Action Item 중 노션 새 항목 9건(12/23 방문 세팅 P0 · 12/22 설치 지원 2건 확인 P0 · 자동소싱 네이버 차단 완화 수정 12/27 P0 · 특강 링크 단체방 공유 12/27 P0 · 안내 자료 4종 12/26 P0 · 집중반 소싱 12/26 개시 P0 · 12/28 코칭 재조정+원크루 상담 오신청 취소 12/27 P0 · 코칭 일정 조정 4건 12/31 P1 · 교육 개선 4건 12/31 P1) · 수강생 몫(설치·개설·등록 연습·과제)은 넣지 않음 · 수강생 이름·목표 금액·과거 운영 경험·개인 사정은 어디에도 적지 않음 · 12/22 09:30·11:00 1:1 지원은 녹음 없음</li>
    <li>12-20~12-21 녹음 0건(12/22 06:41 조회, 12/20~12/22 범위 — 최근 목록 재확인: 가장 최근 녹음은 12/18 김○○ 대표님 상담, 늦은 업로드 없음) → 노션 새 항목 0건</li>
    <li>12-19~12-20 녹음 0건(12/21 06:41 조회, 12/19~12/21 범위 — 12/20 06:41 실행이 없어 이틀치 · 12/17~12/18 범위 재조회 1건으로 변동 없음, 늦은 업로드 없음) → 노션 새 항목 0건 · 12/19(토) 6주 과정 1회차·리허설 녹음 없음</li>
    <li>12-18 녹음 1건(12/19 06:41 조회, 12/17~12/19 범위 1건 — 12/17 녹음 없음 재확인): '김○○ 대표님'(12/18, 9분, 13:10 KST — 신규 상담, 상담자=루크: 위탁판매 발송처 불일치로 스토어 소명 필요 → 상품 링크·메일 받아 소명 자료 카톡 전달 · 12/17 특강 재방 안내 · 2027년 1월 오프라인 무료 특강 가능성 언급 · 경고 받은 스토어면 사입 비중 높이기) → 상담자 Action Item 3건 중 노션 새 항목 1건(1월 오프라인 무료 특강 여부·일정 12/31 P1 추정), 소명 자료 전달은 같은 날 툴박스 완료 2건·재방 안내는 기존 재방송 안내 항목 — 수강생 판매 수량·건당 수익·스토어 정보는 적지 않음</li>
    <li>12-17 녹음 없음(12/18 06:41 조회, 12/16~12/18 범위 3건 = 12/16 녹음 3건, 12/17 반영 완료) → 노션 새 항목 0건</li>
    <li>12-15·12-16 녹음 5건(12/17 06:41 조회, 12/15~12/17 범위 5건 — 12/15 면접 2건은 12/16 04:20 업로드): '12-16 사업 상담: 온라인 판매 수익·운영 위험·사업 방향'(12/16, 133분, 11:03 KST — 이○○ 대표님 정기 코칭 1회차, 상담자=루크: 쿠팡·네이버 병행·채널 분산, 위탁·사입 상품별 조합, 반품·송장·등록 절차 표준화, 인력 비용·기여도 확인, 실행 기준 → 상담자 후속(지침·자료 정리 전달·2회차 일정) 노션 새 항목 1건(12/19 P1 추정) — 대표님 매출·인력·가정 사정·감정 내용은 적지 않음) · '박태경 원크루_261216_1602'(12/16, 52분 — 연관 상품(위생용품) 옵션·상세페이지 안내 문구·주 단위 가격 점검·남은 2주 상품 등록 확대: Action Item 전부 대표님 몫 → 노션 새 항목 0) · '[OneCrew] 정복녀 대표님 찐초보 7기'(12/16, 37분, 14:38 KST — 강의, 노션 새 항목 0) · '12-15 면접: 헤어 디자이너 후보자'(12/15, 34분)·'12-15 면접: 미용실 매니저 후보자'(12/15, 45분) — 토탈샵 채용 면접(면접관=루크·지영 원장), 후보자 정보·내부 평가는 어디에도 적지 않음, 채용 판단은 기존 항목(e430e8d3e249 12/19)으로 → 노션 새 항목 0 → 노션 새 항목 합계 1</li>
    <li>12-15 녹음 없음(12/16 06:41 조회, 12/14~12/16 범위 1건 — 12/14 김○○ 대표님 상담 1건은 12/15 반영 완료) → 노션 새 항목 0</li>
    <li>12-14 녹음 1건(12/15 06:41 조회, 12/13~12/15 범위 1건): '김○○ 대표님 / 역마진 프로세스 및 수익모델 장단점'(12/14, 60분, 21:33 KST — 상담자=루크, 수강생 1:1 코칭: 역마진 상품 주 1회 점검 절차(에누리·카탈로그 비교 → 최저가 재등록 → 1만 원씩 올려 4~5회 점검 뒤 삭제 판단) · 2% 마진·10원 단위 가격 관리 설명 · 상품 100개 등록 목표(하루 10개, 어려우면 5개) · 1시간 단위 시간 관리 · 1:1 문의 '답변하기' 버튼 미클릭 건 상담 중 해결 → 상담 담당자 Action Item 묶어 노션 새 항목 1건(프로젝트 '김○○ 대표님 코칭', 12/21 P1 기한 추정) — 수강생 매출·역마진 금액·백화점 경력·외출 일정 같은 개인 사정은 안 적음, 유통 구조 예시 금액은 강의 설명값이라 안 적음)</li>
    <li>12-13 녹음 없음(12/14 06:41 조회, 12/12~12/14 범위 2건 = 12/12 녹음 2건, 12/13 반영 완료) → 노션 새 항목 0건</li>
    <li>12-11·12-12 녹음 3건(12/13 06:41 조회, 12/11~12/13 범위 3건 · 12/12 06:41 실행은 노션 등록 1건만 하고 커밋 없이 끝남 → 이틀치): '이○○ 대표님 / 원크루 신규 OT'(12/11, 48분, 09:49 KST — 상담자=루크, 잔디·운영 방·크루 자료실 안내, 정기 코칭 매주 수 11~13시 → 12/12 실행이 노션 1건 등록(1회차 12/16 P1) · 대표님 과제·개인 사정은 적지 않음) · '12-12 사업 컨설팅: 웨딩 토탈 뷰티샵 오픈·운영 및 협업 조건'(12/12, 121분, 19:36 KST — 고객=지영 원장, 컨설턴트=루크: 복합 서비스 모델 검증·인력·마케팅·운영 지원 역할 1·2·3번·콘텐츠 협업 조건 — 미합의, 배분 숫자는 적지 않음 → 노션 새 항목 1건, 12/19 P1 추정) · '12-12 운영 회의: 역할 분담·마케팅 성과·외부 제휴'(12/12, 36분, 21:55 KST — 원장·매니저·운영이사 역할, 회의 요일, 플레이스 전환율·키워드 기록, 전단지 테스트, 웨딩홀 제휴 → 운영이사 몫 노션 새 항목 1건, 12/20 P1 추정) → 노션 새 항목 2건(+12/12 실행분 1건)</li>
    <li>12-10 녹음 7건(12/11 06:41 조회, 12/9~12/11 범위 14건 — 12/9 7건은 12/10 반영 완료): '박○○ 대표님 / 원크루 가입 희망'(12/10, 39분, 08:40 KST — 상담자=루크, 상품 판매 매출 정체·공급 차질·반품 상담 + 본인 전문 분야 강의 런칭 2027년 3~4월 구상 → 1월 참여 희망, 안내 자료 12/11 — 노션 12/10 등록 '1월 예약 1명' 항목과 같은 건, 새 항목 없음 · 개인 이력·건강·자금 사정은 적지 않음) · 면접 2건(12/10, 13:27 33분 매니저 후보 · 15:42 53분 메이크업 후보 — 키티티 토탈샵, 루크 관찰 참석, 노션 '면접 진행' 항목 되살아남 → 새 항목 없음 · 후보 개인 정보는 적지 않음) · '회의: 보수·역할 분담 및 첫 만남 일정 조율'(12/10, 5분, 20:52 KST → 노션 새 항목 1건, 12/17 P1 추정) · '뷰티 비즈니스 협업과 고객 경험·서비스 태도'(12/10, 28분, 20:58 KST — 미용실 제품 유통 아이디어 → 루크 몫 노션 새 항목 1건, 12/31 P2 추정 · 개인 일화·술자리 가이드라인은 적지 않음) · '회의: 오픈 초기 수요 검증·광고 계획 및 직원 운영'(12/10, 28분, 21:39 KST — 지영 원장 광고 계획 + 운영이사(루크) 예약·업무량 점검 → 노션 새 항목 1건, 2027-02-14 P2 추정) · '지영 — 송추 드라이브'(20초, 개인 → 읽지 않음) → 노션 새 항목 3건</li>
    <li>12-09 녹음 7건(12/10 06:41 조회, 12/8~12/10 범위 10건 — 12/8 3건은 12/9 반영 완료): '박태경 원크루'(12/9, 59분, 16:00 KST — 상담자=루크, 상품 등록·판매 코칭: 일별 실적 기록·시간대별 점검 제안, 가격 관리 프로그램 중단 확인, 업체 제안 메일) + '박태경 원크루'(12/9, 37분, 16:48 KST — 박태경 대표님 강사 런칭 2027년 2월 중순~말 출시 목표, 1:1 케어 12/14~20 모집, 온라인/오프라인/집중 케어반 구성) → 상담자 Action Item 노션 새 항목 3건(12/16·12/20·1/9 P1, 수강생 매출 수치·과거 이력은 적지 않음) · '[OneCrew] 정복녀 대표님 찐초보 7기'(12/9, 60분, 15:00 KST — 읽기 연습 통화: 재고·조달 파트 시연 + 억양·강조·끊어 읽기 코칭, 과제는 대표님 몫 → 새 항목 없음, 노션 12/9 '수정 제안 7가지'와 같은 건) · '신정현 대표님 10기'(12/9, 3분, 10:13 KST — 입고·출고 인력 공백 → 아르바이트 2명 채용 공고 → 노션 새 항목 1건, 12/12 P0 추정 · 채용 제외 기준 발언은 적지 않음) · mvoip 통화(12/9, 63분, 09:34 KST — 수강생 원격 상담, 이름 없음: 20일 계획·12/12 09:00 점검 → 노션 새 항목 1건) · '12-09 두 강의 공동 프로모션'(12/9, 5분, 21:55 KST — 사적 대화, 두 강의 묶음 홍보는 검증된 수강생 근거만 쓰기 요지만 · 개인 내용은 적지 않음) · '12-09 일상 대화'(4분, 개인 → 읽지 않음) → 노션 새 항목 5건</li>
    <li>12-08 녹음 3건(12/9 06:41 조회, 12/7~12/9 범위 5건 — 12/7 2건은 12/8 반영 완료): '이○○ 대표님 / 원크루 가입 희망'(12/8, 60분, 20:00 KST — 상담자=루크, 전업 셀러(쿠팡·네이버) 상담 → 합류 의사, 계약서 12/9 발송·분납 협의, 2027 상반기 강의 런칭 목표 — 노션 12/8 등록 '신규 1명 계약서 발송'과 같은 건, 새 항목 없음 · 개인 사정·금액 조정은 적지 않음) · '정○○ 대표님 / 원크루 가입 희망'(12/8, 62분, 21:02 KST — 온라인 판매 2개월 차·태국 연계 사업 관심, 하루 검토 뒤 메시지 회신 — 노션 '검토 중 1명 답변 확인'과 같은 건, 새 항목 없음 · 가족·개인 사정은 어디에도 적지 않음) · '돈벌쥐 조윤호 PD님'(12/8, 17분, 23:48 KST — 채널 운영·촬영·편집 협업 제안, 12월 넷째 주 협의 → 1월 착수) → 루크 몫 노션 새 항목 1건(제안서 검토 → 12월 넷째 주 협의, 12/26 P1 추정) · 12/8 14:50 정복녀 후속 코칭 녹음 없음(진행 여부 기록 없음) → 노션 새 항목 합계 1건</li>
    <li>12-06·12-07 녹음 3건(12/8 06:41 조회, 12/6~12/8 범위 5건 — 12/6 회의 2건은 12/7 반영 완료): '[OneCrew] 정복녀 대표님 찐초보 7기'(12/6, 33분, 17:05 KST — 12/6 16:30 리허설, 코치=루크: 대본 '창고' 용어 구분 수정·네 번째 손해 항목 원고 확인·다음 연습 12/7 14:00) · '[OneCrew] 정복녀 대표님 찐초보 7기'(12/7, 49분, 14:50 KST — 리허설 2회차: 재고·공급처·창고 상품 수익 구조 시연, 강의 전달력 코칭, 공개 가능한 수치·사진 → 강사가 강의안 수정, 후속 코칭 12/8 14:50) → 강사 Action Item 묶어 노션 새 항목 1건(후속 코칭 12/8 P0, 프로젝트 '정복녀 강의 런칭') · 대표님 몫(연습·참고 강연자)과 심리·성향 이야기는 적지 않음 · '좋아하는 사람'(12/7, 5분) 개인 녹음 — 읽지 않음</li>
    <li>12-05·12-06 녹음 6건(12/7 06:41 조회, 12/5~12/7 범위 6건 — 12/5 코칭 1건은 12/6 반영 완료): '12-06 회의: 강의 사업·상품 판매·물류 운영 및 보상'(12/6, 35분, 15:48 KST — 발언자 1=루크 추정, 발언자 2=물류 담당 파트너 추정) → 발언자 1 Action Item 노션 새 항목 6건(브랜드 채널 촬영 비용·보상 12/12 P0 · 물류 현장 CAPA 점검 12/11 P0 · [결정 필요] 디노님 보상 조건 12/12 P0 · 도매 런칭 구성 12/31 P1 · 자체 특강 2/10 P1 · 상급자 강의 포지셔닝 12/31 P2 — 보상 수치·세금 수치는 싣지 않음) · '12-06 회의: 성신여대 메이크업 샵 블로그 운영 전략'(12/6, 4분, 18:42 KST) → 노션 새 항목 1건(블로그 운영 규칙 반영 12/14 P1) · '12-05 1인 사업자의 마케팅 자기효능감과 성과: 연구 범위·표본·측정 설계'(12/5, 8분)는 지영 논문 건 → 넣지 않음 · 12/5 17초·12/6 10초 녹음 2건은 개인 메모 → 넣지 않음</li>
    <li>12-04·12-05 녹음 3건(12/6 06:41 조회, 12/4~12/6 범위 3건): '[OneCrew] 정복녀 대표님 찐초보 7기'(12/5, 124분, 16:04 KST — 코치=루크 1:1 코칭) → 코치 Action Item 노션 새 항목 3건(리허설 12/6 P0 · 강의안·대본 정리→Zoom 리허설 12/19 P1 추정 · 고가 상품 매일 등록 12/31 P1 추정), 대표님 몫(발음·말투 연습, 개인 서사)은 넣지 않음, 중국 대상 부업 강의 구상은 12/5 채팅 [보류] 항목과 같은 일 · '12-04 합의금 미지급 대응과 뷰티샵 창업 준비 논의'(12/4, 38분, 23:23 KST — 루크+지영 원장) → 12/5 채팅이 이미 노션에 반영(카페 등업 3건·쿠폰 노출·인테리어 업체 비교·미수금 절차), 새 항목 0 — 후보자 개인 정보·사건 내용은 싣지 않음 · 12/4 3분 녹음 1건은 개인 건이라 어디에도 적지 않음</li>
    <li>12-03·12-04 녹음 없음(12/5 06:41 조회, 12/3~12/5 범위 0건) → 노션 새 항목 0건</li>
    <li>12-02·12-03 녹음 없음(12/4 06:41 조회, 12/2~12/4 범위 0건) → 노션 새 항목 0건</li>
    <li>12-02 녹음 없음(12/3 06:41 조회, 12/1~12/3 범위 1건 = 12/1 스월백 회의, 12/2 반영 완료) → 노션 새 항목 0건</li>
    <li>11-30·12-01 녹음 3건(12/2 06:41 조회, 11/30~12/2 범위 3건 — 11/30 녹음은 12/1 낮 업로드): '12-01 회의: 광고 전환 개선·콘텐츠 브랜딩·2027년 론칭 계획'(175분, 12:16 KST — 스스로 월백 리턴즈 회의, 루크+민트님·PD님 추정) → 루크·회사 몫 Action Item 묶어 노션 새 항목 6건(P0 3·P1 3, 기한 추정), PD님 몫 촬영 일정·개인 사정은 안 적음 · '11-30 처리 완료 여부 확인과 항목 재입력'(86분, 10:30 KST — 처리 완료 여부 확인 뒤 항목 재입력, 요약만으로는 어느 건인지 불명, 사업자등록 정정 건인지 <b>확인 필요</b>) → 새 항목 0 · '2026-12-01 01:25:26'(19초, 개인 메모) → 안 적음</li>
    <li>11-29·11-30 녹음 없음(12/1 06:41 조회, 11/29~12/1 범위 0건 — 11/30 특강 기획·온도표 분석은 클로드 채팅으로 진행, 녹음 없음) → 노션 새 항목 0건</li>
    <li>11-28·11-29 녹음 없음(11/30 06:41 조회, 11/28~11/30 범위 0건) → 노션 새 항목 0건</li>
    <li>11-27 녹음 2건(11/29 06:41 조회, 11/27~11/29 범위 2건 — 11/28 업로드): '11-27 사업 상담: 물류 손익·운영 우선순위·역할 및 보상 기준'(81분, 11:18 KST — 물류 담당 파트너(이름 미상)+외부 상담자+루크) → 루크·회사 몫 중 새 일인 삼자 미팅만 노션 새 항목 1건(12/5 P1 추정), 손익 장부 분리는 기존 항목과 같은 일, 보상안·개인 사정은 안 적음 · '11-27 상담: 재고 관리 시스템·바코드 입출고·장기 미판매 재고 정리'(26분, 16:54 KST) → 루크 몫(미판매 재고 기준·수강생 안내·분석 코칭) 노션 새 항목 1건(11/30 P1 추정) · 11/28 녹음 없음(11/28 초월스토리 촬영 녹음 없음)</li>
    <li>11-27 녹음 없음(11/28 06:41 조회, 11/26~11/28 범위 0건 — 11/28 업로드분은 11/29에 반영) → 노션 새 항목 0건</li>
    <li>11-26 녹음 없음(11/27 06:41 조회, 11/25~11/27 범위 0건) → 노션 새 항목 0건</li>
    <li>11-25 녹음 없음(11/26 06:41 조회, 11/24~11/26 범위 1건 = 11/24 11초 메모, 11/25 반영 완료) → 노션 새 항목 0건</li>
    <li>11-24 녹음 1건(11/25 06:41 조회, 11/23~11/25 범위 1건): '2026-11-24 20:44:30'(11초, 20:44 KST — 루크 혼자 한 마디, 사업 내용 없음) → 노션 새 항목 0건</li>
    <li>11-22·11-23 녹음 없음(11/24 06:41 조회, 11/22~11/24 범위 0건) → 노션 새 항목 0건</li>
    <li>11-21·11-22 녹음 없음(11/23 06:41 조회, 11/21~11/23 범위 0건 · 11/22 매일 갱신 실행은 커밋 없음 — 이틀치 반영) → 노션 새 항목 0건</li>
    <li>11-20 녹음 2건(11/21 06:41 조회, 11/19~11/21 범위 6건 중 11/19 4건은 11/20 반영 완료): '11-20 상담 회의: 소싱 프로그램 사용·수익성 검증 및 환불 결정'(140분, 12:07 KST — 6기 수강생 한 분 + 강사·상담자: 접속 승인 약 2주 지연·역마진 반복·수강 지속/환불 고민) → 강사·상담자 Action Item 노션 새 항목 3건(원격 설치 코칭+주 1회 점검 11/24 P1 · 11/27 환불 여부 논의+강의업체 환불 규정·정산 일정 확인 11/27 P1 · 가입 승인·상담 요청 확인 주기 11/30 P1 추정) — 앞부분 사업장 방문자 응대 건은 내용이 불분명해 넣지 않음, 안내 수치(등록 건당 약 200원·최소 마진 1,000원)는 안내 추정치 · '11-20 상담: 이커머스·물류 사업 방향과 운영 개선'(70분, 14:41 KST — 물류 업무를 맡은 팀원으로 보이는 분과 상담) → 물류 고객 수·물량·수익 구조 정리는 기존 항목(물류 비용 산정 11/23 · [결정 필요] 물류 수익 구조)과 같은 일, 개인 목표·급여·재정 예시는 싣지 않음 → 새 항목 0건 → 합계 노션 새 항목 3건</li>
    <li>11-19 녹음 4건(11/20 06:41 조회, 11/18~11/20 범위 9건 중 11/18 5건은 11/19 반영 완료): '11-19 회의: 미용실 인테리어 공사·공간 구성·예산 및 일정'(65분, 15:03 KST) · '11-19 회의: 신규 살롱 공간 배치·인테리어 및 공사 일정'(42분, 16:08 KST) · '11-19 고객 상담: 미용 매장 공사업체 비교 및 선정'(6분, 16:50 KST) · '11-19 공사 조율 회의: 살롱 공간 배치·마감·개점 일정'(75분, 17:05 KST) — 모두 키티티 토탈샵 인테리어(지영 원장 + 업체 2곳), '원장(대표)·점주' 실행 항목을 지영·루크 몫으로 묶어 노션 새 항목 3건(견적 전 결정 사항 11/25 P0 · 업체 선정 11/27 P0 · 일정안+현장 확인 11/30 P1, 기한 추정) · 인테리어 업체 몫(견적·도면·3D·마감재 대안)은 넣지 않음 · 공사 금액·지급 비율·차량 검사 통화는 적지 않음 → 노션 새 항목 3건</li>
    <li>11-18 녹음 5건(11/19 06:41 조회, 11/17~11/19 범위 9건 중 11/17 4건은 11/18 반영 완료): '메이븐 11-18 사업 운영 회의: 3PL 물류·인력·마케팅 전략'(129분, 18:00 KST, 3인 — Speaker 1=메이브님·Speaker 3=루크) → 루크·회사 몫 후속 조치 묶어 노션 새 항목 2건(물류 비용 산정 기준 11/23 P0 · 메이븐 브랜드 바이럴 11/23 P1, 기한·담당 추정) · 네이버 정산 보류·세무 자료는 메이브님 몫, 개인 관계·주택·급여 내용은 어디에도 적지 않음 · '11-18 회의: 모집 캠페인 영상·광고 및 쇼츠 운영'(37분, 13:31 KST — 스월백 PD·민트·루크) → 담당 없는 일정·예산 확정 → 노션 새 항목 1건(11/22 P0), PD·민트 몫은 허브에만 · '박태경 원크루' 2건(15:14 60분 · 16:14 35분) → 상담자·강사 할 일 노션 새 항목 2건(11/27 P1) · '좋아하는 사람'(3분, 개인 — 읽지 않음) → 노션 새 항목 5건</li>
    <li>11-17 녹음 4건(11/18 06:41 조회, 11/16~11/18 범위 10건 중 11/16 6건은 11/17 반영 완료): '11-17 회의: 계단 앞 난간 디스플레이 설치 및 매장 안내 구성'(1분, 19:33 KST — 토탈샵 계단 앞 어닝 대신 난간 높이 모니터 + 메뉴판·시술표, 최종안·담당·예산 미정) → 노션 새 항목 1건(12/31 P2 추정) · '11-17 고객 상담: 사업장 이전 인테리어 보증자금 신청 및 심사'(3분, 17:18 KST)·'11-17 고객 상담: 미용실 확장 정책자금·인테리어 자금 확보'(8분, 16:23 KST) — 토탈샵 확장 자금 상담 전화, 자금·대출 내용이라 노션·대시보드에 적지 않음(노션에 같은 날 채팅이 등록한 보증부 대출 신청 항목이 이미 있음) · '11-17 강의: 온라인 위탁판매·사입과 상품 운영 전략'(103분, 12:42 KST — 강의라 루크 Action Item 없음) → 노션 새 항목 1건</li>
    <li>11-16 녹음 6건 · 11-15 녹음 없음(11/17 06:41 조회, 11/15~11/17 범위 6건): '초월스토리 피디님'(9분, 23:09 KST — 11/28 촬영 기획) → 노션 새 항목 2건(출연자 일정 11/21 P0 추정 · 장소·시연·수치 11/28 P1) · '11-16 사업 운영 현안과 파트너십·고객 대응 논의'(18분, 13:43 KST — Speaker 2=루크, 4인 대화) → 루크 Action Item 3건 중 노션 새 항목 2건(인베이더 계약 종료 통보 11/16 P0 · 외부 플랫폼 사전 통화·미팅 11/30 P1 추정) — 상대 파트너 몫(6개 채널 촬영 이전·수강생 민원)은 제외 · '11-16 네이버 스마트스토어 카탈로그 소싱·꼬리물기 전략 코칭 요약'(69분, 12:33 KST — 1:1 코칭, 화자 2=루크) → 코치·코치진 Action Item 노션 새 항목 1건(다음 미팅 11/24 P1 추정) · '좋아하는 사람' 3건(개인 — 읽지 않음)</li>
    <li>11-14 녹음 1건·11-15 녹음 없음(11/16 06:41 조회, 11/13~11/16 범위 2건): '11-14 운영 회의: 4개 미용 사업장 분리·상표·정산 체계'(24분, 00:22 KST — 키티티 토탈샵) → 작업 계획 1·3·4·5번은 11/15 실행이 노션 새 항목 4건으로 등록(사업장 4개 분리 11/15 P0 · 전화 환경·예약·고객 관리·결제·정산 체계 11/30 P1 추정), 2번 상표권 범위 검토는 11/14 채팅 [결정]('키티티' 문자상표 4건)으로 정리됨 → 11/16 새 항목 0건 · '11-13 강의: 온라인 판매 운영·상품 소싱·주문 및 반품 관리'(4시간 6분, 6기 3주차 강의 — 과제는 수강생 몫이라 새 항목 없음)</li>
    <li>11-13 녹음 없음(11/14 06:41 조회, 11/12~11/14 범위 2건 = 11/12 녹음 2건, 11/13에 반영 완료) → 노션 새 항목 0건</li>
    <li>11-12 녹음 2건(11/13 06:41 조회, 11/11~11/13 범위 4건 중 11/11 2건은 11/12 반영 완료): '11-12 뷰티 토탈샵 확장 및 세무·노무 상담 요약'(134분, 14:16 KST — 11/12 14:00 세무사 미팅, 지영 원장 토탈샵 건 중심 · 루크 동석) → 요약 '대표' Action Item 6건 중 지영 원장·루크 서포트 몫을 묶어 노션 새 항목 3건(11/30 P1, 기한 추정 — 사업자 분리 서류 · 인테리어 세금계산서·과세유형 · 근로/프리랜서 계약서+지출 구분 · 정부 지원 확인은 기존 항목과 같은 일) · 세무대리인 몫 4건·공사비 금액·급여·개인 일정은 싣지 않음 · '11-12 인테리어 자금 확보를 위한 지인 지원과 금융 대출 비교'(58초, 개인 재정 메모라 싣지 않음) → 노션 새 항목 3건</li>
    <li>11-11 녹음 2건(11/12 06:41 조회, 11/10~11/12 범위 5건 중 11/10 3건은 11/11 반영 완료): '11-11 물류 운영 표준화와 총괄 책임자의 역할 논의'(77분, 10:54 KST — 루크와 물류 총괄을 맡을 분(요약 '대표님', 디노님으로 추정·확인 필요)의 역할 논의) → 회사 몫 Action Item 2건 노션 새 항목(현장 검증 → 11/17 역할 조율 P0 · 창고·전산 단순화 11/30 P1 추정), 기존 전체 회의 소집 항목 기한 11/20 → 11/17(화)로 수정 · 리나님 거취·급여·감정 관리 조언·대인 관계 내용은 적지 않음 · '2026-11-11 10:26:17'(26초, 루크 메모 — 가을님 강의 제작 자료: 프로필 사진·촬영 일정·상세페이지 자료) → 노션 새 항목 1건(11/15 P0 추정) → 노션 새 항목 3건</li>
    <li>11-10 녹음 3건(11/11 06:41 조회, 11/9~11/11 범위 5건 중 11/9 밤 메모 2건은 11/10 반영 완료): '11-10 이커머스 소싱·판매 진입 상담 및 실행 방향'(30분, 13:02 KST — 신규 상담 한 분, 유료 등록 전 무료 자료로 소싱·등록 실행 후 재상담 · 강사 Action Item 1건 → 노션 새 항목 11/30 P2 추정, 상담자 개인 사정은 적지 않음) · '11-10 운영 회의: 물류 안정화·재고 관리·강의 런칭'(70분, 16:14 KST, 4명 — 금융상품 모델 진행 안 함 · 라이트 구독 검토 · 디노님 물류 전담 · 갤럭시 탭 2대 오배송 · 입고 리스트 기준 · 복수 플랫폼 배치 · 11/9 카메라 8대 촬영 언급) → 루크·회사 몫 후속 조치 6건 노션 새 항목(오배송 반송 11/12 P0 · 디노님 인계 11/15 P0 · 재고조사·입고 리스트·복수 플랫폼 11/30 P1), 계약 해지·리나님 역할·강사 촬영·녹음본 확인은 기존 항목과 같아 허브에만 · '11-10 물류 운영 현안 진단 및 업무 프로세스 개선 협의'(74분, 17:36 KST — Speaker 1 루크·Speaker 2 물류 담당자) → 루크 Action Item 2건 노션 새 항목(전체 회의 소집 11/20 P0 추정 · 물류 센터 견학 11/30 P1), 담당자 몫·급여 체계는 적지 않음 → 노션 새 항목 8건</li>
    <li>11-09 녹음 2건(11/10 06:41 조회, 11/8~11/10 범위 2건 · 11/8 녹음 없음): '2026-11-10 00:16:15'(20초, 예약 시점 메모)·'11-10 논의: 프라이빗 검색과 가격 알고리즘'(30초, 반복 검색 시 가격 상승 메모) — 둘 다 00:16 KST 개인 메모, 실행 항목 없음 → 노션 새 항목 0건</li>
    <li>11-07 녹음 1건(11/9 06:41 조회, 11/7~11/9 범위 1건 · 11/8 녹음 없음): '11-07 일정 조율 회의'(81초, 18:45 KST) — 사업 항목 2건만 반영(세무사 미팅 11/12 · 화장품 제품 업체·헤어 기기 미팅 11/19 → 노션 새 항목 2건, 기한은 녹음 날짜 그대로, 안건·업체명은 녹음에 없음) · 개인 일정은 적지 않음</li>
    <li>11-07 녹음 없음(11/8 06:41 조회, 11/6~11/8 범위 6건 = 11/6 녹음, 11/7에 반영 완료) → 노션 새 항목 0건</li>
    <li>11-06 녹음 7건(11/7 06:41 조회, 11/5~11/7 범위 8건 중 11/5 1건은 11/6 반영 완료): '11-06 상담: 네이버 스마트스토어 부업 창업 기초 세팅 및 멘토링'(72분, 12:23 KST — 신규 상담 수강생 한 분: 월 50만 부업 목표 · 사업자등록 신청·스마트스토어 개설·계정 인증·IP 등록 진행, 상품 등록 없음 · 통신판매업 신고는 11/9 주간 · 2차 상담 일요일경) → 멘토 몫 2건 노션 새 항목(11/7·11/9, 기한 추정), 수강생 몫(녹화 시청·사업자등록 확인)은 넣지 않음, 개인 사정은 안 씀 · 심○○ 대표님 mvoip 통화 4건(59·44·10·5분, 09:36~11:30 KST — 소분 포장 규정·마진 엑셀·묶음 옵션·네이버 50% 가격 제한 대응·식품 꼬리물기 소싱 실습·통조림 후보) → 대표님 몫은 새 항목 없음, Speaker 2·강사(루크) 몫 2건 노션 새 항목(프로그램 묶음 옵션·깜빡임 11/6 P0 · 시연+엑셀 등록 확인 11/10 P1) · '2026-11-06 19:03:59'(313분 — 6기 2주차 강의로 추정, AI 노트 없음, 읽지 않음) · '좋아하는 사람'(7분)은 개인 녹음이라 읽지 않음</li>
    <li>11-05 녹음 1건(11/6 06:41 조회, 11/4~11/6 범위 8건 중 11/4 7건은 11/5 반영 완료): '11-05 목요일 — 박○○ 대표님 미팅 (업무 블록 넣지 않기)'(123분, 11:17 KST 시작 — 신규 교육 플랫폼 운영자와 미팅, 화자 2 = 루크·화자 3 = 상대: 인베이더 12월 이후 불확실 → 신규 플랫폼 구상(구축·심사 약 3주, 1월 안 조율 중) · 수강생 단톡방 활용 무료 챌린지·멤버십 모델 · 마켓별 운영 관찰 · 인력·물류 효율화 · 강사 육성). 11/5 저녁 채팅이 노션에 [결정] 1건+새 항목 4건(프로젝트 '강의업체 이전')을 이미 등록 → 요약 '후속 조치'의 화자 2(루크) 몫 2건만 노션 새 항목(11/7·11/15, 기한 추정), 화자 3 몫 2건은 넣지 않음 · 후반 개인 대화·이동 중 대화는 읽지 않음</li>
    <li>11-04 녹음 7건(11/5 06:41 조회, 11/3~11/5 범위 14건 중 11/3 7건은 11/4 반영 완료): '11-04 기획 회의: 유튜브 신규 채널 개설 및 다마고치 프로젝트 일정'(38분, 12:01 KST)·'[윤호PD님/민트님/루크님] 2차 회의'(9분, 12:41 KST — 청문회 콘셉트·면접관 4~5명 섭외·엑스트라 인당 15만) → 11/4 저녁 채팅이 노션·공유 회의록(meetings/)에 이미 반영, 새 항목 없음 · '[OneCrew] 최은봉 대표님'(30분, 14:30 KST — 해외직판 자금·인력 계획, 위수탁·정가품 소명 대응) → 과제는 대표님 몫, 새 항목 없음 · '박태경 원크루'(108분, 16:48 KST — 소싱 습관화·달바 정품 소명·리뉴얼 공지·강의 런칭 준비) → 강사 몫 3건 노션 새 항목(기한 추정) · '[OneCrew] 정복녀 대표님 찐초보 7기'(58분, 17:59 KST — 소싱 시간 확보·가을 대표님 3주 코칭 2명 선정·프로필 사진·소명자료) → 상담자(루크) 몫 3건 노션 새 항목(11/5 · 11/9·11/7 추정) · 1차 회의(14초)·'2026-11-04 12:00:33'(82초, 내용 없음)은 노트 없음 · 요약에 섞인 가정·건강·심리 사정은 어디에도 적지 않음</li>
    <li>11-03 녹음 7건(11/4 06:41 조회, 11/2~11/4 범위 15건 중 11/2 8건은 11/3 반영 완료): '11-03 회의: 물류 현장 실습 및 3PL 사업·창고 확장 계획'(40분, 17:36 KST — 3일 현장 실습 관찰 요령 · 물류 안정화 후 3PL 외부 고객·풀필먼트 · 수익 배분 기준 미정 · 2027 초 본사 서울 이전·창고 확장 · 이사 등재) → 노션 새 항목 2건(11/30 P1 · 2027-01-31 P2, 기한 추정) · '11-03 강의: 온라인 판매 상품 소싱과 가격 경쟁 전략'(179분, 21:31 KST — 시장 가격·수동 소싱·프로그램 설정·주문 처리, 1주차 11/3~8 → 2주차 11/9~15) → 강사 몫 2건 노션 새 항목(주소값 오류 수정 11/9 P0 · 수강 신청자 사전 확인 11/15 P1, 기한 추정) · '심○○ 대표님 11기'(118분, 16:58 KST — 1:1 컨설팅, 과제는 수강생 몫 · 11/6 보충 설명·11/10 후속 점검 일정만 반영, 개인 재정·건강 사정은 어디에도 적지 않음) · mvoip 1:1 코칭 3건(11:01 58분 · 12:30 69분 · 14:16 31분 — 재설치·소싱 프로그램·엑셀·자동등록 실습, 수강생 몫이라 노션 새 항목 없음, 수강생 가족·거주지 등 개인 정보는 싣지 않음) · '11-03 높은 기대와 근거 있는 전망'(37초, 메모 — Action Item 없음)</li>
    <li>11-02 녹음 7건(11/3 06:41 조회, 11/1~11/3 범위 9건 중 11/1 2건은 11/2 반영 완료): '돈벌쥐 조윤호 PD님'(44분, 17:47 KST — 퍼스널 브랜딩 채널 장기 방향·대행/RS 하이브리드, 신규 강의 프로젝트 촬영 인건비·턴키 RS, 수요일 줌·다음 주 대면 미팅) → 노션 새 항목 4건(기한 추정) · 수강생 1:1 세팅·코칭·재설치 상담 3건(29·50·29분)과 밤 1:1 컨설팅(117분)은 과제가 수강생 몫이라 노션 새 항목 없음, 안내 일정·공통 요청만 허브에 · 개인 대화 2건은 읽지 않음</li>
    <li>11-01 녹음 2건(11/2 06:41 조회, 10/31~11/2 범위 3건 중 10/31 회의는 11/1 반영 완료): '술자리: 일상 대화 및 음주 중 불만 표현'(8분, 개인 녹음이라 읽지 않음) · '2026-11-01 19:01:28'(4초, 노트 없음) → 노션 새 항목 0건</li>
    <li>10-31 녹음 1건(11/1 06:41 조회, 10/30~11/1 범위 2건 중 10/30 미팅은 10/31 반영 완료): '10-31 회의: 강의 런칭·커리큘럼 표준화, 프로그램 운영 정책, 스마트스토어·3PL 물류, 마케팅·출연자 운영, 패키징·가격 전략, 파트너십·정산 체계'(76분, 15:55 KST 시작 — 초월스토리 측과 가을 대표님 강사 런칭 회의, Speaker 1 = 루크). 작업 항목 중 초월스토리 측(마케팅·세일즈·콜링·블로그/카페/스레드) 몫은 빼고 루크·회사 측(교육기획·운영·IT·물류·'[Insert Name]') 몫 19건을 노션 새 항목으로(11/1·11/7은 요약 기재값, 나머지 기한은 추정). 설문으로 출연 수강생 2명 선발(11/4)은 기존 '성과자 섭외'(10/31) 항목과 같아 새로 만들지 않음. '뷰셀링'은 뷰셀님 12월 강의로 읽었으나 확인 필요. 개인 사정(가족·건강·거주지) 언급은 넣지 않음</li>
    <li>10-30 녹음 1건(10/31 06:41 조회, 10/29~10/31 범위): '스스로월100 미팅 : 민트님 : 돈벌쥐 PD님'(112분, 12:04 KST 시작 — 다마고치 콘셉트 신규 채널 프로젝트 기획: 네이버 운영·마진 룰, 모집·제작 운영, 타깃·브랜딩, 포맷·상금형 경쟁, 면접형 첫 에피소드, CRM 퍼널·에이전시 일정). 요약의 '핵심 이슈' 중 루크 몫 → 노션 새 항목 5건(기한은 정기 회의 매주 수 13시 기준 추정) · 네이버 운영 룰(저가 유입·꼬리물기 소싱·반사입)은 강의 내용이라 항목 없음 · 10/29 녹음 없음</li>
    <li>10-29 녹음 없음(10/30 06:41 조회, 10/28~10/30 범위 3건 = 10/28 녹음 3건, 10/29에 반영 완료) → 노션 새 항목 0건</li>
    <li>10-28 녹음 3건(10/29 06:41 조회, 10/27~10/29 범위): '[OneCrew] 정복녀 대표님 찐초보 7기' 2건(14:22 KST 12분 — 메인 스토어 이용 정지 예정 통보 소명·서브 스토어 상품 이전·프로그램 로그인 오류 원격 지원 / 14:56 32분 — 상품 등록 최적화·초월스토리 강의 준비·코칭 알바·채널 분산·매출 목표 1억) · '[OneCrew] 최은봉 대표님'(12:24 KST 24분 — 신규 사업자등록·소명 2건·일본 야구 유니폼 직판·업무 분장·회사소개서). Speaker 1=루크로 보고 루크 Action Item만 노션 새 항목 8건(정복녀 6 · 최은봉 2), 대표님 몫 과제는 넣지 않음 · 가을님 가능 시간대·마진·고정비 추산값은 싣지 않음</li>
    <li>10-27 녹음 1건(10/28 06:41 조회, 10/26~10/28 범위): '김종진 대표님 10기'(56분, 17:57 KST 시작 — 러닝 브랜드 디자인 콘셉트·페르소나·세일즈 코칭). 과제는 대표님 몫(강사를 고객으로 놓고 30만원 운동복 예약구매 설득 연습)이라 노션 새 항목 0건</li>
    <li>10-26 녹음 없음(10/27 06:41 조회, 10/25~10/27 범위 1건 = 10/25 라이브 본편, 10/26에 반영 완료) → 노션 새 항목 0건</li>
    <li>10-25 녹음 1건(10/26 06:41 조회, 10/24~10/26 범위): '10-25 특강: 스마트스토어 자동 후불 사입 및 무재고 창업 전략'(4시간 47분, 19:29 시작 — 6기 무료 라이브 본편). 강의 녹음이라 루크 담당 Action Item 없음(요약의 '과제/활동 제안'은 참석자 몫) → 노션 새 항목 0건. 라이브에서 안내한 정규 과정 일정(11/6 금 19시 시작·4주·선착순 약 30명·269만)은 허브에 기록, 참석·전환 숫자는 요약에 없음</li>
    <li>10-24 녹음 1건 추가(10/25 06:41 조회, 10/23~10/25 범위 12건 중 11건은 10/24 반영): '주간 촬영 메이크업·헤어 운영 및 보상 구조 고정화 계약 안'(72초 메모, 루크 혼자) → 노션 새 항목 2건(촬영 출장 계약 조건 문서화 · 헤어팀 보상안·2인 배치 손익 시뮬레이션, 기한 10/31은 추정). 요약의 역할 배정(@영업리드 등)은 AI가 붙인 것이라 전부 루크 담당으로 봄 · 급여·기준선 숫자는 노션 메모에만. 10-25 녹음 없음</li>
    <li>10-23~10-24 녹음 11건(10/24 06:41 조회, 10/22~10/24 범위): [인베이더 대표님 6기 라이브 피피티 장표 수정](33분) · 10-23 기획 회의 — 무료 라이브 강의 자료 개선(29분) · [OneCrew] 정복녀 대표님 찐초보 7기(45분) · 민트/다마고치 10-23 회의(22분) · 테라피님 인터뷰 준비 코칭(54분) · 민트님 프로젝트기획 협의 — 인베이더 지속 여부와 촬영·채널 운영 비용(21분) · 돈벌쥐 PD님 통화(15분) · 10-24 업무 회의 — 보고 체계·출고·재고(25분) · 10-24 회의 — 팀 내 갈등 공유·중재 절차(3분, 대인 관계·인사라 넣지 않음) · 상담: 부채 상환(개인, 읽지 않음) · F1 패널 토론(개인, 읽지 않음). 루크 담당 Action Item 중 노션에 없던 6건을 새로 등록(민트 주간 정기 회의 10/28 · 뷰셀님 측 기획사 미팅 11/10 · 초월스토리 촬영 일정 11/1 · 테라피님 CS 템플릿·세팅 10/31 · 물류 브리핑 10/27 · 물류 KPI 10/31, 기한은 노트 기재값·추정) — 나머지는 당일 클로드 대화가 이미 노션에 등록(10/23 새 항목 33건)</li>
    <li>10-22 녹음 3건(10/23 06:41 조회, 10/21~10/23 범위): '미팅: 샵 일정 확인 및 1시 30분 미용 재료 조율'(2분, 샵 일정 확인뿐이라 Action Item 없음) · 'HGV 타임셰어 체험 프로그램 고객 상담'(2시간 37분, '사업 외 개인'인 힐튼 설명회라 읽지 않음) · '2026-10-22 18:03:02'(2초, 노트 없음) → 노션 새 항목 0건</li>
    <li>10-21 녹음 4건(10/22 06:41 조회, 10/20~10/22 범위): 박태경 원크루 세션 2건(15:01 57분 · 16:03 51분) · [OneCrew] 최은봉 대표님(57분) · '10-21 엔진 3 — 거인의 도구공방'(6분, 내용 없음). 박태경 공동 Action Item 2건 → 노션 새 항목(성과 평가 10/27 · 공동 상품 찾기 10/28, 기한은 노트 기재값) · 대표님 과제(100개 등록 · 꾸준 판매 리스트 · 밥솥 링크)는 넣지 않음 · 최은봉 세션의 강사 Action Item(일본 직판 교육 내용 정리·전달)은 당일 노션 '일본직판 전자책 편입' 항목과 같은 일이라 새로 만들지 않음, 대표님 과제(주차별 실행 계획)는 제외</li>
    <li>10-20 녹음 없음(10/21 06:41 조회, 10/19~10/21 범위) — 10/19 녹음 3건은 10/20에 반영 완료</li>
    <li>10-19 녹음 3건(10/20 06:41 조회, 10/18~10/20 범위): 신정현 대표님 이커머스 확장·교육 고도화 회의(69분) · 인베이더 강의 기획 회의 — 강의 자료 개편·프로그램 데모(39분) · 뿌요 코칭 세션(3시간 38분, 개인 코칭이라 Action Item 반영 안 함). 당일 클로드 대화가 역직구 위너 시스템 4건(결정 1 포함)·고려대 거울 광고를 이미 노션에 등록 → 빠진 루크 담당 Action Item 10건만 새로 등록(신정현 회의 7건: 월요일 정기 라이브 10/26 · 인베이더 종료 공지 단톡방·금요일 택배비 할인·채용 공고 영상·핵심 인력 성과 기준 10/31 · 당일 직배송 테스트 11/30 · 박종혁 첫 출근 준비 10/21 / 기획 회의 3건: 최종 리허설·FAQ 문안 10/23 · 출연 수강생 연락 10/24 — 기획 회의의 Speaker 1은 루크로 추정, 리허설 일시 외 기한은 추정). 강사(Speaker 3)·뿌요(Speaker 3) 담당과 담당 미기재 항목은 넣지 않음</li>
    <li>10-18 녹음 4건(10/19 06:41 조회, 10/17~10/19 범위): 뷰티 토탈샵 오픈 준비 회의(20분) · 미용실 매장 인수 및 가오픈 준비 회의(59분) · 개업 준비: 미용·에스테틱 장비와 공간 구성(38분) · 뷰티 샵 운영 전략 및 연인 간 소통(75분, 사적 대화 부분은 읽지 않음) — 당일 클로드 대화가 이미 노션에 12건 등록(헤어 공급처·네일 세트·인스타 구조·발품·브랜딩·손익·투자·급여·권리금 부속 합의·[결정] 3건) → 빠진 루크 담당 Action Item 3건만 새로 등록(인테리어 업체 상담+실측 · 에스테틱·베드 기기 조사 · 페르소나 콘텐츠 기획, 기한 11/15 추정). 미배정 항목(샴푸대 점검·헤드스파 옵션·의자 천갈이·종이컵 주문)과 고객(지영 원장) 과제는 넣지 않음. 2초·16초 짜리 2건은 내용 없음</li>
    <li>10-17 녹음 없음(10/18 06:41 조회)</li>
    <li>10-16 녹음 8건(10/17 06:40 조회): 일십백천 수강생(소송 건, 익명) 10기 상담(29분) · 최보라·뿌요 물류 미팅(77분) · [OneCrew] 정복녀 대표님 찐초보 7기(30분) · [OneCrew] 최은봉 대표님(59분) · '좋아하는 사람' 4건(읽지 않음). 컨설팅 녹음의 고객(대표님) 과제는 넣지 않고 컨설턴트·공동 Action Item만 노션 새 항목 4건으로(정복녀 링크 전달 10/20·세션 10/23 · 최은봉 스토어 이관 지원 10/21 · 일십백천 수강생 다음 컨설팅 10/23 — 10/20은 추정). 물류 미팅 Action Item은 관리자·실무자 담당(루크 몫 없음)이라 넣지 않음 — 월요일(10/19) 적체 공동 정리·화요일까지 정상화 목표만 기록. 10-15·10-14 녹음 없음. 10-13 녹음: 박태경 원크루 6회차(90분) — 대표님 과제는 대표님 몫, 컨설턴트·공동 Action Item(다음 주 현장 작업 세션·7회차 점검)만 노션 새 항목 1건(기한 10/20은 추정). 10-12 녹음 2건: 2차 PPT 피드백/리허설(64분) — 실행·작업 계획 중 루크 몫을 노션 새 항목 1건으로(기한 10/24는 추정) · 법무사 상담(33분) — 사업자 서류 부분(재방문·사업자등록증 사본·정관·회의록 재작성)만 노션 새 항목 1건, 같은 녹음의 개인 법률 문제는 반영하지 않음</li>
    <li>10-08 녹음: 회의 3건(성북구 미용업 권리양수도 · 상가 임대차 계약 설명 · 임대차 계약 체결) — Action Item은 임차인(지영 원장)·양도인·중개 측 담당이라 노션에 새로 만든 항목 없음. 루크 담당 후속 2건(인테리어 승인 별첨 문서 · 특약 수정안 협상)은 당일 클로드 대화가 이미 노션에 등록. 계약 금액은 녹음 요약끼리 맞지 않는 숫자가 있어 페이지에 싣지 않음(확인 필요). '캐주얼 모임' 녹음과 제목 없는 28초 녹음은 읽지 않음</li>
    <li>10-07 녹음: 김종진 대표님 10기 코칭 · [OneCrew] 정복녀 대표님 7기 · [OneCrew] 최은봉 대표님 · 9/30 김종진 대표님 코칭(10/7 업로드) — 루크 담당 Action Item(조사 결과 검토 · 강사 런칭 지원 · 상담 요약 전달)은 당일 클로드 대화가 이미 노션에 등록해 새로 만든 항목 없음. '인터뷰: 리더십·샵 비전'과 '메모: 샵 매니저 역할·사무실 위치'는 담당·기한이 없는 메모라 넣지 않음(확인 필요). '일상 대화'와 개인 녹음 2건은 읽지 않음</li>
    <li>10-06 녹음 6건: 디노(김수민) 미팅 · 가격관리 프로그램 운용 실습 강의 · 메이븐(신정현) 15:00 회의 · 초월스토리 영상 촬영(자동화 시스템·성장 전략) · 메이븐/초월스토리 신규 강사 협업 회의 · 박태경 원크루 5회차 — 루크 담당 Action Item 대부분은 당일 클로드 대화에서 이미 노션에 등록돼 있었고, 빠져 있던 3건만 새로 등록(디노 토요일 평가 미팅 10/10 · 디노 전자책 지원 여부 10/17 · 돈블지PD 오프라인 사업 수익 구조화 — 이름·기한 확인 필요). 수강생·고객이 할 과제는 넣지 않음</li>
    <li>10-03 인터뷰: 네이버 온라인 셀러 운영과 자동화 판매 방식 (촬영) — Action Item 없음. 10/25(일) 저녁 무료 특강 안내만 확인(이미 일정에 있음). 촬영 뒤 개인 대화는 넣지 않음</li>
    <li>10-03 원크루 상담(홍○○ 대표님) — 후속 2건(리포트 링크 발송 10/4 · 재문의 확인 10/17)은 당일 클로드 대화에서 이미 노션에 등록돼 있어 일정에만 반영. AI 요약의 '해야 할 일' 8건은 담당이 적혀 있지 않은 제안 목록이라 새로 만들지 않음</li>
    <li>10-02 멘토링: 상품 소싱 및 온라인 판매 전략 — 루크 담당 Action Item 6건을 노션에 새로 등록 · 10-02 인터뷰 3건(온라인 셀러 멘토루크 · 스마트스토어 소자본 창업 · 강의·사업·성장 방식) — Action Item 없음, 무료 라이브 특강 일시(10/25 19:00)와 참석자 선물 언급만 반영</li>
    <li>09-30 박태경 원크루(2건) · 최은봉 대표님 · 정○○ 대표님 원크루 · 수강생 소장 대응 상담 — 컨설팅 Action Item 중 루크 담당분만 반영 (건강·개인사 제외)</li>
    <li>09-29 메이븐 — 신규 강의 플랫폼 사업 구상 및 전략 수립 회의 (19:16~20:11, 54분). <b>'본부장+초월스토리 강의 플랫폼' 녹음을 10/4에 다시 찾아본 결과 이 1건이 유일</b> — 8/15 이후 녹음 157건 전체에서 본부장·초이스토리·플랫폼 관련은 이것뿐이고, 혼자 정리한 녹음은 없음. 녹음 표기는 '초이스토리 PD'·'종혁 본부장'</li>
    <li>10-02 인터뷰: 멘토루크와 신정현의 강의·사업·성장 방식 — 인터뷰어는 <b>돈벌쥐 PD</b>(성북구 스튜디오·영상 촬영)로 '초이스토리 PD'와 다른 사람. 10/4에 이 녹음을 강의 플랫폼 모객 축 근거로 잠깐 반영했다가 루크 확인 후 되돌림. 강의 플랫폼 내용은 메이븐(신정현)님과의 대화만 사용</li>
    <li>09-29 하루를 4번 쓰는 법 (작업 슬롯 메모)</li>
    <li>09-28 회의 — AI 영상 제작 전략·신규 사이트·자동 등록 오류·소싱 재교육</li>
    <li>09-28 주간 회의 — 업무 프로세스 효율화 및 물류 시스템 안정화</li>
    <li>09-28 디노(김수민) 멘토링 · 09-07 관계 정리 상담 (개인사 제외)</li>
    <li>09-26 상담: 지영 — 정부지원사업 · 09-09 지영 확장 미팅/갈매 · 09-04 지영 뷰티 사업 현금흐름 회의</li>
    <li>09-17 [뿌요] 사업 운영 최적화 노트 · 09-11 상담: 최근영(뿌요) · 09-16 디노 번아웃 멘토링</li>
    <li>09-30 루크 구두 — 개발자 등록 최우선, 플랫폼 3자 역할(PD 모객 / 본부장 락인 / 루크·메이브님 플레이어) · 개발자 등록 비용은 Apple·Google·Microsoft 공식 페이지 확인</li>
    <li>09-10 박태경 원크루 1회차 · 09-16 최은봉 원크루 · 09-27 김종진 대표 멘토링 · 09-25 특강(순수익 300만원 시간 운영·사입)</li>
  </ul>
  <h3>클로드 대화</h3>
  <ul>
    <li>1년 내 10억 수익 달성을 위한 사업 전략 컨설팅 (7월)</li>
    <li>온라인 부업 수익 모델 전략 상담 (8/29) · 9월 수익 전략 (9/15, 9/17)</li>
    <li>추석 특강 후 원크루 전환 전략 (9/17~26) · 오픈채팅 문의 답변 다듬기 (9/26)</li>
    <li>디노 인스타+AI 사업 빌드업 (9/28) · 뷰셀 10분 대본 빌드업 (9/29)</li>
  </ul>
  <h3>노션 '루크 액션보드'</h3>
  <ul><li>전체 항목의 할 일·기한·상태·[결정] (1/2 06:41 조회). 미완료·기한 있는 항목은 일정에, 최근 7일 새 항목은 우선순위에 반영. 목표가 '사업 외 개인'인 항목은 넣지 않음(상표권 제외)</li>
  <li>10/1 새로 만든 항목 9건: 박태경 대표님 지원 5건(플라우드 9/30), 사무실 임대료 정산·서울 이전 로드맵·트레이드 채널·'하루를 4번 쓰는 법' 영상(플라우드 9/29). 뒤 4건의 기한은 추정이라 '확인 필요'로 표시</li>
  <li>10/2 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 10/1에 노션에 새로 생긴 기한 항목 7건을 일정에 추가(상표 출원·키티티 사이트·지원사업 3건·전자책·수파베이스) · 최근 [결정]에 10/1 결정 2건 반영 · 플라우드는 10/1~10/2 새 녹음이 없어 노션에 새로 만든 항목 0건 (9/30 녹음의 루크 담당 Action Item은 이미 액션보드에 있음)</li>
  <li>10/3 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 10/2에 노션에 새로 생긴 기한 항목 9건을 일정에 추가(평생컨설팅 문의·상품소싱 시트·마진메이커·힐링디어스 본점·회식·키티티 피드백 2건·멘토루크 블로그·법인 결정) · 플라우드 10/2 녹음 4건에서 노션 새 항목 7건(소싱 멘토링 6건 + 무료 라이브 선물 준비 1건), 기한은 노트 기재값·추정이라 '확인 필요' · 최근 [결정]에 10/2 마진메이커 결정 반영 · 7일이 지난 진행 중 항목 3건은 '새 항목' 표시를 뗌</li>
  <li>10/4 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 10/3에 노션에 새로 생긴 기한 항목 2건을 일정에 추가(원크루 상담 리포트 링크 발송 10/4 · 재문의 확인 10/17) · 우선순위 '새 항목'에 4건 추가, 7일 지난 1건(셀수다 설치)은 일반 줄로 · 최근 [결정] 맨 위에 10/4 통합 보고 구조 · 플라우드 10/3 녹음 1건(원크루 상담)에서 노션 새 항목 0건 · 상황판 보고 피드: 어제 이후 새 보고 0건(피드의 2건은 9/30·10/1자이고 노션에 이미 완료로 있음), 막힘 0건</li>
  <li>10/5 갱신: 일정에 있던 항목 중 완료로 바뀐 것 1건(윤지영 원장 개업연월일 확인) 제거 · 10/4~10/5에 노션에 새로 생긴 기한 항목 27건을 일정에 추가(6기 무료 라이브 준비 4건 · 키티티 AI 뷰티 플랫폼 15건 · 헤메네일 5건 · 맥북 교체 · Vercel Pro 결정 · 원크루 사이트 4단계) · 우선순위 '새 항목'에서 완료 2건(카카오맵 JS키·개업연월일 확인) 빼고 새 묶음 10줄 추가 · 최근 [결정] 6개를 10/4~10/5 결정으로 교체 · 무료 라이브 날짜 10/25는 10/4 [결정]으로 확정 표시(시간·신청 링크는 확인 필요) · 플라우드 10/3 인터뷰 녹음 1건에서 노션 새 항목 0건 · 상황판: 노션 [보고] 5건 중 1건(메이크업헬퍼 AI 기술 5가지 제안)을 피드에 새로 옮김 — 나머지 4건은 클로드 코드가 이미 직접 올린 보고와 같은 일이라 그대로 둠 · 허브 맨 위에 [결정 필요] 2건(헤메네일 카카오 미등록 매장 순위 · 키티티 정부지원 방식). 피드의 '막힘' 중 키티티 도메인 구매·원크루 Supabase 한도는 뒤이은 완료 보고·노션 [결정]으로 해결된 것으로 확인돼 올리지 않음</li>
  <li>10/6 갱신: 일정에 있던 항목 중 완료로 바뀐 것 5건 제거(헤메네일 [결정 필요] 3건 — 카카오 전화번호 표시·상가정보 대조·가격 최신화 / Apps Script 권한 승인은 예약 작업으로 대체돼 불필요 / 영업 확인 목록 월간 갱신은 예약 작업으로 자동화) · 10/5에 노션에 새로 생긴 기한 항목 4건을 일정에 추가(매장 대청소 입회·검수 10/5 · 키티티 계약 10/8 · 멘토루크 파인더 네이버 쇼핑 API 종료 대응 10/31 · 원크루 라운지 첫 자료 10/31) · 우선순위 '새 항목'에 9줄 추가, 7일 지난 5건(9/28 등록분)은 일반 줄로 · 최근 [결정] 6개를 10/5 결정으로 교체 · 노션 [보고] 6건 중 새로 옮긴 것 0건('2027 정부지원사업 리스트'는 클로드 코드가 이미 직접 올린 보고와 같은 일) · 허브 맨 위 [결정 필요] 4건(10/5 '막힘' 보고 2건 추가: 키티티 AI 상담 OpenAI 키·루크 툴박스 도구 판매 조건) · 플라우드 10/4~10/6 새 녹음 없음 → 노션에 새로 만든 항목 0건</li></ul>
  <li>10/7 갱신: 일정에 있던 항목 중 완료로 바뀐 것 1건 제거(초이스토리 PD 화상 미팅) · 10/6~10/7 새벽에 노션에 새로 생긴 기한 항목 90건을 일정에 추가(법인 정리·사업장 이전 22건 · 초월스토리 강사 협업 13건 · 메이브님 공동 액션·셀수다 구독·인베이더 종료 대비·디노 리부트·창고형 매장·원크루 자료실 등) · 밤사이 다른 세션이 노션 링크 없이 넣어 둔 법인 일정 10줄은 같은 노션 항목으로 교체 · 목표가 '사업 외 개인'인 1건과 상태가 '시작 전'인 [결정] 1건은 넣지 않음 · 우선순위 '새 항목'에 32줄 추가, 9/29 등록 4건은 일반 줄로 · 최근 [결정] 6개 교체 · 플라우드 10/6 녹음 6건에서 노션 새 항목 3건 · 허브 [결정 필요]에 루크 툴박스 결제·원크루 자동 배포 2건 추가 · 유니버스 접수함 열린 이슈 0건</li>
  <li>10/8 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 10/7~10/8 새벽에 노션에 새로 생긴 기한 항목 23건을 일정에 추가(가을 대표님 강사 제안·런칭 준비 · 김종진 대표님 코칭 4건 · 최은봉 대표님 4건 · 사업 구조화 페이지 저장소 4건 · 지영 원장 빌드업 페이지 · 구리세무서 전화 등) · 다른 세션이 넣은 노션 링크 없는 법인 일정 11줄은 같은 일의 노션 항목으로 교체 · 우선순위 '새 항목'에 15줄 추가, 9/30 등록 16줄은 일반 줄로 · 최근 [결정]에 김종진 대표님 결정 3건 반영 · 플라우드 10/7 녹음에서 새로 만든 노션 항목 없음 · 상황판 새 '막힘' 없음, 허브에 [결정 필요] 1건(사업 구조화 페이지 저장소 만들기) 추가 · 사업 유니버스 접수 이슈 0건</li>
  <li>10/9 갱신: 일정에 있던 항목 중 완료로 바뀐 것 1건 제거(초월스토리 파일럿 강사 선정) · 법무사 항목은 노션에서 '선정·위임 10/12'로 바뀌어 기한·제목 수정 · 10/8에 노션에 새로 생긴 기한 항목 11건을 일정에 추가(힐링디어스 법인 등기 3건 10/9 · 키티티 토탈샵 2건 10/11 · 초월스토리 강사 협업 6건 10/22·10/31) · 우선순위 '새 항목'에 5줄 추가, 10/1 등록 6줄은 일반 줄로 · 최근 [결정]에 10/8 결정 2건(4분기 내부 방향 · 법무사 위임) 반영 · 플라우드 10/8 녹음 3건(토탈샵 계약)에서 새로 만든 노션 항목 없음 · 상황판: 10/8자 보고 9건 모두 완료·1차 완료, 새 '막힘' 없음 — 허브 [결정 필요] 7건 그대로 · 노션 [보고] 6건 중 새로 옮긴 것 0건 · 사업 유니버스 접수 이슈 0건</li>

  <li>10/10 갱신: 일정에 있던 항목 중 완료로 바뀐 것 2건 제거([결정] 사업목적 41개 확정 · [결정] 수권주식 200주 → 100,000주) · 노션에서 기한이 바뀐 3건 수정(변경등기 제출 10/15 → 10/16 · 한 신청서로 묶기 10/8 → 10/12 · 본점이전 등기·사업자등록 정정 10/2 → 10/15) · 10/9에 노션에 새로 생긴 기한 항목 12건을 일정에 추가(변경등기 10건 10/9·10/12·10/31 · 박종혁 본부장 협업 2건 10/14·10/16) · 플라우드 10/9 박종혁 본부장 회의 녹음에서 노션 새 항목 3건(좌석·온보딩 10/19 · 유튜브 전략 재구성 10/31 · 소싱 자동화·위탁 물류 11/30 — 기한은 모두 추정) · 우선순위 '새 항목'에 8줄 추가, 10/2 등록 12줄은 일반 줄로 · 최근 [결정]에 10/9 결정 3건(대표이사 선임 · 정관 전부개정 · 본점 이전일 10/2) 반영 · 상황판: 10/9자 보고 10건(완료 9 · 진행 중 1)과 10/10자 1건, 새 '막힘' 없음 — 허브 [결정 필요] 7건 그대로 · 노션 [보고] 6건 중 새로 옮긴 것 0건 · 사업 유니버스 접수 이슈 0건</li>
  <li>10/12 갱신(10/11 갱신 기록은 없음): 일정에 있던 항목 중 완료로 바뀐 것 1건 제거(키티티 계약 10/8) · 노션에서 제목이 바뀐 1건 수정(박종혁 본부장 협업 — 다섯 칸 → 10월에 정할 세 칸, 기한 10/16 그대로) · 10/10~10/11에 노션에 새로 생긴 기한 항목은 모두 '사업 외 개인'이라 일정에 넣지 않음 · 플라우드 10/11 녹음(키티티 사이트 피드백)에서 노션 새 항목 2건(웨딩 페이지 문구 다시 쓰기 · AI 가상 메이크업 '가상 체험' 재설계, 기한 10/31은 추정)을 만들어 일정에 추가 — 같은 녹음의 개인 용무는 반영하지 않음 · 플라우드 10/10 메모(미용업 무료 정산 프로그램 구상)는 담당·기한이 없어 노션에 넣지 않음 · 우선순위 '새 항목'에 4줄 추가(일십백천 강의실 아임웹 로그인 · 키티티 검색 등록 · 키티티 사이트 피드백 2건 · 수익화전략 숫자 확인), 10/3·10/4 등록 11줄은 일반 줄로, 완료된 2줄(키티티 계약 · 수익화전략 02~10번 주제 확정) 제거 · 최근 [결정]에 10/10·10/11 결정 2건(수익화전략 주제 확정 · 18·24번 성과 예시) 반영 · 상황판: 노션 [보고] 10건 중 새로 옮긴 것 4건(지영 학술지 논문 발표 가이드 4건, 모두 완료) · 10/10~10/11자 직접 보고 19건(완료 17 · 판단 대기 2 — 둘 다 이후 루크 확인·[결정]으로 정리됨), 새 '막힘' 없음 — 허브 [결정 필요] 7건 그대로 · 사업 유니버스 접수 이슈 0건</li>
  <li>10/14 갱신(10/13 갱신 기록은 없음): 일정에 있던 항목 중 완료로 바뀐 것 2건 제거(법무사 선정·위임 10/12 · 신정현 대표님 인감 신고 확인+서류 3종 수령 10/12) · 노션에서 기한·제목이 바뀐 1건 수정(등기 서류 — 루크 확정 4가지·출력·날인 10/9 → 전부 출력 완료, 법무사 통화 뒤 날인·접수 10/16) · 10/13에 노션에 새로 생긴 기한 항목 3건을 일정에 추가(아임웹 자동결제 환불 10/18 · 부가세 2기 예정분 10/26 · 종소세 중간예납 11/30) · 10/12~10/13 새 항목 중 기한 없는 아임웹·일십백천 사이트 6건은 우선순위에만 · 플라우드 10/12~10/13 녹음 3건에서 노션 새 항목 3건(박태경 현장 세션 10/20 · 라이브 PPT 2차 피드백 반영 10/24 · 법무사 상담 후속 10/16 — 앞 둘의 기한은 추정)을 만들어 일정에 추가 · 우선순위 '새 항목'에 7줄 추가, 10/5·10/6 등록 28줄은 일반 줄로 · 최근 [결정]은 새 결정이 없어 그대로 · 허브: 등기 줄을 10/12 완료분 반영해 고치고 아임웹 정리 줄 추가, [결정 필요] 7건 그대로 · 상황판: 노션 [보고] 10건 중 새로 옮긴 것 0건 · 10/13자 직접 보고 5건(모두 완료), 새 '막힘' 없음 · 사업 유니버스 접수 이슈 0건</li>
  <li>10/15 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 노션에 새로 생긴 기한 항목은 10/14 2건 모두 '사업 외 개인'이라 일정에 넣지 않음 · 기한·제목이 바뀐 항목 없음 · 플라우드 10/13~10/14 녹음은 박태경 6회차 1건뿐이고 10/14 갱신에서 이미 반영 → 노션 새 항목 0건 · 우선순위 '새 항목' 창을 10/8~로 올려 10/6·10/7 등록 27줄은 일반 줄로(새 줄 없음) · 최근 [결정]은 새 결정이 없어 그대로(최신 10/11) · 허브: 박종혁 질문(10/14)은 기한 지남 표시, 4대보험 소재지 변경(10/15) 추가, 등기 카드 표기를 10/16으로 · 상황판: 노션 [보고] 11건 중 새로 옮긴 것 0건 · 10/14자 직접 보고 0건, 새 '막힘' 없음 — [결정 필요] 7건 그대로 · 사업 유니버스 접수 이슈 0건</li>
  <li>10/16 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 노션에 새로 생긴 항목은 10/14~10/15 2건 모두 '사업 외 개인'이라 일정·우선순위에 넣지 않음 · 기한·제목이 바뀐 항목 없음 · 플라우드 10/14~10/15 녹음 없음 → 노션 새 항목 0건 · 우선순위 '새 항목' 창을 10/9~로 올려 10/8 등록 6줄은 일반 줄로(새 줄 없음) · 최근 [결정]은 새 결정이 없어 그대로(최신 10/11) · 허브: 등기 제출·박종혁 세 칸을 '10/16 오늘'로, 4대보험 소재지 변경(10/15)은 기한 지남 표시 · 상황판: 노션 [보고] 11건 중 새로 옮긴 것 0건 · 10/15자 직접 보고 0건, 새 '막힘' 없음 — [결정 필요] 7건 그대로 · 사업 유니버스 접수 이슈 0건</li>
  <li>10/17 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 10/16에 노션에 새로 생긴 항목 22건 중 기한 있는 사업 항목 10건을 일정에 추가(지영 서포트 운영 6건 · 키티티 토탈샵 계약 후속 2건 · 최은봉 7회차 자료 10/18 · 최은봉 당근 광고 10/31) — '사업 외 개인' 10건(데이트·힐튼 설명회·대여·글램핑 등)과 기한·P 없는 1건은 넣지 않음 · 기한·제목이 바뀐 항목 없음 · 플라우드 10/16 녹음 4건에서 노션 새 항목 4건(정복녀 링크 전달 10/20·세션 10/23 · 최은봉 스토어 이관 지원 10/21 · 일십백천 수강생 다음 컨설팅 10/23) → 일정 402 → 416 · 우선순위 '새 항목' 창을 10/10~로 올려 10/9 등록 5줄은 일반 줄로, 새 줄 7개 추가 · 최근 [결정]에 10/16 '지영 서포트 모드 전환' 추가 · 허브: 변경등기 제출·박종혁 세 칸(10/16)은 기한 지남 표시, 원크루 두 대표님 이번 주 항목 추가, 무료 라이브 D-8 · 상황판: 노션 [보고] 11건 중 새로 옮긴 것 0건 · 10/16자 직접 보고(원크루 새 회차 세 건) 1건은 다른 세션이 push · 새 '막힘' 없음 — [결정 필요] 7건 그대로 · 사업 유니버스 접수 이슈 0건</li>
  <li>10/18 갱신: 일정에 있던 항목 중 완료로 바뀐 것 1건 제거(변경등기 제출 10/16 — 허브·우선순위 줄은 남은 사업자등록 정정신고로 바꿈) · 노션에서 기한이 바뀐 1건 수정(사업자등록 정정신고 10/16 → 10/23) · 10/17에 노션에 새로 생긴 항목 20건 중 기한 있는 사업 항목 7건을 일정에 추가(식스 엔진 7건 — 1주 목표 10/25 · 객단가 확정 10/24 · 500명 자산 확인 10/24 · 전자책+독서 10/31 · 500명 고가 전환 10/31 · 1달 목표 11/17 · 1분기 실측 2027-01-31) · '사업 외 개인' 7건(데이트·여행)·기한 없는 4건(심화 자료 숫자 확인은 우선순위에만)·완료 6건은 넣지 않음 · 최근 [결정]에 10/17 2건(식스 엔진 체계 · 도구공방 기본 사이트) 추가 · 우선순위 새 항목 창 10/11~, 10/10 등록 2줄은 일반 줄로 · 플라우드 10/17~10/18 녹음 없음 · 노션 [보고] 새 이관 0건 · 유니버스 이슈 0건</li>
  <li>10/19 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 10/18에 노션에 새로 생긴 항목 22건 중 기한 있는 미완료 사업 항목 12건을 일정에 추가(박종혁 합류 첫 미팅 10/21 · 일십백천 컨설팅 질문 10/23 · 주간 고정 일정·인스타 계정 구조·헤어 공급처 결정·권리금 부속 합의 10/25 · 네일 세트 비교표 10/31 · 브랜딩 초안 11/15 · 주말 발품 11/22 · 전원 직원 손익·초기 투자 재계산·급여 기준 11/30) · 플라우드 10/18 녹음 Action Item 3건 노션 신규 등록 후 일정 추가(11/15 추정) · 완료 6건([결정] 4건 · 영업 자료 · 헤어 공급처 페이지 발행)·기한 없는 4건은 일정 제외 · 우선순위 새 항목 창 10/12~(10/11 등록 3줄은 일반 줄로), 새 묶음 5줄(P0 식스 엔진 주간 배치 · P0 토탈샵 이번 주 · P1 토탈샵 11월 · P1 일십백천 후속 · P1 원크루 영업 자료 숫자) · 최근 [결정]에 10/18 4건, 10/16·10/11 2건 빠짐 · 허브: P0 제목 ~10/25, 토탈샵 이번 주 항목 신설, 식스 엔진 줄에 합류일 10/21 확정 반영, 무료 라이브 D-6 · 상황판: 노션 [보고] 새 이관 0건(10/10 이후 새 [보고] 없음), 새 막힘 0 · 유니버스 이슈 0건</li>
  <li>10/20 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/19에 노션에 새로 생긴 항목 11건 중 기한 있는 미완료 사업 항목 3건을 일정에 추가(역직구 첫 판매 마켓 결정 10/25 · 파일럿 SKU 선정 11/16 · 수동 파일럿 11/30) — [결정] 1건·완료 개발 보고 4건·기한 없는 2건(고려대 거울 광고는 우선순위에만, 뽀요·디노님 가입은 P 없음)은 일정 제외 · 플라우드 10/19 녹음 3건에서 노션 새 항목 10건 → 일정 437 → 450 · 우선순위 새 항목 창 10/13~(10/12 등록 1줄은 일반 줄로), 새 묶음 5줄(P0 역직구·라이브 기획 후속·박종혁 첫 출근 / P1 거울 광고·신정현 회의 루크 몫) · 최근 [결정]에 10/19 역직구 운영 원칙 추가, 10/17 식스 엔진 체계 빠짐 · 허브: 역직구 이번 주 항목 신설, 무료 라이브 줄에 10/23 리허설·FAQ·출연 수강생 연락 반영, 박종혁 줄에 10/21 출근 준비, 무료 라이브 D-5 · 상황판: 노션 [보고] 새 이관 0건(10/10 이후 새 [보고] 없음), 새 막힘 0 — 10/19 다른 세션 직접 보고 4건(운송장 읽기·로그인 도와주기·운영자 승인제) · 유니버스 이슈 0건</li>
  <li>10/21 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/20에 노션에 새로 생긴 항목은 완료 보고 3건(추석특강 열기 · 배송지연 클레임 수강생 자료 · 명단 일괄 적용 — 클로드 코드가 상황판에 직접 push, 기한 없음)뿐이라 일정 변동 없음(450건 유지) · 플라우드 10/20 녹음 없음 · 노션 [보고] 새 이관 0건 · 유니버스 이슈 0건 · 우선순위 새 항목 창 10/14~(10/13 등록 4줄 — 아임웹 정리·부가세 예정신고·강의실 영상 주소·종소세 중간예납 — 은 일반 줄로) · 허브 무료 라이브 D-4, 박종혁 본부장 합류 미팅·첫 출근 당일 표기</li>
  <li>10/22 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/21에 노션에 새로 생긴 항목 33건 중 기한 있는 미완료 사업 항목 9건을 일정에 추가(민트(박종혁) 계약 관련 6건 — CAC 확정·계약서 초안·계정 법인 명의·요약본·입력 폼 10/21, 네 가지 회신 10/23, 용역비 1회차 11/20 · 맥 배포 대기 2건 10/31) · 기한 없는 11건(전략 재점검 6건·변호사 검토·최종본·지메일 커넥터·아이디어 점검 2건)은 우선순위 새 항목에만 · 완료 9건([결정] 2건·원크루 책장·박태경 7회차 3건·식품값 전자책·글 쓰는 법·예약시스템)과 P 없는 2건(위수탁 계약서·카드뉴스)은 제외 · 플라우드 10/21 녹음 4건 → 박태경 공동 Action Item 2건 노션 신규(10/27·10/28) → 일정 450 → 461 · 우선순위 새 항목 창 10/15~(10/14 등록 3줄 — 박태경 현장 세션·라이브 PPT 2차·법무사 후속 — 은 일반 줄로), 새 묶음 5줄(P0 아이디어 점검 / P1 민트 계약·전략 재점검·맥 배포 2건·박태경 후속) · 최근 [결정]에 10/21 민트 2건 추가, 10/18 일십백천·10/17 도구공방 빠짐 · 허브: 맨 위에 [결정 필요] Supabase 로그인(10/21 상황판 '막힘') 신설, 식스 엔진·박종혁 줄에 10/21 [결정]·계약서 반영, 최은봉 줄에 소명 메일 발송·천안 사업자등록, 무료 라이브 D-3 · 상황판: 노션 [보고] 새 이관 0건(10/10 이후 새 [보고] 없음), 10/21 클로드 코드 직접 push 3건(아이디어 점검 '막힘' · 글 쓰는 법 100가지 · 식품값 전자책) · 유니버스 이슈 0건</li>
  <li>10/23 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/22에 노션에 새로 생긴 항목 5건은 완료 3건(자주 묻는 것 페이지·고객관리 자료·카드 할인 안내 — 클로드 코드가 상황판에 직접 push)과 P·기한 없는 2건('⚠️ Vercel 요금제 올리기' · 원크루 33번)이라 일정 변동 없음(461건 유지) · 미완료+기한 508건 중 일정 밖 67건은 전부 사업 외 개인·시작 전 [결정]·비트윈 앨범(의도된 제외)임을 재확인 · 플라우드 10/22 녹음 3건에서 노션 새 항목 0건 · 우선순위 새 항목 창 10/16~(10/15 등록 줄 없음 → 이동 없음), 새 줄 0 · 최근 [결정] 변동 없음 · 허브: 맨 위에 [결정 필요] 호스팅(Vercel) 계정 차단(10/23 상황판 '막힘' 2건) 신설 → [결정 필요] 9건, 초월스토리 10/22 묶음 기한 지남 표시, 사업자등록 정정신고·정복녀 세션 오늘(10/23) 표기, 무료 라이브 D-2 · 상황판: 노션 [보고] 새 이관 0건(10/10 이후 새 [보고] 없음), 10/22~10/23 클로드 코드 직접 push 5건(막힘 2 = 호스팅 계정 차단 · 완료 3) · 유니버스 이슈 0건</li>
  <li>10/24 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/23에 노션에 새로 생긴 항목 33건 중 기한 있는 미완료 사업 항목 21건을 일정에 추가(목표 달성 브랜드 채널 3건 10/25·10/31·11/30 · 저가 상품 10/31 · [결정 필요] 연애상담 코스 정지 10/31 · 메이븐 정산 3건 · 민트 협업 6건 10/30·10/31·11/6 · 초월스토리 2건 10/31·11/5 · 돈벌쥐 PD 4건 10/24·11/5 · 도구공방 1월 수입 11/30) + 플라우드에서 만든 6건 = 461 → 488건 · 완료 [결정] 6건(배분 구조 2건·메이븐 5기·브랜드 채널 2건 + 10/21 B안)으로 최근 [결정] 교체 · 완료 7건(원크루 33번·Vercel Pro 전환·사이트 7곳 복구·후기 추가 등)과 P 없는 3건(Vercel 2FA·화면 새로 그리기·후기 동의)은 일정 제외 · 허브: 맨 위 [결정 필요] 호스팅 차단은 10/23 Pro 전환으로 해결돼 제거([결정 필요] 8건) · 돈벌쥐 PD·메이븐 정산·브랜드 채널·물류 보고 체계 줄 신설 · 정정신고 10/23 지남, 정복녀 10/23 세션 결과, 박종혁 10/23 회의 2건, 인베이더 지속 여부, 무료 라이브 D-1·장표 수정 회의 반영 · 우선순위 '새 항목' 창 10/17~(10/16 등록 4줄은 일반 줄로, 새 줄 9) · 상황판: 노션 [보고] 새 이관 0건 · 유니버스 이슈 0건</li>
  <li>10/25 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/24에 노션에 새로 생긴 항목 11건(모두 클로드 코드가 등록) 중 기한 있는 미완료 사업 항목 1건을 일정에 추가(최은봉 8회차 자료 맥 배포 10/26) — 완료 8건(전자책·후기·스태프 공지·오프라인 강의 자료 3건·강의 이벤트·정복녀 7회차 자료)과 P·기한 없는 2건(52주 추천상품 페이지)은 제외 · 플라우드 10/24 아침 메모 1건에서 노션 새 항목 2건(촬영 출장 계약 조건 · 헤어팀 보상안, 10/31 추정) → 일정 488 → 491건 · 미완료+기한 536건 중 일정 밖 67건은 전부 의도된 제외(변동 없음) · 우선순위 새 항목 창 10/18~(10/17 등록 6줄 — 최은봉 7회차·정복녀 링크·식스 엔진 이번 주·일십백천 컨설팅·식스 엔진 이달~1분기·심화 자료 숫자 — 은 일반 줄로), 새 줄 2(P0 최은봉 8회차 · P1 토탈샵 메모 2건) · 최근 [결정] 변동 없음(최신 10/23) · 허브: 무료 라이브 오늘(D-0) 표기 · 돈벌쥐 PD 10/24 연락 결과 기록 없음 표기 · 원크루 줄에 정복녀 7회차 완료·최은봉 8회차 배포 대기 · 토탈샵 줄에 메모 2건 · [결정 필요] 8건 그대로 · 상황판: 노션 [보고] 새 이관 0건(10/10 이후 새 [보고] 없음), 10/24 클로드 코드 직접 push 3건(강의 이벤트·사진 안내·크루 교육자료 2건) · 유니버스 이슈 0건</li>
  <li>10/26 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/25에 노션에 새로 생긴 항목 23건 중 기한 있는 미완료 사업 항목 2건을 일정에 추가(테라피님 가격관리 실사용 확인 10/25 · 테라피님 CS 응대 템플릿 10/31) — 완료 14건(테라피님 가이드북 · 루크 툴박스 라이브 준비 보고 12건 · 심수현님 5기 변경)과 P·기한 없는 진행 중 5건(CS 템플릿 문구 검토·발급처 주소·방송 계정 카드 문구·PDF 표지 문구·영상 클립 7개)은 제외 · 플라우드 10/25 라이브 녹음 1건에서 노션 새 항목 0건 → 일정 491 → 493건 · 미완료+기한 540건 중 일정 밖 69건은 전부 의도된 제외(67건 + 위 2건 반영 전 기준) · 우선순위 새 항목 창 10/19~(10/18 등록 5줄 — 식스 엔진 주간 배치·토탈샵 오픈 준비·토탈샵 11월 준비·일십백천 재평가 후속·원크루 영업 자료 — 는 일반 줄로), 새 줄 2(P0 테라피님 인터뷰 준비 · P1 CS 응대 템플릿) · P0 제목 '~11/1' · 최근 [결정] 변동 없음(최신 10/23) · 허브: 무료 라이브 줄을 결과 확인 줄로(정규 과정 11/6 시작 안내 기록), 식스 엔진 1주 목표·토탈샵·역직구 10/25 기한 줄은 지난 주 결과 확인으로, [결정 필요] 8건 그대로 · 상황판: 노션 [보고] 새 이관 0건 · 10/25 클로드 코드 직접 보고 12건(모두 완료, 막힘 0) · 유니버스 이슈 0건</li>
  <li>10/27 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/26에 노션에 새로 생긴 항목 3건(키티티 배너, 모두 클로드 채팅 등록) 중 기한 있는 미완료 2건을 일정에 추가(캔바 편집본 레이어 분리 11/1 P0 · 40×10cm 배너 제작·인쇄 입고 10/31 P1) — 완료 1건(배너 캔바 편집본 40x10cm, 캔바 편집 주소 확보)은 제외 · 플라우드 10/25~10/27 범위 녹음은 10/25 라이브 본편뿐 → 노션 새 항목 0건 → 일정 493 → 495건 · 미완료+기한 542건 중 일정 밖 67건은 전부 의도된 제외(변동 없음) · 우선순위 새 항목 창 10/20~(10/19 등록 2줄 — P0 역직구 위너 시스템 · P1 고려대 거울 광고 — 은 일반 줄로), 새 줄 2(P0 배너 캔바 편집본 · P1 배너 제작) · 최근 [결정] 변동 없음(최신 10/23) · 허브: 최은봉 8회차 맥 배포 '10/26 오늘' → 기한 지남 표기, 월요일 정기 라이브 첫 회(10/26) 진행 기록 없음 표기, 박태경 성과 평가·물류 18:30 브리핑 '10/27 오늘', 토탈샵 줄에 배너 2건, 돈벌쥐 PD 연락 결과 10/27 기준 기록 없음, [결정 필요] 8건 그대로 · 상황판: 노션 [보고] 새 이관 0건(10/10 이후 새 [보고] 없음) · 10/26 클로드 코드 직접 보고 0건 · 유니버스 이슈 0건</li>
  <li>10/28 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/27에 노션에 새로 생긴 항목 13건(모두 클로드 코드·채팅 등록)은 완료 9건(루크 툴박스 6기 등록·자료 잠금·가입 예약 명단 등 7건 · 키티티 배너 [완료] 2건)과 P·기한 없는 미완료 4건(금요일 본강의 뒤 6기 자료 열기 2건 · 영상 구간 7개 올릴 곳 · 재수강 자동 처리)이라 일정에 넣지 않음 · 플라우드 10/27 김종진 대표님 10기 세션(56분)에서 루크 Action Item 없음 → 노션 새 항목 0건 → 일정 495건 유지 · 미완료+기한 542건 중 일정 밖 67건은 전부 의도된 제외(변동 없음) · 우선순위 새 항목 창 10/21~(10/20 등록 3줄 — P0 라이브 기획 회의 후속·박종혁 첫 출근 · P1 신정현 회의 루크 몫 — 은 일반 줄로), 새 줄 0 · 최근 [결정] 변동 없음 · 허브: 물류 보고 양식·박태경 성과 평가 '오늘' 표기 정리, 토탈샵 배너 10/27 완료 2건 반영, 라이브 줄에 10/27 직접 보고 6건 · 상황판 [보고] 이관 0 · 유니버스 이슈 0</li>
  <li>10/29 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/28에 노션에 새로 생긴 항목 1건('425마켓-힐링디어스 위수탁 계약서 작성', P·기한·목표 없음)은 일정·우선순위에 넣지 않음 · 플라우드 10/28 녹음 3건(정복녀 7기 2건 · 최은봉) 루크 Action Item → 노션 새 항목 8건 → 일정 495 → 503건 · 미완료+기한 542건 중 일정 밖 67건은 전부 의도된 제외(변동 없음) · 우선순위 새 항목 창 10/22~(10/21 등록 4줄 — P0 원크루 아이디어 점검 · P1 민트 계약 묶음·전략 재점검·맥 배포 2건 — 은 일반 줄로), 새 줄 5(P0 2 · P1 2 · P2 1) · 최근 [결정] 변동 없음 · 허브: 초월스토리 줄에 10/28 세션 후속 6건·협업 모델 확정(10/29), 원크루 두 대표님 줄에 최은봉 10/28 세션(정품 소명 종결·위수탁 소명 연장 대기)·박태경 공동 상품 찾기 세션 진행 기록 없음, 민트 주간 회의 첫 회 진행 기록 없음 · 상황판 [보고] 이관 0 · 유니버스 이슈 0</li>
  <li>10/30 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·우선순위가 바뀐 항목 1건(상표 출원 대행 견적·지정상품 초안 10/29 P1 → 11/1 P0 진행 중) · 10/29에 노션에 새로 생긴 항목 4건 중 기한 있는 미완료 2건 추가(지영 원장 영업신고증·면허 확인+위생과 문의 11/5 P0 · 특허고객번호 신청+사용 증거 수집 11/1 P0) → 일정 503 → 505건, [보고] 1건(토탈샵 전환 영업신고 정리, 완료)은 상황판 이관, 다낭 여행 1건은 사업 외 개인이라 제외 · 미완료+기한 552건 중 일정 밖 67건은 전부 의도된 제외(변동 없음) · 플라우드 10/29 녹음 없음 · 우선순위 새 항목 창 10/23~(10/22 등록 1줄 — P1 박태경 10/21 세션 후속 — 은 일반 줄로), 새 줄 2(P0 상표 출원 · 토탈샵 전환 영업신고) · 최근 [결정] 변동 없음 · 허브: 토탈샵 줄에 10/29 새 항목 2건·[보고] 1건, 10/29 기한(초월스토리 협업 모델 옵션·최은봉 9회차 발행·사진 재촬영 컨셉보드) 지남 표기, 페이지 목록에 상표 출원 설계안·토탈샵 영업신고 정리 추가 · 상황판 [보고] 이관 1 · 유니버스 이슈 0</li>
  <li>10/31 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/30~10/31 새벽에 노션에 새로 생긴 항목 19건(완료 13건 — 6기 강의 서포트 페이지 /class · 꼬리물기 도구 3건 · 1주차 녹화 분할·챕터 83개 · 인계본 전수 분석 · [결정] 메일 주소 노출 · 팔찌(사업 외 개인) 등) 중 기한 있는 미완료 사업 항목 1건(신규 수강생 환영 메시지 10/31 P1)을 일정에 추가 · P 있고 기한 없는 4건(자동등록 전면 개편 P0 · 자동소싱 인수 2건 · 1주차 덱별 영상 업로드 P0)은 우선순위에만 · 플라우드 10/30 민트·돈벌쥐 PD 미팅 → 노션 새 항목 5건을 일정에 추가 → 505 → 511건 · 미완료+기한 553(새 5건 전) · 완료 486 · 상황판 [보고] 이관 0, 클로드 코드 직접 보고 7건(모두 완료) · 유니버스 이슈 0</li>
  <li>11/1 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 10/31 새벽~밤 노션 새 항목 16건(완료 4건 — 6기 1주차 편집본 완성(루나) · 자동소싱 v4.94 배포본 · 배포 저장소 공개 · 코칭 화면 실명 가리기 / 진행 중·시작 전 12건은 모두 기한 없음 — P0 있는 10건은 우선순위에만(6기 1주차 영상정리 루나 5건 · 편집본 업로드 루크 2건 · 자동소싱 v4.95·v4.96 루나 2건 · 로그인 한 판 루크 1건) · P 없는 2건(무료 공개용 5분 영상 3편 · 3주 집중 코칭 신청 화면)은 허브에만) · 플라우드 10/31 초월스토리 회의 → 노션 새 항목 19건을 일정에 추가 → 511 → 530건 · 미완료+기한 558(새 19건 전) · 완료 490 · 상황판 [보고] 이관 0, 클로드 코드 직접 보고 2건(코칭 신청 화면·실명 가리기, 모두 완료) · 유니버스 이슈 0</li>
  <li>11/2 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 11/1 노션 새 항목 4건은 모두 완료(코칭 모집 화면 3건 · 6기 강의 서포트 같이 듣는 분 명단 — 클로드 코드가 상황판에 직접 push, P·기한 없음)라 일정 변동 없음(530건 유지) · 미완료+기한 577 · 완료 494 · 플라우드 11/1 녹음 2건은 개인 녹음·4초 녹음이라 노션 새 항목 0건 · 우선순위 새 항목 창 10/26~(10/25 등록 3줄 — P0 테라피님 인터뷰 준비 · P1 키티티 촬영 출장 계약·헤어팀 보상안 · P1 테라피님 CS 템플릿 — 은 일반 줄로), 새 줄 없음 · P0 제목 ~11/8, 허브 식스 엔진 줄 '이번 주' → 지난 주 결과 확인 · 11/1 기한 6건(상표 특허고객번호·대행 견적 · 배너 캔바 편집본 · 설치·자동등록 가이드 · 촬영 일정 공동 기획 · 초월 계약서 초안) 모두 노션 미완료 — 허브에 기한 지남 표기 · 최근 [결정] 새 것 없음(최신 10/31) · 상황판 [보고] 이관 0(노션 [보고] 11건 전부 피드에 있음), 직접 보고 4건 모두 완료, 막힘 0 · 유니버스 이슈 0</li>
  <li>11/4 18:40 추가 갱신(채팅 '스스로 월백 리턴즈 관리'): 공유 회의록 3페이지(/meetings/ · /min1030/ · /min1104/) 대조 → 노션 완료 6건(다마고치 포맷·12월 착수·송출 채널 — 11/4 결정, 주간 정기회의 첫 회 — 11/4 진행, 채널 개설 중복 1건 정리) · 기한·우선순위 변경 4건(1/20 정합 11/2→11/11 · PD 보상 11/4→11/11 · 촬영비 7항목 11/4→11/9 P0 · 첫 에피소드 촬영 준비 11/15→11/9 P0) · 새 항목 9건(장소 확정·면접관 섭외 확인·상금 분배·광고 예산·회차별 구성·가편→업로드 + [결정] 3건) · 11/4 낮 다른 채팅이 만든 '스스로 월백' 항목 12건 포함해 일정 추가 · 프로젝트명 '스스로 월백 리턴즈'로 통일 · 허브 새 줄 '스스로 월백 리턴즈'</li>
  <li>11/11 19:10 추가 갱신(채팅 '스스로 월백 리턴즈 관리'): 11/11 정기회의 의결(민트님 단톡방 공지 3건 + 루크 확인) + 11/9 모집영상 촬영 완료 → 노션 완료 12건(촬영 일정·장소·면접관·콘티·1화 촬영 준비·질문 소재·촬영비 7항목·촬영비 공유 2건·PD 보상·배분 전 고지·장기 비율) · 기한·제목 변경 8건 · 새 항목 5건(카카오 채널 · 경비 일괄 입금 · 순수익 정의 · 신청서·CRM 확인 · [결정] 11/11) → 일정 정리 · 공유 회의록 min1111/ 신설(배분·입금 수치는 제외)</li>
  <li>1/2 갱신: 노션 12/31 21:30 이후 새 항목 0건 · 보드 전체 편집 0건(1/1 노션에 손댄 항목 없음) → 일정에 있던 항목 중 완료·보류·기한 변경 0건 · 완료 0 · 새 [결정] 없음(최근 [결정] 그대로) · 보류 549·기한 없는 보류 266 변동 없음 · [보고] 13건 전부 피드에 있음(이관 0, 막힘 0, 직접 push 0건) · 플라우드 1/1 녹음 0건 · 유니버스 접수함 0건 · 일정 213건 그대로 · 우선순위 새 항목 창 12/26~(12/25 등록 2줄 일반 줄로 이동, 새 줄 0) · 허브 1/2 기준 덧붙임 10줄(간판 시안 1/2 기한 당일, 강사 런칭 1/3 하루 전)</li>
  <li>1/1 갱신: 노션 12/30 21:41 이후 새 항목 1건(원크루 사이트 환불 문의 통화 대응 교육 프롬프트 붙여 넣기 1/4 P1 → 일정·우선순위 P1 새 항목) · 일정에 있던 항목 중 완료·보류·기한 변경 0건 · 완료 0 · 새 [결정] 없음(최근 [결정] 그대로) · 보류 549·기한 없는 보류 266 변동 없음 · [보고] 13건 전부 피드에 있음(이관 0, 막힘 0, 직접 push 0건) · 플라우드 12/31 녹음 0건 · 유니버스 접수함 0건 · 일정 212 → 213건 · 우선순위 새 항목 창 12/25~(12/24 등록 5줄 일반 줄로 이동, 새 줄 1) · P1 제목 ~12/31 → ~1/31 · 허브 12월 현금 줄 마감 정리</li>
  <li>12/31 갱신: 노션 12/29 21:41 이후 새 항목 0건 · 일정에 있던 항목 중 완료·보류·기한 변경 0건 · 완료 0 · 새 [결정] 없음(최근 [결정] 그대로) · 보류 549·기한 없는 보류 266 변동 없음 · [보고] 쿼리는 노션 SQL 허용량 소진으로 실행 못 함(새 항목 0건이라 새 [보고] 없음 — 이관 0, 직접 push 0건) · 플라우드 12/30 녹음 0건 · 유니버스 접수함 0건 · 일정 212건 그대로 · 우선순위 새 항목 창 12/24~(12/23 등록 3줄 일반 줄로 이동, 새 줄 0)</li>
  <li>12/30 갱신: 노션 12/28 21:41 이후 새 항목 0건(12/29 실행이 등록한 플라우드 6건은 이미 일정) · 일정에 있던 항목 중 완료·보류·기한 변경 0건 · 완료 0 · 새 [결정] 없음(최근 [결정] 그대로) · 보류 549·기한 없는 보류 266 변동 없음 · [보고] 이관 0(직접 push 0건) · 플라우드 12/29 녹음 0건 · 유니버스 접수함 0건 · 일정 212건 그대로 · 우선순위 새 항목 창 12/23~(12/22 등록 2줄 → 일반 줄, 새 줄 0) · 허브 [결정 필요] 18건(변동 없음), 12/30 기준 덧붙임 10줄, 12/27 기준 줄의 '오늘' 표기 정리</li>
  <li>12/29 갱신: 노션 12/27 21:41 이후 새 항목 2건 — 기한 있는 사업 1건(잔금 이체 12/28 P0 진행 중, 어떤 건의 잔금인지 메모 없음) 일정·우선순위 추가, 사업 외 개인 1건 제외 · 일정에 있던 항목 중 완료·보류·기한 변경 0건 · 완료 0 · 새 [결정] 없음(최근 [결정] 그대로) · 보류 549·기한 없는 보류 266 변동 없음 · [보고] 이관 0(직접 push 0건) · 플라우드 12/28 녹음 2건(보문 상담 120분·임대차 회의 80분) → 노션 새 항목 6건, 일정 205 → 212 · 유니버스 접수함 0건 · 우선순위 새 항목 창 12/22~(12/21 등록 2줄 → 일반 줄, 새 줄 3) · 허브 [결정 필요] 18건(변동 없음), 12/29 기준 덧붙임 10줄, 12/28 '오늘' 표기 정리</li>
  <li>12/28 갱신: 노션 12/26 21:41 이후 새 항목 2건 — 12/27 실행이 만든 플라우드 1건(웨딩홀 제안 자료 ef77b8066e59) 제외, 기한 있는 사업 1건(박○○ 대표님 전용 페이지 발행 12/28 P0) 일정·우선순위 추가 · 일정에 있던 항목 중 완료·보류·기한 변경 0건(일정 204 → 205) · 완료 0 · 새 [결정] 없음(최근 [결정] 그대로) · 보류 549·기한 없는 보류 266 변동 없음 · [보고] 이관 0(직접 push 2건: 12/27 스마트플레이스 예약 교육자료 초안·키티티 협력사 페이지) · 플라우드 12/27 녹음 0건 · 유니버스 접수함 0건 · 우선순위 새 항목 창 12/21~(12/20 등록 2줄 → 일반 줄) · 허브 [결정 필요] 18건(변동 없음), 12/28 기준 덧붙임 10줄</li>
  <li>12/27 갱신: 노션 12/25 21:41 이후 새 항목 19건 — 12/26 실행이 만든 플라우드 4건 제외, 기한 있는 사업 10건 일정·우선순위 추가(박○○ 대표님 12/26 P0 1·1/3 [결정 필요] P0 1·1/10 P0 1·1/10 P1 2·1/31 P1 1 · 스튜디오 난 12/28 P0 1·12/31 P1 1·1/6 P1 1·1/10 P1 1) + 플라우드 12/26 스튜디오 난 미팅 운영이사 몫 1건 노션 등록·일정 추가 · 완료 5(준비 글 1·툴박스 3·[결정] 1 → 최근 [결정] 맨 위) · <b>12/27 05:25 노션 일요일 주간 정리로 보류 518 → 549(+31)·기한 없는 보류 261 → 266</b> — 일정에 있던 32건 제거(보류 31 + 완료 1 스튜디오 난 미팅), 우선순위 일반 줄 20줄·새 항목 1줄 제거 → 일정 225 → 204건 · [결정 필요] 17 → 18건 · 기한·제목 변경 0 · 우선순위 새 항목 창 12/20~(12/19 등록 2줄 일반 줄로) · 유니버스 이슈 0 · [보고] 13건 전부 피드에 있음(이관 0, 막힘 0) · 직접 보고 1건(원크루 크루 한 분 첫 만남 준비 글)</li>
  <li>12/26 갱신: 노션 12/24 21:41 이후 새 항목 31건 — 기한 있는 사업 10건 일정·우선순위 추가(키티티 토탈샵 12/26 P0 3·12/27 P0 1·1/4 P1 1 · 통장 묶인 돈→고금리 대출 12/31 P0 · 지출 분석기 연결·자산관리 교육자료·스마트스토어 정산 통장·6기 강의안 사용 범위 12/31 P1 4) + 플라우드 12/25 운영 회의 이사 몫 4건 노션 등록·일정 추가 → 일정 211 → 225건 · 완료 13(원크루 사이트 3·대화 화면 2·지출 분석기 1차·템플릿 링크·뱅크샐러드 가입·[결정] 5) · [결정] 사업 2건(naver_view 통일·재정관리 개인용) 최근 [결정] 맨 위, 개인 [결정] 3건 제외 · 사업 외 개인 6건 제외 · [보류] 2건 P3 · 기한 변경 1건 반영(맥북 법인 구매 12/27 → 12/28) · 일정에 있던 항목 중 완료·보류로 바뀐 것 0 · 우선순위 새 항목 창 12/19~(12/18 등록 2줄 일반 줄로) · 유니버스 이슈 0 · [보고] 13건 전부 피드에 있음(이관 0, 막힘 0) · 직접 보고 3건(네이버 화면 보기 스킬 · 대화 화면 만들기 2)</li>
  <li>12/25 갱신: 노션 12/23 21:41 이후 새 항목 19건 — 12/24 실행이 만든 플라우드 9건 제외, 12/24 채팅 '1,000억 자산가 달성'의 연말특별반·인베이더 정산 항목 중 기한 있는 사업 6건(12/27 P0 4·12/31 P1 2) 일정·우선순위 추가(금액은 노션에만) · 완료 2([실적] 2026-12 연말특별반 31건 · [결정] 인베이더 미정산금은 받았을 때만 나눔 → 최근 [결정] 맨 위, 2027 연간 계획 확정 줄 뺌) · 사업 외 개인 2건 제외 · 기존 일정 205건 대조: 완료·보류·삭제·기한 변경 0 · 플라우드 12/24 녹음 0건 · 유니버스 이슈 0건 · [보고] 이관 0건</li>
  <li>12/24 갱신: 노션 12/22 21:41 이후 새 항목 15건 — 12/23 실행이 만든 플라우드 9건 제외, 기한 있는 미완료 사업 2건(원크루 채팅: 12/28 보문 만남 안내·12/23 통화 세 가지, 12/27 P0) 일정·우선순위 추가 · 완료 4(툴박스 2·원크루 2) · [결정] 새 완료 없음(최근 [결정] 그대로) · 플라우드 12/22~12/23 녹음 13건 → 노션 새 항목 9건(P0 4·P1 4·P2 1) 일정·우선순위 추가 · 일정 194 → 205 · 기존 항목 완료·보류·기한 변경 0 · 허브 [결정 필요] 17건 변동 없음, 결제 마감 주간(12/22 상담 9건·코칭 분담·응답 지연)·12월 현금·강사 런칭(박태경 런칭 2월 말~3월 잠정)·툴박스·토탈샵(12/22 회의 2건)·원크루 두 대표님·문의 대응·2027 연간 계획·식스 엔진·법인 전환 줄 12/24 기준 덧붙임 · 우선순위 새 항목 창 12/17~(12/16 등록 4줄 일반 줄로 이동), 새 줄 4 · [보고] 13건 전부 피드에 있음(이관 0, 막힘 0) · 유니버스 이슈 0 · UPDATED 12/24</li>
  <li>12/23 갱신: 노션 12/21 21:41 이후 새 항목 18건 — 기한 있는 미완료 사업 8건 일정·우선순위 추가(가을님 대본 12/22 · 크루원 2회차 준비 글 12/23 · 법인 명의 결제 수단 12/24 · 가을 정산 배분율·부가세 예상액·현수막 영문 문구·VOD/전자책 판매 시작 12/27 P0 · 크몽 기사송출 12/31 P1) · 사업 외 개인 3(개인 자금 정리 2·[결정] 1)·[보류] 2 제외 · 완료 3(툴박스 2·원크루 1)+[결정] 2(원크루 사이트 결제 전부 법인 매출 · 채널 분리) → 최근 [결정] 2건 교체 · 플라우드 12/21 연말특별반 1:1 상담 16건 → 노션 새 항목 9건(P0 7·P1 2) 일정·우선순위 추가 · 일정 177 → 194 · 기존 항목 완료·보류·기한 변경 0 · 허브 [결정 필요] 17건 변동 없음(법인 전환 건에 12/22 [결정] 부분 답 메모), 결제 마감 주간(연말특별반 1주차 운영 확인)·12월 현금·강사 런칭·툴박스·토탈샵·원크루 두 대표님·문의 대응·2027 연간 계획·식스 엔진 줄 12/23 기준 덧붙임 · 우선순위 새 항목 창 12/16~(12/15 등록 2줄 일반 줄로 이동), 새 줄 4 · [보고] 13건 전부 피드에 있음(이관 0, 막힘 0) · 유니버스 이슈 0 · UPDATED 12/23</li>
  <li>12/22 갱신: 노션 12/20 21:41 이후 새 항목 8건 — 기한 있는 미완료 사업 3건 일정·우선순위 추가(키티티 토탈샵 현수막 인쇄 전 확정·'전 시술 30%' 문구 결정 12/27 P0 · 설화수 원가 교육자료 12/31 P1) · 사업 외 개인 1 제외 · 완료 4(툴박스 3 · [결정] 현수막 1 → 최근 [결정] 교체) · 일정 174 → 177 · 기존 항목 완료·보류·기한 변경 0 · 허브 [결정 필요] 17건 변동 없음, 토탈샵·결제 마감·12월 현금·강사 런칭·툴박스·원크루 두 대표님·2027 연간 계획·식스 엔진 줄 12/22 기준 덧붙임 · 우선순위 새 항목 창 12/15~(12/14 등록 1줄 P0 일반 줄로 이동), 새 줄 2 · 플라우드 12/20~12/21 녹음 0건 · [보고] 13건 전부 피드에 있음(이관 0, 막힘 0) · 유니버스 이슈 0 · UPDATED 12/22</li>
  <li>12/21 갱신(12/20 실행 없음, 이틀치): 노션 12/18 21:41 이후 새 항목 29건 — 기한 있는 미완료 사업 10건 일정·우선순위 추가(이○○ 대표님 잔금 12/23 · 연말특별반 정산·능력치 초안 승인·맥북 법인 구매·미라클 모닝 12/27 P0 · 정할 것 5가지·컨설팅권·주간 매출왕 [결정] 12/31 P1 · 영상 직원 채용 1/10 P1 · 서브에이전트 1/31 P2) · 시작 전 [결정] 2027 전략 축은 허브 [결정 필요]·우선순위에만 · 기한 없는 [보류] 크루원 초안 1건 P3 · 사업 외 개인 2건(다낭 eSIM·숙소 [결정]) 제외 · 완료 15건(툴박스 9·능력치 배포 1·[결정] 5) → 최근 [결정] 4건 교체 · 12/20(일) 주간 정리로 일정에 있던 19건 보류(P3) → 일정·우선순위 10줄에서 뺌, 허브 토탈샵·원크루 줄 노션 링크를 미완료 항목으로 교체 · 일정 183 → 174건 · 2027 연간 계획·수익 구간 페이지(다른 세션 커밋 8) 허브·페이지 목록에 링크 · 플라우드 12/19~12/20 녹음 0건 · [보고] 13건 전부 피드에 있음(이관 0) · 유니버스 이슈 0 · 우선순위 P0 ~12/27, 새 항목 창 12/14~ · 허브 식스 엔진 줄 12/21~12/27로</li>
  <li>12/19 갱신: 노션 12/17 21:41 이후 새 항목 17건 — 기한 있는 미완료 사업 7건 일정·우선순위·허브 추가(12/18 20:02 일괄 등록 13건 중 도매 소싱 프로그램 12/19 · 정복녀 강사님 리허설 준비 12/18 · 1주차 강의안 신정현 강사님께 12/18 · 사무실 자리 상품 공방 페이지 12/21 P0 · 알바 여부 12/27 · 키티티 웨딩 제휴 12/24 P1 / 12/18 채팅 등록 수강생 법적 대응 의견서 12/23 P0) · 사업 외 개인 5건 제외 · 완료 5건(툴박스 — 허브 툴박스·결제 마감 줄에만) · 플라우드 12/18 상담 1건 → 노션 새 항목 1건(1월 오프라인 무료 특강 12/31 P1) → 일정 175 → 183 · 기존 일정 175 대조: 완료 0·보류 0·NOT FOUND 0·기한 변경 0 · 최근 [결정] 변화 없음 · [보고] 이관 0(노션 [보고] 13건 편집 없음, 막힘 0) · 우선순위 창 12/12~(12/11 등록 P0 4줄·P1 2줄 일반 줄로 이동, 새 줄 3) · 허브 [결정 필요]·결제 마감·12월 현금·강사 런칭·특강·메이븐·툴박스·토탈샵·초월스토리·문의 대응 줄에 12/19 06:41 기준 덧붙임 · 유니버스 이슈 0 · UPDATED 12/19</li>
  <li>12/18 갱신: 노션 12/16 21:43 이후 새 항목 13건 — 기한 있는 미완료 5건 일정·우선순위·허브 추가(12/17 01:43 등록 6주 과정 결제·집중반·재방송 안내·앵콜 강의안 P0 4건 12/17 · 집중반 납품 계획 12/20) · 완료 8건(툴박스 7 · 12/16 등록 2교시 강의안은 그대로 진행 중) → 일정 170 → 175 · 기존 일정 170 대조: 완료 0·보류 0·NOT FOUND 0·기한 변경 0 · 최근 [결정] 변화 없음(LV1 v4.16이 최신) · 플라우드 12/17 녹음 없음(12/16 3건은 12/17 반영 완료) → 노션 새 항목 0 · [보고] 이관 0(노션 [보고] 13건 중 8건은 피드에 있고, 10/4 키티티 AI 뷰티 5건은 클로드 코드 직접 보고와 같은 결과물이라 중복 등록 안 함 · 막힘 0) · 우선순위 창 12/11~(12/9·12/10 등록 P0 4줄·P1 3줄·P2 2줄 일반 줄로 이동, 새 줄 1) · 허브 12월 현금 줄에 12/18 06:41 기준 덧붙임 · 유니버스 이슈 0 · UPDATED 12/18</li>
  <li>12/17 갱신: 노션 12/15 21:41 이후 새 항목 22건 — 기한 있는 미완료 7건 일정·우선순위 추가(12/16 라이브 강의안·결제 P0 4건 12/16 · API 키 재발급 12/17 · 박태경 12월 매출 분석 피드백 12/20 · [결정 대기] 자동 컨설팅 사이트 12/31 P1 → 허브 [결정 필요] 16건째) · 기한 없는 P0 2건(자동상품등록·도매꾹 수집기 5일 체험판)은 우선순위에만 · 완료 13건(툴박스 11 · 박태경 12월 매출 분석 1 · [결정] LV1 v4.16 1 → 최근 [결정] 맨 위, 12/9 본론 PPT 190장 줄 뺌) · 플라우드 12/15~12/16 녹음 5건 → 노션 새 항목 1건(이○○ 대표님 코칭 1회차 후속 12/19 P1) → 일정 162 → 170 · 기존 일정 162 대조: 완료 0·보류 0·NOT FOUND 0·기한 변경 0 · [보고] 이관 0(노션 [보고] 13건 전부 피드에 있음, 피드 484건 = 481 + 12/16 직접 보고 3) · 우선순위 창 12/10~('(12/9 등록' P0 5줄·P1 3줄 일반 줄로 이동, [보류] 토스페이먼츠 P3 줄은 노션 보류로 뺌) · 허브 12월 현금('라이브 당일' → 12/16 라이브 결과 기록 없음)·강사 런칭·특강·메이븐·툴박스·토탈샵·초월스토리·인베이더·문의 대응 줄에 12/17 06:41 기준 덧붙임 · 유니버스 이슈 0 · UPDATED 12/17</li>
  <li>12/16 갱신: 노션 12/14 21:41 이후 새 항목 6건 — 12/15 실행 1건(김○○ 대표님 코칭 12/21, 이미 반영) · 툴박스 완료 5건(환불 수강생 차단 · 라이브 1교시 강의안 페이지 /viewcell-luke/deck-1 46장 · 통이미지 판 270쪽 · 오늘의 혜택 12/15 '온라인 판매의 민낯' · 캔바 4기 발표자 메모 213장 — P 없음, 허브 툴박스·12월 현금 줄에만) → 일정·우선순위 추가 0 · 기존 일정 162건 대조: 완료·보류·기한 변경 0 · 미완료+기한 648 중 보류 494, 기한 없는 미완료 263(보류 257), 완료 780 · 플라우드 12/15 녹음 없음 · 유니버스 이슈 0 · [보고] 이관 0(피드 481건) · [결정] 새 항목은 12/13 개인 건(다낭 숙소 예약) 1뿐 → 최근 [결정] 그대로 · 우선순위 P0 창 ~12/20, 새 항목 창 12/9~('(12/8 등록' P0 3줄 일반 줄로 이동) · 허브 12월 현금(12/16 라이브 당일)·강사 런칭·특강·메이븐·툴박스·토탈샵·초월스토리·인베이더·문의 대응 줄에 12/16 06:41 기준 덧붙임 · UPDATED 12/16</li>
  <li>12/15 갱신: 노션 12/13 21:41 이후 새 항목 5건 — 기한 있는 P0 4건 일정·우선순위 추가(12/14 13:48 수요일 라이브 1교시 강의안 재구축 12/15 · 12/15 03:40 채팅 '정복녀 대표님 특강 진행 기획안' 3건 12/20) · 툴박스 완료 1(무료 라이브 오늘의 혜택 12/14 '2027 부업 비교표' PDF 12쪽) · 기존 항목 완료·보류·기한 변경 0(미완료+기한 648 중 보류 494, 12/14 기한 8건 전부 결과 기록 없이 기한 지남) · 플라우드 12/14 녹음 1건 → 노션 1건(김○○ 대표님 코칭 12/21 P1) → 일정 157 → 162건 · 유니버스 이슈 0 · [보고] 이관 0(피드 481건) · [결정] 새 항목 0(12/13 개인 건 1 제외) · 우선순위 P0 창 ~12/20, 새 항목 창 12/8~ · UPDATED 12/15</li>
    <li>12/14 갱신: 노션 12/12 21:41 이후 새 항목 10건 — 12/13 실행 2건(이미 반영) · 12/13 등록 8건 중 완료 1(툴박스 '무료 라이브 오늘의 혜택 12/13 — 겨울 유망주 키워드 100' PDF) · 사업 외 개인 7건(여행·데이트 — 제외) → 일정 추가 0 · 기존 항목 완료·보류·기한 변경 0, 일정 157건 그대로(미완료+기한 645 중 보류 494) · 플라우드 12/13 녹음 0건 · 유니버스 이슈 0 · [보고] 이관 0(피드 481건) · 우선순위 P0 창 ~12/20, 새 항목 창 12/7~(12/6 등록 3줄을 일반 줄로), 허브 식스 엔진 줄 한 주 밀기, 12월 현금·강사 런칭·특강·툴박스·토탈샵·초월스토리·인베이더·메이븐·문의 대응 줄에 12/14 06:41 기준 덧붙임 · UPDATED 12/14</li>
  <li>12/13 갱신(12/12 실행 없음 → 이틀치): 노션 12/10 21:41 이후 새 항목 45건 — 12/11 실행 3건(이미 반영) · 12/12 실행 1건(이보라 대표님 코칭 — 커밋 없이 끝남, 이번에 EVENTS 반영) · 12/11 등록 41건 중 완료 15(툴박스 라이브 페이지 6·신청 페이지 뼈대·하루 비서 6·신청 감시·[결정] 3) · [결정] 2건 → 최근 [결정] 맨 위(12/16 라이브 22:00 가격 공개·299만 단일가·정원 30·12/18 마감 · PPT v3 캔바 순서 — 12/9 불합류·디노님 퇴사 2줄 뺌, [결정] 빛소금은 사업 외라 제외) · 기한 있는 미완료 21건 EVENTS 추가 + 12/4 등록 '12/12 19시 선릉 운영이사 역할·수익 배분'(일정에 없던 P0 진행 중) 1건 + 플라우드 12/12 녹음 → 노션 2건 · <b>12/13 05:23 일요일 주간 정리</b>로 기존 EVENTS 38건 보류 → 제거, 면접 항목 제목·기한 변경(12/10 → 12/19) 1건 반영, 완료 0 → EVENTS 171 → 157 · 보류 494건·257건 · [보고] 새 항목 0(이관 0, 직접 보고 32건 포함 피드 481건 — 막힘 1건은 뒤이은 보고로 해결) · 유니버스 이슈 0 · 우선순위 창 12/6~(12/4·12/5 등록 줄 이동), 보류 17줄 제거, 새 줄 8+1 · 허브 [결정 필요] 15건(원크루 가격·인원 / 3번째 결제 희망자 2건 보류 표기), 12월 현금·강사 런칭·특강·원크루·토탈샵·툴박스·인베이더·초월스토리·메이븐·문의 대응 줄 갱신, 툴박스·메이븐 줄 data-n을 살아 있는 항목으로 교체</li>
  <li>12/11 갱신: 노션 12/9 21:41 이후 새 항목 19건 — 12/10 실행 5건(이미 반영) · 완료 6(뷰셀×멘토루크 소개 페이지 /viewcell-luke · 하루 비서 앱·캘린더 2 · 자산관리사 브리핑 · [결정] 2) · [결정] 2건 → 최근 [결정] 맨 위(인베이더 미입금 → 자체 강의 6주 299만·목표 100명 · 무료 라이브 12/16(수) 저녁·앵콜·1회차 12/19 — 12/8 강사 런칭 조건·12/7 뷰셀 개인 명의 2줄 뺌) · 기한 있는 미완료 8건 EVENTS 추가(공방 소개 페이지·대기방 12/11 · 신규 1명 OT·1월 예약 안내 12/11 · 강사 런칭 전환 조건·셀피티 계약서 12/13 · 결제 테스트 12/14 · 1회차 강의안 12/15 · 잔금 12/23) + 토탈샵 매니저 면접 1건 보류 해제(12/10 P0 진행 중) + 플라우드 12/10 녹음 → 노션 3건(토탈샵 보수·역할 · 오픈 수요 검증 · 미용실 유통 아이디어) · 기존 EVENTS 완료 1 제거(신규 문의 1명 통화 12/10) → EVENTS 160 → 171 · 보류 455(−1)·변경 0 · [보고] 새 항목 0(이관 0, 직접 보고 5건 포함 피드 449건) · 유니버스 이슈 0 · 우선순위 창 12/4~(이동 0), 새 줄 7 · 허브 [결정 필요] 15건 그대로, 12월 현금(줄기 ② 전면 교체)·강사 런칭·특강·문의 대응·툴박스·토탈샵·인베이더·원크루 두 대표님 줄 갱신, 인베이더 줄 '12/10 2차 지급일 당일' 표기 정리</li>
  <li>12/10 갱신: 노션 12/8 21:41 이후 새 항목 31건 — 12/9 실행 1건(이미 반영) · 완료 11(툴박스 5·LV1 2·대본 창 크기·무료 전자책 모음·[결정] 2) · [결정] 4건 → 최근 [결정] 맨 위(셀피티 혜택·본론 PPT 190장·원크루 1명 불합류·디노님 퇴사 2인 운영 — 12/7 LV1·12월 수익 줄기·12/6 2줄 뺌) · [보류] 토스페이먼츠 → 우선순위 P3 · 기한 있는 미완료 18건 EVENTS 추가(12/15 뷰셀×멘토루크 특강 4·카드결제 1·정복녀 PPT 7·원크루 3·강사 런칭 3종 페이지·스마트스토어 미러·소설 초고) + 플라우드 12/9 녹음 → 노션 5건(박태경 3·물류 알바·상담 수강생) · 기존 EVENTS 완료 2 제거(메이븐 배분·디노 보상 글로 확정 → [결정] 퇴사 · 검토 중 1명 → [결정] 불합류) → EVENTS 139 → 160 · 보류 0·변경 0 · [보고] 새 항목 0(이관 0, 직접 보고 15건 포함 피드 444건) · 유니버스 이슈 0 · 우선순위 창 12/3~(12/2 등록 7줄 이동), 새 줄 11 · 허브 [결정 필요] 15건(창고 낱말 신설·디노님 보상 조건 뺌), 12월 현금·강사 런칭·특강·문의 대응·초월스토리·툴박스·메이븐·물류·인베이더·원크루 두 대표님·300억 엑시트 줄 갱신, '오늘 12/9'·'내일 12/10' 표기 정리</li>
  <li>12/9 갱신: 노션 12/7 21:41 이후 새 항목 10건 — 12/8 실행 1건(이미 반영) · 툴박스 완료 2건(워크숍 다시보기 팝업+소개 카드+관리자 · 미니쌤 수강생 임시 수강, 허브 툴박스 줄에만) · [결정] 강사 런칭 조건 → 최근 [결정] 맨 위(12/6 본론 ver2 줄 뺌) · 기한 있는 미완료 6건 EVENTS 추가(강사 런칭 소개 페이지 12/8 · 공방 다시보기 팝업·질문지+문의 11건·신규 1명 계약서·검토 중 1명 12/9 · 계약서 조항→변호사 12/13) + 플라우드 PD 통화 → 노션 1건(12/26 P1) → EVENTS 132 → 139 · 기존 EVENTS 완료 0·보류 0·변경 0 · [보고] 새 항목 0(이관 0, 직접 보고 5건 포함 피드 429건) · 유니버스 이슈 0 · 우선순위 창 12/2~(이동 0), 새 줄 3 · 허브 '강사 런칭' 줄 신설, 12월 현금·특강·돈벌쥐 PD·툴박스·문의 대응·초월스토리 줄 갱신, 인베이더 줄 '오늘 12/8' 정리, [결정 필요] 15건 그대로</li>
  <li>12/8 갱신: 노션 12/6 21:41 이후 새 항목 25건 — 12/7 실행 7건(이미 반영) · 툴박스 완료 2건(심화 자료실 ⑦·v258, 허브 툴박스 줄에만) · LV1 도매꾹 수집기 [결정]+완료 2건(허브 툴박스 줄·최근 [결정]) · [결정] 12월 수익 줄기·[결정] 뷰셀 특강 단일가·개인 명의 2건 → 최근 [결정] 3건 교체 · 기한 있는 미완료 10건 일정 추가(12월 현금 P0 2·P1 1 · 메이븐 배분·디노 보상 확정 · 정복녀 PPT 물건 구하기 · 우○○ 대표님 일십백천 · 지영 샵 오픈 지원 4) · 사회적기업 2027(P3, 기한 없음) 우선순위에만 · 다낭 여행 1건 제외(사업 외 개인) · 완료 0·보류 변동 0·기한 변경 0 · 플라우드 12/6·12/7 코칭 2건 → 노션 새 항목 1건 → 일정 121 → 132 · 허브 '12월 현금 3줄기' 줄 신설, [결정 필요] 15건 그대로 · 12/7 특강 줄 '밤 9시로 앞당겨 진행'으로 정리 · 우선순위 11/30 등록 2줄 이동, 새 줄 8 · 유니버스 이슈 0 · [보고] 이관 0(직접 보고 13건)</li>
  <li>12/7 갱신: 노션 12/5 21:41 이후 새 항목 11건 — 12/6 실행 3건(이미 반영) · 툴박스 완료 2건((전)수강생 가입 없이 특강 보기+상담 신청+집계 · 승인 확인, 허브 툴박스 줄에만) · 12/6 채팅 '원크루 본론 PPT' 6건([결정] 3·흐름 점검 완료 1 → 최근 [결정] 3건 교체 · 루크 몫 2건 12/6 P0 일정·우선순위·허브 추가) · 완료 0·보류 변동 0·기한 변경 0 · 플라우드 12/6 녹음 2건 → 노션 새 항목 7건 → 일정 112 → 121 · 허브 [결정 필요] 15건(디노님 보상 조건) · P0 제목 ~12/13, 식스 엔진 줄 한 주 밀기 · 우선순위 11/29 등록 2줄 이동, 새 줄 7 · 유니버스 이슈 0 · [보고] 이관 0</li>
  <li>12/6 갱신: 노션 12/4 21:41 이후 새 항목 10건(모두 12/5) — 완료 3(툴박스 (전)수강생 첫 화면 3건, 허브 툴박스 줄에만) · [보류] 2(2027 중국 부업 강의·미용 유통, P3 기한 없음 → 우선순위 P3에만) · 기한 있는 미완료 5건 일정·우선순위·허브 추가(네이버 쿠폰 노출+리뷰 답글+카페 등업 12/6 · 피부관리사 모임 카페 등업 12/6 · 수노아저씨 카페 12/7 · 손톱나라 카페 12/12 — 진행 중 3건은 직접 보고 3건과 같은 일 · 인테리어 업체 3곳 비교 12/20) · <b>12/6 05:23 노션 주간 정리</b>: 기한 있는 보류 398 → 456, 기한 없는 220 → 244 → 일정에서 보류 53건 제거(완료 0·NOT FOUND 0), 우선순위 보류 줄 27 제거, 허브 보류 묶음 줄 5개 data-n 교체(스월백→다마고치 정리 · 돈벌쥐 PD→출연자 확정 · 토탈샵 오픈 준비→인테리어 3곳 · 임대차→잔금일 확인 · 원크루 두 대표님→정복녀 강의안) · 기한 변경 2(지영 미수금 12/6→12/10 · 오픈멤버 공고 수정 12/6→12/11) · 플라우드 12/5 정복녀 코칭 → 노션 3건 → 일정 157 → 112 · [보고] 이관 0(피드 411건 = 409 + 직접 보고 2 + 갱신 1) · 최근 [결정] 그대로 · 우선순위 창 11/29~(11/28 등록 일십백천 통화 줄 이동), 새 줄 5 · 유니버스 이슈 0</li>
  <li>12/5 갱신: 노션 12/3 21:41 이후 새 항목 41건(모두 12/4) — 완료 12(툴박스 9 · [결정] 3) · 기한 있는 미완료 사업 28건 일정·우선순위·허브 추가(인베이더 미정산금 내용증명·가압류 P0 6 · 공방 (전)수강생 약 100명 초대 12/5 P0 · 다마고치 프로젝트 정리 12/6 P0 — 12/4 루크 결정 · 키티티 토탈샵 전략 설계 P0 14·P1 6) → 일정 129 → 157 · [보류] 키티티 루크 보상 구조 1건 제외(보류 398·220) · 완료로 바뀐 기존 일정 0·기한 변경 0 · 최근 [결정]에 12/4 3건(인베이더 즉시 청구 유지 · 토탈샵 전략 전용 채팅 · 지영 전달용 페이지 배포) · 플라우드 12/3~12/4 녹음 없음 · 우선순위 새 항목 창 11/28~(이동 0, 새 줄 5) · 허브 인베이더·스월백·12/7 특강·툴박스·토탈샵·문의 대응 줄 갱신 · [보고] 이관 0(피드 409건 — 12/4 직접 보고 4건, 막힘 0) · 유니버스 이슈 0</li>
  <li>12/4 갱신: 노션 12/2 21:41 이후 새 항목 0건 · 완료로 바뀐 기존 일정 0·보류 0·기한 변경 0(보류 398·219 변동 없음) → 일정 129 그대로 · 플라우드 12/2~12/3 녹음 없음 · 우선순위 새 항목 창 11/27~(11/26 등록 정복녀 무료특강 기획 1줄을 P0 일반 구간으로 이동, 새 줄 0) · 허브 12/7 특강·문의 대응·인베이더·변경등기 줄에 12/3 기한 지난 항목 표기 · [보고] 이관 0(피드 405건, 밤사이 직접 보고 0) · 유니버스 이슈 0</li>
  <li>12/3 갱신: 노션 12/1 21:41 이후 새 항목 14건 — 12/2 실행 6건(이미 일정) · 12/7 특강 12/2 채팅 등록 P0 3건 일정·우선순위·허브 추가(개론+해금 자료 오픈 12/3 · 롱폼 편집·업로드 12/4 · 맞춤 결과지 틀 12/6) · 툴박스 완료 2(허브 툴박스 줄) · 사업 외 개인 3 제외 · 보류로 바뀐 기존 일정 1건 제거(12/7 특강 무료 자료 6종 매일 발송 — 개론·해금 자료로 대체) · 완료 0·기한 변경 0 → 일정 127 → 129 · 보류 398·219 · 플라우드 12/2 녹음 없음 · 우선순위 새 항목 창 11/26~(창 밖 줄 0, 새 줄 1) · [보고] 이관 0(12/2 직접 보고 5건은 피드에 이미 있음, 피드 405건) · 유니버스 이슈 0</li>
  <li>12/2 갱신: 노션 11/30 21:41 이후 새 항목 0건 · 완료로 바뀐 기존 일정 0·보류 0·기한 변경 0(보류 397·219 변동 없음) · 플라우드 11/30~12/1 녹음 3건 중 12/1 스월백 회의(175분) → 노션 새 항목 6건(P0 3·P1 3) → 일정 121 → 127 · 11/23~11/24 등록 우선순위 새 항목 9줄 일반 구간으로 이동, 새 줄 6 · 허브 스월백 줄·12/7 특강 줄·문의 대응 줄 갱신 · [보고] 이관 0(12/1 직접 보고 6건은 피드에 이미 있음, 피드 400건) · 유니버스 이슈 0</li>
  <li>12/1 갱신: 노션 11/29 21:41 이후 새 항목 15건 — [결정] 강사 모집 특강 12/7(완료 → 최근 [결정] 맨 위) · '12/7 고부가가치 특강' 프로젝트 기한 있는 미완료 7건(P0 6·P1 1) 일정·우선순위·허브 새 줄 추가 · 툴박스 완료 3·루크 몫 2(허브 툴박스 줄) · [보류] 강의업체 합의 1·데이트 준비 1 제외 · 완료로 바뀐 기존 일정 1건 제거(원크루 통화 순서 12칸 11/26) → 일정 115 → 121 · 보류 397·219 변동 없음 · 11/23 등록 우선순위 새 항목 5줄 일반 구간으로 이동 · P1 제목 ~12/31 · [보고] 이관 0(11/30 직접 보고 3건은 피드에 이미 있음, 피드 394건) · 플라우드 11/29~12/1 녹음 0건 · 유니버스 이슈 0</li>
  <li>11/30 갱신: <b>노션 보류가 다시 크게 늘어남</b> — 기한 있는 보류 203 → 397(+194), 기한 없는 보류 108 → 218(+110) · 11/29 주간 정리 뒤 루크가 '🧹 일괄 정리 대상' 뷰를 추가로 보류한 것으로 추정(실행 기록은 노션에서 확인 필요) → 일정에서 보류 186건 제거, 우선순위 일반 줄 93줄 제거(P3 구간은 그대로), 허브 줄 19개의 노션 항목이 보류로 바뀜 — [결정 필요] 8건은 보류 표기만(결정은 열려 있음), 묶음 줄 9개(현금 5일 작전·돈벌쥐 PD·메이븐 정산·툴박스·물류 보고 체계·토탈샵 2·변경등기·초월스토리)는 같은 일의 살아 있는 노션 항목으로 연결 교체, 임원 사이트·식스 엔진 줄은 보류 표기 · 완료로 바뀐 것 없음 · 기한·제목 변경 없음 · 미완료+기한 501 중 보류 397, 일정 밖(보류 제외) 6건 = 의도된 제외(개인 3·지영 논문·리스차량·서비스센터) · 11/28 21:41 이후 노션 새 항목 0건(11/29 실행이 만든 2건뿐) · 플라우드 11/28~11/30 녹음 0건 · [보고] 이관 0 · [결정] 새 완료 0 · 유니버스 이슈 0 · 밤사이 다른 세션 커밋 0 · 우선순위 창 11/23~(11/21~11/22 등록 줄은 일반 줄로 이동), 새 줄 0 · P0 제목 ~12/6, 식스 엔진 줄 한 주 밀기 · UPDATED 11/30</li>
  <li>11/29 갱신: <b>11/29 노션 일요일 주간 정리(05:23 예약)가 돌아간 것으로 보임</b>(보류 급증으로 추정, 실행 기록은 노션에서 확인 필요) — 기한 있는 보류 50 → 203(+153), 기한 없는 보류 0 → 108, 보류된 항목은 우선순위도 P3로 바뀜 → 일정에서 보류 147건 제거, 우선순위 일반 줄 76줄 제거(P3 구간은 그대로), 허브 [결정 필요] 3건(키티티 AI 상담·툴박스 판매 조건·키티티 정부지원)은 보류 표기만, 돈벌쥐 PD 줄 주소는 '0원 다마고치' 개설로 교체 · 완료로 바뀐 것 없음 · 미완료+기한 499 중 보류 203, 일정 밖(보류 제외) 14건 = 의도된 제외(지영 논문·개인·시작 전 [결정]) · 11/27 21:41 이후 노션 새 항목 1건(강○○ 대표님 통화 → 일십백천 1차 세션 11/28 13:00 P0) + 플라우드 11/27 녹음 2건 → 노션 새 항목 2건(물류 삼자 미팅 12/5 P1 · 창고 미판매 재고 기준 11/30 P1) → 일정 445 → 301 · [보고] 이관 0(노션 [보고] 조회는 노션 SQL 허용량 소진으로 못 함 — 11/28 이후 새 [보고] 항목 없음은 새 항목 쿼리로 확인) · [결정] 새 완료 0 · 유니버스 이슈 0 · 밤사이 다른 세션 커밋 0 · 우선순위 창 11/22~(11/21 등록 줄은 일반 줄로 이동), 새 줄 3 · UPDATED 11/29</li>
  <li>11/28 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 미완료+기한 498 중 보류 50(변동 없음) · 일정 밖(보류 제외) 20건 = 11/27 기준선과 같음 · 11/26 21:41 이후 노션 새 항목 3건(모두 11/27 18:13 KST 등록, 툴박스, P·기한 없음 — 완료 2(창고 운송장 엑셀 택배사·송장번호 채우기 · 창고 출고 묶음 상품 재고 빼기) · 시작 전 1(11/16 주문 1건 송장번호 넣기)) → 허브 툴박스 줄에만, 일정 445 그대로 · 플라우드 11/26~11/28 범위 0건 · [보고] 13건 전부 상황판에 있음(이관 0, 피드 391건) · [결정] 새 완료 0 · 유니버스 이슈 0 · 밤사이 다른 세션 커밋 0 · 우선순위 창 11/21~(11/20 등록 줄은 일반 줄로 이동), 새 줄 0 · UPDATED 11/28</li>
  <li>11/27 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 미완료+기한 498 중 보류 50(변동 없음) · 일정 밖(보류 제외) 21건 = 11/26 기준선 20 + 지영 논문·개인 등 그대로 + 11/26 새 항목 1건은 일정에 넣음 · 11/25 21:41 이후 노션 새 항목 1건(정복녀 대표님 무료특강 기획 11/29 P0 진행 중 — 채팅 '원크루 / 정복녀 무료특강 기획') → 일정 444 → 445 · [보고] 이관 0 · [결정] 새 완료 없음 → 최근 [결정] 그대로 · 플라우드 11/26 녹음 없음 · 유니버스 이슈 0건 · 밤사이 다른 세션 커밋 0(직접 보고 0) · 우선순위 창 11/20~('(11/19 등록' 줄 이동: 스월백 캠페인 · 물류 비용 산정 / 메이븐 바이럴 · 박태경 2건) · 새 줄 1(P0 정복녀 무료특강 기획)</li>
  <li>11/26 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한 변경 1건 반영(힐링디어스 사업자등록 주소 정정 11/29 → 12/3 P0 진행 중) · 미완료+기한 497 중 보류 50(변동 없음) · 일정 밖(보류 제외) 20건 = 11/25 기준선 그대로 · 11/24 21:41 이후 노션 새 항목 3건(모두 완료·툴박스 — 6기 신규 수강생 확인·1:1 과외 5번·인터뷰어 수강생 2명 강의 열기) → 일정 444 그대로 · [보고] 이관 0 · [결정] 새 완료 없음 → 최근 [결정] 그대로 · 플라우드 11/25 녹음 없음 · 유니버스 이슈 0건 · 밤사이 다른 세션 커밋 0(직접 보고 0) · 우선순위 창 11/19~('(11/18 등록' 4줄 이동: 토탈샵 플레이스 사실 확인 · 네일 플레이스 테스트 · 셀러들의 도매몰 1차 · 난간 디스플레이)</li>
  <li>11/25 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · <b>노션 액션보드 개편(11/24 [결정])으로 상태 '보류'가 생김</b> — 일정에 있던 47건이 보류로 바뀌어 제거(9~10월 P0·P1 옛 항목: 유튜브 멤버십·오픈채팅·인포크링크·진단 세션 상품·드벨헤어 임대·디노 협업 정책·사입 네이밍·키티티 /try·인베이더 종료 대비(10/8)·구리세무서 전화 등), 우선순위 일반 줄 8줄 제거, 허브 인베이더 줄은 정산 1차 확인 항목으로 연결 · 미완료+기한 497 중 보류 50 · 일정 밖(보류 제외) 30건 = 11/24 기준선 23 − 보류로 바뀐 의도된 제외 3 + 새 항목 10 · 11/23 21:41 이후 노션 새 항목 29건: 완료 13(툴박스 9 + 셀러들의 도매몰 3 + 프로젝트 지침 교체) · P·기한 없는 툴박스 6건은 허브에만 · 기한 있는 미완료 10건 일정 추가(원크루 1:1·결제 준비·단톡방 3 · 자동등록 결제 후속 · 금요일 1회 컨설팅 · 사업자등록 주소 정정 · [결정] 액션보드 개편 · 강사 모집 설계 · 달바 미러 · 도매몰 확인 43개) → 일정 481 → 444 · [결정] 새 완료 없음 → 최근 [결정] 그대로 · 11/24 직접 보고 11건(모두 완료, 막힘 0 → 피드 391건) · 플라우드 11/24 11초 메모 1건(사업 내용 없음) · 유니버스 이슈 0 · 우선순위 창 11/18~, 11/17 등록 줄 이동, 새 줄 6</li>
  <li>11/24 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 미완료+기한 487 중 일정 밖 23건 = 11/23 기준선 22 + 지영 논문 1(설문 자격문항·전자책 보상 보고 11/29 P0, 목표 '사업 외 개인') · 11/22 21:41 이후 노션 새 항목 20건: 완료 4(툴박스 3 + 의장님 감사 인사·전자책 발송) · 지영 논문 1 제외 · 기한 있는 미완료 13건 일정 추가(인베이더 정산 3 · 원크루 라이브 후속 6 · 구글 애즈 정지 2 · 상표 가이드북 1 · 의장님 자사몰 1) → 일정 468 → 481 · P3 기한 없는 2건([보류] 구글 광고 · [보류] 청년 감면)은 우선순위에만 · [결정] 새 완료 없음 → 최근 [결정] 그대로 · 11/23~24 직접 보고 26건(모두 완료, 막힘 0 → 피드 380건) · 유니버스 이슈 0 · 우선순위 창 11/17~, 11/16 등록 3줄 이동, 새 줄 8</li>
  <li>11/23 갱신(11/22 매일 갱신 실행은 커밋 없음 — 이틀치 반영): 일정에 있던 항목 중 완료로 바뀐 것 1건 제거(인베이더 해지계약서 검토 11/15 P0) · 기한 변경 2건 반영(스월백 편집본 피드백→업로드 11/18 → 11/22 · '0원 다마고치' 휴대폰 인증 11/17 → 11/21) · 미완료+기한 473 중 일정 밖 22건 = 11/21 기준선 그대로(의도된 제외 8 + 데이트 준비 5 + 명동 일정 1 + 개인 2 + 지영 논문 1 + 리스차량 1 + 청소기 1 + 11/20 개인 3) · 11/20 21:41 이후 노션 새 항목 66건 = 11/21 실행 3건(이미 일정) + 완료 17(직접 보고와 같은 툴박스·원크루 일 + [결정] 5) + 지영 논문 설문 13건 제외(기한 없음) + 기한 없는 진행 중 3건(예약시스템 이식 [결정]·1단계 · 온도표 표 2개)은 우선순위·허브에만 + <b>기한 있는 미완료 30건 일정에 추가</b>(원크루 라이브 준비 11 · 인베이더 정산 회수 8 · 초월스토리 촬영 3 · 자금 4 · 예약시스템 1 · 도매몰 1 · 유튜브 도구 1 · [결정 필요] 3번째 결제 희망자 1) — 대출·정산 금액·상대측 사정은 제목에서 뺌 · 최근 [결정] 3건 교체(원크루 정원 2명 · 후기 수집 틀 · 유튜브 도구, 11/21) — 급전 대출 조회 경로·내년 런칭 파트너 [결정] 2건은 싣지 않음 · 플라우드 11/21~22 녹음 없음 · 밤사이 다른 세션 커밋 46(직접 보고 40건 — 원크루 사이트 27·키티티 논문 설문 13, 막힘 2건은 뒤이은 보고로 해결 · 페이지 6개 신설 review-system/·live-plan/·live-forecast/·live-d1/·room-msg/·site-audit/) · [보고] 이관 0 · 유니버스 이슈 0 · 우선순위: 창 11/16~, '(11/14·11/15 등록' 8줄 이동, 새 줄 9 · P0 제목 ~11/29, 식스 엔진 줄 한 주 밀기</li>
  <li>11/21 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목 변경 없음 · 미완료+기한 441 중 일정 밖 22건 = 의도된 제외 8 + 데이트 준비 5 + 명동 일정 1 + 개인 2 + 지영 논문 1 + 리스차량 1 + 11/19 개인 1 + 11/20 개인 3(사업 외 개인) · 11/20 노션 새 항목 21건 = 11/20 06:41 실행 3건(이미 일정에 있음) + 완료 10건(11/20 직접 보고 9건과 같은 툴박스·원크루 일) + 개인 3건 제외 + 기한 있는 원크루 P0 3건 일정 추가(사례 동의·질문 답 11/21 · 금 라이브 예고→값·정원→공지→1:1 11/22 · 월 라이브 자료 4페이지 11/22) + P0 진행 중·기한 없음 1건([루크] 라이브 특강 4장 검토·동의·값 → 허브 [결정 필요] 12번째·우선순위 새 항목) + P·기한 없는 툴박스 2건(허브에만) · [보고] 새 항목 없음(이관 0) · 플라우드 11/20 녹음 2건 → 노션 새 항목 3건 → 일정 433 → 439 · 최근 [결정] 변동 없음 · 유니버스 이슈 0건 · 밤사이 다른 세션 커밋 8(직접 보고 9건 — 완료 8·막힘 1, 막힘 건은 11/21 새벽 완료 보고로 1~3장 공개, 4장 결정만 남음)</li>
  <li>11/20 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목 변경 없음 · 미완료+기한 432 중 일정 밖 19건 = 의도된 제외 8 + 데이트 준비 5 + 명동 일정 1 + 개인 2 + 지영 논문 1 + 리스차량 1 + 11/19 개인 1(사업 외 개인) · 11/19 노션 새 항목 6건 = 11/19 06:41 실행 5건(이미 일정에 있음) + 개인 1건 제외 · [보고] 새 항목 없음(이관 0) · 플라우드 11/19 녹음 4건(토탈샵 인테리어) → 노션 새 항목 3건 → 일정 430 → 433 · 최근 [결정] 변동 없음 · 유니버스 이슈 0건 · 밤사이 다른 세션 커밋 0</li>
  <li>11/19 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 2건 반영(원크루 값·정원 → 12명 전원 1:1 카톡 11/17 → 11/18 · 메이븐님께 10월 강의비 한 줄 11/20 → 11/18) · 미완료+기한 426 중 일정 밖 18건 = 의도된 제외 8 + 데이트 준비 5 + 명동 일정 1 + 개인 2 + 지영 논문 1 + 리스차량 1(11/18과 같음) · 11/18 노션 새 항목 18건(11/18 06:41 조회 뒤 등록한 1건 제외): 완료 13(11/18 직접 보고 7건과 같은 툴박스 6 + 7기 수강생 6기 강의 열기 + 박태경 9·10회차 교육자료 3 + 도매몰 결제 외 마무리 + [결정] 2) · 기한 있는 미완료 2건 일정 추가(토탈샵 플레이스 사실 확인 11/22 P0 · 네일 플레이스 테스트 신청 11/30 P1) · P 있고 기한 없는 2건(셀러들의 도매몰 1차 제작·[조사] 결제, P1 진행 중)은 우선순위에만 · [보고] 플레이스 다중 등록 분석 1건 상황판 이관 · 플라우드 11/18 녹음 4건 → 노션 새 항목 5건 → 일정 423 → 430 · 최근 [결정] 2건 교체(도매몰 결제 · 플레이스 분리) · 유니버스 이슈 0건</li>
  <li>11/18 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음(미완료+기한 423 중 일정 밖 18건 = 의도된 제외 8 + 데이트 준비 5 + 명동 일정 1 + 개인 2 + 지영 논문 1 + 11/17 등록 리스차량 검사(목표 '사업 외 개인') 1) · 11/17 노션 새 항목 13건(11/17 06:41 조회 뒤 등록한 5건 제외): 완료 3(11/17 직접 보고 2건과 같음 — 스터디 PDF·관리자 PDF 자료실 + [결정] 원크루 이벤트 기반 모집) · 사업 외 개인 1 제외 · 기한 있는 미완료 9건 일정 추가(11/17 채팅 '원크루 5일 작전'·'현금 5일 작전' 8건 — PD 촬영비 정산 금액·민트 지급일·값·정원 확정→1:1 카톡 11/17 · 사이트 수정 11/18 · 메이븐 요청 11/20 · 자료 드립 11/21 · 월 라이브 11/23 · 모집 마감 11/26 / 토탈샵 보증부 대출 신청 11/22 P0 진행 중) · 플라우드 11/17 녹음 4건 중 난간 디스플레이 회의 1건 → 노션 새 항목 1건(12/31 P2 추정)을 일정에 추가 → 일정 413 → 423 · 최근 [결정] 맨 위에 11/17 원크루 이벤트 기반 모집(11/8 입고 동선 줄 뺌) · 우선순위 '새 항목' 창을 11/11~로 올려 11/10 등록 4줄(물류 P0·P1 묶음 2 · 복수 플랫폼 · 11/10 상담 재상담)은 일반 줄로, 새 줄 4(P0 원크루 5일 작전 묶음 · 현금 5일 작전 추가 2건 · 토탈샵 보증부 대출 / P2 난간 디스플레이) · 허브 현금 5일 작전·스월백·문의 대응·툴박스·토탈샵 줄 갱신 · 상황판 피드 297건(11/17 직접 보고 2건) · 유니버스 이슈 0건</li>
  <li>11/17 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음(미완료+기한 408 중 일정 밖 17건 = 의도된 제외 8 + 데이트 준비 5 + 명동 일정 1 + 개인 2 + 지영 논문 1 — 글램핑 1건은 완료, 150일 1건은 기한 없는 P3로 바뀜) · 11/16 노션 새 항목 14건: 완료 9(11/16 직접 보고 2건과 같은 것 + 노션에만 적힌 툴박스 완료 6 + 초월스토리 PD 통화 정리본 PDF) · 기한 있는 미완료 5건 일정 추가(11/16 채팅 '현금 5일 작전' 4건 — 메이븐 정산 요청 11/16 P0 · 수강생 1:1 소싱 진단 공지 11/17 P0 · 원크루 공지 11/18 P0 · [보류] 민트 공유 11/17 P3 + 스월백 PD 정산서 요청 11/17 P0) · 플라우드 11/16 녹음 3건 → 노션 새 항목 5건 일정 추가 → 403 → 413 · 우선순위 창 11/10~('(11/9 등록' 2줄 일반 줄로, 새 줄 8) · 허브 '현금 5일 작전' 줄 신설 · 스월백·메이븐 정산·초월스토리·인베이더·툴박스·문의 대응 줄 갱신 · 최근 [결정] 변동 없음(11/14 새 [결정] 2건은 데이트) · 유니버스 이슈 0 · 상황판 이관 0(피드 295 = 293 + 11/16 직접 보고 2)</li>
  <li>11/16 갱신(11/15 매일 실행은 노션 새 항목 4건 등록까지만 — 사이트 갱신·push 없음, 이틀치 반영): 일정에 있던 항목 중 완료로 바뀐 것 3건 제거(스월백 — '0원 다마고치' 채널 개설 · 민트·PD 관리자 추가 · 모집 광고 예산) · 기한·제목이 바뀐 항목 없음 · 11/14~11/15 노션 새 항목 31건: 완료 9(직접 보고 9건과 같음 — 롯데온 미러·2주차 영상·3주차 다시보기·CS 템플릿·v244·v245·관리자 보고서 등) · 데이트 준비 5 + 지영 논문 1 제외(목표 '사업 외 개인') · P 없는 진행 중 4(v246·v248·매출 관리 화면·글 자동 재편집)는 허브 툴박스 줄에만 · 기한 있는 사업 항목 8건 일정 추가(스월백 P0 3 · 토탈샵 P0 1·P1 3 · 롯데온 미러 P1 1) → 일정 398 → 403(미완료+기한 405 중 일정 밖 19건 = 의도된 제외 8 + 데이트 준비 7 + 명동 일정 1 + 개인 2 + 지영 논문 1) · P 있고 기한 없는 6건(상표 출원·공고 수정 4건·간이과세 기한·공고 복지 보완·값어치 계산기·접속 분석 보고)은 우선순위 새 항목에만 · 최근 [결정]은 새 사업 결정이 없어 그대로(11/14 [결정] 2건은 데이트) · 우선순위 새 항목 창 11/9~(11/7·11/8 등록 21줄은 일반 줄로), 새 줄 8(P0 3 · P1 4 · P2 1) · P0 제목 ~11/22 · 플라우드 11/14 운영 회의는 11/15 실행이 반영, 11/15 녹음 없음 · 유니버스 이슈 0 · 노션 [보고] 12건 전부 상황판에 있음(이관 0)</li>
  <li>11/14 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음(미완료+기한 395 중 일정 밖 14건 = 의도된 제외 8 + 데이트 준비 3 + 명동 일정 1 + 개인 2, 11/13과 같음) · 11/13 노션 새 항목 8건: 완료 7(= 11/13 직접 보고 7건 — 3주차 강의 준비 화면·본론·심화 구역·가격관리 프로그램 묶음·무료 전자책 비밀 주소·안내 화면·칼럼 35·36번 — + 정복녀 강사 사전조사 시트) · [결정] 원크루 공개 자료 검색 노출 여부 1건(시작 전 P1, 기한 없음 → 우선순위 새 항목에 [결정 필요]로) → 일정 추가 없음, 최근 [결정]은 완료된 사업 결정이 없어 그대로 · 플라우드 11/13 녹음 없음 · 유니버스 이슈 0 · 노션 [보고] 12건 전부 상황판에 있음(이관 0)</li>
  <li>11/13 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음(미완료+기한 392 중 일정 밖 14건 = 의도된 제외 8 + 데이트 준비 3 + 명동 일정 1 + 11/12 등록 개인 2(과태료 납부 · 컨디션 회복, 목표 '사업 외 개인')) · 11/12 노션 새 항목 5건: 완료 2(= 11/12 직접 보고 2건, 자동소싱 맥 설치판) · 개인 3([결정] 데이트 식당 페이지 포함) → 일정·우선순위 추가 없음, 최근 [결정]은 사업 결정이 없어 그대로 · 플라우드 11/12 녹음 2건(세무사 상담 134분 · 개인 메모 58초)에서 토탈샵 세무사 상담 후속 → 노션 새 항목 3건(11/30 P1, 기한 추정) → 일정 395 → 398 · 우선순위 새 항목 창 11/6~(11/5 등록 8줄은 일반 줄로 — P0 가을 3주 코칭·메이브님 통화·토요일 상담 통화·자동등록 테스트판 2건 / P1 박태경 런칭 3건·가을 소명자료·돈벌쥐 PD 에이전시 / P2 1월 신규 강의 런칭), 새 줄 1(P1 토탈샵 세무사 상담 후속 3건 묶음) · 허브: 키티티 토탈샵 줄에 11/12 세무사 상담 요지·새 항목 3건, 변경등기 줄 '세무사 미팅 진행됨(법인 안건은 확인 필요)', 툴박스 줄에 11/12 직접 보고 2건(맥 설치판) · [결정 필요] 11건 그대로 · 상황판: 노션 [보고] 12건 전부 피드에 있음(이관 0), 11/12 직접 보고 2건(완료, 막힘 0) · 유니버스 이슈 0</li>
  <li>11/12 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음(미완료+기한 387 중 일정 밖 12건 = 의도된 제외 8 + 데이트 준비 3 + 11/11 등록 '11/12 명동 일정'(목표 '사업 외 개인') 1 — 그 항목의 14:00 세무사 미팅 시각만 허브·일정 제목에 반영) · 11/11 노션 새 항목 7건: 11/11 저녁 채팅의 스월백 5건(이미 반영 — [결정] 1 완료·기한 4건)·개인 2건(DVD 구매 P3·명동 일정) → 일정·우선순위 추가 없음 · 플라우드 11/11 녹음 2건(물류 역할 논의 77분 · 루크 메모 26초)에서 회사 몫 Action Item → 노션 새 항목 3건(P0 2 · P1 1, 기한 추정) + 전체 회의 소집 기한 11/20 → 11/17(화) 수정 → 일정 392 → 395 · 우선순위 새 항목 창 11/5~(11/4 등록 9줄은 일반 줄로 — P0 자동소싱 주소값·300억 P0 3건·코칭 P0 5건·저장소 분리 / P1 물류 수익 배분·수강 신청자 확인·코칭 P1 5건·주소값+비밀번호 / P2 물류 파트너 이사 등재), 새 줄 3(P0 물류 현장 검증·가을님 자료 / P1 창고·전산 단순화) · 최근 [결정]은 11/11 결정이 전날 저녁에 이미 올라가 그대로 · 허브: 물류팀 보고 체계·초월스토리·변경등기(세무사 14:00) 줄 갱신 · 상황판 [보고] 이관 0건(노션 [보고] 12건 전부 피드에 있음) · 11/11 직접 보고 0건 · 유니버스 이슈 0건</li>
  <li>11/11 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음(미완료+기한 386 중 일정 밖 11건 = 의도된 제외 8 + 데이트 준비 3, 그대로) · 11/10 노션 새 항목 2건은 모두 완료(11/10 직접 보고 2건과 같음 — 원크루 사이트 공개 34번 긴 칼럼 · 꼬리물기 카드 할인 셈 수정, P·기한 없음) → 일정·우선순위 변동 없음 · 플라우드 11/10 녹음 3건(상담 30분 · 운영 회의 70분 · 물류 현안 진단 74분)에서 루크 몫 Action Item → 노션 새 항목 8건(P0 3 · P1 4 · P2 1, 기한 전부 추정) → 일정 392 → 400 · 우선순위 새 항목 창 11/4~(11/3 등록 6줄은 일반 줄로 — P0 돈벌쥐 PD 후속·가을 계약서 후속 6건 / P1 돈벌쥐 PD 후속 3건·가을 계약서 P1 2건·키티티 링크 홈 / P3 [보류] 가을 최소 보장), 새 줄 4(P0 물류 3건 묶음 · P1 물류 3건 묶음·복수 플랫폼 · P2 재상담 확인) · 최근 [결정]은 새 결정이 없어 그대로 · 허브: 물류팀 보고 체계·스월백(11/9 촬영 언급은 확인 필요)·셀러 멤버십·초월스토리·인베이더·툴박스·문의 대응 줄에 11/10 회의·보고 요지 · 상황판 [보고] 이관 0건(노션 [보고] 12건 전부 피드에 있음) · 11/10 직접 보고 2건(모두 완료, 막힘 0) · 유니버스 이슈 0건</li>
  <li>11/10 갱신: 일정에 있던 항목 중 완료로 바뀐 것 2건 제거 — 식스 엔진 1달 목표(~11/17, 11/9 노션 완료) · [결정 필요] 연애상담 코스·앱 제작 정지 여부(10/31, 11/9 노션 완료) → 394 → 392 · 우선순위에서 완료 항목 줄 2개 제거(연애상담 [결정 필요] · 10/21 전략 재점검 루크 몫 6건) · 기한·제목이 바뀐 항목 없음(미완료+기한 386 중 일정 밖 11건 = 의도된 제외 8 + 데이트 준비 3, 기준선 그대로) · 11/9 노션 새 항목 0건(11/9 06:41 뒤 등록된 것은 그날 실행이 만든 2건뿐) · [결정] 새 항목 없음 · 플라우드 11/9 녹음 2건은 개인 메모 → 노션 새 항목 0건 · 우선순위 새 항목 창 11/3~(11/2 등록 3줄을 일반 줄로 이동: P0 멘토루크 예약시스템 · P1 돈벌쥐 PD 후속 6건 · P2 애드센스 실적) · 상황판 [보고] 이관 0 · 유니버스 이슈 0</li>
  <li>11/9 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음(11/7 대정리 뒤 기준선 그대로: 미완료+기한 386 중 일정 밖 11건 = 의도된 제외 8 + 데이트 준비 3) · 11/8 노션 새 항목 25건: 완료 6건([결정] 5 — 화장품 도매 창고 컨셉·'가을' 호칭 폐기 / 임원전용 사이트 Cloudflare / 바코드 통합 재고 / 13시 이후 출고 취소 불가 / 입고 동선 — + 개인 1) · '사업 외 개인'(데이트 준비) 3건 제외 · 기한 있는 미완료 16건 일정 추가 — 가을 대표님 강의 런칭 P0 7건(11/15)·P1 4건(11/30) · 물류·3PL P0 1건(리나님 역할 재정의 11/15)·P1 3건(11/30) · 임원전용 사이트 배포 마무리(11/15 P0) · 플라우드 11/7 녹음 → 노션 새 항목 2건(세무사 미팅 11/12 P0 · 업체 미팅 11/19 P1) → 일정 376 → 394 · 최근 [결정] 5건 교체 · 우선순위 창 11/2~(11/1 등록 4줄 일반 줄로 이동, 새 줄 P0 4·P1 3) · P0 제목 ~11/15, P1 제목 ~11/30 · 허브: 임원전용 사이트 줄 신설, 초월스토리·물류·법인·토탈샵 줄에 11/8 요지, 식스 엔진 줄 한 주 밀기 · [결정 필요] 11건 그대로 · 상황판 [보고] 이관 0 · 유니버스 이슈 0</li>
  <li>11/8 갱신: <b>11/7 낮 액션보드 대정리 반영</b> — 루크가 노션 미완료 896건 중 329건을 휴지통으로 이동(30일 복구 가능 · '나중에 할 안건' 페이지 95건) → 일정에 있던 항목 중 노션에서 사라진 239건을 일정에서 제거(599 → 360), 우선순위 페이지에서 같은 항목 77줄 제거, 허브 줄 3개(목표 달성 브랜드 채널 · 역직구 위너 시스템 · 아임웹 정리) 제거·4개는 남은 노션 항목으로 링크 교체 · 완료로 바뀐 기존 일정 0건 · 기한·제목 변경 0건 · 11/7 노션 새 항목 25건: 완료 8건([보고] 대정리 1 · [결정] 6 · 자동등록 v243 1) · 기한 있는 미완료 16건 일정 추가(376건) — 300억 엑시트 4(법인 전환 [결정 필요]·물류 수익 구조 [결정 필요]·보부상 사례·패시브 인컴 세션) · 인베이더 종료 대비 2(6기 수익 계산·해지계약서 검토) · 셀러 멤버십 3(파일럿 설계·충돌 규칙 [결정 필요]·[검토] 등록 대행) · 강의업체 이전 2(보험·적금 모델 구조·금융상품 제휴 전 확인) · 스월백 3,000만 회수 계산 · 가을 런칭 기획 · 창고 택배비 결제 분리 결정 · 쇼츠 퍼널 테스트 · [검토] 저축 챌린지 · P3 기한 없는 1건(youtube-agent-skill)은 우선순위에만 · 미완료+기한 367 중 일정 밖 8건은 의도된 제외('사업 외 개인' 6 · 시작 전 [결정] 2) · 최근 [결정]은 11/7 6건으로 교체 · 플라우드 11/7 녹음 없음 · 상황판: [보고] 액션보드 대정리 1건 이관, 11/7 직접 보고 4건(키티티 QR·통계·GEO, 모두 완료) · 유니버스 이슈 0</li>
  <li>11/7 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 11/6 노션 새 항목 25건(11/6 06:41 조회 뒤 등록한 2건 제외 23건): 완료 17건(11/6 직접 보고 17건과 같음 — 거인의 창고 2·3판·취소·반품·마감 카운트다운·2주차 자료·접근 조이기·v241·v242) · '사업 외 개인'(데이트 준비) 3건 제외 · 기한 있는 미완료 2건 일정 추가 — 대학교 광고지 QR 유입 통계(11/14 P0) · 쇼핑몰 5곳 구매 교육자료 검토(11/30 P1) · P·기한 없는 1건(【최우선】 결제 시스템 실제 열기, 진행 중)은 허브 툴박스 줄에만 + 플라우드 11/6 심○○ 대표님 보충 통화·11/6 상담 녹음 루크 Action Item → 노션 새 항목 4건(11/6 P0·11/7 P0·11/9 P0·11/10 P1, 기한 추정) → 일정 593 → 599 · 미완료+기한 646 중 일정 밖 71건 = 의도된 제외 68건 + 오늘 제외 3건(조회 뒤 추가한 4건은 다음 날 조회에 들어옴) · 완료 563 · 최근 [결정] 변동 없음(11/5 1 + 11/4 4 + 11/3 1) · 우선순위 새 항목 창 10/31~(10/30 등록 1줄 — P0 자동등록 프로그램 전면 개편 — 일반 줄로), 새 줄 3(P0 2 · P1 1) · P0 제목 ~11/8 유지 · 허브: 툴박스 줄에 11/6 직접 보고 17건·결제 시스템 최우선·교육자료·보충 통화·상담 녹음, 11/6 기한 4건(촬영 장소·PD 식사 미팅·이○○ 세션·심○○ 보충) 지남·노션 미완료 표기 · [결정 필요] 8건 그대로 · 상황판: 노션 [보고] 새 이관 0건(11건 전부 피드에 있음), 11/6 직접 보고 17건(완료 16·진행 중 1, 막힘 0), 피드 268건 · 유니버스 이슈 0건</li>
  <li>11/6 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 11/5 노션 새 항목 8건(11/4 밤 플라우드 등록분 6건 제외): [결정] 1건(루크·메이브님 현 강의업체 강의 해지) · 기한 있는 미완료 4건 일정 추가 — 토요일 상담 통화(11/7 P0) · 메이브님과 통화 — 새 수익 모델(11/8 P0) · 돈벌쥐 PD 연결 에이전시 미팅(11/30 P1) · 1월 신규 강의 런칭 준비(메이브님, 12/31 P2) · P 있고 기한 없는 2건(자동등록 v237·v239 테스트판)은 우선순위 새 항목에만 · P·기한 없는 1건(창고 사서함·재고)은 허브 툴박스 줄에만 + 플라우드 11/5 박○○ 대표님 미팅 루크 Action Item → 노션 새 항목 2건(11/7·11/15, 기한 추정) → 일정 587 → 593 · 미완료+기한 639 중 일정 밖 72건 = 10/23부터의 의도된 제외 68건 + 오늘 추가한 4건(조회 뒤 추가) · 완료 546 · 최근 [결정] 맨 위에 11/5 1건, 11/3 8% 광고비 계상 빠짐 · 우선순위 새 항목 창 10/30~(10/29 등록 7줄 — P0 코칭 알바·최은봉 9회차·상표 출원·토탈샵 전환 / P1 가을 10/28 세션 후속·최은봉 회사소개서 / P2 라이브 출연 협의 — 일반 줄로), 새 줄 6(P0 3 · P1 2 · P2 1) · P0 제목 ~11/8 유지 · 허브: 인베이더 줄에 11/5 미팅·[결정]·새 항목 6건, 툴박스 줄에 11/5 직접 보고 3건·자동등록 v237·v239, 11/5 기한 2곳(손익분기 고지·위생과 문의) 지남 표기 · [결정 필요] 8건 그대로 · 상황판: 노션 [보고] 새 이관 0건(11건 전부 피드에 있음), 11/5 직접 보고 3건(완료 2·진행 중 1, 막힘 0), 피드 251건 · 유니버스 이슈 0건</li>
  <li>11/5 갱신: 일정에 있던 항목 중 완료로 바뀐 것 1건 제거(민트 건 주간 정기 회의 첫 회 — 11/4 저녁 채팅에서 완료 처리) · 기한·제목이 바뀐 항목 없음 · 11/4 노션 새 항목 54건(완료 19건 = 11/4 직접 보고 14건과 같은 일 + 정복녀 9회차·박태경 8회차 교육자료·원크루 책장 2호·회의록 + [결정] 4건 / 미완료 35건 중 스스로 월백 리턴즈 17건은 11/4 저녁 채팅이 이미 일정에 넣음 · 나머지 기한 있는 사업 항목 16건 일정 추가 — 300억 엑시트 4건·코칭·자료실 9건·소싱 주소값+비밀번호·공유 저장소 결정·최은봉 9회차 / P·기한 없는 2건(키티티 스킨·예약 주소)은 허브에만) + 플라우드 11/4 녹음에서 노션 새 항목 6건(가을 3주 코칭 3 · 박태경 강의 런칭 3) → 일정 566 → 587 · 최근 [결정]에 11/4 스스로 월백 4건 추가, 11/3 1건·10/31 1건·10/23 2건 빠짐 · 우선순위 새 항목 창 10/29~(이동 줄 없음), 새 줄 8 · 허브: 300억 엑시트 새 줄 · 원크루 줄에 11/4 세션 3건 · 툴박스 줄에 11/4 직접 보고 14건·노션 등록분 · 키티티 줄에 상담 사이트 5건 · [결정 필요] 8건 그대로 · 상황판: 노션 [보고] 새 이관 0건(11건 전부 피드에 있음), 11/4 직접 보고 14건 중 막힘 1건(키티티 로고 파일 미전달)은 뒤이은 완료 보고로 해소, 피드 248건 · 유니버스 이슈 0건</li>
  <li>11/4 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 11/3 노션 새 항목 27건(완료 14건 = 11/3 직접 보고 7건과 같은 일 + 자동등록 v236·재생목록 대표 이미지·쇼츠 5편·키티티 리틀리형 개편 + [결정] 3건 / 미완료 13건 중 기한 있는 사업 항목 8건 일정 추가 — 가을 계약서 검토 후속 P0 6건(11/7)·수수료 요율표(11/10)·광고·운영비 상한(11/30) / '사업 외 개인' 2건(블럭마트 기업 실사·와인) 제외 / P 있고 기한 없는 3건(키티티 링크 홈 내용 · [보류] 2건)은 우선순위 새 항목에만) + 플라우드 11/3 녹음에서 노션 새 항목 4건 → 일정 540 → 552 · 최근 [결정]에 11/3 가을 계약서 3건 추가, 10/23 3건 빠짐 · 우선순위 새 항목 창 10/28~(이동 줄 없음), 새 줄 8 · 허브: 초월스토리 줄에 11/3 계약서 검토(클로드 페이지 gaeul-contract/)·노션 10건, 툴박스 줄에 11/3 직접 보고 7건·수강생 녹음 4건, 물류 줄에 11/3 물류 회의, 6기 줄에 쇼츠·강의 정리 페이지·11/3 강의, 키티티 줄에 리틀리형 개편 · [결정 필요] 8건 그대로 · 상황판: 노션 [보고] 새 이관 0건(11건 전부 피드에 있음), 11/3 직접 보고 8건 모두 완료(막힘 0), 피드 234건 · 유니버스 이슈 0건</li>
  <li>11/3 갱신: 일정에 있던 항목 중 완료로 바뀐 것 없음 · 기한·제목이 바뀐 항목 없음 · 11/2 노션 새 항목 24건(완료 14건 = 11/2 직접 보고 10건과 같은 일 + 자동등록 로그인·v235 등) 중 기한 있는 6건(돈벌쥐 PD 통화 준비 4건+[검토] 4분할 11/2 · '스스로 월백' 법인 명의 11/8)을 일정에 추가 · 플라우드 11/2 돈벌쥐 PD님 통화(44분) 루크 Action Item → 노션 새 항목 4건(11/4 P0 · 11/4 · 11/6 · 11/14, 기한 추정)도 일정에 추가 → 530 → 540 · 우선순위 창 10/27~(10/26 등록 2줄 — P0 배너 캔바 편집본 · P1 배너 제작 — 은 일반 줄로), 새 줄 5(P0 2 · P1 2 · P2 1) · 허브 돈벌쥐 PD 줄에 11/2 페이지·통화 요지, 툴박스 줄에 11/2 직접 보고 10건·수강생 녹음 4건 · 최근 [결정] 새 것 없음(최신 10/31) · 상황판 [보고] 이관 0(노션 [보고] 11건 전부 피드에 있음), 직접 보고 10건 모두 완료, 막힘 0 · 유니버스 이슈 0</li>
  <h3>프로젝트 기록</h3>
  <ul><li>내 연봉 10억 만들기 프로젝트의 overview · principles · ways-of-working · luke-toolbox · 3pl-service</li></ul>
</div>

<h2>갱신 방법</h2>
<div class="card">
  <ul class="list">
    <li><div class="t">완료 체크</div><div class="m">각 항목 앞 체크박스 → 이 기기에 저장되고 줄이 그어짐. 하단 '완료 목록 복사'를 눌러 클로드 채팅에 붙여넣으면 클로드가 노션을 완료 처리하고 페이지를 다시 만들어 올림. 노션 ↗ 링크가 있는 항목은 노션에서 완료로 바꿔도 됨.</div></li>
    <li><div class="t">수동</div><div class="m">클로드에게 "10억 페이지 갱신"이라고 하면 노션·플라우드·최근 대화를 다시 읽고 파일 전체를 새로 써서 push합니다. 링크는 ?v=숫자를 올려서 공유.</div></li>
    <li><div class="t">자동</div><div class="m">매일 06:40 스케줄 작업이 노션 액션보드(완료 제거·새 기한 추가)와 플라우드 최근 2일 녹음(루크 담당 Action Item → 노션 새 항목)을 읽고 build.py 전체를 새로 써서 push합니다 (9/30 결정).</div></li>
    <li><div class="t">구조</div><div class="m">build.py 하나가 모든 index.html을 생성. CSS·JS 인라인, 외부는 구글 폰트만. 검색엔진 noindex.</div></li>
  </ul>
</div>

<h2>주의</h2>
<div class="card gold">
  <p style="font-size:14px">협력자 이름과 계획 금액이 들어 있으니 링크는 팀 내부에만 공유하세요. 수강생 소송 건은 이름을 뺐고, 건강·개인 관계 기록은 넣지 않았습니다.</p>
</div>
"""

# ---------------------------------------------------------------- 지영 설문지 발표
SURVEYTALK = """
<h1>지영 설문지 발표 — 쪽마다 할 말</h1>
<p class="note">이 페이지만 보고도 발표할 수 있게 <b>지적 원문 · 실제 문항 문구 · 고친 이유</b>를 다 넣었습니다. 흐름은 <b>① 받은 피드백 → ② 고친 것은 몇 쪽에 어떻게 → ③ 안 고친 것은 왜</b> 세 토막입니다.</p>
<div class="card accent" style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">
  <div style="flex:1;min-width:0">
    <h3 style="margin:0 0 2px">전자책 (PDF 16쪽)</h3>
    <div class="note" style="margin:0">이 페이지와 같은 내용을 A4 16쪽으로. 인쇄하거나 폰에 받아 두고 보세요.</div>
  </div>
  <a class="btn pri" href="guide.pdf" style="text-decoration:none;white-space:nowrap">PDF 내려받기</a>
</div>

<div class="card accent">
  <h3>반드시 남겨야 할 한 문장</h3>
  <p style="font-size:16px;margin:6px 0 0;font-family:'Gowun Dodum',sans-serif;line-height:1.6">원척도에 원래 있던 문제는 자료 없이 손대지 않았고,<br>제 번안에서 생긴 문제는 바로 고쳤습니다.</p>
  <div class="note">③ 들어갈 때 한 번, 마무리에 한 번 — 두 번 말합니다.</div>
</div>

<h2>먼저 외울 것 <small>연구가 뭐냐고 물으면 이것만</small></h2>
<div class="card">
  <dl class="ov">
    <dt>제목</dt><dd><b>1인 헤어·메이크업 사업자의 디지털 마케팅 자기효능감이 마케팅 성과에 미치는 영향</b> : 플랫폼 활용의 매개효과 <span class="tag">가제</span></dd>
    <dt>대상</dt><dd>네이버 스마트플레이스에 등록하고, 헤어 또는 메이크업을 주 시술로 <b>혼자</b> 운영하며, <b>운영 1년 이상</b>인 사업자</dd>
    <dt>독립</dt><dd>디지털 마케팅 자기효능감 — 하위요인 2개 · <b>8문항 · 7점</b> · "~할 수 있다"</dd>
    <dt>매개</dt><dd>플랫폼 활용 — 하위요인 2개 · <b>10문항 · 5점</b> · "~하는 데 도움이 된다"</dd>
    <dt>종속</dt><dd>마케팅 성과 — 단일요인 · <b>4문항 · 5점</b> · "주변 샵과 비교해 ~가 늘었다"</dd>
    <dt>통제</dt><dd>연령대 · 샵 운영 기간 · 스마트플레이스 등록 기간 &nbsp;|&nbsp; 조절변수 없음</dd>
    <dt>AI부</dt><dd>AI 검색환경 6문항 — <b>측정 변수가 아니라 연구 배경</b>. 합산도 요인분석도 안 함</dd>
    <dt>문항</dt><dd>선별 4 + 기본 6 + 8 + 10 + 4 + 6 = <b>총 38문항</b> (선별 뺀 본 설문은 34문항)</dd>
  </dl>
  <div class="emph" style="margin-top:11px"><b>척도 출처 세 개 — 이것도 물어볼 수 있습니다</b><br>
  · 자기효능감 = Wang, Tseng, Wang &amp; Chu (2020) <b>IESES</b> 16문항 중 8문항<br>
  · 플랫폼 활용 = Tajudeen, Jaafar &amp; Ainin (2018) 13문항 중 <b>2개 하위요인 10문항</b><br>
  · 마케팅 성과 = Vorhies &amp; Morgan (2005) <b>Market Effectiveness</b> 4문항</div>
</div>

<h2>세 토막 <small>5분 기준</small></h2>
<div class="card">
  <div class="steps">
    <div><b>1:00</b>①<br>받은 피드백</div>
    <div><b>2:00</b>②<br>고친 것 8건</div>
    <div><b>1:30</b>③<br>안 고친 것 3건</div>
    <div><b>0:30</b>—<br>마무리</div>
  </div>
  <div class="warn">②는 한 건에 15초입니다. 전·후만 읽고 넘기세요. 여기서 설명을 늘리면 ③이 날아갑니다.</div>
</div>

<h2>① 받은 피드백 <small>1:00 · 2쪽</small></h2>
<div class="card">
 <div class="pg">
  <div class="pgn"><b>2</b><span>1:00</span></div>
  <div class="pgb">
   <div class="say">받은 피드백은 모두 <b>9건</b>입니다. 성격으로 묶으면 네 갈래였습니다. 처리 방식이 갈리는 것을 나눠 10개 항목으로 정리했고, 결과는 <b>8건 수정, 3건 미수정</b>입니다.</div>
  </div>
 </div>
 <div class="note" style="margin-top:12px">아래는 지적 원문입니다. 발표에서는 <b>굵은 부분만</b> 읽고 넘어가세요.</div>

 <h3 style="margin-top:12px">갈래 1 · 연구 범위 <span class="tag">1건</span></h3>
 <div class="fb">"제목은 1인 미용사업자로 넓게 표현되지만 <b>실제 대상은 헤어·메이크업 1인 사업자로 한정</b>되어 있습니다. 제목을 실제 대상에 맞게 구체화하거나 대상 범위를 조정하면 좋겠습니다."</div>

 <h3>갈래 2 · 척도 구조 <span class="tag">3건</span> <span class="tag p1">여기서 미수정 2건</span></h3>
 <div class="fb">"<b>3문항 중 한 문항이 삭제될 경우 문항 수가 부족해질 가능성</b>도 고려해 주세요."</div>
 <div class="fb">"촬영 장비 사용은 <b>파일 관리·플랫폼 기능 설정과 성격이 다를 수 있습니다.</b> 예비조사에서 하나의 요인으로 묶이는지 확인하면 좋겠습니다."</div>
 <div class="fb">"고객 응대와 고객 상담·응대 활동은 <b>유사하게 받아들여질 수 있습니다.</b> 서로 다른 하위요인에 포함되어 있으므로 예비조사에서 중복·변별성을 확인하고 표현 구분 또는 삭제 여부를 검토하면 좋겠습니다."</div>

 <h3>갈래 3 · 설문 설계 <span class="tag">2건</span> <span class="tag p1">여기서 미수정 1건</span></h3>
 <div class="fb">"<b>직원이 있거나 스마트플레이스 미등록 응답자도 끝까지 응답한 뒤 분석에서 제외된다.</b> → 설문 앞부분에 선별 문항으로 배치하고 해당 시 설문 종료"</div>
 <div class="fb">"<b>운영·등록 기간이 1년 미만인 응답자는 최근 1년의 성과 변화를 판단하기 어려울 수 있습니다.</b> 대상의 최소 운영·등록 기간을 정하거나 비교 기준 기간을 조정할지 검토하면 좋겠습니다."</div>

 <h3>갈래 4 · 문항 표현 <span class="tag">4건</span></h3>
 <div class="fb">"<b>지역 내 샵이 차지하는 비중은 응답자가 판단하기에 추상적</b>일 수 있습니다. 시장점유율이라는 원척도의 의미를 유지하면서 쉽게 이해할 수 있는 표현으로 보완할 수 있는지 검토하면 좋겠습니다."</div>
 <div class="fb">"<b>1인 샵은 매출 대부분이 단골에서 나올 수 있어 두 문항이 겹칠 수 있다.</b> → MP2를 '전체 매출', MP3를 '기존 고객 매출'로 변경"</div>
 <div class="fb">"<b>'표시된 것'(샵 이름인지 리뷰 인용인지)과 '영향'(긍정·부정 방향)이 모호하다.</b> → 표시 형태와 영향의 방향을 구체적으로 명시"</div>
 <div class="fb">"<b>'거의 없다'와 '1시간 미만'이 비슷하다.</b> → 두 구간 통합"</div>

 <div class="emph"><b>①을 닫는 한 마디</b> — "앞의 세 갈래는 대부분 고쳤고, 고치지 않은 세 건은 전부 <b>척도 구조</b>와 <b>설문 설계</b>에서 나왔습니다. 이유는 뒤에서 말씀드리겠습니다."</div>
</div>

<h2>② 고친 것 — 몇 쪽에 어떻게 <small>2:00 · 3 → 4 → 5 → 6쪽</small></h2>

<div class="card">
 <div class="pg">
  <div class="pgn"><b>3</b><span>0:15</span></div>
  <div class="pgb">
   <h3>수정 ① 제목을 실제 대상에 맞춤</h3>
   <div class="fb">지적 — 제목은 '1인 미용사업자'인데 실제 대상은 헤어·메이크업뿐이라 네일·피부·속눈썹이 빠진다</div>
   <div class="ba2">
     <div class="b">1인 <b>미용사업자</b>의 디지털 마케팅 자기효능감이 마케팅 성과에 미치는 영향</div>
     <div class="a">1인 <b>헤어·메이크업 사업자</b>의 디지털 마케팅 자기효능감이 마케팅 성과에 미치는 영향</div>
   </div>
   <div class="why2">선생님이 주신 선택지는 둘이었습니다. 대상을 넓히거나, 제목을 고치거나. <b>넓히면 업종을 통제변수로 넣어야 해서 표본이 더 필요</b>합니다. 제목을 고치면 측정도구를 하나도 안 건드립니다. 제목 변경은 지도교수님 승인이 필요해 <b>가제</b>로 적었습니다.</div>
  </div>
 </div>
</div>

<div class="card">
 <div class="pg">
  <div class="pgn"><b>3</b><span>0:15</span></div>
  <div class="pgb">
   <h3>수정 ② 플랫폼 운영 3문항 → 4문항</h3>
   <div class="fb">지적 — 3문항 중 하나가 삭제되면 문항 수가 부족해진다</div>
   <div class="ba2">
     <div class="b">IESES 요인 2(기술 활용) 4문항 중 <b>3문항만 선별</b> (6·8·9번). 7번은 "미용업에 과한 기술 수준"이라며 제외했었음</div>
     <div class="a">요인 2의 <b>4문항 전체</b> 채택 (6·7·8·9번). 7번을 SE2로 되살림<br><span class="en">IESES 7번 "I can install and manipulate basic types of computer hardware to help my business"</span><br>→ "나는 샵 운영에 쓰는 기기를 설치하고 다룰 수 있다 (컴퓨터·태블릿·프린터 등)"</div>
   </div>
   <div class="why2">한 문항이 빠지면 2문항이 되어 하위요인이 성립하지 않습니다. <b>요인을 통째로 쓰면 여유가 생기고, 제가 임의로 골랐다는 지적도 함께 풀립니다.</b></div>
  </div>
 </div>
</div>

<div class="card">
 <div class="pg">
  <div class="pgn"><b>4</b><span>0:15</span></div>
  <div class="pgb">
   <h3>수정 ③ MP4 — 시장점유율의 비교 기준 명시</h3>
   <div class="fb">지적 — '차지하는 비중'은 응답자가 판단하기에 추상적이다</div>
   <div class="ba2">
     <div class="b">우리 지역의 비슷한 샵들 중에서 우리 샵이 차지하는 <b>비중</b>이 커졌다</div>
     <div class="a">우리 지역의 비슷한 샵들 <b>전체를 100이라고 볼 때</b>, 그중 우리 샵이 차지하는 <b>몫</b>이 커졌다<br><span style="font-size:12.5px;color:var(--muted)">(보조 설명) 우리 지역에서 헤어·메이크업을 받는 손님 전체 가운데 우리 샵에 오는 비율</span></div>
   </div>
   <div class="why2">원척도 <span class="en">"Market share growth relative to competitors"</span>의 점유율 의미는 두고, <b>무엇을 분모로 보고 답할지만 숫자로 못 박았습니다.</b> '비중'만으로는 매출 비중인지 손님 비중인지 알 수 없어 손님 기준임을 밝혔습니다.</div>
  </div>
 </div>
</div>

<div class="card">
 <div class="pg">
  <div class="pgn"><b>4</b><span>0:15</span></div>
  <div class="pgb">
   <h3>수정 ④ MP2·MP3 — 전체 매출과 단골 매출 구분</h3>
   <div class="fb">지적 — 1인 샵은 매출 대부분이 단골에서 나와 두 문항이 겹친다</div>
   <div class="ba2">
     <div class="b">MP2 매출이 늘었다 &nbsp;/&nbsp; MP3 단골 고객에게서 나오는 매출이 늘었다</div>
     <div class="a">MP2 <b>샵 전체 매출</b>이 늘었다 &nbsp;/&nbsp; MP3 <b>단골(기존) 고객</b>에게서 나오는 매출이 늘었다</div>
   </div>
   <div class="why2">지적대로 1인 샵은 두 값이 거의 같을 수 있습니다. 다만 <b>원척도가 두 문항으로 나눠 둔 것</b>이라 합치지 않고 수식어만 붙였습니다. 원척도도 <span class="en">"Growth in sales revenue"</span>(전체)와 <span class="en">"Increasing sales to existing customers"</span>(기존 고객)로 나눠 둡니다. 두 문항의 상관이 지나치게 높으면 예비조사에서 다시 봅니다.</div>
  </div>
 </div>
</div>

<div class="card">
 <div class="pg">
  <div class="pgn"><b>5</b><span>0:20</span></div>
  <div class="pgb">
   <h3>수정 ⑤ 참여 대상 확인을 맨 앞으로</h3>
   <div class="note" style="margin-top:0">다른 분들도 바로 쓸 수 있는 부분 — '공통 수정사항'으로 불릴 가능성이 큼</div>
   <div class="fb">지적 — 직원이 있거나 미등록인 분도 끝까지 응답한 뒤 분석에서 제외된다</div>
   <div class="ba2">
     <div class="b">Ⅰ부 기본사항 5번(직원 유무)·6번(등록 기간)에 섞여 있었고, 해당하지 않아도 <b>끝까지 응답한 뒤 분석에서 제외</b></div>
     <div class="a">설문 맨 앞에 <b>「참여 대상 확인」 4문항 신설</b>. 하나라도 '아니오'면 그 자리에서 종료<br>S1 주 시술이 헤어 또는 메이크업인지 · S2 혼자 운영하는지 · S3 스마트플레이스 등록 여부 · S4 운영 1년 이상인지</div>
   </div>
   <div class="why2">대상이 아닌 분이 8~10분을 쓰는 일이 없어지고, 회수하고 버리는 설문지도 줄어듭니다. Ⅰ부에서는 <b>직원 유무 문항을 삭제</b>해 7문항이 6문항이 됐습니다.</div>
  </div>
 </div>
</div>

<div class="card">
 <div class="pg">
  <div class="pgn"><b>5</b><span>0:15</span></div>
  <div class="pgb">
   <h3>수정 ⑥ 최소 운영 기간 1년</h3>
   <div class="fb">지적 — 운영·등록 1년 미만은 최근 1년의 성과 변화를 판단하기 어렵다</div>
   <div class="ba2">
     <div class="b">운영 기간 제한 없음. Ⅰ부 보기에 '1년 미만' 포함. Ⅳ부는 "최근 1년"을 기준으로 질문</div>
     <div class="a">선별 <b>S4에 "운영 1년 이상"</b> 추가. Ⅰ부 운영 기간 보기에서 '1년 미만' 삭제. <b>Ⅳ부의 "최근 1년" 기준은 그대로</b></div>
   </div>
   <div class="why2">두 선택지 중 <b>대상을 좁히는 쪽</b>을 골랐습니다. 비교 기간을 6개월로 줄이면 짧은 기간의 변화를 성과로 읽어야 합니다. <b>등록 기간은 안 잘랐습니다 — ③에서 설명합니다.</b></div>
  </div>
 </div>
</div>

<div class="card">
 <div class="pg">
  <div class="pgn"><b>6</b><span>0:15</span></div>
  <div class="pgb">
   <h3>수정 ⑦ AI2·AI6 — 묻는 대상과 방향을 분명히</h3>
   <div class="fb">지적 — '표시된 것'(샵 이름인지 리뷰 인용인지)과 '영향'(긍정·부정 방향)이 모호하다</div>
   <div class="ba2">
     <div class="b">AI2 우리 샵이 그 AI 요약에 <b>표시된 것</b>을 보신 적이 있습니까?<br>AI6 AI 요약이 우리 샵 홍보에 <b>영향을 준다</b>고 느끼십니까? → ① 전혀 그렇지 않다 ~ ⑤ 매우 그렇다</div>
     <div class="a">AI2 네이버에서 우리 지역 미용 업체를 검색했을 때, AI 요약 안에 <b>우리 샵 이름이 나온 것</b>을 보신 적이 있습니까?<br>AI6 AI 요약이 우리 샵을 알리는 데 <b>도움이 된다</b>고 느끼십니까? → ① 전혀 그렇지 않다 ~ ⑤ 매우 그렇다</div>
   </div>
   <div class="why2">AI2는 표시 형태를 <b>샵 이름 하나로 특정</b>했습니다. 리뷰 인용까지 포함하면 응답자마다 다른 걸 떠올립니다. AI6는 <b>보기가 '전혀 그렇지 않다~매우 그렇다'인데 문항이 '영향'을 물으면 부정적 영향을 받은 분은 표시할 데가 없습니다.</b> 문항과 보기의 방향을 맞춘 것입니다.</div>
  </div>
 </div>
</div>

<div class="card">
 <div class="pg">
  <div class="pgn"><b>6</b><span>0:10</span></div>
  <div class="pgb">
   <h3>수정 ⑧ 주당 홍보 시간 — 겹치는 구간 통합</h3>
   <div class="fb">지적 — '거의 없다'와 '1시간 미만'이 비슷하다</div>
   <div class="ba2">
     <div class="b">① 거의 없다 ② 1시간 미만 ③ 1~3시간 ④ 3~5시간 ⑤ 5시간 이상</div>
     <div class="a">① <b>1시간 미만</b> ② 1~3시간 ③ 3~5시간 ④ <b>5~10시간</b> ⑤ <b>10시간 이상</b></div>
   </div>
   <div class="why2">응답자가 구분할 수 없는 같은 구간이라 합쳤습니다. 비는 칸은 <b>위쪽을 쪼개는 데</b> 썼습니다 — 전업처럼 매달리는 분과 주 5시간 쓰는 분이 같은 칸에 들어가 있었습니다.</div>
  </div>
 </div>
</div>

<div class="card blue">
  <h3>②를 닫으며 한 쪽만 — 18쪽</h3>
  <div class="note" style="margin-top:4px">"앞의 수정이 실제 설문지에는 이렇게 들어갔습니다. 맨 앞 네 문항이 참여 대상 확인이고, '아니오'면 여기서 종료된다고 응답자에게 알립니다."</div>
  <dl class="skiprow" style="margin-top:9px">
    <dt>11</dt><dd>자기효능감 8문항 — 늘어난 SE2가 들어간 모습 (수정 ②)</dd>
    <dt>14</dt><dd>선별 4문항 · 일반적 특성 6문항 (수정 ⑤)</dd>
    <dt>18</dt><dd><b>실제 배포용 설문지 맨 앞</b> — '아니오 → 설문이 종료됩니다'</dd>
    <dt>21</dt><dd>Ⅳ부 마케팅 성과 · Ⅴ부 AI — 수정 ③④⑦의 최종 문항</dd>
  </dl>
</div>

<h2>③ 안 고친 것 — 왜 <small>1:30 · 이 발표의 중심</small></h2>
<div class="card gold">
  <div class="note" style="margin-top:0">들어가는 말 — "세 건은 고치지 않았습니다. <b>지적이 틀려서가 아니라, 지금 고치면 오히려 문제가 생기거나 자료 없이는 판단할 수 없어서</b>입니다."</div>
</div>

<div class="card gold">
 <div class="pg">
  <div class="pgn q"><b>7</b><span>0:35</span></div>
  <div class="pgb">
   <h3>미수정 ① 촬영 장비 문항을 분리하지 않음</h3>
   <div class="fb">지적 — "촬영 장비 사용은 파일 관리·플랫폼 기능 설정과 성격이 다를 수 있습니다."</div>
   <div class="note" style="margin-top:0"><b>문제가 된 네 문항 (Ⅱ부 플랫폼 운영 · 11쪽)</b></div>
   <dl class="skiprow" style="margin-top:6px;grid-template-columns:34px 1fr">
     <dt>SE1</dt><dd>나는 우리 샵의 사진·영상 파일을 정리하고 관리할 수 있다 <span class="en">IESES 6번</span></dd>
     <dt>SE2</dt><dd>나는 샵 운영에 쓰는 기기를 설치하고 다룰 수 있다 <span class="en">IESES 7번</span></dd>
     <dt>SE3</dt><dd><b>나는 우리 샵 홍보에 필요한 촬영 장비를 다룰 수 있다</b> <span class="en">IESES 8번 — 지적받은 문항</span></dd>
     <dt>SE4</dt><dd>나는 온라인 플랫폼의 기능을 설정하고 사용할 수 있다 <span class="en">IESES 9번</span></dd>
   </dl>
   <div class="say">맞는 지적입니다. 그런데 <b>이 네 문항은 제가 묶은 게 아니라 원척도가 '요인 2 · 기술 활용'으로 묶어 둔 것</b>입니다. 자료를 한 건도 받지 않은 상태에서 제가 먼저 쪼개면 원척도의 요인구조를 근거 없이 바꾸는 일이 됩니다. 대신 말씀대로 <b>예비조사에서 하나로 묶이는지 확인</b>하고, SE3가 떨어져 나가도 3문항이 남도록 <b>문항 수를 4개로 늘려 뒀습니다.</b></div>
  </div>
 </div>
</div>

<div class="card gold">
 <div class="pg">
  <div class="pgn q"><b>7</b><span>0:35</span></div>
  <div class="pgb">
   <h3>미수정 ② 겹치는 두 문항을 그대로 둠</h3>
   <div class="fb">지적 — "고객 응대와 고객 상담·응대 활동은 유사하게 받아들여질 수 있습니다. … 표현 구분 또는 삭제 여부를 검토하면 좋겠습니다."</div>
   <div class="note" style="margin-top:0"><b>문제가 된 두 문항 (Ⅲ부 플랫폼 활용 · 12쪽)</b></div>
   <dl class="skiprow" style="margin-top:6px;grid-template-columns:40px 1fr">
     <dt>PU4</dt><dd>고객 응대를 하는 데 도움이 된다 — <b>마케팅</b> 하위요인<br><span class="en">SMM4 "It provides aids to deliver customer services"</span></dd>
     <dt>PU7</dt><dd>고객 상담·응대 활동을 하는 데 도움이 된다 — <b>고객관계</b> 하위요인<br><span class="en">CR3 "Conduct customer service activities"</span></dd>
   </dl>
   <div class="say">이것도 맞습니다. 다만 영어 원문을 보시면 아시겠지만 <b>이 중복은 제 번안에서 생긴 게 아니라 원척도에 이미 있는 중복</b>입니다. 서로 달라 보이게 고치면 <b>원문에 없는 구분을 제가 만들어 넣는 셈</b>이고, 한쪽을 지우면 자료 없이 연구자 판단만으로 문항을 삭제하는 셈이 됩니다. 예비조사에서 <b>교차적재와 상관</b>을 보고 자료를 근거로 판단하겠습니다.</div>
   <div class="emph"><b>이 두 문장을 또박또박</b><br>· "제가 묶은 게 아니라 원척도가 묶은 것"<br>· "번안에서 생긴 게 아니라 원척도에 있는 중복"</div>
  </div>
 </div>
</div>

<div class="card gold">
 <div class="pg">
  <div class="pgn q"><b>8</b><span>0:20</span></div>
  <div class="pgb">
   <h3>미수정 ③ 등록 기간은 자르지 않음</h3>
   <div class="fb">지적 — "대상의 최소 운영·등록 기간을 정하거나 비교 기준 기간을 조정할지 검토하면 좋겠습니다." (운영 기간만 반영)</div>
   <div class="say">운영 기간은 1년 이상으로 잘랐지만 등록 기간은 안 잘랐습니다. 등록까지 1년으로 묶으면 <b>스마트플레이스를 최근에 시작한 분들이 빠지는데, 이 연구가 보려는 변화를 가장 크게 겪는 집단</b>입니다. 대신 등록 기간은 Ⅰ부에서 받아 <b>통제변수로</b> 넣습니다. <b>잘라내는 것보다 통계적으로 통제하는 쪽이 정보를 덜 잃습니다.</b></div>
   <div class="why2">다만 등록 6개월 미만이 많이 모이면 매개변수와 성과의 시간 순서가 어긋날 수 있어, <b>예비조사에서 등록 기간 분포를 보고 다시 여쭙겠다</b>고 문서에 적어 뒀습니다.</div>
  </div>
 </div>
</div>

<h2>마무리 <small>0:30 · 9쪽</small></h2>
<div class="card">
 <div class="pg">
  <div class="pgn"><b>9</b><span>0:30</span></div>
  <div class="pgb">
   <h3>사실 확인이 남은 것 + 판단 기준</h3>
   <div class="note" style="margin-top:0">9쪽에 '확인한 것'과 '추정이라 확인이 남은 것'을 두 표로 나눠 뒀습니다</div>
   <dl class="skiprow" style="margin-top:7px;grid-template-columns:18px 1fr">
     <dt>·</dt><dd>네일·피부까지 넓히면 시술 단가·재방문 주기가 다르다 → 업종별 통계로 확인</dd>
     <dt>·</dt><dd>1인 샵은 전체 매출과 단골 매출이 거의 같다 → 예비조사 상관계수로 확인</dd>
     <dt>·</dt><dd>운영 1년이면 '최근 1년' 상대 비교에 답할 수 있다 → 예비조사 무응답 패턴으로 확인</dd>
     <dt>·</dt><dd><b>IESES 신뢰도 α=.94는 적응 연구가 인용한 수치</b> → Wang 외(2020) 원문 대조 필요</dd>
   </dl>
   <div class="say">마지막으로, 제가 추정으로 적은 네 가지는 따로 표로 뺐습니다. 예를 들어 자기효능감 척도의 신뢰도는 <b>원 개발 논문을 직접 못 보고 적응 연구가 인용한 수치를 본 것</b>이라, 본문에 쓰지 않고 '확인 필요'로만 남겼습니다.<br><br>
   정리하면 기준은 하나였습니다. <b>원척도에 원래 있던 건 자료 없이 손대지 않았고, 제 번안에서 생긴 건 바로 고쳤습니다.</b></div>
  </div>
 </div>
</div>

<h2>넘기는 쪽 <small>질문 오면 펼칠 위치</small></h2>
<div class="card">
  <dl class="skiprow">
    <dt>1</dt><dd>표지</dd>
    <dt>10</dt><dd><b>연구 개요·연구모형</b> — "연구가 뭐냐" 질문</dd>
    <dt>12</dt><dd><b>플랫폼 활용 10문항 + 영어 원문</b> — "척도 원문 봤냐" 질문</dd>
    <dt>13</dt><dd>마케팅 성과 4문항 · AI 6문항 (설명부)</dd>
    <dt>15</dt><dd><b>참고문헌 · 지도교수님께 여쭐 것</b> — 교수님 질문 대부분이 여기로 받힘</dd>
    <dt>16</dt><dd>부록 간지</dd>
    <dt>17</dt><dd>설문 안내문</dd>
    <dt>19</dt><dd>Ⅱ부 자신감 8문항 (7점)</dd>
    <dt>20</dt><dd>Ⅲ부 플랫폼 활용 10문항 (5점)</dd>
  </dl>
</div>

<h2>나올 만한 질문 일곱</h2>
<details class="qa"><summary>제목 바꾸는 건 지도교수님께 말씀드렸나요?</summary>
<div class="a">아직입니다. <b>가제로 표기</b>했고 <b>15쪽</b> '여쭐 것' 1번에 올려 뒀습니다. 승인이 안 나면 되돌리면 되고, 측정도구는 그대로라 되돌려도 설문지는 안 바뀝니다.</div></details>

<details class="qa"><summary>겹친다는 그 두 문항, 그냥 하나 지우면 되지 않나요?</summary>
<div class="a"><b>7쪽.</b> 원척도 단계의 중복입니다(<span class="en">SMM4 "It provides aids to deliver customer services"</span> / <span class="en">CR3 "Conduct customer service activities"</span>). 자료 없이 제 판단만으로 지우면 다른 문항도 같은 논리로 지울 수 있게 됩니다. 예비조사에서 <b>교차적재와 상관</b>을 보고 지우겠습니다.</div></details>

<details class="qa"><summary>문항이 38개면 너무 많지 않나요?</summary>
<div class="a">선별 4문항을 빼면 <b>본 설문은 34문항</b>이고, 선별에서 걸리는 분은 4문항에서 끝납니다. 그래도 많다고 보시면 <b>Ⅴ부 AI 6문항을 줄이는 안</b>을 15쪽에 적어 뒀습니다. AI부는 측정 변수가 아니라 연구 배경이라 줄여도 모형에 영향이 없습니다.</div></details>

<details class="qa"><summary>운영 1년 이상으로 자르면 표본이 모이나요?</summary>
<div class="a">표본이 줄어드는 건 맞습니다. 다만 성과를 '최근 1년'으로 묻기 때문에 맞춘 것입니다. 비교 기간을 6개월로 줄이는 쪽도 있었지만 <b>측정도구에 손을 덜 대는 쪽</b>을 골랐습니다. 이 맞바꿈도 15쪽 여쭐 것 2번에 올려 뒀습니다.</div></details>

<details class="qa"><summary>척도 원문은 어디서 확인했나요?</summary>
<div class="a"><b>12쪽</b>에 문항마다 영어 원문을 나란히 실었습니다. 플랫폼 활용 13문항은 <b>Qalati 외(2021) <i>Sustainability</i> 13(1), 75의 Appendix A</b>, 자기효능감 16문항은 <b>Torres-Miranda 외(2024) <i>Frontiers in Education</i> 9:1370490 TABLE 1</b>에서 봤습니다. <b>원 개발 논문(Wang 외, 2020)은 아직 못 봐서 9쪽에 '확인 필요'로 적어 뒀습니다.</b></div></details>

<details class="qa"><summary>독립변수와 매개변수가 겹치지 않나요?</summary>
<div class="a">Ⅱ부는 <b>"~할 수 있다"</b>(할 수 있다고 믿는 정도, 7점), Ⅲ부는 <b>"~하는 데 도움이 된다"</b>(플랫폼을 어떤 목적에 쓰는지, 5점)입니다. 묻는 대상도 응답 보기도 다릅니다. 예비조사에서 <b>판별타당도</b>로 확인합니다.</div></details>

<details class="qa"><summary>AI 문항은 변수인가요?</summary>
<div class="a">아닙니다. <b>연구 배경</b>이라 하나의 점수로 합산하지 않고 요인분석·신뢰도분석도 하지 않습니다. 빈도와 백분율로 표본 특성만 기술하고, <b>통제변수로도 조절변수로도 넣지 않습니다.</b></div></details>

<h2>3분으로 줄여야 하면</h2>
<div class="card blue">
  <div class="steps">
    <div><b>0:30</b>①<br>네 갈래</div>
    <div><b>1:00</b>②<br>5쪽만</div>
    <div><b>1:10</b>③<br>7·8쪽</div>
    <div><b>0:20</b>마무리</div>
  </div>
  <div class="note">②에서는 <b>5쪽(선별문항)</b> 하나만 펴고 나머지 일곱 건은 "표현을 분명히 하거나 보기를 정리한 것들"로 묶어 한 문장에 넘깁니다. ③은 어떤 경우에도 줄이지 않습니다.</div>
</div>

<h2>발표 직전 점검</h2>
<div class="card">
  <ul class="list">
    <li>넘길 순서 외우기 — <b>2 → 3 → 4 → 5 → 6 → 18 → 7 → 8 → 9</b></li>
    <li>15쪽(여쭐 것)은 질문용으로 따로 열어 두기</li>
    <li>②는 한 건 15초 — 전·후만 읽고 넘기기</li>
    <li>숫자 세 개 — <b>피드백 9건 · 수정 8 · 미수정 3</b></li>
    <li>③ 들어갈 때와 마무리에 같은 문장 — "원척도에 있던 건 손대지 않았고, 제 번안에서 생긴 건 고쳤습니다"</li>
  </ul>
</div>

<div class="src">
  <b>근거</b>
  <ul>
    <li>지적 원문·문항 문구·쪽 번호는 「윤지영_1인 헤어·메이크업 사업자의 디지털 마케팅 자기효능감이 마케팅 성과에 미치는 영향_설문지 수정본.pdf」 21쪽 본문에서 그대로 옮김</li>
    <li>발표 시간(5분)은 수업 공지에 없어 <b>확인 필요</b> — 배분은 5분 가정값이고, 실제 시간이 다르면 비율만 유지하면 됩니다</li>
    <li>교수님 공지 원문: "토요일 수업에서는 제출한 내용을 바탕으로 공통적인 수정사항과 판단 기준을 함께 살펴보겠습니다."</li>
  </ul>
</div>
"""

# ---------------------------------------------------------------- 식스 엔진
ENGINE = '<div class="hero">\n  <h1>식스 엔진</h1>\n  <div class="sub">6개 수익 프로젝트 · 하루 하나씩 점화 · 2026.10 ~ 2027.10</div>\n  <div class="goal">\n    <div><b>4,100~4,600만</b><span>11~12월 확보 예상</span></div>\n    <div><b>7.14억</b><span>분기 4회 돌렸을 때 연간 루크 몫</span></div>\n    <div><b>3,000명</b><span>분기마다 새로 들여올 카페 회원</span></div>\n    <div><b>1.72억</b><span>기존 회원 500명의 연 잠재력</span></div>\n  </div>\n</div>\n\n<div class="card">\n  <p style="margin:0">6기통 엔진은 실린더가 하나씩 순서대로 터지지만 <b>엔진 전체는 멈추지 않습니다.</b> 오늘 터지는 실린더가 오늘의 집중 프로젝트고, 나머지 다섯은 꺼진 게 아니라 예열 상태입니다.</p>\n  <div class="note">이름이 마음에 안 드시면 바꿉니다. \'머스크 모드\', \'1억 엔진\'도 후보였습니다.</div>\n</div>\n\n<h2>여섯 개 엔진 <small>현금 기여 순</small></h2>\n<div class="card accent">\n  <div class="pg">\n    <div class="pgn"><b>1</b><span>매일</span></div>\n    <div class="pgb">\n      <h3>멘토루크 강의 판매 <span class="tag cash">현금</span></h3>\n      <p style="margin:0 0 6px">박종혁 본부장과 공동. 카페 3,000명 모집 → 10% 전환 → 1월 자사 강의 런칭.</p>\n      <div class="kv">\n        <dt>기간</dt><dd>10월 4주차 ~ 2027년 1월</dd>\n        <dt>루크 몫</dt><dd>36% (종혁 40% · 정현 24%)</dd>\n        <dt>예상</dt><dd>분기 <b>1.78억</b> · 연 4회 <b>7.14억</b> (B안)</dd>\n        <dt>병목</dt><dd>분기마다 신규 3,000명 — 광고 900만, CAC 3,000원</dd>\n      </div>\n      <div class="emph"><b>이 하나가 나머지 다섯을 전부 합친 것보다 큽니다.</b> 그래서 로테이션에서 빼고 매일 고정 블록으로 돌립니다.</div>\n    </div>\n  </div>\n</div>\n\n<div class="card">\n  <div class="pg">\n    <div class="pgn q"><b>2</b><span>화</span></div>\n    <div class="pgb">\n      <h3>신규강사 런칭 — 가을님 <span class="tag cash">현금</span></h3>\n      <p style="margin:0 0 6px">초월스토리 + 가을(정복녀) 대표님. 11월 초 촬영 → 12월 강의 → 1월 정산.</p>\n      <div class="kv">\n        <dt>루크 몫</dt><dd>PG 제외 매출의 <b>8%</b> (광고비와 무관)</dd>\n        <dt>목표</dt><dd>최소 500만원 → <b>23명</b>이면 달성</dd>\n        <dt>1억 매출 시</dt><dd><b>768만원</b></dd>\n      </div>\n    </div>\n  </div>\n</div>\n\n<div class="card">\n  <div class="pg">\n    <div class="pgn q"><b>3</b><span>수</span></div>\n    <div class="pgb">\n      <h3>거인의 도구공방 — 입문 기본 사이트 <span class="tag cash">현금</span></h3>\n      <p style="margin:0 0 6px">교육 + 프로그램 판매의 <b>기본 사이트</b>. 전자책·독서 프로젝트·툴박스가 전부 여기 올라갑니다. 전자책 판매처를 따로 두지 않습니다.</p>\n      <div class="kv">\n        <dt>역할</dt><dd>카페에서 들어온 사람이 <b>처음 돈을 쓰는 자리</b></dd>\n        <dt>상품</dt><dd>전자책 3만 · 독서 프로젝트 3만/월 · 프로그램</dd>\n        <dt>다음 칸</dt><dd>본 강의 → 일십백천 · 원크루</dd>\n        <dt>선행</dt><dd>툴박스 결제 연결(포트원)</dd>\n      </div>\n      <div class="emph">엔진 3은 미지수가 아니라 <b>퍼널의 허리</b>입니다. 여기가 비면 카페에서 본 강의까지 3개월을 맨입으로 기다려야 합니다.</div>\n    </div>\n  </div>\n</div>\n\n<div class="card">\n  <div class="pg">\n    <div class="pgn q"><b>4</b><span>목</span></div>\n    <div class="pgb">\n      <h3>앱 제작 및 판매</h3>\n      <p style="margin:0 0 6px">개발자 계정 3종(Apple · Google Play · Microsoft) 등록이 모든 배포의 앞단입니다.</p>\n      <div class="note">리드타임이 가장 깁니다. Apple 승인만 며칠. 현금까지 가장 먼 엔진.</div>\n    </div>\n  </div>\n</div>\n\n<div class="card">\n  <div class="pg">\n    <div class="pgn q"><b>5</b><span>금</span></div>\n    <div class="pgb">\n      <h3>연애상담 코스</h3>\n      <p style="margin:0 0 6px">띠동갑 커플 콘텐츠 + 과거 300명 상담 경험을 코스로.</p>\n      <div class="note">신규 브랜드라 모객을 처음부터 쌓아야 합니다. 단, 콘텐츠 소재는 이미 있고 제작비가 거의 0입니다.</div>\n    </div>\n  </div>\n</div>\n\n<div class="card">\n  <div class="pg">\n    <div class="pgn q"><b>6</b><span>토</span></div>\n    <div class="pgb">\n      <h3>정부지원사업 구축 자동화 사이트 <span class="tag p3">서브</span></h3>\n      <p style="margin:0 0 6px">루크님이 직접 \'서브\'로 두신 프로젝트입니다.</p>\n      <div class="note">다른 다섯이 막혔을 때 손대는 자리. 여기에 시간을 당겨 쓰면 1번이 느려집니다.</div>\n    </div>\n  </div>\n</div>\n\n<h2>11~12월 — 이미 보이는 돈</h2>\n<div class="card accent">\n  <div class="wrapx"><table>\n  <tr><th>시점</th><th>항목</th><th>금액</th></tr>\n  <tr><td>11월</td><td>메이븐 정산</td><td class="num">1,800만</td></tr>\n  <tr><td>12월</td><td>메이븐 정산</td><td class="num">1,800만</td></tr>\n  <tr><td>12월</td><td>6기 강의 정산</td><td class="num">500~1,000만</td></tr>\n  <tr><td colspan="2"><b>합계</b></td><td class="num"><b>4,100~4,600만</b></td></tr>\n  </table></div>\n  <div class="warn">메이븐 11·12월 1,800만은 <b>루크님 가정값</b>입니다. 10월분만 실제로 정산받으셨습니다. 6기 정산액은 10/20 라이브 반응과 10/25 런칭 결과로 정해집니다.</div>\n</div>\n\n<h2>엔진 2 — 가을님 건, 매출별 루크 몫</h2>\n<div class="card">\n  <p style="margin:0 0 8px">계산 구조: <b>매출 → PG 4% 제외 → 루크 8% → 광고비 차감 → 나머지를 초월스토리:강사 5:5</b></p>\n  <div class="wrapx"><table>\n  <tr><th>매출</th><th>인원<br><small>289만 기준</small></th><th>루크</th><th>강사(가을)</th></tr>\n  <tr><td>3,000만</td><td>11명</td><td class="num">230만</td><td class="num">0원</td></tr>\n  <tr><td>5,000만</td><td>18명</td><td class="num">384만</td><td class="num">0원</td></tr>\n  <tr><td>6,500만</td><td><b>23명</b></td><td class="num"><b>499만</b></td><td class="num">620만</td></tr>\n  <tr><td>1억</td><td>35명</td><td class="num">768만</td><td class="num">2,166만</td></tr>\n  <tr><td>1.5억</td><td>52명</td><td class="num">1,152만</td><td class="num">4,374만</td></tr>\n  <tr><td>2억</td><td>70명</td><td class="num">1,536만</td><td class="num">6,582만</td></tr>\n  </table></div>\n  <div class="emph"><b>목표 500만원은 23명이면 넘습니다.</b> 1억 매출이면 768만원입니다.</div>\n  <div class="warn"><b>관계 리스크 하나.</b> 루크님 8%는 광고비와 무관하게 나오지만, <b>18명 아래면 가을 대표님 몫이 0원</b>입니다. 광고 4,500만을 먼저 회수하는 구조라서요. 루크는 받고 강사는 못 받는 구간이 생깁니다 — <b>촬영 전에 손익분기 18명을 가을 대표님께 직접 말씀드리세요.</b> 나중에 알면 관계가 상합니다.</div>\n  <div class="note">검증: 1억 매출 → PG 제외 9,600만 → 루크 768만 → 광고 4,500만 차감 4,332만 → 5:5 = <b>2,166만</b>. 노션에 적힌 "가을 대표님 몫 2,200만"과 맞습니다. 구조가 확인됐습니다.</div>\n</div>\n\n<h2>엔진 1 — 1월 자사 강의, 시나리오별</h2>\n<div class="card">\n  <p style="margin:0 0 8px">분배 <b>루크 36% · 종혁 40% · 정현 24%</b> (종혁과 6:4 → 루크 몫을 다시 정현과 6:4)</p>\n  <div class="wrapx"><table>\n  <tr><th>객단가</th><th>인원</th><th>매출</th><th>루크 (A안)</th><th>루크 (B안)</th></tr>\n  <tr><td>120만</td><td>150명</td><td>1.8억</td><td class="num">3,971만</td><td class="num">5,411만</td></tr>\n  <tr><td>120만</td><td>300명</td><td>3.6억</td><td class="num">1.02억</td><td class="num">1.16억</td></tr>\n  <tr><td><b>180만</b></td><td>150명</td><td>2.7억</td><td class="num">7,081만</td><td class="num">8,521만</td></tr>\n  <tr><td><b>180만</b></td><td><b>300명</b></td><td><b>5.4억</b></td><td class="num"><b>1.64억</b></td><td class="num"><b>1.78억</b></td></tr>\n  <tr><td>250만</td><td>150명</td><td>3.75억</td><td class="num">1.07억</td><td class="num">1.22억</td></tr>\n  <tr><td>250만</td><td>300명</td><td>7.5억</td><td class="num">2.37억</td><td class="num">2.51억</td></tr>\n  </table></div>\n  <div class="note"><b>A안</b> 매출 기준으로 나누고 비용 2,250만은 루크가 전부 부담 · <b>B안</b> 비용을 먼저 빼고 나눔. <b>어느 쪽이든 차이는 정확히 1,440만원</b>입니다(2,250만 × 64%). 계약 전에 닫아야 할 칸입니다.</div>\n  <div class="warn"><b>객단가 180만원은 가정값</b>입니다. 10/9 분석에서 쓴 숫자이고 6기 가격과 다를 수 있습니다 — <b>확인 필요</b>. 비용 2,250만(고정급 900 + 광고 900 + PD 450)도 3개월 가정값입니다.</div>\n</div>\n\n<h2>분기 엔진 — 광고 900만으로 3,000명, 연 4회</h2>\n<div class="card accent">\n  <p style="margin:0 0 8px">누적 회원에서 반복해 뽑는 게 아니라 <b>매 분기 광고로 3,000명을 새로 들여오는 획득 엔진</b>입니다. 그러면 풀이 고갈되지 않습니다.</p>\n  <div class="steps">\n    <div><b>900만</b>분기 광고비<small><br>월 300만 × 3</small></div>\n    <div><b>3,000명</b>분기 신규 유입<small><br>CAC 3,000원</small></div>\n    <div><b>300명</b>전환 10%</div>\n    <div><b>5.4억</b>분기 매출<small><br>객단가 180만</small></div>\n  </div>\n  <div class="wrapx"><table>\n  <tr><th></th><th>분기</th><th>연 4회</th></tr>\n  <tr><td>광고비</td><td class="num">900만</td><td class="num">3,600만</td></tr>\n  <tr><td>신규 유입 <small>카페</small></td><td class="num">3,000명</td><td class="num">12,000명</td></tr>\n  <tr><td>구매자 <small>전환 10%</small></td><td class="num">300명</td><td class="num">1,200명</td></tr>\n  <tr><td>매출</td><td class="num">5.4억</td><td class="num">21.6억</td></tr>\n  <tr><td><b>루크 (B안)</b></td><td class="num">1.78억</td><td class="num"><b>7.14억</b></td></tr>\n  </table></div>\n  <div class="note">연 비용 9,000만 가정 (고정급 3,600 + PD 1,800 + 광고 3,600). B안 = 비용 차감 후 분배. A안이면 <b>6.56억</b>으로 5,760만원 낮습니다. 종혁 7.93억 / 정현 4.76억 (B안).</div>\n  <div class="emph"><b>광고비가 매출의 1.7%, ROAS 60배입니다.</b> 이 숫자가 유지되면 모객이 병목이지 전환이 병목이 아닙니다 — 돈을 더 태우면 더 들어온다는 뜻이니까요.</div>\n</div>\n\n<div class="card">\n  <h3>숫자 두 개를 헷갈리지 않기</h3>\n  <div class="kv">\n    <dt>유입</dt><dd>광고로 <b>카페에 들어온 사람</b> — 분기 3,000명 / 연 <b>12,000명</b></dd>\n    <dt>구매자</dt><dd>그중 <b>본 강의를 산 사람</b> — 분기 300명 / 연 <b>1,200명</b> (전환 10%)</dd>\n  </div>\n  <div class="note">매출은 구매자 수로만 납니다. 유입은 구매자를 만드는 모수일 뿐이고, 사지 않은 10,800명은 카페에 남아 다음 분기 모수가 됩니다.</div>\n</div>\n\n<h2>미전환 재고 — 떠나지 않는 사람들</h2>\n<div class="card gold">\n  <p style="margin:0 0 8px">1분기에 전환 안 된 2,700명은 카페에 <b>남아 있습니다.</b> 2분기부터는 신규 3,000명에 더해 이 사람들도 모집 대상이 됩니다.</p>\n  <div class="wrapx"><table>\n  <tr><th>분기</th><th>신규분</th><th>기존분</th><th>합계</th><th>분기말 미전환</th></tr>\n  <tr><td>1분기</td><td class="num">300명</td><td class="num">—</td><td class="num">300명</td><td>2,700명</td></tr>\n  <tr><td>2분기</td><td class="num">300명</td><td class="num">68명</td><td class="num">368명</td><td>5,332명</td></tr>\n  <tr><td>3분기</td><td class="num">300명</td><td class="num">133명</td><td class="num">433명</td><td>7,899명</td></tr>\n  <tr><td>4분기</td><td class="num">300명</td><td class="num">198명</td><td class="num">498명</td><td>10,402명</td></tr>\n  <tr><td><b>연간</b></td><td colspan="2"></td><td class="num"><b>1,598명</b></td><td>누적 유입 12,000명</td></tr>\n  </table></div>\n  <div class="note">기존 미전환자의 분기 재전환율 2.5%로 계산. <b>이 2.5%는 클로드 가정값이고 근거가 없습니다</b> — 1분기 뒤 실측으로 바꿔야 합니다. 맞다면 연 1,200명이 아니라 1,598명이고, 뒤로 갈수록 광고 없이 버는 몫이 커집니다.</div>\n  <div class="warn"><b>대신 피로도를 관리해야 합니다.</b> 같은 강의를 1년에 네 번 팔면 4분기쯤 카페 고참이 신규 유입자에게 "저거 지난 분기에도 했어"라고 말합니다. 기수제(6기·7기·8기)를 이미 쓰고 계시니 희소성은 그걸로 유지되지만, <b>기수마다 커리큘럼이나 혜택에 실제로 달라지는 칸</b>이 하나는 있어야 합니다.</div>\n</div>\n\n<h2>모델이 깨지는 두 숫자</h2>\n<div class="card red">\n  <p style="margin:0 0 8px">위 숫자 전부가 <b>CAC 3,000원</b>과 <b>전환율 10%</b> 두 개에 매달려 있습니다. 둘 다 아직 실측 전입니다.</p>\n  <div class="wrapx"><table>\n  <tr><th>CAC</th><th>분기 유입<br><small>카페 신규</small></th><th>전환 5%</th><th>전환 10%</th><th>전환 15%</th></tr>\n  <tr><td><b>3,000원</b></td><td>3,000명</td><td class="num">150명</td><td class="num">300명</td><td class="num">450명</td></tr>\n  <tr><td>4,500원</td><td>2,000명</td><td class="num">100명</td><td class="num">200명</td><td class="num">300명</td></tr>\n  <tr><td>6,000원</td><td>1,500명</td><td class="num">75명</td><td class="num">150명</td><td class="num">225명</td></tr>\n  <tr><td>9,000원</td><td>1,000명</td><td class="num">50명</td><td class="num">100명</td><td class="num">150명</td></tr>\n  </table></div>\n  <p style="margin:12px 0 6px"><b>연간 루크 몫으로 환산하면</b></p>\n  <div class="wrapx"><table>\n  <tr><th>CAC</th><th>전환</th><th>연 유입<br><small>카페 신규</small></th><th>연 구매자</th><th>연 매출</th><th>루크 (B안)</th></tr>\n  <tr><td>3,000원</td><td>10%</td><td>12,000명</td><td><b>1,200명</b></td><td>21.6억</td><td class="num">7.14억</td></tr>\n  <tr><td>3,000원</td><td>5%</td><td>12,000명</td><td>600명</td><td>10.8억</td><td class="num">3.41억</td></tr>\n  <tr><td>4,500원</td><td>10%</td><td>8,000명</td><td>800명</td><td>14.4억</td><td class="num">4.65억</td></tr>\n  <tr><td>4,500원</td><td>5%</td><td>8,000명</td><td>400명</td><td>7.2억</td><td class="num">2.16억</td></tr>\n  <tr><td>6,000원</td><td>10%</td><td>6,000명</td><td>600명</td><td>10.8억</td><td class="num">3.41억</td></tr>\n  <tr><td>6,000원</td><td>5%</td><td>6,000명</td><td>300명</td><td>5.4억</td><td class="num">1.54억</td></tr>\n  </table></div>\n  <div class="emph"><b>1.54억에서 7.14억 사이. 4.6배 폭입니다.</b> 그래서 1분기가 끝나면 <b>딱 두 숫자만 재면 됩니다</b> — 실제로 쓴 광고비 ÷ 실제로 들어온 사람 수, 그리고 실제 구매 전환율. 그 둘이 나머지 세 분기를 확정합니다.</div>\n  <div class="note">CAC는 보통 분기가 갈수록 오릅니다. 관심이 높은 사람부터 먼저 들어오고, 같은 소재를 반복하면 광고 피로가 쌓이기 때문입니다. 다만 종혁 본부장이 과거 카페 <b>월 4,000명</b>을 만든 실적이 있다고 하셨으니 월 1,000명은 그 1/4 수준이라 보수적인 목표입니다 — <b>그때 광고비를 물어보면 이 표의 첫 줄이 확정됩니다.</b></div>\n</div>\n\n<h2>그래서 엔진 1을 매일 돌려야 합니다</h2>\n<div class="card accent">\n  <p style="margin:0">이 모델에서 <b>광고와 모객은 매출의 선행 지표</b>입니다. 이번 분기에 3,000명을 못 모으면 다음 분기 강의 모집이 그냥 없어집니다. 매출이 줄어드는 게 아니라 <b>회차 자체가 사라집니다.</b></p>\n  <div class="note">하루에 한 엔진씩 6개를 똑같이 돌리면 엔진 1에 주 1일이 갑니다. 그래서 엔진 1만 매일 06:00~08:00 고정으로 빼두는 설계입니다.</div>\n</div>\n\n<h2>사이트 구조 — 입문에서 심화로</h2>\n<div class="card accent">\n  <p style="margin:0 0 10px">전자책 판매처를 따로 두지 않습니다. <b>거인의 도구공방이 기본 사이트</b>이고, 일십백천·원크루가 그 위 심화입니다.</p>\n  <ul class="tl">\n    <li><div class="d">0원 · 유입</div><div class="t">네이버 카페</div><div class="m">엔진 1. 광고 900만으로 분기 3,000명</div></li>\n    <li class="big"><div class="d">3만원 · 입문</div><div class="t">거인의 도구공방 — 전자책 · 독서 프로젝트</div><div class="m">처음 돈을 쓰는 자리. 여기서 결제한 사람만 다음 칸으로 셉니다</div></li>\n    <li><div class="d">프로그램</div><div class="t">거인의 도구공방 — 툴박스</div><div class="m">같은 사이트 안에서 올라갑니다</div></li>\n    <li class="big"><div class="d">180만원 · 본 강의</div><div class="t">멘토루크 강의 (분기 1회)</div><div class="m">엔진 1의 매출이 여기서 납니다</div></li>\n    <li><div class="d">심화</div><div class="t">일십백천 · 원크루</div><div class="m">1:1 컨설팅과 크루. 인원은 적고 단가는 가장 높습니다</div></li>\n  </ul>\n</div>\n\n<h2>이 구조가 만드는 숫자 — 광고비가 당월에 돌아옵니다</h2>\n<div class="card gold">\n  <p style="margin:0 0 8px">지금은 카페에 사람이 들어와도 <b>분기 말 본 강의까지 최대 3개월</b>을 기다려야 광고비가 회수됩니다. 중간에 3만원짜리가 있으면 <b>유입된 달에 회수가 시작됩니다.</b></p>\n  <div class="wrapx"><table>\n  <tr><th>전자책 전환</th><th>구매</th><th>회수액</th><th>광고 900만 대비</th></tr>\n  <tr><td>5%</td><td>150명</td><td class="num">450만</td><td>절반 회수</td></tr>\n  <tr><td><b>10%</b></td><td><b>300명</b></td><td class="num"><b>900만</b></td><td><b>전액 회수</b></td></tr>\n  <tr><td>15%</td><td>450명</td><td class="num">1,350만</td><td>450만 순증</td></tr>\n  </table></div>\n  <div class="emph"><b>전자책 전환 10%가 광고비 손익분기입니다.</b> CAC 3,000원과 전자책 3만원 × 10%가 정확히 같은 값이라 그렇습니다. 그 선을 넘으면 <b>분기 본 강의 5.4억이 전부 순증</b>이 됩니다 — 광고비는 이미 전자책이 갚았으니까요.</div>\n  <div class="note">독서 프로젝트는 3만원/월 구독이라 2개월차부터는 광고비 없이 들어옵니다. 210명 × 3만 × 3개월 = 1,890만 (전환 7% 가정).</div>\n  <div class="warn">전환율 10%·7%는 <b>클로드 가정값이고 근거가 없습니다.</b> 1분기 전자책 판매가 실측값입니다 — 그 숫자 하나가 "광고를 더 태워도 되는가"를 정합니다.</div>\n</div>\n\n<h2>엔진 3이 엔진 1의 하위가 아닌 이유</h2>\n<div class="card">\n  <p style="margin:0 0 8px">앞서 전자책을 엔진 1 하위 과제로 붙이자고 했는데, 말씀을 듣고 보니 틀렸습니다. <b>엔진 3이 독립 사이트여야 하는 이유</b>가 있습니다.</p>\n  <ul class="list">\n    <li><div class="t">판매처가 하나로 모입니다</div><div class="m">전자책·프로그램·소액 교육이 흩어지면 결제 연결도·약관도·정산도 전부 따로 관리해야 합니다</div></li>\n    <li><div class="t">카페 밖에서도 팔립니다</div><div class="m">엔진 1 하위로 두면 카페 회원에게만 팝니다. 독립 사이트면 검색·유튜브·인스타에서 바로 들어옵니다</div></li>\n    <li><div class="t">심화로 올리는 길이 생깁니다</div><div class="m">도구공방에서 결제한 사람이 일십백천·원크루 후보 명단이 됩니다. 무료 카페 회원과 <b>돈을 한 번 쓴 사람</b>은 전혀 다른 명단입니다</div></li>\n  </ul>\n  <div class="note">그래서 수요일 엔진 3 블록은 \'언젠가 할 것\'이 아니라 <b>1분기 안에 결제가 돌아야 하는 자리</b>입니다. 툴박스 포트원 연결이 그 앞단입니다.</div>\n</div>\n\n<h2>기존 회원 500명 — 콜드와 전혀 다른 자산</h2>\n<div class="card accent">\n  <p style="margin:0 0 8px">메이븐과 함께 2026년 안에 만들 <b>500명</b>은 광고로 사오는 12,000명과 성질이 다릅니다. CAC가 0원이라서가 아니라 <b>고가 상품을 살 수 있는 유일한 모수</b>이기 때문입니다.</p>\n  <div class="wrapx"><table>\n  <tr><th>상품</th><th>단가</th><th>전환</th><th>인원</th><th>연 기여</th><th>비중</th></tr>\n  <tr><td>전자책</td><td>3만</td><td>20%</td><td>100명</td><td class="num">300만</td><td>1.7%</td></tr>\n  <tr><td>독서 프로젝트</td><td>3만/월</td><td>8%</td><td>40명</td><td class="num">1,440만</td><td>8.4%</td></tr>\n  <tr><td>본 강의</td><td>180만</td><td>8%</td><td>40명</td><td class="num">7,200만</td><td>41.9%</td></tr>\n  <tr><td><b>고가 — 일십백천·원크루</b></td><td>1,650만</td><td>1%</td><td><b>5명</b></td><td class="num"><b>8,250만</b></td><td><b>48.0%</b></td></tr>\n  <tr><td colspan="4"><b>합계</b></td><td class="num"><b>1.72억</b></td><td>1인당 34만</td></tr>\n  </table></div>\n  <div class="warn">전환율 20%·8%·8%·1%는 <b>전부 클로드 가정값이고 근거가 없습니다.</b> 루크님은 5년치 수강생 데이터를 갖고 계시니, 이 네 칸을 실제 숫자로 바꾸면 아래 계산이 전부 확정됩니다.</div>\n</div>\n\n<h2>고가 한 칸이 전부를 정합니다</h2>\n<div class="card red">\n  <p style="margin:0 0 8px"><b>고가를 빼면 500명과 콜드 유입이 같습니다.</b></p>\n  <div class="wrapx"><table>\n  <tr><th></th><th>1명당 연 기여</th></tr>\n  <tr><td>카페 콜드 1명 <small>(전환 10% × 180만)</small></td><td class="num">18.0만</td></tr>\n  <tr><td>기존 회원 1명 — <b>고가 제외</b></td><td class="num">17.9만</td></tr>\n  <tr><td>기존 회원 1명 — 고가 포함</td><td class="num">34.4만</td></tr>\n  </table></div>\n  <div class="emph"><b>0.99배입니다.</b> 전자책과 본 강의만 판다면 500명은 광고로 사온 사람과 수익이 똑같습니다. 벌어지는 1.9배가 <b>전부 고가 한 줄에서</b> 나옵니다.</div>\n  <p style="margin:12px 0 6px"><b>고가 전환율만 움직여 본 것</b></p>\n  <div class="wrapx"><table>\n  <tr><th>고가 전환</th><th>인원</th><th>고가 매출</th><th>500명 총합</th><th>1인당</th></tr>\n  <tr><td>0%</td><td>0명</td><td class="num">0원</td><td class="num">8,940만</td><td>17.9만</td></tr>\n  <tr><td>0.5%</td><td>2.5명</td><td class="num">4,125만</td><td class="num">1.31억</td><td>26.1만</td></tr>\n  <tr><td><b>1%</b></td><td><b>5명</b></td><td class="num">8,250만</td><td class="num"><b>1.72억</b></td><td>34.4만</td></tr>\n  <tr><td>2%</td><td>10명</td><td class="num">1.65억</td><td class="num">2.54억</td><td>50.9만</td></tr>\n  <tr><td>3%</td><td>15명</td><td class="num">2.48억</td><td class="num">3.37억</td><td>67.4만</td></tr>\n  <tr><td>5%</td><td>25명</td><td class="num">4.12억</td><td class="num">5.02억</td><td>100.4만</td></tr>\n  </table></div>\n  <div class="emph"><b>고가 1명이 8,250만원 중 1,650만원입니다.</b> 전자책 550명을 팔아야 나오는 돈을 한 사람이 냅니다. 500명 자산 운영의 전부는 <b>이 다섯에서 열다섯 명을 만드는 일</b>입니다.</div>\n</div>\n\n<h2>그래서 전자책의 역할이 둘로 갈립니다</h2>\n<div class="card gold">\n  <div class="wrapx"><table>\n  <tr><th>누구에게</th><th>전자책의 역할</th><th>봐야 할 숫자</th></tr>\n  <tr><td><b>콜드 12,000명</b></td><td>광고비 회수 장치</td><td>전환 10%면 광고 900만 전액 상계</td></tr>\n  <tr><td><b>기존 500명</b></td><td>고가로 올리는 계단</td><td>매출 비중은 1.7%뿐 — 돈이 목적이 아님</td></tr>\n  </table></div>\n  <div class="note">같은 3만원짜리인데 역할이 다릅니다. 500명에게 전자책을 파는 이유는 300만원이 아니라, <b>산 사람과 안 산 사람을 가르는 명단</b>을 얻기 위해서입니다. 3만원을 낸 사람이 1,650만원을 낼 후보입니다.</div>\n</div>\n\n<h2>역산 — 목표를 정하면 필요한 전환율이 나옵니다</h2>\n<div class="card">\n  <div class="wrapx"><table>\n  <tr><th>500명에서 받고 싶은 돈</th><th>필요한 고가 전환</th><th>인원</th></tr>\n  <tr><td>5,000만</td><td>0%</td><td>0명 <small>(나머지만으로 넘음)</small></td></tr>\n  <tr><td>1억</td><td>0.13%</td><td>1명</td></tr>\n  <tr><td><b>2억</b></td><td>1.34%</td><td><b>7명</b></td></tr>\n  <tr><td>3억</td><td>2.55%</td><td>13명</td></tr>\n  </table></div>\n  <div class="note">전자책 20% · 독서 8% · 본 강의 8%를 유지한다는 전제입니다. <b>2억을 목표로 하면 500명 중 일곱 명</b>을 고가로 올리면 됩니다 — 분기당 두 명 꼴입니다.</div>\n</div>\n\n<h2>500명이 2027년에도 500명이려면</h2>\n<div class="card">\n  <div class="wrapx"><table>\n  <tr><th>연 이탈</th><th>2027년 모수</th><th>연 기여</th></tr>\n  <tr><td>0%</td><td>500명</td><td class="num">1.72억</td></tr>\n  <tr><td>20%</td><td>400명</td><td class="num">1.38억</td></tr>\n  <tr><td>40%</td><td>300명</td><td class="num">1.03억</td></tr>\n  </table></div>\n  <div class="warn"><b>500명은 한 번 수확하고 끝나는 자산이 아니라 관리해야 하는 자산입니다.</b> 같은 사람들에게 분기마다 네 번 팔면 명단이 탑니다 — 메일을 안 열고, 카페에 안 들어오고, 그러면 이탈 40%가 됩니다. 분기에 한 번은 <b>아무것도 안 파는 분기</b>를 두시거나, 파는 것 사이에 주는 것을 끼우셔야 합니다.</div>\n</div>\n\n<h2>전체 그림 — 두 엔진을 합치면</h2>\n<div class="card accent">\n  <div class="wrapx"><table>\n  <tr><th>자산</th><th>규모</th><th>연 기여</th><th>성격</th></tr>\n  <tr><td>카페 콜드 유입</td><td>연 12,000명</td><td class="num">21.6억 <small>(전체 매출)</small></td><td>광고로 삼 · 분배 있음</td></tr>\n  <tr><td>기존 회원</td><td>500명</td><td class="num">1.72억</td><td>이미 보유 · 광고비 0</td></tr>\n  </table></div>\n  <div class="emph">콜드 21.6억은 <b>전체 매출</b>이고 루크님 몫은 36%(B안 7.14억)입니다. 500명 1.72억은 <b>분배 전</b> 숫자고, 메이븐과의 공동 자산이라 여기도 나눌 몫이 있을 수 있습니다 — <b>확인 필요</b>.</div>\n</div>\n\n<h2>500명에 대해 확인할 네 가지</h2>\n<div class="card red">\n  <ul class="list">\n    <li class="big"><div class="t">1. 메이븐과의 분배</div><div class="m">공동으로 만드는 500명이면 여기서 나는 수익도 나눌 몫이 있을 수 있습니다. 지금 월 1,800만 정산 구조와 어떤 관계인지가 1.72억을 반으로 가를 수 있습니다</div></li>\n    <li><div class="t">2. \'회원\'의 정의</div><div class="m">무료 카페 가입자 500명인지, <b>돈을 낸 수강생</b> 500명인지에 따라 고가 전환율이 완전히 달라집니다. 이 분석은 후자를 가정했습니다</div></li>\n    <li class="big"><div class="t">3. 고가 상품 실제 단가</div><div class="m">1,650만원은 대시보드의 \'원크루 1~2명 전환 = 3,300~3,900만\'에서 역산한 값입니다. 일십백천과 원크루 가격이 다르면 48% 칸이 통째로 바뀝니다</div></li>\n    <li><div class="t">4. 전환율 네 개 — 루크님 데이터로</div><div class="m">전자책 20% · 독서 8% · 본 강의 8% · 고가 1%는 전부 제 가정입니다. 5년치 수강생 기록에서 실제 재구매율을 꺼내면 이 페이지가 추정에서 계획으로 바뀝니다</div></li>\n  </ul>\n</div>\n\n<h2>주간 로테이션 <small>캘린더에 올라가 있습니다</small></h2>\n<div class="card accent">\n  <div class="wrapx"><table>\n  <tr><th>요일</th><th>09:00–12:00</th><th>비고</th></tr>\n  <tr><td>월</td><td><b>엔진 1</b> — 카페 모객 + 주간 설계</td><td>한 주의 방향</td></tr>\n  <tr><td>화</td><td><b>엔진 2</b> — 가을님 신규강사 런칭</td><td>초월스토리·촬영</td></tr>\n  <tr><td>수</td><td><b>엔진 3</b> — 거인의 도구공방</td><td>전자책·프로그램 판매처</td></tr>\n  <tr><td><b>목</b></td><td><b>비움</b></td><td>지영 일정</td></tr>\n  <tr><td>금</td><td><b>엔진 4</b> — 앱 제작·판매</td><td>개발자 계정이 앞단</td></tr>\n  <tr><td>토</td><td><b>엔진 5</b> — 연애상담 + 콘텐츠 몰아찍기</td><td>11시부터 촬영</td></tr>\n  <tr><td>일</td><td>주간 리뷰 (09:00–10:00)</td><td>여유 있으면 엔진 6</td></tr>\n  </table></div>\n  <div class="emph"><b>매일 09:00–09:30은 엔진 1(카페 모객)입니다.</b> 요일과 무관하게 고정입니다. 목요일에도 이 30분만 돌립니다. 엔진 1이 전체 현금의 80% 이상이고, 카페 모객은 하루 멈추면 바로 유입이 끊기기 때문입니다.</div>\n  <div class="note"><b>엔진 6(정부지원 자동화)은 고정 슬롯이 없습니다.</b> 루크님이 직접 \'서브\'로 두셨고, 여섯을 다섯 요일에 넣으면 하나는 남습니다. 일요일 리뷰 뒤 여유가 있을 때만 손대는 자리입니다 — 여기에 시간을 당겨 쓰면 엔진 1이 느려집니다.</div>\n</div>\n\n<h2>컨설팅 리듬 — 묻고, 평가하고, 고칩니다</h2>\n<div class="card gold">\n  <div class="wrapx"><table>\n  <tr><th>언제</th><th>무엇</th></tr>\n  <tr><td><b>08:23</b><br><small>월·화·수·금·토</small></td><td><b>아침 브리핑</b> — 오늘의 엔진과 09:00~12:00에 끝낼 것 3가지. 끝났는지 아닌지 판정 가능한 것만. 어제 미완은 맨 위로</td></tr>\n  <tr><td><b>20:53</b><br><small>월~토</small></td><td><b>저녁 성과 체크</b> — 카페 유입 / 3가지 중 몇 개 / 들어온 돈 / 막힌 것. 답을 주시면 목표 대비 %로 평가하고 내일 바꿀 것 하나를 드립니다</td></tr>\n  <tr><td><b>일 09:52</b></td><td><b>주간 컨설팅</b> — 실측 CAC 계산, 주 250명 대비 달성률, 엔진별 평가, 다음 주에 바꿀 것 하나</td></tr>\n  </table></div>\n  <div class="emph"><b>매주 재는 숫자는 둘입니다 — 실측 CAC와 실측 전환율.</b> 쓴 광고비 ÷ 들어온 사람 수, 그리고 구매자 ÷ 카페 회원. 이 둘이 연간 루크님 몫을 1.54억과 7.14억 사이 어디로 보낼지 정합니다.</div>\n  <div class="warn"><b>멈춤 기준을 미리 정해 둡니다.</b> 주 250명 대비 <b>2주 연속 70% 아래</b>면 1월 300명 목표를 내려 잡습니다. 희망 섞인 숫자를 들고 1월까지 가면 그때 가서 고치는 비용이 훨씬 큽니다. <b>가정값이 석 달째 그대로인 것</b>도 같은 경고입니다 — 숫자 하나 재는 데 석 달이 걸릴 일은 없습니다.</div>\n  <div class="note">답을 안 하시면 거기서 멈춥니다. 추측으로 평가서를 쓰지 않습니다.</div>\n</div>\n\n<h2>하루 일과</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">06:00 – 08:00 · 엔진 1 (매일 고정)</div><div class="m">카페 글 발행 · 댓글·DM 응대 · 유입 숫자 기록. 가장 머리가 맑은 시간을 가장 큰 엔진에</div></li>\n    <li><div class="t">08:00 – 09:00 · 유지 블록</div><div class="m">오늘의 엔진을 뺀 나머지 4개 × 15분. 타이머 걸고 끊기. 진척이 아니라 <b>안 죽이는 것</b>이 목적</div></li>\n    <li class="big"><div class="t">09:00 – 12:30 · 오늘의 엔진 1차</div><div class="m">만드는 시간. 회의·통화 금지</div></li>\n    <li><div class="t">13:30 – 17:00 · 오늘의 엔진 2차</div><div class="m">이어서. 하루에 한 엔진을 7시간 밀면 한 주에 각 엔진이 7시간씩 받습니다</div></li>\n    <li><div class="t">17:00 – 19:00 · 외부</div><div class="m">미팅·통화·컨설팅. 몰아서 여기로</div></li>\n    <li><div class="t">19:00 – 21:00 · 촬영 또는 내부 수익</div><div class="m">전자책·독서 프로젝트 제작이 여기 들어갑니다</div></li>\n    <li><div class="t">21:00 – 21:30 · 기록</div><div class="m">오늘 숫자 3개(카페 유입·문의·매출) + 내일 1순위 3개</div></li>\n  </ul>\n  <div class="note">집중 시간 합계 약 10시간. 엔진 1에 주 14시간, 나머지 각 엔진에 주 7~8시간이 갑니다.</div>\n</div>\n\n<h2>90일 타임라인</h2>\n<div class="card">\n  <ul class="tl">\n    <li class="big"><div class="d">10/20 (화)</div><div class="t">라이브 — 6기 수강생 수 가늠</div><div class="m">12월 정산 규모가 여기서 보입니다</div></li>\n    <li class="big"><div class="d">10/25 (일)</div><div class="t">6기 강의 런칭</div><div class="m">문의 80명 → 전환율이 다음 기수 가격 설계의 근거가 됩니다</div></li>\n    <li><div class="d">10월 4주차</div><div class="t">엔진 1 시작 — 카페 모객 개시</div><div class="m">광고 집행·콘텐츠 발행. <b>1월 런칭의 모든 것이 여기서 시작</b></div></li>\n    <li><div class="d">11월 초</div><div class="t">가을님 촬영</div><div class="m">그 전에 손익분기 18명 설명 완료</div></li>\n    <li><div class="d">11월</div><div class="t">6기 강의 진행 · 전자책 초고</div><div class="m">메이븐 정산 1,800만 (가정)</div></li>\n    <li><div class="d">12월</div><div class="t">가을님 강의 · 6기 정산</div><div class="m">메이븐 1,800만 + 6기 500~1,000만</div></li>\n    <li class="big"><div class="d">12월 말</div><div class="t">카페 3,000명 도달 여부 판정</div><div class="m">여기서 미달이면 1월 런칭 규모를 다시 잡아야 합니다. 중단이 아니라 <b>숫자를 다시 세우는</b> 지점</div></li>\n    <li class="big"><div class="d">2027년 1월</div><div class="t">자사 강의 300명 런칭 + 가을님 정산</div><div class="m">루크 1.6~1.8억 + 768만 (1억 매출 시)</div></li>\n  </ul>\n</div>\n\n<h2>확인 필요 — 숫자를 확정하려면</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">1. 자사 강의 객단가</div><div class="m">180만원은 10/9 분석의 가정값. 6기 실제 가격과 1월 상품 가격을 정해야 이 페이지 숫자가 확정됩니다</div></li>\n    <li class="big"><div class="t">2. 6:4의 분모 — A안인가 B안인가</div><div class="m">루크님 몫이 <b>1,440만원</b> 움직입니다. 종혁 본부장과 계약 전에 반드시</div></li>\n    <li><div class="t">3. 루크 36% / 정현 24% 해석이 맞는지</div><div class="m">"종혁과 6:4, 거기서 내가 6 정현님 4"를 그렇게 읽었습니다. 정현님 몫이 전체의 24%라는 데 두 분이 동의하셨는지</div></li>\n    <li><div class="t">4. 3개월 비용 총액</div><div class="m">2,250만(고정급 900 + 광고 900 + PD 450)은 가정. 노션에 "천만에 전부 포함" vs "천만 + 광고 900만" 두 기록이 충돌합니다</div></li>\n    <li><div class="t">5. 가을님 건 광고 예산 4,500만</div><div class="m">역산값입니다. 초월스토리 PD님께 실제 예산과 상한·중단 기준을 받아야 합니다</div></li>\n    <li class="big"><div class="t">6. CAC 3,000원과 전환율 10% — 1분기 실측</div><div class="m">연간 루크 몫이 1.54억에서 7.14억까지 움직이는 두 숫자. 1분기 끝에 (쓴 광고비 ÷ 들어온 사람 수)와 (구매자 ÷ 카페 회원)만 재면 나머지 세 분기가 확정됩니다. 종혁 본부장이 과거 월 4,000명 만들 때 광고비를 물으면 첫 줄이 미리 확정됩니다</div></li>\n    <li><div class="t">7. 전자책 전환율 — 광고비 손익분기선</div><div class="m">10%면 광고비가 전액 회수되고 그 위는 순증입니다. 1분기 전자책 판매가 실측값. 연애상담(엔진 5)은 아직 상품·단가가 없어 전망을 못 세웁니다</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  <b>근거</b>\n  <ul>\n    <li>메이븐 10월 정산 1,800만원, 11·12월 동액 가정, 6기 문의 80명, 12월 정산 500~1,000만원, 분배 구조(종혁 6:4 → 정현 6:4), 분기 반복 계획, 전자책·독서 프로젝트 3만원 — 전부 2026-10-17 루크님 말씀</li>\n    <li>초월스토리 분배 구조(루크 수수료 = PG 제외 매출의 8% · 순수익 초월스토리:강사 5:5 · 289만 단일 상품) — 10/6 회의 구두 합의, 노션 [결정] 기록</li>\n    <li>광고 예산 4,500만원과 가을 대표님 몫 2,200만원 — 노션 10/8 항목의 역산값. 1억 매출 모델에서 강사 몫 2,166만원이 나와 구조가 교차 검증됨</li>\n    <li>객단가 180만원 · PG 4% · 3개월 비용 2,250만원 — 10/9 박종혁 본부장 협업 분석에서 쓴 가정값, <b>실제 확인 전</b></li>\n    <li>카페 3,000명 · 전환 10% · 1월 300명 — 루크님 목표치</li>\n    <li>분기마다 광고 900만원(월 300만 × 3개월)으로 신규 3,000명을 모으고 분기에 한 번 강의를 모집해 연 4회 반복 — 2026-10-17 루크님 말씀</li>\n    <li>거인의 도구공방이 교육 + 프로그램 판매의 기본 사이트이고 일십백천·원크루가 심화 사이트, 전자책 판매처를 따로 두지 않음 — 2026-10-17 루크님 말씀</li>\n    <li>메이븐과 함께 2026년 안에 회원 500명을 만들 수 있을 것으로 본다 — 2026-10-17 루크님 말씀</li>\n    <li>고가 상품 단가 1,650만원 — 대시보드의 \'원크루 1~2명 전환 = 3,300~3,900만\'에서 역산. <b>확인 필요</b></li>\n    <li>미전환자 분기 재전환율 2.5% · 전자책 전환 10%(콜드)·20%(기존) · 독서 7~8% · 본 강의 8% · 고가 1% — 전부 클로드 가정값, 근거 없음</li>\n  </ul>\n</div>\n'

# ---------------------------------------------------------------- 지금 어디 있는가
MAP = '<div class="hero">\n  <h1>지금 어디 있는가</h1>\n  <div class="sub">과거 · 현재 · 미래 · 구간별로 얻어야 하는 결과</div>\n  <div class="goal">\n    <div><b>0명</b><span>카페 신규 유입 — 아직 시작 전</span></div>\n    <div><b>13주</b><span>분기 3,000명까지 남은 시간</span></div>\n    <div><b>6개</b><span>아직 가정값인 숫자</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <p style="margin:0"><b>한 문장으로 된 현재 위치 — 모델은 다 그렸고, 실측값이 하나도 없습니다.</b></p>\n  <div class="note">계산은 끝났습니다. 21.6억도 7.14억도 1.72억도 전부 종이 위 숫자고, 그걸 사실로 만드는 첫 숫자는 <b>카페에 들어온 사람 수</b> 하나입니다. 오늘 그 값이 0입니다.</div>\n</div>\n\n<h2>과거 — 어디서 왔나</h2>\n<div class="card">\n  <ul class="tl">\n    <li><div class="d">~2021</div><div class="t">롯데택배 · 마켓컬리</div><div class="m">배달하며 스마트스토어 위탁판매를 시작. 이마트 한우에서 깨달은 것이 출발점</div></li>\n    <li><div class="d">2022.03</div><div class="t">법인 설립 — 힐링디어스(주)</div><div class="m">개인에서 법인으로</div></li>\n    <li><div class="d">~2026</div><div class="t">5년 · 수강생 3,000명</div><div class="m">50~60대 초보 중심. 유튜브 1만, 카톡 1천, 네이버 카페</div></li>\n    <li class="big"><div class="d">현재</div><div class="t">인베이더 종료 대비 · 메이븐 협력</div><div class="m">월 1,800만 정산이 지금의 현금줄</div></li>\n  </ul>\n  <div class="emph"><b>과거에서 가져갈 교훈 한 줄.</b> 지금까지 강의는 <b>남의 유통</b>을 타고 팔렸습니다. 인베이더가 끝난다는 건 그 통로가 닫힌다는 뜻이고, 식스 엔진 전체가 결국 <b>내 유입 · 내 판매처 · 내 심화</b>를 직접 짓는 일입니다. 그래서 엔진 1(카페)이 첫 칸입니다.</div>\n</div>\n\n<h2>현재 — 2026년 10월 17일의 정확한 좌표</h2>\n<div class="card">\n  <dl class="now">\n    <dt class="ok">확정</dt><dd>10월 메이븐 정산 1,800만 수령 · 법인 변경등기 법무사 위임 · 6기 문의 80명 · 초월스토리 분배 구조 합의(루크 8%)</dd>\n    <dt class="go">진행</dt><dd>10/20 라이브 → 10/25 6기 런칭 · 가을님 11월 초 촬영</dd>\n    <dt class="zero">0</dt><dd><b>카페 신규 유입 0명</b> · 도구공방 결제 미연결 · 전자책 0종 · 연애상담 상품 없음 · 개발자 계정 미등록</dd>\n    <dt class="q">가정</dt><dd>CAC 3,000원 · 전환율 10% · 객단가 180만 · 6:4 분모 · 메이븐 500명 분배 · 고가 단가 1,650만</dd>\n  </dl>\n  <div class="warn"><b>\'0\' 줄이 지금 가장 중요한 줄입니다.</b> 확정된 것들은 이미 번 돈이거나 끝난 일이고, 앞으로의 7.14억은 전부 저 0에서 시작합니다.</div>\n</div>\n\n<h2>미래 — 어디로 가나</h2>\n<div class="card">\n  <ul class="tl">\n    <li><div class="d">2026 Q4 · 쌓는 분기</div><div class="t">카페 3,000명을 모은다</div><div class="m">버는 건 메이븐 정산과 6기뿐. 이 분기는 수확이 아니라 <b>파종</b>입니다</div></li>\n    <li class="big"><div class="d">2027 Q1 · 첫 수확</div><div class="t">1월 자사 강의 300명 런칭</div><div class="m">루크 1.79억. 여기서 모델이 맞았는지 틀렸는지 판정됩니다</div></li>\n    <li><div class="d">2027 · 반복</div><div class="t">분기마다 광고 900만 → 3,000명 → 300명</div><div class="m">연 4회로 매출 21.6억, 루크 7.14억 (CAC·전환율이 가정대로일 때)</div></li>\n    <li><div class="d">그 위에</div><div class="t">기존 회원 500명에서 고가 5~15명</div><div class="m">1.72억~3.37억. 광고비 0원으로 버는 칸</div></li>\n  </ul>\n</div>\n\n<h2>돈이 어디서 나오는가 <small>기존 회원 500명 기준</small></h2>\n<figure class="fig">\n  <svg viewBox="0 0 400 220" role="img" aria-label="기존 회원 500명의 단계별 연 기여. 보유 500명 0원, 전자책 100명 300만원, 본 강의 40명 7,200만원, 심화 5명 8,250만원."><text x="10" y="16" font-size="11" fill="var(--muted)">단계 · 인원 · 1인당</text><text x="184" y="16" font-size="11" fill="var(--muted)">연 기여</text><line x1="174" y1="24" x2="174" y2="210" stroke="var(--line)" stroke-width="1"/><rect x="10" y="32" width="5" height="36" rx="2.5" fill="var(--f1)"/><text x="25" y="48" font-size="13" fill="var(--ink)" font-weight="700">보유 회원</text><text x="25" y="63" font-size="11.5" fill="var(--muted)">500명 · 0원</text><text x="191" y="55" font-size="12.5" fill="var(--ink)" font-weight="700">—</text><rect x="10" y="78" width="5" height="36" rx="2.5" fill="var(--f2)"/><text x="25" y="94" font-size="13" fill="var(--ink)" font-weight="700">전자책</text><text x="25" y="109" font-size="11.5" fill="var(--muted)">100명 · 3만원</text><rect x="184" y="89" width="6" height="14" rx="4" fill="var(--f2)"/><text x="197" y="101" font-size="12.5" fill="var(--ink)" font-weight="700">300만</text><rect x="10" y="124" width="5" height="36" rx="2.5" fill="var(--f3)"/><text x="25" y="140" font-size="13" fill="var(--ink)" font-weight="700">본 강의</text><text x="25" y="155" font-size="11.5" fill="var(--muted)">40명 · 180만원</text><rect x="184" y="135" width="133" height="14" rx="4" fill="var(--f3)"/><text x="324" y="147" font-size="12.5" fill="var(--ink)" font-weight="700">7,200만</text><rect x="10" y="170" width="5" height="36" rx="2.5" fill="var(--f4)"/><text x="25" y="186" font-size="13" fill="var(--ink)" font-weight="700">심화</text><text x="25" y="201" font-size="11.5" fill="var(--muted)">5명 · 1,650만원</text><rect x="184" y="181" width="152" height="14" rx="4" fill="var(--f4)"/><text x="343" y="193" font-size="12.5" fill="var(--ink)" font-weight="700">8,250만</text></svg>\n  <figcaption><b>인원은 줄고 금액은 커집니다.</b> 맨 아래 \'심화\'는 일십백천·원크루입니다. 5명이 100명보다 27배 많은 돈을 냅니다. 전자책을 파는 이유는 300만원이 아니라, 1,650만원을 낼 다섯 명을 찾아내기 위해서입니다. 전환율은 전부 가정값입니다.</figcaption>\n</figure>\n\n<h2>13주 — 분기까지 남은 시간</h2>\n<figure class="fig">\n  <svg viewBox="0 0 400 206" role="img" aria-label="카페 누적 유입 목표 궤적. 주 250명씩 13주에 3,250명. 현재 0주차 0명."><line x1="36" y1="162.0" x2="384" y2="162.0" stroke="var(--line)" stroke-width="1"/><text x="30" y="166.0" font-size="10.5" fill="var(--muted)" text-anchor="end">0</text><line x1="36" y1="121.4" x2="384" y2="121.4" stroke="var(--line)" stroke-width="1"/><text x="30" y="125.4" font-size="10.5" fill="var(--muted)" text-anchor="end">1,000</text><line x1="36" y1="80.8" x2="384" y2="80.8" stroke="var(--line)" stroke-width="1"/><text x="30" y="84.8" font-size="10.5" fill="var(--muted)" text-anchor="end">2,000</text><line x1="36" y1="40.2" x2="384" y2="40.2" stroke="var(--line)" stroke-width="1"/><text x="30" y="44.2" font-size="10.5" fill="var(--muted)" text-anchor="end">3,000</text><polyline points="36.0,162.0 62.8,151.8 89.5,141.7 116.3,131.5 143.1,121.4 169.8,111.2 196.6,101.1 223.4,90.9 250.2,80.8 276.9,70.6 303.7,60.5 330.5,50.3 357.2,40.2 384.0,30.0" fill="none" stroke="var(--f3)" stroke-width="2" stroke-linejoin="round"/><circle cx="62.8" cy="151.8" r="4.5" fill="var(--f4)" stroke="var(--card)" stroke-width="2"/><text x="62.8" y="140.8" font-size="11" fill="var(--ink)" text-anchor="middle" font-weight="700">1주</text><circle cx="143.1" cy="121.4" r="4.5" fill="var(--f4)" stroke="var(--card)" stroke-width="2"/><text x="143.1" y="110.4" font-size="11" fill="var(--ink)" text-anchor="middle" font-weight="700">1달</text><circle cx="384.0" cy="30.0" r="4.5" fill="var(--f4)" stroke="var(--card)" stroke-width="2"/><text x="384.0" y="19.0" font-size="11" fill="var(--ink)" text-anchor="end" font-weight="700">분기</text><circle cx="36.0" cy="162.0" r="5" fill="var(--red)"/><text x="47.0" y="178.0" font-size="11.5" fill="var(--red)" font-weight="700">지금 0명</text><text x="36" y="198" font-size="10.5" fill="var(--muted)">10/19</text><text x="143.1" y="198" font-size="10.5" fill="var(--muted)" text-anchor="middle">11/17</text><text x="384" y="198" font-size="10.5" fill="var(--muted)" text-anchor="end">2027/1/17</text></svg>\n  <figcaption>주 250명이 분기 3,000명 속도입니다. 한 주를 비우면 250명이 사라지고, 그만큼 1월 런칭 인원이 줄어듭니다. <b>빨간 점이 오늘입니다.</b></figcaption>\n</figure>\n\n<h2>구간별로 얻어야 하는 결과</h2>\n<div class="card">\n  <p style="margin:0 0 6px">각 구간에 <b>딱 하나</b>의 집중이 있습니다. 나머지는 그 하나를 떠받치는 것들입니다.</p>\n  <div class="note">네모는 끝났는지 아닌지 판정 가능한 것만 적었습니다. \'검토한다\' 같은 건 결과가 아닙니다.</div>\n</div>\n\n<div class="ms on">\n  <h3>1주 <span class="when">10/19 월 ~ 10/25 일</span></h3>\n  <ul>\n    <li>카페 신규 <b>250명</b></li>\n    <li>실측 CAC 한 개 — 쓴 광고비 ÷ 들어온 사람 수</li>\n    <li>6기 강의 런칭 완료 (10/25)</li>\n    <li>6:4의 분모 확정 — A안인가 B안인가 (<b>1,440만원</b> 차이)</li>\n    <li>종혁 본부장에게 과거 카페 월 4,000명 당시 광고비 확인</li>\n  </ul>\n  <div class="one"><b>이번 주의 하나 — 광고를 켜는 것.</b> 지금 0입니다. 다른 다섯이 다 밀려도 이건 월요일에 켜야 합니다. 분기 전체가 여기서 시작합니다.</div>\n</div>\n\n<div class="ms">\n  <h3>1달 <span class="when">~ 11/17</span></h3>\n  <ul>\n    <li>카페 누적 <b>1,000명</b> (4주 × 250)</li>\n    <li>도구공방 결제 가동 — 포트원 연결 완료</li>\n    <li>전자책 1종 발행 + <b>첫 결제 발생</b></li>\n    <li>가을님 촬영 완료 — 그 전에 손익분기 18명 사전 고지</li>\n    <li>CAC 4주 추세 확인 (오르는가 유지되는가)</li>\n    <li>11월 메이븐 정산 1,800만</li>\n  </ul>\n  <div class="one"><b>이번 달의 하나 — 첫 결제가 도는 것.</b> 금액은 상관없습니다. 3만원이라도 결제가 한 번 돌면 \'팔 수 있는 구조\'가 증명되고, 그때부터 광고를 늘릴 근거가 생깁니다.</div>\n</div>\n\n<div class="ms">\n  <h3>분기 <span class="when">~ 2027/1/17</span></h3>\n  <ul>\n    <li>카페 누적 <b>3,000명</b></li>\n    <li>1월 자사 강의 런칭 — <b>300명</b></li>\n    <li>12월 정산 2,300~2,800만 (메이븐 + 6기)</li>\n    <li>가을님 정산 500만 이상 = <b>23명</b></li>\n    <li>가정값 6개가 전부 실측값으로 바뀜</li>\n  </ul>\n  <div class="one"><b>이번 분기의 하나 — 1월 런칭 인원.</b> 누적 루크 수익 <b>2.27~2.32억</b>이 여기서 결정됩니다. 300명이면 1.79억, 150명이면 8,521만입니다.</div>\n</div>\n\n<div class="ms">\n  <h3>반기 <span class="when">~ 2027/4/17</span></h3>\n  <ul>\n    <li>2회차 런칭 완료 (4월) — 누적 <b>4.06~4.11억</b></li>\n    <li>카페 누적 6,400명</li>\n    <li>기존 500명에서 고가 <b>2명</b></li>\n    <li>여섯 엔진 중 <b>3개 이상</b>이 실제로 현금을 냄</li>\n  </ul>\n  <div class="one"><b>반기의 하나 — 반복이 되는가.</b> 1회는 운이고 2회는 시스템입니다. 2회차가 1회차의 70% 아래면 모델이 아니라 일회성 이벤트였던 겁니다.</div>\n</div>\n\n<div class="ms">\n  <h3>1년 <span class="when">~ 2027/10/17</span></h3>\n  <ul>\n    <li>분기 4회 완주 — 누적 <b>7.63~7.68억</b></li>\n    <li>카페 누적 12,000명 유입 / 구매자 1,200명</li>\n    <li>기존 회원 고가 <b>5~7명</b></li>\n    <li>상호변경 + 사무실 이전 등기 완료</li>\n  </ul>\n  <div class="one"><b>1년의 하나 — 광고를 끄면 멈추는가.</b> 멈춘다면 1년 동안 광고 대행사를 만든 것이고, 안 멈춘다면 자산을 만든 겁니다. 그 답은 <b>미전환 10,800명과 기존 500명이 광고 없이 얼마를 내는가</b>로 나옵니다.</div>\n</div>\n\n<h2>집중을 지키는 규칙 셋</h2>\n<div class="card gold">\n  <ul class="list">\n    <li><div class="t">1. 매일 09:00~09:30은 엔진 1</div><div class="m">요일과 무관. 목요일에도. 이걸 빼면 나머지 다섯 엔진의 모수가 사라집니다</div></li>\n    <li><div class="t">2. 구간마다 \'하나\'만 본다</div><div class="m">1주는 광고 켜기, 1달은 첫 결제, 분기는 런칭 인원. 나머지 항목이 밀려도 이 하나가 되면 그 구간은 성공입니다</div></li>\n    <li class="big"><div class="t">3. 2주 연속 70% 아래면 숫자를 내려 잡는다</div><div class="m">주 250명 대비. 희망 섞인 목표를 1월까지 들고 가면 그때 고치는 비용이 훨씬 큽니다</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  <b>근거</b>\n  <ul>\n    <li>과거 이력(롯데택배·마켓컬리, 법인 설립 2022-03-16, 수강생 약 3,000명, 유튜브 1만·카톡 1천) — 루크님이 그동안 말씀하신 것</li>\n    <li>현재 \'확정\' 줄 — 10월 메이븐 1,800만 수령, 6기 문의 80명, 초월스토리 루크 8% 합의는 모두 루크님 말씀 또는 노션 [결정] 기록</li>\n    <li>카페 유입 0명·도구공방 미연결·전자책 0종 — 2026-10-17 기준 아직 시작 전이라는 전제. <b>이미 진행된 것이 있으면 알려주시면 고칩니다</b></li>\n    <li>누적 수익 2.27억 / 4.06억 / 7.63억 — 분기당 루크 1.79억(B안, 300명·객단가 180만)에 11~12월 확정분과 가을님 768만을 더한 값. 전부 가정값 위에 쌓은 숫자입니다</li>\n    <li>주 250명 = 분기 3,000명 ÷ 12주. 13주차 3,250명은 선형 환산값</li>\n    <li>색 램프는 순서형(ordinal) 기준으로 밝기 단조·단일 색상·표면 대비를 검증해 밝은·어두운 테마 각각 통과시킨 값입니다</li>\n  </ul>\n</div>\n'

def write(path, html):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

# ---------------------------------------------------------------- 일십백천 전략 재평가
ILSIP = '<div class="hero">\n  <h1>일십백천 — 유지할 것과 바꿀 것</h1>\n  <div class="sub">수요가 적은 게 문제인가, 500명에서 8명을 집어내는 장치가 없는 게 문제인가</div>\n  <div class="goal">\n    <div><b>990만</b><span>일십백천 정가 (확인됨)</span></div>\n    <div><b>8.3명</b><span>자산 가치 48%를 지는 인원</span></div>\n    <div><b>1.7%</b><span>500명 중 그 8명의 비중</span></div>\n    <div><b>없음</b><span>지금 있는 선별 장치</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">결론 먼저</h3>\n  <p style="margin:0 0 10px"><b>개편은 맞습니다. 다만 커리큘럼이 아니라 이름과 앞단입니다.</b></p>\n  <ul class="list">\n    <li><div class="t">커리큘럼 — 그대로 둡니다</div><div class="m">가볍게 만들면 자산 가치의 48%를 지고 있는 한 줄을 깎습니다</div></li>\n    <li><div class="t">이름과 약속 — 바꿉니다</div><div class="m">비용 0원. 지금 팔고 있는 이름과 실제 배송물이 어긋나 있습니다</div></li>\n    <li><div class="t">간단한 점수 — 신설합니다. 단 일십백천 안이 아니라 도구공방 앞단에</div><div class="m">점수는 상품이 아니라 선별기입니다</div></li>\n  </ul>\n  <div class="note">원크루는 말씀대로 이번 논의에서 제외했습니다.</div>\n</div>\n\n<h2>1. 지금 실제로 일어나고 있는 일</h2>\n<div class="card">\n  <p style="margin:0 0 10px">일십백천 수강생 컨설팅 기록에 실제로 올라온 주제들입니다.</p>\n  <ul class="list">\n    <li><div class="t">타오바오 소싱 · 수경 호환 재문의</div></li>\n    <li><div class="t">박스 후보 선정 · 일러스트 방향</div></li>\n    <li><div class="t">식품 파일럿 예산 600만 · 손절 기준</div></li>\n    <li><div class="t">수경 브랜드 10월 재시동 · 보조 품목 규칙 사전조사</div></li>\n    <li><div class="t">새 소싱 프로그램 진행 상황 공유</div></li>\n  </ul>\n  <div class="emph">이 중 \'브랜드 인큐베이팅\'으로 읽히는 건 <b>일러스트 방향 하나</b>입니다. 나머지는 전부 <b>무엇을 팔지 고르고, 얼마까지 걸고, 어디서 끊을지</b>에 대한 것입니다.</div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">수요가 적어 보이는 첫 번째 후보</h3>\n  <p style="margin:0">수요 그 자체가 아니라 <b>이 어긋남</b>입니다. 990만원을 쓰는 사람은 "브랜드를 인큐베이팅하고 싶어서" 결제하지 않습니다. <b>뭘 팔지 모르겠고 잃는 게 무서워서</b> 결제합니다. 지금 간판은 전자를 약속하는데, 안에서 배송되는 건 후자입니다.</p>\n  <div class="note">그래서 개편 1순위는 커리큘럼이 아니라 간판입니다. 돈도 시간도 들지 않습니다.</div>\n</div>\n\n<h2>2. "수요가 적다" — 맞지만 오진입니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">500명 자산 분석에서 나온 숫자를 확인된 정가로 다시 계산했습니다.</p>\n  <div class="kv">\n    <dt>500명 연 잠재력</dt><dd>1.72억</dd>\n    <dt>그중 고가 전환</dt><dd><b>8,250만 (48%)</b></dd>\n    <dt>÷ 990만</dt><dd><b>8.3명</b></dd>\n    <dt>500명 중 비중</dt><dd>1.7%</dd>\n  </div>\n</div>\n\n<figure class="fig">\n<svg viewBox="0 0 400 132" role="img" aria-label="500명 중 일십백천 구매자는 인원으로는 1.7퍼센트지만 가치로는 48퍼센트를 차지한다">\n  <text x="2" y="13" font-size="12" font-weight="700" fill="var(--ink)">인원</text>\n  <text x="398" y="13" font-size="11" fill="var(--muted)" text-anchor="end">8명 / 500명 · 1.7%</text>\n  <rect x="2" y="19" width="396" height="22" rx="3" fill="var(--f1)"/>\n  <rect x="2" y="19" width="6.6" height="22" rx="2" fill="var(--f4)"/>\n\n  <text x="2" y="69" font-size="12" font-weight="700" fill="var(--ink)">가치</text>\n  <text x="398" y="69" font-size="11" fill="var(--muted)" text-anchor="end">8,250만 / 1.72억 · 48%</text>\n  <rect x="2" y="75" width="396" height="22" rx="3" fill="var(--f1)"/>\n  <rect x="2" y="75" width="190" height="22" rx="3" fill="var(--f4)"/>\n\n  <rect x="2" y="115" width="10" height="10" rx="2" fill="var(--f4)"/>\n  <text x="17" y="124" font-size="11" fill="var(--muted)">일십백천 구매자</text>\n  <rect x="150" y="115" width="10" height="10" rx="2" fill="var(--f1)"/>\n  <text x="165" y="124" font-size="11" fill="var(--muted)">나머지 492명</text>\n</svg>\n<figcaption>같은 500명을 두 번 재면 이렇게 됩니다. 인원으로는 눈에 안 보이는 1.7%가 가치의 절반을 지고 있습니다.</figcaption>\n</figure>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">정정 — 필요한 성사 건수가 1.7배 늘었습니다</h3>\n  <p style="margin:0">500명 분석을 만들 때 저는 고가 단가를 <b>1,650만</b>으로 잡았고, 그래서 8,250만이 <b>5명</b>이었습니다. 확인된 정가는 <b>990만</b>입니다. 같은 8,250만을 만들려면 <b>5명이 아니라 8~9명</b>을 닫아야 합니다.</p>\n  <div class="note">선별 장치가 더 급해졌다는 뜻입니다. 감으로 5명을 찾는 것과 8~9명을 찾는 것은 다른 난이도입니다.</div>\n</div>\n\n<div class="card">\n  <p style="margin:0"><b>990만 티어는 수요가 적어야 정상인 티어입니다.</b> 연 8명이면 자산의 절반을 만듭니다. 300명을 모을 필요가 없는 상품에 "수요가 적다"는 진단을 붙이면, 고치지 않아도 되는 걸 고치게 됩니다.</p>\n  <div class="emph">병목은 수요 총량이 아니라 <b>500명에서 그 8명을 집어내는 장치</b>입니다. 그게 지금 없습니다.</div>\n</div>\n\n<h2>3. "린하지 못하게 만든다" — 맞지만 층을 잘못 지목했습니다</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="white-space:nowrap">층</th><th style="white-space:nowrap">가격</th><th style="white-space:nowrap">연 인원</th><th>린해야 하나</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">전자책</td><td style="white-space:nowrap">3만</td><td style="white-space:nowrap">300명</td><td><b>린해야 함</b> — 당장 움직이는 게 전부</td></tr>\n      <tr><td style="white-space:nowrap">본강의</td><td style="white-space:nowrap">180만</td><td style="white-space:nowrap">300명</td><td><b>린해야 함</b> — 혼자 고쳐야 하니까</td></tr>\n      <tr><td style="white-space:nowrap">일십백천</td><td style="white-space:nowrap">990만</td><td style="white-space:nowrap">8~9명</td><td><b>깊어야 함</b> — 깊이를 산 사람입니다</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <p style="margin:10px 0 0">약 400편 영상 강의와 1:1을 990만에 산 사람에게 "빠르게 MVP 내고 피벗하세요"는 그가 산 물건이 아닙니다. 그는 <b>혼자 결정하지 않아도 되는 상태</b>를 샀습니다.</p>\n  <div class="emph">간단한 개념은 <b>아래로</b> 내려야 합니다. 일십백천을 깎는 데 쓰면 48% 한 줄을 깎습니다.</div>\n</div>\n\n<h2>4. 점수가 실제로 하는 일 — 상품이 아니라 선별기</h2>\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>a</b><span>린</span></div>\n    <div class="pgb">\n      <h3>오늘 재고 오늘 하나 고친다</h3>\n      <p style="margin:0">점수가 있으면 수강생이 "다음 주 강의까지 기다릴" 이유가 없어집니다. 피벗이 빨라집니다. 말씀하신 걱정을 정확히 해결하는 부분입니다.</p>\n    </div>\n  </div>\n</div>\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>b</b><span>욕구</span></div>\n    <div class="pgb">\n      <h3>격차가 숫자로 보이면 990만이 설득이 아니라 산수가 된다</h3>\n      <p style="margin:0">"지금 23점, 혼자 가면 45점, 같이 가면 80점." 이 문장은 설득이 아니라 비교입니다. 상담에서 가장 많이 걸리는 지점이 손실 공포인데, 격차가 숫자면 공포가 계산으로 바뀝니다.</p>\n    </div>\n  </div>\n</div>\n<div class="card accent">\n  <div class="pg">\n    <div class="pgn"><b>c</b><span>선별</span></div>\n    <div class="pgb">\n      <h3>500명이 점수대로 자동 분류된다</h3>\n      <p style="margin:0">낮으면 전자책·본강의, 높고 자본·시간이 있으면 일십백천 후보. <b>이게 지금 없는 바로 그것입니다.</b></p>\n      <div class="emph">(a)와 (b)는 수강생 편의입니다. <b>(c)가 매출입니다.</b> 루크에게 가장 값진 건 점수가 가르치는 기능이 아니라 <b>8명을 지목하는 기능</b>입니다.</div>\n    </div>\n  </div>\n</div>\n\n<h2>5. 확인된 것과 확인 못 한 것</h2>\n<div class="card blue">\n  <h3 style="margin:0 0 8px">확인된 것 — 정량화를 앞단에 두는 방향 자체</h3>\n  <p style="margin:0">자청 쪽 수업 후기(오픈애즈)에 따르면 수업의 핵심 원칙은 <b>"사업의 객관화와 정량화"</b>입니다. 감정적·추상적 표현 대신 숫자로 설명하게 만들고, 예시로 든 한 줄이 "10년 동안 뷰티 마케팅 1632개를 했습니다"입니다. 2시간 안에 자기 사업 소개 영상을 찍게 하는 <b>메타인지 훈련</b>도 나옵니다.</p>\n  <div class="note">점수라는 형태는 그 글에 없습니다. 다만 <b>정량화를 앞단에 두는 방향</b> 자체는 후기로 확인됩니다 — 가려는 방향은 맞습니다.</div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">확인 못 한 것 — V스코어의 실제 정의</h3>\n  <p style="margin:0 0 8px">검색 6회(자청 · 이상한마케팅 · 브이스코어 · V-Score · 사업 진단 조합)에서 <b>정의가 적힌 문서를 찾지 못했습니다.</b> 지어내지 않겠습니다.</p>\n  <p style="margin:0">위 4번의 (a)(b)(c)는 <b>\'점수라는 장치가 구조적으로 하는 일\'</b>이고, 자청 쪽 실제 설계가 아닙니다. 들으신 출처(라이브인지 유튜브인지 수업인지)를 주시면 실제 설계로 다시 평가합니다.</p>\n  <div class="warn">"엠타트업"도 검색으로 확인되지 않았습니다. 철자 확인 필요 — 엠스타트업·M스타트업으로도 안 나왔습니다.</div>\n</div>\n\n<h2>6. 그래서 무엇을 바꾸나</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th></th><th>지금</th><th>바꾼 뒤</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">이름·약속</td><td>브랜드 인큐베이팅</td><td><b>실제 하는 일로</b> — 뭘 팔지 고르고 어디서 끊을지 같이 앉아 돌리는 것</td></tr>\n      <tr><td style="white-space:nowrap">커리큘럼</td><td>약 400편 + 1:1</td><td>그대로</td></tr>\n      <tr><td style="white-space:nowrap">가격</td><td>990만</td><td>그대로</td></tr>\n      <tr><td style="white-space:nowrap">앞단</td><td>없음</td><td><b>점수 5문항</b> — 도구공방에</td></tr>\n      <tr><td style="white-space:nowrap">선별</td><td>감</td><td>점수대</td></tr>\n      <tr><td style="white-space:nowrap">원크루와의 관계</td><td>수료자가 올라오는 사다리</td><td>그대로 (이번 논의 제외)</td></tr>\n    </tbody>\n  </table>\n  </div>\n</div>\n\n<h2>7. 이 판단이 깨지는 조건</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">일십백천 수강생이 이미 충분히 많다면</div><div class="m">기록에서 확인되는 건 김종진 대표님과 익명 1명, <b>2명</b>입니다. 실제로 훨씬 많다면 선별기 얘기가 아니라 증설 얘기가 맞습니다 — 실제 인원 <b>확인 필요</b></div></li>\n    <li><div class="t">완주율·만족도가 낮다면</div><div class="m">"깊이를 유지하라"가 흔들립니다. 깊이를 팔았는데 배송이 안 되고 있다는 뜻이니까요 — <b>확인 필요</b></div></li>\n    <li><div class="t">500명 중 990만을 낼 수 있는 사람이 8명 미만이면</div><div class="m">48%는 종이 위 숫자입니다. 그러면 일십백천이 아니라 중간 티어(180만)를 두껍게 하는 게 맞습니다</div></li>\n  </ul>\n  <div class="note">세 조건 중 하나라도 걸리면 권고가 바뀝니다. 먼저 재고 그 다음에 고치는 순서입니다.</div>\n</div>\n\n<h2>8. 지금 할 일 셋</h2>\n<div class="card accent">\n  <ul class="list"><li><div class="t">1. 10/23 컨설팅에서 한 문장 질문</div><div class="m">"결제 직전에 가장 무서웠던 게 뭐였나요?" — 이 답이 새 간판의 원료입니다. 일정은 이미 잡혀 있습니다(타오바오 소싱·식품 파일럿 예산·손절 기준 점검).</div></li><li><div class="t">2. 점수 5문항 초안</div><div class="m">일십백천 커리큘럼에서 뽑아서 도구공방 앞단에 둡니다. 상품이 아니라 선별기이므로 무료 또는 전자책에 묶습니다.</div></li><li><div class="t">3. 수강생 실제 수와 완주율 세기</div><div class="m">아임웹 정리(정기결제 해지·환불 요청)할 때 강의실 로그로 같이 셉니다. 7번의 세 조건을 여기서 닫습니다.</div></li></ul>\n</div>\n\n<h2>확인 필요</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">V스코어의 실제 정의와 출처</div><div class="m">검색 6회 실패. 들으신 경로(라이브·유튜브·수업)</div></li>\n    <li><div class="t">"엠타트업" 정확한 철자·회사명</div></li>\n    <li><div class="t">일십백천 누적 수강생 수 · 완주율</div></li>\n    <li><div class="t">500명 중 990만 결제 가능 자본을 가진 인원</div></li>\n    <li><div class="t">고가 전환율</div><div class="m">500명 분석에서 제가 가정한 값입니다. 단가 990만은 확인됐지만 전환율은 아직 가정입니다</div></li>\n  </ul>\n</div>\n\n<p class="src">근거 — 가격(일십백천 990만 / 원크루 정가 3,900만 · 수강생 출신 3,300만): 루크 노션 가격표. 커리큘럼(약 400편 영상 + 1:1): <a href="../philosophy/">삼각 파이프라인</a>. 수강생 컨설팅 주제 5건: 노션 Action Item 기록(2026-09-20 · 09-30 · 10-01 · 10-23 · 10-31). 500명 자산 1.72억 · 고가 8,250만(48%): <a href="../engine/">식스 엔진</a> 500명 분석. 자청 쪽 수업 원칙(객관화·정량화, "뷰티 마케팅 1632개", 2시간 메타인지 미션): <a href="https://www.openads.co.kr/content/contentDetail?contsId=9383">오픈애즈 수업 후기</a>. V스코어 정의 및 "엠타트업": 확인 실패 — 지어내지 않았습니다.</p>\n'


# ---------------------------------------------------------------- 전략 재점검 (플라우드 3인)
REVIEW = '<div class="hero">\n  <h1>전략 재점검 — 남에게 가르친 것과 자기 회사</h1>\n  <div class="sub">플라우드 녹음 4건(신정현·뿌요·디노)에서 꺼낸 전략 정리와 전문가 6인 비평</div>\n  <div class="goal">\n    <div><b>16개</b><span>벌려 둔 전선 (기존 6 + 신규 10)</span></div>\n    <div><b>2배</b><span>광고비 900만 vs 1,800만 충돌</span></div>\n    <div><b>0개</b><span>손절 기준이 문서화된 엔진</span></div>\n    <div><b>3명</b><span>동시에 뽑겠다고 한 신규 인력</span></div>\n  </div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">먼저 — 오늘이 그 수요일입니다</h3>\n  <p style="margin:0">10/19 신정현님 회의에 <b>"정혁 본부장 수요일 출근"</b>이 Action Item으로 올라가 있습니다. 오늘(10/21)이 그날이고, 아래 <b>충돌 1</b>이 그 자리에서 닫아야 할 1번 의제입니다. 그거 하나만 닫아도 이 페이지 값은 합니다.</p>\n</div>\n\n<h2>세 대화에서 나온 것</h2>\n\n<div class="card accent">\n  <h3 style="margin:0 0 6px">신정현 10-19 <span class="tag">68분</span></h3>\n  <p style="margin:0 0 8px"><b>확장.</b> 파트너 레벨에서 새 전선을 여는 회의였습니다.</p>\n  <ul class="list">\n    <li><div class="t">내수 + 역직구 플랫폼 2개 구축</div><div class="m">위너 시스템(카탈로그 매칭·최저가 우선 노출) · 플레이오토 연동 · 쇼피/아마존 단일 모체 계정</div></li>\n    <li><div class="t">물류 회전 프로모션</div><div class="m">출고 적은 요일(금요일) 건당 택배비 1,000원 지원</div></li>\n    <li><div class="t">오프라인 + 퀵커머스</div><div class="m">무인점포·샵인샵(올리브영 편의점화 벤치마킹) · 쿠팡이츠/배민 연계 2,000원 당일 직배송</div></li>\n    <li><div class="t">교육 린 전환</div><div class="m">주입식·밀착형 → VOD + 전자책 · 매주 월요일 무료 라이브 특강 + 과제 첨삭</div></li>\n    <li><div class="t">커뮤니티 개방</div><div class="m">통제형 → 오픈 단톡방, 자율 해결 원칙 · 주간/야간 질의응답 튜터 2명</div></li>\n    <li><div class="t">강사 라이선스</div><div class="m">콘텐츠 + 프로그램 제공하고 매출 10% 공유 또는 구독료</div></li>\n    <li><div class="t">조직</div><div class="m">책임자급 월 518만 수준 · 신규 수습 3개월 250만 → 정식 300만 · 유튜브 공고 · 지인 채용 지양 · \'기말고사\' 프레이밍</div></li>\n    <li><div class="t">장기</div><div class="m">무차입 성장 · 2년 집중 후 높은 밸류에이션 엑시트</div></li>\n  </ul>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 6px">뿌요(최근영) 10-19 <span class="tag">3시간 38분</span></h3>\n  <p style="margin:0 0 8px"><b>절제.</b> 뿌요님 코칭인데, 회사 로드맵이 여기서 가장 구체적으로 나왔습니다.</p>\n  <ul class="list">\n    <li><div class="t">2027년 서울 이전 — 성신여대·보문</div><div class="m">현 거점은 물류/3PL 전용, 신규 공간은 사무·강의·커뮤니티 오픈스페이스로 이원화</div></li>\n    <li><div class="t">2027년 1월 대규모 강의 런칭</div><div class="m"><b>광고비 1,800만</b> · 수강생 300명(전환율 10%) · 카페 월 신규 1,000명 × 3개월 = 총 3,000명</div></li>\n    <li><div class="t">그 외 런칭</div><div class="m">인베이더 강의 40~80명 · 가을님 리셀 강의 11월 말 런칭 45명 목표</div></li>\n    <li><div class="t">카르텔 배분</div><div class="m">기획 6 : 강사·운영 4</div></li>\n    <li><div class="t">뿌요님께 준 원칙 — 이게 핵심입니다</div><div class="m">광고비는 대출이 아니라 순수익에서 재투자 · ROAS &lt; 1 지속 시 즉시 손절 · 생활비(200~300만)와 사업 계좌 분리 · 3개월 유지=최소 실력, 1년=안정성, 3년=업계 인정 · 수익 하락 시 즉각 비용 절감 프로토콜 · 허영심 통제</div></li>\n  </ul>\n</div>\n\n<div class="card blue">\n  <h3 style="margin:0 0 6px">디노(김수민) 09-28 · 10-06 <span class="tag">30분 + 21분</span></h3>\n  <p style="margin:0 0 8px"><b>린.</b> 사흘 전 제가 \'점수\'를 제안했던 그 개념이, 이미 루크님 입에서 나와 있었습니다.</p>\n  <ul class="list">\n    <li><div class="t">09-28 — 린 MVP 방법론을 직접 가르침</div><div class="m">7~10일 짧은 주기로 아이템 하나 · AI로 2~3일 만에 전자책/상품페이지 MVP · 10만원 소액 광고로 즉시 반응 테스트 · 재미 없거나 성과 없으면 미련 없이 버리고 다음 · 짧게 3~5개, 길어도 30개 이내에 성공 아이템 발견</div></li>\n    <li><div class="t">09-28 — 그리고 \'점수\'의 원형</div><div class="m">AI로 실행 가능한 수익 아이템 100개를 <b>상대평가 학점(S, A+ …)과 예상 수익</b>으로 정리하게 함</div></li>\n    <li><div class="t">10-06 — 단가가 이미 깨져 있음</div><div class="m">힉스필드 영상 <b>1건당 약 20만원</b> · 크레딧 1200 소진에 10~20만원 · "수익성 악화 확인됨"</div></li>\n    <li><div class="t">10-06 — 루틴 고정</div><div class="m">3일 학습-제작 사이클 · 토 평가 / 일 재기획 / 월·화 학습 / 수 발행 · 릴스 매일 1개</div></li>\n  </ul>\n</div>\n\n<h2>충돌 1 — 광고비가 두 버전으로 존재합니다</h2>\n<div class="card">\n  <div class="kv">\n    <dt>식스 엔진 페이지</dt><dd>분기 광고 <b>900만</b> → 3,000명 (CAC 3,000원)</dd>\n    <dt>뿌요 세션 10-19</dt><dd>2027년 1월 광고비 <b>1,800만</b> → 3,000명 (CAC 6,000원)</dd>\n  </div>\n  <p style="margin:10px 0 0">같은 3,000명인데 숫자가 두 배입니다. 둘 중 하나는 틀렸고, 어느 쪽이 틀렸느냐에 따라 전체 모델의 절반이 움직입니다.</p>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">두 가지 해석, 전혀 다른 결과</h3>\n  <ul class="list">\n    <li><div class="t">(가) 예산을 1,800만으로 늘린 것이다</div><div class="m">비용이 분기당 900만 늘어납니다. 연 3,600만. 견딜 만합니다.</div></li>\n    <li><div class="t">(나) 실제 CAC가 6,000원이다</div><div class="m">900만으로는 <b>1,500명밖에 안 모입니다.</b> 전환 10%면 150명. 매출 5.4억 → 2.7억. <b>반토막입니다.</b></div></li>\n  </ul>\n</div>\n\n<figure class="fig">\n<svg viewBox="0 0 400 108" role="img" aria-label="같은 광고비 900만원으로 CAC 3000원이면 3000명, CAC 6000원이면 1500명이 모인다">\n  <text x="2" y="13" font-size="12" font-weight="700" fill="var(--ink)">광고 900만 · CAC 3,000원</text>\n  <text x="398" y="13" font-size="11" fill="var(--muted)" text-anchor="end">3,000명 → 5.4억</text>\n  <rect x="2" y="19" width="396" height="22" rx="3" fill="var(--f4)"/>\n\n  <text x="2" y="69" font-size="12" font-weight="700" fill="var(--ink)">광고 900만 · CAC 6,000원</text>\n  <text x="398" y="69" font-size="11" fill="var(--muted)" text-anchor="end">1,500명 → 2.7억</text>\n  <rect x="2" y="75" width="198" height="22" rx="3" fill="var(--f2)"/>\n</svg>\n<figcaption>예산을 안 늘리고 CAC만 두 배가 되면 이렇게 됩니다. 1월 런칭 하나에서 2.7억이 왔다 갔다 합니다.</figcaption>\n</figure>\n\n<div class="warn">종혁 본부장님께 오늘 물어볼 한 문장: <b>"과거에 카페 회원 1명 모으는 데 실제로 얼마 들었습니까?"</b> 이 답이 3,000원이면 식스 엔진이 맞고, 6,000원이면 모든 페이지의 7.14억을 다시 써야 합니다.</div>\n\n<h2>충돌 2 — 가르친 것과 하는 것이 다릅니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">이게 이번 정리에서 가장 날카로운 지점입니다. 루크님이 뿌요님과 디노님께 준 원칙을, 루크님 회사에 그대로 대 봤습니다.</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:42%">남에게 한 말</th><th>자기 회사는</th></tr></thead>\n    <tbody>\n      <tr><td>"7~10일 안에 안 되면 버려라"<br><small>→ 디노</small></td><td>신규 전선 10개를 한 회의에서 동시에 염. 기존 6개 위에 얹힘. <b>어느 것도 폐기 기한이 없음</b></td></tr>\n      <tr><td>"ROAS &lt; 1 지속 시 즉시 손절"<br><small>→ 뿌요</small></td><td>6개 엔진 중 손절 기준이 문서화된 것 <b>0개</b></td></tr>\n      <tr><td>"광고비는 대출이 아니라 순수익에서"<br><small>→ 뿌요</small></td><td>1월 광고비 1,800만의 출처가 명시되지 않음 — <b>확인 필요</b></td></tr>\n      <tr><td>"3개월 유지해야 최소 실력"<br><small>→ 뿌요</small></td><td>메이븐 1,800만은 10월·11월 2개월. 12월은 "20일 라이브 보고 결정". <b>아직 3개월 기준 미달</b></td></tr>\n      <tr><td>"수익 하락 시 즉각 비용 절감"<br><small>→ 뿌요</small></td><td>매출 확정 전에 서울 이전 + 3명 채용이 먼저 섭니다</td></tr>\n      <tr><td>"성과 없으면 미련 없이 폐기"<br><small>→ 디노</small></td><td>디노님 영상 건은 10-06에 이미 "수익성 악화 확인". <b>본인 기준대로면 손절 신호였는데 비용 절감 최적화로 갔습니다</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="emph">이건 능력 문제가 아니라 <b>비대칭</b>입니다. 남의 사업은 린하게 보면서 자기 사업은 전부 살려두고 있습니다. 코치가 자기 코칭을 안 받는 전형적인 형태입니다.</div>\n</div>\n\n<h2>전문가 6인 비평</h2>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px"><span class="tag">CFO</span> 매출이 아니라 고정비가 먼저 섭니다</h3>\n  <p style="margin:0 0 8px">신규 고정비로 올라온 것을 세어 보면 — 실행 인재 250만(수습)→300만, 튜터 2명(금액 미정), 서울 사무실(임대료 미정), 책임자급 518만. <b>확정된 것만 월 250만, 미정이 셋입니다.</b></p>\n  <p style="margin:0 0 8px">11~12월 확보 예상이 4,100~4,600만입니다. 여기서 신규 고정비 3개월치가 빠지고, 1월 광고비 1,800만(또는 900만)이 또 빠집니다. <b>무차입 원칙이면 이 전부가 현금에서 나옵니다.</b></p>\n  <div class="emph">판정: 채용과 이전을 <b>1월 런칭 정산 이후로 미루십시오.</b> 매출이 선행하지 않은 고정비는 무차입 원칙과 정면으로 충돌합니다. 뿌요님께 "생활비와 사업 계좌를 분리하라"고 하신 것과 같은 말입니다.</div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px"><span class="tag">유통·물류</span> 위너 시스템은 고객끼리 마진을 깎게 만듭니다</h3>\n  <p style="margin:0 0 8px">내수 사이트에 "동일 상품 간 가격 흥정·비교 구매", 역직구에 "최저가 선정 판매자 우선 노출". 그런데 <b>그 판매자들이 전부 루크님 수강생입니다.</b></p>\n  <p style="margin:0 0 8px">쿠팡 위너가 작동하는 건 쿠팡이 트래픽을 독점하고 있어서입니다. 판매자는 마진을 깎아도 거래량이 늘어나 남습니다. <b>트래픽이 없는 위너 시스템은 마진만 깎고 거래는 안 늘립니다.</b> 수강생 입장에서는 돈 내고 배운 뒤 돈 내고 서로 싸우는 구조가 됩니다.</p>\n  <div class="emph">판정: 위너(최저가 경쟁) 말고 <b>카탈로그 통합 + 중복 상품 1인 독점 노출</b>로 뒤집으십시오. 같은 상품에 여러 수강생이 걸리면 가격이 아니라 <b>선착순·기여도·재고 보유</b>로 한 명을 세웁니다. 그러면 플랫폼이 마진을 지켜 주는 쪽이 되고, 그게 수강생이 돈 내고 쓸 이유가 됩니다.</div>\n  <div class="note">퀵커머스 2,000원 · 30~60분 배송은 별건입니다. 단가가 성립하는지만 따로 보십시오 — <b>확인 필요</b>.</div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px"><span class="tag">교육사업</span> 린 전환은 맞습니다. 단 층을 구분하십시오</h3>\n  <p style="margin:0 0 8px">"주입식·밀착형 → VOD + 전자책"은 <b>대중 강의층에서는 전적으로 옳습니다.</b> 그리고 이건 사흘 전 일십백천 판단과 충돌하지 않습니다. 린하게 바꾸자고 한 건 3만~180만 층이고, 990만 층이 아닙니다.</p>\n  <p style="margin:0 0 8px"><b>그리고 좋은 소식이 하나 있습니다.</b> 제가 "점수 선별기를 도구공방 앞단에 신설하라"고 했던 그 자리가, 이미 생겼습니다 — <b>매주 월요일 무료 라이브 + 과제 첨삭</b>입니다. 새 채널을 만들 필요가 없습니다. 월요일마다 점수를 재면 500명이 자동으로 분류됩니다.</p>\n  <p style="margin:0 0 8px">문항 설계도 이미 있습니다. 디노님께 시킨 <b>"아이템 100개를 상대평가 학점(S, A+)과 예상 수익으로 정리"</b>가 점수의 원형입니다.</p>\n  <div class="emph">판정: 점수를 새로 발명하지 마십시오. <b>디노님께 준 학점 체계 + 월요일 라이브</b> 두 개를 붙이면 끝납니다. 이번 주 안에 가능합니다.</div>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px"><span class="tag">조직·HR</span> \'기말고사\'는 평가가 아니라 통보입니다</h3>\n  <p style="margin:0 0 8px">책임자급 518만에 걸맞은 성과를 내야 한다는 건 맞습니다. 문제는 <b>평가 기준이 사후에 생기고 있다는 것</b>입니다. 기말고사는 시험 범위를 먼저 알려줘야 기말고사입니다. 범위 없이 보는 시험은 평가가 아니라 통보고, 통보는 조직에서 신뢰를 깎습니다.</p>\n  <p style="margin:0 0 8px">수습 250만 → 정식 300만도, <b>무엇을 하면 300만이 되는지</b>가 공고에 없으면 좋은 사람이 안 옵니다. 회의에서 "탁월한 인재는 이미 자기 사업을 한다"고 하셨는데, 맞습니다. 그런 사람을 250만으로 데려오려면 <b>돈이 아닌 것</b>을 줘야 합니다 — 지분, 매출 연동, 또는 자기 브랜드를 키울 자리.</p>\n  <div class="emph">판정: 3명 동시 채용은 과합니다. <b>실행 인재 1명만 먼저</b> 뽑고, 튜터 2명은 커뮤니티를 열어 본 뒤 실제 질문량을 보고 결정하십시오. 질문이 안 오면 튜터는 0명이어도 됩니다.</div>\n</div>\n\n<div class="card blue">\n  <h3 style="margin:0 0 8px"><span class="tag">M&amp;A</span> 지금 구조로는 2년 뒤 밸류가 안 나옵니다</h3>\n  <p style="margin:0 0 8px">"2년 집중 후 높은 밸류에이션 엑시트"가 목표인데, 매출의 대부분이 <b>루크님 얼굴과 이름에 붙어 있습니다.</b> 멘토루크 브랜드, 1:1 컨설팅, 라이브, 상담. 인수자는 창업자가 빠지면 매출이 빠지는 사업에 배수를 낮게 매깁니다. 교육업은 특히 그렇습니다.</p>\n  <p style="margin:0 0 8px">또 <b>무차입 + 2년 엑시트는 서로 당깁니다.</b> 무차입은 성장 속도를 제한하고, 인수자는 성장률을 봅니다. 둘 다 가지려면 자본 대신 <b>남의 매출</b>을 붙여야 하는데, 그게 정확히 회의에 나온 <b>강사 라이선스(매출 10% 또는 구독료)</b>입니다.</p>\n  <div class="emph">판정: 엑시트를 진짜 할 거면 오늘부터 KPI를 하나 추가하십시오 — <b>"루크 없이 나온 매출 비중 %"</b>. 강사 라이선스 건수와 그 매출이 이 지표입니다. 회의에 아이디어로는 올라왔지만 숫자 목표가 없습니다. 2년 뒤 이 비중이 40%를 넘지 않으면 엑시트는 희망사항입니다.</div>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px"><span class="tag">코치</span> 디노님 건은 본인 기준대로면 이미 손절이었습니다</h3>\n  <p style="margin:0 0 8px">09-28에 "7~10일 안에 성과 없으면 미련 없이 버려라"라고 하셨습니다. 10-06에 영상 1건 20만원, "수익성 악화 확인". 릴스를 매일 1개 올리면 <b>월 30건 × 20만 = 600만원</b>입니다. 디노님 상황에서 월 600만 제작비는 성립하지 않습니다.</p>\n  <p style="margin:0 0 8px">그런데 10-06 회의는 손절이 아니라 <b>비용 절감 최적화</b>로 갔습니다. 모델 비교, 프롬프트 수정 규칙, MCP 연동. 전부 합리적이지만, 전부 <b>이 아이템을 살리는 방향</b>입니다. 본인이 준 규칙대로면 이건 폐기하고 100개 리스트의 2번으로 넘어갈 자리였습니다.</p>\n  <div class="emph">판정: 디노님께 <b>단가 상한을 먼저 주십시오</b> — "영상 1건 2만원 안에 안 들어오면 이 아이템은 버린다." 숫자가 없으면 최적화는 무한히 계속됩니다. 그리고 같은 질문을 루크님 엔진 6개에도 던지십시오.</div>\n</div>\n\n<h2>종합 판정</h2>\n<div class="card accent">\n  <p style="margin:0 0 10px"><b>방향은 맞고, 개수가 틀렸습니다.</b></p>\n  <ul class="list">\n    <li><div class="t">맞는 것</div><div class="m">교육 린 전환 · 커뮤니티 개방 · 강사 라이선스 · 무차입 · 물류를 자산으로 보는 시각</div></li>\n    <li><div class="t">틀린 것</div><div class="m">전선 개수(16개) · 위너 시스템의 방향 · 채용·이전 타이밍 · 손절 기준 부재</div></li>\n    <li><div class="t">모르는 것</div><div class="m">실제 CAC. 이거 하나가 7.14억이냐 3.5억이냐를 가릅니다</div></li>\n  </ul>\n  <div class="emph">루크님은 <b>남의 사업을 진단하는 능력은 이미 증명됐습니다.</b> 뿌요님께 준 재무 원칙, 디노님께 준 린 방법론 — 둘 다 정확합니다. 부족한 건 통찰이 아니라 <b>그 통찰을 자기 회사에 적용하는 규율</b>입니다. 그래서 이번 주에 새로 배울 건 없습니다. 이미 아는 걸 자기한테 쓰면 됩니다.</div>\n</div>\n\n<h2>이번 주에 할 일 다섯</h2>\n<div class="card accent">\n  <ul class="list"><li><div class="t">1. 오늘(10/21) 종혁 본부장님께 CAC 확정</div><div class="m">"과거에 카페 회원 1명 모으는 데 실제로 얼마 들었습니까?" 3,000원이면 유지, 6,000원이면 전 페이지 수치 재작성.</div></li><li><div class="t">2. 엔진 6개에 손절 기준 한 줄씩</div><div class="m">"언제까지 얼마가 안 나오면 끈다." 6줄이면 끝납니다. 뿌요님께 준 ROAS 규칙을 자기 것으로 가져오는 작업입니다.</div></li><li><div class="t">3. 신규 10개를 3개로 줄이기</div><div class="m">남길 것 제안: 월요일 무료 라이브(점수 선별기 자리) · 강사 라이선스(엑시트 지표) · 역직구 1개. 나머지 7개는 1월 런칭 정산 후로.</div></li><li><div class="t">4. 채용 3명 → 1명</div><div class="m">실행 인재만. 튜터는 커뮤니티 열고 질문량 보고 결정.</div></li><li><div class="t">5. 디노님께 단가 상한 통보</div><div class="m">"영상 1건 N만원 안에 안 들어오면 버린다." 본인이 가르친 규칙을 본인 사람에게 적용.</div></li></ul>\n</div>\n\n<h2>확인 필요</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">실제 CAC — 3,000원인가 6,000원인가</div><div class="m">가장 급한 한 가지</div></li>\n    <li><div class="t">1월 광고비 1,800만의 출처</div><div class="m">11~12월 순수익에서 나오는지, 아니면 다른 데서 당겨오는지</div></li>\n    <li><div class="t">튜터 2명 인건비 · 서울 사무실 임대료</div><div class="m">신규 고정비 총액이 이 둘 없이는 안 나옵니다</div></li>\n    <li><div class="t">책임자급 518만이 기존 인력인지 신규인지</div></li>\n    <li><div class="t">퀵커머스 2,000원 · 30~60분 배송의 실제 단가</div><div class="m">배달 플랫폼 수수료 포함 시 성립하는지</div></li>\n    <li><div class="t">디노님 영상 건의 손절 단가 기준</div><div class="m">아직 정해진 숫자가 없습니다</div></li>\n  </ul>\n</div>\n\n<p class="src">근거 — 플라우드 녹음 4건: 「신정현 10-19 이커머스 비즈니스 확장 및 교육 사업 고도화 전략 회의」(68분) · 「뿌요 10-19 코칭 세션: 비즈니스 정상화 및 온·오프라인 확장 로드맵」(3시간 38분) · 「09-28 디노(김수민)의 성장과 사업 방향성 재정립을 위한 멘토링」(30분) · 「김수민 2026-10-06」(21분). 숫자(광고비·인원·급여·단가)는 각 녹음 요약에 적힌 값 그대로이고, CAC 6,000원(=1,800만÷3,000명), 월 600만(=30건×20만), 전선 16개(기존 6 + 신규 10)는 그 값으로 제가 한 산수입니다. 기존 모델 수치는 <a href="../engine/">식스 엔진</a>, 990만 티어 판단은 <a href="../ilsip/">일십백천</a> 참조.</p>\n'


# ---------------------------------------------------------------- 박종혁 계약서 초안
CONTRACT = '<div class="hero">\n  <h1>민트(박종혁) — 1차 계약서</h1>\n  <div class="sub">10/9 합의 내용 전부 반영 · 서명 가능한 완성본 · 2026.10.21</div>\n  <div class="goal">\n    <div><b>민트 6</b><span>수익 배분 (루크 4)</span></div>\n    <div><b>2,250만</b><span>3개월 비용 총 한도</span></div>\n    <div><b>7가지</b><span>제가 기준을 정한 항목</span></div>\n    <div><b>2칸</b><span>남은 빈칸 — 민트님 인적사항·계좌</span></div>\n  </div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">먼저 읽어 주십시오</h3>\n  <p style="margin:0 0 8px">저는 변호사가 아닙니다. 이 계약서는 <b>10월 9일 녹음에서 합의된 내용</b>과, 계약서에 반드시 들어가야 하는데 아직 안 정해진 항목에 대해 <b>제가 기준을 정해 채운 것</b>입니다. 서명 전에 변호사 또는 법무사 검토를 받으십시오.</p>\n  <p style="margin:0">제가 정한 7가지는 바로 아래에 모아 뒀습니다. <b>마음에 안 드는 칸은 말씀만 하시면 바꿉니다.</b></p>\n</div>\n\n<h2>제가 기준을 정한 일곱 가지</h2>\n\n<div class="card accent">\n  <h3 style="margin:0 0 6px">① 배분 기준은 B안 — "수익"에서 비용을 먼저 뺍니다 <span class="tag">제6조</span></h3>\n  <p style="margin:0 0 8px"><b>배분 기준액 = 매출 − PG 수수료 − 광고비 − 외주비</b></p>\n  <p style="margin:0">근거 둘입니다. 하나, 10/9 녹음의 단어가 <b>"수익"</b>이지 "매출"이 아닙니다. 한국어에서 수익은 통상 비용을 뺀 뒤를 가리킵니다. 둘, 광고비와 외주비를 갑이 <b>전액</b> 부담하므로 그걸 빼지 않고 나누면 갑만 비용을 지고 분배는 6을 내주는 구조가 됩니다.</p>\n  <div class="warn">민트님은 A안(매출 기준)으로 이해하고 계실 수 있습니다. 그래서 계약서 맨 뒤에 <b>숫자 예시</b>를 붙였습니다. 서명 전에 이 예시를 같이 읽으시면 오해가 남지 않습니다.</div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 6px">② 외주(PD) 월 한도 150만원 → 3개월 총액 2,250만원 <span class="tag">제8조</span></h3>\n  <p style="margin:0">고정 용역비 900만 + 광고비 900만 + 외주비 450만 = <b>2,250만원</b>. 민트님이 [56:35]에서 "3개월 기준으로 천만 원"이라고 하신 것과는 차이가 있는데, 고정급만 900만이라 1,000만 안에는 광고비가 들어갈 자리가 없습니다. <b>한도(상한)로 적었으니 덜 쓰면 그만큼 안 나갑니다.</b></p>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 6px">③ 광고는 계약 개시 후 14일 이내 집행 — 늦어도 11월 4일 <span class="tag">제8조</span></h3>\n  <p style="margin:0">날짜를 비워 두면 3,000명의 기한도 같이 사라집니다. 기한을 박아 두고, 집행이 늦어지면 성과 평가 시점만 그만큼 밀리게 했습니다.</p>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 6px">④ 1월 강의 객단가 180만원 <span class="tag">제9조</span></h3>\n  <p style="margin:0">[58:33]에서 나온 값 그대로 넣었습니다. 서면 합의로 바꿀 수 있게 했습니다.</p>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 6px">⑤ 월 300만원은 세전 · 사업소득 3.3% 원천징수 <span class="tag">제5조</span></h3>\n  <p style="margin:0">용역계약의 표준 처리입니다. 민트님이 사업자등록을 갖고 계시면 세금계산서 발행 + 부가세 별도로 전환할 수 있게 단서를 달았습니다.</p>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 6px">⑥ 수익 정산일은 익월 22일 <span class="tag">제6조</span></h3>\n  <p style="margin:0">고정 용역비 지급일과 같은 날로 맞췄습니다. 송금이 한 번에 끝납니다.</p>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 6px">⑦ 고객 비유인 6개월 — 경업금지는 안 넣었습니다 <span class="tag">제12조</span></h3>\n  <p style="margin:0">겸업을 자유롭게 하시겠다고 [80:05]에서 말씀하셨으니 넓은 경업금지는 앞뒤가 안 맞습니다. 대신 <b>갑의 수강생·고객을 대상으로 한 동종 교육 상품 판매만</b> 종료 후 6개월 제한했습니다. 좁고 집행 가능한 선입니다.</p>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">계약서에서 뺀 것 — 추후 정하면 되는 것들</h3>\n  <ul class="list">\n    <li><div class="t">과거 카페 모집 단가(CAC)</div><div class="m">운영 판단에 필요한 숫자지 계약 조항이 아닙니다. 따로 여쭤보십시오</div></li>\n    <li><div class="t">커머스 카테고리 세부 품목</div></li>\n    <li><div class="t">오프라인 매장·역직구 확장</div></li>\n    <li><div class="t">PD 채용 주체와 R&amp;R</div></li>\n    <li><div class="t">4개월차 이후의 조건</div></li>\n  </ul>\n  <div class="note">이 다섯은 제16조(별도 합의 사항)에 "나중에 서면으로 정한다"고 넣어 뒀습니다. 지금 비워 둬도 계약은 성립합니다.</div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">서명 전에 한 번 더 — 근로자성</h3>\n  <p style="margin:0 0 8px">녹음에 있던 <b>주 4일 출근</b>을 말씀대로 제3조에 넣었습니다. 다만 주 4일 출근 + 사무실 고정 좌석 + 월 300만 고정급은 <b>근로자성 징표 셋</b>이 모인 모양입니다. 근로자로 판단되면 4대보험 소급·퇴직금·해고 제한이 따라붙어, 3개월 뒤 "성과 미달이니 종료"가 자유롭지 않게 될 수 있습니다.</p>\n  <div class="emph">변호사 검토 때 <b>이것 하나만은 꼭</b> 물어보십시오. 필요하면 출근 조항을 빼거나, 3개월 기간제 근로계약 + 수익 배분 별도 약정으로 나누는 방법이 있습니다.</div>\n</div>\n\n<h2 id="contract">계약서 본문</h2>\n\n<div class="card">\n<h3 style="margin:0 0 10px;text-align:center">공동사업 및 용역 계약서</h3>\n\n<p style="margin:0 0 12px">힐링디어스 주식회사(이하 "갑")와 박종혁(이하 "을")은 온라인 교육·커머스 사업의 공동 추진에 관하여 다음과 같이 계약을 체결한다.</p>\n\n<div class="kv">\n  <dt>갑</dt><dd>힐링디어스 주식회사 · 대표이사 유믿음<br>경기도 구리시 갈매순환로 154 A408호</dd>\n  <dt>을</dt><dd>박종혁 (사내 활동명 <b>민트</b>)<br>주소 [ ______ ] · 생년월일 [ ______ ] · 연락처 [ ______ ]</dd>\n</div>\n\n<h3>제1조 (목적)</h3>\n<p style="margin:0 0 10px">본 계약은 갑이 보유한 리셀 교육 노하우·물류 인프라·수강생 기반과, 을이 보유한 강의 기획·미디어 운영·커뮤니티 구축 역량을 결합하여 온라인 교육 및 커머스 사업을 공동으로 추진하고, 그 역할과 비용 부담 및 수익 배분을 정함을 목적으로 한다.</p>\n\n<h3>제2조 (계약 기간)</h3>\n<p style="margin:0 0 6px">① 본 계약의 기간은 <b>2026년 10월 21일부터 2027년 1월 20일까지 3개월</b>로 한다.</p>\n<p style="margin:0 0 6px">② 제10조의 성과 지표를 산정하는 기산일은 제8조 제1항의 광고 최초 집행일로 한다. 광고 집행이 계약 개시일보다 늦어지는 경우 성과 평가 시점은 그 지연 일수만큼 순연하되, 고정 용역비의 지급 기간은 제1항에 따른다.</p>\n<p style="margin:0 0 10px">③ 기간 만료 14일 전까지 일방이 서면으로 종료 의사를 통지하지 않으면 동일 조건으로 3개월 자동 연장된다.</p>\n\n<h3>제3조 (을의 업무)</h3>\n<p style="margin:0 0 6px">① 을은 <b>강의 런칭 프로젝트 담당</b>으로서 다음 업무를 수행한다.</p>\n<ul class="list">\n  <li><div class="t">1. 강의 기획 및 커리큘럼 설계</div></li>\n  <li><div class="t">2. 온드미디어(유튜브 등 자체 채널) 기획·운영</div></li>\n  <li><div class="t">3. 네이버 카페 등 커뮤니티 구축 및 활성화</div></li>\n  <li><div class="t">4. 화장품·건강기능식품 등 합의된 커머스 카테고리의 운영</div></li>\n  <li><div class="t">5. 광고 운영 및 유입 퍼널 설계</div></li>\n</ul>\n<p style="margin:10px 0 6px">② 을은 <b>주 4일</b> 갑이 제공하는 업무 공간에서 근무하는 것을 원칙으로 하되, 업무 수행의 구체적 방법과 시간은 을이 자율적으로 정한다.</p>\n<p style="margin:0 0 10px">③ 을은 주 1회 진행 상황을 갑에게 공유한다.</p>\n\n<h3>제4조 (갑의 업무 및 지원)</h3>\n<p style="margin:0 0 6px">갑은 다음을 제공한다.</p>\n<ul class="list">\n  <li><div class="t">1. 리셀·소싱 운영 노하우 및 교육 콘텐츠</div></li>\n  <li><div class="t">2. 물류(3PL) 시스템 — 일 2,000~5,000건 처리 역량</div></li>\n  <li><div class="t">3. 기존 수강생 기반 및 채널 자원</div></li>\n  <li><div class="t">4. 제8조에 따른 광고비 및 외주 제작비</div></li>\n  <li><div class="t">5. 업무 공간 및 집기</div></li>\n</ul>\n\n<h3>제5조 (고정 용역비)</h3>\n<p style="margin:10px 0 6px">① 갑은 을에게 계약 기간 3개월간 <b>매월 금 3,000,000원(세전)</b>을 다음 각 호의 날에 지급한다. 지급일이 토요일·일요일 또는 공휴일인 경우 <b>직전 영업일</b>에 지급한다.</p>\n<div class="wrapx">\n<table>\n  <thead><tr><th style="white-space:nowrap">회차</th><th style="white-space:nowrap">기준일</th><th style="white-space:nowrap">실제 지급일</th><th>비고</th></tr></thead>\n  <tbody>\n    <tr><td>1회</td><td>2026-11-22</td><td><b>2026-11-20 (금)</b></td><td>기준일이 일요일이라 직전 영업일</td></tr>\n    <tr><td>2회</td><td>2026-12-22</td><td><b>2026-12-22 (화)</b></td><td>그대로</td></tr>\n    <tr><td>3회</td><td>2027-01-22</td><td><b>2027-01-22 (금)</b></td><td>그대로</td></tr>\n  </tbody>\n</table>\n</div>\n<p style="margin:10px 0 6px">② 제1항의 금액은 세전 금액으로서, 갑은 관계 법령에 따른 <b>사업소득 원천징수세액(3.3%)</b>을 공제한 후 지급한다. 다만 을이 사업자등록을 갖추고 세금계산서를 발행하는 경우, 양 당사자는 서면 합의로 부가가치세 별도 지급 방식으로 전환할 수 있다.</p>\n<p style="margin:0 0 6px">③ 제1항의 고정 용역비는 <b>갑의 선투자</b>로서, 계약 기간 3개월 동안은 제6조의 수익 배분액에서 차감하지 아니한다.</p>\n<p style="margin:0 0 10px">④ 계약 개시일로부터 4개월째 되는 달부터는, 지급되는 고정 용역비를 해당 월 을의 수익 배분액에서 차감한다.</p>\n<p style="margin:0 0 10px">⑤ 지급 계좌 — [ ______ ] 은행 / 계좌번호 [ ______ ] / 예금주 [ ______ ]</p>\n\n<h3>제6조 (수익 배분)</h3>\n<p style="margin:10px 0 6px">① 제7조에 정한 대상 매출에서 발생한 수익은 <b>을 6 : 갑 4</b>의 비율로 배분한다.</p>\n<p style="margin:0 0 6px">② 제1항의 "수익"이라 함은 다음 산식에 따라 산정한 금액(이하 "배분 기준액")을 말한다.</p>\n<div class="emph" style="text-align:center"><b>배분 기준액 = 대상 매출 − PG 수수료 − 광고비 − 외주 제작비</b></div>\n<p style="margin:10px 0 6px">③ 배분 기준액이 음수인 달에는 배분을 실시하지 아니하며, 그 음수액은 다음 달 이후의 배분 기준액에서 순차적으로 공제한다.</p>\n<p style="margin:0 0 6px">④ 매출은 <b>결제 완료일</b>을 기준으로 인식하고, 환불·취소분은 그 환불이 발생한 달의 대상 매출에서 차감한다.</p>\n<p style="margin:0 0 6px">⑤ 정산은 매월 말일을 기준으로 산정하여 <b>익월 22일</b>(토요일·일요일·공휴일인 경우 직전 영업일)에 지급한다.</p>\n<p style="margin:0 0 10px">⑥ 갑은 정산 시 매출·수수료·광고비·외주비의 명세를 을에게 서면 또는 전자적 방법으로 제공한다.</p>\n\n<h3>제7조 (배분 대상 매출의 범위)</h3>\n<p style="margin:10px 0 6px">① 제6조의 배분 대상이 되는 매출은 <b>본 계약에 따라 신규로 기획·런칭한 교육 상품 및 커머스 상품의 매출</b>에 한한다.</p>\n<p style="margin:0 0 6px">② 다음 각 호의 매출은 배분 대상에서 <b>제외</b>한다.</p>\n<ul class="list">\n  <li><div class="t">1. 갑의 기존 3PL(물류 대행) 매출</div></li>\n  <li><div class="t">2. 갑의 기존 리셀 및 자체 커머스 매출</div></li>\n  <li><div class="t">3. 갑의 프로그램·소프트웨어 판매 및 구독 매출</div></li>\n  <li><div class="t">4. 본 계약 체결 이전에 모집이 개시된 강의의 매출</div></li>\n  <li><div class="t">5. 기타 양 당사자가 서면으로 제외하기로 합의한 매출</div></li>\n</ul>\n\n<h3>제8조 (비용 부담 및 한도)</h3>\n<p style="margin:10px 0 6px">① 갑은 광고비로 <b>월 금 3,000,000원</b>을 부담한다. 광고의 최초 집행은 <b>계약 개시일로부터 14일 이내</b>에 개시하며, 갑은 그 집행일을 을에게 서면으로 통지한다.</p>\n<p style="margin:0 0 6px">② 영상 제작 등 외주 비용은 <b>월 금 1,500,000원을 한도로</b> 갑이 부담한다.</p>\n<p style="margin:0 0 6px">③ 계약 기간 3개월간 갑이 부담하는 비용의 <b>총 한도는 금 22,500,000원</b>으로 한다(고정 용역비 900만 + 광고비 900만 + 외주비 450만). 이를 초과하는 지출은 사전 서면 합의가 있는 경우에만 집행한다.</p>\n<p style="margin:0 0 10px">④ 을이 갑의 사전 동의 없이 집행한 비용은 갑이 부담하지 아니한다.</p>\n\n<h3>제9조 (강의 런칭)</h3>\n<p style="margin:10px 0 6px">① 본 협업의 1차 강의 런칭은 <b>2027년 1월 중</b>에 실시하며, <b>2027년 1월 16일은 런칭일에서 제외</b>한다.</p>\n<p style="margin:0 0 6px">② 구체적 런칭일은 늦어도 <b>2026년 12월 20일</b>까지 양 당사자가 서면으로 확정한다.</p>\n<p style="margin:0 0 10px">③ 1차 강의의 기준 객단가는 <b>금 1,800,000원</b>으로 하며, 서면 합의로 변경할 수 있다.</p>\n\n<h3>제10조 (성과 기준과 계약의 지속)</h3>\n<p style="margin:10px 0 6px">① 본 계약의 핵심 성과 지표는 <b>제2조 제2항의 기산일로부터 3개월 내 네이버 카페 신규 회원 3,000명 유치</b>로 한다.</p>\n<p style="margin:0 0 6px">② 중간 점검은 매월 말 1회 실시하며, 2개월차 종료 시점에 누적 <b>1,800명</b>에 미달하는 경우 양 당사자는 즉시 조건 재협의에 들어간다.</p>\n<p style="margin:0 0 10px">③ 제1항의 달성 여부에 따라 양 당사자는 계약의 지속·조건 변경·종료를 협의하여 결정한다.</p>\n\n<h3>제11조 (산출물 및 자산의 귀속)</h3>\n<p style="margin:10px 0 6px">① 본 계약 기간 중 생성된 다음 자산은 <b>갑에게 귀속</b>한다.</p>\n<ul class="list">\n  <li><div class="t">1. 네이버 카페 및 그 회원 데이터</div></li>\n  <li><div class="t">2. 유튜브 등 온드미디어 채널 및 그 콘텐츠</div></li>\n  <li><div class="t">3. 강의 커리큘럼·교안·영상 등 교육 콘텐츠</div></li>\n  <li><div class="t">4. 수강생 및 고객 정보 일체</div></li>\n  <li><div class="t">5. 광고 계정 및 그 운영 데이터</div></li>\n</ul>\n<p style="margin:10px 0 6px">② 각 자산의 계정 소유자·관리자 권한은 <b>계약 개시와 동시에 갑 명의로 설정</b>하고, 을에게는 업무 수행에 필요한 범위의 권한을 부여한다.</p>\n<p style="margin:0 0 6px">③ 을이 기여한 콘텐츠에 대하여 을은 <b>본인의 포트폴리오 용도로 사용할 권리</b>를 가진다.</p>\n<p style="margin:0 0 10px">④ 계약 종료 시 을은 보유 중인 계정 권한·자료 일체를 <b>7일 이내</b>에 갑에게 반환 또는 이관하고, 사본을 파기한다.</p>\n\n<h3>제12조 (겸업 및 고객 비유인)</h3>\n<p style="margin:10px 0 6px">① 갑은 을이 본 계약 외의 사업 또는 업무를 겸하는 것을 <b>제한하지 아니한다.</b></p>\n<p style="margin:0 0 6px">② 다만 을은 계약 기간 중 및 종료 후 <b>6개월</b>간, 갑의 수강생·고객을 대상으로 본 계약과 동종의 교육 상품을 자기 또는 제3자의 계산으로 판매하지 아니한다.</p>\n<p style="margin:0 0 10px">③ 을은 본 계약 체결 시점에 제3자와 체결한 근로계약·용역계약 중 본 계약 수행에 저촉되는 것이 없음을 보증한다.</p>\n\n<h3>제13조 (비밀유지 및 개인정보)</h3>\n<p style="margin:10px 0 6px">① 양 당사자는 본 계약 수행 중 알게 된 상대방의 영업비밀·고객정보·매출정보를 제3자에게 누설하지 아니하며, 이 의무는 계약 종료 후 3년간 존속한다.</p>\n<p style="margin:0 0 10px">② 수강생 및 고객의 개인정보는 「개인정보 보호법」에 따라 처리하며, 을은 위탁받은 범위를 넘어 이를 이용하거나 외부로 반출하지 아니한다.</p>\n\n<h3>제14조 (법규 준수)</h3>\n<p style="margin:10px 0 10px">화장품·건강기능식품 등을 취급하는 경우 양 당사자는 「화장품법」, 「건강기능식품에 관한 법률」, 「전자상거래 등에서의 소비자보호에 관한 법률」, 「표시·광고의 공정화에 관한 법률」 등 관계 법령상 신고·표시·광고 규제를 준수한다. 위반으로 인한 행정처분·손해는 그 원인을 제공한 당사자가 부담한다.</p>\n\n<h3>제15조 (계약의 해지)</h3>\n<p style="margin:10px 0 6px">① 일방이 본 계약상 의무를 중대하게 위반하고 상대방의 서면 최고 후 14일 내에 시정하지 아니하는 경우, 상대방은 계약을 해지할 수 있다.</p>\n<p style="margin:0 0 6px">② 양 당사자는 <b>30일 전 서면 통지</b>로써 계약을 해지할 수 있다.</p>\n<p style="margin:0 0 10px">③ 해지 시 기 발생한 수익의 배분과 제11조의 자산 이관 의무는 그대로 유효하다.</p>\n\n<h3>제16조 (별도 합의 사항)</h3>\n<p style="margin:10px 0 6px">다음 각 호는 본 계약 체결 이후 양 당사자가 <b>서면으로 별도 합의</b>하여 정한다. 합의가 이루어지기 전까지는 본 계약의 효력에 영향을 미치지 아니한다.</p>\n<ul class="list">\n  <li><div class="t">1. 커머스 카테고리의 세부 품목과 운영 방식</div></li>\n  <li><div class="t">2. 오프라인 매장 및 역직구 사업으로의 확장</div></li>\n  <li><div class="t">3. 영상 제작 인력(PD)의 채용 주체와 역할</div></li>\n  <li><div class="t">4. 계약 개시일로부터 4개월째 이후의 보수 및 배분 조건</div></li>\n  <li><div class="t">5. 기타 양 당사자가 필요하다고 인정하는 사항</div></li>\n</ul>\n\n<h3>제17조 (분쟁의 해결)</h3>\n<p style="margin:10px 0 10px">본 계약에 정하지 아니한 사항은 상호 협의하여 정하고, 협의가 이루어지지 않을 경우 <b>갑의 본점 소재지를 관할하는 법원</b>을 제1심 관할 법원으로 한다.</p>\n\n<p style="margin:16px 0 10px">본 계약의 성립을 증명하기 위하여 2부를 작성하여 각 1부씩 보관한다.</p>\n\n<div class="kv">\n  <dt>계약일</dt><dd>2026년 10월 [ __ ]일</dd>\n  <dt>갑</dt><dd>힐링디어스 주식회사 대표이사 유믿음 &nbsp;(인)</dd>\n  <dt>을</dt><dd>박종혁 &nbsp;(인)</dd>\n</div>\n</div>\n\n<h2>별지 — 수익 배분 계산 예시</h2>\n<div class="card">\n  <p style="margin:0 0 10px">제6조 제2항의 산식을 숫자로 옮긴 것입니다. <b>서명 전에 민트님과 같이 읽으십시오.</b> 6:4를 매출 기준으로 오해하면 2월에 분쟁이 납니다.</p>\n  <p style="margin:0 0 10px"><b>가정</b> — 3개월간 수강생 60명 · 객단가 180만원 · PG 4% · 광고비 900만 · 외주비 450만</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>항목</th><th style="white-space:nowrap">금액</th></tr></thead>\n    <tbody>\n      <tr><td>대상 매출 (60명 × 180만)</td><td style="white-space:nowrap">1억 800만</td></tr>\n      <tr><td>− PG 수수료 4%</td><td style="white-space:nowrap">−432만</td></tr>\n      <tr><td>− 광고비</td><td style="white-space:nowrap">−900만</td></tr>\n      <tr><td>− 외주 제작비</td><td style="white-space:nowrap">−450만</td></tr>\n      <tr><td><b>배분 기준액</b></td><td style="white-space:nowrap"><b>9,018만</b></td></tr>\n      <tr><td>을(민트) 6 —</td><td style="white-space:nowrap"><b>5,411만</b></td></tr>\n      <tr><td>갑(멘토루크) 4 —</td><td style="white-space:nowrap"><b>3,607만</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <p style="margin:12px 0 0">여기에 고정 용역비 900만원을 더하거나 빼면 3개월 최종 손익입니다.</p>\n  <div class="kv">\n    <dt>을(민트) 최종</dt><dd>5,411만 + 고정 용역비 900만 = <b>6,311만원</b></dd>\n    <dt>갑(멘토루크) 최종</dt><dd>3,607만 − 고정 용역비 900만 = <b>2,707만원</b></dd>\n  </div>\n  <div class="note">같은 매출을 A안(매출 기준)으로 나누면 을이 6,221만, 갑이 4,147만에서 비용 2,250만을 전부 떠안아 1,897만이 됩니다. 두 안의 차이가 갑 기준 <b>810만원</b>입니다.</div>\n</div>\n\n<h2>남은 빈칸 — 민트님께 받을 것</h2>\n<div class="card gold">\n  <ul class="list">\n    <li><div class="t">주소 · 생년월일 · 연락처</div><div class="m">계약서 당사자 표시</div></li>\n    <li><div class="t">지급 계좌 — 은행 / 계좌번호 / 예금주</div><div class="m">제5조 제5항</div></li>\n  </ul>\n  <div class="note">이 둘만 채우면 서명할 수 있습니다. <a href="../park-terms/">조건 확인 페이지</a>에서 민트님이 직접 입력해 보내실 수 있게 해 뒀습니다.</div>\n</div>\n\n<p class="src">근거 — 합의 조건은 플라우드 녹음 「박종혁 본부장님 10-09 회의」(119분) 요약 및 전사 인용([54:56] 외주비 부담 · [56:35] 3개월 비용 · [58:33] 객단가 180만·카페 3,000명 · [59:29] 월 1,000명 · [60:41] 광고 월 300만 · [76:49] 고정급 300만 · [80:05] 겸업 자유 · [82:44] 배분의 취지). 수익 배분 민트 6 : 루크 4는 2026-10-21 루크님 확정. 고정급의 선투자·4개월차 차감은 10/10 루크님 확인. 근무 시작일·지급일·런칭일 제외일은 2026-10-21 루크님 지정. 위 \'제가 기준을 정한 일곱 가지\'는 녹음에 없는 항목에 대한 제 판단이며 법률 자문이 아닙니다. 계산 예시는 <a href="../park/">박종혁 본부장 협업 — 평가</a>의 손익표와 같은 전제로 산출했습니다.</p>\n'


# ---------------------------------------------------------------- 박종혁 협업 조건 요약 (외부 발송용)
TERMS = '<div class="hero">\n  <h1>협업 조건 정리</h1>\n  <div class="sub">멘토루크 × 민트(박종혁 본부장) · 강의 런칭 프로젝트</div>\n  <div class="goal">\n    <div><b>10/21</b><span>근무 시작</span></div>\n    <div><b>3개월</b><span>1차 기간</span></div>\n    <div><b>3,000명</b><span>카페 신규 회원 — 성과 기준</span></div>\n    <div><b>민트 6</b><span>수익 배분 (멘토루크 4)</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <p style="margin:0 0 8px">민트님, 합류 축하드립니다. 10월 9일에 나눈 이야기를 조건 단위로 정리했습니다. <b>정해진 것</b>과 <b>아직 숫자가 안 정해진 것</b>을 나눠 적었습니다.</p>\n  <p style="margin:0">맨 아래 <b>입력란</b>에 인적사항과 계좌를 적어 주시고, 조건 중 다르게 보시는 부분이 있으면 같이 적어 주세요. 버튼을 누르면 메일로 보내거나 내용을 복사하실 수 있습니다.</p>\n</div>\n\n<h2>정해진 것</h2>\n<div class="card">\n  <div class="kv">\n    <dt>역할</dt><dd>민트 — <b>강의 런칭 프로젝트 담당</b></dd>\n    <dt>근무 시작</dt><dd><b>2026년 10월 21일 (수)</b></dd>\n    <dt>1차 기간</dt><dd>3개월 — 2027년 1월 20일까지</dd>\n    <dt>고정 용역비</dt><dd>월 300만원 × 3회</dd>\n    <dt>지급일</dt><dd><b>11/20(금)</b> · <b>12/22(화)</b> · <b>1/22(금)</b></dd>\n    <dt>지급일 규칙</dt><dd>기준일은 매월 22일, 주말·공휴일이면 직전 영업일<br><span class="note" style="display:inline-block;margin-top:4px">11월 22일은 일요일이라 11월 20일(금)에 드립니다</span></dd>\n    <dt>용역비 성격</dt><dd><b>선투자</b> — 3개월간은 수익 배분액에서 차감하지 않음. 4개월차부터 차감</dd>\n    <dt>광고비</dt><dd>월 300만원 — 멘토루크 부담</dd>\n    <dt>강의 런칭</dt><dd>2027년 1월 중 · <b>1월 16일은 제외</b></dd>\n    <dt>수익 배분</dt><dd><b>민트 6 : 멘토루크 4</b></dd>\n    <dt>배분 기준액</dt><dd>매출 − PG 수수료 − 광고비 − 외주 제작비<br><span class="note" style="display:inline-block;margin-top:4px">광고비·외주비를 멘토루크가 전액 부담하므로 이를 먼저 뺀 \'수익\'을 나눕니다</span></dd>\n    <dt>정산일</dt><dd>매월 말 산정 → 익월 22일 (용역비 지급일과 동일)</dd>\n    <dt>외주(PD) 한도</dt><dd>월 150만원</dd>\n    <dt>광고 집행</dt><dd>계약 개시 후 14일 이내 개시</dd>\n    <dt>1월 강의 객단가</dt><dd>180만원 기준</dd>\n    <dt>겸업</dt><dd><b>제한 없음</b></dd>\n    <dt>업무 방식</dt><dd>방법과 시간은 자율 · 주 1회 진행 공유</dd>\n  </div>\n</div>\n\n<h2>역할 분담</h2>\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>민</b><span>민트</span></div>\n    <div class="pgb">\n      <ul class="list">\n        <li><div class="t">강의 기획 및 커리큘럼 설계</div></li>\n        <li><div class="t">온드미디어(유튜브 등 자체 채널) 기획·운영</div></li>\n        <li><div class="t">네이버 카페 커뮤니티 구축·활성화</div></li>\n        <li><div class="t">화장품·건강기능식품 등 합의된 커머스 카테고리 운영</div></li>\n        <li><div class="t">광고 운영 및 유입 퍼널 설계</div></li>\n      </ul>\n    </div>\n  </div>\n</div>\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>루</b><span>멘토루크</span></div>\n    <div class="pgb">\n      <ul class="list">\n        <li><div class="t">리셀·소싱 운영 노하우 및 교육 콘텐츠</div></li>\n        <li><div class="t">물류(3PL) 시스템 — 일 2,000~5,000건 처리</div></li>\n        <li><div class="t">기존 수강생 기반 및 채널 자원</div></li>\n        <li><div class="t">광고비 및 외주 제작비 부담</div></li>\n        <li><div class="t">업무 공간</div></li>\n      </ul>\n    </div>\n  </div>\n</div>\n\n<h2>배분 대상이 되는 매출</h2>\n<div class="card">\n  <p style="margin:0 0 8px">본 협업으로 <b>새로 기획·런칭한 교육 상품과 커머스 상품</b>의 매출을 대상으로 합니다. 다음은 제외합니다.</p>\n  <ul class="list">\n    <li><div class="t">멘토루크의 기존 3PL(물류 대행) 매출</div></li>\n    <li><div class="t">멘토루크의 기존 리셀·자체 커머스 매출</div></li>\n    <li><div class="t">프로그램·소프트웨어 판매 및 구독 매출</div></li>\n    <li><div class="t">본 협업 전에 모집이 시작된 강의의 매출</div></li>\n  </ul>\n  <div class="note">기존에 돌아가던 사업과 새로 만드는 사업을 섞지 않으려는 구분입니다.</div>\n</div>\n\n<h2>성과 기준</h2>\n<div class="card">\n  <div class="kv">\n    <dt>핵심 지표</dt><dd>3개월 내 네이버 카페 신규 회원 <b>3,000명</b></dd>\n    <dt>기산일</dt><dd>광고 최초 집행일 (근무 시작일과 다를 경우 그만큼 순연)</dd>\n    <dt>중간 점검</dt><dd>매월 말 1회 · 2개월차에 누적 수치 확인</dd>\n    <dt>3개월 후</dt><dd>달성 여부를 보고 지속 · 조건 변경 · 종료를 협의</dd>\n  </div>\n</div>\n\n<h2>계정과 자산</h2>\n<div class="card">\n  <p style="margin:0 0 8px">카페 · 유튜브 채널 · 광고 계정 · 교육 콘텐츠 · 고객 정보는 <b>법인(힐링디어스) 명의</b>로 두고, 민트님께는 업무에 필요한 관리자 권한을 드립니다.</p>\n  <p style="margin:0">민트님이 만드신 콘텐츠는 <b>본인 포트폴리오로 자유롭게 사용</b>하실 수 있습니다.</p>\n  <div class="note">광고비와 운영비를 법인이 부담하기 때문에 자산을 법인에 두는 구조입니다. 계정은 처음 만들 때부터 이렇게 세팅하는 게 나중에 번거롭지 않습니다.</div>\n</div>\n\n<h2>수익 배분 계산 예시</h2>\n<div class="card">\n  <p style="margin:0 0 10px">6:4가 어디에 적용되는지 숫자로 보여 드립니다. <b>가정</b> — 3개월간 수강생 60명 · 객단가 180만원</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>항목</th><th style="white-space:nowrap">금액</th></tr></thead>\n    <tbody>\n      <tr><td>매출 (60명 × 180만)</td><td style="white-space:nowrap">1억 800만</td></tr>\n      <tr><td>− PG 수수료 4%</td><td style="white-space:nowrap">−432만</td></tr>\n      <tr><td>− 광고비</td><td style="white-space:nowrap">−900만</td></tr>\n      <tr><td>− 외주 제작비</td><td style="white-space:nowrap">−450만</td></tr>\n      <tr><td><b>배분 기준액</b></td><td style="white-space:nowrap"><b>9,018만</b></td></tr>\n      <tr><td>민트 6 —</td><td style="white-space:nowrap"><b>5,411만</b></td></tr>\n      <tr><td>멘토루크 4 —</td><td style="white-space:nowrap"><b>3,607만</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="kv">\n    <dt>민트님 최종</dt><dd>5,411만 + 고정 용역비 900만 = <b>6,311만원</b></dd>\n  </div>\n</div>\n\n<h2>추후 별도로 정할 것</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">커머스 카테고리의 세부 품목과 운영 방식</div></li>\n    <li><div class="t">오프라인 매장 및 역직구 확장</div></li>\n    <li><div class="t">영상 제작 인력(PD) 채용 주체와 역할</div></li>\n    <li><div class="t">4개월차 이후의 보수·배분 조건</div></li>\n  </ul>\n  <div class="note">지금 정하지 않아도 계약은 성립합니다. 필요할 때 서면으로 더하면 됩니다.</div>\n</div>\n\n<h2 id="form">입력란</h2>\n<div class="card gold">\n  <p style="margin:0">인적사항과 계좌를 적어 주시고, 위 조건 중 다르게 보시는 부분이 있으면 맨 아래에 적어 주세요. <b>입력 중인 내용은 이 브라우저에 자동 저장</b>되니 중간에 닫으셔도 괜찮습니다.</p>\n</div>\n\n<form id="f" class="card" onsubmit="return false">\n\n<h3>인적사항</h3>\n<input class="inp" type="text" name="addr" placeholder="주소">\n<input class="inp" type="text" name="birth" placeholder="생년월일 (예: 1985-03-12)">\n<input class="inp" type="text" name="tel" placeholder="연락처">\n\n<h3>지급 계좌</h3>\n<input class="inp" type="text" name="bank" placeholder="은행 / 계좌번호 / 예금주">\n\n<h3>확인해 주실 것</h3>\n<label class="opt"><input type="checkbox" name="c1"> 근무 시작일 <b>2026-10-21</b>이 맞습니다</label>\n<label class="opt"><input type="checkbox" name="c2"> 지급일 <b>11/20 · 12/22 · 1/22</b>가 맞습니다</label>\n<label class="opt"><input type="checkbox" name="c3"> 수익 배분 <b>민트 6 : 멘토루크 4</b>가 맞습니다</label>\n<label class="opt"><input type="checkbox" name="c4"> 배분 기준액이 <b>매출에서 PG·광고비·외주비를 뺀 금액</b>인 점에 동의합니다</label>\n<label class="opt"><input type="checkbox" name="c5"> 고정 용역비가 <b>3개월간 선투자, 4개월차부터 차감</b>인 점에 동의합니다</label>\n<label class="opt"><input type="checkbox" name="c6"> <b>배분 제외 범위</b>(기존 3PL·리셀·프로그램 매출)에 동의합니다</label>\n<label class="opt"><input type="checkbox" name="c7"> <b>계정·자산을 법인 명의</b>로 두는 것에 동의합니다</label>\n<label class="opt"><input type="checkbox" name="c8"> <b>겸업 제한 없음</b>을 확인했습니다</label>\n\n<h3>참고로 여쭙습니다 <small>계약 조건은 아닙니다</small></h3>\n<p class="hint">이전에 카페 월 4,000명 모으셨을 때의 광고 단가를 알려주시면, 월 300만원으로 월 1,000명이 현실적인 선인지 같이 계산해 보려 합니다</p>\n<input class="inp" type="text" name="cac" placeholder="예: 월 광고비 1,000만원 / 가입 1명당 2,500원">\n\n<h3>강의 런칭 희망일 <small>2027년 1월 중 · 16일 제외</small></h3>\n<input class="inp" type="date" name="launch">\n\n<h3>그 밖에 하실 말씀</h3>\n<p class="hint">조건 중 다르게 보시는 부분, 빠진 부분, 그 밖의 의견</p>\n<textarea class="inp" name="memo" rows="5" placeholder="자유롭게 적어 주세요"></textarea>\n\n<div class="btns">\n  <button type="button" class="btn primary" id="mailBtn">메일로 보내기</button>\n  <button type="button" class="btn" id="copyBtn">내용 복사하기</button>\n</div>\n<p class="hint" id="status" style="margin-top:8px"></p>\n<p class="hint">\'메일로 보내기\'를 누르면 기본 메일 앱이 열리고 내용이 채워집니다. 마지막에 <b>보내기</b>를 눌러 주세요. 메일 앱이 안 열리면 \'내용 복사하기\'로 복사해서 카톡으로 보내 주셔도 됩니다.</p>\n</form>\n\n<style>\n#f h3{margin:18px 0 6px;font-size:16px}\n#f h3:first-of-type{margin-top:0}\n#f h3 small{font-weight:400;color:var(--muted);font-size:13px}\n.opt{display:block;padding:10px 12px;margin:6px 0;border:1px solid var(--line);border-radius:10px;cursor:pointer;line-height:1.5}\n.opt:hover{border-color:var(--accent)}\n.opt input{margin-right:8px}\n.inp{display:block;width:100%;box-sizing:border-box;padding:11px 12px;margin:6px 0;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);font:inherit;font-size:15px}\n.inp:focus{outline:2px solid var(--accent);outline-offset:-1px}\ntextarea.inp{resize:vertical}\n.hint{font-size:13px;color:var(--muted);margin:2px 0 4px}\n.btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:22px}\n.btn{flex:1;min-width:140px;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:inherit;font-size:15px;font-weight:700;cursor:pointer}\n.btn:hover{border-color:var(--accent)}\n.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}\n</style>\n\n<script>\n(function(){\n  var f=document.getElementById(\'f\'), K=\'park-terms-v1\';\n  var S=document.getElementById(\'status\');\n  function fields(){return f.querySelectorAll(\'input,textarea\');}\n  try{\n    var saved=JSON.parse(localStorage.getItem(K)||\'{}\');\n    fields().forEach(function(el){\n      if(el.type===\'checkbox\'){ if(saved[el.name]) el.checked=true; }\n      else if(el.type===\'radio\'){ if(saved[el.name]===el.value) el.checked=true; }\n      else if(saved[el.name]!=null) el.value=saved[el.name];\n    });\n  }catch(e){}\n  function save(){\n    try{\n      var o={};\n      fields().forEach(function(el){\n        if(el.type===\'checkbox\'){ if(el.checked) o[el.name]=1; }\n        else if(el.type===\'radio\'){ if(el.checked) o[el.name]=el.value; }\n        else if(el.value) o[el.name]=el.value;\n      });\n      localStorage.setItem(K,JSON.stringify(o));\n    }catch(e){}\n  }\n  f.addEventListener(\'input\',save);\n  f.addEventListener(\'change\',save);\n\n  function v(n){var el=f.elements[n];\n    if(!el) return \'\';\n    if(el.length && el[0] && el[0].type===\'radio\'){\n      for(var i=0;i<el.length;i++) if(el[i].checked) return el[i].value;\n      return \'\';\n    }\n    if(el.type===\'checkbox\') return el.checked?\'예 (확인함)\':\'— (아직 확인 안 하심)\';\n    return el.value||\'\';\n  }\n  function line(label,val){ return label+\': \'+(val?val:\'(미입력)\'); }\n  function build(){\n    var L=[];\n    L.push(\'멘토루크 × 민트 — 계약 조건 확인 회신\');\n    L.push(\'작성일: \'+new Date().toLocaleString(\'ko-KR\'));\n    L.push(\'\');\n    L.push(\'[인적사항]\');\n    L.push(line(\'주소\',v(\'addr\')));\n    L.push(line(\'생년월일\',v(\'birth\')));\n    L.push(line(\'연락처\',v(\'tel\')));\n    L.push(line(\'지급 계좌\',v(\'bank\')));\n    L.push(\'\');\n    L.push(\'[확인 항목]\');\n    L.push(line(\'근무 시작일 2026-10-21\',v(\'c1\')));\n    L.push(line(\'지급일 11/20 · 12/22 · 1/22\',v(\'c2\')));\n    L.push(line(\'수익 배분 민트 6 : 멘토루크 4\',v(\'c3\')));\n    L.push(line(\'배분 기준액 = 매출 − PG − 광고비 − 외주비\',v(\'c4\')));\n    L.push(line(\'선투자 후 4개월차 차감\',v(\'c5\')));\n    L.push(line(\'배분 제외 범위\',v(\'c6\')));\n    L.push(line(\'계정·자산 법인 명의\',v(\'c7\')));\n    L.push(line(\'겸업 제한 없음\',v(\'c8\')));\n    L.push(\'\');\n    L.push(line(\'[참고] 과거 카페 모집 단가\',v(\'cac\')));\n    L.push(line(\'[참고] 강의 런칭 희망일\',v(\'launch\')));\n    L.push(\'\');\n    L.push(\'[다르게 보시는 부분 / 그 밖의 의견]\');\n    L.push(v(\'memo\')||\'(없음)\');\n    return L.join(\'\\n\');\n  }\n  var to=[\'fund.mid16\',\'gmail.com\'].join(\'@\');\n  document.getElementById(\'mailBtn\').addEventListener(\'click\',function(){\n    var sub=\'[계약 조건 확인] 민트 — 멘토루크\';\n    location.href=\'mailto:\'+to+\'?subject=\'+encodeURIComponent(sub)+\'&body=\'+encodeURIComponent(build());\n    S.textContent=\'메일 앱을 여는 중입니다. 마지막에 보내기를 눌러 주세요.\';\n  });\n  document.getElementById(\'copyBtn\').addEventListener(\'click\',function(){\n    var t=build();\n    function done(){ S.textContent=\'복사했습니다. 카톡 등에 붙여넣어 주세요.\'; }\n    if(navigator.clipboard && navigator.clipboard.writeText){\n      navigator.clipboard.writeText(t).then(done,function(){fallback(t);});\n    } else fallback(t);\n    function fallback(txt){\n      var ta=document.createElement(\'textarea\');\n      ta.value=txt; ta.style.position=\'fixed\'; ta.style.opacity=\'0\';\n      document.body.appendChild(ta); ta.select();\n      try{document.execCommand(\'copy\'); done();}\n      catch(e){S.textContent=\'복사가 안 됩니다. 내용을 길게 눌러 직접 복사해 주세요.\';}\n      document.body.removeChild(ta);\n    }\n  });\n})();\n</script>\n\n<h2>다음 절차</h2>\n<div class="card accent">\n  <ul class="list"><li><div class="t">1. 위 입력란을 채워 보내 주시기</div></li><li><div class="t">2. 받은 내용으로 계약서 최종본 작성</div></li><li><div class="t">3. 양측 검토 후 서명</div></li></ul>\n</div>\n\n<p class="src">이 문서는 2026년 10월 9일 회의 내용을 바탕으로 정리한 <b>협의용 초안</b>이며, 그 자체로 법적 효력을 갖지 않습니다. 최종 조건은 서명된 계약서에 따릅니다. 입력하신 내용은 이 브라우저에만 저장되며, 버튼을 누르기 전에는 어디로도 전송되지 않습니다.</p>\n'


# ---------------------------------------------------------------- 11~2월 현금 흐름
CASH = '<div class="hero">\n  <h1>11월 ~ 2월 — 들어올 돈과 나갈 돈</h1>\n  <div class="sub">배분 구조 전부 확정 · 메이븐 5기 12/20 · 민트 라이브 1/20</div>\n  <div class="goal">\n    <div><b>1.2억</b><span>메이븐 격달 2,000만의 연 환산</span></div>\n    <div><b>24%</b><span>민트 건 루크님 지분</span></div>\n    <div><b>4,650만</b><span>11~1월 민트 건 선지출</span></div>\n    <div><b>2/22</b><span>민트 건 회수일</span></div>\n  </div>\n</div>\n\n<h2>배분 구조 — 네 건 전부 확정</h2>\n<div class="card accent">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>건</th><th>구조</th><th style="white-space:nowrap">루크 지분</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">메이븐</td><td>매출 − 광고비 → 인베이더 5:5 → 메이븐 6 : 루크 4</td><td style="white-space:nowrap">20%</td></tr>\n      <tr><td style="white-space:nowrap">가을님</td><td>전체 매출 8% + 가을님 정산액의 40% <small>(가을 6 : 루크 4)</small></td><td style="white-space:nowrap">8% + α</td></tr>\n      <tr><td style="white-space:nowrap">민트</td><td>매출 − 광고비 → 민트 6 : 우리 4 → 루크 6 : 메이븐 4</td><td style="white-space:nowrap"><b>24%</b></td></tr>\n      <tr><td style="white-space:nowrap">6기</td><td>자체 강의</td><td style="white-space:nowrap">—</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">민트 건에서 민트 60% · 루크 24% · 메이븐 16%입니다. 메이븐님이 두 건(메이븐 기수 + 민트 건)에 걸쳐 있습니다.</div>\n</div>\n\n<h2>메이븐 — 격달 2,000만이 깔립니다</h2>\n<div class="card">\n  <div class="kv">\n    <dt>3기</dt><dd>11월 정산 <b>약 2,000만</b></dd>\n    <dt>4기</dt><dd>12월 정산 <b>2,905만</b> — 65명 × 285만 = 매출 1억 8,525만</dd>\n    <dt>5기</dt><dd>강의 <b>2026-12-20</b>쯤</dd>\n    <dt>앞으로</dt><dd>기수를 1~2달에 한 번 열고, 루크님께 <b>격달 2,000만</b> 정산</dd>\n  </div>\n  <div class="emph">격달 2,000만이면 <b>연 6회 × 2,000만 = 1.2억</b>, 월평균 1,000만입니다. 다른 어느 엔진보다 먼저 깔리는 바닥 수입입니다 — 민트 건이 터지든 안 터지든 이건 돌아갑니다.</div>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">5기 정산이 1월인지 2월인지로 그림이 갈립니다</h3>\n  <p style="margin:0 0 8px">3기(11월)·4기(12월)는 연달아 들어오는데 앞으로는 격달이라고 하셨으니, 5기 강의가 12/20이면 정산은 1월 또는 2월입니다.</p>\n  <div class="kv">\n    <dt>A안 — 1월 정산</dt><dd>11~1월 수입 8,152~10,807만 → 순현금 <b>+3,452~+6,207만</b></dd>\n    <dt>B안 — 2월 정산</dt><dd>11~1월 수입 6,152~8,807만 → 순현금 <b>+1,452~+4,207만</b></dd>\n  </div>\n  <div class="note">1월은 지금 가을님 하나뿐이라 가장 얇은 달입니다. 5기 정산이 1월로 오면 1월이 편해집니다 — <b>메이브님께 확인하십시오</b>.</div>\n</div>\n\n<h2>월별 수입 — 루크님 몫</h2>\n<figure class="fig">\n<svg viewBox="0 0 400 128" role="img" aria-label="월별 루크 수입은 11월 2000만, 12월 3655만, 1월 1825만, 2월 7760만">\n  <text x="2" y="29" font-size="12" font-weight="700" fill="var(--ink)">11월</text>\n  <rect x="60" y="14" width="59" height="20" rx="3" fill="var(--f2)"/>\n  <text x="398" y="29" font-size="11" fill="var(--muted)" text-anchor="end">2,000만</text>\n\n  <text x="2" y="57" font-size="12" font-weight="700" fill="var(--ink)">12월</text>\n  <rect x="60" y="42" width="108" height="20" rx="3" fill="var(--f2)"/>\n  <text x="398" y="57" font-size="11" fill="var(--muted)" text-anchor="end">3,655만</text>\n\n  <text x="2" y="85" font-size="12" font-weight="700" fill="var(--ink)">1월</text>\n  <rect x="60" y="70" width="54" height="20" rx="3" fill="var(--f2)"/>\n  <text x="398" y="85" font-size="11" fill="var(--muted)" text-anchor="end">1,825만</text>\n\n  <text x="2" y="113" font-size="12" font-weight="700" fill="var(--ink)">2월</text>\n  <rect x="60" y="98" width="230" height="20" rx="3" fill="var(--f4)"/>\n  <text x="398" y="113" font-size="11" fill="var(--muted)" text-anchor="end">7,760만</text>\n</svg>\n<figcaption>B안(5기 2월 정산) · 6기 750만 · 가을님 1,825만 · 민트 150명 기준 중간값입니다. 11~1월에 민트 건으로 4,650만이 나갑니다.</figcaption>\n</figure>\n\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="white-space:nowrap">월</th><th>항목</th><th style="white-space:nowrap">금액</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">11월</td><td>메이븐 3기</td><td style="white-space:nowrap">약 2,000만</td></tr>\n      <tr><td style="white-space:nowrap">12월</td><td>메이븐 4기</td><td style="white-space:nowrap">2,905만</td></tr>\n      <tr><td style="white-space:nowrap">12월</td><td>6기 강의 <small>10/25 결과</small></td><td style="white-space:nowrap">500~1,000만</td></tr>\n      <tr><td style="white-space:nowrap">1월</td><td>가을님 초월스토리</td><td style="white-space:nowrap">747~2,902만</td></tr>\n      <tr><td style="white-space:nowrap">1 or 2월</td><td>메이븐 5기</td><td style="white-space:nowrap">2,000만</td></tr>\n      <tr><td style="white-space:nowrap">2월</td><td>민트 라이브 <small>토스 정산</small></td><td style="white-space:nowrap">1,440~10,080만</td></tr>\n    </tbody>\n  </table>\n  </div>\n</div>\n\n<h2>민트 1월 라이브 — 2월 정산</h2>\n<div class="card">\n  <p style="margin:0 0 10px">객단가 180만 · 광고비 3,000만 차감 · 민트 6 : 우리 4 · 그 4에서 루크 6 : 메이븐 4</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="white-space:nowrap">인원</th><th style="white-space:nowrap">매출</th><th style="white-space:nowrap">광고 차감 후</th><th style="white-space:nowrap">민트 60%</th><th style="white-space:nowrap">루크 24%</th><th style="white-space:nowrap">메이븐 16%</th></tr></thead>\n    <tbody>\n      <tr><td>50명</td><td style="white-space:nowrap">9,000만</td><td style="white-space:nowrap">6,000만</td><td style="white-space:nowrap">3,600만</td><td style="white-space:nowrap"><b>1,440만</b></td><td style="white-space:nowrap">960만</td></tr>\n      <tr><td>100명</td><td style="white-space:nowrap">1.8억</td><td style="white-space:nowrap">1.5억</td><td style="white-space:nowrap">9,000만</td><td style="white-space:nowrap"><b>3,600만</b></td><td style="white-space:nowrap">2,400만</td></tr>\n      <tr><td>150명</td><td style="white-space:nowrap">2.7억</td><td style="white-space:nowrap">2.4억</td><td style="white-space:nowrap">1.44억</td><td style="white-space:nowrap"><b>5,760만</b></td><td style="white-space:nowrap">3,840만</td></tr>\n      <tr><td>200명</td><td style="white-space:nowrap">3.6억</td><td style="white-space:nowrap">3.3억</td><td style="white-space:nowrap">1.98억</td><td style="white-space:nowrap"><b>7,920만</b></td><td style="white-space:nowrap">5,280만</td></tr>\n      <tr><td>250명</td><td style="white-space:nowrap">4.5억</td><td style="white-space:nowrap">4.2억</td><td style="white-space:nowrap">2.52억</td><td style="white-space:nowrap"><b>1.008억</b></td><td style="white-space:nowrap">6,720만</td></tr>\n    </tbody>\n  </table>\n  </div>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">손익분기 38명 · 객단가가 다 바꿉니다</h3>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="white-space:nowrap">객단가</th><th style="white-space:nowrap">손익분기</th><th style="white-space:nowrap">150명일 때 루크</th></tr></thead>\n    <tbody>\n      <tr><td>150만</td><td>45명</td><td style="white-space:nowrap">4,680만</td></tr>\n      <tr><td>180만 <small>현재 가정</small></td><td>38명</td><td style="white-space:nowrap">5,760만</td></tr>\n      <tr><td>285만 <small>메이븐 4기 수준</small></td><td><b>24명</b></td><td style="white-space:nowrap"><b>9,540만</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="warn"><b>17명 아래로 팔리면 광고비 3,000만을 루크님이 전액 떠안습니다.</b> 1회성 런칭이라 계약서 제6조 ③의 "다음 달 이월"이 작동할 다음 달이 없습니다. 그 구간에서도 민트님은 고정 용역비 900만을 받습니다.</div>\n</div>\n\n<h2>가을님 — 1월 정산</h2>\n<div class="card">\n  <p style="margin:0 0 10px">매출 → PG 4% → <b>루크 8%</b> → 광고 4,500만 차감 → 초월스토리 : 가을 5:5 → 가을님 정산액에서 <b>가을 6 : 루크 4</b></p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="white-space:nowrap">매출</th><th style="white-space:nowrap">인원</th><th style="white-space:nowrap">루크 8%</th><th style="white-space:nowrap">+ 가을 정산액 40%</th><th style="white-space:nowrap">루크 합계</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">6,500만</td><td>23명</td><td style="white-space:nowrap">499만</td><td style="white-space:nowrap">248만</td><td style="white-space:nowrap"><b>747만</b></td></tr>\n      <tr><td style="white-space:nowrap">1억</td><td>35명</td><td style="white-space:nowrap">768만</td><td style="white-space:nowrap">866만</td><td style="white-space:nowrap"><b>1,634만</b></td></tr>\n      <tr><td style="white-space:nowrap">1.5억</td><td>52명</td><td style="white-space:nowrap">1,152만</td><td style="white-space:nowrap">1,750만</td><td style="white-space:nowrap"><b>2,902만</b></td></tr>\n      <tr><td style="white-space:nowrap">2억</td><td>70명</td><td style="white-space:nowrap">1,536만</td><td style="white-space:nowrap">2,633만</td><td style="white-space:nowrap"><b>4,169만</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="warn">손익분기 <b>18명</b> 아래면 가을 대표님 몫이 0원입니다(광고 4,500만을 먼저 회수하는 구조). 그런데 루크님 8%는 그 구간에도 나옵니다. <b>촬영 전에 가을 대표님께 18명을 직접 말씀하십시오.</b> 나중에 알면 관계가 상합니다.</div>\n  <div class="note">8%의 기준이 전체 매출인지 PG 제외 매출인지가 남았습니다. 위 표는 PG 제외 기준이고, 전체 매출 기준이면 1억에서 32만 늘어납니다.</div>\n</div>\n\n<h2>지출 — 민트 건 (11~1월 선지출)</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>항목</th><th style="white-space:nowrap">금액</th><th>시점</th></tr></thead>\n    <tbody>\n      <tr><td>광고비</td><td style="white-space:nowrap">3,000만</td><td>11/6(금) 집행 시작</td></tr>\n      <tr><td>고정 용역비</td><td style="white-space:nowrap">900만</td><td>11/20(금) · 12/22(화) · 1/22(금)</td></tr>\n      <tr><td>영상 제작</td><td style="white-space:nowrap">700~800만</td><td>편당 100만 × 7~8편</td></tr>\n      <tr><td><b>합계</b></td><td style="white-space:nowrap"><b>4,600~4,700만</b></td><td>회수는 2/22</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">광고비 3,000만은 배분 전에 차감되니 최종적으로는 공동 부담입니다. 다만 <b>현금은 루크님이 먼저 씁니다.</b></div>\n</div>\n\n<h2>계약서 수정할 것</h2>\n<div class="card red">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>조항</th><th style="white-space:nowrap">계약서</th><th style="white-space:nowrap">실제</th></tr></thead>\n    <tbody>\n      <tr><td>제8조 ① 광고비</td><td style="white-space:nowrap">900만</td><td style="white-space:nowrap"><b>3,000만</b></td></tr>\n      <tr><td>제8조 ② 외주 한도</td><td style="white-space:nowrap">450만</td><td style="white-space:nowrap"><b>700~800만</b></td></tr>\n      <tr><td>제8조 ③ 총 한도</td><td style="white-space:nowrap">2,250만</td><td style="white-space:nowrap"><b>4,600~4,700만</b></td></tr>\n      <tr><td>제9조 런칭일</td><td style="white-space:nowrap">1월 중·16일 제외</td><td style="white-space:nowrap"><b>1/20(수)</b></td></tr>\n      <tr><td>제6조 ① 배분</td><td style="white-space:nowrap">을 6 : 갑 4</td><td style="white-space:nowrap">그 4를 <b>루크 6 : 메이븐 4</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="emph">총 한도가 <b>2배 넘게</b> 차이납니다. 10/30 영상팀 미팅에서 총액이 나오면 한 번에 고치겠습니다. 제6조에는 메이븐님 16%를 넣든가 별도 약정으로 빼든가 정하셔야 합니다.</div>\n</div>\n\n<h2>지금 걸리는 것 넷</h2>\n<div class="card accent">\n  <ul class="list">\n    <li><div class="t">1. 광고 3,000만을 한 번에 태우지 마십시오</div><div class="m">17명 아래면 전액 날립니다. 11/6 일부 집행 → <b>11/20 모집 결과를 보고 나머지</b>로 가면 하방이 막힙니다. 이게 이번 달 가장 돈 되는 결정입니다</div></li>\n    <li><div class="t">2. 1월 객단가를 10/30에 정하십시오</div><div class="m">180만은 10/9 분석의 가정값입니다. 메이븐 4기가 285만이었습니다. 285만이면 손익분기가 38명에서 <b>24명</b>으로, 150명 기준 루크님 몫이 5,760만에서 <b>9,540만</b>으로 바뀝니다</div></li>\n    <li><div class="t">3. 메이븐 5기 정산이 1월인지 2월인지</div><div class="m">1월은 지금 가을님 하나뿐이라 가장 얇습니다. 5기가 1월로 오면 1월 수입이 2배가 됩니다</div></li>\n    <li><div class="t">4. 가을 대표님께 손익분기 18명 사전 고지</div><div class="m">18명 아래면 가을님 몫이 0원인데 루크님 8%는 나옵니다. 촬영이 11월 초입니다</div></li>\n  </ul>\n</div>\n\n<h2>확인 필요</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">메이븐 5기 정산 시점 — 1월인지 2월인지</div></li>\n    <li><div class="t">메이븐 3기 2,000만의 정확한 금액과 입금 예정일</div><div class="m">"약 2,000만"으로 주셨습니다</div></li>\n    <li><div class="t">민트 건 광고 3,000만의 집행 일정</div><div class="m">한 번에인지 분할인지</div></li>\n    <li><div class="t">1월 강의 객단가</div></li>\n    <li><div class="t">가을님 8%의 기준</div><div class="m">전체 매출인지 PG 제외 매출인지 — 1억 기준 32만 차이</div></li>\n    <li><div class="t">민트 시나리오에 PG·토스 수수료를 넣을지</div><div class="m">말씀대로 광고비만 뺐습니다. 수수료가 따로 빠지면 각 구간이 3~4% 줄어듭니다</div></li>\n    <li><div class="t">메이븐님 16%를 계약서에 넣을지 별도 약정으로 뺄지</div></li>\n  </ul>\n</div>\n\n<p class="src">근거 — 배분 구조 네 건(메이븐 6:루크 4 · 가을 6:루크 4 · 민트 6:우리 4, 그 안에서 루크 6:메이븐 4), 메이븐 3기 약 2,000만·4기 65명×285만·5기 12/20·격달 2,000만 정산, 민트 건 광고비 3,000만과 토스 2월 정산: 2026-10-23 루크님 직접 확인. 런칭일 1/20·영상 편당 100만×7~8편·일정: 플라우드 「민트 / 다마고치 10-23 회의」. 가을님 5:5 구조와 광고 4,500만·손익분기 18명, 1월 객단가 180만: <a href="../engine/">식스 엔진</a>(10/9 분석). 계약 조항 번호: <a href="../park-contract/">민트 1차 계약서</a>. 각 구간 금액·손익분기·연 환산은 위 전제로 제가 계산한 값입니다.</p>\n'


# ---------------------------------------------------------------- 10/23 세 대화
OCT23 = '<div class="hero">\n  <h1>10월 23일 — 세 대화</h1>\n  <div class="sub">민트(오전) → 메이븐(22:32) → 돈벌쥐 조윤호 PD(23:08)</div>\n  <div class="goal">\n    <div><b>3,000명</b><span>카페에 이미 있는 회원</span></div>\n    <div><b>180만</b><span>객단가 확정</span></div>\n    <div><b>1,000만</b><span>예산이 늘어난 폭</span></div>\n    <div><b>10/24</b><span>PD에게 답 줘야 하는 날</span></div>\n  </div>\n</div>\n\n<h2>① 민트 — 다마고치 기획 (오전)</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">라이브 2027-01-20(수) 확정</div><div class="m">2월 설 전후 소비력 저하를 피하려는 판단</div></li>\n    <li><div class="t">일정</div><div class="m">10/30 영상팀·광고대행사 세팅 → 11/5 모집 촬영 → 11/6~20 모집 광고 → 11/30 첫 본편 → 12/5 첫 업로드 → 1/15 최종편 → 1/20 라이브</div></li>\n    <li><div class="t">영상 편당 100만 × 7~8편</div><div class="m">김한준 PD 회사</div></li>\n    <li><div class="t">퍼널</div><div class="m">유튜브 → 네이버 카페 + 오픈채팅(하루 2시간만 개방) · 30일 챌린지 + 크롤링 프로그램 무료 이용권</div></li>\n  </ul>\n</div>\n\n<h2>② 메이븐 — 인베이더 지속 여부와 비용 (22:32)</h2>\n<div class="card red">\n  <h3 style="margin:0 0 8px">인베이더가 흔들립니다</h3>\n  <ul class="list">\n    <li><div class="t">의장이 사업을 상품 중심으로 바꾸겠다고 했고, 그만둘 거라는 소문도 돌고 있음</div></li>\n    <li><div class="t">루크님은 "이번 성과 보고 인베이더와는 이번 과정 뒤에 안 하게 될 것 같다"</div></li>\n    <li><div class="t">PPT가 네 번 바뀜</div><div class="m">지난주엔 "숫자가 많아 어려우니 빼라" → 이번엔 "숫자가 부족하다". 민트님도 5기 때 "콘셉트를 완전히 갈아엎자"를 들음</div></li>\n    <li><div class="t">기획 지원이 없음</div><div class="m">트렌드헌터는 포지션이 겹치지 않게 조율해줬는데, 인베이더는 강사에게 강점·포지션을 찾아오라고 함. 광고비·채널·공간보다 <b>기획 지원</b>이 더 필요하다는 판단</div></li>\n    <li><div class="t">대안 검토 중</div><div class="m">PD가 소개한 매니지먼트 소속이면 광고비 제하고도 수익이 더 높을 가능성 · 역할 분산(가을=소규모 업체 / 대표=큰 업체 / 강사=개인 채널)</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">3,000만 예산에 동의하지 않으셨습니다</h3>\n  <div class="kv">\n    <dt>민트 제안</dt><dd>용역 900 + 광고 900 = 1,800만이 먼저, 거기에 <b>8회 × 100만 = 800만</b></dd>\n    <dt>당초 생각</dt><dd>광고비 월 300만 안에서 100만 정도만 더 → 총 <b>2,000만</b></dd>\n    <dt>늘어난 폭</dt><dd><b>약 1,000만</b></dd>\n    <dt>루크님 의견</dt><dd>"회당 30만이면 충분" · "월 4회 400만이면 그 돈으로 PD를 고용하겠다" · 라이브 스튜디오도 없는 상황</dd>\n  </div>\n</div>\n\n<figure class="fig">\n<svg viewBox="0 0 400 96" role="img" aria-label="민트 제안은 용역과 광고 1800만에 촬영 800만을 더해 2600만, 회당 30만이면 촬영이 240만으로 줄어 총 2040만">\n  <text x="2" y="30" font-size="12" font-weight="700" fill="var(--ink)">민트 제안</text>\n  <rect x="86" y="16" width="159" height="22" rx="3" fill="var(--f2)"/>\n  <rect x="245" y="16" width="71" height="22" rx="3" fill="var(--f4)"/>\n  <text x="398" y="31" font-size="11" fill="var(--muted)" text-anchor="end">2,600만</text>\n\n  <text x="2" y="68" font-size="12" font-weight="700" fill="var(--ink)">회당 30만</text>\n  <rect x="86" y="54" width="159" height="22" rx="3" fill="var(--f2)"/>\n  <rect x="245" y="54" width="21" height="22" rx="3" fill="var(--f4)"/>\n  <text x="398" y="69" font-size="11" fill="var(--muted)" text-anchor="end">2,040만</text>\n\n  <rect x="86" y="86" width="9" height="9" rx="2" fill="var(--f2)"/>\n  <text x="100" y="94" font-size="10" fill="var(--muted)">용역 900 + 광고 900</text>\n  <rect x="245" y="86" width="9" height="9" rx="2" fill="var(--f4)"/>\n  <text x="259" y="94" font-size="10" fill="var(--muted)">촬영비</text>\n</svg>\n<figcaption>차이는 전부 촬영비입니다. 8회 기준 800만 vs 240만 — <b>560만</b>이 여기서 갈립니다.</figcaption>\n</figure>\n\n<h2>③ 돈벌쥐 조윤호 PD — 공동 프로젝트 제안 (23:08)</h2>\n<div class="card accent">\n  <ul class="list">\n    <li><div class="t">촬영 외주가 아니라 <b>수익 배분 공동 프로젝트</b></div><div class="m">루크님이 먼저 제안하신 형태입니다 — 촬영·편집·기획·채널 운영을 PD가 맡고 수익을 퍼센티지로 배분. PD님도 긍정적으로 받으셨고 기획도 직접 한다고 함</div></li>\n    <li><div class="t">1~2월 영상 5~8개, 영상별 광고 집행</div></li>\n    <li><div class="t">카페 — 현재 <b>3,000명</b>, 추가 3,000명 목표</div></li>\n    <li><div class="t">전환율 최고 10% / 현실 가정 <b>5% → 150명</b> · 강의비 <b>180만</b></div></li>\n    <li><div class="t">미확정</div><div class="m">PD 역할 범위(라이브 지원 포함 여부)와 <b>수익 배분 퍼센티지</b></div></li>\n    <li><div class="t">뷰셀(메이븐)님 다음 기수 라이브는 <b>12월 중순</b></div><div class="m">뷰셀님 측 강의 기획사 미팅도 PD가 컨택하기로</div></li>\n  </ul>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">PD 일정이 12월에 막혀 있습니다</h3>\n  <div class="kv">\n    <dt>12월 둘째·셋째 주</dt><dd>금토일 2박 3일 × 2회 (스키장협회 — 엘리시안 강촌, 춘천·태백)</dd>\n    <dt>격주 금요일</dt><dd>TV조선 촬영</dd>\n    <dt>10/25(일) ~ 10/29(목)</dt><dd>태국 출장 — ESIM 연락 가능하나 응답 지연</dd>\n    <dt>내일 통화 가능</dt><dd><b>12:30 이전 또는 17시 이후</b></dd>\n  </div>\n  <div class="warn">민트 일정의 <b>11/30 첫 본편 촬영 · 12/5 첫 업로드</b>가 PD의 12월 둘째·셋째 주 공백과 맞물립니다. 12월 촬영분은 <b>11월 안에 당겨 찍어야</b> 1/15 최종편이 지켜집니다.</div>\n</div>\n\n<h2>숫자가 어긋난 곳 — 3,000만의 정체</h2>\n<div class="card red">\n  <p style="margin:0 0 8px">아까 "비용은 3천만원 광고비로 빼달라"고 하셔서 저는 <b>광고비만 3,000만</b>으로 계산했습니다. 그런데 녹음을 보면 3,000만은 <b>총 예산</b>입니다 — 용역 900 + 광고 900 + 촬영 800.</p>\n  <div class="kv">\n    <dt>현금 흐름 페이지</dt><dd>광고 3,000 + 용역 900 + 영상 750 = <b>선지출 4,650만</b> — <b>틀렸습니다</b></dd>\n    <dt>실제</dt><dd>총 <b>3,000만</b> 안에 셋이 다 들어 있음</dd>\n  </div>\n  <p style="margin:10px 0 0">2월 시나리오표(매출 − 3,000만 → 민트 6 : 우리 4)는 그대로 유효합니다. <b>선지출 금액만 4,650만 → 3,000만으로 내려갑니다.</b> 11~1월 현금은 그만큼 좋아집니다.</p>\n  <div class="warn">다만 <b>용역비 900만이 3,000만 안에 포함되는지</b>가 남습니다. 계약서 제5조 ③은 "고정 용역비는 갑의 선투자로서 수익 배분액에서 차감하지 아니한다"입니다. 3,000만에 용역비가 들어가면 이 조문과 충돌합니다 — 150명 기준 <b>588만</b> 차이입니다.</div>\n</div>\n\n<h2>가장 큰 것 — 바닥 수입의 전제가 흔들립니다</h2>\n<div class="card red">\n  <p style="margin:0 0 8px">어제 제가 "메이븐 격달 2,000만이 바닥을 깔아준다, 민트 건이 터지든 안 터지든 돌아간다"고 했습니다. <b>그 전제가 오늘 흔들렸습니다.</b></p>\n  <p style="margin:0 0 8px">메이븐 기수 수익은 <b>인베이더와 5:5</b> 구조입니다. 인베이더 의장이 상품 중심으로 돌아서고 루크님도 "이번 과정 뒤에는 안 하게 될 것 같다"고 하셨으면, <b>연 1.2억짜리 바닥 수입이 5기나 6기에서 끊길 수 있습니다.</b></p>\n  <div class="emph">11~2월 안에서는 3기·4기·5기가 이미 걸려 있어 괜찮습니다. 문제는 <b>그 다음</b>입니다. 인베이더 없이 메이븐 기수를 계속 돌릴 수 있는지 — 그게 되면 5:5가 빠져서 루크님 몫이 오히려 <b>두 배</b>가 되고, 안 되면 바닥이 사라집니다.</div>\n</div>\n\n<h2>지금 테이블 위에 있는 선택지</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="white-space:nowrap">안</th><th>내용</th><th style="white-space:nowrap">비용</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">A</td><td>민트 제안대로 — 김한준 PD 회사에 8회 × 100만</td><td style="white-space:nowrap">2,600~3,000만</td></tr>\n      <tr><td style="white-space:nowrap">B</td><td>촬영 단가만 낮춤 — 회당 30만</td><td style="white-space:nowrap">약 2,040만</td></tr>\n      <tr><td style="white-space:nowrap">C</td><td><b>돈벌쥐 PD 공동 프로젝트</b> — 촬영·편집·기획·채널을 수익 배분으로</td><td style="white-space:nowrap">현금 지출 최소</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">C는 현금이 안 나가는 대신 지분이 나갑니다. 민트 60% · 루크 24% · 메이븐 16%에서 PD 몫을 어디서 떼느냐가 쟁점입니다 — 민트 몫에서인지, 우리 4에서인지, 배분 전 매출에서인지.</div>\n</div>\n\n<h2>내일(10/24) PD에게 연락하기 전에 정할 것</h2>\n<div class="card accent">\n  <ul class="list">\n    <li><div class="t">1. PD 몫을 어디서 뗄지</div><div class="m">PD 통화 전에 이것만은 정해져 있어야 숫자를 말할 수 있습니다. 배분 전 매출에서 떼면 민트·루크·메이븐이 같이 부담하고, 우리 4에서 떼면 루크·메이븐만 부담합니다</div></li>\n    <li><div class="t">2. PD 역할 범위 — 라이브 지원 포함인지</div><div class="m">1/20 라이브 운영까지면 지분이 커질 수밖에 없습니다</div></li>\n    <li><div class="t">3. 3,000만에 용역비 900만이 포함인지</div><div class="m">민트님과 먼저 닫아야 PD에게 제시할 예산이 나옵니다</div></li>\n    <li><div class="t">4. 12월 촬영분을 11월에 당겨 찍는 일정</div><div class="m">PD 12월 공백이 확정적입니다</div></li>\n  </ul>\n  <div class="note">PD는 모레(10/25)부터 목요일까지 태국입니다. <b>내일 오전 12:30 이전</b>이 가장 깨끗한 창입니다.</div>\n</div>\n\n<h2>확인 필요</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">3,000만의 정확한 구성 — 용역비 포함 여부</div></li>\n    <li><div class="t">카페 기존 3,000명의 성격</div><div class="m">유료 수강생인지 무료 가입자인지. 1/20 라이브에 그대로 뿌릴 수 있는 사람들인지</div></li>\n    <li><div class="t">인베이더 없이 메이븐 기수를 돌릴 수 있는지</div><div class="m">연 1.2억이 걸린 질문입니다</div></li>\n    <li><div class="t">다음 주 화요일(10/27) 미팅의 상대</div><div class="m">민트님인지 PD인지 다른 업체인지</div></li>\n    <li><div class="t">"다른 업체"와 매니지먼트의 실체</div><div class="m">PD가 소개한 곳이 어디인지</div></li>\n  </ul>\n</div>\n\n<p class="src">근거 — 플라우드 녹음 3건: 「민트 / 다마고치 10-23 회의」(22분) · 「민트님 프로젝트기획 협의: 인베이더 지속 여부와 촬영·채널 운영 비용」(21분, 10/23 22:32) · 「돈벌쥐 조윤호 PD님_261023_2254」(15분, 23:08). 녹음 요약의 고유명사 표기가 일부 흔들려(인메이저·돈보이즈·신종교 등) 문맥으로 바로잡았습니다 — 틀린 곳이 있으면 알려주십시오. 촬영비 비교 금액과 588만 차이는 위 전제로 제가 계산한 값입니다. 기존 수치는 <a href="../cash/">11~2월 현금 흐름</a>, 계약 조항은 <a href="../park-contract/">민트 1차 계약서</a>.</p>\n'


# ---------------------------------------------------------------- 조윤호 PD 파트너십
PDDEAL = '<div class="hero">\n  <h1>조윤호 PD — 장기 파트너십 설계</h1>\n  <div class="sub">11/2(월) 16시 통화용 · 10/28 RS 논의와 10/30 3자 미팅 반영</div>\n  <div class="goal">\n    <div><b>3층</b><span>보상 구조 — 고정 · 구간 · 장기</span></div>\n    <div><b>662만</b><span>2.7억 때 루크님이 더 쓰는 돈</span></div>\n    <div><b>2,760만</b><span>같은 조건에서 PD가 받는 돈</span></div>\n    <div><b>2단계</b><span>지금은 1단계만 합의</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">통화 30초 전에 기억할 세 가지</h3>\n  <ul class="list">\n    <li><div class="t">숫자를 먼저 말하지 마십시오</div><div class="m">PD님이 생각하는 몫이 있을 겁니다. 먼저 들으면 협상 폭이 생깁니다</div></li>\n    <li><div class="t">오늘은 1단계만 닫습니다</div><div class="m">장기 구조는 "런칭 결과 보고 2월에 다시 앉자"로 미루는 게 양쪽 다 안전합니다</div></li>\n    <li><div class="t">채널 소유는 협상 대상이 아닙니다</div><div class="m">보상은 넉넉히, 소유는 법인. 이건 처음부터 깔고 들어가십시오</div></li>\n  </ul>\n</div>\n\n<h2>먼저 물어볼 것 넷</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">1. "어떤 형태를 생각하고 계셨어요?"</div><div class="m">PD님이 먼저 말하게. 외주 단가를 생각하는지 지분을 생각하는지에 따라 대화가 완전히 달라집니다</div></li>\n    <li><div class="t">2. 투입량 — 월 몇 편, 주 몇 시간</div><div class="m">TV조선 격주 금요일, 12월 둘째·셋째 주 금토일 스키장협회가 이미 있습니다. 수요일 13시 정기 회의 참석이 가능한지도</div></li>\n    <li><div class="t">3. 범위 — 기획까지인지 촬영·편집까지인지</div><div class="m">10/28에 루크님이 직접 "기획을 내부가 하면 RS를 낮춘다"고 하셨습니다. 기획을 넘기면 비싸집니다. 이 선을 먼저 그으십시오</div></li>\n    <li><div class="t">4. 계약 주체 — 개인인지 회사인지</div><div class="m">세금계산서·원천징수가 갈립니다. 편집 인력이 PD님 본인인지 팀인지도</div></li>\n  </ul>\n</div>\n\n<h2>제안할 구조 — 보상을 3층으로</h2>\n\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>1</b><span>고정</span></div>\n    <div class="pgb">\n      <h3 style="margin:0 0 6px">편당 제작비 <span class="tag">월 280만 선</span></h3>\n      <p style="margin:0 0 6px">편당 <b>70만 × 월 4편</b> 기준. 10/28에 잡으신 50~80만 범위 안입니다.</p>\n      <div class="note">PD님 입장에서 1~2월까지 정산이 없으니 이게 버티는 돈입니다. 월 제작비 예산 700만 중 280만이 여기, 나머지는 광고용 별도 촬영·장비·공간.</div>\n    </div>\n  </div>\n</div>\n\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>2</b><span>구간</span></div>\n    <div class="pgb">\n      <h3 style="margin:0 0 6px">런칭 매출 구간별 정액 <span class="tag">비율 아님</span></h3>\n      <p style="margin:0">비율(%)이 아니라 <b>구간별 정액</b>으로 가야 합니다. 비율이면 민트 60%·루크 24%·메이븐 16% 위에 또 얹혀서 계산이 꼬이고, 매출이 커질수록 통제가 안 됩니다. 10/28에 이미 5,000만/1억/1.5억/2억 구간을 잡아 두셨으니 그대로 쓰면 됩니다.</p>\n    </div>\n  </div>\n</div>\n\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>3</b><span>장기</span></div>\n    <div class="pgb">\n      <h3 style="margin:0 0 6px">채널이 스스로 번 돈만 비율로 <span class="tag">2월 이후</span></h3>\n      <p style="margin:0">협찬·브랜디드·채널 경유 상품 매출. <b>오늘 숫자를 정하지 말고 방향만 합의</b>하십시오. 런칭 결과를 보고 2월에 앉는 게 양쪽 다 낫습니다.</p>\n    </div>\n  </div>\n</div>\n\n<h2>1단계 숫자 — 이대로 제시하시면 됩니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">PD 보상은 <b>배분 전 비용으로 차감</b>합니다. 그래야 민트·루크·메이븐이 지분대로 나눠 부담하고, 루크님만 떠안지 않습니다.</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="white-space:nowrap">런칭 매출</th><th style="white-space:nowrap">PD 구간</th><th style="white-space:nowrap">PD 총수령</th><th style="white-space:nowrap">루크 24%</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">5,000만</td><td style="white-space:nowrap">400만</td><td style="white-space:nowrap">960만</td><td style="white-space:nowrap">250만</td></tr>\n      <tr><td style="white-space:nowrap">1억</td><td style="white-space:nowrap">800만</td><td style="white-space:nowrap">1,360만</td><td style="white-space:nowrap">1,354만</td></tr>\n      <tr><td style="white-space:nowrap">1.5억</td><td style="white-space:nowrap">1,200만</td><td style="white-space:nowrap">1,760만</td><td style="white-space:nowrap">2,458만</td></tr>\n      <tr><td style="white-space:nowrap">2억</td><td style="white-space:nowrap">1,700만</td><td style="white-space:nowrap">2,260만</td><td style="white-space:nowrap">3,538만</td></tr>\n      <tr><td style="white-space:nowrap">2.7억 <small>150명</small></td><td style="white-space:nowrap">2,200만</td><td style="white-space:nowrap"><b>2,760만</b></td><td style="white-space:nowrap"><b>5,098만</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">광고 3,000만 + PD 고정 560만(70만 × 8편)을 먼저 뺀 금액을 민트 60 : 루크 24 : 메이븐 16으로 나눈 값입니다.</div>\n</div>\n\n<figure class="fig">\n<svg viewBox="0 0 400 132" role="img" aria-label="매출 2.7억일 때 PD 없이 루크 5760만, PD 포함 5098만, PD 수령 2760만">\n  <text x="2" y="36" font-size="12" font-weight="700" fill="var(--ink)">루크 — PD 없이</text>\n  <rect x="120" y="20" width="200" height="22" rx="3" fill="var(--f1)"/>\n  <text x="398" y="36" font-size="11" fill="var(--muted)" text-anchor="end">5,760만</text>\n\n  <text x="2" y="72" font-size="12" font-weight="700" fill="var(--ink)">루크 — PD 포함</text>\n  <rect x="120" y="56" width="177" height="22" rx="3" fill="var(--f4)"/>\n  <text x="398" y="72" font-size="11" fill="var(--muted)" text-anchor="end">5,098만</text>\n\n  <text x="2" y="108" font-size="12" font-weight="700" fill="var(--ink)">PD 총수령</text>\n  <rect x="120" y="92" width="96" height="22" rx="3" fill="var(--f2)"/>\n  <text x="398" y="108" font-size="11" fill="var(--muted)" text-anchor="end">2,760만</text>\n</svg>\n<figcaption>매출 2.7억(150명) 기준입니다. 루크님이 <b>662만</b>을 더 내고 기획·촬영·편집·채널 운영을 받습니다. PD 수령 2,760만 중 나머지는 민트님과 메이븐님이 지분대로 부담합니다.</figcaption>\n</figure>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">이 표가 설득력 있는 이유</h3>\n  <p style="margin:0">김한준 PD 회사 안이 <b>8회 × 100만 = 800만 순수 외주</b>였습니다. 이 구조면 PD님은 매출 1억만 넘겨도 1,360만, 2.7억이면 <b>2,760만</b> — 외주의 3.5배입니다. 대신 안 팔리면 960만입니다. <b>같이 걸고 같이 먹는 구조</b>라는 걸 그대로 말씀하시면 됩니다.</p>\n</div>\n\n<h2>장기 구조 — 방향만 합의</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>수익원</th><th>제안</th><th style="white-space:nowrap">시점</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">강의·프로그램 매출</td><td>구간별 정액 (1단계와 동일 방식)</td><td style="white-space:nowrap">기수마다</td></tr>\n      <tr><td style="white-space:nowrap">협찬·브랜디드</td><td>PD가 영업·제작까지 하면 <b>40~50%</b></td><td style="white-space:nowrap">2월 이후</td></tr>\n      <tr><td style="white-space:nowrap">애드센스</td><td><b>PD 100%</b> — 협상 카드로 쓰십시오</td><td style="white-space:nowrap">2월 이후</td></tr>\n      <tr><td style="white-space:nowrap">채널 경유 신규 상품</td><td>5~8% (배분 전 차감)</td><td style="white-space:nowrap">2월 이후</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="emph">애드센스는 10/28에 "조회수 수익 배제"로 정리하셨는데, <b>장기에는 PD님께 100% 주는 게 낫습니다.</b> 금액은 작은데 PD가 조회수를 끌어올릴 직접적인 이유가 됩니다. 루크님은 어차피 강의 매출로 먹습니다 — 싸게 사는 동기부여입니다.</div>\n</div>\n\n<h2>계약에 반드시 넣을 셋</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">1. 채널·계정·브랜드는 법인 명의</div><div class="m">"스스로 월백" 채널, 유튜브·광고 계정, 상표, 도메인 전부. PD님께는 운영 권한만. 종료 시 7일 내 이관, 포트폴리오 사용권은 드립니다. <b>처음 채널 만들 때 바로 적용</b>해야 나중에 안 싸웁니다</div></li>\n    <li><div class="t">2. 최소 산출량</div><div class="m">월 N편, 수요일 13시 정기 회의 참석, 러프컷 납기. 숫자가 없으면 RS만 가져가고 산출은 적을 수 있습니다. PD님 본업 일정이 12월에 겹칩니다</div></li>\n    <li><div class="t">3. 출구</div><div class="m">1단계는 런칭까지. 2단계는 1년 + 분기 점검. 평가 기준을 숫자로 미리 — 구독자, 영상당 조회, 카페 유입, 전환율</div></li>\n  </ul>\n</div>\n\n<h2>짚이는 것 넷</h2>\n<div class="card red">\n  <h3 style="margin:0 0 8px">① 런칭이 2월로 밀리면 현금이 한 달 빕니다</h3>\n  <p style="margin:0">10/30에 "에이전시 2달 리드타임, 12월 착수면 1월을 넘길 수 있다"가 나왔습니다. 2월 런칭이면 정산은 <b>3월</b>입니다. 그런데 민트님 계약은 1/20 종료고 용역비는 1/22까지 나갑니다. <b>한 달이 통째로 빕니다.</b> 오늘 통화에서 PD님께 "1월 20일을 지킬 수 있는 일정인지"를 꼭 확인하십시오.</p>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">② 전환율 4%가 실측값입니다</h3>\n  <p style="margin:0">10/28에 "최근 라이브 결제 전환율 약 4%"가 나왔습니다. 제가 쓰던 5% 가정보다 낮습니다. 유입 3,000명 × 4% = <b>120명 · 매출 2.16억</b>이 현실선입니다. 위 표에서 2억 줄을 기준으로 보시는 게 안전합니다.</p>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">③ 타깃이 40대 초반으로 바뀌었습니다</h3>\n  <p style="margin:0">10/30에 50~60대는 이탈률이 높아 배제하기로 하셨습니다. 그런데 기존 수강생과 카페 3,000명이 바로 그 층입니다. <b>새 채널로 모으는 사람과 기존 카페에 있는 사람이 다른 층</b>이 됩니다. 1/20 라이브에 둘을 같이 부르면 메시지가 갈라지고, 그게 4% 전환율을 더 끌어내릴 수 있습니다. 라이브를 한 번에 할지 나눌지 생각해 두십시오.</p>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">④ 민트님 동의가 먼저입니다</h3>\n  <p style="margin:0">PD 보상을 배분 전 비용으로 빼면 <b>민트님이 60% 지분만큼 부담</b>합니다. 2.7억 기준 민트님 몫이 1,656만 줄어듭니다. 오늘 PD님과 합의하기 전에 민트님께 한 줄이라도 깔아 두시는 게 낫습니다 — 나중에 알면 두 번 설명해야 합니다.</p>\n</div>\n\n<h2>확인 필요</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">PD님이 생각하는 보상 수준</div><div class="m">오늘 가장 먼저 들을 것</div></li>\n    <li><div class="t">"스스로 월백" 브랜드·채널의 소유 주체</div><div class="m">새 브랜드라 지금 정하지 않으면 나중에 복잡해집니다</div></li>\n    <li><div class="t">신규 채널인지 기존 1만 채널인지</div><div class="m">10/30에 공동작업자 기능으로 테스트 후 확정하기로 했는데, 어느 쪽이냐에 따라 소유 문제의 성격이 달라집니다</div></li>\n    <li><div class="t">월 제작비 700만의 세부 배분</div><div class="m">PD 편당비 · 광고용 별도 촬영 · 장비·공간</div></li>\n    <li><div class="t">1/20 라이브를 지킬 수 있는지</div><div class="m">에이전시 리드타임 2달과 충돌</div></li>\n    <li><div class="t">차기 기수 광고비 선적립 "약 2"의 단위</div><div class="m">2,000만으로 읽었는데 맞는지</div></li>\n  </ul>\n</div>\n\n<p class="src">근거 — RS 혼합 모델·편당 50~80만·매출 구간(5,000만/1억/1.5억/2억)·월 예산 1,000만 중 제작비 700만·지급일 매월 22일·라이브 전환율 4%·인베이더 12월 종료: 플라우드 「10-28 회의: 유튜브 PD 협업 전환, RS·예산·계약 구조」. 브랜드 "스스로 월백"·타깃 40대 초반·5개 에피소드·상금 300만·채널 위임 범위와 수익 배분 미협의·에이전시 2달 리드타임·수요일 13시 정기 회의: 플라우드 「스스로월100 미팅 : 민트님 : 조윤호 피디님」(10/30, 112분). 배분 민트 60 : 루크 24 : 메이븐 16과 광고 3,000만: <a href="../cash/">11~2월 현금 흐름</a>. PD 구간 금액과 각 구간 배분액은 위 전제로 제가 계산한 제안값이며 합의된 숫자가 아닙니다.</p>\n'


# ---------------------------------------------------------------- 채널 운영 비용 산정
PDLONG = '<div class="hero">\n  <h1>채널 운영 — 비용을 어떻게 잡나</h1>\n  <div class="sub">"유튜브 수익 6:4 + 강의 RS" 구상에 대한 검토 · 11/2 16시 통화 전</div>\n  <div class="goal">\n    <div><b>월 40~160만</b><span>회사가 4를 가져가 봐야 받는 돈</span></div>\n    <div><b>2가지</b><span>\'유튜브 수익\'에 섞여 있는 성격</span></div>\n    <div><b>1.16억</b><span>그 구조로 가면 PD 연 수령</span></div>\n    <div><b>1.54억</b><span>같은 해 루크님 몫</span></div>\n  </div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">먼저 — 6:4를 그대로 가시면 안 됩니다</h3>\n  <p style="margin:0 0 8px">"유튜브 운영 수익"에 <b>성격이 전혀 다른 두 가지</b>가 섞여 있습니다.</p>\n  <div class="kv">\n    <dt>애드센스</dt><dd>조회수로 나오는 돈. <b>작습니다.</b> 월 50만 뷰여도 100~200만</dd>\n    <dt>협찬·브랜디드</dt><dd>루크님 얼굴과 브랜드로 들어오는 돈. <b>건당 수백~수천만</b></dd>\n  </div>\n  <div class="emph">앞엣것은 6이 아니라 <b>PD 100%를 줘도 됩니다.</b> 뒤엣것은 <b>6이 과합니다.</b> 하나로 묶으면 둘 다 틀립니다.</div>\n</div>\n\n<h2>애드센스 — 4를 가져가는 게 손해입니다</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="white-space:nowrap">월 조회수</th><th style="white-space:nowrap">월 수익</th><th style="white-space:nowrap">회사 4</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">20만 뷰</td><td style="white-space:nowrap">40~80만</td><td style="white-space:nowrap">16~32만</td></tr>\n      <tr><td style="white-space:nowrap">50만 뷰</td><td style="white-space:nowrap">100~200만</td><td style="white-space:nowrap">40~80만</td></tr>\n      <tr><td style="white-space:nowrap">100만 뷰</td><td style="white-space:nowrap">200~400만</td><td style="white-space:nowrap">80~160만</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <p style="margin:10px 0 0">잘 돼도 회사 몫이 <b>월 몇십만원</b>입니다. 그 돈 받자고 PD가 조회수를 올릴 이유를 깎습니다.</p>\n  <div class="emph">애드센스는 <b>PD 100%</b>로 주십시오. 협상에서 내주는 게 아니라 <b>싸게 사는 동기부여</b>입니다. "조회수는 전부 PD님 겁니다"라고 말하면 그 한마디가 고정비 몇백만원어치 일을 합니다.</div>\n</div>\n\n<h2>수익원을 넷으로 쪼개십시오</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>수익원</th><th>누가 만드나</th><th style="white-space:nowrap">제안</th></tr></thead>\n    <tbody>\n      <tr><td style="white-space:nowrap">애드센스</td><td>PD (조회수)</td><td style="white-space:nowrap"><b>PD 100%</b></td></tr>\n      <tr><td style="white-space:nowrap">협찬·브랜디드</td><td>PD 영업 + 루크 얼굴</td><td style="white-space:nowrap"><b>PD 50 : 회사 50</b></td></tr>\n      <tr><td style="white-space:nowrap">강의·프로그램</td><td>루크 상품 + PD 유입</td><td style="white-space:nowrap"><b>구간별 정액</b></td></tr>\n      <tr><td style="white-space:nowrap">채널 운영 자체</td><td>PD 노동</td><td style="white-space:nowrap"><b>월 고정비</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">강의 매출에 비율을 걸면 민트 60 · 루크 24 · 메이븐 16 위에 또 얹혀서 매출이 커질수록 통제가 안 됩니다. 구간별 정액이어야 합니다.</div>\n</div>\n\n<h2>"비용을 어떻게 산정하나" — 앵커 두 개</h2>\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>1</b><span>대체비용</span></div>\n    <div class="pgb">\n      <h3 style="margin:0 0 6px">같은 일을 외주로 사면 얼마인가</h3>\n      <p style="margin:0">김한준 안이 편당 100만이었습니다. 월 4편이면 400만. 거기에 기획·업로드·댓글·분석까지 붙으면 <b>월 500~600만</b>이 시장가입니다.</p>\n    </div>\n  </div>\n</div>\n<div class="card">\n  <div class="pg">\n    <div class="pgn"><b>2</b><span>기회비용</span></div>\n    <div class="pgb">\n      <h3 style="margin:0 0 6px">PD님이 그 시간에 다른 일을 하면 얼마를 버나</h3>\n      <p style="margin:0">TV조선 격주 금요일, 스키장협회 2박 3일 건들이 이미 있습니다. 그 단가가 바닥선입니다.</p>\n    </div>\n  </div>\n</div>\n<div class="card accent">\n  <p style="margin:0"><b>두 앵커 사이에서 월 300~400만을 고정으로 잡고, 나머지는 성과로 넘기십시오.</b> 시장가(500~600만)보다 낮게 고정을 잡는 대신 RS로 메우는 구조 — 이게 "같이 걸고 같이 먹는다"의 실제 모양입니다.</p>\n</div>\n\n<h2>그런데 숫자를 돌려보면 문제가 보입니다</h2>\n<div class="card red">\n  <p style="margin:0 0 10px">기수 4회 · 매출 2.16억/기수(전환 4%) · 고정 월 300만 · 구간 1,700만 가정으로 1년을 돌려봤습니다.</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>항목</th><th style="white-space:nowrap">연 금액</th></tr></thead>\n    <tbody>\n      <tr><td>PD 고정 (월 300만 × 12)</td><td style="white-space:nowrap">3,600만</td></tr>\n      <tr><td>PD 구간 RS (1,700만 × 4기)</td><td style="white-space:nowrap">6,800만</td></tr>\n      <tr><td>PD 애드센스 (월 100만 × 12)</td><td style="white-space:nowrap">1,200만</td></tr>\n      <tr><td><b>PD 합계</b></td><td style="white-space:nowrap"><b>1억 1,600만</b></td></tr>\n      <tr><td><b>같은 해 루크님 몫 (24%)</b></td><td style="white-space:nowrap"><b>1억 5,360만</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="emph">연 매출 8.6억을 만들어서 <b>PD가 1.16억, 루크님이 1.54억</b>입니다. 거의 비슷합니다. PD 단가가 비싸서가 아닙니다 — <b>루크님이 24%밖에 안 가져가기 때문</b>입니다.</div>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">그래서 오늘 장기 %를 확정하지 마십시오</h3>\n  <p style="margin:0 0 8px">민트님 계약은 <b>1기 런칭까지 3개월 + 자동연장</b>입니다. 2기부터는 민트님 60%도 재협상 대상입니다. 그런데 오늘 PD님과 장기 비율을 못박으면, <b>민트님과 다시 앉을 때 루크님이 움직일 폭이 없어집니다.</b></p>\n  <div class="emph">PD 몫이 들어갈 자리는 민트님 60%에서 나와야지, 루크님 24%에서 나오면 안 됩니다. 그 조정을 하려면 두 협상을 같이 봐야 합니다.</div>\n</div>\n\n<h2>오늘 하실 말 — 이 정도면 충분합니다</h2>\n<div class="card accent">\n  <ul class="list">\n    <li><div class="t">1. "장기로 채널을 같이 운영한다는 전제는 저도 같습니다"</div><div class="m">방향은 확실히 주십시오. 이게 PD님이 듣고 싶은 말입니다</div></li>\n    <li><div class="t">2. "구조는 월 고정 + 성과 RS로 가려 합니다"</div><div class="m">고정은 월 300~400만 선, 성과는 기수 매출 구간별 정액</div></li>\n    <li><div class="t">3. "유튜브 조회수 수익은 전부 PD님 가져가십시오"</div><div class="m">여기서 한 번 크게 주십시오. 비용은 작고 효과는 큽니다</div></li>\n    <li><div class="t">4. "협찬이 들어오면 반반으로 봅니다"</div><div class="m">숫자까지 확정하지 말고 방향만</div></li>\n    <li><div class="t">5. "정확한 비율은 1기 런칭 결과 보고 2월에 확정하시죠"</div><div class="m">민트님 재협상과 묶여 있다는 말까지는 안 하셔도 됩니다</div></li>\n  </ul>\n</div>\n\n<h2>그리고 반드시 — 세 줄</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">채널·계정·상표는 법인 명의</div><div class="m">"스스로 월백" 전부. PD님은 운영 권한, 종료 시 7일 내 이관, 포트폴리오 사용권은 부여. <b>채널 만들 때 바로</b></div></li>\n    <li><div class="t">최소 산출량을 숫자로</div><div class="m">월 N편, 수요일 13시 회의 참석, 분석 리포트 월 1회. 없으면 "운영해준다"는 말만 남습니다</div></li>\n    <li><div class="t">기간은 1년, 분기 점검</div><div class="m">PD님이 바빠져서 월 1편만 올려도 비율은 계속 나갑니다. 끊을 수 있어야 합니다</div></li>\n  </ul>\n</div>\n\n<h2>확인 필요</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">PD님이 생각하는 보상 수준</div><div class="m">오늘 가장 먼저 들으실 것 — 숫자를 먼저 꺼내지 마십시오</div></li>\n    <li><div class="t">애드센스 실제 규모</div><div class="m">위 표는 RPM 2,000~4,000원 가정입니다. 기존 1만 채널 실적이 있으면 그걸로 바꾸면 됩니다</div></li>\n    <li><div class="t">협찬이 실제로 들어올 채널인지</div><div class="m">타깃 40대 초반 · 부업 카테고리면 협찬 단가가 높지 않을 수 있습니다</div></li>\n    <li><div class="t">2기부터 민트님 조건을 바꿀 수 있는지</div><div class="m">PD 장기 비율의 재원이 여기서 나와야 합니다</div></li>\n  </ul>\n</div>\n\n<p class="src">근거 — 수익 배분 민트 60 : 루크 24 : 메이븐 16, 광고 분기 3,000만: <a href="../cash/">11~2월 현금 흐름</a>. 편당 50~80만·매출 구간·월 제작비 700만·전환율 4% 실측: 플라우드 「10-28 회의: 유튜브 PD 협업 전환, RS·예산·계약 구조」. 브랜드 "스스로 월백"·채널 위임 범위와 수익 배분 미협의: 플라우드 「스스로월100 미팅」(10/30). 민트 계약 기간 3개월 + 자동연장: <a href="../park-contract/">민트 1차 계약서</a> 제2조. 애드센스 월 수익은 RPM 2,000~4,000원 가정으로 제가 계산한 <b>추정치</b>이고 실제 채널 실적이 아닙니다 — 기존 채널 수치가 있으면 바꿔야 합니다. PD 연 수령 1.16억과 루크 1.54억도 위 가정에 따른 계산값입니다. 기본 제안 구조는 <a href="../pd/">조윤호 PD 파트너십 설계</a>.</p>\n'


# ---------------------------------------------------------------- 가을 계약서 검토
GAEULC = '<div class="hero">\n  <h1>가을 대표님 계약서 — 괜찮은가</h1>\n  <div class="sub">셀피티클래스 × 정복녀 강사용역계약서 · 10/31 녹취 전문 대조 · 갱신 11/04</div>\n  <div class="goal">\n    <div><b>5,022만</b><span>10/31에 없던 두 줄이 가져가는 돈</span></div>\n    <div><b>603만</b><span>그중 루크님이 잃는 금액</span></div>\n    <div><b>30명</b><span>가을님 손익분기 (광고·운영 5,000만)</span></div>\n    <div><b>24명</b><span>20% 줄이 없었다면</span></div>\n  </div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">10/31 녹음에 없는 두 줄이 계약서에 들어와 있습니다</h3>\n  <p style="margin:0 0 10px">녹취 전문(76분, 364세그먼트) 전체를 검색했습니다. <b>"11.76"도, "RS"도, "20%"도, "인터뷰 채널"도 한 번도 나오지 않습니다.</b> 그날 결제 수수료에 관해 나온 말은 <b>"PG 사 수수료만 제외하고"</b> 한마디뿐이고, 요율은 정해진 적이 없습니다.</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:38%">항목</th><th>10/31 녹음</th><th>계약서</th></tr></thead>\n    <tbody>\n      <tr><td>루크님 8%</td><td>합의 (1:00:22까지)</td><td>광고비로 계상 ✓</td></tr>\n      <tr><td>순수익 5:5</td><td>합의 (1:00:27)</td><td>제10조 1항 ✓</td></tr>\n      <tr><td>결제 수수료 <b>11.76% 고정</b></td><td><b>없음</b> — "PG 수수료만 제외"</td><td>제10조 3항 2호</td></tr>\n      <tr><td>인터뷰 채널 출연 <b>RS 20%</b></td><td><b>없음</b></td><td>제10조 3항 3호</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="warn">그날의 합의는 <b>세 턴이 연속으로 붙어 있습니다.</b> 59:56 "PG 사 수수료만 제외하고 8%" → 1:00:22 <b>"수수료는 광고비 내역으로 넣겠습니다"</b> → 1:00:27 <b>"순수익에서 5 대 5 로 나눠보려고 합니다"</b>. 그 자리에서 정산 구조는 끝났고, 20%와 11.76%는 그 뒤 문서 작성 단계에서 붙은 줄입니다.</div>\n  <div class="note">물론 10/31 이후 통화나 카톡으로 합의했을 수 있습니다 — <b>그 기억이 없으시면 합의된 적이 없는 겁니다.</b> 그리고 계약서는 가을님께 가기 전에 루크님이 먼저 컨펌하기로 되어 있습니다([06:14] "전복녀님 계약서는 일단 대표님한테 먼저 컨펌을 받으면 될까요?"). <b>지금이 그 줄을 걸러낼 수 있는 유일한 시점입니다.</b></div>\n</div>\n\n<div class="card gold">\n  <h3 style="margin:0 0 8px">이미 닫은 것들 (11/04 결정)</h3>\n  <ul class="list">\n    <li><div class="t">독점·경쟁모집 제한·비유인·중도이탈 배상 — 수용</div><div class="m">루크님이 에이전시처럼 대신 운영하는 구조라 실질 위험 없음</div></li>\n    <li><div class="t">10배 배상 조항 — 수용</div><div class="m">허위·과장과 명예훼손에만 걸리므로 정상 운영 시 발동 안 함</div></li>\n    <li><div class="t">광고 문구 보증 범위 제외 — 요청 안 함</div><div class="m">업계 표준. 퍼블리시 전 최종 문구만 루크님이 확인</div></li>\n    <li><div class="t">루크님 8%를 계약서에 명시 — 불필요</div><div class="m">가을님께 1층 조건을 노출하지 않기 위해 의도적으로 뺀 것. 광고비 내역으로 계상하기로 10/31에 합의 완료</div></li>\n  </ul>\n</div>\n\n<h2>① 돈이 어떻게 흐르는가</h2>\n<div class="card">\n  <div class="kv">\n    <dt>매출 (D)</dt><dd>부가세 제외, 환불 차감 후</dd>\n    <dt>− 결제 수수료 (E)</dt><dd>D의 <b>11.76% 고정</b> · 차액 정산 없음 · <b>10/31 합의에 없음</b></dd>\n    <dt>− 출연 RS (F)</dt><dd>(D−E)의 <b>20%</b> → 인터뷰 채널 · <b>10/31 합의에 없음</b></dd>\n    <dt>− 광고비 (G)</dt><dd>실제 광고 + <b>루크님 8%</b>가 여기 계상됨 · 상한 없음</dd>\n    <dt>− 운영비 (H)</dt><dd>CRM·외주 전액 · 상한 없음</dd>\n    <dt>= 순수익 (I)</dt><dd>가을 50% / 업체 50%</dd>\n    <dt>루크님 총 수령</dt><dd>8%(=(D−E)의 8%) + 가을님 K의 40%</dd>\n  </div>\n  <div class="note">8%가 광고비로 들어가므로 <b>순수익이 그만큼 줄고 가을님과 업체가 절반씩 부담합니다.</b> 루크님은 8%를 받는 대신 자기 40%분이 줄어드는 구조 — 65명 기준 1,206만을 받고 241만을 잃어 순증 965만입니다. 이건 의도된 설계이니 그대로 둡니다.</div>\n</div>\n\n<h2>② 65명이면 1억 7,077만원이 이렇게 갈립니다</h2>\n<div class="card">\n  <div class="note" style="margin:0 0 10px">단가 289만(결제액, 부가세 포함 가정 → 공급가액 262.7만) · 실제 광고 4,000만 + 운영 1,000만 (루크님 8%는 별도로 광고비에 계상)</div>\n  <div class="fig">\n  <svg viewBox="0 0 400 132" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="65명 기준 매출 배분">\n    <text x="2" y="15" font-size="10" fill="currentColor">광고·운영비</text>\n    <rect x="92" y="6" width="240" height="11" fill="var(--f1)"/>\n    <text x="398" y="15" font-size="10" text-anchor="end" fill="currentColor">5,000만</text>\n\n    <text x="2" y="37" font-size="10" fill="currentColor">인터뷰 채널</text>\n    <rect x="92" y="28" width="145" height="11" fill="var(--f3)"/>\n    <text x="398" y="37" font-size="10" text-anchor="end" fill="currentColor">3,014만</text>\n\n    <text x="2" y="59" font-size="10" fill="currentColor">셀피티클래스</text>\n    <rect x="92" y="50" width="140" height="11" fill="var(--f3)"/>\n    <text x="398" y="59" font-size="10" text-anchor="end" fill="currentColor">2,925만</text>\n\n    <text x="2" y="81" font-size="10" fill="currentColor">루크님 (8%+40%)</text>\n    <rect x="92" y="72" width="114" height="11" fill="var(--f2)"/>\n    <text x="398" y="81" font-size="10" text-anchor="end" fill="currentColor">2,375만</text>\n\n    <text x="2" y="103" font-size="10" fill="currentColor">PG·카드</text>\n    <rect x="92" y="94" width="96" height="11" fill="var(--f1)"/>\n    <text x="398" y="103" font-size="10" text-anchor="end" fill="currentColor">2,008만</text>\n\n    <text x="2" y="125" font-size="10" fill="currentColor">가을 대표님</text>\n    <rect x="92" y="116" width="84" height="11" fill="var(--f4)"/>\n    <text x="398" y="125" font-size="10" text-anchor="end" fill="currentColor">1,755만</text>\n  </svg>\n  </div>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:22%">인원</th><th>가을</th><th>루크</th><th>업체</th></tr></thead>\n    <tbody>\n      <tr><td>20명</td><td><b>0원</b></td><td>371만</td><td>0원 (손실 1,662만)</td></tr>\n      <tr><td>30명</td><td>2만</td><td>558만</td><td>4만</td></tr>\n      <tr><td>40명</td><td>503만</td><td>1,077만</td><td>838만</td></tr>\n      <tr><td>65명</td><td>1,755만</td><td>2,375만</td><td>2,925만</td></tr>\n    </tbody>\n  </table>\n  </div>\n</div>\n\n<h2>③ 20% 줄 하나가 모두에게서 얼마를 가져가나</h2>\n<div class="card red">\n  <p style="margin:0 0 10px">65명 기준, 출연 RS 20%가 <b>있을 때와 없을 때</b>의 차이입니다. 다른 조건은 전부 같습니다.</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:28%"></th><th>20% 있음</th><th>없으면</th><th>차이</th></tr></thead>\n    <tbody>\n      <tr><td>가을</td><td>1,755만</td><td>2,659만</td><td><b>−904만</b></td></tr>\n      <tr><td><b>루크님</b></td><td>2,375만</td><td>2,978만</td><td><b>−603만</b></td></tr>\n      <tr><td>업체</td><td>2,925만</td><td>4,432만</td><td><b>−1,507만</b></td></tr>\n      <tr><td>인터뷰 채널</td><td>3,014만</td><td>0원</td><td>+3,014만</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="warn"><b>루크님도 603만을 잃습니다.</b> 가을님을 위한 얘기가 아니라 루크님 돈 얘기입니다. 그리고 <b>업체가 1,507만으로 가장 크게 잃는데도 계약서에 이 줄을 넣었다는 게 핵심</b>입니다 — 업체가 손해를 보면서 제3자에게 3,014만을 주는 계약은 없습니다. 둘 중 하나입니다.</div>\n  <ul class="list">\n    <li><div class="t">(가) 인터뷰 채널 = 업체 자신 또는 업체 관계사</div><div class="m">그러면 업체 실질 = 3,014 + 2,925 = <b>5,939만</b>이고 가을님은 1,755만입니다. "순수익 5:5"는 말만 5:5입니다. 1:00:27의 "순수익에서 5 대 5"와 다른 계약입니다.</div></li>\n    <li><div class="t">(나) 진짜 제3의 출연 채널</div><div class="m">그러면 업체가 1,507만을 내주고 데려온 채널이라는 뜻이니, <b>그만큼 모객을 책임진다는 합의가 어딘가 있어야 합니다.</b> 계약서에는 채널명도 최소 편수도 송출량도 없습니다.</div></li>\n  </ul>\n  <div class="note"><b>→ 물어볼 말 한 줄:</b> "출연 RS 20%는 10/31에 없던 내용인데 어느 채널이고 최소 출연·송출은 어떻게 됩니까? 성과 연동이 없으면 이 줄은 빼거나 상한을 거는 게 맞을 것 같습니다."</div>\n</div>\n\n<h2>④ 11.76%도 같은 자리에 있습니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">10/31에 나온 말은 <b>"PG 사 수수료만 제외하고"</b>가 전부입니다. 요율은 없었습니다. 계약서는 거기에 <b>11.76% 고정</b>을 넣고 <b>"실제 수수료의 다과와 관계없이 적용"</b>하며 차액 정산을 하지 않는다고 못 박았습니다(제10조 3항 2호).</p>\n  <p style="margin:0 0 10px"><b>이건 루크님 8%의 분모를 직접 깎습니다.</b> 8%의 기준이 "PG 수수료를 뺀 매출"이니까요. 매출 1.7억에서 <b>1%p가 170만원</b>이고, 루크님은 그 8%(약 14만) + 순수익 감소분의 40%(약 34만) = <b>1%p당 약 48만원</b>을 잃습니다.</p>\n  <div class="warn"><b>→ 요율표를 받으십시오.</b> 카드 가맹점 수수료 + PG 대행료 + 무이자 할부를 몇 개월까지 가맹점이 부담하는지. 무이자를 길게 돌리면 11.76%가 설명될 수 있습니다. 설명이 되면 그대로 두고, 안 되면 <b>실제 정산 + 상한</b>으로.</div>\n  <div class="note">국내 카드 가맹점 수수료율과 PG 대행료의 구체 수치는 가맹점별 계약 사항이라 공개 자료로 확인되지 않았습니다 — <b>확인 필요.</b> 여기서는 금액 영향만 계산했습니다.</div>\n</div>\n\n<h2>⑤ 광고·운영비 상한 — 이건 루크님이 운영자 자격으로 요구할 수 있습니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">제4조 9항: <b>"광고 예산의 사전 공개나 강사의 별도 승인을 집행 요건으로 하지 않는다."</b> 그 전액이 순수익에서 빠지고 절반을 가을님이, 그 40%를 루크님이 부담합니다. 상한도 사전 통지 의무도 없습니다.</p>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:34%">광고 + 운영비</th><th>가을님 손익분기</th><th>20% 줄이 없으면</th></tr></thead>\n    <tbody>\n      <tr><td>3,000만</td><td>18명</td><td>14명</td></tr>\n      <tr><td>4,000만</td><td>24명</td><td>19명</td></tr>\n      <tr><td>5,000만</td><td><b>30명</b></td><td><b>24명</b></td></tr>\n      <tr><td>6,000만</td><td>36명</td><td>28명</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">1인당 순수익 기여 = 262.7만 × 0.8824 × (1−0.20) − 루크님 8%(18.6만) = <b>166.9만</b>. 비용 167만마다 손익분기가 1명 올라갑니다.<br><b>요구하는 프레임이 중요합니다.</b> "가을님을 보호하기 위해"가 아니라 <b>"제가 실질 운영자이니 기수 예산은 같이 정합시다"</b>로 가십시오. 10/31에 루크님이 직접 말씀하신 인베이더 기존 조건이 <b>"광고비 나가는 거는 반반"</b>(14:51)이었으니, 그 선을 기준으로 삼으면 됩니다.</div>\n</div>\n\n<h2>⑥ 잘 쓰인 부분 — 공정하게</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">지급유보에 제동장치가 있다 — 제10조의2</div><div class="m">유보일부터 60일 내 손해액을 확정 못 하면 소를 제기하거나 유보 해제, 부당한 유보였으면 <b>연 6% 이자</b>. 10영업일 소명권도 있습니다.</div></li>\n    <li><div class="t">하도급법 우선 적용을 스스로 썼다 — 제10조 8항, 제10조의2 4항</div><div class="m">지급기일 60일 초과 금지와 공정위 고시 지연이자를 받아들였습니다.</div></li>\n    <li><div class="t">경쟁강의 범위를 좁혔다 — 제9조 2항·3항</div><div class="m">"실질적으로 대체하는 강의"로 한정하고, 같은 이커머스 분야라는 사정만으로는 아니라고 명시. 기존 VOD·전자책·저서도 제외.</div></li>\n    <li><div class="t">근로자성 리스크를 낮췄다 — 제3조, 제4조 1항·3항</div><div class="m">출퇴근·근태를 관리하지 않는다고 못 박았습니다.</div></li>\n    <li><div class="t">정산 투명성 — 별지 2</div><div class="m">A~M 항목이 전부 열려 있고 증빙 확인 요청권(제10조 4항)이 있습니다. <b>다만 별지 2를 가을님이 받으면 광고비(G) 안에 루크님 8%가 섞여 있는 게 보일 수 있습니다</b> — 비용 명세를 항목별로 첨부하게 되어 있어서(별지 2 하단), 그 첨부를 어떻게 쓸지 업체와 미리 맞춰두십시오.</div></li>\n  </ul>\n</div>\n\n<h2>⑦ 남은 세 가지</h2>\n<div class="card accent">\n  <ul class="list">\n    <li><div class="t">1. 출연 RS 20% — 어느 채널이고 최소 의무가 무엇인가</div><div class="m">10/31에 없던 줄. 65명 기준 3,014만. 루크님 몫에서 603만.</div></li>\n    <li><div class="t">2. 11.76% 요율표</div><div class="m">10/31에 없던 숫자. 1%p당 루크님 약 48만.</div></li>\n    <li><div class="t">3. 기수 광고·운영비 상한</div><div class="m">운영자 자격으로. 인베이더 기준이 "광고비 반반"이었음.</div></li>\n  </ul>\n  <div class="note">가을님 쪽 조항(독점·10배·비유인·광고 문구)은 전부 수용으로 닫았습니다. 위 세 가지는 가을님 보호가 아니라 <b>루크님 수익과 운영 권한</b>에 걸린 항목입니다.</div>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">확인 필요</h3>\n  <ul class="list">\n    <li><div class="t">인터뷰 채널의 정체</div><div class="m">업체 자체·관계사인지 제3자인지. 10/31 녹취에는 등장하지 않음</div></li>\n    <li><div class="t">10/31 이후 20%·11.76%를 따로 합의했는지</div><div class="m">통화·카톡 기록 확인</div></li>\n    <li><div class="t">셀피티클래스(대표 황태현)와 초월스토리의 관계</div><div class="m">10/31 녹취에 두 이름 모두 등장하지 않음. 녹취 속 상대측 화자가 누구인지 전사만으로는 특정 불가</div></li>\n    <li><div class="t">11.76%의 산출 근거</div><div class="m">결제 수단별 실제 요율표와 무이자 할부 부담 개월 수</div></li>\n    <li><div class="t">289만이 부가세 포함인지</div><div class="m">포함 가정(공급가액 262.7만). 면세·별도면 손익분기가 2~3명 내려갑니다</div></li>\n    <li><div class="t">이 건의 실제 광고·운영비 예산</div><div class="m">계산에 쓴 4,000만 + 1,000만은 가정. 10/31에 금액 합의 없었음</div></li>\n    <li><div class="t">4%(단순 소개)와 8%의 경계</div><div class="m">10/31에 루크님이 4%를 제시했고 "확인해보겠다"로 끝남 — 미확정</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 첨부 계약서(강사용역계약서, 셀피티클래스–정복녀, 전 18조 + 별지 1~3) 전문 ·\n  2026-10-31 회의 녹취 전문(76분, transaction·transaction_polish 364세그먼트 전수 검색) ·\n  인용 타임스탬프 06:14 / 14:51 / 56:31 / 59:56 / 1:00:22 / 1:00:27 ·\n  3층 구조(1층 루크–업체 8% / 2층 업체–가을 순수익 5:5 / 3층 가을–루크 6:4)는 루크님 설명 ·\n  국내 카드 가맹점 수수료율·PG 대행료의 구체 수치는 공개 자료로 확인되지 않아 금액 영향만 계산 (확인 필요) ·\n  금액은 단가 289만(부가세 포함 가정)·실제 광고 4,000만·운영 1,000만 가정 하의 계산값 ·\n  녹취 고유명사는 전사 품질이 낮아 인명 표기가 일부 뭉개져 있음 (숫자·비율은 원본과 폴리시본 일치)\n</div>\n'

# ---------------------------------------------------------------- PD 촬영비 민트 공유
PDCOST = '<div class="hero">\n  <h1>PD 촬영비 — 민트님께 드릴 내용</h1>\n  <div class="sub">11/2(월) 조윤호 PD 통화 31:40~41:38 · 이번 런칭 프로젝트 비용만 추림</div>\n  <div class="goal">\n    <div><b>30~35만</b><span>촬영 인건비 1인당</span></div>\n    <div><b>120만</b><span>홍보 영상 1편 (4명)</span></div>\n    <div><b>60~70만</b><span>본편 1편 (2명)</span></div>\n    <div><b>0원</b><span>편집 — PD가 직접</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">한 줄 요약</h3>\n  <p style="margin:0 0 10px"><b>PD님은 "촬영 팀원 인건비만 실비로 받고, 본인 몫은 RS로 가져가겠다"는 입장입니다.</b> 편당 단가를 부르는 외주가 아니라, <b>고정비는 최소로 하고 성과에 걸겠다</b>는 구조입니다.</p>\n  <p style="margin:0">본인 수익 목표는 아예 안 정해 두셨습니다 — [33:07] <i>"크게 생각을 해본 적은 없는 것 같긴 한데요 여기서는 이제 대표님이 어련히 해주셨지 했었던 것 같긴 합니다."</i> <b>숫자를 먼저 부르는 쪽이 기준을 잡습니다.</b></p>\n</div>\n\n<h2>① 단가 — PD님이 직접 말한 숫자</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:34%">항목</th><th>인원</th><th>금액</th></tr></thead>\n    <tbody>\n      <tr><td>촬영 인건비 기준</td><td>1인당</td><td><b>30~35만</b></td></tr>\n      <tr><td>홍보(모객) 영상</td><td>3~4명</td><td><b>약 120만</b> (4명 기준)</td></tr>\n      <tr><td>본편 에피소드</td><td>최소 2명</td><td><b>60~70만</b></td></tr>\n      <tr><td>편집</td><td>PD 직접</td><td><b>별도 청구 없음</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">[36:19] <i>"그냥 최저로 잡으면 한 인당 30 에서 35 정도 인건비를 받거든요"</i> — <b>"최저로 잡으면"</b>이라는 단서가 붙어 있고, <b>"장비나 이런 거에 따라 조금 달라진다"</b>고 하셨습니다. 장비가 늘면 올라갑니다.<br>[36:48] <i>"한 4 명 한다고 하면 120 만 원 정도 거기 편집 같은 경우에는 별도로 해서 들어가긴 하는데 그건 제가 맡아서 할 부분이라서 그 부분은 제가 좀 더 편하게 해드릴 수 있고"</i><br>[38:42] <i>"지금 머릿속에는 2 명 해서 인건비 60,70 정도?"</i> — 본인이 <b>"머릿속"</b>이라고 하셨고 [38:19] <b>"기획이 아직 나온 상태가 아니라 정확하게 말씀드리기는 어렵지만"</b>이 붙습니다.</div>\n</div>\n\n<h2>② 편수를 넣으면 총액</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:28%">본편 편수</th><th>2명 투입</th><th>3명 투입</th></tr></thead>\n    <tbody>\n      <tr><td>3편 + 홍보 1편</td><td>300~330만</td><td>390~435만</td></tr>\n      <tr><td><b>5편 + 홍보 1편</b></td><td><b>420~470만</b></td><td>570~645만</td></tr>\n      <tr><td>8편 + 홍보 1편</td><td>600~680만</td><td>840~960만</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">10/30 미팅 기준 에피소드는 <b>5개</b>였으니 <b>420~470만</b> 선이 기본 시나리오입니다. 본편 투입 인원은 [37:39] <i>"한 세 명이 붙냐 두 명이 붙냐"</i>로 아직 2명/3명 사이입니다 — <b>기획이 나와야 확정됩니다.</b></div>\n  <div class="warn"><b>비교 기준:</b> 10/23에 민트님이 제안하신 안은 <b>편당 100만 × 7~8편 = 800만</b>(김한준 PD 회사)이었습니다. 같은 분량이면 <b>600~680만 vs 800만</b>이고, 5편 기준이면 <b>420~470만</b>입니다. 다만 김한준 측 단가에 편집이 포함인지는 확인되지 않았습니다 — <b>확인 필요.</b> 조윤호 PD 쪽은 편집이 확실히 포함입니다.</div>\n</div>\n\n<h2>③ RS는 턴키·매출 퍼센트입니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">루크님이 [39:10] <i>"명당 RS를 드려야 되는 건지 아니면 전체 매출에서 이 정도 퍼센테이지를 가져가고 싶다 이렇게 가야 되는 건지"</i>라고 물었고, PD님 답이 명확합니다.</p>\n  <div class="warn">[39:41] <i>"<b>턴키로 해서 통으로 해가지고 매출의 어느 정도 퍼센테이지 해서 그렇게 해주시면 될 것 같은데요?</b>"</i><br>[39:50] <i>"이게 인당 인당으로 가실 이유는 없을 것 같고 … 어차피 제가 한 팀으로 묶어서 오는 거다 보니까"</i></div>\n  <p style="margin:10px 0 0"><b>퍼센트 숫자는 안 나왔습니다.</b> 그리고 우선순위를 이렇게 말씀하셨습니다 — [41:38] <i>"우선 기본적인 그 촬영에 대한 인건비는 제 사람들부터 챙기고 그 다음에 말씀드렸던 것처럼 RS나 그런 부분에서 제가 뭐 가져갈 수 있으면 그렇게 하면 되는 거니까 <b>그런 금액적인 부분은 저는 커다랗게 지금은 없는 것 같고</b>"</i></p>\n</div>\n\n<h2>④ 아직 안 정해진 것 — 오늘 미팅에서 채울 칸</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">RS 퍼센트</div><div class="m">"어느 정도 퍼센테이지"까지만. 숫자 없음</div></li>\n    <li><div class="t">본편 편수와 투입 인원</div><div class="m">기획이 나와야 2명/3명이 정해지고, 그래야 총액이 나옴</div></li>\n    <li><div class="t">지급 시기·분할·선금 잔금</div><div class="m">언급 없음</div></li>\n    <li><div class="t">비용 포함 범위</div><div class="m">촬영 인건비와 편집만 언급. 기획·썸네일·장비·교통 구분 없음</div></li>\n    <li><div class="t">추가 촬영·재촬영·수정 횟수</div><div class="m">언급 없음 — 여기서 추가 비용이 가장 잘 샙니다</div></li>\n    <li><div class="t">라이브 중계가 별도인지 포함인지</div><div class="m">언급 없음. 1/20 라이브가 있다면 이게 큰 항목</div></li>\n    <li><div class="t">세금계산서·부가세 별도 여부</div><div class="m">언급 없음</div></li>\n  </ul>\n</div>\n\n<h2>⑤ 민트님께 보낼 메시지</h2>\n<div class="card">\n  <div class="note" style="margin:0 0 10px">그대로 복사해서 보내시면 됩니다</div>\n  <div class="emph" style="white-space:pre-wrap">민트님, 월요일에 조윤호 PD님과 통화하면서 이번 프로젝트 촬영 비용 이야기를 나눴습니다. 오늘 미팅 전에 공유드립니다.\n\n<b>1. 촬영 인건비</b>\nPD님 기준으로 촬영 인력 1인당 30~35만 원입니다. 장비 구성에 따라 달라질 수 있고, 말씀하신 건 최저 기준입니다.\n\n<b>2. 구성별 예상</b>\n· 홍보(모객) 영상 — 3~4명 투입, 4명 기준 약 120만 원\n· 본편 에피소드 — 최소 2명, 편당 60~70만 원\n· <b>편집은 PD님이 직접 맡아주시기로 해서 별도 비용이 없습니다</b>\n\n에피소드 5편 + 홍보 1편으로 잡으면 420~470만 원 선입니다. 다만 본편에 2명이 붙을지 3명이 붙을지는 기획이 확정돼야 나온다고 하셨습니다.\n\n<b>3. 수익 배분</b>\nPD님은 인당 정산이 아니라 <b>팀을 턴키로 묶어서 전체 매출의 일정 퍼센트</b>로 가져가는 방식을 말씀하셨습니다. 퍼센트는 아직 정하지 않으셨습니다.\n\n그리고 "촬영 팀원 인건비는 먼저 챙기고, 본인 몫은 RS로 가져가면 된다"는 입장이셨습니다. 본인 수익 목표는 따로 생각해두신 게 없다고 하셨고요.\n\n<b>4. 오늘 정하면 좋을 것</b>\n· 본편 편수와 구성 (→ 투입 인원 → 총액이 여기서 나옵니다)\n· RS 퍼센트\n· 추가 촬영·재촬영이 생겼을 때의 처리\n· 라이브 중계가 촬영비에 포함인지 별도인지\n· 지급 시기와 세금계산서 처리\n\n비용과 RS 세부는 민트님과 PD님이 직접 상의하시는 게 좋겠다고 PD님도 말씀하셨습니다. 오늘 미팅에서 같이 보시면 될 것 같습니다.</div>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">확인 필요</h3>\n  <ul class="list">\n    <li><div class="t">김한준 PD 측 편당 100만에 편집이 포함인지</div><div class="m">10/23 민트님 제안. 포함 여부에 따라 비교가 달라집니다</div></li>\n    <li><div class="t">본편 편수 확정</div><div class="m">10/30 미팅 기준 5개. 계산은 그 전제</div></li>\n    <li><div class="t">"추석 전에 결론" 발언</div><div class="m">녹음일이 11/2라 시기가 안 맞습니다. 전사 오인식으로 보여 날짜 근거로 쓰지 않았습니다</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 2026-11-02 조윤호 PD 통화 녹취(44분) 전문, transaction_polish 177세그먼트 전수 + 금액 구간 원본 대조 ·\n  인용 타임스탬프 31:40 / 33:07 / 34:59 / 36:19 / 36:48 / 37:39 / 38:14 / 38:19 / 38:42 / 39:10 / 39:41 / 39:50 / 41:38 ·\n  에피소드 5편은 2026-10-30 민트·PD 3자 미팅 기준 · 편당 100만 × 7~8편은 2026-10-23 민트님 제안 ·\n  총액 표는 위 단가에 편수를 곱한 계산값 (PD님이 제시한 총액이 아님) ·\n  개인 브랜드 채널 운영 비용·수익 배분(통화 09:46~31:33)은 요청대로 제외\n</div>\n'

# ---------------------------------------------------------------- 300억 엑시트 검토
EXIT300 = '<div class="hero">\n  <h1>300억 엑시트 — 가능한가</h1>\n  <div class="sub">루크 · 메이븐 · 디노 공동창업 · 2년 내 목표 · 2026-11-04 검토</div>\n  <div class="goal">\n    <div><b>0원</b><span>2년째 법인 매출</span></div>\n    <div><b>30~50억</b><span>300억이 요구하는 연 영업이익</span></div>\n    <div><b>2,000명</b><span>그걸 만드는 활성 셀러 수</span></div>\n    <div><b>37%</b><span>수강생 중 그만큼 전환시켜야 함</span></div>\n  </div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">먼저 결론</h3>\n  <p style="margin:0 0 10px"><b>지금 사업의 연장선에서는 2년 내 300억이 안 됩니다.</b> 교육을 더 잘 팔아서 가는 길은 산수가 10배 이상 모자랍니다. 월 신규 50~100명에 객단가 300만을 다 채워도 연 36억이고, 교육업 배수로는 100억 근처입니다.</p>\n  <p style="margin:0 0 10px"><b>그런데 산수가 맞는 경로가 하나 있습니다.</b> 교육을 파는 회사가 아니라 <b>셀러한테서 매달 걷는 회사</b>가 되는 것 — 3PL·프로그램·판로를 묶어서 활성 셀러 2,000명에게 월 50만씩. 연 120억, 영업이익 36억, 인프라 배수 8배면 <b>288억</b>입니다. 300억이 거기서 보입니다.</p>\n  <p style="margin:0"><b>그리고 지금 가장 급한 건 전략이 아니라 장부입니다.</b> 2년째 법인 매출이 없으면, 2년 뒤에 인수자에게 보여줄 재무제표가 없습니다. 아무리 좋은 사업을 지어도 <b>힐링디어스 이름으로 쌓이지 않으면 팔리지 않습니다.</b></p>\n</div>\n\n<h2>① 300억이 요구하는 숫자</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:26%">경로</th><th>통상 배수</th><th>필요 실적</th></tr></thead>\n    <tbody>\n      <tr><td>교육업 매각</td><td>영업이익 4~6배</td><td>연 영업이익 <b>50~75억</b> → 매출 200~300억</td></tr>\n      <tr><td>구독·SaaS</td><td>연 반복매출 3~6배</td><td>ARR <b>50~100억</b> → 월 3만원 상품 14~28만 명</td></tr>\n      <tr><td>물류·유통 인프라</td><td>영업이익 6~10배</td><td>연 영업이익 <b>30~50억</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">배수는 딜마다 다르고 공개 자료로 확정할 수 없어 <b>통상 범위로만</b> 썼습니다 — <b>확인 필요.</b> 다만 방향은 분명합니다: <b>교육업이 가장 낮고 인프라가 가장 높습니다.</b> 같은 300억을 받는 데 교육은 영업이익 50~75억이 필요하고 물류는 30~50억이면 됩니다. 사교육 쪽 매각이 실적 부진으로 난항을 겪은 사례도 보도된 바 있습니다.</div>\n</div>\n\n<h2>② 지금 가장 큰 구멍 — 팔 법인이 없습니다</h2>\n<div class="card red">\n  <p style="margin:0 0 10px"><b>2년째 법인 매출이 거의 없다는 게 이 검토에서 가장 무거운 사실입니다.</b> 돈이 안 벌린다는 뜻이 아닙니다 — 벌리는 돈이 인베이더·메이븐·초월스토리를 거쳐 <b>개인과 파트너 계산으로 흩어지고 있다</b>는 뜻입니다. 민트 건도, 가을 건도 그렇습니다.</p>\n  <p style="margin:0 0 10px">인수자는 사람을 사는 게 아니라 <b>법인의 반복 가능한 수익</b>을 삽니다. 이커머스 매각 중개를 하는 이숲도 평가 방식을 이렇게 설명합니다 — <b>"매도자가 제출하는 장부만으로는 인수자를 설득하기 어렵고, 절세 목적의 재무제표는 실제 수익력을 보여주지 못한다"</b>, 그래서 판매 채널을 직접 연동해 매출을 검증하고 실제 지출로 손익을 재구성한다고요.</p>\n  <div class="warn"><b>재구성할 손익조차 법인에 없으면 출발선이 마이너스입니다.</b> 지금 체결 중인 계약들의 수취 주체를 법인으로 바꾸는 것만으로 시작됩니다. 가을 건 1층 계약(8%)도, 민트 건도, 메이븐 기수도 — <b>개인이 아니라 힐링디어스가 받게</b> 하십시오. 2년 치 재무제표가 쌓여야 2년 뒤에 팔 게 있습니다. 이건 전략이 아니라 지금 당장의 서류 작업입니다.</div>\n  <div class="note">세무·법인 구조 변경은 세무사와 확인하셔야 합니다. 여기서는 매각 관점에서만 짚었습니다.</div>\n</div>\n\n<h2>③ 두 번째 구멍 — 루크님이 빠지면 0이 됩니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">강의도, 라이브도, 인터뷰도, 코칭도 전부 루크님 얼굴입니다. 인수자 눈에는 <b>키맨 리스크 100%</b>입니다. 이런 딜은 거의 예외 없이 <b>언아웃(2~3년 잔류·성과 조건)</b>이 걸립니다.</p>\n  <div class="warn"><b>"300억 엑시트"가 "300억 현금"인 경우는 드뭅니다.</b> 통상 계약금 + 잔류 조건부 + 성과 조건부로 쪼개지고, 조건을 못 채우면 뒤쪽은 못 받습니다. 300억에 사인하고 실수령 150억으로 끝나는 구조가 가장 흔합니다. <b>보부상님 건도 이 구분을 먼저 확인하셔야 합니다</b>(아래 ⑦).</div>\n  <p style="margin:10px 0 0">300억을 온전히 받으려면 <b>루크님 없이 돌아가는 매출의 비중</b>이 커야 합니다. 프로그램 구독, 3PL 수수료, 셀러 네트워크 — 얼굴이 필요 없는 수익입니다. 지금 그 비중이 몇 %인지가 밸류에이션의 절반을 결정합니다.</p>\n</div>\n\n<h2>④ 세 번째 구멍 — 6개로 쪼개져 있습니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">식스 엔진으로 하루에 하나씩 돌리는 방식은 현금 흐름에는 맞지만 <b>매각에는 정반대</b>입니다. 인수자는 6개 중 1~2개만 원하고, 나머지는 <b>"정리해야 할 것"으로 보여 할인 요인</b>이 됩니다.</p>\n  <div class="note">2년 뒤에 파는 걸 전제로 한다면, <b>하나를 고르고 나머지 다섯은 그 하나의 유입 장치로 재배치</b>해야 합니다. 없애라는 게 아니라 <b>종속시키라는</b> 뜻입니다 — 강의는 셀러를 모으는 깔때기, 컨설팅은 상위 셀러를 거르는 체, 콘텐츠는 그 위의 유입. 전부 하나의 숫자(활성 셀러 수)로 수렴해야 스토리가 하나가 됩니다.</div>\n</div>\n\n<h2>⑤ 산수가 맞는 유일한 경로</h2>\n<div class="card gold">\n  <p style="margin:0 0 10px">루크님이 가진 것 중 배수가 붙는 건 하나입니다 — <b>수강생이 실제로 파는 상품의 흐름을 쥐는 것.</b> 3PL로 재고를 쥐고, 소싱·등록·가격관리 프로그램으로 상품 등록을 쥐고, 역직구로 판로를 쥡니다. <b>교육은 그 셀러를 모으는 장치</b>이지 상품이 아닙니다.</p>\n  <div class="fig">\n  <svg viewBox="0 0 400 112" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="활성 셀러 수별 기업가치">\n    <line x1="259" y1="2" x2="259" y2="94" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3" opacity="0.5"/>\n    <text x="262" y="108" font-size="9" fill="currentColor" opacity="0.7">목표 300억</text>\n    <text x="2" y="15" font-size="10" fill="currentColor">1,000명 · 40만</text>\n    <rect x="92" y="6" width="64" height="11" fill="var(--f1)"/>\n    <text x="398" y="15" font-size="10" text-anchor="end" fill="currentColor">115억</text>\n    <text x="2" y="37" font-size="10" fill="currentColor">2,000명 · 40만</text>\n    <rect x="92" y="28" width="128" height="11" fill="var(--f2)"/>\n    <text x="398" y="37" font-size="10" text-anchor="end" fill="currentColor">230억</text>\n    <text x="2" y="59" font-size="10" fill="currentColor">2,000명 · 50만</text>\n    <rect x="92" y="50" width="160" height="11" fill="var(--f3)"/>\n    <text x="398" y="59" font-size="10" text-anchor="end" fill="currentColor">288억</text>\n    <text x="2" y="81" font-size="10" fill="currentColor">3,000명 · 50만</text>\n    <rect x="92" y="72" width="240" height="11" fill="var(--f4)"/>\n    <text x="398" y="81" font-size="10" text-anchor="end" fill="currentColor">432억</text>\n  </svg>\n  </div>\n  <div class="note">계산: 활성 셀러 수 × 1인당 월 수취액 × 12 = 연 매출 → 영업이익률 30% → <b>인프라 배수 8배</b>. 1인당 월 40~50만은 3PL 수수료 + 프로그램 구독 + 소싱 마진을 합친 가정치입니다 — <b>확인 필요.</b> 배수 8배도 범위의 중간값입니다.</div>\n  <div class="warn"><b>300억 라인은 "활성 셀러 2,000명 × 월 50만"입니다.</b> 현재 수강생 3,000명 + 2년 유입 2,400명(월 100명 기준) = 풀 5,400명. 그중 <b>37%를 월 50만을 내는 활성 셀러로</b> 만들면 숫자가 맞습니다.</div>\n</div>\n\n<h2>⑥ 그래서 결정적인 숫자는 하나입니다</h2>\n<div class="card accent">\n  <h3 style="margin:0 0 8px">수강생 → 돈 내는 활성 셀러 전환율</h3>\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:30%">전환율</th><th>활성 셀러</th><th>월 50만 기준 기업가치</th></tr></thead>\n    <tbody>\n      <tr><td>10%</td><td>540명</td><td>78억</td></tr>\n      <tr><td>20%</td><td>1,080명</td><td>156억</td></tr>\n      <tr><td><b>37%</b></td><td><b>2,000명</b></td><td><b>288억</b></td></tr>\n      <tr><td>50%</td><td>2,700명</td><td>389억</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note"><b>지금 이 숫자가 몇 %인지 모르신다면, 그게 첫 번째로 측정할 것입니다.</b> 3PL에 재고를 맡긴 수강생이 몇 명인지, 그중 월 매출이 꾸준히 나오는 사람이 몇 명인지 — 이번 주에 셀 수 있는 숫자입니다. 10%면 300억은 포기하고 150억짜리 그림을 다시 그려야 하고, 30%가 넘으면 전부를 여기에 거는 게 맞습니다.</div>\n</div>\n\n<h2>⑦ 메이븐님·디노님 지분 — 지금 안 정하면 반드시 터집니다</h2>\n<div class="card red">\n  <p style="margin:0 0 10px">300억이면 <b>지분 1%가 3억</b>입니다. 지금 셋이 나누는 숫자가 2년 뒤에 그 무게가 됩니다. 그리고 2년짜리 게임에서 가장 흔한 사고가 여기서 납니다.</p>\n  <ul class="list">\n    <li><div class="t">베스팅이 없으면 6개월 뒤 이탈해도 지분은 그대로 갑니다</div><div class="m">통상 4년 베스팅 + 1년 클리프. 1년 안에 나가면 0, 그 뒤로는 매달 쌓이는 구조. 셋 다 동일하게 거십시오 — 루크님 본인도 포함해야 설득이 됩니다.</div></li>\n    <li><div class="t">동반매도요구권(드래그얼롱)이 없으면 한 명이 매각을 막습니다</div><div class="m">2년 뒤 인수자는 100% 지분을 원합니다. 한 명이 "나는 안 팔겠다"고 하면 딜이 깨집니다. 다수가 팔기로 하면 나머지도 따라 팔도록 미리 걸어두십시오.</div></li>\n    <li><div class="t">우선매수권·양도제한이 없으면 지분이 밖으로 샙니다</div><div class="m">실사에서 주주명부가 지저분하면 그 자체로 할인 요인입니다.</div></li>\n    <li><div class="t">누가 무엇을 책임지는지가 지분율의 근거여야 합니다</div><div class="m">메이븐님은 이미 사내이사이고 화장품 강의 쪽 실행을 쥐고 있습니다. 디노님의 역할 범위는 이 검토에 안 잡혀 있습니다 — <b>확인 필요.</b> "친하니까 1/3"은 2년 뒤에 가장 비싼 선택이 됩니다.</div></li>\n  </ul>\n  <div class="note">주주간계약은 변호사와 작성하셔야 합니다. 여기서는 빠지면 안 되는 항목만 짚었습니다.</div>\n</div>\n\n<h2>⑧ 24개월 역산</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">0~3개월 — 장부와 지분</div><div class="m">모든 수취 주체를 법인으로 전환 · 주주간계약 체결(베스팅·드래그얼롱) · <b>전환율 실측</b> · 6개 중 1개 선택</div></li>\n    <li><div class="t">3~9개월 — 과금 구조 세우기</div><div class="m">셀러 1인당 월 정액이 실제로 걷히는지 검증. 100명에게서 월 50만이 걷히면 모델이 증명된 것. 안 걷히면 여기서 멈추고 숫자를 다시 잡아야 합니다.</div></li>\n    <li><div class="t">9~18개월 — 숫자 쌓기</div><div class="m">활성 셀러 1,000명. 이 구간에 법인 재무제표가 처음으로 의미를 가집니다. 루크님 의존 매출 비중을 50% 아래로.</div></li>\n    <li><div class="t">18~24개월 — 매각 준비</div><div class="m">활성 셀러 2,000명 · 반복 수익 비중 70% · 실사 대응 자료 정리 · 인수 후보 접촉</div></li>\n  </ul>\n  <div class="warn">이 일정에서 <b>가장 먼저 깨지는 건 3~9개월 구간</b>입니다. "수강생은 교육비는 내도 월 이용료는 안 낸다"가 가장 흔한 벽입니다. 그래서 100명 검증을 9개월 안에 끝내야, 안 되면 남은 15개월에 다른 그림을 그릴 수 있습니다.</div>\n</div>\n\n<h2>⑨ 보부상님 건 — 검색으로 안 나옵니다</h2>\n<div class="card">\n  <p style="margin:0 0 10px">"보부상" 이름으로 매각·엑시트 관련 공개 보도를 찾지 못했습니다. 이커머스 교육 쪽 인물로도, 300억 거래 기록으로도 잡히지 않습니다. <b>지어내지 않겠습니다</b> — 비상장 소규모 M&A는 공시 의무가 없어 보도되지 않는 게 정상이기도 합니다.</p>\n  <div class="note">알려주시면 바로 분석에 넣겠습니다. 특히 이 다섯 가지가 비교의 기준이 됩니다.</div>\n  <ul class="list">\n    <li><div class="t">1. 본명·채널명·법인명</div><div class="m">제가 다시 검색해볼 수 있습니다</div></li>\n    <li><div class="t">2. 300억이 현금인가, 조건부인가</div><div class="m">계약금 / 잔류 조건부 / 성과 조건부(언아웃)의 비율. <b>여기서 대부분의 "300억"이 실제로는 절반이 됩니다.</b> 이게 가장 중요합니다</div></li>\n    <li><div class="t">3. 무엇을 팔았나</div><div class="m">교육 사업 / 커머스 브랜드 / 프로그램 / 물류 — 어느 쪽이었는지에 따라 배수가 완전히 다릅니다</div></li>\n    <li><div class="t">4. 매각 시점의 매출과 영업이익</div><div class="m">300억 ÷ 실적 = 실제 배수. 이 숫자 하나가 루크님 목표의 현실성을 재는 자가 됩니다</div></li>\n    <li><div class="t">5. 인수자가 누구인가</div><div class="m">상장사 / 사모펀드 / 동종업계. 상장사의 전략적 인수면 배수가 높게 나올 수 있고, 그건 루크님도 같은 경로를 노려야 한다는 뜻입니다</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">확인 필요</h3>\n  <ul class="list">\n    <li><div class="t">수강생 → 활성 셀러 전환율</div><div class="m">300억의 가능·불가능을 가르는 유일한 숫자</div></li>\n    <li><div class="t">3PL 현재 이용 수강생 수와 1인당 월 수취액</div><div class="m">월 40~50만은 가정치입니다</div></li>\n    <li><div class="t">법인 매출이 "거의 없다"의 실제 수치</div><div class="m">2025·2026 힐링디어스 매출과 영업이익</div></li>\n    <li><div class="t">디노님의 역할 범위</div><div class="m">지분율의 근거가 됩니다</div></li>\n    <li><div class="t">보부상님 건의 다섯 가지</div><div class="m">위 ⑨</div></li>\n    <li><div class="t">업종별 실제 거래 배수</div><div class="m">여기 쓴 4~10배는 통상 범위 추정이고 공개 자료로 확정되지 않았습니다</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 루크님 진술(법인 통째 매각 · 2년째 법인 매출 거의 없음 · 공동창업자 지분 나눔) ·\n  수강생 약 3,000명, 월 신규 50~100명, 유튜브 약 1만, 카톡 약 1,000명은 기존 기록 ·\n  이커머스 스토어 가치평가 방식(장부·절세 재무제표의 한계, 손익 재구성, 반복 가능 수익 기준)은 이숲 관련 보도 ·\n  사교육 매각 난항 사례는 이투스교육 관련 보도(2024) ·\n  업종별 배수(교육 4~6배 / 구독 3~6배 / 인프라 6~10배)와 1인당 월 수취액 40~50만은 <b>확인 필요한 추정 범위</b>이며 공개 자료로 확정되지 않음 ·\n  기업가치 수치는 전부 위 가정에 따른 계산값이며 제안이나 평가액이 아님 ·\n  "보부상" 관련 매각 보도는 검색되지 않음\n</div>\n'

# ---------------------------------------------------------------- 11/4 3자 회의록
MIN1104 = '<div class="mtg">\n<div class="mnav"><a href="../meetings/">전체 회의록</a><a href="../min1030/">10/30 3자</a><a class="on" href="../min1104/">11/4 3자</a><a href="../min1111/">11/11 3자</a></div>\n\n<div class="hero">\n  <h1>11/4 회의록</h1>\n  <div class="sub">윤호 PD · 민트 · 루크 · 2026-11-04(수) 12:01~12:50 · 줌 · 스스로 월백 / 다마고치</div>\n  <div class="goal">\n    <div><b>11/10(화)</b><span>모집영상 촬영 1안</span></div>\n    <div><b>2명</b><span>다마고치 출연자 확정</span></div>\n    <div><b>5+1편</b><span>본편 5 + 모집영상 1</span></div>\n    <div><b>11월 말</b><span>다마고치 선정 완료</span></div>\n  </div>\n</div>\n\n<h2>마감까지 <small>실시간</small></h2>\n<div class="card">\n  <div class="ddrow"><div class="lab"><b>PD 팀 미팅 회신 — 11/10 촬영 가능?</b><span>오늘 15~16시 · 윤호 PD</span></div><span class="dday" data-due="2026-11-04T16:00:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>촬영 장소 섭외</b><span>오늘 중 · 민트</span></div><span class="dday" data-due="2026-11-04T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>\'스스로 월백\' 채널 개설 + 공동작업자 연결</b><span>루크</span></div><span class="dday" data-due="2026-11-09T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>콘티 큰 틀 · 레퍼런스 샷 전달</b><span>이번 주 안 · 민트/루크 → PD</span></div><span class="dday" data-due="2026-11-08T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>모집영상 촬영 (1안)</b><span>11/10(화) 오후 1시 가정</span></div><span class="dday" data-due="2026-11-10T13:00:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>1차 가편 — 촬영일 +72시간</b><span>윤호 PD</span></div><span class="dday" data-due="2026-11-13T13:00:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>모집영상 업로드 — 촬영일 +9일</b><span>11/19 목표</span></div><span class="dday" data-due="2026-11-19T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>다마고치 모집·선정 완료</b><span>11월 말</span></div><span class="dday" data-due="2026-11-30T23:59:00+09:00"></span></div>\n  <div class="note">한국 시간 기준으로 1초마다 다시 계산됩니다. 1안(11/10)이 어긋나면 2안 11/16~17로 전체가 6~7일씩 밀립니다.</div>\n</div>\n\n<h2>각자 해야 할 일</h2>\n\n<div class="who pd">\n  <div class="hd2"><b>조윤호 PD</b><span class="dday" data-due="2026-11-04T16:00:00+09:00"></span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">오늘(11/4) 3~4시 팀 미팅에서 11/10 촬영 가능 여부 확인</div><div class="m">확인 후 카톡방에 전달. "10일로 생각해놓고 미리 전달"하기로 합의</div></li>\n    <li><div class="t">면접관 역 출연자 4~5명 사전 컨택</div><div class="m">"미리 컨택해주셨으면 좋겠다"는 요청. 페르소나는 다양할 필요 없고 질문의 대표성만 있으면 됨</div></li>\n    <li><div class="t">세부 콘티 작성</div><div class="m">구성작가를 안 쓰기로 해서 PD가 직접. 큰 틀과 레퍼런스 샷을 받은 뒤 살을 붙이는 순서</div></li>\n    <li><div class="t">편집·업로드 가능 일정 체크해서 회신</div><div class="m">목표는 촬영일 +72시간 내 1차 가편, 촬영일 +9일 내 업로드</div></li>\n    <li><div class="t">촬영 장비 구성 체크</div><div class="m">장소가 정해지면. 카메라가 늘면 촬영 분량이 늘어나는 점을 우려</div></li>\n  </ul>\n  </div>\n</div>\n\n<div class="who mint">\n  <div class="hd2"><b>민트</b><span class="dday" data-due="2026-11-04T23:59:00+09:00"></span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">촬영 장소 섭외 — 오늘 중</div><div class="m">"장소 제가 한번 알아볼게요." 후보가 나오면 카톡방에 올려 의견 받기</div></li>\n    <li><div class="t">콘티 큰 틀 + 레퍼런스 샷 작성해 PD께 전달</div><div class="m">"가볍게만 주셔도 된다"는 PD 요청. 빠르게 전달하기로</div></li>\n    <li><div class="t">다마고치 모집 광고 집행 준비</div><div class="m">업로드 직후 시작. 예시로 11/18~27 구간을 언급</div></li>\n  </ul>\n  </div>\n</div>\n\n<div class="who luke">\n  <div class="hd2"><b>루크</b><span class="dday" data-due="2026-11-09T23:59:00+09:00"></span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">\'스스로 월백\' 채널 신규 개설 + 셀러들의 수다에 공동작업자 연결</div><div class="m">프로젝트 영상은 스스로 월백에 올리고, 셀러들의 수다가 본진. <b>채널 소유 명의는 회의에서 미정</b></div></li>\n    <li><div class="t">11/10 촬영 일정 확보</div><div class="m">수·목은 가능하면 피하고 싶다고 밝혔으나 불가피하면 비울 수 있다고 함. 11/10은 화요일이라 해당 없음</div></li>\n    <li><div class="t">회의 내용 정리해서 공유</div><div class="m">회의 말미에 정리본을 올리기로 함 — 이 페이지</div></li>\n  </ul>\n  </div>\n</div>\n\n<h2>전체 일정 한눈에</h2>\n<div class="ig">\n<svg viewBox="0 0 400 128" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="11월 4일부터 1월 중순까지 단계별 일정">\n  <defs>\n    <linearGradient id="g1" x1="0" x2="1"><stop offset="0" stop-color="#0ea5a4"/><stop offset="1" stop-color="#14b8a6"/></linearGradient>\n    <linearGradient id="g2" x1="0" x2="1"><stop offset="0" stop-color="#3b82f6"/><stop offset="1" stop-color="#6366f1"/></linearGradient>\n    <linearGradient id="g3" x1="0" x2="1"><stop offset="0" stop-color="#f59e0b"/><stop offset="1" stop-color="#f97316"/></linearGradient>\n    <linearGradient id="g4" x1="0" x2="1"><stop offset="0" stop-color="#8b5cf6"/><stop offset="1" stop-color="#ec4899"/></linearGradient>\n  </defs>\n  <rect x="20" y="46" width="29" height="20" rx="5" fill="url(#g1)"/>\n  <rect x="51" y="46" width="44" height="20" rx="5" fill="url(#g2)"/>\n  <rect x="97" y="46" width="63" height="20" rx="5" fill="url(#g3)"/>\n  <rect x="162" y="46" width="218" height="20" rx="5" fill="url(#g4)"/>\n\n  <text x="20" y="40" font-size="9" fill="currentColor">11/4</text>\n  <text x="51" y="40" font-size="9" fill="currentColor">11/10</text>\n  <text x="97" y="40" font-size="9" fill="currentColor">11/19</text>\n  <text x="162" y="40" font-size="9" fill="currentColor">12/1</text>\n  <text x="380" y="40" font-size="9" text-anchor="end" fill="currentColor">1/15</text>\n\n  <line x1="20" y1="44" x2="20" y2="24" stroke="currentColor" stroke-width="1" opacity=".3"/>\n  <line x1="51" y1="44" x2="51" y2="24" stroke="currentColor" stroke-width="1" opacity=".3"/>\n  <line x1="97" y1="44" x2="97" y2="24" stroke="currentColor" stroke-width="1" opacity=".3"/>\n  <line x1="162" y1="44" x2="162" y2="24" stroke="currentColor" stroke-width="1" opacity=".3"/>\n\n  <text x="20" y="18" font-size="8.5" fill="currentColor" opacity=".75">오늘</text>\n  <text x="51" y="18" font-size="8.5" fill="currentColor" opacity=".75">촬영</text>\n  <text x="97" y="18" font-size="8.5" fill="currentColor" opacity=".75">업로드</text>\n  <text x="162" y="18" font-size="8.5" fill="currentColor" opacity=".75">선정 완료</text>\n\n  <text x="20" y="80" font-size="9.5" fill="currentColor">준비</text>\n  <text x="51" y="80" font-size="9.5" fill="currentColor">촬영·편집</text>\n  <text x="97" y="80" font-size="9.5" fill="currentColor">모집 광고</text>\n  <text x="162" y="80" font-size="9.5" fill="currentColor">다마고치 본편 5편 제작</text>\n\n  <text x="20" y="97" font-size="8.5" fill="currentColor" opacity=".65">장소·콘티·섭외</text>\n  <text x="97" y="97" font-size="8.5" fill="currentColor" opacity=".65">11/18~27 집행 예시</text>\n  <text x="162" y="97" font-size="8.5" fill="currentColor" opacity=".65">미팅 → 촬영 → 업로드 반복</text>\n  <text x="20" y="116" font-size="8.5" fill="currentColor" opacity=".55">※ 1안 11/10 기준. 2안(11/16~17)이면 전 구간 6~7일 밀림</text>\n</svg>\n<div class="cap">막대 길이는 실제 기간 비율입니다. 가장 긴 구간은 12월~1월 중순의 본편 제작이지만, 그 구간이 시작되려면 11월 말까지 다마고치 선정이 끝나야 합니다.</div>\n</div>\n\n<h2>채널 구조 — 오늘 가장 큰 결정</h2>\n<div class="ig">\n<svg viewBox="0 0 400 136" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="셀러들의 수다와 스스로 월백 채널 관계">\n  <rect x="8" y="30" width="168" height="62" rx="12" fill="none" stroke="#0ea5a4" stroke-width="1.6"/>\n  <text x="92" y="50" font-size="11" text-anchor="middle" fill="currentColor" font-weight="700">셀러들의 수다</text>\n  <text x="92" y="64" font-size="9" text-anchor="middle" fill="currentColor" opacity=".75">본진 · 구독자 보유</text>\n  <text x="92" y="78" font-size="9" text-anchor="middle" fill="currentColor" opacity=".75">조회 2,000 / 노출 3,000</text>\n\n  <rect x="224" y="30" width="168" height="62" rx="12" fill="none" stroke="#8b5cf6" stroke-width="1.6"/>\n  <text x="308" y="50" font-size="11" text-anchor="middle" fill="currentColor" font-weight="700">스스로 월백</text>\n  <text x="308" y="64" font-size="9" text-anchor="middle" fill="currentColor" opacity=".75">신규 · 다마고치 전용</text>\n  <text x="308" y="78" font-size="9" text-anchor="middle" fill="currentColor" opacity=".75">프로젝트 영상만 업로드</text>\n\n  <line x1="178" y1="61" x2="222" y2="61" stroke="currentColor" stroke-width="1.4" opacity=".55" stroke-dasharray="4 3"/>\n  <text x="200" y="54" font-size="8.5" text-anchor="middle" fill="currentColor" opacity=".8">공동작업자</text>\n  <text x="200" y="76" font-size="8.5" text-anchor="middle" fill="currentColor" opacity=".55">양쪽에 노출</text>\n\n  <text x="200" y="16" font-size="9.5" text-anchor="middle" fill="currentColor" opacity=".8">첫 영상은 광고로 노출을 구매 → CTA 반응이 알고리즘을 만든다</text>\n  <text x="200" y="112" font-size="9" text-anchor="middle" fill="currentColor" opacity=".7">신규 채널 단독 개설은 하지 않음 — 알고리즘이 붙으려면 영상 4편 이상 필요</text>\n  <text x="200" y="128" font-size="8.5" text-anchor="middle" fill="currentColor" opacity=".5">리스크: 들어왔을 때 구독자 수가 적으면 초반 이탈</text>\n</svg>\n</div>\n\n<h2>결정 사항</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:36%">안건</th><th>결론</th></tr></thead>\n    <tbody>\n      <tr><td>신규 채널 단독 개설</td><td><b>하지 않음.</b> 셀러들의 수다를 본진으로, 스스로 월백 채널을 따로 만들어 <b>공동작업자</b>로 연결</td></tr>\n      <tr><td>다마고치 인원</td><td><b>최대 2명.</b> 3명은 변수가 곱으로 늘어 무리라고 판단</td></tr>\n      <tr><td>모집 공고 표기</td><td>인원 수를 공개하지 않고 "적합한 사람만" 선발. 지원자를 늘리기 위함</td></tr>\n      <tr><td>편수</td><td>본편 <b>5편</b> + 모집영상 1편 = 실질 <b>6편</b></td></tr>\n      <tr><td>모집영상 촬영일</td><td><b>1안 11/10(화)</b> · 2안 11/16~17 · <b>11/13(금) 불가</b>(PD 남양주 촬영)</td></tr>\n      <tr><td>모집영상 콘셉트</td><td><b>청문회·압박면접.</b> 빈 공간에 루크가 들어와 당황할 때 면접관들이 들어오는 구성</td></tr>\n      <tr><td>구성작가</td><td><b>쓰지 않음.</b> 내부에서 디벨롭하고 현장에서 연출로 방향만</td></tr>\n      <tr><td>제작 일정 기준</td><td>촬영일 +72시간 내 1차 가편 · 촬영일 +9일 내 업로드</td></tr>\n      <tr><td>다마고치 모집·선정</td><td><b>11월 말까지</b> 1차 모집·선정과 컨택</td></tr>\n      <tr><td>본편 진행</td><td><b>12월 ~ 1월 중순</b> 미팅·촬영·업로드</td></tr>\n      <tr><td>출연자(엑스트라) 비용</td><td>시간당이 아니라 <b>1회차 기준 인당 15만원</b></td></tr>\n      <tr><td>소통 채널</td><td>PD의 오늘 3시 미팅 이후 <b>카톡방</b></td></tr>\n    </tbody>\n  </table>\n  </div>\n</div>\n\n<h2>상세 회의록</h2>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">0. 시작 — 음성 문제와 줌 끊김</h3>\n  <p style="margin:0">12:01 시작. 초반에 민트 음성이 들리지 않아 몇 분 지연됐고 윤호 PD는 조금 늦게 입장. 12:39경 <b>줌 무료 버전 40분 제한</b>으로 방이 종료돼 새 방에서 12:41~12:50 이어서 진행. 녹음이 두 개로 나뉜 이유.</p>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">1. 신규 채널을 팔 것인가 — 가장 길게 다룬 안건</h3>\n  <p style="margin:0 0 10px"><b>민트의 문제 제기.</b> 셀러들의 수다는 구독자 수는 있지만 <b>알고리즘 최적화가 안 돼 있을 확률이 높다</b>고 봄. 그동안 라이브와 강의 운영 위주로 써서 홍보 채널 성격이 아니고, 홈 화면 알고리즘이 타깃 연령·관심사에 맞춰져 있지 않아 보인다는 것.</p>\n  <ul class="list">\n    <li><div class="t">지표 — 셋이 화면을 같이 보며 확인</div><div class="m">최근 영상 조회수 약 <b>2,000</b>, 노출수 약 <b>3,000</b>에서 정체. 마지막 업로드 8일 전. 민트: <b>"알고리즘이 제대로 돌았으면 8일 전 영상이 최소 조회수 1,000은 나와야 한다."</b> 일부공개 영상이 다수고 반응한 사람 대부분이 수강생</div></li>\n    <li><div class="t">채널의 내력 — 루크 설명</div><div class="m">원래 <b>동기부여·명언 채널</b>. 시청자가 30~40대라 주제와 나이대가 맞아 구매. 처음엔 본인 이름으로 브랜딩하려다 방치했고, 강의를 다시 시작하며 강의용으로 돌려 수강생을 넣어둠. "되도 안 되도 된다"</div></li>\n    <li><div class="t">PD 의견 — 처음엔 신규 개설 쪽</div><div class="m">"기존 것에 영향을 받다 보니 아예 성장이 안 될 수도 있다. 잘 되는 것보다 <b>리스크를 생각하면 새로 만드는 게 낫겠다</b>"</div></li>\n    <li><div class="t">민트의 반론 — 광고로 시작하면 차이가 작다</div><div class="m">"어차피 첫 영상은 광고를 돌릴 거고, 그건 <b>노출을 돈 주고 사는 것</b>이다. 신규든 셀수다든 산 노출을 다시 알고리즘으로 뿌리는 격이라, CTA에 반응만 해주면 두 채널 다 크게 상관없을 수 있다." 다만 <b>들어왔는데 구독자가 30명이면 초반 이탈</b>이 날 수 있다는 점은 우려</div></li>\n    <li><div class="t">인베이더 사례</div><div class="m">민트: 인베이더에서 채널을 새로 팠을 때 <b>알고리즘은 바로 타지 않고 영상이 최소 4개는 올라가야 그때부터 움직였다</b>. "너무 늦어버린다"</div></li>\n    <li><div class="t">PD의 절충안</div><div class="m">기존 채널들에 영상을 시차를 두고 올려보고 반응 없으면 비공개 처리하는 <b>테스트</b> 제안. 민트도 "2~3일이면 지표가 나온다"며 동의</div></li>\n    <li><div class="t">최종 결론 — 공동작업자</div><div class="m">PD: "공동작업자로 가면 이 채널에 뭐가 올라오겠구나가 보이니까 <b>서브 채널을 같이 키운다는 느낌</b>으로 가는 게 괜찮겠다."<br>민트 정리: <b>스스로 월백 채널을 만들고 셀러들의 수다에 공동작업자로 걸어 프로젝트 영상을 올린다.</b> 스스로 월백은 다마고치 전용, 셀러들의 수다는 본진으로 두고 루크 퍼스널 브랜딩과 회사 영상을 계속 테스트</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">2. 다마고치 인원 — 3명에서 2명으로</h3>\n  <p style="margin:0 0 10px"><b>PD:</b> 촬영 리소스 기준 <b>3명까지 가능</b>. 3명이면 그룹샷 1명 + 개별 2명, 거기에 루크 마킹까지 <b>최소 3명 인력</b>, 카메라 한 대는 풀샷 거치. 출연 인물은 다마고치 3 + 루크 = 4명.</p>\n  <p style="margin:0 0 10px"><b>민트의 제동.</b> "3명이면 변수가 곱하기로 늘어난다. 가장 이상적인 그림은 <b>전원이 기간 내 목표를 달성하고 그 이후 추이가 달라지는 것</b> — 스스로 월백이면 각자 100만원씩은 벌되 그 이상에서 차등이 나는 구조다. 그런데 루크님은 다른 수강생 케어와 강의 준비도 하셔야 해서 한 명 한 명에 리소스를 다 넣을 수 있을지 모르겠다."</p>\n  <div class="warn"><b>루크 수용.</b> "첫 번째라서 3명은 무리일 수 있겠다. 많아도 2명이어야 할 것 같고, 한 명이면 전담 마크가 가능해서 좋긴 하다. 저도 새로 오픈하는 것도 있고 PD님도 연말이라 일정이 많다고 하셨으니 <b>변수를 크게 만들기보다 많아도 2명으로 제한</b>하는 게 좋겠다."</div>\n  <p style="margin:10px 0 0"><b>PD 동의:</b> "두 명이 가장 좋을 것 같다. 흑백 느낌으로 가도 된다. 다양한 패턴을 보여주는 건 무리다." → <b>모집 시에는 인원을 밝히지 않고</b> 지원자를 많이 받은 뒤 케어 가능한 선에서 결정.</p>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">3. 일정 — 11/10을 1안으로</h3>\n  <ul class="list">\n    <li><div class="t">촬영 전 체크할 세 가지 (민트 정리)</div><div class="m">① 장소 ② 촬영 인력이 그 시간에 올 수 있는지 ③ 출연자 섭외가 그때까지 되는지. 콘티는 이번 주 안에 짜면 되므로 일정과 무관</div></li>\n    <li><div class="t">각자 가능 일자</div><div class="m">루크 — 수·목만 빼주면 되고 불가피하면 비울 수 있음 / 민트 — 전부 가능 / PD — 화·수가 괜찮고 <b>11/10~11 사이</b> 선호. <b>11/13(금)은 남양주 촬영</b>으로 불가</div></li>\n    <li><div class="t">확정</div><div class="m"><b>1안 11/10(화)</b>, 2안 11/16~17. PD가 오늘 3~4시 팀 미팅에서 확인 후 카톡방 공유. "10일로 생각해놓고 미리 전달해도 되겠느냐"는 질문에 민트 동의</div></li>\n    <li><div class="t">제작 리드타임</div><div class="m">PD: 가편만 던지는 건 <b>2~3일이면 충분</b>. 다만 13일 촬영 세팅 때문에 하루는 그쪽에 써야 함. "촬영하고 이틀 안에 1차 가편을 최대한 뽑아보겠다"<br>민트가 기준으로 정리: <b>촬영일 +72시간 내 1차 가편</b>, 피드백 반영 후 업로드까지 <b>촬영일 +9일</b></div></li>\n    <li><div class="t">역산</div><div class="m">11/10 촬영 → <b>11/18~19 업로드</b> → 광고 집행(예: 11/18~27) → <b>11월 말까지 1차 모집·선정과 컨택</b> → <b>12월~1월 중순</b> 본편 미팅·촬영·업로드</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">4. 구성작가를 쓸 것인가 — 쓰지 않기로</h3>\n  <p style="margin:0 0 10px">PD가 주변 구성작가 기용 가능성을 열며 시작. 예능·스케치 코미디·숏폼 시나리오를 쓰던 분들이 있어 "재밌는 호흡"을 만들 수 있지 않을까 하는 취지.</p>\n  <ul class="list">\n    <li><div class="t">비용</div><div class="m"><b>편당 20~30만원</b> 수준. 콘티를 짜주는 대가</div></li>\n    <li><div class="t">민트 우려 1 — 커머스 이해</div><div class="m">"커머스에 대한 이해가 없으면 예능작가 식으로 해도 한계가 있다. <b>1편(모집·홍보 영상)에는 끼는 게 괜찮지만 그 이후 다마고치 프로젝트 영상에는 안 끼는 게 낫다</b>"</div></li>\n    <li><div class="t">우려 2 — 예능처럼 보일 위험</div><div class="m">"구성작가를 껴서 하면 너무 예능 형식으로 보이지 않을까"</div></li>\n    <li><div class="t">PD 최근 이력</div><div class="m">구성작가와 한 최근 작업은 예능이 아니라 <b>공공기관 건</b>(인천 스마트패스 등). 웹예능도 몇 건 있었으나 그 작가와는 연락이 끊긴 지 오래</div></li>\n    <li><div class="t">결론</div><div class="m">PD: "시간도 타이트하니 <b>웬만하면 구성작가를 안 끼는 게 좋겠다.</b> 우리끼리 디벨롭해서 현장에서 방향성만 연출로 잡으면 될 것 같다." 민트도 "우리끼리 고민하면 충분히 나올 수 있다"며 동의</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">5. 모집영상 콘셉트와 출연자</h3>\n  <ul class="list">\n    <li><div class="t">콘셉트 — 청문회 / 압박면접</div><div class="m">"올해 청문회 느낌이었으면 재밌겠다"는 의견에서 출발. 아무것도 없는 빈 공간에 루크가 들어와 당황하고 있을 때 사람들이 들어와 청문회 형식으로 질문하는 그림</div></li>\n    <li><div class="t">출연자 — 면접관 역 4~5명</div><div class="m">PD: "최소 4명은 있어야 할 것 같다." 원하는 이미지나 캐릭터를 미리 모아주면 섭외를 시도해보겠다고 함</div></li>\n    <li><div class="t">캐릭터 설정</div><div class="m">"페르소나가 여러 개일 필요는 없다. <b>그 질문에 대한 대표성만 있으면 된다</b>"</div></li>\n    <li><div class="t">일정 우려</div><div class="m">"10일은 진짜 촉박하다"는 말이 나왔고 16~17일이면 충분하다는 의견. 다만 PD가 "11일도 충분히 가능할 수 있다"고 해 1안을 유지하고 미리 컨택하기로</div></li>\n    <li><div class="t">비용</div><div class="m">"시간당 8~10만원 정도로 보면 되느냐"는 질문에 PD: 시간당보다 <b>하루 1회차 기준</b>이 낫고 <b>인당 15만원</b> 정도. 보통 6~8시간, 길면 12시간 기준. 엑스트라 개념</div></li>\n    <li><div class="t">콘티 분담</div><div class="m">큰 틀과 레퍼런스 샷은 민트·루크 측이 가볍게 만들어 전달 → PD가 받아 살을 붙여 세부 콘티 완성</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">6. 마무리</h3>\n  <p style="margin:0">루크는 "오늘은 청취자였다, 흐름은 다 이해했고 잘 준비하겠다"고 밝힘. 세부 콘티와 로케가 정해지면 다시 논의하기로 하고, PD의 3시 미팅 이후로는 <b>카톡방에서 소통</b>. PD가 별도로 연락드리겠다 했고, 일정이 있을 수 있으니 카톡을 먼저 남겨달라고 요청.</p>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">정해지지 않은 것</h3>\n  <ul class="list">\n    <li><div class="t">촬영 장소</div><div class="m">민트가 오늘 중 알아보기로만 함</div></li>\n    <li><div class="t">11/10 촬영 인력 확보 여부</div><div class="m">PD가 오늘 3~4시 미팅 후 회신. 여기서 1안·2안이 갈림</div></li>\n    <li><div class="t">출연자 4~5명 섭외 가능 여부</div><div class="m">컨택 시작 단계</div></li>\n    <li><div class="t">모집영상 촬영 총비용</div><div class="m">엑스트라 인당 15만원만 정해짐. 촬영 인력 인건비는 별도로 협의 필요</div></li>\n    <li><div class="t">다마고치 본편 5편의 회차별 구성</div><div class="m">기획 미확정</div></li>\n    <li><div class="t">광고 예산</div><div class="m">집행 구간(11/18~27)만 예시로 언급</div></li>\n    <li><div class="t">스스로 월백 채널의 소유 명의</div><div class="m">개설 주체가 회의에서 명시되지 않음 — <b>확인 필요</b></div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 2026-11-04 플라우드 녹음 2건 병합 — "11-04 기획 회의: 유튜브 신규 채널 개설 및 다마고치 프로젝트 일정"(12:01~12:39, 38분, 164세그먼트)과 "[윤호PD님/민트님/루크님] 2차 회의"(12:41~12:50, 9분, 44세그먼트) 전문 ·\n  같은 제목의 "1차 회의" 녹음은 14초짜리 빈 파일이라 제외 ·\n  녹음의 화자 구분이 일부 섞여 있어 발언 귀속은 문맥으로 판단했습니다. 잘못 적힌 부분이 있으면 카톡방에 알려주세요 ·\n  날짜·요일은 2026년 11월 기준 대조(11/10 화 · 11/13 금 · 11/16 월 · 11/17 화 · 11/19 목) ·\n  엑스트라 인당 15만, 구성작가 편당 20~30만은 회의에서 나온 수치 그대로 ·\n  D-day의 시각(촬영 13시 등)은 회의에서 확정되지 않아 가정값이며 날짜만 회의 기준\n</div>\n</div>\n'

# ---------------------------------------------------------------- 회의록 허브
MEETHUB = '<div class="mtg">\n<div class="mnav"><a class="on" href="../meetings/">전체 회의록</a><a href="../min1030/">10/30 3자</a><a href="../min1104/">11/4 3자</a><a href="../min1111/">11/11 3자</a></div>\n\n<div class="hero">\n  <h1>회의록</h1>\n  <div class="sub">스스로 월백 / 다마고치 프로젝트 · 루크 · 민트 · 조윤호 PD</div>\n  <div class="goal">\n    <div><b>수 13시</b><span>정기 회의 (Zoom)</span></div>\n    <div><b>3건</b><span>기록된 회의록</span></div>\n  </div>\n</div>\n\n<h2>다음 정기 회의까지</h2>\n<div class="card">\n  <div class="ddrow"><div class="lab"><b>주간 정기 회의</b><span>매주 수요일 13시 · Zoom · 루크·민트·윤호 PD</span></div><span class="dday" data-due="2026-11-18T13:00:00+09:00"></span></div>\n  <div class="note">줌 무료 버전은 40분에서 끊깁니다. 11/4에도 한 번 끊겨 방을 다시 열었으니, 유료 전환이나 40분 단위로 안건을 끊는 진행을 고려하실 만합니다.</div>\n</div>\n\n<h2>기록된 회의</h2>\n\n<div class="card blue">\n  <div class="hd"><h3>11/11(수) · 3자 정기 회의</h3><span class="tm">13시 · 줌</span></div>\n  <p style="margin:8px 0 10px;font-size:14px">모집영상을 11/9(월) 청문회 콘셉트로 촬영한 뒤 처음 열린 회의입니다. 업로드·광고 날짜를 11/18로 잡고, 다음 주 수요일까지 각자 준비할 것을 나눴습니다.</p>\n  <ul class="list">\n    <li><div class="t">11/13(금) PD 편집·업로드 일정 공유 → 11/18 업로드·유튜브 광고</div></li>\n    <li><div class="t">다마고치 미팅·첫 촬영 11월 말~12월 초</div></li>\n    <li><div class="t">루크: 신규 유튜브 \'0원 다마고치\' · 카카오톡 채널 (다음 주 수요일까지)</div></li>\n    <li><div class="t">민트: 신청서 양식 · 신청자 CRM 관리안 (다음 주 초)</div></li>\n  </ul>\n  <p style="margin:10px 0 0"><a href="../min1111/"><b>11/11 회의록 전체 보기 →</b></a></p>\n</div>\n\n<div class="card">\n  <div class="hd"><h3>11/4(수) · 3자 정기 회의</h3><span class="tm">12:01~12:50 · 47분</span></div>\n  <p style="margin:8px 0 10px;font-size:14px">신규 채널 개설 여부를 가장 길게 다뤘고, 다마고치 인원을 3명에서 2명으로 줄였습니다. 모집영상 촬영일 1안을 11/10으로 잡았습니다.</p>\n  <ul class="list">\n    <li><div class="t">셀러들의 수다를 본진으로, 스스로 월백은 공동작업자로 연결</div></li>\n    <li><div class="t">다마고치 최대 2명 · 모집 시 인원 비공개</div></li>\n    <li><div class="t">촬영 1안 11/10(화) · 2안 11/16~17 · 11/13 불가</div></li>\n    <li><div class="t">구성작가 쓰지 않음 · 엑스트라 인당 15만</div></li>\n  </ul>\n  <p style="margin:10px 0 0"><a href="../min1104/"><b>11/4 회의록 전체 보기 →</b></a></p>\n</div>\n\n<div class="card accent">\n  <div class="hd"><h3>10/30(금) · 3자 기획 미팅</h3><span class="tm">약 112분</span></div>\n  <p style="margin:8px 0 10px;font-size:14px">브랜드와 포맷의 뼈대를 세운 자리입니다. 프로젝트명 \'스스로 월백 리턴즈\', 타깃 40대 초, 5화 구성, 상금 300만, 그리고 1화 압박 면접 콘셉트가 여기서 나왔습니다.</p>\n  <ul class="list">\n    <li><div class="t">1화 = 압박 면접 — 부업에 실패한 사람들이 멘토를 면접</div></li>\n    <li><div class="t">유튜브는 월 순수익 100만원까지만 공개 · 그 위는 강의</div></li>\n    <li><div class="t">상금 총 300만 · 매출 기준 · 광고비 일부를 전환</div></li>\n    <li><div class="t">정기회의 매주 수요일 13시 줌</div></li>\n  </ul>\n  <p style="margin:10px 0 0"><a href="../min1030/"><b>10/30 회의록 전체 보기 →</b></a></p>\n</div>\n\n<div class="src">\n  루크·민트·윤호 PD 3자 회의 녹음을 기준으로 정리했습니다. 빠진 내용이나 잘못 적힌 부분이 있으면 카톡방에 알려주세요.\n</div>\n</div>\n'

# ---------------------------------------------------------------- 10/30 3자 회의록
MIN1030 = '<div class="mtg">\n<div class="mnav"><a href="../meetings/">전체 회의록</a><a class="on" href="../min1030/">10/30 3자</a><a href="../min1104/">11/4 3자</a><a href="../min1111/">11/11 3자</a></div>\n\n<div class="hero">\n  <h1>10/30 회의록</h1>\n  <div class="sub">루크 · 민트 · 조윤호 PD · 2026-10-30(금) · 약 112분 · 스스로 월백 리턴즈 킥오프</div>\n  <div class="goal">\n    <div><b>스스로 월백 리턴즈</b><span>프로젝트명</span></div>\n    <div><b>40대 초</b><span>타깃</span></div>\n    <div><b>5화</b><span>에피소드</span></div>\n    <div><b>300만</b><span>상금 (매출 기준)</span></div>\n  </div>\n</div>\n\n<h2>마감까지 <small>실시간</small></h2>\n<div class="card">\n  <div class="ddrow"><div class="lab"><b>다마고치 모집·선정 완료</b><span>11월 말</span></div><span class="dday" data-due="2026-11-30T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>세일즈 라이브</b><span>1월 20일 · 설 전, 1월 넘기지 않기</span></div><span class="dday" data-due="2027-01-20T20:00:00+09:00"></span></div>\n  <div class="note">촬영·업로드 일정은 11/4 회의에서 다시 잡았습니다. <a href="../min1104/">11/4 회의록</a>을 함께 보십시오.</div>\n</div>\n\n<h2>각자 해야 할 일</h2>\n\n<div class="who pd">\n  <div class="hd2"><b>조윤호 PD</b><span>주말~다음 주 초</span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">다마고치 인원(1/2/3명)을 정하기 위한 촬영 여건·일정 체크 후 회신</div><div class="m">본인 외 촬영 인력 1~2명 확보 가능한지, 지인 출연 후보가 있는지 포함. "이 부분은 제가 조금 더 고민을 해가지고 말씀을 드릴게요"</div></li>\n    <li><div class="t">모집용 숏폼 스토리텔링 구상</div><div class="m">자료가 아무것도 없는 상태에서 무엇을 만들지. "제가 한번 스토리텔링을 좀 한번 해보겠습니다"</div></li>\n    <li><div class="t">기존 채널 2개 지표 확인</div><div class="m">죽은 채널인지 살릴 수 있는 채널인지 판단. 필요하면 테스트 영상 1편 올려 노출도 체크</div></li>\n    <li><div class="t">1화 세부 콘티·연출 구성</div><div class="m">면접 콘셉트, 컨퍼런스룸, 오프닝 샷</div></li>\n    <li><div class="t">채널 이름·방향성 안 공유</div></li>\n  </ul>\n  </div>\n</div>\n\n<div class="who mint">\n  <div class="hd2"><b>민트</b><span>즉시~모집 전</span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">기획안·일정표 공유</div><div class="m">회의 중 화면공유한 초기 채널 운영기획안</div></li>\n    <li><div class="t">면접 질문 1차 정리 후 공유</div><div class="m">"일단 일차적으로 한번 정리해서 같이 공유해드릴 테니까"</div></li>\n    <li><div class="t">퍼널 후단 전체 구상</div><div class="m">마케팅 페이지·DB 수집·CRM·알림톡. "후단은 제가 다 구상을 할 거고 콘텐츠 앞단은 같이 얘기하면서 잡아가면 될 것 같아요"</div></li>\n    <li><div class="t">에피소드 편수와 각 화 내용 채우기</div><div class="m">현재 의도적으로 빈칸. "편수에 들어갈 내용만 짜고 좀 빈칸으로 거의 다 뒀거든요"</div></li>\n    <li><div class="t">구글 광고 운영</div><div class="m">모집 단계</div></li>\n    <li><div class="t">과거 콘티 자료 PD께 전달</div><div class="m">개인캠 촬영 가이드용</div></li>\n    <li><div class="t">정기회의 세팅·단톡방 운영</div></li>\n  </ul>\n  </div>\n</div>\n\n<div class="who luke">\n  <div class="hd2"><b>루크</b><span>즉시</span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">PD·민트를 유튜브 채널 관리자로 추가</div><div class="m">1만명 채널 + 멘토루크 채널. "두 분 다 채널 관리자로 우선 넣어드릴까요?"</div></li>\n    <li><div class="t">채널 지표 화면 공유</div><div class="m">PD가 판단할 수 있도록 유튜브 스튜디오 화면 전달</div></li>\n    <li><div class="t">면접 콘텐츠용 질문 소재 정리</div><div class="m">수강생들이 실제로 가졌던 불만과 날카로운 질문. 민트 1차 정리본에 보강</div></li>\n    <li><div class="t">과거 사진·영상 자료 찾아보기</div><div class="m">기대치는 낮음 — "쿠팡에서 셀카를 찍어본 적도 없어요"</div></li>\n    <li><div class="t">과거 프로젝트 영상 사용 허락 가능 여부 판단</div><div class="m">4년 전 출연자 본인 동의가 필요. 루크 판단은 "반반"</div></li>\n  </ul>\n  </div>\n</div>\n\n<h2>퍼널 구조</h2>\n<div class="ig">\n<svg viewBox="0 0 400 128" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="유튜브에서 세일즈 라이브까지의 퍼널">\n  <rect x="6" y="34" width="68" height="40" rx="9" fill="none" stroke="#0ea5a4" stroke-width="1.5"/>\n  <text x="40" y="52" font-size="9.5" text-anchor="middle" fill="currentColor" font-weight="700">유튜브</text>\n  <text x="40" y="65" font-size="8" text-anchor="middle" fill="currentColor" opacity=".7">영상 5화</text>\n\n  <rect x="88" y="34" width="68" height="40" rx="9" fill="none" stroke="#3b82f6" stroke-width="1.5"/>\n  <text x="122" y="48" font-size="9.5" text-anchor="middle" fill="currentColor" font-weight="700">무료자료</text>\n  <text x="122" y="60" font-size="8" text-anchor="middle" fill="currentColor" opacity=".7">카페에 게시</text>\n  <text x="122" y="70" font-size="8" text-anchor="middle" fill="currentColor" opacity=".7">질문·과제</text>\n\n  <rect x="170" y="34" width="68" height="40" rx="9" fill="none" stroke="#8b5cf6" stroke-width="1.5"/>\n  <text x="204" y="48" font-size="9.5" text-anchor="middle" fill="currentColor" font-weight="700">오픈채팅</text>\n  <text x="204" y="60" font-size="8" text-anchor="middle" fill="currentColor" opacity=".7">진입장벽 낮음</text>\n  <text x="204" y="70" font-size="8" text-anchor="middle" fill="currentColor" opacity=".7">30일 챌린지</text>\n\n  <rect x="252" y="34" width="68" height="40" rx="9" fill="none" stroke="#ec4899" stroke-width="1.5"/>\n  <text x="286" y="48" font-size="9.5" text-anchor="middle" fill="currentColor" font-weight="700">셀러들의</text>\n  <text x="286" y="59" font-size="9.5" text-anchor="middle" fill="currentColor" font-weight="700">수다</text>\n  <text x="286" y="70" font-size="8" text-anchor="middle" fill="currentColor" opacity=".7">비공개 VOD</text>\n\n  <rect x="334" y="34" width="60" height="40" rx="9" fill="#f59e0b" opacity=".18" stroke="#f59e0b" stroke-width="1.5"/>\n  <text x="364" y="52" font-size="9.5" text-anchor="middle" fill="currentColor" font-weight="700">라이브</text>\n  <text x="364" y="65" font-size="8" text-anchor="middle" fill="currentColor" opacity=".7">1/20</text>\n\n  <text x="81" y="57" font-size="11" text-anchor="middle" fill="currentColor" opacity=".45">›</text>\n  <text x="163" y="57" font-size="11" text-anchor="middle" fill="currentColor" opacity=".45">›</text>\n  <text x="245" y="57" font-size="11" text-anchor="middle" fill="currentColor" opacity=".45">›</text>\n  <text x="327" y="57" font-size="11" text-anchor="middle" fill="currentColor" opacity=".45">›</text>\n\n  <text x="200" y="18" font-size="9.5" text-anchor="middle" fill="currentColor" opacity=".8">유튜브는 월 순수익 100만원까지만 공개 · 그 위는 강의에서</text>\n  <text x="200" y="94" font-size="8.5" text-anchor="middle" fill="currentColor" opacity=".6">오픈채팅은 빠르지만 휘발성 · 셀러들의 수다는 락인되지만 설치가 어려움</text>\n  <text x="200" y="110" font-size="8.5" text-anchor="middle" fill="currentColor" opacity=".6">→ 우선 오픈채팅으로 모으고, 비공개 VOD·라이브 정보는 셀러들의 수다로 (확정 전)</text>\n  <text x="200" y="124" font-size="8" text-anchor="middle" fill="currentColor" opacity=".45">라이브는 영상을 본 상태를 전제로 진행 — 제로베이스 라이브와 분리</text>\n</svg>\n</div>\n\n<h2>결정 사항</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:32%">항목</th><th>결론</th></tr></thead>\n    <tbody>\n      <tr><td>프로젝트명</td><td><b>스스로 월백 리턴즈</b> — 4년 전 \'스스로 월백\'의 컴백</td></tr>\n      <tr><td>포맷</td><td><b>다마고치 에피소드형 교육 콘텐츠</b> (순수 다큐·관찰 다큐 배제)</td></tr>\n      <tr><td>에피소드</td><td><b>5화</b> (과거 10화 이상·4개월 호흡은 폐기)</td></tr>\n      <tr><td>다마고치 선발</td><td>기존 제자 재활용 없이 <b>무에서 신규 공개모집</b></td></tr>\n      <tr><td>타깃</td><td><b>40대, 핵심은 40대 초</b> · 5060 주 타깃 제외 · DB 보며 수정</td></tr>\n      <tr><td>페르소나</td><td><b>연령이 아니라 상황.</b> 멘티가 40대일 필요 없음</td></tr>\n      <tr><td>메시지</td><td>"쉽고 빠르게 돈 버는 건 없다 / 따라오면 되게 해준다" · 혼내는 멘토</td></tr>\n      <tr><td>공개 범위</td><td>유튜브 = 도매 사이트만으로 <b>월 순수익 100만원</b>까지 / 강의 = 마진액·ECR</td></tr>\n      <tr><td>1화</td><td><b>압박 면접</b> — 멘토가 피면접자. 면접관은 \'부업에 실패하고 불신을 가진 사람들\'</td></tr>\n      <tr><td>1화 규모</td><td>면접관 <b>8명</b>(배우 섭외) · <b>카메라 3~4대</b> · 외부 컨퍼런스룸 · 제작비 <b>약 100만원</b></td></tr>\n      <tr><td>1화 구성</td><td>하이라이트 → 맥락 10~20초(검정화면+자막) → 본 면접 5분(최대 8분) → 모집 CTA</td></tr>\n      <tr><td>광고 영상</td><td>본편과 <b>분리</b>. 1분 안에 목적 달성 · 5분 이내 · 일부공개로 운용</td></tr>\n      <tr><td>챌린지</td><td><b>30일</b>(100일 폐기) · 출연자뿐 아니라 <b>영상 시청자 전원</b> 참여 가능</td></tr>\n      <tr><td>상금</td><td><b>총 300만원</b> · <b>매출 기준</b>(순익은 검증 불가) · 영상 유입 광고비 일부를 전환</td></tr>\n      <tr><td>광고 매체</td><td><b>구글 중심</b> · 메타는 CPA 악화·계정 정지로 배제</td></tr>\n      <tr><td>일정</td><td>11월 시작 · 모집영상 11월 중순 공개 · 모집 2주 · 12월부터 본편 업로드 · <b>라이브 1/20</b></td></tr>\n      <tr><td>촬영 리듬</td><td><b>주 1회 오프라인</b> + 온라인 멘토링 주 1~2회(화면·얼굴 각각 녹화)</td></tr>\n      <tr><td>정기회의</td><td><b>매주 수요일 오후 1시 줌</b> · 비정기는 단톡방 + 필요시 즉석 줌</td></tr>\n      <tr><td>역할</td><td>퍼널·마케팅 페이지 후단 = <b>민트 단독</b> / 콘텐츠 앞단 = <b>3인 공동</b></td></tr>\n      <tr><td>제작진 노출</td><td>1기에는 <b>영상 비출연</b>. 카페 사업일지·챌린지 참여로만</td></tr>\n      <tr><td>1기 목표</td><td><b>루크 인지도 구축에 집중.</b> 서바이벌·다인 확장은 차기</td></tr>\n      <tr><td>채널명 방향</td><td><b>\'스스로 월백\'</b> 쪽 · \'셀러\' 배제 · \'부업/돈\'은 경쟁 과다로 배제</td></tr>\n    </tbody>\n  </table>\n  </div>\n</div>\n\n<h2>상세 회의록</h2>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">1. 왜 다마고치인가 — 기획 방향</h3>\n  <p style="margin:0 0 10px">민트가 안건을 열었습니다. 4년 전 루크와 함께 \'스스로 월백\'이라는 프로젝트를 유튜브에서 다마고치 에피소드 형식으로 했고, 이번에 채널을 열면서 첫 콘텐츠로 그걸 지금 시기에 맞게 되살리자는 것입니다. 11월부터 시작하는 전제로 초기 채널 운영기획안을 짜 와 화면 공유로 진행했습니다.</p>\n  <div class="warn"><b>순수 다큐 포맷을 배제한 이유.</b> 민트: "카테고리를 전체 다 다루시니까 실제로 들어오신 분들이 <b>그래서 어떤 걸 판다는 건지, 어떤 식으로 한다는 건지 이해를 못 하시기 때문에 결제 전환률이 낮다</b>고 생각했다. 차라리 직접적인 교육 영상 에피소드를 스토리 형식으로 넣어보자."</div>\n  <ul class="list">\n    <li><div class="t">1화 후보 세 가지가 올라왔습니다</div><div class="m">① 4년 전 멘티를 모셔 함께 보는 관찰형 — 본인이 유튜브 출연을 원하지 않아 사실상 제외 ② <b>멘토 역면접형</b> — 다마고치를 뽑는 게 아니라 멘토를 면접 ③ 처음부터 광고 영상. ②와 ③은 포맷이 겹쳐 하루에 함께 촬영 가능</div></li>\n    <li><div class="t">과거 프로젝트는 광고 없이 영상당 조회수 10만 회가 기본이었음</div><div class="m">다만 4개월 호흡에 영상 10개가 넘는 롱폼 구조. 지금은 숏폼 수요가 커지고 인내심이 줄어 <b>5화로 압축</b></div></li>\n    <li><div class="t">기존 제자를 다시 가르치는 방식은 배제</div><div class="m">"이 사람은 원래 제자 중에 한 명"이라는 박탈감 때문에 공감대를 얻기 힘들다는 판단</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">2. 퍼널과 커뮤니티</h3>\n  <p style="margin:0 0 10px">유튜브의 목적은 브랜딩·마케팅이고 결국 DB를 모아야 하므로, 영상을 본 사람에게 자료를 무료로 풀되 그 자료는 카페에 게시해 카페 유입을 만들고 거기서 질문과 과제가 돌게 하는 구조입니다. 챌린지는 출연자뿐 아니라 영상만 보고도 따라할 수 있는 형태로 설계합니다.</p>\n  <ul class="list">\n    <li><div class="t">오픈채팅방 vs 셀러들의 수다</div><div class="m">오픈채팅은 진입장벽이 아주 낮아 빠르게 모이지만 휘발성이 강하고 CRM을 뿌릴 정보가 안 남습니다. 셀러들의 수다는 로그인을 받아 DB가 쌓이고 알림톡·과제·매출·접속 트래킹까지 되는 확실한 락인이지만, <b>민트가 직접 받아보니 설치가 복잡해 어르신들이 다운로드를 잘 못 한다</b>는 문제가 있었습니다</div></li>\n    <li><div class="t">중간안</div><div class="m">처음엔 오픈채팅방으로 전부 몰고, <b>비공개 VOD·라이브 정보는 셀러들의 수다로</b> 넘기는 2단 구조. 퍼널을 한 번 더 거치니 이탈은 크겠지만 자료 아카이빙과 개별 질문이 가능합니다 — <b>확정 전</b></div></li>\n    <li><div class="t">챌린지는 100일에서 30일로</div><div class="m">11월 촬영 시작이면 12월부터 파일이 올라가는데 연말·연초 "새로운 시작" 동기부여와 맞물립니다</div></li>\n    <li><div class="t">광고비는 두 지점</div><div class="m">① 다마고치 모집 때 잠재고객 대상 ② 반응 좋은 영상을 돌려 시청 증폭</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">3. 타깃 — 40대 초로 좁힘</h3>\n  <p style="margin:0 0 10px">PD가 먼저 물었습니다. 기존 플랫폼 강의의 주 타깃은 사실상 시니어였는데 이번에도 같은 층으로 갈 것인지, 실행력이 더 좋은 층으로 갈 것인지. 다마고치 멘티의 연령대가 시청자의 "나도 할 수 있겠다"를 결정할 것 같다는 판단이었습니다.</p>\n  <div class="warn"><b>민트:</b> "제일 좋은 타겟은 40대. 더 좁히면 40대 초다. 그때 되면 <b>지출은 많은데 수입이 한계점에 부딪히는 시점</b>이 딱 온다. 이 삶을 어떻게 뒤바꿀 수 있을지 모르겠다고 정체되는 게 40대 초다."</div>\n  <ul class="list">\n    <li><div class="t">루크도 동의</div><div class="m">"50대·60대 분들은 너무 포기가 빠르기도 하고, 의외로 참여도가 관망하는 관중 느낌이 많다. 저도 가능하면 40대가 맞지 않을까 싶다." 일단 40대로 돌려보고 들어오는 DB를 보며 수정하기로</div></li>\n    <li><div class="t">페르소나는 연령이 아니라 상황</div><div class="m">민트의 전환: 사람들은 페르소나가 같은 사람이 아니라 <b>스토리가 있는 사람</b>에게 이입한다. 4050이 많이 듣는다고 그 연령을 주인공으로 삼았을 때 항상 터지지는 않았고, 극적으로 변할 실행력·동기가 있는 사람을 보여주면 시청자가 자기 아들이나 남편을 떠올린다. PD도 "꼭 그 역할이 나랑 같은 상황이 아니더라도 계속 이입하고 보면서 동화가 되는 것"이라고 동의</div></li>\n    <li><div class="t">시장 인식 — PD</div><div class="m">"다큐·인터뷰 채널 시장도 포화됐고, 결국 찾아오는 사람들은 짧은 시간에 쉽게 돈 버는 방법을 찾는다. 자동화로 누구나 쉽게가 셀링 포인트가 계속 되니까"</div></li>\n    <li><div class="t">그런데 이 프로젝트는 반대로 간다 — 민트</div><div class="m">"제가 이 프로젝트로 추구하는 바는 <b>그런 건 없다</b>예요. 재정 문제를 돌파하려면 따라와라, 따라오면 무조건 되게 해줄게, 대신 쉽지 않을 거다." 라이브에서 사람들은 절대 혼나지 않지만, 멘토니까 <b>잘못했다고 말하고 혼내는</b> 모습을 에피소드 포인트로</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">4. 출연 인원과 상금 — 이 회의의 분기점</h3>\n  <p style="margin:0 0 10px"><b>민트는 1명</b>을 주장했습니다. 많아지면 시선이 분산되고 몰입이 안 되니 다마고치는 한 명으로 두고 주변 인물을 늘리는 방식이 낫다는 것. 리스크로 ① 동시 진행 시 시선 분산 ② 3명으로 시작했는데 중간 이탈하면 콘텐츠가 애매해지는 점을 들었습니다.</p>\n  <p style="margin:0 0 10px"><b>PD는 여러 명</b>을 밀었습니다. 경쟁을 시킬 수 있고 콘텐츠 거리와 갈등이 생기며, 이야기의 재미는 갈등과 해소에 있다는 것. 한 명이 이탈해도 그 자체가 에피소드가 되고 돌아오는 이야기도 가능하니 완전한 리얼리티보다 약간의 연출이 필요한 영역이라고 봤습니다.</p>\n  <div class="warn"><b>PD의 근본 논리:</b> "<b>스마트스토어는 자극적으로 보여줄 게 없는 아이템</b>이다. 대표님 능력 하나로 하루 만에 천만 원, 이런 게 가능한 시장이 아니니 사람 이야기 안에서, 당근과 채찍으로 사람이 변하는 서사로 만들어야 한다."</div>\n  <ul class="list">\n    <li><div class="t">루크의 제안 — 광고비 일부를 상금으로</div><div class="m">"과거 채널은 기존 풀이 있고 후기가 쌓여 궁금증이 있었지만, 지금은 신규 채널에 광고로 사람을 뽑는 상황이라 후킹이 약한 게 사실이다. <b>광고비로 쓰려던 일부를 상금으로 걸자.</b>" 구체안: ① 매주 숙제 1등에게 소액 ② 최종 매출 1등 300만원 ③ 챌린지 참여자(비출연자) 1등 100만원 + 출연<br><b>"이런 류의 다마고치를 비슷하게 하신 분들은 있지만 실제로 상금을 걸어서 해본 적은 없으실 것 같다"</b></div></li>\n    <li><div class="t">PD 동의</div><div class="m">중간 챌린지·숙제에 소정의 상금이 있으면 당장 매출이 없어도 들어오는 돈이 있어 더 열심히 할 수 있다</div></li>\n    <li><div class="t">민트가 받으며 기준 제기</div><div class="m">3명 동시 진행 시 총 상금 300만원, 매출 1등에게. 다만 "매출은 낮은데 순익은 더 높을 수도 있는데 그걸 다 알 수는 없으니" <b>일단 매출 기준</b>으로</div></li>\n    <li><div class="t">과거에 3명을 못 한 이유</div><div class="m">제작팀이 없고 PD 한 분뿐이라 담을 수 없었던 것. <b>제작 여건이 되면 3명도 충분히 가능</b>하다는 게 민트의 정리</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">5. 촬영 여건 — 인원 결정의 실질 변수</h3>\n  <ul class="list">\n    <li><div class="t">PD의 부담</div><div class="m">"캠을 다 각각 따야 되고 편집할 때 복잡하다." 다만 여건이 되면 주변에서 카메라 들고 찍는 걸 좋아하는 사람을 <b>본인 외 1~2명</b> 붙일 수 있고, 공간이 좁으면 별도 공간을 만들어서라도 캠을 늘릴 수 있다고 함. 그들도 생업이 있어 일정 확보 체크 필요</div></li>\n    <li><div class="t">과거 운영 방식 — 루크</div><div class="m">온라인 멘토링 <b>주 1~2회</b>, 촬영은 매주 토요일 멘티가 올라와 진행, 주중 멘토링은 전화·화상으로 하고 녹화를 따로 떴음. <b>기본 원칙은 주 1회 촬영</b></div></li>\n    <li><div class="t">온라인 멘토링 녹화만으로 올라간 프로젝트도 있었음</div><div class="m">화면 녹화 + 멘티가 핸드폰으로 본인 얼굴 따로 녹화, OBS로 컷 전환. 이질감도 없었음. 다만 3명이면 화면을 계속 교체해야 하는 부담</div></li>\n    <li><div class="t">루크의 정리 — 공을 PD에게</div><div class="m">"내용이 감당되시면 저희가 기획을 할 것이고, <b>로드가 걸리실 것 같으면 안전하게 한 명으로</b> 가되 부족한 그림은 요소로 채우는 게 맞다. 되실 것 같으면 3명도 2명도 좋다"</div></li>\n    <li><div class="t">PD의 욕심</div><div class="m">"멘티들의 생업하는 모습까지 다 찍어 몰입을 만들고, 고충과 그만두고 싶어하는 상황을 밀착해 보여주고 싶다. <b>부업에 관심 없는 사람도 \'이 이야기 재밌다\'로 시작할 수 있는 콘텐츠</b>가 되면 좋겠다." 유일한 고민은 "짜놓은 로드맵과 시간 안에 머릿속 그림을 다 담을 수 있는가"</div></li>\n    <li><div class="t">2명 타협안</div><div class="m">민트: 한 명은 PD 지인, 한 명은 공개모집으로 하면 품이 덜 들고 화면도 다양해지며 경쟁 구조와 서로 다른 페르소나가 가능. 3명은 화면이 산만할 수 있지만 2명은 깔끔하고 캠·조명도 적게 듦. PD도 확실히 덜 든다고 인정</div></li>\n  </ul>\n  <div class="note">촬영 협조 능력이 선발 기준에 들어갔습니다. 개인캠으로 찍어야 하는 컷(집에서의 역할, 혼잣말하며 산책, 감정 변화)이 많고, 콘티를 주면 제대로 찍어 보내줘야 하며 감정이 안 실리면 될 때까지 재요청합니다. 과거 멘티도 5·6·7번씩 다시 받았습니다.</div>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">6. 채널 — 신규냐 기존이냐</h3>\n  <p style="margin:0 0 10px">루크가 보유 자산을 공개했습니다. 하나는 <b>구매한 1만명 채널</b>(원래 시니어 대상 동기부여·명언 주제), 하나는 <b>멘토루크 약 300명</b>. 둘 다 크게 활성화돼 있지는 않습니다.</p>\n  <ul class="list">\n    <li><div class="t">PD — 신규 채널의 구조적 어려움</div><div class="m">"알고리즘 형성에 시간이 필요하고 <b>첫 영상이 빵 터지는 경우는 사실상 없다.</b> 딱 하나 있다면 광고다." 콘텐츠는 노출 → 클릭률 전환 → 지속 시청 → 추가 노출 구조라 첫 편 고민이 큼</div></li>\n    <li><div class="t">민트 — 신규도 세팅이 필요</div><div class="m">"신규채널을 만들면 알고리즘을 처음에 설정해줘야 한다. 3~4일 정도는 계속 관련 콘텐츠를 보고 홈화면이 부업·스마트스토어로 세팅돼야 뿌려질 것. <b>진짜 일장일단이 있다</b>"</div></li>\n    <li><div class="t">PD — 먼저 지표를 봐야</div><div class="m">기존 채널이 <b>죽은 채널인지 살릴 수 있는 채널인지</b> 확인이 필요. "1만명인데 노출이 50, 100이면 애매해져 버린다." 유튜브 스튜디오 화면을 받으면 판단이 쉽다고 요청 → 루크가 두 사람을 채널 관리자로 넣기로</div></li>\n    <li><div class="t">민트의 대안 — 공동 게시</div><div class="m">새 채널을 하나 만들고 기존 2개 채널을 포함해 영상을 <b>공동 작업자로 동시 업로드</b>해, 실제 유입과 어느 채널이 알고리즘을 타는지 보고 판별하자는 안</div></li>\n    <li><div class="t">광고 매체</div><div class="m">구글 중심. <b>메타는 요즘 CPA가 너무 안 좋고 정지도 많다</b>는 민트 의견으로 사실상 배제</div></li>\n    <li><div class="t">채널명</div><div class="m">민트: "<b>\'셀러\'라는 말은 웬만하면 다 빼고 싶고, \'부업\'·\'돈\'은 경쟁 채널이 너무 많아 밀릴 것</b>." 그냥 \'스스로 월백\'으로. 루크도 명확해서 좋다고 동의</div></li>\n  </ul>\n  <div class="note">※ 이 안건은 11/4 회의에서 <b>셀러들의 수다를 본진으로, 스스로 월백을 공동작업자로 연결</b>하는 것으로 결론났습니다.</div>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">7. 1화 — 압박 면접 콘텐츠</h3>\n  <p style="margin:0 0 10px">과거 자료 기반 비포애프터가 불가능하다고 정리된 직후, PD가 "아니면 그냥 면접 콘텐츠 하시죠?"로 들어가 이 회의의 최대 산출물이 나왔습니다.</p>\n  <ul class="list">\n    <li><div class="t">내용축 — 의구심을 미리 까기</div><div class="m">민트: "그걸로 돈 잘 벌면서 굳이 왜 다마고치를 하고 왜 알려준다고 하나, 더 쉬운 사업이 많다는데 어떻게 생각하나 — <b>사람들이 댓글로 남길 법한 걸 미리 그냥 까버리는 거죠</b>"</div></li>\n    <li><div class="t">PD의 그림</div><div class="m">정장 입은 루크를 멀리서부터 찍어 들어와 인사받고, 면접인데 "월 얼마 버세요?" 같은 질문부터 시작하는 <b>압박 면접의 역구성</b>. 1화에는 멘티가 없으니 루크 이야기를 재밌게 풀 수 있는 장치</div></li>\n    <li><div class="t">민트의 결정적 명분 — 면접관이 누구인가</div><div class="m"><b>"부업을 하다가 그만뒀던 사람들을 초대한다."</b> "감히 내가 해봤는데 안 되는데, 감히 다시 나한테 부업을 하라고 시킨다고?"로 <b>책임을 묻는</b> 자리이고, 루크가 "내가 한 명은 완전히 되게 만든다는 걸 보여주겠다"로 받는 구조. 단 <b>실제 그런 사람이 오면 안 되고 배우를 섭외</b>, 질문은 제작진이 설계</div></li>\n    <li><div class="t">수위를 올려가는 대사 설계</div><div class="m">"왜 당신에게 다마고치를 받아야 하는가" → 사무실을 보여주면 "그럼 꼭 물건을 사야 돈을 버는 거네요, 자본금이 많이 들겠네요?" → 루크 "월 100까지는 자본금 없이 가능한 방법을 만들었고 알려줄 것" → "그러면 위탁이라 번거롭고 요즘 잘 안 하는데 그게 돈이 되냐?"</div></li>\n    <li><div class="t">루크의 디펜스 소재</div><div class="m">"하루 한 시간도 안 한 사람이 진짜 많다. 사업자등록증을 내라고 했더니 안 내는 분들이 너무 많다" → 민트 "그러면 <b>사업자등록증 내는 날을 라이브로</b> 하죠"로 챌린지 명분까지 연결</div></li>\n    <li><div class="t">오프닝</div><div class="m">텅 빈 컨퍼런스룸, 복도를 걸어 들어오는 부감 샷, "여기 맞아요?" 하는데 가운데 의자 하나. 앉으면 책상들이 옮겨져 둘러싸고 "이제부터 면접 진행하겠습니다" → <b>8명이 동시에 종이를 구겨 던지며 "해명해보세요"</b>. 이 장면을 하이라이트와 썸네일로</div></li>\n    <li><div class="t">마무리</div><div class="m">티키타카가 쌓이다 터지면서 <b>"내가 저거 하겠다"</b> 선언 → "나한테 불신 있는 사람 다 와, 내가 다 알려줄게" → "오늘부터 몇월 몇일까지 신청하세요" 모집 CTA</div></li>\n    <li><div class="t">장소</div><div class="m">사무실 배제 — 자주 보여줄 공간이고 면접 분위기가 안 나며 "공장 느낌"에 찬장이 들어와 개방감이 없음. <b>뜬금없이 넓은 컨퍼런스룸</b>에 루크 혼자 가운데</div></li>\n  </ul>\n  <div class="warn"><b>PD의 평가:</b> "세부 콘티는 짜봐야겠지만 <b>컨셉만으로도 오늘 나온 게 큰 승산</b>이네요." 일반인이 봐도 재밌고 부업에 관심 없던 사람도 함께 볼 수 있는 콘텐츠가 될 것 같다고.<br><b>민트:</b> "이건 광고를 돌려도 괜찮을 것 같아요."</div>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">8. 과거 자료 — 쓸 게 없다</h3>\n  <p style="margin:0 0 10px">PD가 루크의 스마트스토어 시작 전후 영상·사진 자료를 물었습니다. 민트가 먼저 "영상은 없을 것이고 사진도 거의 없다, <b>4년 전에도 없었다</b>"며 숏폼 비포애프터가 안 나온다고 답했습니다.</p>\n  <div class="note">루크: "저는 쿠팡에서 셀카를 한 번도 찍어본 적이 없어요. 그냥 제 일하기만 봤어서." 다른 분들은 찍는데 본인은 정말 먹고 살기만 봤기 때문에 첫 영상이 어려울 수도 있다고 인정. 그래도 한번 찾아보기로.<br><b>민트의 대체 논리:</b> "최근에 <b>강의업계에 대한 불신이라는 공감대</b>가 이미 형성돼 있다. 과거 자료가 없어도 현 시점 공감대만으로 콘텐츠가 충분히 나온다." → 7번 면접 콘텐츠로 연결</div>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">9. 모집 일정과 운영</h3>\n  <ul class="list">\n    <li><div class="t">모집영상</div><div class="m"><b>11월 중순 공개, 모집 2주</b>(최소 1주). 과거엔 일주일만 모집해도 많이 들어왔지만 그땐 구독자가 있었고 이번은 신규라 시간이 더 필요</div></li>\n    <li><div class="t">숏폼</div><div class="m">광고가 많이 필요해지는 만큼 숏폼을 여러 개 만들어야 함. PD가 소재 스토리텔링을 맡기로</div></li>\n    <li><div class="t">과거 콘텐츠 재활용</div><div class="m">\'리턴즈\'라는 이름을 붙인 이유가 여기 있음 — 4년 전 영상을 "예전에 이렇게 진행했는데 이번에 새로 모집한다"는 식으로 쓸 수 있음. <b>단 출연자 본인 허락이 필요하고, 원하지 않을 수 있음</b></div></li>\n    <li><div class="t">정기회의</div><div class="m"><b>매주 수요일 오후 1시 줌</b>으로 고정. 비정기는 단톡방, 필요하면 그때그때 줌</div></li>\n    <li><div class="t">편수와 각 화 내용은 의도적으로 빈칸</div><div class="m">민트: "일부러 편수에 들어갈 내용만 짜고 거의 다 빈칸으로 뒀다" — 셋이 함께 채울 영역</div></li>\n  </ul>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">10. 뒤로 미룬 아이디어</h3>\n  <ul class="list">\n    <li><div class="t">서바이벌 확장 (PD)</div><div class="m">다마고치가 커진 뒤 여러 명을 한 번에 봐주며 서바이벌 예능 느낌으로. 월 순수익이 가장 좋은 사람에게 보상하며 갈등을 만드는 구조</div></li>\n    <li><div class="t">패자부활전 (민트)</div><div class="m">중간에 그만둔 사람 중 사연 있는 사람을 신청받아 후발주자로 다시 뽑고, 1차가 끝난 뒤 실제로 따라했던 사람들 이야기로 재점화</div></li>\n    <li><div class="t">2기가 진짜 (민트)</div><div class="m">"1차는 아카이빙·레퍼런스 쌓기고 <b>진짜는 두 번째</b>다. 2차 다마고치 발표를 라이브에서 하고, 거기 들어온 사람 중 바로 배우고 싶다는 사람에게는 강의 수강 혜택을"</div></li>\n    <li><div class="t">같은 포맷으로 다음 멘토 (민트)</div><div class="m">"멘토 지원하기" 링크를 걸어 강사를 모집하는 창구로. 전 멘토들과 함께 2~3명이 압박 면접을 보는 그림</div></li>\n    <li><div class="t">제작진 출연</div><div class="m">1기에는 영상에 넣지 않고 카페 사업일지로만. 제작팀이 제3자로서 시청자 입장을 대변하는 창구 역할. 영상화는 후속으로</div></li>\n  </ul>\n  <div class="note">PD의 정리: "1기는 어쨌든 대표를 알리는 목적이므로 서바이벌 같은 큰 프로젝트는 뒤로 미루고 <b>집중할 수 있는 부분부터 시작하는 게 가장 좋은 방향</b>." 민트도 동의.</div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">정해지지 않은 것</h3>\n  <ul class="list">\n    <li><div class="t">다마고치 인원 — 1명 / 2명 / 3명</div><div class="m">PD가 촬영 여건·일정 체크 후 회신하기로. <b>11/4 회의에서 최대 2명으로 확정</b></div></li>\n    <li><div class="t">상금 세부 설계</div><div class="m">매주 숙제 1등 소액 / 최종 매출 1등 300만 / 챌린지 참여자 1등 100만 중 무엇을 쓸지, 총 300만의 분배 방식</div></li>\n    <li><div class="t">평가 기준</div><div class="m">매출 vs 순익 — "일단 매출 기준"으로 잠정 처리</div></li>\n    <li><div class="t">채널 선택</div><div class="m">신규 / 1만명 / 멘토루크 / 공동 게시 — <b>11/4 회의에서 결론</b></div></li>\n    <li><div class="t">DB 수집 수단</div><div class="m">오픈채팅만 / 셀러들의 수다 / 문자 CRM / 2단 구조</div></li>\n    <li><div class="t">에피소드 편수와 각 화 내용</div><div class="m">대부분 빈칸</div></li>\n    <li><div class="t">온라인 멘토링 녹화를 영상에 포함할지</div><div class="m">PD 로드 우려로 결론 없이 "그때 가서 정해도 된다"</div></li>\n    <li><div class="t">1화 촬영 장소</div><div class="m">컨퍼런스룸 등 공간 섭외 미정</div></li>\n    <li><div class="t">강의업계 비판 소재를 1화에 쓸지</div><div class="m">"뒷일을 또 모르기 때문에 그렇게 시작할 필요는 없다"며 아껴두는 쪽으로 기울었으나 결론 없음</div></li>\n    <li><div class="t">과거 프로젝트 영상 사용 허락</div><div class="m">출연자 본인 의사 확인 필요. 루크 판단 "반반"</div></li>\n    <li><div class="t">카카오톡 파트너센터 1:1 채팅 활용</div><div class="m">PD가 물었고 답이 이어지지 않음</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  2026-10-30 3자 미팅 녹음(약 112분) 전문 583세그먼트를 모두 읽고 정리했습니다 ·\n  세 사람이 함께 있었던 구간(PD 합류 이후 ~ 퇴장 전)만 담았고, 그 앞뒤의 개별 대화는 제외했습니다 ·\n  녹음의 화자 구분이 일부 섞여 있어 발언 귀속은 문맥으로 판단했습니다 ·\n  일부 고유명사와 숫자는 전사가 불명확해 확인된 것만 적었습니다 ·\n  빠진 내용이나 잘못 적힌 부분이 있으면 카톡방에 알려주세요\n</div>\n</div>\n'

MIN1111 = '<div class="mtg">\n<div class="mnav"><a href="../meetings/">전체 회의록</a><a href="../min1030/">10/30 3자</a><a href="../min1104/">11/4 3자</a><a class="on" href="../min1111/">11/11 3자</a></div>\n\n<div class="hero">\n  <h1>11/11 회의록</h1>\n  <div class="sub">윤호 PD · 민트 · 루크 · 2026-11-11(수) 13시 · 줌 정기 회의 · 스스로 월백 / 다마고치</div>\n  <div class="goal">\n    <div><b>11/9 완료</b><span>모집영상 촬영 (청문회 콘셉트)</span></div>\n    <div><b>11/18(수)</b><span>업로드 · 유튜브 광고 집행</span></div>\n    <div><b>11월 말~12월 초</b><span>다마고치 미팅 · 첫 촬영</span></div>\n    <div><b>1/20</b><span>세일즈 라이브</span></div>\n  </div>\n</div>\n\n<h2>지난 회의 이후</h2>\n<div class="card blue">\n  <p style="margin:0"><b>모집영상은 11/9(월)에 청문회·압박면접 콘셉트로 촬영을 마쳤습니다.</b> 11/4 회의에서 1안으로 잡았던 11/10(화)보다 하루 앞당겨 진행됐습니다. 이번 회의는 편집·업로드 이후 일정과 각자 준비할 것을 정했습니다.</p>\n</div>\n\n<h2>마감까지 <small>실시간</small></h2>\n<div class="card">\n  <div class="ddrow"><div class="lab"><b>편집 일정·업로드 일정 공유</b><span>11/13(금) · 윤호 PD</span></div><span class="dday" data-due="2026-11-13T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>다마고치 신청서 양식 · 신청자 CRM 관리안 공유</b><span>다음 주 초 · 민트</span></div><span class="dday" data-due="2026-11-17T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>신규 유튜브 채널 \'0원 다마고치\' 개설</b><span>다음 주 수요일까지 · 루크</span></div><span class="dday" data-due="2026-11-18T13:00:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>카카오톡 채널(플러스친구) 공유 또는 신규 개설</b><span>다음 주 수요일까지 · 루크</span></div><span class="dday" data-due="2026-11-18T13:00:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>모집영상 업로드 · 유튜브 광고 집행</b><span>11/18 목표</span></div><span class="dday" data-due="2026-11-18T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>다마고치 미팅 · 첫 촬영</b><span>11월 말~12월 초 목표</span></div><span class="dday" data-due="2026-12-04T23:59:00+09:00"></span></div>\n  <div class="ddrow"><div class="lab"><b>세일즈 라이브</b><span>2027-01-20</span></div><span class="dday" data-due="2027-01-20T20:00:00+09:00"></span></div>\n  <div class="note">한국 시간 기준으로 1초마다 다시 계산됩니다. \'다음 주 수요일까지\'는 11/18 정기 회의 시작(13시), \'11월 말~12월 초\'는 12/4(금), 라이브 시각은 20시로 가정한 값입니다. 날짜는 회의 기준입니다.</div>\n</div>\n\n<h2>결정 사항</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:36%">안건</th><th>결론</th></tr></thead>\n    <tbody>\n      <tr><td>편집·업로드 일정</td><td>윤호 PD가 <b>11/13(금)</b>에 편집 일정과 업로드 일정을 공유</td></tr>\n      <tr><td>모집영상 업로드</td><td><b>11/18 업로드 및 유튜브 광고 집행</b>을 목표로 함</td></tr>\n      <tr><td>다마고치 일정</td><td>다마고치 미팅과 첫 촬영은 <b>11월 말~12월 초</b> 목표</td></tr>\n      <tr><td>신규 유튜브 채널</td><td><b>\'0원 다마고치\'</b> 채널을 새로 개설 — 루크, 다음 주 수요일까지 (11/14 개설·관리자 초대 완료). 구조는 11/4 공지대로 셀러들의 수다에 업로드하고 이 채널을 공동작업자로 연결 · 이름은 11/6 카톡에서 \'스스로월100\' → \'0원 다마고치\'로 변경</td></tr>\n      <tr><td>예산 · 모집 목표</td><td>11/4 카톡 공지 기준(제작·광고 예산 · 다마고치 2명 · 지원자 100명 이상 · 유튜브 지원동기 영상 URL 제출)</td></tr>\n      <tr><td>카카오톡 채널</td><td>기존 플러스친구가 있으면 공유, 없으면 신규 개설 — 루크, 다음 주 수요일까지</td></tr>\n      <tr><td>신청서 · CRM</td><td>다마고치 신청서 양식과 신청자 CRM 관리 방법은 민트가 정리해 다음 주 초 공유</td></tr>\n      <tr><td>정산 관련 2건</td><td>윤호 PD 수익 배분과 제작경비 입금 방식은 11/11 카톡방 공지로 확정 — <b>세부 내용은 카톡방 공지를 기준으로</b> 하고 이 페이지에는 싣지 않습니다</td></tr>\n    </tbody>\n  </table>\n  </div>\n</div>\n\n<h2>각자 해야 할 일</h2>\n\n<div class="who pd">\n  <div class="hd2"><b>조윤호 PD</b><span class="dday" data-due="2026-11-13T23:59:00+09:00"></span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">편집 일정 · 업로드 일정 공유 — 11/13(금)</div><div class="m">11/18 업로드 목표에 맞춘 일정</div></li>\n    <li><div class="t">모집영상 편집</div><div class="m">11/9 촬영분. 업로드와 유튜브 광고 집행은 11/18 목표</div></li>\n  </ul>\n  </div>\n</div>\n\n<div class="who mint">\n  <div class="hd2"><b>민트</b><span class="dday" data-due="2026-11-17T23:59:00+09:00"></span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">다마고치 신청서 양식 정리 — 다음 주 초</div><div class="m">"신청서 양식, 신청한 사람 CRM 관리 어떻게 할지 고민해서 담주초에 공유드릴게요"</div></li>\n    <li><div class="t">신청자 CRM 관리 방법 정리 — 다음 주 초</div><div class="m">신청서와 함께 공유</div></li>\n    <li><div class="t">11/18 유튜브 광고 집행</div><div class="m">업로드와 같은 날 목표</div></li>\n  </ul>\n  </div>\n</div>\n\n<div class="who luke">\n  <div class="hd2"><b>루크</b><span class="dday" data-due="2026-11-18T13:00:00+09:00"></span></div>\n  <div class="bd">\n  <ul class="list">\n    <li><div class="t">신규 유튜브 채널 개설 — \'0원 다마고치\' <b>· 11/14 완료</b></div><div class="m">@0원다마고치 개설, 민트·윤호 PD 관리자 초대 완료(11/14 카톡)</div></li>\n    <li><div class="t">카카오톡 채널(플러스친구) 개설 또는 공유</div><div class="m">기존 채널이 있으면 그 채널을 공유, 없으면 신규 개설 — 다음 주 수요일까지</div></li>\n    <li><div class="t">회의 공지 확인</div><div class="m">카톡방 공지 3건에 \'확인\' 답글 완료(11/11 19:03)</div></li>\n  </ul>\n  </div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">아직 정해지지 않은 것</h3>\n  <ul class="list">\n    <li><div class="t">상금 300만의 분배 방식</div><div class="m">10/30에 총 300만·매출 기준까지만 정해짐. 신청서 양식에 들어갈 수 있음</div></li>\n    <li><div class="t">본편 5편의 회차별 구성</div><div class="m">기획 미확정</div></li>\n    <li><div class="t">출연 배우 출연동의서 · 비밀유지각서</div><div class="m">광고에도 쓰는 영상이라 집행 전에 받아 두기로 함(11/7 카톡) — 받았는지 확인 필요</div></li>\n    <li><div class="t">본편 분량</div><div class="m">11/13 PD 공유: 목표 5분을 넘어 약 16분 — 뺄 부분·수정점을 정리해 전달</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 2026-11-11 정기 회의 뒤 민트가 카톡방에 올린 \'회의 내용 중 확인이 필요한 사항\' 공지(15:17)와 요청 2건(16:40 · 16:44), 루크의 확인 답글(19:03) ·\n  모집영상 촬영일(11/9)은 루크 확인 · 회의 녹음 전문은 반영하지 않았습니다 ·\n  날짜·요일은 2026년 11월 기준 대조(11/13 금 · 11/18 수 · 12/4 금) ·\n  빠진 내용이나 잘못 적힌 부분이 있으면 카톡방에 알려주세요\n</div>\n</div>\n'

# ---------------------------------------------------------------- 현금 5일 작전
CASHWEEK = '<div class="hero">\n  <h1>이번 주 — 현금 5일 작전</h1>\n  <div class="sub">2026-11-16(월) ~ 11/21(토) · 11/16 저녁 정정판</div>\n  <div class="goal">\n    <div><b>200만</b><span>지금 손에 (현금 150 + 카드 50)</span></div>\n    <div><b>1,300~1,400만</b><span>메이븐님께 받을 돈 — 말하면 바로</span></div>\n    <div><b>−300만</b><span>21일 민트님 (날짜 확인 필요)</span></div>\n    <div><b>3개월</b><span>원크루 마지막 공지 후</span></div>\n  </div>\n</div>\n\n<div class="card red">\n  <h3 style="margin:0 0 8px">정정 — 돈은 인베이더가 아니라 메이븐님께 있습니다</h3>\n  <p style="margin:0 0 8px">메이븐님은 3,000만을 받으셨고, 루크님 몫 <b>1,300~1,400만</b>이 아직 안 넘어온 상태입니다. "얘기하면 바로 받을 것 같다"고 하셨습니다. <b>그러면 21일 문제는 5분짜리 대화 하나로 끝납니다.</b> 일주일째 이 상태였던 건 메이븐님이 안 준 게 아니라 아직 안 물어본 것입니다.</p>\n  <p style="margin:0">박신우 대표 쪽은 다른 사람들과의 정보 공유로 "월 말까지 해결"로 들리고 있습니다. 그건 그대로 두고 월 말에 확인하면 됩니다.</p>\n</div>\n\n<h2>① 돈의 지도 — 정정판</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:18%">날짜</th><th>항목</th><th>금액</th><th>잔액</th></tr></thead>\n    <tbody>\n      <tr><td>11/16</td><td>현재</td><td></td><td><b>150만</b> + 카드 50</td></tr>\n      <tr><td>이번 주</td><td><b>메이븐님 → 루크 (10월분)</b></td><td>+1,300~1,400만</td><td><b>1,450~1,550만</b></td></tr>\n      <tr><td>11/21?</td><td>민트님 용역비 — 날짜 확인</td><td>−300만</td><td>1,150~1,250만</td></tr>\n      <tr><td>11월 중</td><td>여행 비용</td><td>−? (금액 미정)</td><td></td></tr>\n      <tr><td>11/18~27</td><td>다마고치 모집 광고비</td><td>−? (금액 미정)</td><td></td></tr>\n      <tr><td>11/23~26</td><td>원크루 1~2명 (공지 후 7~10일)</td><td>+? (가격 미정)</td><td></td></tr>\n      <tr><td>12/3</td><td>촬영 인건비</td><td>−250만 이상 (정산서 대기)</td><td></td></tr>\n      <tr><td>11월 말</td><td>박신우 대표 쪽 정산</td><td>+? (무엇인지 확인)</td><td></td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="warn"><b>메이븐님 돈이 들어오면 21일은 해결되지만, 여행비 + 광고비 + 촬영비 250만을 다 넣으면 12월 초에 다시 얇아집니다.</b> 그래서 원크루 공지가 "있으면 좋은 것"이 아니라 12월을 버티는 돈입니다. 여행비와 광고비 금액을 숫자로 넣어야 12/3 잔액이 보입니다 — <b>확인 필요.</b></div>\n  <div class="note">생활비는 루크님 요청대로 이 표에서 뺐습니다.</div>\n</div>\n\n<h2>② 순서 — 바뀐 것</h2>\n<div class="card gold">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:12%">순위</th><th>행동</th><th>효과</th><th>언제</th></tr></thead>\n    <tbody>\n      <tr><td><b>1</b></td><td>메이븐님께 10월분 루크 몫 요청</td><td>+1,300~1,400만 → 21일 해결</td><td><b>오늘</b></td></tr>\n      <tr><td><b>2</b></td><td>원크루 공지 — 사이트 자료를 앞세워서</td><td>7~10일 내 1~2명 → 12월 버팀목</td><td>화~수</td></tr>\n      <tr><td><b>3</b></td><td>PD님께 촬영비 정산서 요청</td><td>12/3 숫자 확정</td><td>내일</td></tr>\n      <tr><td><b>4</b></td><td>민트님 지급일 정확히 확인</td><td>21일인지 20일인지</td><td>내일</td></tr>\n      <tr><td>5</td><td>박신우 대표 월말분 — 무엇이 얼마인지</td><td>12월 그림</td><td>월말 전</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">앞서 제안한 \'1:1 소싱 진단 30만\' 즉시 상품은 메이븐님 돈이 들어오면 급하지 않습니다. 다만 <b>원크루 공지 안에 사다리로 넣는 건</b> 여전히 유효합니다 — 아래 ③.</div>\n</div>\n\n<h2>③ 원크루 공지 — 3개월 공백을 자산으로</h2>\n<div class="card accent">\n  <p style="margin:0 0 10px">그냥 "원크루 모집합니다"를 올리면 3개월 전과 같은 결과입니다. 이번에 다른 건 <b>사이트에 무료 자료와 라이브가 쌓여 있다</b>는 것입니다. 그걸 앞세우십시오.</p>\n  <ul class="list">\n    <li><div class="t">구조 — 자료 먼저, 모집은 뒤에</div><div class="m">공지의 제목과 첫 줄은 "원크루 사이트에 쌓인 무료 자료·라이브 n개 공개"입니다. 모집은 그 글의 마지막 문단입니다. 3,000명 중 지금 당장 원크루를 살 사람은 1~2명이지만, 무료 자료를 볼 사람은 수백 명이고 <b>그 수백 명이 사이트에 들어와야 1~2명이 나옵니다</b></div></li>\n    <li><div class="t">3개월 공백을 숨기지 말고 쓰기</div><div class="m">"3개월 동안 공지를 안 했던 이유"가 곧 콘텐츠입니다 — 그동안 사이트를 만들고 자료를 쌓았다는 것. 공백이 아니라 준비 기간으로 읽히게</div></li>\n    <li><div class="t">사다리 — 무료 자료 → 소액 → 원크루</div><div class="m">무료 자료를 본 사람 중 원크루까지는 못 가지만 뭔가는 하고 싶은 사람에게 <b>1:1 소싱 진단(30만 선)</b>을 중간 단에 둡니다. 원크루 가격과 충돌하지 않는 소액 단품이라 기존 크루원 불만도 없고, 이게 2~3건이면 원크루 0명이어도 12월 초 60~90만이 생깁니다. 넣을지는 루크님 판단</div></li>\n    <li><div class="t">인원 제한을 숫자로</div><div class="m">"이번 달 2명"처럼. 3개월 만의 공지에 마감이 없으면 미루는 사람이 안 움직입니다</div></li>\n    <li><div class="t">채널</div><div class="m">카톡 1,000명 → 카페 → 사이트. 공지는 카톡과 카페에 같은 날, 사이트가 착지점</div></li>\n  </ul>\n  <div class="warn"><b>광고는 돌리지 마십시오.</b> 원크루 광고에 돈을 쓰면 12/3 촬영비와 다마고치 광고비가 같은 지갑에서 나갑니다. 이번 공지는 <b>기존 3,000명에게만</b>, 비용 0으로.</div>\n</div>\n\n<h2>④ 판단을 위해 보내주실 것</h2>\n<div class="card">\n  <p style="margin:0 0 10px">사이트 화면을 연결해 주신다고 하셨습니다. 이것들이 보이면 공지 문구와 타이밍을 숫자로 정할 수 있습니다.</p>\n  <ul class="list">\n    <li><div class="t">사이트 통계</div><div class="m">최근 30일 방문자 · 페이지별 조회 · 유입 경로(카톡/카페/검색/직접) · 무료 자료 중 가장 많이 본 것 3개</div></li>\n    <li><div class="t">원크루 상품 정보</div><div class="m">가격 · 구성 · 기간 · 현재 크루원 수. 가격이 있어야 12/3 잔액이 계산됩니다</div></li>\n    <li><div class="t">지난 공지 기록</div><div class="m">3개월 전 공지 날짜 · 그때 몇 명이 며칠 만에 들어왔는지. 이번 예측의 근거</div></li>\n    <li><div class="t">사이트에 쌓인 자료 목록</div><div class="m">무료 자료·라이브 제목과 개수. 공지 첫 줄에 들어갈 숫자</div></li>\n  </ul>\n  <div class="note">보내주시면 공지문 초안(카톡용·카페용)을 바로 씁니다.</div>\n</div>\n\n<h2>⑤ 메이븐님께 — 오늘</h2>\n<div class="card">\n  <p style="margin:0 0 10px">부탁이 아닙니다. 들어온 돈의 정산입니다. 같은 사무실에 계시니 말로 하시면 됩니다. 한 문장이면 충분합니다.</p>\n  <div class="emph">"메이븐님, 10월분 제 몫 1,300 정도 이번 주 안에 정리해주실 수 있을까요? 21일에 민트님 정산이 있어서요."</div>\n  <div class="note">금액을 먼저 말하는 게 중요합니다. "얼마나 되죠?"로 열면 계산이 다시 시작됩니다. 루크님이 생각하는 숫자를 먼저 놓고 거기서 맞추십시오.</div>\n</div>\n\n<h2>⑥ 이번 주 하지 않을 것</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">원크루 유료 광고</div><div class="m">기존 3,000명에게만. 비용 0</div></li>\n    <li><div class="t">새 프로그램·사이트 개발</div><div class="m">원크루 사이트는 이미 준비됐다고 하셨으니, 새로 만드는 게 아니라 있는 걸 여는 겁니다</div></li>\n    <li><div class="t">민트님께 지연 얘기</div><div class="m">루크님 판단대로 안 합니다. 메이븐님 돈이 들어오면 할 이유도 없습니다</div></li>\n    <li><div class="t">카드 50만 먼저 쓰기</div><div class="m">메이븐님 돈이 들어오기 전까지는 바닥으로 둡니다</div></li>\n  </ul>\n</div>\n\n<h2>⑦ 요일별</h2>\n<div class="card accent">\n  <ul class="list">\n    <li><div class="t">월 (오늘)</div><div class="m">① 메이븐님께 10월분 요청 ② 사이트 통계·원크루 정보 전달</div></li>\n    <li><div class="t">화</div><div class="m">① PD님께 정산서 요청 ② 민트님 지급일 확인 ③ 공지문 초안 확정</div></li>\n    <li><div class="t">수</div><div class="m">① 원크루 공지 — 카톡·카페 동시 ② 정기회의 13시 ③ 메이븐님 입금 확인</div></li>\n    <li><div class="t">목·금</div><div class="m">공지 반응 응대 · 소싱 진단 신청 있으면 일정 잡기</div></li>\n    <li><div class="t">토 (21일)</div><div class="m">민트님 300만 지급 — 메이븐님 돈으로</div></li>\n  </ul>\n</div>\n\n<h2>⑧ 솔직한 한마디</h2>\n<div class="card red">\n  <p style="margin:0 0 10px">이번 주는 생각보다 괜찮습니다. 메이븐님 돈이 들어오면 21일은 끝이고 원크루가 12월을 받칩니다. <b>그런데 같은 패턴이 두 번 보입니다</b> — 메이븐님께 일주일 동안 안 물어본 것, 박신우 대표에게 안 물어본 것. 둘 다 "말하면 될 것"을 안 말해서 현금 위기가 됐습니다. 돈을 받는 대화를 미루는 습관이 이 사업에서 가장 비싼 습관입니다.</p>\n  <p style="margin:0">그리고 여행비·광고비·촬영비가 같은 달에 같은 지갑에서 나갑니다. 셋 다 하실 수 있지만, <b>셋의 금액을 지금 숫자로 적어두지 않으면 12/3에 또 이 페이지를 만들게 됩니다.</b></p>\n</div>\n\n<div class="card">\n  <h3 style="margin:0 0 8px">확인 필요</h3>\n  <ul class="list">\n    <li><div class="t">메이븐님 10월분 정확한 금액</div><div class="m">1,300~1,400만 — 3,000만의 40%면 1,200만. 어느 숫자가 맞는지</div></li>\n    <li><div class="t">박신우 대표 월말분이 무엇인지</div><div class="m">메이븐님이 받은 3,000만과 별개인지, 루크님 6기 몫인지</div></li>\n    <li><div class="t">여행 비용 금액</div></li>\n    <li><div class="t">다마고치 모집 광고비 예산</div></li>\n    <li><div class="t">원크루 가격·구성</div></li>\n    <li><div class="t">민트님 지급일</div><div class="m">21일인지 20일인지</div></li>\n    <li><div class="t">촬영 인건비 확정액</div><div class="m">PD님 정산서</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 루크님 진술 11/16 저녁 정정분(메이븐님 3,000만 수령 · 루크 몫 1,300~1,400만 미정산 · 박신우 월말 해결 · 생활비 제외 · 민트 연기·공유 안 함 · PD 정산 약 3주 · 원크루 과거 공지 후 7~10일 내 1~2명 · 마지막 공지 약 3개월 전 · 사이트 무료 자료 축적) ·\n  금액 중 \'?\'는 루크님이 숫자를 주시면 채움 ·\n  소싱 진단 30만은 가정값\n</div>\n'

# ---------------------------------------------------------------- 원크루 이번 주 2명
OCPUSH = '<div class="hero">\n  <h1>원크루 — 이번 주 2명, 데이터로 본 길</h1>\n  <div class="sub">11/15 관심도 리포트(9/26~11/15, 7주) 전수 확인 · 공지가 아니라 1:1이 먼저입니다</div>\n  <div class="goal">\n    <div><b>63명</b><span>원크루 화면을 본 회원</span></div>\n    <div><b>12명</b><span>지금 연락하면 좋은 분</span></div>\n    <div><b>9번</b><span>상담창 "값이 얼마?"</span></div>\n    <div><b>0회</b><span>11/10주 원크루 열람</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">결론 먼저</h3>\n  <p style="margin:0 0 10px"><b>이번 주 2명은 "공지"가 아니라 "답장"에서 나옵니다.</b> 7주 동안 63명이 원크루 소개를 봤고, 그중 5명은 10~34분을 읽었고, 9명은 상담창에 "값이 얼마인지만 알려달라"고 직접 썼습니다. <b>이미 손을 든 사람이 있는데 아무도 답을 안 받았습니다.</b> 공지는 식은 사람 100명에게 다시 말을 거는 일이고, 1:1은 뜨거운 12명에게 값을 말해주는 일입니다. 순서는 1:1 → 공지입니다.</p>\n  <p style="margin:0"><b>냉정한 한 줄:</b> 11/10 주간 원크루 열람 0회. 소개 화면이 어디에도 안 걸려 있어서 아무도 못 찾아옵니다. "원크루 사이트가 준비됐다"와 "누가 보고 있다"는 다른 말입니다. 지금은 후자가 0입니다.</p>\n</div>\n\n<h2>① 관심은 언제 있었나 — 추석특강 주간, 그 뒤엔 없음</h2>\n<div class="card">\n  <svg viewBox="0 0 400 190" style="width:100%;height:auto;display:block" role="img" aria-label="주별 원크루 열람 횟수">\n    <g font-size="11" fill="currentColor">\n      <text x="2" y="14">9/22</text><rect x="48" y="5" width="170" height="12" fill="var(--f2)"/><text x="398" y="15" text-anchor="end">43</text>\n      <text x="2" y="36">9/29</text><rect x="48" y="27" width="300" height="12" fill="var(--f4)"/><text x="398" y="37" text-anchor="end">76</text>\n      <text x="2" y="58">10/6</text><rect x="48" y="49" width="87" height="12" fill="var(--f2)"/><text x="398" y="59" text-anchor="end">22</text>\n      <text x="2" y="80">10/13</text><rect x="48" y="71" width="24" height="12" fill="var(--f1)"/><text x="398" y="81" text-anchor="end">6</text>\n      <text x="2" y="102">10/20</text><rect x="48" y="93" width="32" height="12" fill="var(--f1)"/><text x="398" y="103" text-anchor="end">8</text>\n      <text x="2" y="124">10/27</text><rect x="48" y="115" width="51" height="12" fill="var(--f1)"/><text x="398" y="125" text-anchor="end">13</text>\n      <text x="2" y="146">11/3</text><rect x="48" y="137" width="43" height="12" fill="var(--f1)"/><text x="398" y="147" text-anchor="end">11</text>\n      <text x="2" y="168">11/10</text><rect x="48" y="159" width="2" height="12" fill="var(--f1)"/><text x="398" y="169" text-anchor="end">0</text>\n      <text x="48" y="186" font-size="9" opacity=".7">주별 원크루 소개 화면 열람 횟수 (일십백천은 같은 기간 15·39·7·4·2·7·5·1)</text>\n    </g>\n  </svg>\n  <div class="note">9/29 주 76회가 정점. <b>강의가 돌 때만 관심이 생기고, 강의가 끝나면 0으로 떨어집니다.</b> 루크 6기가 지금 강의 중이라 이번 주가 마지막 자연 유입 구간입니다. 어디서 왔나: 추석특강 목록 37 · 마이페이지 37 → 강의 듣다가 "다음 단계"로 눌러본 분들이 40%. 본 다음: 31번은 그냥 나감, 나머지는 강의로 복귀. <b>신청으로 이어지는 길이 화면에 없습니다.</b></div>\n</div>\n\n<h2>② 사람들은 어디서 멈추고, 어디를 안 보나</h2>\n<div class="card">\n  <svg viewBox="0 0 400 230" style="width:100%;height:auto;display:block" role="img" aria-label="구간별 평균 체류 초">\n    <g font-size="10" fill="currentColor">\n      <text x="2" y="14">같이 합니다</text><rect x="92" y="5" width="260" height="11" fill="var(--f4)"/><text x="398" y="14" text-anchor="end">161초</text>\n      <text x="2" y="36">멘토루크 소개</text><rect x="92" y="27" width="118" height="11" fill="var(--f3)"/><text x="398" y="36" text-anchor="end">73초</text>\n      <text x="2" y="58">왜 혼자면 멈추나</text><rect x="92" y="49" width="116" height="11" fill="var(--f3)"/><text x="398" y="58" text-anchor="end">72초</text>\n      <text x="2" y="80">프리미엄 등급 사례</text><rect x="92" y="71" width="19" height="11" fill="var(--f2)"/><text x="398" y="80" text-anchor="end">12초</text>\n      <text x="2" y="102">많이 물어보는 것</text><rect x="92" y="93" width="18" height="11" fill="var(--f2)"/><text x="398" y="102" text-anchor="end">11초</text>\n      <text x="2" y="124">구성 (이만큼 드림)</text><rect x="92" y="115" width="16" height="11" fill="var(--f2)"/><text x="398" y="124" text-anchor="end">10초</text>\n      <text x="2" y="146">이런 분께 맞습니다</text><rect x="92" y="137" width="8" height="11" fill="var(--f1)"/><text x="398" y="146" text-anchor="end">5초</text>\n      <text x="2" y="168">이번이 마지막</text><rect x="92" y="159" width="6" height="11" fill="var(--f1)"/><text x="398" y="168" text-anchor="end">4초</text>\n      <text x="2" y="190">값 (다섯 칸)</text><rect x="92" y="181" width="2" height="11" fill="var(--f1)"/><text x="398" y="190" text-anchor="end">1초</text>\n      <text x="92" y="222" font-size="9" opacity=".7">한 번 열 때 그 구간이 화면에 보인 평균 초 · 끝까지 내린 비율 25% (23/92)</text>\n    </g>\n  </svg>\n  <div class="warn"><b>값 구간 체류 1초. 도달률 24%.</b> 4명 중 3명은 값이 나오기 전에 나갑니다. 그래서 상담창에 "값이 얼마인지만"이 9번 들어왔습니다. 반대로 거기까지 내려간 사람은 "많이 물어보는 것" 구간에서 58%가 20초 넘게 멈춥니다 — <b>결정에 필요한 정보가 너무 아래에 있을 뿐, 보면 읽습니다.</b></div>\n  <div class="note">주제별 주의 점유율: 함께 실행 46% · 신뢰 23% · 문제 공감 19% · 값·조건 6% · 신청 방법 3% · 나에게 맞나 1%. 사람들은 원크루를 "강의"가 아니라 <b>"옆에서 같이 해주는 사람"</b>으로 읽습니다. 공지 문구도 그 단어로 써야 합니다.</div>\n</div>\n\n<h2>③ 이번 주 순서 — 1:1이 먼저, 공지는 그 다음</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:18%">언제</th><th>무엇</th><th style="width:30%">왜</th></tr></thead>\n    <tbody>\n      <tr><td><b>월 밤</b></td><td>"지금" 5명에게 1:1 카톡. <b>첫 줄에 값을 적어서</b> 보냄</td><td>5명 중 2명은 직접 값을 물었고, 3명은 10~34분 읽음. 가장 뜨거운 순</td></tr>\n      <tr><td><b>화</b></td><td>"이번 주" 7명에게 같은 문구. 6기 2명(매일 접속 중)은 강의 안내와 함께</td><td>6기 강의가 끝나면 이분들도 식음</td></tr>\n      <tr><td><b>화~수</b></td><td>원크루 소개 화면 수정 3건 (④)</td><td>공지 전에 고쳐야 공지 유입이 안 샘</td></tr>\n      <tr><td><b>수 저녁</b></td><td>카톡방·카페 공지 (자료 공개 제목 + 마지막 문단 모집)</td><td>식은 100명에게는 "새 자료"가 명분</td></tr>\n      <tr><td><b>6기 마지막 강의</b></td><td>끝나기 5분 전 원크루 한 장</td><td>관심이 강의 중에만 생겼다는 게 7주 데이터</td></tr>\n      <tr><td><b>목~금</b></td><td>답 온 분만 10분 통화 → 결제 안내</td><td>21일 민트님 300만 전에 입금 1건이 목표</td></tr>\n    </tbody>\n  </table>\n  </div>\n</div>\n\n<h2>④ 원크루 소개 화면 — 고칠 것 3가지 (리포트 근거)</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">1. 값 또는 값 단추를 "같이 합니다" 바로 아래로</div><div class="m">지금은 맨 아래(도달 24%, 체류 1초). 값을 화면에 적을 수 없다면 "값은 1분 상담에서 바로 알려드려요 → 카톡" 단추라도 위로. 상담창 질문 9번의 절반이 사라집니다</div></li>\n    <li><div class="t">2. 순서를 "같이 합니다 → 많이 묻는 것(값) → 이만큼 드립니다 → 신청"으로</div><div class="m">멘토루크 소개는 76%가 보지만 중앙값 8초로 지나감. 아래로 내려도 됩니다</div></li>\n    <li><div class="t">3. 화면 끝에 "값 묻기 · 상담 잡기" 단추</div><div class="m">본 다음 31번이 그냥 나감. 나가는 자리에 문이 없습니다</div></li>\n  </ul>\n  <div class="warn"><b>주의:</b> 이 리포트는 <b>giantstoolbox.com 안의 원크루 소개 화면</b> 데이터입니다. 별도 사이트(luke-onecrew.vercel.app)는 집계 대상이 아니라서 거기 관심도는 모릅니다. 두 화면이 따로 있으면 유입이 갈립니다 — <b>공지에는 한 주소만</b> 쓰십시오. 어느 쪽으로 모을지 확인 필요.</div>\n</div>\n\n<h2>⑤ 1:1 첫 문구 — 리포트 문구를 현금 상황에 맞게 고침</h2>\n<div class="card">\n  <div class="note" style="margin:0 0 10px">리포트는 "값은 상담에서"라고 했지만, 이번 주는 상담 한 번이 하루를 먹습니다. <b>값을 첫 줄에 적으십시오.</b> 값을 묻는 사람에게 "상담 오세요"는 한 번 더 밀어내는 말입니다.</div>\n  <div class="emph" style="white-space:pre-wrap">〔이름〕님, 멘토루크입니다.\n원크루 소개를 꼼꼼히 봐주신 것 같아 먼저 연락드려요. 많이들 "값이 얼마냐"부터 물어보셔서 그것부터 말씀드리면 — <b>〔값, 확인 필요〕</b>입니다.\n\n원크루는 강의가 아니라 옆에서 같이 하는 자리라, 지금 하시는 것과 목표 금액만 한두 줄 알려주시면 원크루가 맞는지, 아직 혼자 해도 되는지 솔직하게 말씀드릴게요. 이번 달은 〔n〕명까지만 받습니다.</div>\n  <div class="note" style="margin:10px 0 0">상담창에서 "1:1 관리 프로그램이 있었던 것 같은데"라고 물은 분(뷰셀 2기)은 다른 문구 — 마감된 1:1 모집을 찾다가 놓친 분이라 "그 모집은 끝났지만 같은 역할을 하는 원크루가 있다"로 시작. 이름은 관리자 화면에만 있고 이 페이지에는 적지 않았습니다.</div>\n</div>\n\n<h2>⑥ 공지문 (수요일) — 제목은 자료, 모집은 마지막 문단</h2>\n<div class="card">\n  <div class="emph" style="white-space:pre-wrap">[자료] 혼자 하면 왜 늘 같은 자리에서 멈추는지 — 하반기 신규 회원이 프리미엄 등급까지 간 과정을 정리했습니다\n\n지난 7주 동안 원크루 소개를 60명 넘게 보셨는데, 가장 오래 읽으신 부분이 "말만 하는 게 아니라 이런 걸 같이 합니다"였습니다. 그래서 그 부분을 자료로 풀었습니다. 〔자료 링크 — 비회원 공개〕\n\n하반기에 합류한 분이 네이버 스토어 프리미엄 등급이 됐고, 지난달 판매 금액은 6,278만원입니다. 혼자 했으면 어디서 멈췄을지도 같이 적었습니다.\n\n원크루는 11월에 〔n〕명만 더 받습니다. 값은 〔값〕이고, 맞는지 아닌지는 카톡으로 한두 줄 주시면 솔직하게 말씀드립니다. 〔카톡 링크〕</div>\n  <div class="note" style="margin:10px 0 0">6,278만원·프리미엄 등급은 원크루 사이트에 이미 적힌 문장 그대로. 〔n〕·〔값〕·〔자료 링크〕는 루크님이 채울 칸. 광고는 돌리지 마십시오 — 7주 데이터에서 유입의 40%가 강의·마이페이지였고, 외부 유입은 "처음 들어온 화면" 18회뿐입니다.</div>\n</div>\n\n<h2>⑦ 솔직한 한계</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">12명 중 몇 명이 답할지는 모릅니다</div><div class="m">가장 오래 읽은 분(34분)도 "고민 중"이지 "결제 직전"이 아닙니다. 이번 주 2명은 가능하지만 보장은 아닙니다. 그래서 메이븐님 1,300만 요청이 여전히 1순위입니다</div></li>\n    <li><div class="t">원크루 값을 제가 모릅니다</div><div class="m">문구의 〔값〕 칸이 비어 있습니다. 값 없이 보내면 리포트가 지적한 똑같은 실패를 반복합니다</div></li>\n    <li><div class="t">"지금" 5명 중 2명은 한 달 넘게 안 들어옴</div><div class="m">10/3, 10/19가 마지막 접속. 이분들은 답이 늦거나 안 올 수 있습니다. 최근 2주 매일 오는 분(6기 2명, 미니쌤 2기 1명)이 실제로는 더 빠릅니다</div></li>\n    <li><div class="t">공지 기대치는 리포트가 아니라 루크님 경험치</div><div class="m">"공지 후 7~10일 내 1~2명"은 지난 공지 기억이고, 이번엔 3개월 공백 뒤라 더 낮을 수 있습니다</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · giantstoolbox.com 관리자 리포트 "원크루·일십백천 관심 보고서" (2026-09-26 ~ 11-15, 7주; 원크루 읽기 기록 92건·일십백천 32건·상담창 질문·접속 기록) 2026-11-16 18:30 직접 열람 ·\n  주별 열람·구간 체류 초·주제 점유율·12명 명단은 리포트 수치 그대로 · 회원 이름은 이 페이지에 싣지 않음 ·\n  6,278만원·프리미엄 등급 문장은 luke-onecrew.vercel.app/about 원문 · 원크루 값·이번 달 정원·자료 링크는 확인 필요\n</div>\n'

# ---------------------------------------------------------------- 오늘 11/17
TODAY1117 = '<div class="hero">\n  <h1>오늘 — 11/17 (화)</h1>\n  <div class="sub">순서대로. 위 3개는 오후 6시 전에 끝나야 내일이 있습니다</div>\n  <div class="goal">\n    <div><b>1통</b><span>메이븐님 한 문장</span></div>\n    <div><b>8통</b><span>원크루 1:1 카톡</span></div>\n    <div><b>2통</b><span>PD·민트 금액 확인</span></div>\n    <div><b><span class="dday" data-due="2026-11-21T00:00:00+09:00"></span></b><span>민트님 300만</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">지금 12시 25분입니다. 어제 월요일 1:1은 안 나갔습니다</h3>\n  <p style="margin:0">계획보다 하루 밀렸을 뿐 망한 건 아닙니다. 다만 오늘은 "준비"가 아니라 "보내기"만 하는 날입니다. 화면 수정·공지문 다듬기는 오늘 하지 마십시오. <b>보내면 답이 오고, 답이 와야 돈이 됩니다.</b></p>\n</div>\n\n<h2>① 13:00까지 — 메이븐님께 한 문장</h2>\n<div class="card red">\n  <div class="emph" style="white-space:pre-wrap">메이븐님, 10월 강의비 중 제 몫 1,300만 원 정도를 이번 주 안에 받을 수 있을까요? 21일에 나갈 돈이 있어서요. 정확한 금액은 메이븐님 정산표 기준으로 맞추겠습니다.</div>\n  <div class="note" style="margin:10px 0 0">금액을 "1,300~1,400"으로 흐리지 말고 한 숫자로. 메이븐님이 3,000만을 받았다는 건 이미 아시니 설명 불필요. <b>이게 이번 주 현금의 80%입니다.</b> 원크루 8통보다 이 1통이 먼저입니다.</div>\n</div>\n\n<h2>② 13:30까지 — 원크루 값·정원 두 숫자 정하기 (10분)</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">값 — 하나로</div><div class="m">"다섯 칸(무료~평생)" 중 이번 주 팔 것 하나만. 이번 주는 메뉴가 아니라 한 접시입니다</div></li>\n    <li><div class="t">정원 — 숫자로</div><div class="m">"11월 n명". 2나 3. 사실이어야 합니다 — 이번 주 받을 수 있는 인원이 정원입니다</div></li>\n  </ul>\n  <div class="warn">이 두 숫자 없이 카톡을 보내면 어제 리포트가 보여준 9번의 "값이 얼마예요?"를 10번째로 만드는 겁니다. 정하고 나서 보내십시오.</div>\n</div>\n\n<h2>③ 14:00~16:00 — 1:1 카톡 8통 (오늘 전부)</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:12%">순서</th><th>누구 (리포트 ⑪ 기준)</th><th style="width:34%">왜 이 순서</th></tr></thead>\n    <tbody>\n      <tr><td><b>1</b></td><td>미니쌤 2기 · 원크루 34분 읽고 끝까지, 11/13 접속</td><td>가장 뜨겁고 살아 있음</td></tr>\n      <tr><td><b>2</b></td><td>루크 6기 · 8.4분 끝까지, 최근 2주 6일 접속</td><td>강의 중 — 이번 주 지나면 식음</td></tr>\n      <tr><td><b>3</b></td><td>루크 6기 · 최근 2주 10일 접속, "많이 묻는 것" 구간 멈춤</td><td>매일 오는 분</td></tr>\n      <tr><td><b>4</b></td><td>뷰셀 3기 · 11/11 하루 6번 열어 18.9분</td><td>고민 중 신호</td></tr>\n      <tr><td><b>5</b></td><td>루크 3기 · 10.3분 끝까지, 7주 중 27일 접속</td><td>충성도 최고</td></tr>\n      <tr><td><b>6</b></td><td>뷰셀 1기 · 상담창 "값이 얼마인지만" 직접 질문</td><td>마지막 접속 10/19 — 답 늦을 수 있음</td></tr>\n      <tr><td><b>7</b></td><td>뷰셀 2기 · 상담창 "1:1 관리 있었던 것 같은데"</td><td>문구 ② 사용 · 마지막 10/03</td></tr>\n      <tr><td><b>8</b></td><td>뷰셀 1기 · 원크루 6번, 일십백천 끝까지</td><td>일십백천 쪽일 수 있음 — 둘 다 열어두고 물음</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">이름은 giantstoolbox 관리자 리포트 ⑪에 있습니다. 문구는 <a href="../onecrew-push/">원크루 페이지 ⑤</a> — 〔값〕〔n〕만 채우면 됩니다. 한 통에 3분, 8통 30분. <b>보내고 나서 답을 기다리며 다른 걸 하십시오. 답은 저녁에 옵니다.</b></div>\n</div>\n\n<h2>④ 16:00~17:00 — 금액 확인 2통</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">조윤호 PD님 — 촬영비 정산 금액·날짜</div><div class="m">"이번 촬영 인건비 정산 금액과 희망 지급일 알려주세요. 12월 초로 맞추려고 합니다." 숫자를 받아야 12/3 계획이 섭니다</div></li>\n    <li><div class="t">민트님 — 300만 지급일</div><div class="m">20일인지 21일인지만. 연기 요청 아님. 하루 차이가 메이븐님 입금 타이밍과 겹칩니다</div></li>\n  </ul>\n</div>\n\n<h2>⑤ 저녁 — 답 온 사람만</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">답 온 분 → 10분 통화 제안, 통화 끝에 결제 안내</div><div class="m">설명 금지. "지금 뭐 하시고 목표 얼마세요" 한 질문 → 맞으면 바로 계좌</div></li>\n    <li><div class="t">답 없는 분 → 목요일 한 번 더, 그 뒤 안 함</div><div class="m">세 번째는 없습니다</div></li>\n    <li><div class="t">저한테 보고</div><div class="m">"메이븐 답 / 8통 중 답 n / PD 금액 / 민트 날짜" 네 줄이면 내일 아침 공지문·화면 수정을 바로 올립니다</div></li>\n  </ul>\n</div>\n\n<h2>오늘 하지 않을 것</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">원크루 소개 화면 수정</div><div class="m">내일(수) 오전. 오늘 고치면 보내는 걸 못 합니다</div></li>\n    <li><div class="t">공지문 다듬기</div><div class="m">수요일 저녁 공지. 빈칸은 오늘 정한 값·정원으로 제가 채웁니다</div></li>\n    <li><div class="t">광고, 새 자료 제작, 사이트 두 개 통합 고민</div><div class="m">이번 주 밖</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 11/15 관심도 리포트(giantstoolbox 관리자, 11/16 열람) ⑪ 12명 명단과 접속 기록 · <a href="../cash-week/">현금 5일 작전</a> 돈의 지도 · 11/16 루크님 구두 보고(메이븐 1,300~1,400 미수, 민트 300만 20~21일, 촬영비 250만+ 미확정) ·\n  카톡 순서는 리포트 점수에 "최근 2주 접속일"을 더해 제가 다시 매김 · 값·정원·PD 금액·민트 날짜는 확인 필요\n</div>\n'

# ---------------------------------------------------------------- 원크루 5일 작전
OC5 = '<div class="hero">\n  <h1>원크루 5일 작전 — 이벤트로 2~3명</h1>\n  <div class="sub">11/17(화) 정오 → 11/22(일) 밤 마감 · 이벤트는 수단, 결제가 목적</div>\n  <div class="goal">\n    <div><b>2~3명</b><span>일요일까지 결제</span></div>\n    <div><b>목 20:00</b><span>라이브 특강 (제안)</span></div>\n    <div><b>8통</b><span>오늘 1:1 — 이벤트 초대로 바꿈</span></div>\n    <div><b><span class="dday" data-due="2026-11-22T23:59:00+09:00"></span></b><span>마감</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">작전 자체는 맞습니다. 세 군데가 틀렸습니다</h3>\n  <p style="margin:0 0 10px"><b>맞는 점:</b> 7주 데이터가 "관심은 강의가 돌 때만 생긴다"고 했습니다. 지금 강의가 없으니 하나 만들어서 관심을 만들겠다는 건 정확히 데이터가 시키는 일입니다. 이벤트 안에서 원크루를 보여주는 것도 리포트의 "강의 마지막 5분" 처방 그대로입니다.</p>\n  <p style="margin:0 0 6px"><b>틀린 점 1 — "스무스하게 소개"가 목표면 또 실패합니다.</b> 7주 동안 63명이 봤고 9명이 값을 물었는데 아무도 결제하지 않은 이유가 "스무스함"입니다. 값·정원·마감이 없는 소개는 이번에도 "값이 얼마예요?"로 끝납니다. 이벤트 안의 원크루는 <b>부드럽게 꺼내서 딱딱하게 닫아야</b> 합니다 — 값 한 줄, 정원 한 숫자, 일요일 밤.</p>\n  <p style="margin:0 0 6px"><b>틀린 점 2 — 뜨거운 12명을 이벤트에 섞으면 식습니다.</b> 그분들은 이미 소개를 10~34분 읽었습니다. 특강은 처음 보는 사람용이고, 이분들은 오늘 1:1입니다. 다만 1:1 첫 줄을 "값"에서 "초대"로 바꾸면 훨씬 자연스럽습니다 — 아래 ④.</p>\n  <p style="margin:0"><b>틀린 점 3 — 2~3명이면 재정이 해소된다는 계산을 저는 못 합니다.</b> 원크루 값을 모릅니다. 값이 300만이면 2~3명은 600~900만이고 맞는 말입니다. 100만이면 아닙니다. <b>값을 알려주시면 이 페이지 전체를 숫자로 다시 씁니다.</b></p>\n</div>\n\n<h2>① 왜 이 이벤트인가 — 데이터가 고른 주제</h2>\n<div class="card">\n  <p style="margin:0 0 10px">리포트에서 사람들이 멈춘 곳은 두 군데였습니다: "말만 하는 게 아니라 이런 걸 같이 합니다"(161초, 점유 46%)와 "혼자 하면 왜 늘 같은 자리에서 멈출까요"(72초, 마우스 2,909초). 그리고 "프리미엄 등급 사례"는 82%가 보지만 12초에 지나갔습니다 — <b>결과는 믿는데 과정을 못 봤다</b>는 뜻입니다.</p>\n  <div class="emph"><b>특강 제목(안):</b> 혼자 하면 왜 늘 같은 자리에서 멈추나 — 하반기에 들어온 분이 프리미엄 등급까지 간 8주, 매주 뭘 같이 했는지 그대로 보여드립니다</div>\n  <div class="note" style="margin:10px 0 0">팁 강의가 아니라 <b>사례 복기</b>입니다. 60분: 사례 과정 35분(매주 같이 한 일 → 혼자였으면 멈췄을 지점 표시) · 참석자 질문 10분 · 원크루 10분(값·정원·마감) · 마지막 5분 "지금 하시는 것과 목표 금액 두 줄 보내주시면 맞는지 말씀드립니다". 6,278만원·프리미엄 등급은 사이트에 이미 적힌 사실이니 그대로 씁니다. 사례 당사자 동의는 확인 필요.</div>\n</div>\n\n<h2>② 깔때기 — 솔직한 기대치</h2>\n<div class="card">\n  <svg viewBox="0 0 400 150" style="width:100%;height:auto;display:block" role="img" aria-label="이벤트 깔때기 추정">\n    <g font-size="11" fill="currentColor">\n      <text x="2" y="14">공지 도달</text><rect x="80" y="4" width="270" height="13" fill="var(--f1)"/><text x="398" y="15" text-anchor="end">~1,000</text>\n      <text x="2" y="40">신청</text><rect x="80" y="30" width="54" height="13" fill="var(--f2)"/><text x="398" y="41" text-anchor="end">30~60</text>\n      <text x="2" y="66">참석</text><rect x="80" y="56" width="27" height="13" fill="var(--f3)"/><text x="398" y="67" text-anchor="end">15~30</text>\n      <text x="2" y="92">두 줄 상담</text><rect x="80" y="82" width="10" height="13" fill="var(--f4)"/><text x="398" y="93" text-anchor="end">5~8</text>\n      <text x="2" y="118">결제</text><rect x="80" y="108" width="4" height="13" fill="var(--f4)"/><text x="398" y="119" text-anchor="end">1~3</text>\n      <text x="80" y="144" font-size="9" opacity=".7">+ 별도 트랙: 뜨거운 12명 1:1 → 결제 0~2 · 두 트랙 합쳐 2~3명이 목표</text>\n    </g>\n  </svg>\n  <div class="warn"><b>이 숫자는 데이터가 아니라 제 가정입니다.</b> 카톡 1,000명·카페에 공지했을 때 지난 특강 신청·참석이 몇 명이었는지 루크님 기록이 있으면 그 숫자로 바꿔야 합니다 — <b>확인 필요.</b> 7주 데이터로 확실한 건 하나뿐입니다: 강의 주간(9/29)에 원크루 소개 열람이 76회였고 그 주에 상담 질문이 들어왔다는 것.</div>\n</div>\n\n<h2>③ 5일 일정</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:16%">날</th><th>할 것</th><th style="width:28%">끝났다는 기준</th></tr></thead>\n    <tbody>\n      <tr><td><b>화 (오늘)</b></td><td>13:30 값·정원·일시 세 가지 확정 → 14:00 1:1 8통 (초대형, ④) → 16:00 특강 공지 카톡방·카페 (⑤) → 저녁 PD·민트 금액 확인</td><td>공지 올라감 + 8통 발송</td></tr>\n      <tr><td><b>수</b></td><td>오전 원크루 소개 화면 3곳 수정 (⑥) · 특강 자료 = 사례 8주 타임라인 1장 · 오후 신청자에게 "두 줄 질문" 미리 받기 · 공지 2차 (마이페이지 배너·카페 상단)</td><td>신청 20명 넘김</td></tr>\n      <tr><td><b>목</b></td><td>20:00 라이브 60분 · 끝나고 30분 안에 참석자 전원에게 녹화 링크 + 원크루 값·정원·마감 한 장</td><td>두 줄 보낸 사람 5명</td></tr>\n      <tr><td><b>금</b></td><td>두 줄 보낸 분 10분 통화 (하루 최대 6명) · 통화 끝에 계좌 · 미참석 신청자에게 녹화 + 마감 안내 · <span style="opacity:.7">메이븐님 건은 이날 판단</span></td><td>결제 1명</td></tr>\n      <tr><td><b>토</b></td><td>어제 못 한 통화 · "일요일 밤 마감" 1회 공지 · 1:1 12명 중 무응답자 마지막 1회</td><td>결제 2명</td></tr>\n      <tr><td><b>일</b></td><td>오전 마지막 상담 · 23:59 마감 · 마감 후 더 받지 않음</td><td>결제 2~3명, 결과 보고 4줄</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">목요일이 아니라 금요일 저녁 라이브로 하면 공지 기간이 하루 늘지만 상담·결제 기간이 하루 줄어듭니다. <b>돈이 급하면 목요일</b>입니다. 결정은 루크님.</div>\n</div>\n\n<h2>④ 오늘 1:1 8통 — 첫 줄을 "초대"로</h2>\n<div class="card">\n  <div class="note" style="margin:0 0 10px">어제 문구는 첫 줄이 값이었습니다. 이벤트가 생겼으니 첫 줄은 초대, 둘째 줄이 값입니다. 값은 빠지지 않습니다.</div>\n  <div class="emph" style="white-space:pre-wrap">〔이름〕님, 멘토루크입니다.\n원크루 소개를 꼼꼼히 봐주신 것 같아서 먼저 연락드려요. 목요일 저녁 8시에 하반기 들어온 분이 프리미엄 등급까지 간 8주를 그대로 보여드리는 라이브를 하는데, 자리 하나 빼놨습니다.\n\n그리고 많이 물어보시는 것부터 — 원크루는 <b>〔값〕</b>이고 이번 달은 <b>〔n〕명</b>까지만 받습니다. 라이브 전에라도 지금 하시는 것과 목표 금액 두 줄 주시면, 원크루가 맞는지 아직 혼자 해도 되는지 솔직하게 말씀드릴게요.</div>\n  <div class="note" style="margin:10px 0 0">뷔셀 2기 "1:1 관리 있었던 것 같은데" 질문자는 둘째 문단을 "그때 보신 1:1 모집은 끝났지만 같은 역할을 하는 게 원크루입니다"로. 순서는 <a href="../today-1117/">오늘 페이지 ③</a> 그대로.</div>\n</div>\n\n<h2>⑤ 특강 공지 (오늘 16:00) — 제목은 자료, 원크루는 한 줄</h2>\n<div class="card">\n  <div class="emph" style="white-space:pre-wrap">[목요일 저녁 8시 라이브] 혼자 하면 왜 늘 같은 자리에서 멈추나 — 하반기 신규가 프리미엄 등급까지 간 8주를 그대로 보여드립니다\n\n지난 두 달 동안 가장 많이 받은 질문이 "뭘 해야 하는지는 아는데 왜 안 움직여지냐"였습니다. 그래서 설명 대신 한 분의 8주를 그대로 복기하려고 합니다. 하반기에 들어오셔서 네이버 스토어 프리미엄 등급이 됐고, 지난달 판매 금액이 6,278만원인 분입니다. 매주 뭘 같이 했고, 혼자였으면 어디서 멈췄을지 표시해 드립니다.\n\n〔11/19 목 20:00 · 60분 · 줌/유튜브 링크〕 신청은 이 글에 "참석" 댓글 또는 〔신청 링크〕.\n\n라이브 끝에 원크루 11월 모집(〔n〕명)도 짧게 안내합니다. 관심 없으시면 그 전에 나가셔도 됩니다.</div>\n  <div class="note" style="margin:10px 0 0">마지막 문단이 핵심입니다. 숨기면 "낚였다"는 느낌이 들고, 숨기지 않으면 오히려 신뢰가 됩니다. 광고 집행 없음 — 7주 데이터에서 외부 유입은 18회뿐이었습니다.</div>\n</div>\n\n<h2>⑥ 사이트 — 두 개를 어떻게 쓸까</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:30%">화면</th><th>이번 주 역할</th><th style="width:30%">고칠 것</th></tr></thead>\n    <tbody>\n      <tr><td><b>giantstoolbox 원크루 소개</b><br><span style="opacity:.7">회원 로그인 · 읽기 기록 추적됨</span></td><td>라이브 후 "자세히 보기" 링크는 여기로. 누가 다시 읽는지 리포트로 보여서 금·토 2차 1:1 명단이 나옵니다</td><td>값(또는 값 단추)을 "같이 합니다" 아래로 · 끝에 "두 줄 보내기" 단추 · 멘토 소개는 아래로. <b>수정 권한이 메이븐님 쪽인지 확인 필요</b></td></tr>\n      <tr><td><b>luke-onecrew.vercel.app</b><br><span style="opacity:.7">비회원 /about·/strategy만 공개</span></td><td>특강 자료·사례 타임라인을 비회원 공개로 올려 공지의 "자료" 명분으로. 외부(카톡 1,000명 중 비회원)용</td><td>홈에 6,278만·프리미엄 문장 + "두 줄 보내기" 카톡 단추 · 자료 2~3개 비회원 공개 · "11월 n명" 한 줄</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="warn">공지에는 <b>한 주소만</b> 적습니다. 회원 공지(마이페이지·카페)는 giantstoolbox, 외부 카톡 공지는 vercel. 같은 글에 둘을 적으면 유입이 갈리고 추적이 깨집니다. vercel 수정은 저장소 이름과 푸시 권한을 주시면 수요일 오전에 제가 합니다.</div>\n</div>\n\n<h2>⑦ 메이븐님 — 한 가지만</h2>\n<div class="card">\n  <p style="margin:0 0 10px">부채감을 키우고 대표자의 여유를 보이려는 판단, 이해했고 따릅니다. 새벽에 이미 말씀하셨으니 모르시진 않습니다.</p>\n  <p style="margin:0"><b>다만 부채감은 기억 속에서만 자랍니다.</b> "까먹을 수도 있다"고 하신 그 지점이 작전의 구멍입니다. 금요일에 담담하게 한 줄 — "정산표 나오면 제 몫 알려주세요" — 은 여유를 깨지 않으면서 기억을 살려둡니다. 조르는 것과 적어두는 것은 다릅니다. 그 한 줄을 금요일에 보낼지는 금요일 결제 결과 보고 정하시면 됩니다.</p>\n</div>\n\n<h2>⑧ 이 작전이 실패하는 방식 — 미리 적어둡니다</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">특강이 상품이 됨</div><div class="m">사람들이 특강에 만족하고 나감. 막는 법: 사례 복기에서 "혼자였으면 여기서 멈춤" 표시를 3번 이상, 그 지점이 원크루가 하는 일임을 말이 아니라 사례로 보임</div></li>\n    <li><div class="t">값을 끝까지 안 말함</div><div class="m">"상담에서 알려드려요"로 또 미룸. 7주의 실패 그대로. 라이브 10분 안에 값·정원·마감 세 가지를 화면에 띄움</div></li>\n    <li><div class="t">준비에 수요일을 다 씀</div><div class="m">자료는 타임라인 1장. 슬라이드 20장 만들면 공지 2차·신청자 응대를 못 함</div></li>\n    <li><div class="t">일요일에 마감을 안 함</div><div class="m">"한 분만 더"는 다음 마감의 신뢰를 깹니다. 23:59에 닫고, 못 들어온 분은 6기 종강 때</div></li>\n    <li><div class="t">참석 10명 미만</div><div class="m">그러면 라이브는 하되 결제 기대는 12명 1:1로 옮김. 목요일 오후에 신청 15명 미만이면 저한테 알려주시면 금·토 계획을 1:1 중심으로 다시 짭니다</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 11/15 관심도 리포트(giantstoolbox 관리자, 11/16 열람): 구간 체류 초·주제 점유율·주별 열람·상담창 질문 · luke-onecrew.vercel.app /about (11/16 열람): 6,278만원·프리미엄 등급 문장, 비회원 공개 범위 · 11/17 루크님 구두: 이번 주 버틸 수 있음, 메이븐 요청 후순위, 이벤트 기반 모집 희망 ·\n  깔때기 숫자는 제 가정(루크님 지난 특강 기록으로 교체 필요) · 원크루 값·정원·라이브 일시·사례 당사자 동의·giantstoolbox 수정 권한·vercel 저장소는 확인 필요\n</div>\n'

# ---------------------------------------------------------------- 오늘 11/18
TODAY1118 = '<div class="hero">\n  <h1>오늘 — 11/18 (수)</h1>\n  <div class="sub">어제 0건. 이번 주 현금은 이제 1:1 열두 명에서만 나오고, 그 창도 오늘 닫힙니다</div>\n  <div class="goal">\n    <div><b>2개</b><span>값 · 정원 (아직 없음)</span></div>\n    <div><b>12통</b><span>1:1 — 오늘 전부</span></div>\n    <div><b>1건</b><span>자료 공지 (사이트 재방문)</span></div>\n    <div><b><span class="dday" data-due="2026-11-20T00:00:00+09:00"></span></b><span>민트님 300만 (20일 기준)</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">먼저 숫자 하나</h3>\n  <p style="margin:0 0 10px">화요일에 보냈으면 오늘 답이 오고 금요일에 결제가 났을 겁니다. 오늘 보내면 답은 목·금, 통화는 금·토, 결제는 빨라야 토요일입니다. <b>21일 전 입금은 이제 "가능"이 아니라 "운"입니다.</b> 그래서 오늘은 두 가지가 같이 갑니다: 1:1은 보내고, 메이븐님 한 줄은 금요일이 아니라 <b>오늘 저녁</b>으로 당기시길 권합니다. 부채감 작전은 이해하지만, 작전은 이틀을 잃었고 민트님 지급일은 안 움직였습니다.</p>\n  <p style="margin:0">결정은 루크님 겁니다. 다만 "금요일에 보낸다"는 어제 계획이고, 어제는 없어졌습니다.</p>\n</div>\n\n<h2>① 지금 — 값과 정원 (5분)</h2>\n<div class="card red">\n  <p style="margin:0 0 8px">사흘째 같은 칸이 비어 있습니다. 완벽한 값이 아니라 <b>오늘 보낼 수 있는 값</b>입니다. 다섯 칸 중 하나, 정원 2 또는 3.</p>\n  <div class="note">저한테 두 숫자만 보내시면 아래 ②의 열두 통을 10분 안에 완성해서 드립니다. 이 칸이 비어 있으면 오늘도 0건입니다.</div>\n</div>\n\n<h2>② 13:00~15:00 — 1:1 열두 통 (어제 8통 + 나머지 4통, 한 번에)</h2>\n<div class="card">\n  <div class="emph" style="white-space:pre-wrap">〔이름〕님, 멘토루크입니다.\n원크루 소개를 꼼꼼히 봐주신 것 같아 먼저 연락드려요. 다음 주 월요일 저녁에 컨설팅 받는 분들이 어디서 막혔고 뭘 같이 풀었는지 그대로 보여드리는 라이브를 합니다. 자리 하나 빼놨습니다.\n\n그리고 많이 물어보시는 것부터 — 원크루는 <b>〔값〕</b>이고 이번 달은 <b>〔n〕명</b>까지만 받습니다. 전용 사이트에 자료도 올려뒀어요. 〔링크〕\n지금 하시는 것과 목표 금액 두 줄만 주시면, 원크루가 맞는지 아직 혼자 해도 되는지 솔직하게 말씀드릴게요.</div>\n  <div class="note" style="margin:10px 0 0">순서는 <a href="../today-1117/">어제 페이지 ③</a>. 뷔셀 2기 "1:1 관리" 질문자는 둘째 문단 첫 줄을 "그때 보신 1:1 모집은 끝났지만 같은 역할을 하는 게 원크루입니다"로. 이름은 giantstoolbox 관리자 리포트 ⑪. <b>열두 통 전부 오늘.</b> 8통/4통으로 나눌 여유가 없어졌습니다.</div>\n</div>\n\n<h2>③ 16:00 — 자료 공지 1회 (카톡방·카페)</h2>\n<div class="card">\n  <div class="emph" style="white-space:pre-wrap">[자료] 컨설팅 받는 분 중 이런 분이 있습니다 — 파이프 하나에서 셋으로\n\n하반기에 합류한 분이 네이버 스토어 프리미엄 등급이 됐고, 지난달 판매 금액은 6,278만원입니다. 어디서 막혔고 매주 뭘 같이 했는지를 정리했습니다. 〔전용 사이트 링크〕\n\n다음 주 월요일 저녁에 이런 사례들을 라이브로 풀어드립니다. 일정은 금요일 라이브에서 말씀드릴게요.</div>\n  <div class="note" style="margin:10px 0 0">원크루 값·모집은 이 공지에 없습니다. 이건 사이트로 다시 들어가게 만드는 공지입니다. 값은 사이트 안에서 봅니다. 6,278만·프리미엄 등급은 사이트 원문 그대로.</div>\n</div>\n\n<h2>④ 17:00 — 전용 사이트에 값 넣기 (루크님 직접, 30분)</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">"원크루에 오면 수익 파이프 두 개 더" 바로 아래에 값 한 줄</div><div class="m">정가표 역할. 값이 먼저 나오면 안 되고, 얻는 것 아래에</div></li>\n    <li><div class="t">그 아래 "맞는지는 두 줄 상담으로 → 카톡" 단추</div><div class="m">지금 CTA는 "합류 상담 신청"인데, 두 줄 보내기로 바꾸면 문턱이 낮아집니다</div></li>\n    <li><div class="t">자료 1개 비회원 공개</div><div class="m">③ 공지의 링크가 로그인 벽에 막히면 공지가 헛돕니다</div></li>\n  </ul>\n  <div class="warn">저장소 이름과 푸시 권한을 주시면 제가 합니다. 안 주시면 오늘은 루크님이 직접 하셔야 하고, ③ 공지는 사이트 수정 뒤에 올려야 합니다. 순서: ④ → ③.</div>\n</div>\n\n<h2>⑤ 저녁 — 세 통</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">메이븐님 — 권고: 오늘</div><div class="m">"정산표 나오면 제 몫 알려주세요. 21일에 나갈 돈이 있어서요." 조르는 문장 아님. 적어두는 문장</div></li>\n    <li><div class="t">조윤호 PD — 촬영비 금액·지급일</div><div class="m">사흘째 미확인. 12/3 계획이 숫자 없이 떠 있음</div></li>\n    <li><div class="t">민트님 — 20일 vs 21일</div><div class="m">하루 차이가 이제 전부입니다</div></li>\n  </ul>\n</div>\n\n<h2>⑥ 금요일 라이브 — 오늘 정할 것 하나</h2>\n<div class="card">\n  <p style="margin:0">마지막 5분에 원크루 한 장과 월요일 라이브 예고. 금요일 라이브 주제를 알려주시면 그 5분 대본을 써드립니다. 7주 데이터가 "관심은 강의 마지막에 생긴다"고 했고, 금요일이 이번 주 유일한 강의입니다.</p>\n</div>\n\n<h2>오늘 하지 않을 것</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">월요일 라이브 자료 만들기</div><div class="m">목·금에. 오늘 만들면 1:1을 또 못 보냅니다</div></li>\n    <li><div class="t">값 고민</div><div class="m">5분. 이번 달 값이고, 다음 달에 바꿔도 됩니다</div></li>\n    <li><div class="t">저렴한 상품 설계</div><div class="m">다다음 주</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 11/17 작전 조정(목 특강 취소, 월 라이브, 저렴한 출구 다다음 주) · 11/15 관심도 리포트 12명 · 11/16 구두: 민트 300만 20~21일, 여유 150+카드 50 · 어제 실행 0건은 11/18 루크님 보고 ·\n  값·정원·저장소·금요일 라이브 주제·PD 금액·민트 날짜는 확인 필요\n</div>\n'

# ---------------------------------------------------------------- 후기 자산 시스템
REVIEWSYS = '<div class="hero">\n  <h1>후기 자산 시스템 — 이번 특강부터</h1>\n  <div class="sub">신청 → 인증·후기 → 동의 → 보상 → 거인의 도구공방에 축적 · 모든 이벤트 공통 틀</div>\n  <div class="goal">\n    <div><b>2단</b><span>신청은 가볍게, 후기는 선택</span></div>\n    <div><b>3칸</b><span>인증 · 후기 · 동의</span></div>\n    <div><b>1+1</b><span>보상: 영상 1 + 자료 1</span></div>\n    <div><b><span class="dday" data-due="2026-11-23T20:00:00+09:00"></span></b><span>월 라이브 (시간 확인 필요)</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">방향은 맞고, 한 가지를 바꿔야 합니다</h3>\n  <p style="margin:0 0 10px"><b>맞는 점:</b> 지금까지 성과는 카톡방에서 흘러가고 끝났습니다. 매번 이벤트마다 후기를 모아 한 곳에 쌓으면, 다음 모집은 설득이 아니라 "보세요"가 됩니다. 원크루 소개 화면에서 사람들이 가장 많이 멈춘 곳이 "프리미엄 등급 사례"였습니다 — 후기는 데이터로 검증된 가장 강한 구간입니다.</p>\n  <p style="margin:0"><b>바꿀 점:</b> 신청 조건으로 걸면 안 됩니다. 월요일 특강은 참석자가 15명을 넘어야 하는데, 신청 폼에 "매출 인증 올리세요"가 붙으면 절반이 돌아갑니다. 신청은 이름·카톡·두 줄로 끝내고, <b>후기는 "올려주시면 영상·자료 드립니다"라는 별도 선택 칸</b>으로. 조건이 아니라 거래입니다.</p>\n</div>\n\n<h2>① 흐름 — 두 단으로</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:14%">단</th><th>무엇</th><th style="width:30%">누구나 / 선택</th></tr></thead>\n    <tbody>\n      <tr><td><b>1단 신청</b></td><td>이름 · 카톡 아이디 · "지금 하시는 것과 목표 금액 두 줄"</td><td>누구나 · 30초</td></tr>\n      <tr><td><b>2단 후기</b></td><td>매출 인증 캡처 1장 · 후기 3줄 · 홍보 사용 동의 체크 · 표기 방식 선택(이름/닉네임/익명)</td><td>선택 · 올리면 보상</td></tr>\n      <tr><td><b>보상</b></td><td>영상 1개 + 자료 1개를 카톡으로 발송 (라이브 전에)</td><td>2단 완료자만</td></tr>\n      <tr><td><b>축적</b></td><td>거인의 도구공방 후기 페이지에 게시 — 캡처는 마스킹 후</td><td>동의자만</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">2단은 신청 폼 안에 "선택" 섹션으로 둬도 되고, 신청 완료 화면에서 "후기 올리고 영상 받기" 링크로 빼도 됩니다. <b>이번엔 완료 화면 링크</b>를 권합니다 — 신청 폼이 길어 보이면 안 됩니다.</div>\n</div>\n\n<h2>② 보상 — 무엇을 주고 무엇을 안 주나</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">주는 것: 공개와 회원 전용 사이의 것</div><div class="m">원크루 사이트 기준으로 수익화전략 36편은 이미 공개라 보상이 안 되고, 심화 15편·교재 2편은 원크루 회원 몫이라 주면 안 됩니다. 그 사이 — 지난 라이브 녹화 1편, 비공개 자료 1개. 목록은 루크님이 정하셔야 합니다 — <b>확인 필요</b></div></li>\n    <li><div class="t">안 주는 것: 원크루 안에서만 볼 수 있는 것</div><div class="m">후기 보상으로 심화 자료를 풀면 원크루의 "이 화면에 적을 수 없는 것들"이 사라집니다. 싼 출구를 만들지 말자는 원칙과 같은 이야기입니다</div></li>\n    <li><div class="t">주는 시점: 라이브 전에</div><div class="m">받은 사람은 라이브에 옵니다. 보상이 참석률을 올리는 장치가 됩니다</div></li>\n  </ul>\n</div>\n\n<h2>③ 동의 문구 — 이대로 쓰시되 법률 확인 필요</h2>\n<div class="card">\n  <div class="emph" style="white-space:pre-wrap">[홍보 활용 동의 — 선택]\n☐ 제가 올린 매출 인증 이미지와 후기 글을 멘토루크(힐링디어스 주식회사)가 운영하는 사이트·강의 자료·SNS에 홍보 목적으로 게시하는 것에 동의합니다.\n· 표기 방식: ☐ 이름 공개  ☐ 닉네임만  ☐ 익명\n· 인증 이미지의 계정명·연락처·주소 등 개인정보는 가린 뒤 게시합니다.\n· 동의는 언제든 카톡으로 철회할 수 있으며, 철회 요청 후 7일 안에 내립니다.\n· 보유 기간: 동의 철회 시까지.</div>\n  <div class="warn" style="margin:10px 0 0"><b>확인 필요:</b> 개인정보 수집·이용 동의(신청 폼의 이름·카톡)와 홍보 활용 동의는 별개 항목으로 분리해야 합니다. 보유 기간·철회 절차 문구는 개인정보보호법 기준으로 한 번 확인하시길 권합니다. 저는 법률 전문가가 아닙니다. 매출 캡처에는 스토어명·정산 계좌가 같이 찍히는 경우가 많아, <b>게시 전 마스킹을 루크님이 직접</b> 하셔야 합니다.</div>\n</div>\n\n<h2>④ 폼 — 오늘 만들 것 (구글폼 기준)</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:8%">#</th><th>항목</th><th style="width:16%">필수</th></tr></thead>\n    <tbody>\n      <tr><td>1</td><td>이름</td><td>필수</td></tr>\n      <tr><td>2</td><td>카톡 아이디 (또는 연락처)</td><td>필수</td></tr>\n      <tr><td>3</td><td>지금 하시는 것과 목표 금액 — 두 줄</td><td>필수</td></tr>\n      <tr><td>4</td><td>개인정보 수집·이용 동의 (이름·연락처, 라이브 안내 목적)</td><td>필수</td></tr>\n      <tr><td colspan="3" style="opacity:.7">— 아래는 선택 · "올려주시면 라이브 전에 영상 1개·자료 1개 드립니다" —</td></tr>\n      <tr><td>5</td><td>매출 인증 캡처 (파일 업로드 1장)</td><td>선택</td></tr>\n      <tr><td>6</td><td>후기 3줄 — 시작 전 / 뭘 했나 / 지금</td><td>선택</td></tr>\n      <tr><td>7</td><td>홍보 활용 동의 체크 + 표기 방식</td><td>5·6 올리면 필수</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">구글폼 파일 업로드는 응답자 구글 로그인이 필요합니다. 50~60대가 많으면 걸립니다. 대안: 5번을 "카톡으로 캡처 보내주세요"로 바꾸고 폼에는 체크만. <b>어느 쪽이든 오늘 안에 폼이 있어야 공지에 링크를 넣습니다.</b></div>\n</div>\n\n<h2>⑤ 거인의 도구공방 후기 페이지 — 형식</h2>\n<div class="card">\n  <p style="margin:0 0 8px">후기 하나 = 카드 하나. 같은 틀로 쌓여야 열 개가 되면 힘이 생깁니다.</p>\n  <ul class="list">\n    <li><div class="t">표기 (이름/닉네임/익명) · 기수 또는 참여 이벤트 · 날짜</div><div class="m">"뷰셀 2기 · 11/23 라이브 특강"</div></li>\n    <li><div class="t">마스킹한 인증 캡처 1장</div><div class="m">숫자만 보이게</div></li>\n    <li><div class="t">후기 3줄 그대로</div><div class="m">다듬지 않습니다. 다듬은 후기는 광고처럼 읽힙니다</div></li>\n    <li><div class="t">출처 표시: "본인 제공 · 홍보 활용 동의"</div><div class="m">신뢰 장치이자 법적 근거</div></li>\n  </ul>\n  <div class="warn">거인의 도구공방 사이트의 수정 권한이 누구에게 있는지 — 메이븐님 쪽이면 후기 페이지 추가를 요청해야 합니다. <b>확인 필요.</b> 이번 주는 폼으로 모으기만 하고, 게시는 다음 주여도 됩니다.</div>\n</div>\n\n<h2>⑥ 사이트 채팅 보고에서 짚을 것 — 사례의 사실이 흔들립니다</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">프리미엄 등급이 합류 전부터였을 가능성</div><div class="m">기록상 합류 9/10, 등급 언급 10/5. 합류 전에 이미 프리미엄이었다면 소개 화면의 "하반기에 합류한 회원이 프리미엄 등급이 됐습니다"는 <b>사실이 아닌 문장</b>이 됩니다. 라이브 전에 당사자에게 직접 확인하셔야 합니다</div></li>\n    <li><div class="t">월 매출 숫자가 기록과 다름</div><div class="m">사이트 채팅이 회차 기록에서 다른 추정치를 발견했습니다. 6,278만의 출처(정산 화면? 당사자 말?)를 확인하고, 당사자에게 숫자 공개 동의와 함께 물으십시오</div></li>\n    <li><div class="t">기간은 9주, 2주차 공백</div><div class="m">"8주"는 제 어림이었고 저쪽이 바로잡았습니다. 제목은 9주로</div></li>\n  </ul>\n  <div class="note">이 세 가지는 사례 당사자께 보내는 <b>한 통</b>으로 끝납니다: 동의 + 등급 시점 + 월 매출 숫자. 아래 ⑦에 문구 있습니다.</div>\n</div>\n\n<h2>⑦ 오늘 보낼 것 — 세 통</h2>\n<div class="card">\n  <div class="emph" style="white-space:pre-wrap"><b>사례 당사자께</b>\n대표님, 월요일 저녁 라이브에서 대표님이 합류 뒤 9주 동안 뭘 하셨는지를 이름·상호 없이 사례로 소개하려고 합니다. 괜찮으실까요?\n두 가지만 확인 부탁드려요 — ① 프리미엄 등급은 합류 전부터셨는지, 합류 뒤에 되셨는지 ② 화면에 "한 달 판매 금액 6,278만원"으로 적어도 되는지(다른 숫자가 맞으면 알려주세요).</div>\n  <div class="emph" style="white-space:pre-wrap;margin-top:10px"><b>사이트 채팅에</b>\n1~3장 확인했어. 수익화전략 제목 띄어쓰기 수정도 고마워.\n4장: 당사자 확인 중이야 — 등급 시점과 월 매출 숫자를 직접 물었어. 답 오기 전까지 4장은 올리지 말고, 등급이 합류 전부터였다면 소개 화면의 "프리미엄 등급이 됐습니다" 문장도 같이 고쳐야 하니 그 경우의 대안 문장을 미리 준비해줘.\n라이브는 11월 23일 월요일 〔시간〕 〔플랫폼〕. 진행표에 넣어줘.\n추가 요청 하나: 신청 폼 링크를 /live 목차 맨 위에 "참석 신청" 단추로 넣어줘. 링크는 〔구글폼 주소〕. 신청 완료 화면에서 "후기 올리고 영상 받기"로 이어지는 건 폼 쪽에서 처리할 거라 사이트는 단추 하나면 돼.\n값은 〔값〕. 소개 화면의 값 자리에 넣고, 맨 아래 "값과 일정은 상담 뒤에 안내합니다"는 "맞는지는 두 줄 상담으로 확인합니다"로 바꿔줘.</div>\n  <div class="emph" style="white-space:pre-wrap;margin-top:10px"><b>공지 (카톡방·카페, 오늘 안에)</b>\n[월요일 저녁 〔시간〕 라이브] 컨설팅 받는 분들이 어디서 막혔고, 뭘 같이 풀었나\n\n이걸로 어떻게 돈이 되는지, 남들과 같은 상품에서 어떻게 벗어나는지, 그리고 세세한 팁 20개를 자료로 만들어 사이트에 올려뒀습니다. 월요일에는 이 자료를 같이 보면서, 실제로 컨설팅 받는 분 한 분이 9주 동안 매주 뭘 했는지 그대로 보여드립니다.\n\n참석 신청: 〔폼 링크〕\n자료 미리 보기: https://luke-onecrew.vercel.app/live\n\n신청하시면서 매출 인증과 짧은 후기를 올려주시는 분께는 라이브 전에 영상 1개와 자료 1개를 보내드립니다. (선택입니다.)</div>\n  <div class="note" style="margin:10px 0 0">공지에 원크루 값·모집은 없습니다. 값은 사이트 안에서 봅니다. 〔시간〕〔폼 링크〕〔값〕 — 세 칸이 비어 있으면 이 세 통 모두 못 나갑니다.</div>\n</div>\n\n<div class="src">\n  근거 · 11/21 원크루 사이트 채팅 보고(1~3장 공개 완료, 4장 보류, 9주·등급 시점·월 매출 기록 불일치 발견) · 11/15 관심도 리포트(프리미엄 등급 사례 구간 도달 82%) · 11/21 루크님: 후기 수집·보상·홍보 동의·거인의 도구공방 축적, 모든 이벤트 공통 ·\n  동의 문구는 초안이며 법률 확인 필요 · 보상 목록·도구공방 수정 권한·라이브 시간·값·폼 링크 확인 필요\n</div>\n'

# ---------------------------------------------------------------- 월요일 라이브 구성안
LIVEPLAN = '<div class="hero">\n  <h1>월요일 라이브 — 구성안 v1</h1>\n  <div class="sub">11/23(월) 22:00 유튜브 비공개 · 루크님 6꼭지를 150분에 배치 · 상의용 초안</div>\n  <div class="goal">\n    <div><b>150분</b><span>22:00 → 00:30</span></div>\n    <div><b>6+2</b><span>루크님 6꼭지 + 사례 + 팁</span></div>\n    <div><b>23:10</b><span>사례 복기 자리 (이탈 전)</span></div>\n    <div><b><span class="dday" data-due="2026-11-23T22:00:00+09:00"></span></b><span>라이브</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">루크님 6꼭지에 대한 솔직한 평</h3>\n  <p style="margin:0 0 10px"><b>강점:</b> 이건 팁 강의가 아니라 "이 사람은 어디까지 보고 있나"를 보여주는 강의입니다. 기요사키 4분면 → 캐시카우 → 엑시트 → 3개 파이프라인으로 가는 줄기는 다른 위탁판매 강사가 못 하는 이야기고, "이 사람과 계속 가고 싶다"는 마음은 정확히 여기서 생깁니다. 방향 맞습니다.</p>\n  <p style="margin:0 0 6px"><b>위험 1 — 청중과의 거리.</b> 7주 데이터에서 사람들이 멈춘 곳은 "같이 합니다"(161초)와 "왜 혼자면 멈추나"(72초)였습니다. 엑시트·상장·100억 매각은 50~60대 위탁판매 초보에게 남의 나라 이야기로 들릴 수 있습니다. <b>해법:</b> 큰 그림 꼭지마다 마지막 2분을 "당신 스토어에서 이건 무슨 뜻"으로 내려오고, 9주 사례를 실로 삼아 모든 꼭지를 꿰십시오. 사례가 없으면 철학 강의가 됩니다.</p>\n  <p style="margin:0 0 6px"><b>위험 2 — 밤 10시에 2~3시간.</b> 자정을 넘깁니다. 루크님 특강이 늘 그랬다니 따르지만, <b>이탈은 23:30 전후부터</b>입니다. 원크루와 직결되는 두 꼭지(9주 사례, 3개 파이프라인)는 그 전에 끝나야 합니다. 엑시트·M&A는 뒤로.</p>\n  <p style="margin:0"><b>위험 3 — 매각 사례 숫자.</b> "최근 100~300억 규모 매각 사례"는 실명·금액이 나가는 순간 사실 확인이 된 것만 써야 합니다. 기억으로 말하면 댓글에서 틀립니다. <b>제가 월요일 전에 출처 있는 사례 3개를 찾아 드립니다</b> — 아래 ⑤.</p>\n</div>\n\n<h2>① 진행표 초안 — 150분</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:14%">시각</th><th style="width:10%">분</th><th>꼭지</th><th style="width:24%">화면</th></tr></thead>\n    <tbody>\n      <tr><td>22:00</td><td>10</td><td><b>오프닝</b> — "이걸로 돈이 되나" 한 장. 1,000만 팔아도 100만 남는 이유. 오늘 끝에 두 줄 보내달라는 것 예고</td><td>1장 첫 화면</td></tr>\n      <tr><td>22:10</td><td>15</td><td><b>(1) 사업 구조 — 단기 사업 / 장기 사업</b>. 위탁판매는 어디에 있나</td><td>1장 지도</td></tr>\n      <tr><td>22:25</td><td>20</td><td><b>(2) 카피캣의 장점·단점, 탈출 과정</b>. 세 계단 — 따라 팔기 → 자리 잡기 → 셋으로 나누기</td><td>2장</td></tr>\n      <tr><td>22:45</td><td>15</td><td><b>(3) 기요사키 4분면</b> — 위탁판매자는 지금 어느 칸인가, 어느 칸으로 가야 하나</td><td>새 화면 1장 (⑥)</td></tr>\n      <tr><td>23:00</td><td>5</td><td>휴식 — 채팅에 "지금 하시는 것" 한 줄씩 받기</td><td>—</td></tr>\n      <tr><td>23:05</td><td>25</td><td><b>9주 사례 복기</b> — 매주 뭘 같이 했고, 혼자였으면 어디서 멈췄나. 원크루는 여기서 배경으로 2~3번</td><td>4장 (당사자 답 필요)</td></tr>\n      <tr><td>23:30</td><td>20</td><td><b>(6) 장기 수익 — 3개 파이프라인</b>. 캐시카우 + 고부가가치 + 브랜드 = 유통 + 지식 + 브랜드. 다이어트 유튜브·책·단백질 예시</td><td>새 화면 1장 (⑥)</td></tr>\n      <tr><td>23:50</td><td>15</td><td><b>(4) 투자로 돈 버는 법</b> — 캐시카우 → 장기 투자. 번 돈을 어디에 두나</td><td>말로, 화면 없음</td></tr>\n      <tr><td>00:05</td><td>15</td><td><b>(5) 엑시트</b> — 카피캣은 못 팔고 브랜드는 팔리는 이유. 상장과 매각. 확인된 사례 2~3개</td><td>사례 화면 (⑤)</td></tr>\n      <tr><td>00:20</td><td>5</td><td><b>팁 20개</b> — 화면만 넘기며 "다 사이트에 있습니다"</td><td>3장</td></tr>\n      <tr><td>00:25</td><td>5</td><td><b>마무리</b> — "자료는 사이트에. 지금 하시는 것과 목표 금액 두 줄 카톡으로 주시면 맞는지 말씀드립니다." 원크루 끝 한 마디</td><td>/live 목차</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">순서를 루크님 번호(1→6)와 다르게 둔 이유: <b>사례와 3개 파이프라인을 23:30 전에</b> 끝내기 위해서입니다. (4)(5)는 가장 큰 그림이라 남는 사람에게만 가도 손해가 적습니다. 번호 순서대로 가고 싶으시면 사례를 (2) 뒤로 당기는 안도 됩니다 — 그러면 22:45에 사례, 23:10에 4분면.</div>\n</div>\n\n<h2>② 꼭지마다 "내려오는 2분"</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">(1) 단기/장기 → "지금 위탁판매는 단기입니다. 단기로 번 돈으로 장기를 사는 게 순서입니다"</div><div class="m">9주 사례의 1~3주가 단기 구간이었다는 걸 미리 심어둠</div></li>\n    <li><div class="t">(2) 카피캣 → "카피캣이 나쁜 게 아니라, 카피캣에서 멈추는 게 문제입니다"</div><div class="m">사례의 4~6주 = 자리 잡기 구간</div></li>\n    <li><div class="t">(3) 4분면 → "스토어 하나는 S칸입니다. 프로그램·직원·시스템이 붙어야 B칸으로 갑니다"</div><div class="m">원크루 배경 1회: "그래서 저희는 프로그램부터 같이 깝니다"</div></li>\n    <li><div class="t">(6) 3개 파이프라인 → "위탁판매 하나만 있는 분은 다리가 하나입니다. 두 번째 다리를 언제 세우나"</div><div class="m">원크루 배경 2회: "원크루 오신 분들은 보통 두 개는 더 세웁니다" — 이 문장은 사실인지 확인 필요</div></li>\n    <li><div class="t">(5) 엑시트 → "여러분이 팔 수 있는 건 스토어가 아니라 브랜드입니다"</div><div class="m">사례 금액은 ⑤에서 확인된 것만</div></li>\n  </ul>\n</div>\n\n<h2>③ 원크루가 나오는 자리 — 정확히 네 번</h2>\n<div class="card">\n  <ol style="margin:0;padding-left:20px;line-height:1.8">\n    <li>사례 복기 안 — "이때 같이 푼 게 이겁니다" (2~3회, 상품명 없이)</li>\n    <li>4분면 끝 — "그래서 프로그램부터 같이 깝니다" (1회)</li>\n    <li>3개 파이프라인 끝 — "원크루 오신 분들은 보통 두 개 더" (1회, 사실 확인 후)</li>\n    <li>마무리 — "자료는 사이트에, 궁금하면 두 줄" (1회)</li>\n  </ol>\n  <div class="warn" style="margin-top:10px">값·정원은 라이브에서 안 나옵니다. 사이트 소개 화면에 "수천만 원대·2명"이 있고, 숫자는 1:1에서. 라이브에서 값을 물으면 "소개 화면에 적어뒀고, 맞는 분께만 정확히 말씀드립니다"로.</div>\n</div>\n\n<h2>④ 참여 장치 — 두 줄 보내기 하나로</h2>\n<div class="card">\n  <p style="margin:0 0 8px">루크님이 고르신 대로 "지금 하는 것 + 목표 금액" 두 줄 하나만. 세 번 말합니다 — 오프닝 예고, 휴식 때 채팅으로 예열, 마무리에서 카톡으로.</p>\n  <div class="note">두 줄이 오면 그게 상담 입구입니다. 화요일부터 10분 통화, 통화 끝에 값. 3,500만은 여기서 결정됩니다.</div>\n</div>\n\n<h2>⑤ 매각 사례 — 제가 월요일 전에 할 것</h2>\n<div class="card red">\n  <p style="margin:0 0 8px">"최근 100~300억 규모 매각"을 실명으로 말하려면 공시·기사 출처가 있어야 합니다. 제가 <b>국내 이커머스·브랜드 M&A 중 금액이 공개된 사례 3개</b>를 찾아 금액·연도·출처 링크를 한 장으로 드립니다. 기억에 있는 사례가 있으시면 이름만 주세요 — 제가 확인합니다.</p>\n  <div class="warn">확인 안 된 사례는 "제가 아는 한 분은"으로 익명화하거나 빼십시오. 숫자가 틀리면 그 뒤 모든 말의 신뢰가 깎입니다.</div>\n</div>\n\n<h2>⑥ 사이트 채팅에 추가로 시킬 것 — 새 화면 2장만</h2>\n<div class="card">\n  <p style="margin:0 0 8px">(3)(4)(5)(6)은 1~3장에 없습니다. 전부 페이지로 만들면 주말이 끝납니다. <b>화면 2장만</b> 추가하고 나머지는 말로 하십시오.</p>\n  <div class="emph" style="white-space:pre-wrap">/live에 5장 "큰 그림" 추가 — 화면 2개만.\n화면 1: 기요사키 4분면(E/S/B/I) 그림에 "스토어 하나 = S", "프로그램·시스템 = B", "번 돈의 투자 = I" 표시.\n화면 2: 3개 파이프라인 그림 — 캐시카우 + 고부가가치 + 브랜드 = 유통 + 지식창업 + 브랜드. 예시 한 줄: 다이어트 유튜브 + 책 + 단백질 가루.\n글은 최소로, 그림 중심. 디자인은 1~3장과 같게. 엑시트·매각 사례 화면은 내가 확인된 사례를 주면 그때 만들어줘.</div>\n</div>\n\n<h2>⑦ 아직 비어 있는 것</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">사례 당사자 답</div><div class="m">등급 시점·숫자·동의. 없으면 23:05 25분이 통째로 빕니다 — 그 경우 (4)(5)를 앞으로 당기고 사례는 익명 요약 5분으로</div></li>\n    <li><div class="t">"원크루 오신 분들은 보통 두 개 더 세운다"가 사실인지</div><div class="m">몇 명 중 몇 명인지 루크님만 압니다. 사실이면 숫자로, 아니면 빼기</div></li>\n    <li><div class="t">매각 사례 3개</div><div class="m">제가 찾아서 드림 (일요일)</div></li>\n    <li><div class="t">보상 영상 1·자료 1</div><div class="m">후기 올린 신청자에게 라이브 전에 보낼 것. 아직 미정</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 11/21 루크님 선택: 6꼭지 구성, 원크루 배경 2~3회+끝, 두 줄 보내기, 2~3시간 · 11/15 관심도 리포트 구간 체류 데이터 · 사이트 채팅 11/21 보고(1~3장 공개, 4장 보류) ·\n  시간 배분은 제 안이며 루크님이 조정 · 매각 사례·"두 개 더"·당사자 사실·보상은 확인 필요\n</div>\n'

# ---------------------------------------------------------------- 라이브 전환 추정
FORECAST = '<div class="hero">\n  <h1>월요일 라이브 — 몇 명이 오고, 몇 명이 사나</h1>\n  <div class="sub">v2 · 루크님 경험치 반영 (라이브 100~150명, 다시보기 포함 200명) · 11/23 15:00·11/24 09:00 온도표로 대조</div>\n  <div class="goal">\n    <div><b>100~150명</b><span>라이브 접속 (루크님 경험치)</span></div>\n    <div><b>~200명</b><span>다시보기 포함</span></div>\n    <div><b>12~25명</b><span>두 줄 문의</span></div>\n    <div><b>1~2명</b><span>원크루 결제 (기대값 약 1.6명)</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">결론 — 숫자가 바뀌니 문제가 바뀝니다</h3>\n  <p style="margin:0 0 10px">제 첫 추정(접속 20~40명)은 공지 이틀 전·밤 10시라는 조건만 보고 잡은 가정이었습니다. 루크님 실제 라이브 경험치(100~150명)가 더 믿을 만한 근거라 그걸 기준으로 다시 계산했습니다. <b>그러면 결제 기대값은 약 1명 → 약 1.6명</b>으로 올라가고, <b>2명 정원이 실제로 찰 수 있는 숫자</b>가 됩니다.</p>\n  <p style="margin:0">그 대신 병목이 옮겨갑니다. <b>"사람이 오나"가 아니라 "루크님이 화~목 사흘에 통화를 몇 건 할 수 있나"</b>가 상한입니다. 두 줄 문의가 20건 오면, 다 통화할 수 없습니다. 거르는 기준과 대기 명단이 필요합니다.</p>\n</div>\n\n<h2>① 깔때기 — 두 가지로 나란히</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th style="width:26%">단계</th><th>v1 (제 가정)</th><th>v2 (루크님 경험치)</th><th style="width:26%">비율</th></tr></thead>\n    <tbody>\n      <tr><td>라이브 접속</td><td>20~40</td><td><b>100~150</b></td><td>루크님 경험</td></tr>\n      <tr><td>자정 넘어 끝까지</td><td>10~20</td><td><b>50~75</b></td><td>약 50% (22시 시작 2시간 반)</td></tr>\n      <tr><td>다시보기만 본 사람</td><td>—</td><td><b>약 50</b></td><td>루크님 경험 (200 − 150)</td></tr>\n      <tr><td>두 줄 문의</td><td>5~10</td><td><b>12~25</b></td><td>끝까지 본 사람의 15~25% + 다시보기 3~5 + 1:1 응답</td></tr>\n      <tr><td>10분 통화</td><td>3~6</td><td><b>8~12</b> (상한)</td><td>문의 절반 — 단, 루크님 하루 4건 × 3일이 천장</td></tr>\n      <tr><td><b>원크루 결제</b></td><td>0~2</td><td><b>1~2 (정원 2)</b></td><td>통화의 15~25%</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">"15~25%"는 7주 동안 원크루 소개를 본 회원 63명 중 값·조건을 직접 물은 비율(11/15 리포트)에서 왔습니다. 통화→결제 15~25%는 제 가정입니다.</div>\n</div>\n\n<h2>② 확률</h2>\n<div class="card">\n  <div class="wrapx">\n  <table>\n    <thead><tr><th>결제</th><th>v1</th><th>v2</th><th>매출</th></tr></thead>\n    <tbody>\n      <tr><td>0명</td><td>약 40%</td><td><b>약 15%</b></td><td>0</td></tr>\n      <tr><td>1명</td><td>약 40%</td><td><b>약 45%</b></td><td>3,500만</td></tr>\n      <tr><td>2명 (정원 마감)</td><td>약 20%</td><td><b>약 40%</b></td><td>7,000만</td></tr>\n    </tbody>\n  </table>\n  </div>\n  <div class="note">기대값 약 1.6명, 약 5,600만 원. 3명 이상이 원해도 정원은 2명입니다 — 넘치는 분은 12월 대기로 받습니다. 이게 "이번 달 2명"이 거짓말이 아니게 되는 순간이고, 12월 모집의 첫 손님이 됩니다.</div>\n</div>\n\n<h2>③ 이 숫자가 맞으려면 — 월요일 오후 3시에 볼 것 하나</h2>\n<div class="card red">\n  <p style="margin:0 0 8px"><b>신청 수.</b> 루크님 경험치의 지난 라이브들이 어떤 조건이었는지(공지 기간, 시간대, 인베이더 쪽 홍보가 있었는지)에 따라 이번이 다를 수 있습니다. 이번은 주말 이틀 공지, 밤 10시, 루크님 단독 홍보입니다.</p>\n  <ul class="list">\n    <li><div class="t">신청 120명 이상</div><div class="m">v2 그대로. 통화 거르는 기준을 미리 정해두기</div></li>\n    <li><div class="t">신청 60~120명</div><div class="m">v1과 v2 사이. 결제 기대값 약 1.2명</div></li>\n    <li><div class="t">신청 60명 아래</div><div class="m">v1 쪽. 그러면 결제는 라이브보다 뜨거운 12명 1:1에 달렸습니다</div></li>\n  </ul>\n</div>\n\n<h2>④ 통화가 넘칠 때 — 거르는 기준</h2>\n<div class="card">\n  <p style="margin:0 0 10px">3,500만 원은 강의값(250~280만)의 약 13배입니다. 이 간격을 넘는 사람은 강의가 좋았던 사람이 아니라 <b>강의로 이미 돈을 본 사람</b>입니다. 두 줄 문의가 많이 오면 이 순서로 통화하십시오.</p>\n  <ol style="margin:0;padding-left:20px;line-height:1.8">\n    <li><b>지금 월 순수익 300만 원 이상</b> + 목표 금액이 숫자 — 화요일 먼저</li>\n    <li>11/15 리포트의 뜨거운 12명 중 문의 온 분 — 화·수</li>\n    <li>월 순수익 100~300만 — 수·목, 통화 끝에 "12월에 다시 보자"도 괜찮음</li>\n    <li>아직 수익 없음 — 통화 대신 짧은 답장: "지금은 혼자 해도 됩니다. 이렇게 해보세요" + 다다음 주 저렴한 출구 대상</li>\n  </ol>\n  <div class="warn" style="margin-top:10px">4번을 돌려보내는 게 손해 같지만, 이 사람들이 다다음 주 저렴한 상품의 첫 고객입니다. 3,500만을 억지로 권하면 그 고객도 잃습니다.</div>\n</div>\n\n<h2>⑤ 다시보기 50명 — 놓치기 쉬운 쪽</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">다시보기는 마감이 약하게 느껴짐</div><div class="m">라이브를 놓친 사람은 "급할 것 없다"로 봅니다. 단톡방 다시보기 링크에 마감을 같이 적어야 합니다: "원크루 11월 두 자리, 목요일(11/26) 밤 마감"</div></li>\n    <li><div class="t">재방문은 온도표에 잡힘</div><div class="m">11/24 아침 온도표의 "라이브 뒤 다시 봄" 표시가 이 사람들입니다. 화요일 오후 1:1 대상</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 루크님 경험치: 라이브 접속 100~150명, 다시보기 포함 약 200명 (11/22) · 11/15 원크루·일십백천 관심도 리포트(원크루 소개 열람 회원 63명 중 값·조건 질문 약 15~25%) · 원크루 3,500만·강의 250~280만·누적 크루 약 7명 (루크님 구두) ·\n  끝까지 남는 비율·통화 전환율·결제 전환율·하루 통화 4건 상한은 제 가정 · v1(접속 20~40명)은 공지 기간·시간대만 보고 잡은 가정이었음\n</div>\n'

# ---------------------------------------------------------------- 라이브 D-1
LIVED1 = '<div class="hero">\n  <h1>라이브 D-1 — 남은 준비 전부</h1>\n  <div class="sub">11/22(일) 기준 · 월 22:00 라이브 → 화~목 통화 → 목 밤 마감</div>\n  <div class="goal">\n    <div><b>3개</b><span>오늘 안 하면 월요일이 흔들림</span></div>\n    <div><b>4개</b><span>월요일 낮</span></div>\n    <div><b>2개</b><span>지금 안 보이는 구멍</span></div>\n    <div><b><span class="dday" data-due="2026-11-23T22:00:00+09:00"></span></b><span>라이브</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">자료는 거의 끝났습니다. 빈 곳은 라이브 "뒤"입니다</h3>\n  <p style="margin:0">사이트·폼·단톡방·온도표·사례까지 라이브 "전"은 다 섰습니다. 그런데 <b>화요일에 두 줄이 15건 들어왔을 때 쓸 것</b> — 통화 순서, 통화에서 할 말, 3,500만 원을 받는 방법, 계약서 — 이 하나도 정해지지 않았습니다. 사람은 모았는데 계산대가 없는 상태입니다. 오늘 할 일의 절반이 여기입니다.</p>\n</div>\n\n<h2>① 오늘(일) — 세 가지</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">1. 3,500만 원을 받는 방법 정하기</div><div class="m">계좌이체인지, 카드 할부(네이버페이 등)인지, 분할인지. 결제 주체가 어느 사업자인지(폼 개인정보 안내의 운영 주체와 같아야 함). 세금계산서·현금영수증 발행 가능 여부. 화요일 통화 끝에 "어떻게 내면 되나요?"에 바로 답이 안 나오면 그 자리에서 식습니다 — <b>확인 필요</b></div></li>\n    <li><div class="t">2. 원크루 계약서(또는 약정서) 한 장</div><div class="m">무제한 컨설팅의 범위, 기간(평생의 정의), 환불 조건, 연락 방식. 3,500만 원짜리를 카톡 한 줄로 받으면 나중에 분쟁 때 근거가 없습니다. 기존 크루 7명에게 쓴 양식이 있으면 그걸로 — 없으면 말씀 주세요, 초안 만들어 드립니다</div></li>\n    <li><div class="t">3. 사례 당사자 답</div><div class="m">동의·등급 시점·월 매출 숫자. 오늘 밤까지 답이 없으면 사례 25분을 "익명 요약 5분"으로 줄이고 6장을 앞으로 당기는 쪽으로 진행표를 바꿔야 합니다. 그 결정은 월요일 오전에</div></li>\n  </ul>\n</div>\n\n<h2>② 월요일 낮 — 네 가지</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">유튜브 라이브 예약 (일부 공개) + 송출 테스트 10분</div><div class="m">사이트 화면 공유가 실제로 보이는지, 글자가 휴대폰 화면에서 읽히는지, 마이크. 50~60대는 화면이 작으면 바로 나갑니다</div></li>\n    <li><div class="t">15:00 온도표 확인 → 신청 수로 v1/v2 판정</div><div class="m"><a href="../live-forecast/">추정 페이지</a> ③ 기준. 앱이 꺼져 있으면 공방 채팅에 "온도표 지금 뽑아줘"</div></li>\n    <li><div class="t">보상 발송 — 후기 올린 분께 1:1로</div><div class="m">북클럽 1일차 편집본(일부 공개 링크) + 전자책. 라이브 전에 받아야 "받았다"가 됩니다. 전자책 제목이 아직 정해지지 않았습니다</div></li>\n    <li><div class="t">화~목 통화 시간 막아두기</div><div class="m">캘린더에 하루 4칸 × 3일 = 12칸. 라이브 끝에 "화요일부터 순서대로 연락드립니다"라고 말하려면 칸이 먼저 있어야 합니다</div></li>\n  </ul>\n</div>\n\n<h2>③ 단톡방 메시지 3통 — 미리 써둠</h2>\n<div class="card">\n  <div class="emph" style="white-space:pre-wrap"><b>일요일 밤 9시</b>\n내일 밤 10시 라이브입니다. 미리 보실 분은 자료부터 보셔도 좋아요 → https://luke-onecrew.vercel.app/live\n내일 이 방에 링크 올리겠습니다.</div>\n  <div class="emph" style="white-space:pre-wrap;margin-top:10px"><b>월요일 오후 6시</b>\n오늘 밤 10시입니다. 링크는 여기 → 〔유튜브 일부 공개 링크〕\n2시간 남짓 진행하고, 끝에 "지금 하시는 것과 목표 금액 두 줄" 받습니다. 그게 제가 한 분씩 보는 방법입니다.</div>\n  <div class="emph" style="white-space:pre-wrap;margin-top:10px"><b>월요일 밤 9시 50분</b>\n10분 뒤 시작합니다 → 〔링크〕</div>\n</div>\n\n<h2>④ 라이브 끝나고 30분 안에 — 단톡방 1통</h2>\n<div class="card">\n  <div class="emph" style="white-space:pre-wrap">오늘 늦은 시간까지 함께해 주셔서 감사합니다.\n· 다시보기: 〔링크〕 (내일 오후까지 올려두겠습니다)\n· 오늘 본 자료: https://luke-onecrew.vercel.app/live\n· 두 줄(지금 하시는 것 + 목표 금액)은 저한테 1:1로 → https://open.kakao.com/o/saxpoTsg\n원크루는 11월에 두 자리만 받고, 목요일(11/26) 밤에 닫습니다. 두 줄 주신 분은 화요일부터 순서대로 연락드립니다.</div>\n  <div class="note" style="margin:10px 0 0">다시보기 50명은 이 메시지로 들어옵니다. 마감 날짜가 다시보기 링크 바로 옆에 있어야 합니다.</div>\n</div>\n\n<h2>⑤ 화~목 통화 — 10분 순서</h2>\n<div class="card">\n  <ol style="margin:0;padding-left:20px;line-height:1.9">\n    <li><b>2분 — 듣기.</b> "지금 한 달에 얼마 남으세요? 뭘로요?" (두 줄에 적은 걸 다시 말로)</li>\n    <li><b>2분 — 어디서 막혔나.</b> "혼자 하시면서 제일 오래 멈춰 있던 데가 어디예요?"</li>\n    <li><b>2분 — 판정.</b> 월 순수익 300만 이상이면 다음으로. 아니면 "지금은 혼자 해도 됩니다, 이것부터 해보세요" 하고 끝 — 여기서 끝내는 게 평판을 지킵니다</li>\n    <li><b>3분 — 원크루와 값.</b> "제가 같이 하면 이 막힌 데를 이렇게 풉니다" → 3,500만 원, 11월 두 자리, 목요일 마감, 결제 방법</li>\n    <li><b>1분 — 다음 약속.</b> "생각해 보시고 목요일 저녁 전까지 한 줄 주세요." 그 자리에서 결정하라고 밀지 않습니다</li>\n  </ol>\n  <div class="warn" style="margin-top:10px">값을 말한 뒤 침묵이 오면 먼저 말하지 마십시오. 상대가 먼저 묻게 두는 게 고가 상담의 기본입니다.</div>\n</div>\n\n<h2>⑥ 안 보이는 구멍 두 개</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">3명째가 결제하겠다고 할 때</div><div class="m">"11월은 두 자리가 찼습니다. 12월 첫 자리로 잡아드릴까요?" — 이 문장을 미리 정해두지 않으면 세 번째를 받아버리고, "두 자리"가 거짓말이 됩니다</div></li>\n    <li><div class="t">라이브 중 채팅에서 값을 물을 때</div><div class="m">"소개 화면에 적어뒀고, 맞는 분께만 정확히 말씀드립니다" 한 문장. 라이브에서 3,500만을 말하면 나머지 2시간이 그 숫자로 덮입니다</div></li>\n  </ul>\n</div>\n\n<div class="src">\n  근거 · 11/21~22 결정: 정원 2명·값은 1:1에서만·월 22:00 유튜브 일부 공개·단톡방·보상(북클럽 1일차 편집본+전자책)·목 11/26 마감 · 추정 페이지 v2 · 결제 방법·계약서·전자책 제목·사례 당사자 답은 확인 필요 · 통화 순서와 문구는 제 제안\n</div>\n'

# ---------------------------------------------------------------- 단톡방 메시지
ROOMMSG = '<div class="hero">\n  <h1>단톡방 메시지 7통</h1>\n  <div class="sub">11/23 라이브 단톡방 · 시간 맞춰 <b>복사하기</b> 누르고 붙여넣기 · 〔유튜브 링크〕〔링크〕만 채우기</div>\n  <div class="goal">\n    <div><b>2통</b><span>오늘(일)</span></div>\n    <div><b>4통</b><span>내일(월)</span></div>\n    <div><b>1통</b><span>라이브 직후</span></div>\n    <div><b><span class="dday" data-due="2026-11-23T22:00:00+09:00"></span></b><span>라이브</span></div>\n  </div>\n</div>\n<div class="card">\n  <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap">\n    <h3 style="margin:0">① 일 오후 1시</h3>\n    <span class="dday" data-due="2026-11-22T13:00:00+09:00"></span>\n  </div>\n  <div class="note" style="margin:4px 0 10px">강조: 방 열기 · 자료가 이미 있다</div>\n  <pre id="m1" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:15px;line-height:1.6">안녕하세요, 멘토루크입니다 🙌\n내일(월) 밤 10시 라이브 방에 오신 걸 환영해요.\n\n라이브에서 같이 볼 자료, 미리 올려뒀어요 👇\nhttps://luke-onecrew.vercel.app/live\n\n훑어만 보고 오셔도 내일 훨씬 잘 들립니다 📖</pre>\n  <button onclick="cp(\'m1\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">복사하기</button>\n</div>\n<div class="card">\n  <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap">\n    <h3 style="margin:0">② 일 저녁 8시</h3>\n    <span class="dday" data-due="2026-11-22T20:00:00+09:00"></span>\n  </div>\n  <div class="note" style="margin:4px 0 10px">강조: 궁금증 · 사례 이야기</div>\n  <pre id="m2" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:15px;line-height:1.6">내일 이 세 분 이야기를 해요 👀\n\n🍺 익산역 앞 8평 맥줏집\n🧥 지하상가 옷가게 알바\n🧋 스펙 없는 평범한 주부\n\n셋 다 시작은 우리보다 작았는데,\n어디서 갈라졌는지 내일 밤 10시에 보여드릴게요 🔥</pre>\n  <button onclick="cp(\'m2\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">복사하기</button>\n</div>\n<div class="card">\n  <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap">\n    <h3 style="margin:0">③ 월 오전 10시</h3>\n    <span class="dday" data-due="2026-11-23T10:00:00+09:00"></span>\n  </div>\n  <div class="note" style="margin:4px 0 10px">강조: 보상 · 인증하면 받는 것</div>\n  <pre id="m3" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:15px;line-height:1.6">☀️ 오늘 밤 10시 라이브입니다!\n\n아직 신청 안 하셨으면 여기서 30초면 돼요 👇\nhttps://luke-onecrew.vercel.app/live/apply\n\n🎁 매출 인증 + 후기 세 줄 남겨주시면\n라이브 전에 독서모임 영상 + 전자책 보내드려요.\n(선택이에요, 부담 없이!)</pre>\n  <button onclick="cp(\'m3\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">복사하기</button>\n</div>\n<div class="card">\n  <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap">\n    <h3 style="margin:0">④ 월 오후 6시</h3>\n    <span class="dday" data-due="2026-11-23T18:00:00+09:00"></span>\n  </div>\n  <div class="note" style="margin:4px 0 10px">강조: 링크 공개 · 질문 미리 받기</div>\n  <pre id="m4" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:15px;line-height:1.6">📺 오늘 밤 10시 라이브 링크예요\n〔유튜브 링크〕\n\n💬 이 방에 질문 하나씩 남겨주세요.\n&quot;이건 꼭 물어보고 싶다&quot; 싶은 거,\n라이브에서 직접 답해드릴게요!</pre>\n  <button onclick="cp(\'m4\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">복사하기</button>\n</div>\n<div class="card">\n  <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap">\n    <h3 style="margin:0">⑤ 월 밤 9시 30분</h3>\n    <span class="dday" data-due="2026-11-23T21:30:00+09:00"></span>\n  </div>\n  <div class="note" style="margin:4px 0 10px">강조: 준비 · 생각해 올 것 하나</div>\n  <pre id="m5" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:15px;line-height:1.6">⏰ 30분 남았어요!\n\n오시기 전에 딱 하나만 생각해 와주세요 ✍️\n👉 지금 한 달에 얼마 남는지\n👉 1년 뒤 얼마를 벌고 싶은지\n\n이 두 숫자 사이를 어떻게 메우는지가 오늘 얘기예요.</pre>\n  <button onclick="cp(\'m5\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">복사하기</button>\n</div>\n<div class="card">\n  <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap">\n    <h3 style="margin:0">⑥ 월 밤 9시 58분</h3>\n    <span class="dday" data-due="2026-11-23T21:58:00+09:00"></span>\n  </div>\n  <div class="note" style="margin:4px 0 10px">강조: 입장 · 지금 들어오기</div>\n  <pre id="m6" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:15px;line-height:1.6">🔴 지금 시작합니다!\n〔유튜브 링크〕\n들어오셔서 채팅에 &quot;왔어요&quot; 한마디 남겨주세요 🙋\u200d♀️</pre>\n  <button onclick="cp(\'m6\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">복사하기</button>\n</div>\n<div class="card">\n  <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap">\n    <h3 style="margin:0">⑦ 라이브 직후 (밤 12시 30분 전후)</h3>\n    <span class="dday" data-due="2026-11-24T00:30:00+09:00"></span>\n  </div>\n  <div class="note" style="margin:4px 0 10px">강조: 마무리 · 두 줄 + 마감</div>\n  <pre id="m7" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:15px;line-height:1.6">늦은 시간까지 함께해 주셔서 감사합니다 🙏\n\n📼 다시보기: 〔링크〕 (내일 오후까지 올려둘게요)\n📂 오늘 자료: https://luke-onecrew.vercel.app/live\n\n✉️ 지금 하시는 것 + 목표 금액, 두 줄만 저한테 1:1로 주세요\n👉 https://open.kakao.com/o/saxpoTsg\n화요일부터 한 분씩 직접 연락드립니다.\n\n원크루는 11월 두 자리, 목요일(11/26) 밤에 마감해요 🔒</pre>\n  <button onclick="cp(\'m7\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">복사하기</button>\n</div>\n<div class="note" style="margin-top:12px">원크루 값·모집은 ⑦ 마지막 한 줄에만 있습니다. 그 전에는 꺼내지 않습니다.</div>\n<script>\nfunction cp(id,btn){var t=document.getElementById(id).innerText;\n function done(){var o=btn.textContent;btn.textContent=\'복사됨 ✓\';btn.style.background=\'#3d9273\';setTimeout(function(){btn.textContent=o;btn.style.background=\'#12b2a6\'},1500);}\n if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(done,function(){fb(t);done();});}else{fb(t);done();}}\nfunction fb(t){var a=document.createElement(\'textarea\');a.value=t;a.style.position=\'fixed\';a.style.opacity=\'0\';document.body.appendChild(a);a.select();try{document.execCommand(\'copy\')}catch(e){}document.body.removeChild(a);}\n</script>\n'

# ---------------------------------------------------------------- 원크루 사이트 점검
SITEAUDIT = '<div class="hero">\n  <h1>원크루 사이트 점검 — 손볼 곳 목록</h1>\n  <div class="sub">11/22(일) · /, /about, /about/price, /live, /live/apply, /strategy를 실제로 열어 보고 정리 · 맨 아래 원크루 채팅에 붙여 넣을 프롬프트</div>\n  <div class="goal">\n    <div><b>7개</b><span>라이브 전 (월 낮까지)</span></div>\n    <div><b>4개</b><span>화요일 통화 전</span></div>\n    <div><b>5개</b><span>루크님이 확인할 것</span></div>\n    <div><b><span class="dday" data-due="2026-11-23T22:00:00+09:00"></span></b><span>라이브</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">총평 — 안은 잘 만들었는데, 들어오는 문이 잠겨 보입니다</h3>\n  <p style="margin:0 0 10px">/about/price의 계산(15만 × 매주 × 5년 = 3,900만, 3,500만 ÷ 60 = 월 약 58만, 월 1,000만이면 3개월 반치)은 다시 계산해 봤는데 다 맞습니다. /strategy 36편도 탄탄합니다.</p>\n  <p style="margin:0">문제는 사람이 들어오는 길입니다. <b>단톡방에 /live 링크를 붙이면 카톡 미리보기에 "원크루 회원만 들어오는 곳"이 뜹니다.</b> 첫 화면(/)도 로그인 화면이고, 라이브가 내일인데 /·/about·/strategy 어디에도 라이브로 가는 길이 없습니다. 그리고 라이브가 끝난 뒤 다시보기로 온 사람이 /live에서 할 일(두 줄 보내기)이 페이지에 없습니다.</p>\n</div>\n\n<h2>① 라이브 전에 — 월요일 낮까지</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">1. 카톡 미리보기(OG)가 "원크루 라운지 · 회원만 들어오는 곳"</div><div class="m">/live에서 확인. 단톡방 메시지 7통이 전부 이 미리보기를 달고 나갑니다. /live·/live/apply·/about 전용 제목과 설명이 필요합니다. 카톡은 미리보기를 오래 기억해 두니, 고친 뒤에는 링크 끝에 ?v=2를 붙여 보내십시오</div></li>\n    <li><div class="t">2. 라이브로 가는 배너가 어디에도 없음</div><div class="m">/, /about, /strategy 상단에 띠 배너. 라이브 뒤에는 "다시보기와 자료"로 자동 전환</div></li>\n    <li><div class="t">3. 신청 페이지의 보상 약속이 두 개, 조건도 두 개</div><div class="m">"매출 인증·후기 → 영상 1개·자료 1개"와 "홍보 활용 동의 → RAS 영상 비공개 링크 바로"가 같이 있습니다. 둘 중 무엇을 받는지 헷갈리고, <b>유튜브 \'비공개\'는 남이 볼 수 없는 설정</b>입니다(링크로 보는 건 \'일부 공개\'). 그리고 보상을 홍보 동의에 걸면 "동의 안 하면 손해"가 되어 동의가 자유롭지 않게 보입니다 — 매출 인증+후기에만 걸고, 홍보 동의는 따로 두는 게 안전합니다</div></li>\n    <li><div class="t">4. 신청 페이지 부제가 확정 안 된 사례를 약속함</div><div class="m">"컨설팅 받는 분이 9주 동안 매주 뭘 했나"가 대표 문구인데, 그 사례는 당사자 답이 아직입니다. 답이 안 오면 라이브에서 약속을 못 지키게 됩니다. 부제를 바꾸고, 사례는 "라이브에서만 공개"로 두는 쪽이 안전합니다</div></li>\n    <li><div class="t">5. /live에 "사례 · 준비 중"이 그대로 보임</div><div class="m">밖에서 보면 덜 만든 페이지. "현장 사례 — 라이브에서만 공개"로</div></li>\n    <li><div class="t">6. /live에 \'두 줄 보내기\' 버튼이 없음</div><div class="m">라이브의 유일한 행동 요청이 두 줄인데, 다시보기 50명은 그걸 보낼 버튼을 페이지에서 못 찾습니다. 카톡 1:1 버튼 + 원크루 소개 링크 상자</div></li>\n    <li><div class="t">7. 메뉴에 "관리"(/admin/login)가 모든 방문자에게 보임</div><div class="m">보안 문제라기보다 정돈 안 된 인상. 메뉴에서만 뺌</div></li>\n  </ul>\n</div>\n\n<h2>② 화요일 통화 전에</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">8. 환불 기준 문서가 실제로 있어야 함</div><div class="m">/about/price에 "결제 전에 문서로 드립니다"라고 이미 적혀 있습니다. 화요일 통화에서 "그 문서 보내 주세요"가 나오면 바로 보내야 합니다. 약정서 초안이 필요하면 말씀만 주세요</div></li>\n    <li><div class="t">9. /about/price에 마감 카운트다운</div><div class="m">11/26 23:59까지. 지나면 "11월 모집 마감" 문구로 자동 전환</div></li>\n    <li><div class="t">10. 첫 화면(/)이 비회원에게 잠긴 방</div><div class="m">로그인 위에 "라이브 신청"과 "원크루가 뭔가요?" 두 버튼</div></li>\n    <li><div class="t">11. 이름 맞추기</div><div class="m">3장: /live "로버트 기요사키 4분면" ↔ 신청 페이지 "수익의 4분면". 4장 설명 끝의 "방법 1"</div></li>\n  </ul>\n</div>\n\n<h2>③ 루크님이 확인해 주셔야 하는 것</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">A. "앞으로 더 뽑을 계획 없음" vs "3번째 분은 12월로"</div><div class="m"><b>서로 부딪힙니다.</b> /about/price는 "앞으로 원크루를 더 뽑을 계획은 없습니다"인데, 제가 D-1 페이지에 써 둔 3번째 결제 희망자 응대는 "12월 첫 자리로 잡아드릴까요?"입니다. 둘 중 하나를 고르셔야 합니다 — (가) 3번째 분은 "대기 명단: 자리가 나면 먼저 연락, 그때 값은 4,500만 이상" / (나) 3명째까지 받고 "두 자리"를 고침. 저는 (가)를 권합니다. 희소성 문구를 한 번 깨면 다음 모집 때 아무도 안 믿습니다</div></li>\n    <li><div class="t">B. "작년 합류 · 올해 추산 순수익 3억" 줄</div><div class="m">이분이 지금 파트너라면 빼야 한다고 앞서 말씀드렸습니다. 아니라면, 통화에서 "근거 보여 줄 수 있나요?"에 답할 수 있는지만 확인</div></li>\n    <li><div class="t">C. 소개 첫 화면의 "교육코칭 20년"</div><div class="m">원크루 6년, 가격 이력 6년과 함께 놓이면 "20년은 어디서?"가 나옵니다. 근거 있는 숫자인지 — <b>확인 필요</b></div></li>\n    <li><div class="t">D. 회원 소식 "하반기에 합류한 회원이 … 프리미엄 등급"</div><div class="m">사례 당사자 답과 묶여 있습니다. 답이 없으면 내립니다</div></li>\n    <li><div class="t">E. 개인정보 안내의 운영 주체 "리오나퀸즈"</div><div class="m">결제 받는 사업자와 같은 이름이어야 합니다. 그리고 자료를 미국 회사(Vercel)를 거쳐 보관한다고 적혀 있는데, 국외 이전 안내 항목이 법이 요구하는 만큼 다 들어갔는지는 제가 판단할 수 없습니다 — <b>확인 필요</b> (전문가 확인 권장)</div></li>\n  </ul>\n</div>\n\n<h2>④ 잘 된 것 — 건드리지 말 것</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">/about/price 가격 계단과 계산</div><div class="m">500 → 3,900 계단, 매주 컨설팅 5년 = 정가, 월 58만. 숫자 모두 다시 계산해서 맞음. "예시 계산 · 수익 약속 아님" 표시도 붙어 있음</div></li>\n    <li><div class="t">신청 폼</div><div class="m">필수 4칸, 선택은 따로, 보관 기간·삭제 방법까지. 카운트다운 정상 작동(일·시·분·초)</div></li>\n    <li><div class="t">/strategy 36편 + 심화 15편 잠금</div><div class="m">"뼈대는 공개, 내 사업에 맞추는 건 원크루 안에서" — 원크루로 가는 가장 자연스러운 다리</div></li>\n  </ul>\n  <div class="note">휴대폰 화면 점검은 이번에 하지 못했습니다. 월요일 낮 송출 테스트 때 휴대폰으로 /live와 /live/apply를 한 번 열어 보십시오.</div>\n</div>\n\n<h2>⑤ 원크루 채팅에 붙여 넣을 프롬프트</h2>\n<div class="card">\n  <pre id="p1" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:14px;line-height:1.65;max-height:420px;overflow:auto">원크루 사이트 손볼 곳이 있어요. 내일(11/23 월) 밤 10시 라이브 전에 끝나야 하는 것부터 순서대로 부탁해요. 문구는 아래 그대로 써 주세요.\n\n[1] 카톡 미리보기(OG) — /live, /live/apply 전용으로\n지금은 어느 페이지를 카톡에 붙여도 &quot;원크루 라운지 · 회원만 들어오는 곳&quot;으로 떠요. 단톡방에 링크를 뿌리면 잠긴 방처럼 보입니다.\n- /live, /live/apply\n  og:title = 유믿음 비즈니스 빌드업 특강 · 11/23(월) 밤 10시\n  og:description = 유튜브 라이브 무료 특강. 신청하시면 단톡방으로 링크를 드려요.\n- /about, /about/price\n  og:title = 원크루 — 억대 연봉 이사를 내 사업에 모셔오는 방법\n  og:description = 평생 1:1 컨설팅. 11월은 두 분만 받습니다.\nog:image는 지금 이미지 그대로 둬도 괜찮아요.\n\n[2] 라이브 띠 배너 — /, /about, /about/price, /strategy 맨 위\n- 11/24 새벽 2시 전: 🔴 11/23(월) 밤 10시 무료 라이브 특강 — 참석 신청하기 →  (/live/apply로)\n- 11/24 새벽 2시 뒤: 📼 라이브 다시보기와 자료 →  (/live로)\n시간이 지나면 자동으로 바뀌게 해 주세요.\n\n[3] 신청 페이지 보상 문구 하나로 맞추기\n지금은 &quot;영상 1개·자료 1개&quot;와 &quot;RAS 영상을 비공개 링크로 바로&quot; 두 가지가 섞여 있어요. 그리고 &#x27;비공개&#x27;로 올린 유튜브 영상은 남이 못 봅니다. 아래 한 문장으로 바꿔 주세요.\n- 🎁 매출 인증과 후기 세 줄을 남겨 주시면, 라이브 전에 독서모임 영상(뇌 활용법 편)과 전자책 한 권을 카톡으로 보내 드려요.\n- 홍보 활용 동의는 보상 조건에서 빼 주세요. 동의 안 해도 보상은 똑같이 드립니다. (동의 체크는 그대로 두고, 따로)\n\n[4] 신청 페이지 부제\n지금 부제는 &quot;컨설팅 받는 분이 9주 동안 매주 뭘 했나&quot;인데, 이 사례는 아직 공개 여부가 정해지지 않았어요. 아래로 바꿔 주세요.\n- 단기로 번 돈을 오래 가는 수익으로 바꾸는 법 — 카피캣에서 벗어나 팔리는 사업을 만드는 순서\n\n[5] /live의 &quot;사례 · 준비 중&quot;\n밖에서 보면 덜 만든 페이지처럼 보여요. 이름을 &quot;현장 사례 — 라이브에서만 공개&quot;로 바꾸고, 신청 페이지 목차에서도 같은 이름으로 맞춰 주세요. 클릭하면 열리지 않게 두고요.\n\n[6] /live 맨 아래에 &#x27;두 줄 보내기&#x27; 상자 추가\n다시보기로 오는 분들이 할 일이 없어요. 아래 문구로 상자 하나 넣어 주세요.\n- ✉️ 오늘 들으신 분께 부탁 하나\n  지금 하시는 일 한 줄, 1년 뒤 벌고 싶은 금액 한 줄. 이 두 줄을 저한테 1:1로 보내 주세요. 화요일부터 한 분씩 직접 답장드립니다.\n  [두 줄 보내기 →] (https://open.kakao.com/o/saxpoTsg)\n  [원크루가 궁금하시면 →] (/about)\n\n[7] 위쪽 메뉴의 &quot;관리&quot; 링크 빼기\n/admin/login 링크가 모든 방문자에게 보여요. 메뉴에서만 빼 주세요(주소로 들어가는 건 그대로).\n\n[8] 이름 맞추기\n3장이 /live에서는 &quot;로버트 기요사키 4분면&quot;, 신청 페이지에서는 &quot;수익의 4분면&quot;이에요. &quot;로버트 기요사키 4분면&quot;으로 맞춰 주세요. 4장 설명의 &quot;내가 번 돈을 굴리는 방법 1&quot;에서 끝의 &quot;1&quot;은 빼 주세요.\n\n[9] /about/price에 마감 카운트다운\n&quot;11월 26일(목) 밤에 닫습니다&quot; 아래에 11/26 23:59까지 남은 시간을 넣어 주세요. 시간이 지나면 &quot;11월 모집을 마쳤습니다. 다음 모집은 정해지지 않았고, 열리면 4,500만 원 이상입니다.&quot;로 바뀌게 해 주세요.\n\n[10] 첫 화면(/) — 회원 아닌 분이 들어왔을 때\n지금은 로그인 화면이 먼저 보여서 잠긴 곳처럼 느껴져요. 로그인 버튼 위에 두 개를 크게 넣어 주세요.\n- 🎤 11/23 라이브 특강 신청 → /live/apply\n- 🙋 원크루가 뭔가요? → /about\n\n다 끝나면 바뀐 페이지 주소와 각각 무엇이 바뀌었는지 짧게 알려 주세요.</pre>\n  <button onclick="cp(\'p1\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">프롬프트 복사하기</button>\n  <div class="note" style="margin-top:8px">③의 A~E는 프롬프트에 넣지 않았습니다. 루크님 답이 오면 그때 고칩니다.</div>\n</div>\n\n<div class="src">\n  근거 · 11/22 Chrome에서 직접 연 페이지: luke-onecrew.vercel.app의 /, /about, /about/price, /live, /live/apply, /strategy (본문 텍스트·링크·og 메타) · OG 값은 /live에서 읽음("원크루 라운지 / 원크루 회원만 들어오는 곳입니다…") · 가격 계산은 직접 재계산 · 법적 판단은 하지 않음\n</div>\n<script>\nfunction cp(id,btn){var t=document.getElementById(id).innerText;\n function done(){var o=btn.textContent;btn.textContent=\'복사됨 ✓\';btn.style.background=\'#3d9273\';setTimeout(function(){btn.textContent=o;btn.style.background=\'#12b2a6\'},1500);}\n if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(done,function(){fb(t);done();});}else{fb(t);done();}}\nfunction fb(t){var a=document.createElement(\'textarea\');a.value=t;a.style.position=\'fixed\';a.style.opacity=\'0\';document.body.appendChild(a);a.select();try{document.execCommand(\'copy\')}catch(e){}document.body.removeChild(a);}\n</script>\n'

# ---------------------------------------------------------------- 강의안 점검
LECREVIEW = '<div class="hero">\n  <h1>라이브 강의안 점검 — 끊기는 곳</h1>\n  <div class="sub">11/23(월) 19시 · /live 1·2·3·6·4·5장·부록을 진행 순서대로 직접 읽고 정리 · 맨 아래 원크루 채팅용 프롬프트</div>\n  <div class="goal">\n    <div><b>5곳</b><span>장 사이가 끊김</span></div>\n    <div><b>1곳</b><span>마무리 페이지 없음</span></div>\n    <div><b>3장</b><span>내용이 얇음 (3·6·4장)</span></div>\n    <div><b><span class="dday" data-due="2026-11-23T22:00:00+09:00"></span></b><span>라이브</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">총평 — 앞은 두껍고 뒤는 얇습니다</h3>\n  <p style="margin:0 0 10px">1장(11장면), 2장(11장면), 5장(12장면)은 탄탄합니다. 그런데 <b>3장 3장면, 6장 3장면, 4장 2장면</b>입니다. 이 세 장에 50분을 잡아 두었는데 화면이 금방 끝납니다. 이 50분은 루크님이 말로 채우셔야 합니다.</p>\n  <p style="margin:0">그리고 <b>장이 끝날 때 "그래서 다음 장은…"이라는 연결이 다섯 곳에서 빠져 있습니다.</b> 특히 3장은 S→B→I로 끝나서 다음에 4장(I)이 올 것 같은데, 실제로는 6장으로 넘어갑니다. 듣는 분이 길을 잃는 자리가 여기입니다. 마지막으로, 오늘의 유일한 행동 요청인 <b>"두 줄 보내기"가 강의 흐름 안에 없습니다.</b> 마무리 페이지가 없기 때문입니다.</p>\n</div>\n\n<h2>① 끊기는 곳 다섯</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">2장 → 3장</div><div class="m">난닝구 사례(2-11)로 끝나고 "그래서"가 없습니다. 사례가 2장의 계단과 어떻게 이어지는지 한 줄이 필요합니다 — 난닝구도 따라 팔기에서 시작해 이름을 세웠다</div></li>\n    <li><div class="t">3장 → 6장</div><div class="m">3-3 마지막 줄이 "원크루는 그래서 프로그램부터 같이 깝니다." 입니다. 강의 한가운데서 갑자기 원크루가 나오고, "프로그램"은 설명된 적이 없습니다. 이 자리에는 "S를 B로 옮기는 방법이 다음 6장"이라는 다리가 와야 합니다</div></li>\n    <li><div class="t">6장 안, 그리고 6장 → 4장</div><div class="m">6-1 그림에 <b>"브랜드 = 브랜드"</b>라고 적혀 있습니다(오류로 보임). 2장 2-8에서 이미 유통·지식창업·브랜딩을 자세히 설명했기 때문에 6장은 같은 말을 반복하는 것처럼 들립니다. "2장에서는 하나만 고르라 했고, 6장은 셋이 서로 키우는 이야기"라고 구분해 주면 반복이 아니라 다음 단계가 됩니다. 6장은 "그래서"가 하나도 없습니다</div></li>\n    <li><div class="t">4장 → 5장</div><div class="m">투자 주의 문구로 끝납니다. 다음 장으로 가는 한 줄이 없습니다</div></li>\n    <li><div class="t">5장 끝</div><div class="m">5-12 정리 뒤에 듣는 분 쪽으로 돌아오는 말이 없습니다. "오늘 1장부터 본 계단의 끝이 여기"라는 한 줄이 강의 전체를 묶어 줍니다</div></li>\n  </ul>\n</div>\n\n<h2>② 빠진 것 — 마무리 페이지</h2>\n<div class="card red">\n  <p style="margin:0 0 8px">/live 진행표에는 "마무리 · 질문 받고 끝내기 5분"이 있는데 <b>페이지가 없습니다.</b> 부록이 마지막 장입니다. 그러면 두 줄 보내기도, 원크루 한 줄도, 11/26 마감도 화면에 나오지 않고 루크님 말로만 지나갑니다. 다시보기로 보는 분에게는 아예 없습니다.</p>\n  <p style="margin:0">마무리 페이지 한 장: <b>오늘 한 장 요약 → 두 줄 보내기 버튼 → 원크루 한 줄과 마감</b>. 원크루는 여기서 딱 한 번, 작게 나옵니다.</p>\n</div>\n\n<h2>③ 루크님이 말로 채울 곳 — 얇은 세 장</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">3장 4분면 (15분, 화면 3장)</div><div class="m">화면은 3분이면 끝납니다. 루크님 이야기로 채우세요 — "저도 S였던 시절", 내가 빠져도 도는 것을 처음 만든 때. 숫자보다 경험담 하나가 여기서 제일 힘이 셉니다</div></li>\n    <li><div class="t">6장 세 파이프라인 (20분, 화면 3장)</div><div class="m">다이어트 예시는 이름만 있고 이야기가 없습니다. /strategy 01 "트리플 플라이휠"의 책 쓴 의사 이야기를 말로 풀거나, 루크님 자신의 세 파이프(위탁·강의·도구)를 예로 드시면 됩니다</div></li>\n    <li><div class="t">4장 투자 (15분, 화면 2장)</div><div class="m">"특정 상품을 권하지 않는다"는 선은 지키되, 2장에서 나온 "발판 수익의 2~3할만 새 쪽에" 같은 <b>비율로 떼어 두는 습관</b> 이야기로 채우면 4장이 2장과 이어집니다</div></li>\n  </ul>\n</div>\n\n<h2>④ 작은 것</h2>\n<div class="card">\n  <ul class="list">\n    <li><div class="t">2-4 "하루 10건 → 한 달 매출 1,000만 원", 2-6 "자리 잡으면 남는 돈 500~1,000만 원"</div><div class="m">공개 라이브에서 단정형 숫자는 약속처럼 들립니다. "수강생 가운데 숙제를 지킨 분들 기준, 사람마다 다름" 한 줄을 붙이세요. 1-3에서 "1,000만 원 팔아도 100만 원 남을 수 있다"고 했으니, 2-4의 1,000만 원은 \'매출\'이라고 말로 한 번 더 짚어 주세요</div></li>\n    <li><div class="t">같은 것을 부르는 말이 셋</div><div class="m">1장 "단기 사업", 2장 "발판", 4·6장 "캐시카우". 3장에서 한 번 "단기 사업 = 발판 = 캐시카우, 다 같은 말입니다"라고 말로 묶어 주세요</div></li>\n    <li><div class="t">진행표의 사례 25분</div><div class="m">사례가 빠지면 전체가 약 2시간입니다. 진행표에서 빼고 시간을 고쳐 두세요</div></li>\n  </ul>\n</div>\n\n<h2>⑤ 원크루 채팅에 붙여 넣을 프롬프트</h2>\n<div class="card">\n  <pre id="p1" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:14px;line-height:1.65;max-height:460px;overflow:auto">오늘 밤 10시 라이브 전에 강의안(/live 아래 장들) 흐름을 고쳐 주세요. 장과 장 사이가 뚝 끊기는 곳에 이어 주는 문장을 넣는 일이 대부분이에요. 문구는 아래 그대로 써 주세요. 디자인은 지금 쓰는 &#x27;그래서&#x27; 상자와 같게요.\n\n[1] 2장 맨 끝 (2-11 난닝구 결말 다음)에 &#x27;그래서&#x27; 상자 추가\n그래서 — 난닝구도 동대문 옷을 떼다 파는 &#x27;따라 팔기&#x27;에서 시작했습니다. 다른 점은 거기서 멈추지 않고 &#x27;난닝구&#x27;라는 이름을 세운 것입니다. 3장에서 그 차이를 네 칸으로 봅니다.\n\n[2] 3장 3-3 마지막 줄 바꾸기\n지금: &quot;원크루는 그래서 프로그램부터 같이 깝니다.&quot;\n바꿀 것(그래서 상자로): 그래서 — 스토어 하나(S)를 B로 옮기는 방법이 다음 6장의 세 파이프라인입니다. B에서 번 돈이 I로 가는 길은 그다음 4장에서 봅니다.\n\n[3] 6장\n- 6-1 위쪽 설명에 한 줄 추가: 2장에서는 셋 가운데 하나만 고르라고 했습니다. 6장은 셋이 다 열렸을 때 서로를 어떻게 키우는지입니다.\n- 6-1 그림의 왼쪽 이름 바꾸기: &quot;캐시카우 = 유통 / 고부가가치 = 지식창업 / 브랜드 = 브랜드&quot; → &quot;현금 = 유통 / 높은 마진 = 지식창업 / 이름 = 브랜드&quot;\n- 2장 2-8의 &quot;브랜딩&quot;을 &quot;브랜드&quot;로 바꿔 두 장의 말을 맞춰 주세요.\n- 6-2 아래에 &#x27;그래서&#x27; 상자 추가: 그래서 — 유튜브가 손님을 데려오고, 책이 믿음을 만들고, 단백질 가루가 돈을 남깁니다. 셋이 서로의 손님을 서로에게 보냅니다. (자세한 이야기 → 01 트리플 플라이휠 링크)\n- 6-3 아래에 &#x27;그래서&#x27; 상자 추가: 그래서 — 파이프가 셋이 되면 남는 돈이 생깁니다. 그 돈을 어디에 두느냐가 다음 4장입니다.\n\n[4] 4장 4-2 맨 아래(주의 문구 위)에 &#x27;그래서&#x27; 상자 추가\n그래서 — 투자는 번 돈을 지키고 불리는 길입니다. 마지막으로, 키운 사업 자체를 돈으로 바꾸는 길이 5장입니다.\n\n[5] 5장 5-12 정리 아래에 &#x27;그래서&#x27; 상자 추가\n그래서 — 따라 팔기로 번 돈은 나를 먹여 살리고, 내 이름으로 만든 것은 팔 수 있는 자산이 됩니다. 오늘 1장부터 본 계단의 끝이 여기입니다.\n\n[6] 2장 숫자에 작은 글씨 한 줄씩\n- 2-4 아래: 멘토루크 수강생 가운데 숙제를 지킨 분들을 기준으로 든 예입니다. 결과는 사람마다 다릅니다.\n- 2-6 아래: 같은 문장\n\n[7] 마무리 페이지 새로 만들기 — /live/closing (진행 순서 9/9 · 약 5분)\n부록 페이지의 &#x27;다음 순서&#x27;를 여기로 이어 주세요. /live 목차의 &#x27;마무리 · 질문 받고 끝내기&#x27;도 이 페이지로 연결해 주세요.\n\n내용:\n(제목) 오늘 한 장으로\n1. 단기로 벌고 — 1·2장\n2. 내가 빠져도 돌게 만들고 — 3·6장\n3. 번 돈은 일하게, 키운 것은 팔 수 있게 — 4·5장\n\n(상자) ✉️ 오늘 들으신 분께 부탁 하나\n지금 하시는 일 한 줄, 1년 뒤 벌고 싶은 금액 한 줄. 이 두 줄을 저한테 1:1로 보내 주세요. 화요일부터 한 분씩 직접 답장드립니다.\n[두 줄 보내기 →] https://open.kakao.com/o/saxpoTsg\n\n(작은 상자) 이 계단을 혼자 오르기 어려우시면, 같이 오르는 자리가 원크루입니다. 11월은 두 분만 받고, 목요일(11/26) 밤에 닫습니다.\n[원크루 소개 →] /about\n\n[8] /live 진행표\n- &#x27;사례 · 준비 중&#x27; 줄(25분)을 빼 주세요. 목차의 &#x27;현장 사례&#x27;도 빼 주세요.\n- &#x27;마무리&#x27; 줄을 /live/closing으로 연결해 주세요.\n- 전체 시간을 &quot;약 2시간&quot;으로 고쳐 주세요.\n\n다 끝나면 고친 페이지 주소를 순서대로 알려 주세요.</pre>\n  <button onclick="cp(\'p1\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">프롬프트 복사하기</button>\n  <div class="note" style="margin-top:8px">마무리 페이지의 "11월은 두 분"은 지금 사이트 공지 기준입니다. 3명으로 바꾸기로 하시면 이 줄만 고치면 됩니다.</div>\n</div>\n\n<div class="src">근거 · 11/23 19시 Chrome에서 직접 연 /live/money-map, beyond-copycat, quadrant, pipelines, invest, exit, tips 본문 · 장면 수는 페이지의 번호(1-1 등) 기준</div>\n<script>\nfunction cp(id,btn){var t=document.getElementById(id).innerText;\n function done(){var o=btn.textContent;btn.textContent=\'복사됨 ✓\';btn.style.background=\'#3d9273\';setTimeout(function(){btn.textContent=o;btn.style.background=\'#12b2a6\'},1500);}\n if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(done,function(){fb(t);done();});}else{fb(t);done();}}\nfunction fb(t){var a=document.createElement(\'textarea\');a.value=t;a.style.position=\'fixed\';a.style.opacity=\'0\';document.body.appendChild(a);a.select();try{document.execCommand(\'copy\')}catch(e){}document.body.removeChild(a);}\n</script>\n'

# ---------------------------------------------------------------- 정리본 온도별 설계
RECAPDESIGN = '<div class="hero">\n  <h1>정리본 온도별 화면 — 설계</h1>\n  <div class="sub">11/24 · 공방은 \'알아보는 문\', 원크루는 \'보여 주는 방\' · 프롬프트 2개(공방 채팅용, 원크루 채팅용)</div>\n  <div class="goal">\n    <div><b>공방</b><span>누구인지 알아봄 (자동 로그인)</span></div>\n    <div><b>원크루</b><span>정리본·상담 (고가 맥락)</span></div>\n    <div><b>링크 1개</b><span>단톡방엔 /go/recap 하나만</span></div>\n    <div><b><span class="dday" data-due="2026-11-26T23:59:00+09:00"></span></b><span>마감</span></div>\n  </div>\n</div>\n\n<div class="card accent">\n  <h3 style="margin:0 0 8px">결론 — 둘 중 하나가 아니라, 입구는 공방, 방은 원크루</h3>\n  <p style="margin:0 0 10px"><b>누구인지 알아보는 건 공방이 압도적으로 유리합니다.</b> 신청자 129명 중 102명이 공방 회원이고, 대부분 자동 로그인입니다. 반대로 원크루 사이트는 주소(도메인)가 달라서 공방 로그인이 넘어가지 않습니다. 원크루에서만 하면 대부분이 \'누군지 모름\'으로 보입니다.</p>\n  <p style="margin:0"><b>그런데 3,500만 원짜리 이야기는 원크루에서 해야 합니다.</b> 공방은 몇만 원짜리 도구를 사는 곳이라, 그 화면에 원크루 상담을 띄우면 원크루 값이 같이 가벼워집니다. 그래서 <b>단톡방 링크는 공방 주소 하나(/go/recap)</b>로 보내고, 공방이 누구인지 알아본 뒤 표를 붙여 원크루 정리본으로 넘깁니다.</p>\n</div>\n\n<h2>① 흐름</h2>\n<div class="card">\n  <ol style="margin:0;padding-left:20px;line-height:1.9">\n    <li><b>단톡방</b>에 giantstoolbox.com/go/recap 링크</li>\n    <li><b>공방</b>이 로그인 확인 → 온도표에서 온도 찾기 → 7일짜리 표(토큰)를 붙여 원크루로 넘김. 로그인 안 했으면 표 없이 넘김</li>\n    <li><b>원크루 /live/recap</b>이 표를 읽어 온도 확인 → 주소창에서 표를 바로 지움(링크를 남에게 보내도 내 화면이 안 뜨게) → 맨 위 상자를 온도에 맞춰 보여 줌</li>\n    <li>누른 버튼·통화 신청·진단 결과 → <b>공방 온도표</b>로 돌아와 쌓임</li>\n  </ol>\n  <div class="note" style="margin-top:8px">공방 첫 화면에도 신청자에게만 "어제 강의 정리본" 카드를 띄웁니다. 단톡방을 안 보는 분도 공방에 들어오면 같은 문으로 들어옵니다.</div>\n</div>\n\n<h2>② 온도별 맨 위 상자</h2>\n<div class="card">\n  <div class="wrapx"><table>\n    <thead><tr><th style="width:18%">온도</th><th>보여 줄 것</th><th style="width:24%">목적</th></tr></thead>\n    <tbody>\n      <tr><td><b>매우 뜨거움</b></td><td>📞 15분 통화 시간 고르기 · 11월 두 자리 · 목요일 마감 · 묻고 답하기</td><td>문의로 바로</td></tr>\n      <tr><td><b>뜨거움</b></td><td>💬 한 줄만 남겨 주세요 (카톡) · 원크루 소개</td><td>물어볼 이유</td></tr>\n      <tr><td>따뜻함·미지근</td><td>🧭 내 칸 진단 (질문 3개)</td><td>내 위치 깨닫기 + 형편 정보</td></tr>\n      <tr><td>기본(차가움·모름)</td><td>✉️ 두 줄 보내기 · "공방 로그인하면 맞춤 안내"</td><td>다시 오게</td></tr>\n      <tr><td>통화 신청함</td><td>✅ 신청 받았어요, 시간 맞춰 연락</td><td>재촉하지 않기</td></tr>\n      <tr><td>원크루 회원</td><td>상자 없음</td><td>기존 회원에게 영업 안 함</td></tr>\n    </tbody>\n  </table></div>\n</div>\n\n<h2>③ 꼭 지킬 규칙</h2>\n<div class="card red">\n  <ul class="list">\n    <li><div class="t">본 것을 아는 티 내지 않기</div><div class="m">"비용 보셨네요", "자주 오셨네요" 금지. 버튼과 순서만 달라집니다</div></li>\n    <li><div class="t">표(토큰)에 이름·연락처 넣지 않기</div><div class="m">회원 번호와 온도만. 서명하고 7일 뒤 만료. 읽자마자 주소창에서 지우기</div></li>\n    <li><div class="t">대표님 메모 \'기다리기\'는 따뜻함으로</div><div class="m">형편을 말씀하신 분께 상담 버튼이 뜨면 안 됩니다</div></li>\n    <li><div class="t">정원·마감이 화면에 반영되게</div><div class="m">통화 12건 차면 \'대기\', 11/26 23:59 지나면 원크루 문구 모두 내림</div></li>\n    <li><div class="t">개인정보 안내에 한 줄</div><div class="m">"로그인한 회원은 활동에 맞춰 안내 문구가 달라질 수 있습니다"</div></li>\n  </ul>\n</div>\n\n<h2>④ 공방 채팅에 넣을 프롬프트 (먼저)</h2>\n<div class="card">\n  <pre id="p1" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:14px;line-height:1.65;max-height:420px;overflow:auto">원크루 라이브 &#x27;정리본&#x27;으로 가는 입구를 공방에 만들어 주세요. 공방은 회원 대부분이 자동 로그인 상태라서, 누가 들어왔는지 알 수 있는 곳이 여기예요. 내용은 원크루 사이트에 있고, 공방은 &#x27;누구인지 알아보고 원크루로 보내는 문&#x27; 역할만 합니다.\n\n[1] 입구 주소 만들기: giantstoolbox.com/go/recap\n- 로그인한 회원이면: 온도표에서 그 회원의 지금 온도(매우 뜨거움 / 뜨거움 / 따뜻함 / 미지근 / 차가움)와 &#x27;통화 신청함&#x27; 여부를 찾아서, 짧은 표(토큰)를 만들어 원크루로 보냅니다.\n  → https://luke-onecrew.vercel.app/live/recap?k=토큰\n- 토큰 안에는 회원 번호와 온도만, 이름·연락처는 넣지 마세요. 서명해서 위조할 수 없게, 7일 뒤 만료되게 해 주세요.\n- 로그인하지 않았으면: 토큰 없이 https://luke-onecrew.vercel.app/live/recap 으로 보냅니다.\n- 원크루 회원이면 온도 대신 &#x27;회원&#x27;으로 보냅니다(원크루 안내를 띄우지 않으려고).\n- 대표님 메모에 &#x27;기다리기&#x27;가 있는 분은 온도와 상관없이 &#x27;따뜻함&#x27;으로 보냅니다.\n\n[2] 공방 첫 화면 카드 (라이브 신청자에게만)\n로그인한 회원 중 라이브 신청자에게만, 첫 화면 위쪽에 카드 하나:\n  📼 어제 강의 정리본이 올라왔어요\n  다시보기와 강의 자료, PDF로도 받으실 수 있어요.\n  [정리본 보기 →] (/go/recap)\n11/27 자정이 지나면 카드를 내려 주세요.\n\n[3] 온도를 원크루가 물어볼 수 있게\n원크루 사이트가 토큰을 주면 그 회원의 온도를 돌려주는 확인 창구를 만들어 주세요(원크루 사이트만 부를 수 있게).\n\n[4] 온도표에 칸 더하기\n&#x27;정리본 열어 봄&#x27;, &#x27;맨 위 상자에서 누른 것&#x27;, &#x27;통화 신청&#x27;, &#x27;내 칸 진단 결과(한 달에 남는 돈)&#x27;. 맨 위 요약에 &#x27;원크루 통화 신청 n건&#x27;을 가장 크게 보여 주세요.\n\n다 되면 /go/recap을 로그인한 상태와 로그아웃한 상태에서 각각 눌러 본 결과를 알려 주세요.</pre>\n  <button onclick="cp(\'p1\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">공방 프롬프트 복사</button>\n</div>\n\n<h2>⑤ 원크루 채팅에 넣을 프롬프트 (그다음)</h2>\n<div class="card">\n  <pre id="p2" style="white-space:pre-wrap;word-break:keep-all;margin:0;padding:12px;border-radius:10px;background:var(--bg2,rgba(127,127,127,.08));font-family:inherit;font-size:14px;line-height:1.65;max-height:420px;overflow:auto">/live/recap에서 공방이 보내 준 토큰(k)을 읽어, 사람마다 맨 위 상자를 다르게 보여 주세요. 정리본 페이지 본문은 지금 만들고 있는 그대로 둡니다.\n\n[1] 토큰 처리\n- 주소에 k가 있으면 공방에 물어 온도를 받고, 이 브라우저에 기억해 둔 뒤 주소창에서 k를 바로 지워 주세요. (링크를 남에게 보내도 그 사람에게 내 화면이 뜨지 않게)\n- k가 없으면 이 브라우저에 기억해 둔 온도를 쓰고, 그것도 없으면 &#x27;기본&#x27;.\n- 어떤 화면에서도 &quot;비용을 보셨네요&quot;, &quot;자주 오셨네요&quot; 같은 말은 쓰지 않습니다.\n\n[2] 맨 위 상자 (온도별)\n- 매우 뜨거움:\n  📞 원크루가 궁금하시면 15분 통화로 직접 답해 드려요.\n  11월은 두 자리, 목요일(11/26) 밤에 마감합니다.\n  [통화 시간 고르기] → 이름·연락처·편한 시간(화·수·목 칸)·궁금한 것 한 줄\n  아래 작은 글씨: [원크루 묻고 답하기] · 마감까지 남은 시간\n- 뜨거움:\n  💬 들으시면서 &quot;내 사업에 대 보면 어떻지?&quot; 싶으셨다면, 한 줄만 남겨 주세요. 직접 답장드려요.\n  [1:1로 물어보기] https://open.kakao.com/o/saxpoTsg  ·  [원크루 소개] /about\n- 따뜻함·미지근:\n  🧭 나는 지금 몇 번째 칸일까요? 질문 세 개면 나옵니다.\n  [내 칸 진단하기] /live/check\n- 기본(차가움·모름):\n  ✉️ 지금 하시는 일 한 줄, 1년 뒤 벌고 싶은 금액 한 줄. 두 줄만 보내 주세요.\n  [두 줄 보내기] (사이트 안 폼)\n  아래 작은 글씨: 공방에 로그인하시면 나에게 맞는 안내가 보여요 → giantstoolbox.com/go/recap\n- 통화 신청함:\n  ✅ 통화 신청 받았어요. 말씀하신 시간에 맞춰 연락드릴게요.\n- 원크루 회원:\n  상자 없이 본문만.\n\n[3] 마감과 정원\n- 통화 신청이 12건이 차면 매우 뜨거움 상자를 &quot;이번 주 통화 칸이 다 찼어요. 대기로 남겨 주시면 순서대로 연락드릴게요.&quot;로 바꿔 주세요.\n- 11/26 23:59가 지나면 원크루 문구를 모두 내리고 &quot;11월 모집을 마쳤습니다&quot;로 바꿔 주세요.\n\n[4] 기록\n정리본 열기, 보여 준 상자, 누른 버튼, 통화 신청, 진단 결과를 공방 온도표로 보내 주세요.\n\n[5] 개인정보 안내에 한 줄 추가\n&quot;로그인한 회원은 활동에 맞춰 이 페이지의 안내 문구가 달라질 수 있습니다.&quot;\n\n다 되면 온도별로 상자가 바뀌는 화면을 하나씩 확인한 결과를 알려 주세요.</pre>\n  <button onclick="cp(\'p2\',this)" style="margin-top:10px;width:100%;padding:12px;border:0;border-radius:10px;font-size:15px;font-weight:700;cursor:pointer;background:#12b2a6;color:#fff">원크루 프롬프트 복사</button>\n  <div class="note" style="margin-top:8px">두 채팅이 서로 맞춰야 하는 건 \'토큰을 주고받는 방법\' 하나입니다. 공방이 먼저 만들고 그 방법을 알려 주면, 그 답을 원크루 채팅에 그대로 붙여 넣으세요.</div>\n</div>\n\n<div class="src">근거 · 11/24 공방 온도표(신청자 129명 중 공방 계정 102명, 누구인지는 신청 기기나 공방 로그인일 때만 앎) · 원크루(luke-onecrew.vercel.app)와 공방(giantstoolbox.com)은 같은 DB를 쓰지만 주소가 달라 로그인 상태가 자동으로 넘어가지 않음(브라우저 쿠키는 주소별) · 설계와 문구는 제 제안</div>\n<script>\nfunction cp(id,btn){var t=document.getElementById(id).innerText;\n function done(){var o=btn.textContent;btn.textContent=\'복사됨 ✓\';btn.style.background=\'#3d9273\';setTimeout(function(){btn.textContent=o;btn.style.background=\'#12b2a6\'},1500);}\n if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(done,function(){fb(t);done();});}else{fb(t);done();}}\nfunction fb(t){var a=document.createElement(\'textarea\');a.value=t;a.style.position=\'fixed\';a.style.opacity=\'0\';document.body.appendChild(a);a.select();try{document.execCommand(\'copy\')}catch(e){}document.body.removeChild(a);}\n</script>\n'

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    write(os.path.join(base, "index.html"), page("홈", INDEX, root="./"))
    write(os.path.join(base, "roadmap", "index.html"), page("돈 버는 로드맵", ROADMAP))
    write(os.path.join(base, "priority", "index.html"), page("우선순위", PRIORITY))
    write(os.path.join(base, "people", "index.html"), page("사람별 현황", PEOPLE))
    write(os.path.join(base, "schedule", "index.html"), page("일정 도식", SCHEDULE))
    write(os.path.join(base, "invader", "index.html"), page("인베이더 종료 대비", INVADER))
    write(os.path.join(base, "maven", "index.html"), page("메이브님 공동 액션 플랜", MAVEN))
    write(os.path.join(base, "chowol", "index.html"), page("초월스토리 강사 협업", CHOWOL))
    write(os.path.join(base, "pilot", "index.html"), page("파일럿 강사 결정", PILOT))
    write(os.path.join(base, "relocation", "index.html"), page("10/16 등기 — 등기부 확인 끝", RELOCATION))
    write(os.path.join(base, "iros", "index.html"), page("등기부 열람 — 클릭 순서", IROS))
    write(os.path.join(base, "registry-prep", "index.html"), page("등기 변경 — 준비물 체크리스트", PREP))
    write(os.path.join(base, "registry-forms", "index.html"), page("등기 서류 — 다 만들어 뒀습니다", FORMS))
    write(os.path.join(base, "park", "index.html"), page("박종혁 본부장 협업 — 평가", PARK))
    write(os.path.join(base, "vault", "index.html"), page("셀프 등기 · 정관 찾기 · 서류 보관", VAULT))
    write(os.path.join(base, "jiyoung-prompt", "index.html"), page("지영 원장 빌드업 페이지 — 프롬프트", JYPROMPT))
    write(os.path.join(base, "jiyoung-survey", "index.html"), page("지영 설문지 발표 — 쪽마다 할 말", SURVEYTALK))
    write(os.path.join(base, "crew-prompt", "index.html"), page("크루원 사업 구조화 페이지 — 프롬프트", CREWPROMPT))
    write(os.path.join(base, "credit", "index.html"), page("신용점수 — KCB 622 / NICE 750", CREDIT))
    write(os.path.join(base, "money", "index.html"), page("재정 정리 — 무엇부터 털어야 하나", MONEY))
    write(os.path.join(base, "corp", "index.html"), page("힐링디어스 → 셀러들의 수다", CORP))
    write(os.path.join(base, "universe", "index.html"), page("사업 유니버스", universe_html()))
    write(os.path.join(base, "philosophy", "index.html"), page("삼각 파이프라인", PHILOSOPHY))
    write(os.path.join(base, "platform", "index.html"), page("강의 플랫폼 전략", PLATFORM))
    write(os.path.join(base, "guides", "index.html"), page("할 일 설명서", guide_index_html()))
    write(os.path.join(base, "grants", "index.html"), page("정부지원사업", GRANTS))
    write(os.path.join(base, "status", "index.html"), page("상황판", STATUS))
    write(os.path.join(base, "engine", "index.html"), page("식스 엔진 — 6개 수익 프로젝트", ENGINE))
    write(os.path.join(base, "map", "index.html"), page("지금 어디 있는가 — 과거·현재·미래", MAP))
    write(os.path.join(base, "ilsip", "index.html"), page("일십백천 — 유지할 것과 바꿀 것", ILSIP))
    write(os.path.join(base, "review", "index.html"), page("전략 재점검 — 남에게 가르친 것과 자기 회사", REVIEW))
    write(os.path.join(base, "park-contract", "index.html"), page("민트(박종혁) — 1차 계약서", CONTRACT))
    write(os.path.join(base, "park-terms", "index.html"), page("협업 조건 정리 — 멘토루크 × 민트", TERMS))
    write(os.path.join(base, "cash", "index.html"), page("11월 ~ 2월 — 들어올 돈과 나갈 돈", CASH))
    write(os.path.join(base, "oct23", "index.html"), page("10월 23일 — 세 대화", OCT23))
    write(os.path.join(base, "pd", "index.html"), page("조윤호 PD — 장기 파트너십 설계", PDDEAL))
    write(os.path.join(base, "pd-long", "index.html"), page("채널 운영 — 비용을 어떻게 잡나", PDLONG))
    write(os.path.join(base, "gaeul-contract", "index.html"), page("가을 대표님 계약서 — 괜찮은가", GAEULC))
    write(os.path.join(base, "pd-cost", "index.html"), page("PD 촬영비 — 민트님께 드릴 내용", PDCOST))
    write(os.path.join(base, "meetings", "index.html"), page_shared("회의록", MEETHUB))
    write(os.path.join(base, "min1030", "index.html"), page_shared("10/30 회의록", MIN1030))
    write(os.path.join(base, "min1104", "index.html"), page_shared("11/4 회의록", MIN1104))
    write(os.path.join(base, "min1111", "index.html"), page_shared("11/11 회의록", MIN1111))
    write(os.path.join(base, "exit300", "index.html"), page("300억 엑시트 — 가능한가", EXIT300))
    write(os.path.join(base, "cash-week", "index.html"), page("이번 주 — 현금 5일 작전", CASHWEEK))
    write(os.path.join(base, "onecrew-push", "index.html"), page("원크루 — 이번 주 2명, 데이터로 본 길", OCPUSH))
    write(os.path.join(base, "today-1117", "index.html"), page("오늘 — 11/17 (화)", TODAY1117))
    write(os.path.join(base, "onecrew-5day", "index.html"), page("원크루 5일 작전 — 이벤트로 2~3명", OC5))
    write(os.path.join(base, "today-1118", "index.html"), page("오늘 — 11/18 (수)", TODAY1118))
    write(os.path.join(base, "review-system", "index.html"), page("후기 자산 시스템 — 이번 특강부터", REVIEWSYS))
    write(os.path.join(base, "live-plan", "index.html"), page("월요일 라이브 — 구성안 v1", LIVEPLAN))
    write(os.path.join(base, "live-forecast", "index.html"), page("월요일 라이브 — 몇 명이 오고, 몇 명이 사나", FORECAST))
    write(os.path.join(base, "live-d1", "index.html"), page("라이브 D-1 — 남은 준비 전부", LIVED1))
    write(os.path.join(base, "room-msg", "index.html"), page("단톡방 메시지 7통", ROOMMSG))
    write(os.path.join(base, "site-audit", "index.html"), page("원크루 사이트 점검 — 손볼 곳 목록", SITEAUDIT))
    write(os.path.join(base, "lecture-review", "index.html"), page("라이브 강의안 점검 — 끊기는 곳", LECREVIEW))
    write(os.path.join(base, "recap-design", "index.html"), page("정리본 온도별 화면 — 설계", RECAPDESIGN))
    for g in GUIDES:
        write(os.path.join(base, "guides", g["slug"], "index.html"), page(g["title"], guide_page_html(g), root="../../"))
    write(os.path.join(base, "sources", "index.html"), page("출처·갱신 방법", SOURCES))
    print("built", UPDATED)

if __name__ == "__main__":
    main()
