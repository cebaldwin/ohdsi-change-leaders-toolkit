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

"""Reverse a rendered battle-card HTML into a card spec JSON (useful to edit an existing card).
Usage: python extract_spec.py card.html out.json"""
import sys, json, re
from bs4 import BeautifulSoup, NavigableString
def rich(el):
    out=''
    for n in el.children:
        if isinstance(n,NavigableString): out+=str(n)
        elif n.name=='sup': out+='[^'+n.get_text()+']'
        elif n.name=='b': out+='**'+n.get_text()+'**'
        elif n.name=='a': out+=n.get_text()
        elif 'cb' in (n.get('class') or []) or 'pill' in (n.get('class') or []): continue
        else: out+=rich(n)
    return out.strip()
def tools(el): return [t.strip() for t in el.get_text().split(' · ')] if el else []
s=BeautifulSoup(open(sys.argv[1]).read(),'html.parser')
spec={}
k=s.select_one('.kicker').get_text(); spec['number']=re.findall(r'\d+',k)[-1]
spec['title']=s.select_one('h1').get_text()
c=s.select_one('.constraints'); spec['constraints']=c.get_text().strip('()').replace('Constraints: ','') if c else ''
for cls,key in [('.scope:not(.role):not(.why)','who'),('.scope.role','role'),('.scope.why','why')]:
    e=s.select_one(cls); b=e.find('b'); b.extract(); spec[key]=e.get_text().strip()
p=s.select_one('.pitch'); p.select_one('.lbl').extract(); spec['pitch']=' '.join(p.get_text().split())
spec['problem_subhead']=s.select('table.grid th .sub')[0].get_text()
rows=[]
for tr in s.select('table.grid tbody tr'):
    if 'blank' in (tr.get('class') or []): continue
    pr,so,pf=tr.select('td')
    r={'problem':rich(pr),'themes':tools(pr.select_one('.pill.pain')),'solution':rich(so),'tools':tools(so.select_one('.pill.tool')),
       'proof_label':pf.select_one('.pill.ev').get_text(),'proof':rich(pf)}
    rows.append(r)
spec['rows']=rows
spec['use_cases']=[{'title':re.sub(r'^\d+ · ','',u.select_one('h3').get_text()),'text':u.select_one('p').get_text(),'tools':tools(u.select_one('.tools'))} for u in s.select('.uc')]
def num(n,withsrc):
    v=n.select_one('.v'); sup=v.find('sup'); fn=sup.get_text() if sup else ''
    if sup: sup.extract()
    d={'v':v.get_text(),'fn':fn,'k':n.select_one('.k').get_text()}
    if withsrc and n.select_one('.src'): d['src']=n.select_one('.src').get_text()
    return d
spec['value']=[num(n,True) for n in s.select('.numbers.value .num:not(.blankin)')]
spec['numbers']=[num(n,False) for n in s.select('.numbers.six .num:not(.blankin)')]
spec['steps']=[st.get_text()[1:] for st in s.select('.steps .st')]
src=s.select('.footer > span')[0]; srcs=[]
for part in re.split(r'\[\d+\] ',src.decode_contents())[1:]:
    part=part.strip().rstrip(';').rstrip('.').rstrip(';')
    a=BeautifulSoup(part,'html.parser').find('a')
    srcs.append({'label':a.get_text() if a else BeautifulSoup(part,'html.parser').get_text(),'url':a['href'] if a else None})
spec['sources']=srcs
spec['sources_as_of']=re.search(r'Sources \(([^)]+)\)',src.get_text()).group(1)
spec['version']=s.select('.footer > span')[1].get_text().split(' · ')[0]
spec['date']=s.select('.footer > span')[1].get_text().split(' · ')[-1]
json.dump(spec,open(sys.argv[2],'w'),indent=1,ensure_ascii=False); print('wrote',sys.argv[2])
