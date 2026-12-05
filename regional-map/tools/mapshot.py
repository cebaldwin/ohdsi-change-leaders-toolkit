# Copyright 2026 Chris Baldwin and contributors
#
# This file is part of the OHDSI Change Leaders Toolkit
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Screenshot of just the map (for slides): python regional-map/tools/mapshot.py regional-map/dist/<region>.html map.png
Needs playwright (see battle-cards/requirements.txt)."""
import sys
from playwright.sync_api import sync_playwright
src, out = sys.argv[1], sys.argv[2]
html = open(src, encoding="utf-8").read()
if not html.lstrip().lower().startswith("<!doctype"):
    html = "<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'></head><body>" + html + "</body></html>"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1300, "height": 1100}, color_scheme="light", device_scale_factor=2)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.set_content(html, wait_until="networkidle")
    pg.wait_for_timeout(500)
    # crop to the drawn content of the svg
    box = pg.evaluate("""() => { const s=document.getElementById('map'); const r=s.getBoundingClientRect(); const bb=s.getBBox(); const k=r.width/s.viewBox.baseVal.width;
      const pad=14; return {x:r.left+bb.x*k-pad, y:r.top+bb.y*k-pad+window.scrollY, width:bb.width*k+2*pad, height:bb.height*k+2*pad}; }""")
    pg.screenshot(path=out, clip=box, full_page=True)
    print(box, errs)
    b.close()
