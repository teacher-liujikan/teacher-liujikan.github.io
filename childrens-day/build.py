#!/usr/bin/env python3
"""熱氣球搶地盤（兒童節）＝「點亮 101」的題庫、開班、手寫板 ＋ overlay.html 的新玩法。
點亮 101 更新題庫以後，在這個資料夾執行 `python3 build.py` 就會重新產生 index.html。"""
import os
here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(here, "..", "newyear", "101", "index.html"), encoding="utf-8").read()
ov = open(os.path.join(here, "overlay.html"), encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep("<title>點亮 101 跨年生字挑戰</title>", '<title>熱氣球搶地盤｜兒童節複習挑戰</title>\n<base href="../newyear/101/">')
rep("async function load3D() {", "async function load3D() { return null;            // 熱氣球版不用 3D 畫面")
# 學生平板上還看得到的「充電、燈籠、101」說法，換成顏料
for a, c in [("多充 1 格電", "多 1 格顏料"), ("答對一次充 <b>3 格</b>電", "答對一次有 <b>3 格</b>顏料"), ("充電 ＋", "顏料 ＋"), ("答對 3 題充滿電，就能按住燈籠點亮 101！", "答對 3 題集滿顏料，就能幫自己這一隊塗一塊！")]:
    assert a in s, a; s = s.replace(a, c)
rep("</body>", ov + "\n</body>")
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(s)
print("ok", len(s))
