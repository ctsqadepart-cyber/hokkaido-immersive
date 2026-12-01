# -*- coding: utf-8 -*-
"""
下載北海道行政界（OpenStreetMap，經 Nominatim 簡化）並存成 data/hokkaido-outline.json。
前端用它在 3D 地球上畫出發光的道界線。只使用 Python 標準函式庫。

用法（在專案根目錄）：
    py -3 tools/fetch_outline.py
"""
import json
import os
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "hokkaido-outline.json")
URL = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({
    "q": "北海道", "countrycodes": "jp", "format": "json", "limit": 1,
    "polygon_geojson": 1, "polygon_threshold": 0.004,  # 約 300 m 的簡化容許值
})


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "hokkaido-immersive-build/1.0"})
    with urllib.request.urlopen(req, timeout=60) as res:
        result = json.load(res)[0]
    geom = result["geojson"]
    # 只保留外框（環），座標四捨五入到小數點 5 位以縮小檔案
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    rings = [[[round(x, 5), round(y, 5)] for x, y in poly[0]] for poly in polys]
    rings.sort(key=len, reverse=True)
    data = {"name": "北海道", "source": "© OpenStreetMap contributors (ODbL)",
            "fetched": time.strftime("%Y-%m-%d"), "rings": rings}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
    print("道界點數：", sum(len(r) for r in rings), "→", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
