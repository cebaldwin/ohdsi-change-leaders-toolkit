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

"""Render an OHDSI Stakeholder Battle Card spec (JSON) to HTML + print-ready A4-landscape PDF,
then run layout QA (one page, inside margins, constraints <= 2 lines, no tile overflow).

Usage: python render_card.py spec.json OUTDIR [--name 07_OHDSI_Stakeholder_Battle_Card_X_v1]
Prints the PDF/HTML paths and a QA report. Exit code 1 if QA fails after auto-fit.
"""
import sys, os, re, json, html, base64, argparse
HERE=os.path.dirname(os.path.abspath(__file__)); ASSETS=os.path.join(HERE,'..','assets')
TOOLS=json.load(open(os.path.join(ASSETS,'tool_urls.json')))
CONTACT_DEFAULT={"name":"Chris Baldwin","email":"Baldwin_ce@iCloud.com"}
MODEL_DEFAULT="Claude Fable 5.1 (Anthropic)"

def esc(t): return html.escape(t, quote=False)
def rich(t):
    """**bold**, [^1,2] footnotes; everything else escaped."""
    t=esc(t)
    t=re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t=re.sub(r'\[\^([0-9, ]+)\]', lambda m:'<sup class="fn">'+m.group(1).replace(' ','')+'</sup>', t)
    return t
def link_tok(tok):
    tok=tok.strip()
    if ': ' in tok:  # e.g. "HADES: CohortMethod"
        a,b=tok.split(': ',1); return link_tok(a)+': '+link_tok(b)
    u=TOOLS.get(tok)
    return f'<a href="{u}">{esc(tok)}</a>' if u else esc(tok)
def tools_html(lst): return ' · '.join(link_tok(t) for t in lst)
def fn(n): return f'<sup class="fn">{n}</sup>' if n else ''

def build_html(sp):
    logo=base64.b64encode(open(os.path.join(ASSETS,'ohdsi_logo.png'),'rb').read()).decode()
    head=open(os.path.join(ASSETS,'card_head.html')).read().replace('{{TITLE}}',esc('OHDSI Stakeholder Battle Card — '+sp['title']))
    rows=''
    for r in sp['rows']:
        rows+=f'''      <tr>
        <td class="problem"><span class="cb"></span>{rich(r['problem'])}<span class="pill pain">{esc(' · '.join(r['themes']))}</span></td>
        <td class="solution"><span class="cb"></span>{rich(r['solution'])}<span class="pill tool">{tools_html(r['tools'])}</span></td>
        <td class="proof"><span class="cb"></span><span class="pill ev">{esc(r['proof_label'])}</span> {rich(r['proof'])}</td>
      </tr>
'''
    ucs=''.join(f'''        <div class="uc">
          <h3>{i+1} · {esc(u['title'])}</h3>
          <p>{rich(u['text'])}</p>
          <div class="tools">{tools_html(u['tools'])}</div>
        </div>
''' for i,u in enumerate(sp['use_cases']))
    vals=''.join(f'        <div class="num"><div class="v">{esc(v["v"])}{fn(v.get("fn"))}</div><div class="k">{esc(v["k"])}</div><div class="src">{esc(v.get("src",""))}</div></div>\n' for v in sp['value'])
    nums=''.join(f'        <div class="num"><div class="v">{esc(v["v"])}{fn(v.get("fn"))}</div><div class="k">{esc(v["k"])}</div></div>\n' for v in sp['numbers'])
    steps=''.join(f'<span class="st"><i>{i+1}</i>{esc(t)}</span>' for i,t in enumerate(sp['steps']))
    srcs='; '.join(f'[{i+1}] '+(f'<a href="{s["url"]}">{esc(s["label"])}</a>' if s.get('url') else esc(s['label'])) for i,s in enumerate(sp['sources']))+'.'
    c=sp.get('contact',CONTACT_DEFAULT); model=sp.get('model',MODEL_DEFAULT)
    cons=f'      <div class="constraints">(Constraints: {esc(sp["constraints"])})</div>\n' if sp.get('constraints') else ''
    body=f'''<body>
<div class="page">
  <div class="header">
    <img class="logo" src="data:image/png;base64,{logo}" alt="OHDSI">
    <div class="titleblock">
      <div class="kicker">OHDSI STAKEHOLDER BATTLE CARD {esc(sp['number'])}</div>
      <h1>{esc(sp['title'])}</h1>
{cons}      <div class="scope"><b>Who</b>{rich(sp['who'])}</div>
      <div class="scope role"><b>Role</b>{rich(sp['role'])}</div>
      <div class="scope why"><b>Why</b>{rich(sp['why'])}</div>
    </div>
    <div class="rightcol">
    <div class="pitch">
      <div class="lbl">Elevator pitch</div>
      {rich(sp['pitch'])}
    </div>
    <div class="idfields">
      <div class="fld"><span class="lab">Name</span><span class="box"></span></div>
      <div class="fld"><span class="lab">Organization</span><span class="box"></span></div>
      <div class="fld"><span class="lab">Date</span><span class="box short"></span></div>
    </div>
    </div>
  </div>
  <table class="grid">
    <colgroup><col style="width:30%"><col style="width:37%"><col style="width:33%"></colgroup>
    <thead>
      <tr>
        <th>Pain / Problem<span class="sub">{esc(sp.get('problem_subhead','Challenges commonly reported by this stakeholder'))}</span></th>
        <th>Potential / Solution<span class="sub">How OMOP and the OHDSI tools address them</span></th>
        <th>Proof / Evidence<span class="sub">Supporting examples and figures</span></th>
      </tr>
    </thead>
    <tbody>
{rows}      <tr class="blank">
        <td class="problem"><span class="cb"></span><span class="lbl">Your own problem / pain point…</span></td>
        <td class="solution"><span class="cb"></span><span class="lbl">How OHDSI / OMOP could help…</span></td>
        <td class="proof"><span class="cb"></span><span class="lbl">Evidence you'd need to see…</span></td>
      </tr>
    </tbody>
  </table>
  <div class="bottom">
    <div class="usecases">
      <div class="sec">Common use cases supported by OMOP and the OHDSI tools</div>
      <div class="uc-grid">
{ucs}      </div>
    </div>
    <div class="aside">
      <div class="sec">Value in numbers</div>
      <div class="numbers value">
{vals}        <div class="num blankin"></div>
      </div>
    </div>
    <div class="aside">
      <div class="sec">Numbers to quote</div>
      <div class="numbers six">
{nums}        <div class="num blankin"></div>
        <div class="num blankin"></div>
      </div>
    </div>
  </div>
  <div class="steps"><b>Where to start / Next steps</b>{steps}</div>
  <div class="brandbar foot"></div>
  <div class="footer">
    <span>Sources ({esc(sp.get('sources_as_of',sp.get('date','')))}): {srcs}</span>
    <span>{esc(sp.get('version','v1'))} · {esc(sp.get('date',''))}</span>
  </div>
  <div class="disclaimer">Disclaimer: figures and claims on this card are summaries generated by {esc(model)}. Before quoting them externally, cross-check them against the sources above and, where possible, with an established OHDSI leader or a reliable source cited in the publication.</div>
  <div class="disclaimer contact">Feedback or questions: if you have questions, would like to provide feedback or improvements to this battle card, or would like it constrained to your specific requirements (e.g. region, country, stakeholder or area of focus), please contact {esc(c['name'])} at <a href="mailto:{c['email']}">{esc(c['email'])}</a>.</div>
</div>
</body>
</html>
'''
    return head+body

QA_JS='''(()=>{const mm=v=>Math.round(v/96*25.4*10)/10;
 const c=document.querySelector('.constraints');
 const lines=c?Math.round(c.getBoundingClientRect().height/parseFloat(getComputedStyle(c).lineHeight)):0;
 const els=document.querySelectorAll('.disclaimer'); const last=els[els.length-1];
 const over=[...document.querySelectorAll('.page *')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&(b.right>287.6/25.4*96||b.bottom>202.5/25.4*96)}).map(e=>(e.className||e.tagName)).slice(0,5);
 const tiles=[...document.querySelectorAll('.num')].filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.textContent.trim().slice(0,30));
 const pitch=document.querySelector('.pitch'); const pitchOver=pitch? pitch.scrollHeight>pitch.clientHeight+1 : false;
 const steps=document.querySelector('.steps .st:last-child');
 return {constraint_lines:lines, bottom_mm:mm(last.getBoundingClientRect().bottom), outside_margins:over, tile_overflow:tiles, pitch_overflow:pitchOver,
   steps_right_mm: steps?mm(steps.getBoundingClientRect().right):0}})()'''

def render(html_path,pdf_path):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(); pg.goto('file://'+os.path.abspath(html_path)); pg.wait_for_timeout(300)
        qa=pg.evaluate(QA_JS)
        pg.pdf(path=pdf_path,format='A4',landscape=True,print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'}); b.close()
    from pypdf import PdfReader
    qa['pages']=len(PdfReader(pdf_path).pages)
    return qa

def ok(qa): return qa['pages']==1 and qa['constraint_lines']<=2 and qa['bottom_mm']<=202.5 and not qa['outside_margins'] and not qa['tile_overflow'] and not qa['pitch_overflow']

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('spec'); ap.add_argument('outdir'); ap.add_argument('--name')
    a=ap.parse_args(); sp=json.load(open(a.spec)); os.makedirs(a.outdir,exist_ok=True)
    name=a.name or f"{sp['number']}_OHDSI_Stakeholder_Battle_Card_{sp.get('file_slug',re.sub(r'[^A-Za-z0-9]+','_',sp['title']).strip('_'))}_{sp.get('version','v1')}"
    H=os.path.join(a.outdir,name+'.html'); P=os.path.join(a.outdir,name+'.pdf')
    doc=build_html(sp)
    # auto-fit: shrink the write-in row in steps if the page overflows
    for blank_h in [9.5,8.5,7.5,6.5]:
        d=doc.replace('tr.blank td { height: 9.5mm;',f'tr.blank td {{ height: {blank_h}mm;')
        open(H,'w').write(d); qa=render(H,P)
        if ok(qa): break
    qa['write_in_row_mm']=blank_h
    print(json.dumps({'html':H,'pdf':P,'qa':qa,'pass':ok(qa)},indent=1))
    sys.exit(0 if ok(qa) else 1)
if __name__=='__main__': main()
