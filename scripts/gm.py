#!/usr/bin/env python3
"""Great Minds: offline catalog discovery and packet generation, not an AI runtime."""
import argparse, hashlib, json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path): return json.loads((ROOT/path).read_text(encoding='utf-8'))
def catalog(): return load('catalog/index.json')['personas']
def teams(): return load('teams/index.json')
def meta(p):
    lines=p.read_text(encoding='utf-8').splitlines()
    if not lines or lines[0]!='---': raise ValueError('missing front matter')
    result={}
    for line in lines[1:]:
        if line=='---': return result
        key,value=line.split(': ',1)
        if key in result: raise ValueError('duplicate key '+key)
        result[key]=json.loads(value)
    raise ValueError('unterminated front matter')
def normalized(s): return ' '.join(re.findall(r'[\w]+',s.casefold()))
def search(query):
    terms=normalized(query).split(); out=[]
    for p in catalog():
        text=normalized(' '.join([p['name'],*p['aliases'],*p['domains'],*p['work_strengths'],p['activation']]))
        n=sum(bool(re.search(r'\b'+re.escape(t)+r'\b',text)) for t in terms)
        if n:out.append((n,p))
    return [p for n,p in sorted(out,key=lambda x:(-x[0],x[1]['name']))]
def route(query):
    q=' '+normalized(query)+' '; matches=[]
    for t in teams():
        hits=[k for k in t['keywords'] if ' '+normalized(k)+' ' in q]
        if hits: matches.append((sum(len(normalized(k).split())**2 for k in hits),t,hits))
    return [{'team':t,'score':n,'matched':hits} for n,t,hits in sorted(matches,key=lambda x:(-x[0],x[1]['id']))]
def resolve_persona(value, people):
    q=value.strip().casefold()
    for pid,p in people.items():
        if q in [pid.casefold(),qualified_id(pid).casefold(),('JBB/'+pid).casefold(),p['name'].casefold(),*[a.casefold() for a in p['aliases']]]:
            return pid
    raise ValueError('unknown persona ID: '+value)
def select(team,include='',exclude=''):
    t=next((x for x in teams() if x['id']==team),None)
    if t is None:raise ValueError('unknown team: '+team)
    people={p['id']:p for p in catalog()}
    additions=[resolve_persona(x,people) for x in include.split(',') if x.strip()]; exclusions=[resolve_persona(x,people) for x in exclude.split(',') if x.strip()]
    unknown=set(additions+exclusions)-people.keys()
    if unknown:raise ValueError('unknown persona IDs: '+', '.join(sorted(unknown)))
    if set(additions)&set(exclusions):raise ValueError('same persona explicitly included and excluded')
    selected=list(dict.fromkeys(additions+t['personas'])); selected=[x for x in selected if x not in exclusions]
    if not selected:raise ValueError('empty panel')
    if len(selected)>5: raise ValueError('panel exceeds five; use --exclude to narrow')
    return t,[people[x] for x in selected]
def reading_path(path):
    rel=Path(path)
    if rel.is_absolute() or '..' in rel.parts or not rel.parts or rel.parts[0] not in {'audits','core','reference','templates','workflows','techniques','RUN-CREATIVE-CRITIQUE.md','RUN-PROJECT-AUDIT.md'}:
        raise ValueError('invalid required reading: '+path)
    f=(ROOT/rel).resolve()
    if ROOT not in f.parents or not f.is_file():raise ValueError('missing required reading: '+path)
    return path

def qualified_id(persona_id):
    return 'great-minds/' + persona_id

def row_for(file, path):
    m=meta(file); sig=m['thinking_signature']
    return dict(id=m['id'],qualified_id=qualified_id(m['id']),name=m['name'],required_readings=m['required_readings'],embedded_readings=m.get('embedded_readings',[]),path=path,domains=m['domains'],aliases=m.get('aliases',[]),activation=m['activation'],archetypal_roles=sig['archetypal_roles'],work_strengths=sig['work_strengths'],status=m['status'],visibility=m['visibility'],origin=m['origin'],legacy_id=m.get('legacy_id'),word_count=len(file.read_text(encoding='utf-8').split()),sha256=hashlib.sha256(file.read_bytes()).hexdigest())

def packet(team,include='',exclude=''):
    t,p=select(team,include,exclude)
    contents={}; covered=set()
    for x in p:
        f=ROOT/x['path']
        m=meta(f)
        if m['visibility'] != 'public-cleared': raise ValueError('profile is outside the public edition')
        contents[x['path']]=f.read_text(encoding='utf-8')
        covered.update(m.get('embedded_readings',[]))
    paths=['RUN.md','core/AUDIT-CONTRACT.md','core/AUDIT-CONTINUITY.md','core/AUDIT-QUALITY-CHECK.md','core/PROFILE-DEPTH.md','modes/GOOD-AND.md','workflows/CONSTRUCTIVE-REVIEW.md','techniques/CONTEXT-INTEROP.md']+[x['path'] for x in p]
    paths += [v for v in t['methods']+t['techniques'] if v not in covered]
    for x in p:
        paths.extend(reading_path(path) for path in x['required_readings'] if path not in covered)
    if team=='naming':paths.append('workflows/NAMING-PLAYBOOK.md')
    if team=='launch':paths+=['RUN-PROJECT-AUDIT.md','core/AUDIT-MANIFEST.md']
    return '# Great Minds review packet\n\nTeam: '+t['purpose']+'\nPanel: '+', '.join(x['name'] for x in p)+'\n\n' + 'Use only authorized current artifacts and project context. This packet is not a completed review. Read selected full dossiers; embedded methods remain canonical and need not be loaded twice. Apply relevant criteria and report missing evidence NOT ASSESSED.\n\n'+'\n\n'.join('<!-- BEGIN '+path+' -->\n\n'+(contents[path] if path in contents else (ROOT/path).read_text(encoding='utf-8'))+'\n<!-- END '+path+' -->' for path in dict.fromkeys(paths))

def validate():
    errors=[]; p=catalog(); ids=[x['id'] for x in p]; names=[x['name'].casefold() for x in p]; schema=load('schemas/persona.schema.json'); actual={x.name for x in (ROOT/'personas').glob('*.md')}-{'README.md','ROSTER.md','RESEARCH-BACKLOG.md'}
    if len(set(ids))!=len(ids) or len(set(names))!=len(names):errors.append('duplicate persona')
    if actual!={Path(x['path']).name for x in p}:errors.append('catalog mismatch')
    for x in p:
        f=ROOT/x['path']
        try:
            m=meta(f)
            if m['visibility'] != 'public-cleared': raise ValueError('profile is outside the public edition')
            if not set(schema['required'])<=m.keys():raise ValueError('missing required keys')
            if m['id']!=x['id'] or m['name']!=x['name'] or m['kind'] not in ['person','fictional-character']:raise ValueError('wrong identity or kind')
            if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',m['id']):raise ValueError('bad slug')
            if not set(schema['properties']['thinking_signature']['required'])<=m['thinking_signature'].keys():raise ValueError('missing signature')
            if not m['domains'] or not m['activation']:raise ValueError('empty activation or domains')
            if m['required_readings']!=x['required_readings']:raise ValueError('required readings catalog mismatch')
            for path in m['required_readings']:reading_path(path)
            if m.get('embedded_readings',[])!=x.get('embedded_readings',[]):raise ValueError('embedded readings catalog mismatch')
            for path in m.get('embedded_readings',[]):
                reading_path(path)
                if path not in f.read_text(encoding='utf-8'):raise ValueError('missing embedded material '+path)
            if x['qualified_id']!=qualified_id(x['id']):raise ValueError('wrong qualified identity')
            if hashlib.sha256(f.read_bytes()).hexdigest()!=x['sha256']:raise ValueError('hash mismatch')
        except (ValueError,OSError,KeyError) as e:errors.append(f'{f.name}: {e}')
    for t in teams():
        if not set(t['personas'])<=set(ids) or len(t['personas'])!=len(set(t['personas'])) or not 1<=len(t['personas'])<=5:errors.append('bad team '+t['id'])
        for path in t['methods']+t['techniques']:
            if not (ROOT/path).is_file():errors.append('missing '+path)
    for f in ROOT.rglob('*.md'):
        if any(x in f.relative_to(ROOT).parts for x in ('private','migration','_upstream')):continue
        for link in re.finditer(r'\[[^\]\n]+\]\(([^\s()]+)\)',f.read_text(encoding='utf-8')):
            target=link[1].split('#')[0]
            if target and not re.match(r'^[a-z]+:|/',target,re.I) and not (f.parent/target).exists():
                if f.parent==ROOT/'personas' and any((ROOT/Path(src).parent/target).exists() for src in meta(f).get('embedded_sources',[]) if '/' in src and not src.startswith('http')):continue
                errors.append(f'{f.relative_to(ROOT)}: missing {target}')
    # Active files must not contain direct private source URLs. Path pointers are OK; source record remains local.
    for f in ROOT.rglob('*.md'):
        if any(x in f.relative_to(ROOT).parts for x in ('private','migration','_upstream')):continue
        if re.search(r'https://(?:mail\.google\.com/mail/u/|docs\.google\.com/document/d/|chatgpt\.com/library\?file_id=)',f.read_text(encoding='utf-8')):errors.append('possible private source URL '+str(f.relative_to(ROOT)))
    return errors

def reindex():
    """Rebuild local derived index/roster after editing approved named profiles."""
    rows=[]; names=set(); ids=set()
    for file in sorted((ROOT/'personas').glob('*.md')):
        if file.name in {'README.md','ROSTER.md','RESEARCH-BACKLOG.md'}:continue
        m=meta(file)
        if m['visibility'] != 'public-cleared':
            raise ValueError('profile is outside the public edition: '+file.name)
        if m['kind'] not in ('person','fictional-character') or m['id']!=file.stem or m['id'] in ids or m['name'].casefold() in names: raise ValueError('invalid or duplicate identity: '+file.name)
        ids.add(m['id']); names.add(m['name'].casefold())
        rows.append(row_for(file,'personas/'+file.name))
    if not all(set(t['personas'])<=ids for t in teams()):raise ValueError('a team references a removed persona')
    rows.sort(key=lambda x:x['name'].casefold())
    (ROOT/'catalog/index.json').write_text(json.dumps(dict(schema_version=1,project='Great Minds',namespace='great-minds',personas=rows),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    head='# Great Minds — permanent named roster\n\nOnly identified real people or canon-defined fictional characters. Unselected is not failed or removed. These are bounded analytical lenses, not endorsements.\n\n| Name | Domains | Thinking strengths | When to invite |\n|---|---|---|---|\n'
    body='\n'.join('| ['+x['name']+']('+Path(x['path']).name+') | '+', '.join(x['domains'])+' | '+', '.join(x['work_strengths'])+' | '+x['activation'].replace('|','/')+' |' for x in rows)
    (ROOT/'personas/ROSTER.md').write_text(head+body+'\n\nSee [research backlog](RESEARCH-BACKLOG.md).\n',encoding='utf-8')
    return len(rows)

def main():
    a=argparse.ArgumentParser(description=__doc__); s=a.add_subparsers(dest='cmd',required=True)
    s.add_parser('list'); q=s.add_parser('search'); q.add_argument('query'); q=s.add_parser('route');q.add_argument('query');q=s.add_parser('packet');q.add_argument('--team',required=True);q.add_argument('--include',default='');q.add_argument('--exclude',default='');s.add_parser('validate');s.add_parser('reindex');o=a.parse_args()
    try:
        if o.cmd=='list': print('\n'.join(x['id']+' — '+x['name'] for x in catalog()))
        elif o.cmd=='search':print(json.dumps(search(o.query),indent=2,ensure_ascii=False))
        elif o.cmd=='route': print(json.dumps(route(o.query),indent=2,ensure_ascii=False))
        elif o.cmd=='packet':print(packet(o.team,o.include,o.exclude))
        elif o.cmd=='reindex': print('Reindexed '+str(reindex())+' named personas; run validate next.')
        else:
            errors=validate();print('\n'.join(errors) if errors else f'PASS: {len(catalog())} named personas, {len(teams())} teams, active links, profile hashes and targeted private-URL scan.');return 1 if errors else 0
    except (ValueError,OSError,KeyError) as e: print(str(e),file=sys.stderr);return 2
    return 0
if __name__=='__main__':raise SystemExit(main())
