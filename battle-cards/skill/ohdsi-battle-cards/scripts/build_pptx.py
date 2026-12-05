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

"""Rebuild rendered battle-card HTML files as native, editable PPTX slides (A4 landscape),
placing every element at the coordinates measured from the HTML so slides match the PDFs.
Works for filled cards and the blank template. Several inputs -> one deck, in the given order.

Usage: python build_pptx.py OUT.pptx card1.html [card2.html ...]
"""
import sys, os, re, io, json
from pptx import Presentation
from pptx.util import Mm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE
from pptx.oxml.ns import qn
from lxml import etree
HERE=os.path.dirname(os.path.abspath(__file__)); ASSETS=os.path.join(HERE,'..','assets')

MEASURE_JS=r'''(()=>{
const mm=v=>v/96*25.4; const R=el=>{const r=el.getBoundingClientRect();return {x:mm(r.left),y:mm(r.top),w:mm(r.width),h:mm(r.height)}};
const T=el=>el?el.textContent.trim():''; const q=s=>document.querySelector(s); const qa=s=>[...document.querySelectorAll(s)];
const runs=el=>{const out=[];const walk=(n,b)=>{n.childNodes.forEach(c=>{
  if(c.nodeType===3){out.push({t:c.textContent,b});}
  else if(c.tagName==='SUP'){out.push({t:c.textContent,b:true,sup:true});}
  else if(c.tagName==='B'){walk(c,true);}
  else if(c.tagName==='A'){out.push({t:c.textContent,b,href:c.href});}
  else if(c.classList&&(c.classList.contains('cb')||c.classList.contains('pill')||c.classList.contains('wl'))){}
  else if(c.classList&&c.classList.contains('lbl')){out.push({t:c.textContent,b:false,i:true});}
  else walk(c,b);});};walk(el,false);return out;};
const o={};
o.logo=R(q('.logo')); o.kicker={r:R(q('.kicker')),t:T(q('.kicker'))};
const h=q('h1'); o.h1={r:R(h),t:[...h.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim(),wl:h.querySelector('.wl')?R(h.querySelector('.wl')):null};
const cs=q('.constraints'); o.constraints=cs?{r:R(cs),t:T(cs)}:null;
o.scopes=qa('.scope').map(e=>{const b=e.querySelector('b');return {label:T(b),lr:R(b),r:R(e),runs:runs(e).filter(x=>x.t.trim()!==T(b))}});
o.fields=qa('.fld').map(e=>({lab:T(e.querySelector('.lab')),labr:R(e.querySelector('.lab')),box:R(e.querySelector('.box'))}));
const p=q('.pitch'); o.pitch={r:R(p),lbl:T(p.querySelector('.lbl')),lblr:R(p.querySelector('.lbl')),t:[...p.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join(' ').trim(),
  light:getComputedStyle(p).backgroundColor!=='rgb(10, 92, 138)'};
o.table=R(q('table.grid'));
o.ths=qa('table.grid th').map(e=>({r:R(e),h:e.childNodes[0].textContent.trim(),sub:T(e.querySelector('.sub'))}));
o.rows=qa('table.grid tbody tr').map(tr=>({blank:tr.classList.contains('blank'),cells:[...tr.querySelectorAll('td')].map(td=>{
  const cb=td.querySelector('.cb'); const pill=td.querySelector('.pill');
  return {r:R(td),cls:td.className,cb:cb?R(cb):null,pill:pill?{r:R(pill),t:T(pill),cls:pill.className,runs:[...pill.childNodes].map(n=>({t:n.textContent,href:n.tagName==='A'?n.href:''}))}:null,runs:runs(td)};})}));
o.secs=qa('.sec').map(e=>({r:R(e),t:T(e)}));
o.ucs=qa('.uc').map(e=>{const h3=e.querySelector('h3'),pp=e.querySelector('p'),tl=e.querySelector('.tools'),wl=h3.querySelector('.wl');
  return {r:R(e),h:[...h3.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim(),hr:R(h3),wl:wl?R(wl):null,
   p:pp?T(pp):'',pr:pp?R(pp):null,tr:tl?R(tl):null,tlinks:tl?[...tl.childNodes].map(n=>({t:n.textContent,href:n.tagName==='A'?n.href:''})):[]};});
o.nums=qa('.num').map(e=>{const v=e.querySelector('.v');const k=e.querySelector('.k');const s=e.querySelector('.src');
  const blank=e.classList.contains('blankin')||e.classList.contains('blankv')||!v||!T(v);
  return {r:R(e),value:e.parentElement.classList.contains('value'),blank,dashed:e.classList.contains('blankv'),
   v:v?[...v.childNodes].filter(n=>n.tagName!=='SUP').map(n=>n.textContent).join('').trim():'',vfn:v&&v.querySelector('sup')?T(v.querySelector('sup')):'',
   vr:v?R(v):null,k:T(k),kr:k?R(k):null,src:T(s),sr:s?R(s):null};});
const st=q('.steps'); o.steps={r:R(st),b:T(st.querySelector('b')),br:R(st.querySelector('b')),items:[...st.querySelectorAll('.st')].map(e=>({nr:R(e.querySelector('i')),n:T(e.querySelector('i')),r:R(e),t:[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim()}))};
o.brand=R(q('.brandbar.foot'));
const fs=qa('.footer > span'); o.footer={l:{r:R(fs[0]),runs:[...fs[0].childNodes].map(n=>({t:n.textContent,href:n.tagName==='A'?n.href:''})),wl:fs[0].querySelector('.wl')?R(fs[0].querySelector('.wl')):null},rr:{r:R(fs[1]),t:T(fs[1])}};
o.disclaimers=qa('.disclaimer').map(e=>({r:R(e),contact:e.classList.contains('contact'),runs:[...e.childNodes].map(n=>({t:n.textContent,href:n.tagName==='A'?n.href:''}))}));
return o;})()'''

C=lambda h: RGBColor.from_string(h)
NAVY=C('0a3d5c'); BLUE=C('0a5c8a'); GREY=C('2f4555'); LINE=C('c9d6df'); LIGHT=C('f3f7fa'); WHITE=C('ffffff')
RED=C('d9534f'); GREEN=C('2e8b57'); AMBER=C('e8a33d'); GREEN_T=C('1f6b43'); GREEN_BG=C('dcefe4'); PAIN_T=C('a33a36'); PAIN_BG=C('fbe3e2')
AMBER_T=C('9a5d08'); PH=C('b8c4cc'); MUTE=C('6b7c88'); SUBH=C('c9d6df'); ORANGE=C('EB6622'); FONT='Arial'

def small_logo():
    from PIL import Image
    im=Image.open(os.path.join(ASSETS,'ohdsi_logo.png')).convert('RGBA'); im.thumbnail((260,320))
    im=im.quantize(colors=64,method=Image.Quantize.FASTOCTREE); b=io.BytesIO(); im.save(b,'PNG',optimize=True); b.seek(0); return b

class Slide:
    def __init__(s,slide): s.s=slide
    def shape(s,r,fill=None,line=None,lw=.6,kind=MSO_SHAPE.RECTANGLE,radius=None,x=None,y=None,w=None,h=None,dash=False):
        if r: x,y,w,h=r['x'],r['y'],r['w'],r['h']
        sh=s.s.shapes.add_shape(kind,Mm(x),Mm(y),Mm(w),Mm(h))
        if fill: sh.fill.solid(); sh.fill.fore_color.rgb=fill
        else: sh.fill.background()
        if line:
            sh.line.color.rgb=line; sh.line.width=Pt(lw)
            if dash: sh.line.dash_style=MSO_LINE.DASH
        else: sh.line.fill.background()
        if radius is not None: sh.adjustments[0]=radius
        return sh
    def text(s,r,paras,anchor=MSO_ANCHOR.TOP,align=PP_ALIGN.LEFT,pad=0,x=None,y=None,w=None,h=None,spacing=None):
        if r: x,y,w,h=r['x'],r['y'],r['w'],r['h']
        tb=s.s.shapes.add_textbox(Mm(x-pad),Mm(y-pad),Mm(w+2*pad),Mm(h+2*pad)); tf=tb.text_frame; tf.word_wrap=True
        tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=Mm(0); tf.vertical_anchor=anchor
        for i,p in enumerate(paras):
            para=tf.paragraphs[0] if i==0 else tf.add_paragraph(); para.alignment=align
            if spacing: para.line_spacing=spacing
            for run in p:
                t,b,col,sz=run[:4]; o=run[4] if len(run)>4 else {}
                rn=para.add_run(); rn.text=t; rn.font.size=Pt(sz); rn.font.bold=b; rn.font.color.rgb=col; rn.font.name=FONT
                if o.get('i'): rn.font.italic=True
                if o.get('sup'): rn._r.get_or_add_rPr().set('baseline','30000')
                if o.get('href'):
                    rn.hyperlink.address=o['href']
                    if o.get('keep'):
                        rPr=rn._r.get_or_add_rPr(); rPr.set('u','dotted'); hl=rPr.find(qn('a:hlinkClick'))
                        ext=etree.SubElement(etree.SubElement(hl,qn('a:extLst')),qn('a:ext')); ext.set('uri','{A12FA001-AC4F-418D-AE19-62706E023703}')
                        etree.SubElement(ext,'{http://schemas.microsoft.com/office/drawing/2018/hyperlinkcolor}hlinkClr').set('val','tx')
                    elif o.get('u'): rn.font.underline=True
        return tb
    def badge(s,r,runs,bg,radius=.4):
        s.shape(r,fill=bg,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=radius)
        s.text(r,[runs],anchor=MSO_ANCHOR.MIDDLE,align=PP_ALIGN.CENTER)
    def uline(s,r,color=NAVY): s.shape(None,fill=color,x=r['x'],y=r['y']+r['h']-0.1,w=r['w'],h=0.2)

def build(prs,L,logo):
    s=Slide(prs.slides.add_slide(prs.slide_layouts[6])); blank=L['h1'].get('wl') is not None
    s.s.shapes.add_picture(logo,Mm(L['logo']['x']),Mm(L['logo']['y']),height=Mm(L['logo']['h'])); logo.seek(0)
    s.text(L['kicker']['r'],[[(L['kicker']['t'],True,BLUE,7)]],pad=.3)
    hr=dict(L['h1']['r']); hr['y']-=0.6
    if blank: hr['w']=L['h1']['wl']['x']-hr['x']-1
    s.text(hr,[[(L['h1']['t'],True,NAVY,15 if blank else 17)]],anchor=MSO_ANCHOR.MIDDLE if blank else MSO_ANCHOR.TOP,pad=.5)
    if blank: s.uline(L['h1']['wl'])
    if L.get('constraints'):
        cr=dict(L['constraints']['r']); cr['y']+=1.2; s.text(cr,[[(L['constraints']['t'],False,MUTE,6.2,{'i':True})]],pad=.3)
    for sc in L['scopes']:
        s.badge(sc['lr'],[(sc['label'].upper(),True,WHITE,6.4)],ORANGE if sc['label'].lower()=='why' else BLUE)
        txt=''.join(x['t'] for x in sc['runs']).strip()
        if txt:
            r=dict(sc['r']); r['x']+=10.5; r['w']-=10.5; s.text(r,[[(txt,False,GREY,7.5)]],pad=.4)
    for f in L['fields']:
        s.text(f['labr'],[[(f['lab'],True,NAVY,7)]],anchor=MSO_ANCHOR.MIDDLE,pad=.3)
        s.shape(f['box'],fill=WHITE,line=NAVY,lw=.7,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.15)
    P=L['pitch']
    if P['light']: s.shape(P['r'],fill=C('e3eef5'),line=C('9fb6c6'),lw=.7,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.1)
    else: s.shape(P['r'],fill=BLUE,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.1)
    s.text(P['lblr'],[[(P['lbl'].upper(),True,BLUE if P['light'] else C('d6e6f0'),6.6)]],pad=.3)
    if P['t']:
        pr=dict(P['r']); pr['x']+=2.6; pr['w']-=5.2; pr['y']=P['lblr']['y']+P['lblr']['h']+1.0; pr['h']=P['r']['y']+P['r']['h']-pr['y']-1.5
        s.text(pr,[[(P['t'],False,WHITE,7.8)]],spacing=1.15)
    T=L['table']
    for th in L['ths']:
        s.shape(th['r'],fill=NAVY); r=dict(th['r']); r['x']+=2.2; r['w']-=4.4
        s.text(r,[[(th['h'],True,WHITE,8.2)],[(th['sub'],False,SUBH,6.6)]],anchor=MSO_ANCHOR.MIDDLE)
    bar={'problem':RED,'solution':GREEN,'proof':AMBER}
    for ri,row in enumerate(L['rows']):
        fill=WHITE if row['blank'] else (LIGHT if ri%2==1 else WHITE)
        for c in row['cells']:
            s.shape(c['r'],fill=fill); s.shape(None,fill=bar[c['cls'].split()[0]],x=c['r']['x'],y=c['r']['y'],w=1.0,h=c['r']['h'])
        rr=row['cells'][0]['r']; s.shape(None,fill=LINE,x=T['x'],y=rr['y']+rr['h']-0.15,w=T['w'],h=0.2)
    for row in L['rows']:
        for c in row['cells']:
            if c['cb']: s.shape(c['cb'],fill=WHITE,line=NAVY,lw=.7,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.18)
            tx=c['r']['x']+7.0; tw=c['r']['w']-9.2; ty=c['r']['y']+0.8
            ev=c['pill'] and 'ev' in c['pill']['cls'].split()
            th=(c['pill']['r']['y']-ty-0.3) if (c['pill'] and not ev) else c['r']['h']-1.6
            runs=[(c['pill']['t']+'  ',True,AMBER_T,6.4)] if ev else []
            for p in c['runs']:
                t=p['t']
                if not t.strip(): continue
                if p.get('sup'): runs.append((t,True,BLUE,6.5,{'sup':True}))
                elif p.get('i'): runs.append((t,False,PH,6.6,{'i':True}))
                else: runs.append((t,p['b'],NAVY if p['b'] else GREY,6.9))
            if runs: s.text(None,[runs],x=tx,y=ty,w=tw,h=max(th,3))
            if c['pill'] and not ev:
                tool='tool' in c['pill']['cls']; bg,fg=(GREEN_BG,GREEN_T) if tool else (PAIN_BG,PAIN_T)
                pr=dict(c['pill']['r']); pr['x']-=0.3; pr['w']+=0.6; pr['y']+=0.2
                rr=[(x['t'],True,fg,6.3,{'href':x['href'],'keep':True} if x['href'] else {}) for x in c['pill']['runs']] if tool else [(c['pill']['t'],True,fg,6.3)]
                s.badge(pr,rr,bg,radius=.5)
    for sec in L['secs']: s.text(sec['r'],[[(sec['t'].upper(),True,BLUE,7)]],pad=.3)
    for u in L['ucs']:
        s.shape(u['r'],fill=WHITE,line=LINE,lw=.6,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.06)
        s.shape(None,fill=BLUE,x=u['r']['x']+0.2,y=u['r']['y'],w=u['r']['w']-0.4,h=0.8)
        hr=dict(u['hr'])
        if u['wl'] and u['wl']['w']>1: hr['w']=u['wl']['x']-hr['x']-1
        s.text(hr,[[(u['h'],True,NAVY,8)]],pad=.3)
        if u['p']: s.text(u['pr'],[[(u['p'],False,GREY,6.5)]],pad=.3)
        if u['tr']: s.text(u['tr'],[[(x['t'],True,GREEN_T,6.3,{'href':x['href'],'keep':True} if x['href'] else {}) for x in u['tlinks']]],pad=.3)
    for n in L['nums']:
        if n['blank']:
            if n['dashed']: s.shape(n['r'],fill=WHITE,line=LINE,lw=.6,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.12,dash=True)
            else: s.shape(n['r'],fill=LIGHT,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.12)
            continue
        s.shape(n['r'],fill=LIGHT,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.12)
        vr=[(n['v'],True,BLUE,10 if n['value'] else 9.5)]+([(n['vfn'],True,BLUE,7,{'sup':True})] if n['vfn'] else [])
        if n['value']:
            s.text(n['vr'],[vr],anchor=MSO_ANCHOR.MIDDLE,align=PP_ALIGN.CENTER,pad=.5)
            s.text(n['kr'],[[(n['k'],False,GREY,6.2)]],pad=.3)
            if n['sr']: s.text(n['sr'],[[(n['src'],False,MUTE,5.3,{'i':True})]],pad=.3)
        else:
            s.text(n['vr'],[vr],align=PP_ALIGN.CENTER,pad=.3)
            s.text(n['kr'],[[(n['k'],False,GREY,5.9)]],align=PP_ALIGN.CENTER,pad=.3)
    S=L['steps']; s.shape(S['r'],fill=WHITE,line=LINE,lw=.6,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.08)
    s.shape(None,fill=BLUE,x=S['r']['x'],y=S['r']['y']+0.3,w=0.8,h=S['r']['h']-0.6)
    s.text(S['br'],[[(S['b'],True,NAVY,7.2)]],anchor=MSO_ANCHOR.MIDDLE,pad=.3)
    for it in S['items']:
        s.shape(it['nr'],fill=BLUE,kind=MSO_SHAPE.OVAL); s.text(it['nr'],[[(it['n'],True,WHITE,6.4)]],anchor=MSO_ANCHOR.MIDDLE,align=PP_ALIGN.CENTER,pad=.3)
        if it['t']:
            r=dict(it['r']); r['x']=it['nr']['x']+it['nr']['w']+1.4; r['w']=it['r']['x']+it['r']['w']-r['x']
            s.text(r,[[(it['t'],False,GREY,7.2)]],anchor=MSO_ANCHOR.MIDDLE,pad=.3)
    bar_=s.shape(L['brand'],fill=NAVY,kind=MSO_SHAPE.ROUNDED_RECTANGLE,radius=.5); spPr=bar_._element.spPr
    for f in spPr.findall(qn('a:solidFill')): spPr.remove(f)
    g=etree.fromstring('<a:gradFill xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" rotWithShape="1"><a:gsLst><a:gs pos="0"><a:srgbClr val="20425A"/></a:gs><a:gs pos="44000"><a:srgbClr val="20425A"/></a:gs><a:gs pos="55000"><a:srgbClr val="EB6622"/></a:gs><a:gs pos="100000"><a:srgbClr val="FCCB10"/></a:gs></a:gsLst><a:lin ang="0" scaled="0"/></a:gradFill>')
    spPr.insert(list(spPr).index(spPr.find(qn('a:prstGeom')))+1,g)
    fl=L['footer']['l']; r=dict(fl['r'])
    if fl['wl']: r['w']=fl['wl']['x']-r['x']-1
    s.text(r,[[(x['t'],False,BLUE if x['href'] else GREY,6.6,{'href':x['href'],'u':True} if x['href'] else {}) for x in fl['runs'] if x['t']]],anchor=MSO_ANCHOR.BOTTOM,pad=.3)
    s.text(L['footer']['rr']['r'],[[(L['footer']['rr']['t'],False,GREY,6.6)]],anchor=MSO_ANCHOR.BOTTOM,align=PP_ALIGN.RIGHT,pad=.3)
    for d in L['disclaimers']:
        s.text(d['r'],[[(x['t'],False,BLUE if x['href'] else MUTE,6,{'href':x['href'],'u':True} if x['href'] else ({} if d['contact'] else {'i':True})) for x in d['runs'] if x['t']]],pad=.3)
    for sh in s.s.shapes:
        st=sh._element.find(qn('p:style'))
        if st is not None: sh._element.remove(st)

def measure(paths):
    from playwright.sync_api import sync_playwright
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch()
        for path in paths:
            pg=b.new_page(viewport={'width':1123,'height':794}); pg.goto('file://'+os.path.abspath(path)); pg.wait_for_timeout(300)
            out.append(pg.evaluate(MEASURE_JS)); pg.close()
        b.close()
    return out

def main():
    if len(sys.argv)<3: print(__doc__); sys.exit(2)
    outp=sys.argv[1]; paths=sys.argv[2:]
    prs=Presentation(); prs.slide_width=Mm(297); prs.slide_height=Mm(210); logo=small_logo()
    for L in measure(paths): build(prs,L,logo)
    prs.save(outp); print('wrote',outp,'slides:',len(prs.slides))
if __name__=='__main__': main()
