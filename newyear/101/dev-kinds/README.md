# 題型勾選、自訂題數、手寫題（2026-12-28 加入）

這一批改動是直接改在 `newyear/101/index.html`（成品）上的。
如果之後要從別處的原始檔重新產生 index.html，請先把這批改動併進去，不然會被蓋掉：

- `patch.py`：全部的改動（對成品 index.html 做字串取代；把檔名 `orig.html` 換成要改的檔就能重跑）
- `skmatch.js`：寫字板的筆畫判定
- `zy.json`、`poly.json`：南一一、二年級的注音和多音字題目
- `conv.py`：把教育部筆順資料轉成 `sk/` 裡一課一個檔

## 2026-12-28 補充：加入康軒一年級上學期

- `orig.html` 是套用 `patch.py` 之前的版本（已含康軒一上的題庫 K1）。要再改，請從這一份開始套 `patch.py`。
- `patch.py` 有一處跟著改了：一年級魔王題改讀 `BOSS1[版本+年級]`（南一1、康軒1）。
- `zy.json` 多了「康軒1」的注音；`sk/k1-01～06.js` 是康軒一上六課的筆順。
- `kai2.woff2` 多了「陪」字。

## 2026-12-28 補充：低年級注音

- 一、二年級國語的班級，學生平板整個畫面改用注音字型 `zy.woff2`（ㄅ字嗨注音標楷的子集，ButTaiwan/bpmfvs，Apache 2.0）。
- 做法在 `zy/`：`patch.py` 套完之後再跑 `zy_patch.py`（把 `zy.js`、`zy.css`、`table.json` 放進去）。破音字用異體字選擇子，規則表由 `zybuild.py` 產生。
- 頁面裡多了新的國字時要重跑 `zybuild.py --font`，不然新字沒有注音。

## 2026-12-29 補充：加入康軒二年級上學期

- `orig.html` 已含康軒二上題庫 K2；二年級魔王題改讀 `BOSS2[版本+年級]`。
- `zy.json`、`poly.json` 多了「康軒2」；`sk/k2-01～12.js` 是筆順；`kai2.woff2`、`zy.woff2` 補了新字。
