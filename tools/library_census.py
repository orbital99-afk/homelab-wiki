#!/usr/bin/env python3
import re,json,sys
from pathlib import Path
from collections import defaultdict,Counter
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
files=sorted(p for p in root.rglob('*.md') if '.git' not in p.parts)
rel=lambda p:p.relative_to(root).as_posix()
text={rel(p):p.read_text(errors='replace') for p in files}
def title(path,s):
 m=re.search(r'^#\s+(.+?)\s*$',s,re.M); return m.group(1).strip() if m else Path(path).stem.replace('-',' ')
def norm(s):
 s=re.sub(r'(?i)^operation[\s:_-]*','',s); return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
def field(s,names):
 pat='|'.join(map(re.escape,names))
 for q in [rf'(?im)^\s*(?:[-*]\s*)?(?:\*\*)?(?:{pat})(?:\*\*)?\s*[:|]\s*(?:\*\*)?([^\n|]+)',rf'(?im)^\s*\|\s*(?:{pat})\s*\|\s*([^|]+)']:
  m=re.search(q,s)
  if m:return re.sub(r'[*_\x60]+','',m.group(1)).strip()
 return ''
def canon(v):
 v=v.lower().strip()
 if re.search(r'complete|completed|done|closed|retired|resolved',v):return 'complete'
 if re.search(r'active|current|ongoing|in.progress|underway|open',v):return 'active'
 if re.search(r'planned|future|backlog|proposed|pending|queued',v):return 'planned'
 if re.search(r'abandon|cancel|supersed',v):return 'cancelled'
 return v[:40]
meta={}
for p,s in text.items():
 meta[p]={'path':p,'title':title(p,s),'name':field(s,['Operation','Operation Name','Name']) or title(p,s),'id':field(s,['ID','Operation ID','Operation-ID']),'status_raw':field(s,['Status','State']),'date':field(s,['Completion Date','Completed','Event Date','Date','Closed','Resolved']),'tags':field(s,['Tags','Tag'])}
 meta[p]['key']=norm(meta[p]['name']);meta[p]['status']=canon(meta[p]['status_raw'])
archive=next((p for p in text if Path(p).name.lower()=='operation-archive.md'),None)
exclude={'operation-archive.md','recovered-operations-inbox.md','saturday-maintenance-runbook.md'}
op_pages=[p for p in text if '/Templates/' not in p and Path(p).name.lower() not in exclude and (Path(p).stem.lower().startswith('operation-') or (p.startswith('Operations/') and field(text[p],['Operation','Operation Name','Operation ID'])))]
mdlink=re.compile(r'(?<!!)\[([^]\n]+)\]\(([^)\s]+)')
wiki=re.compile(r'\[\[([^]|#]+)(?:#[^]|]+)?(?:\|([^]]+))?\]\]')
def resolve(src,target):
 target=target.split('#')[0].split('?')[0]
 if not target or re.match(r'^[a-z]+:',target,re.I):return None
 clean=target.replace('%20',' '); base=((root/clean.lstrip('/')) if clean.startswith('/') else (root/Path(src).parent/clean)).resolve();opts=[base]
 if not base.suffix:opts += [base.with_suffix('.md'),base/'index.md']
 for o in opts:
  try:r=rel(o)
  except:continue
  if r in text:return r
 return ''
links=[];broken=[];incoming=Counter()
for p,s in text.items():
 fence=chr(96)*3;scan=re.sub(re.escape(fence)+r'.*?'+re.escape(fence),'',s,flags=re.S)
 for label,target in mdlink.findall(scan):
  dest=resolve(p,target)
  if dest:incoming[dest]+=1;links.append((p,label,target,dest))
  elif dest=='':broken.append((p,label,target))
 for target,label in wiki.findall(scan):
  candidates=[q for q in text if norm(Path(q).stem)==norm(target) or norm(meta[q]['title'])==norm(target)]
  if len(candidates)==1:incoming[candidates[0]]+=1
  else:broken.append((p,label or target,'[['+target+']]'))
# Archive-linked operation pages count even when legacy naming/location is unconventional.
if archive:
 for src,label,target,dest in links:
  if src==archive and dest and label.lower().startswith('operation ') and dest!=archive and '/Templates/' not in dest:
   if dest not in op_pages: op_pages.append(dest)
   if not Path(dest).stem.lower().startswith('operation-'):
    meta[dest]['name']=label;meta[dest]['key']=norm(label)
op_pages=sorted(set(op_pages))

archive_entries=[]
if archive:
 for src,label,target,dest in links:
  if src==archive and dest in op_pages:archive_entries.append({'key':meta[dest]['key'],'name':label,'page':dest})
page_by_key=defaultdict(list)
for p in op_pages:page_by_key[meta[p]['key']].append(p)
arch_by_key=defaultdict(list)
for e in archive_entries:arch_by_key[e['key']].append(e)
arch_pages={e['page'] for e in archive_entries}; missing=[p for p in op_pages if p not in arch_pages]
no_page=[]
if archive:
 for p,label,target in broken:
  if p==archive and (label.lower().startswith('operation ') or '/operation' in target.lower()):no_page.append({'key':norm(label),'name':label,'page':''})
dup_names={k:v for k,v in page_by_key.items() if k and len(v)>1}
idmap=defaultdict(list)
for p in op_pages:
 if meta[p]['id']:idmap[meta[p]['id'].lower()].append(p)
dup_ids={k:v for k,v in idmap.items() if len(v)>1}
status_ev=defaultdict(list)
for p in op_pages:
 if meta[p]['status'] in {'complete','active','planned','cancelled'}:status_ev[meta[p]['key']].append((p,meta[p]['status'],meta[p]['status_raw']))
indexes=[p for p in text if Path(p).name.lower() in {'operation-archive.md','home.md','library-status.md','future-projects.md','recovered-operations-inbox.md','projector.md','plane.md'}]
for idx in indexes:
 for n,line in enumerate(text[idx].splitlines(),1):
  probe=mdlink.sub('',line);st=canon(probe)
  if st not in {'complete','active','planned','cancelled'}:continue
  ln=norm(line)
  for k in page_by_key:
   if len(k)>4 and k in ln:status_ev[k].append((f'{idx}:{n}',st,line.strip()[:160]))
conflicts={k:v for k,v in status_ev.items() if len({x[1] for x in v})>1}
missing_dates=[p for p in op_pages if meta[p]['status']=='complete' and not meta[p]['date']]
orphans=[p for p in text if incoming[p]==0 and Path(p).name.lower() not in {'home.md','readme.md'}]
susp=[]
seen_susp=set()
for idx in indexes:
 for n,line in enumerate(text[idx].splitlines(),1):
  for label,target in mdlink.findall(line):
   if label.lower().startswith('operation ') and label.lower() not in {'operation archive','operation template'}:
    dest=resolve(idx,target)
    if dest not in op_pages:
     item=(f'{idx}:{n}','operation link has no matched operation page: '+label)
     if item not in seen_susp:susp.append(item);seen_susp.add(item)
  m=re.match(r'\s*\|\s*(Operation [^|]+)\s*\|',line,re.I)
  if m and m.group(1).lower()!='operation':
   name=m.group(1).strip()
   if norm(name) not in page_by_key:
    item=(f'{idx}:{n}','named operation has no dedicated page: '+name)
    if item not in seen_susp:susp.append(item);seen_susp.add(item)
evidence_backlog=[]
if archive:
 for n,line in enumerate(text[archive].splitlines(),1):
  cells=[c.strip() for c in line.strip().strip('|').split('|')]
  if len(cells)>=5 and cells[-1].lower()=='yes':
   raw=cells[0]
   lm=mdlink.search(raw)
   name=(lm.group(1) if lm else raw).strip()
   if name.lower().startswith('operation ') and norm(name) not in page_by_key:
    evidence_backlog.append(f'{name} ({archive}:{n})')
backlog_keys={norm(x.split(' (',1)[0]) for x in evidence_backlog}
susp=[item for item in susp if not any(k and k in norm(item[1]) for k in backlog_keys)]

report={'root':str(root),'canonical_archive':archive,'markdown_pages':len(text),'operation_pages':len(op_pages),'archive_entries':len(archive_entries),'missing_from_archive':missing,'archive_entries_without_pages':no_page,'conflicting_statuses':conflicts,'duplicate_names':dup_names,'duplicate_ids':dup_ids,'broken_internal_links':broken,'missing_completion_event_dates':missing_dates,'orphan_pages':orphans,'evidence_reconstruction_backlog':evidence_backlog,'suspicious_cross_index':susp,'indexes':indexes,'operation_metadata':[meta[p] for p in op_pages]}
Path('/tmp/library-census.json').write_text(json.dumps(report,indent=2))
L=[];a=L.append
a('# LIBRARY CENSUS  SHENANIGANS DETECTOR');a('');a(f'- Root: {root}');a(f'- Likely canonical archive: {archive or "NOT FOUND"}');a(f'- Markdown pages: **{len(text)}**');a(f'- Operations in archive: **{len(archive_entries)}**');a(f'- Operation pages found: **{len(op_pages)}**')
sections=[('Missing from archive',missing),('Archive entries without pages',[x['name'] for x in no_page]),('Conflicting statuses',[k+': '+'; '.join(x[0]+'='+x[1] for x in v) for k,v in conflicts.items()]),('Duplicate operation names',[k+': '+', '.join(v) for k,v in dup_names.items()]),('Duplicate operation IDs',[k+': '+', '.join(v) for k,v in dup_ids.items()]),('Broken internal links',[p+': '+label+' -> '+t for p,label,t in broken]),('Missing completion/event dates',missing_dates),('Orphan pages',orphans),('Evidence reconstruction backlog',evidence_backlog),('Suspicious cross-index inconsistencies',[p+': '+why for p,why in susp])]
for name,items in sections:
 a('');a(f'## {name} ({len(items)})');a('')
 if items:
  for x in items:a('- '+x)
 else:a('- PASS')
a('');a('## Interpretation note');a('');a('- Broken links and duplicates are deterministic. Status/date/orphan/index findings are conservative heuristics and should be reviewed before edits.')
Path('/tmp/library-census.md').write_text('\n'.join(L)+'\n')
print('/tmp/library-census.md')
