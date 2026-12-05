#!/usr/bin/env python3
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

"""Assemble a battle-card release from rendered single cards.
- copies the blank template (00_) into OUTDIR (PDF rendered from assets/blank_template.html)
- combined PDF of the filled cards (01..NN, blank excluded)
- combined PPTX: blank first, then the filled cards
- zip: all single PDFs + combined PDF + combined PPTX

Usage: python package_set.py OUTDIR card01.html card02.html ...   (filled cards, in order)
"""
import sys, os, shutil, subprocess, zipfile, glob
HERE=os.path.dirname(os.path.abspath(__file__)); ASSETS=os.path.join(HERE,'..','assets')
out=sys.argv[1]; cards=sys.argv[2:]; os.makedirs(out,exist_ok=True)
blank_html=os.path.join(out,'00_OHDSI_Stakeholder_Battle_Card_Blank_Template.html')
shutil.copy(os.path.join(ASSETS,'blank_template.html'),blank_html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('file://'+os.path.abspath(blank_html)); pg.wait_for_timeout(300)
    pg.pdf(path=blank_html[:-5]+'.pdf',format='A4',landscape=True,print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'}); b.close()
from pypdf import PdfWriter
nums=[os.path.basename(c)[:2] for c in cards]; rng=f"{nums[0]}-{nums[-1]}" if len(nums)>1 else nums[0]
w=PdfWriter()
for c in cards: w.append(c[:-5]+'.pdf')
cpdf=os.path.join(out,f'{rng}_OHDSI_Stakeholder_Battle_Cards_Combined.pdf'); w.write(cpdf)
cppt=os.path.join(out,f'00-{nums[-1]}_OHDSI_Stakeholder_Battle_Cards_Combined_slides.pptx')
subprocess.run([sys.executable,os.path.join(HERE,'build_pptx.py'),cppt,blank_html]+cards,check=True)
zp=os.path.join(out,f'00-{nums[-1]}_OHDSI_Stakeholder_Battle_Cards_All.zip')
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
    for f in [blank_html[:-5]+'.pdf']+[c[:-5]+'.pdf' for c in cards]+[cpdf,cppt]: z.write(f,os.path.basename(f))
print('combined PDF:',cpdf); print('combined PPTX:',cppt); print('zip:',zp)
