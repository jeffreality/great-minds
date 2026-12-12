#!/usr/bin/env python3
"""Great Minds offline discovery and review packets."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
FACETS = ('disciplines', 'artifact_types', 'activities', 'thinking_approaches')
DISCOVERY = (*FACETS, 'capabilities', 'connections', 'maturity', 'source_coverage', 'maturity_evidence')
NON_PROFILES = {'README.md', 'ROSTER.md', 'RESEARCH-BACKLOG.md'}
PUBLIC_DIRS = {'audits', 'catalog', 'core', 'docs', 'modes', 'personas', 'research',
               'profiles', 'reference', 'schemas', 'setup', 'teams', 'techniques', 'templates', 'upstream', 'workflows'}
READING_DIRS = {'audits', 'core', 'reference', 'templates', 'workflows', 'techniques', 'modes'}
PRIVATE_URL = re.compile(r'https?://(?:mail\.google\.com/mail/u/|docs\.google\.com/document/d/|chatgpt\.com/library\?file_id=)', re.I)
PROTECTED_PATH = re.compile(r'(?<![\w/])(?:file://|/(?:Users|home)/|(?:\.\./)*(?:private|\.git|\.codex-work|migration|_upstream)/)', re.I)
LINK = re.compile(r'(\[[^\]\n]+\])\(([^\s()]+)\)')
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
STOP = set('a an the to in of and or with by my our i for please help me this review is as on how can what should it decision decisions project'.split())


def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'), object_pairs_hook=unique_keys)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key: ' + key)
        result[key] = value
    return result


def catalog():
    return load('catalog/index.json')['personas']


def teams():
    return load('teams/index.json')


def parse_profile(text):
    if not text.startswith('---\n') or '\n---\n' not in text[4:]:
        raise ValueError('missing or unterminated front matter')
    header, body = text[4:].split('\n---\n', 1)
    result = {}
    for line in header.splitlines():
        key, value = line.split(': ', 1)
        if key in result:
            raise ValueError('duplicate key ' + key)
        result[key] = json.loads(value, object_pairs_hook=unique_keys)
    return result, body


def meta(path):
    return parse_profile(path.read_text(encoding='utf-8'))[0]


def normalized(value):
    return ' '.join(re.findall(r'[\w]+', value.casefold()))


def qualified_id(persona_id):
    return ('JBB/' if persona_id == 'jeffrey-berthiaume' else 'great-minds/') + persona_id


def identities(person):
    pid = person['id']
    return [pid, qualified_id(pid), 'JBB/' + pid, person['name'], person.get('legacy_id'), *person['aliases']]


def resolve_persona(value, people):
    matches = [pid for pid, p in people.items() if value.strip().casefold() in
               {alias.casefold() for alias in identities(p) if alias}]
    if len(matches) != 1:
        raise ValueError(('ambiguous' if matches else 'unknown') + ' persona ID: ' + value)
    return matches[0]


def score_profile(query, p):
    terms = set(normalized(query).split()) - STOP
    fields = [
        ('identity', 12, [alias for alias in [p['id'], p['name'], p.get('legacy_id'), *p['aliases']] if alias]),
        ('capability', 7, [c['skill'] for c in p['capabilities']] + p['work_strengths']),
        ('artifact', 6, p['artifact_types']), ('activity', 6, p['activities']),
        ('discipline', 5, p['disciplines']), ('approach', 4, p['thinking_approaches']),
        ('invitation', 2, [p['activation']])]
    hits = []
    score = 0
    for label, weight, values in fields:
        words = sorted(terms & set(normalized(' '.join(values)).split()))
        if words:
            score += weight * len(words)
            hits.append(label + ' (' + ', '.join(words) + ')')
    if normalized(query) in {normalized(a) for a in identities(p) if a}:
        score += 100
    return score, hits


def search(query, **filters):
    out = []
    for p in catalog():
        values = dict(p, skills=[c['skill'] for c in p['capabilities']])
        if any(v is not None and (v != p['maturity'] if k == 'maturity' else v not in values[k])
               for k, v in filters.items()):
            continue
        score, hits = score_profile(query, p)
        if score or (not query and any(v is not None for v in filters.values())):
            out.append(dict(p, score=score, matched=hits))
    return sorted(out, key=lambda row: (-row['score'], row['name'].casefold()))


def ranked_panel(team, query, people):
    roster = team.get('roster', {})
    priority = dict.fromkeys([*team['personas'], *roster])
    terms = set(normalized(query).split()) - STOP
    candidates = []
    for pid in priority:
        p = people[pid]
        score, reasons = score_profile(query, p)
        focus_hits = sorted(terms.intersection(normalized(roster.get(pid, '')).split()))
        if focus_hits:
            score += 5 * len(focus_hits)
            reasons.append('team focus (' + ', '.join(focus_hits) + ')')
        candidates.append(dict(id=pid, score=score, matched=reasons, reason=p['activation'],
                               limitation=p['capabilities'][0]['limitation']))
    return sorted(candidates, key=lambda candidate: -candidate['score'])


def route(query):
    q = ' ' + normalized(query) + ' '
    found = []
    people = {p['id']: p for p in catalog()}
    exact = next((p for p in people.values() if query.strip().casefold() in
                  {alias.casefold() for alias in identities(p) if alias}), None)
    for team in teams():
        phrases = {}
        for phrase in team['keywords'] + team.get('skills', []):
            phrases.setdefault(normalized(phrase), phrase)
        hits = [label for phrase, label in phrases.items() if ' ' + phrase + ' ' in q]
        candidates = ranked_panel(team, query, people)[:len(team['personas'])]
        best = people[candidates[0]['id']]
        query_words = set(normalized(query).split()) - STOP
        exact_facet = normalized(query) in {normalized(v) for v in best['work_strengths'] +
            best['artifact_types'] + best['activities'] + best['thinking_approaches'] + best['domains']}
        direct_terms = set(normalized(' '.join(best['work_strengths'] + best['artifact_types'] +
            best['activities'] + best['domains'])).split())
        focus_match = any(len(query_words.intersection(normalized(focus).split())) >= 2
                          for focus in team.get('roster', {}).values())
        roster = list(team.get('roster', team['personas']))
        named_panel = exact and exact['id'] in roster
        if hits or named_panel or exact_facet or focus_match or len(query_words & direct_terms) >= 2:
            top = people[candidates[0]['id']]
            score = sum(len(normalized(k).split())**2 for k in hits)
            if named_panel:
                score += 100 - roster.index(exact['id'])
                hits.append(exact['name'])
            active_ids = {p['id'] for p in candidates}
            result = dict(team=team, score=score, matched=hits, panel=candidates,
                          connections=[c for c in top['connections'] if c['persona'] not in active_ids])
            if 'roster' in team:
                result['packet_args'] = ['--team', team['id'], '--brief', query]
            found.append(result)
    if exact and not any(exact['id'] in r['team'].get('roster', r['team']['personas']) for r in found):
        found.append(dict(team={'id': None, 'purpose':'Requested individual lens', 'personas':[exact['id']]},
                          score=100, matched=[exact['name']], packet_args=['--personas', exact['id']],
                          panel=[dict(id=exact['id'],score=100,matched=['exact identity'],
                                      reason=exact['activation'],limitation=exact['capabilities'][0]['limitation'])],
                          connections=exact['connections']))
    return sorted(found, key=lambda row: (-row['score'], -row['panel'][0]['score'], row['team']['id'] or ''))


def select(team=None, include='', exclude='', personas='', brief=''):
    if bool(team) == bool(personas):
        raise ValueError('specify one team or a comma-separated set of personas')
    t = next((x for x in teams() if x['id'] == team), None) if team else {
        'purpose': 'Custom panel', 'personas': [], 'methods': [], 'techniques': []}
    if t is None:
        raise ValueError('unknown team: ' + team)
    people = {p['id']: p for p in catalog()}
    def ids(value):
        return [resolve_persona(x, people) for x in value.split(',') if x.strip()]
    additions, exclusions = ids(include) + ids(personas), ids(exclude)
    if set(additions) & set(exclusions):
        raise ValueError('same persona explicitly included and excluded')
    defaults = t['personas']
    if 'roster' in t:
        defaults = [p['id'] for p in ranked_panel(t, brief, people)]
    selected = [p for p in dict.fromkeys(additions + defaults) if p not in exclusions]
    if 'roster' in t:
        selected = selected[:max(len(t['personas']), len(set(additions)))]
    if not selected or len(selected) > 5:
        raise ValueError('select one to five personas')
    return t, [people[pid] for pid in selected]


def public_path(path):
    rel = Path(path)
    if (rel.is_absolute() or not rel.parts or '..' in rel.parts or
        any(part.startswith('.') for part in rel.parts) or
        (len(rel.parts) > 1 and rel.parts[0] not in PUBLIC_DIRS) or
        (len(rel.parts) == 1 and rel.suffix != '.md') or
        rel.name.endswith('.local.md') or rel.as_posix() == 'upstream/JEFFREY-PR-DRAFT.md'):
        raise ValueError('outside public edition: ' + path)
    f = ROOT / rel
    if f.resolve() != f or not f.is_file():
        raise ValueError('missing or redirected public file: ' + path)
    return f


def reading_path(path):
    rel = Path(path)
    if not rel.parts or (rel.parts[0] not in READING_DIRS and path not in
                         {'RUN-CREATIVE-CRITIQUE.md', 'RUN-PROJECT-AUDIT.md'}):
        raise ValueError('invalid required reading: ' + path)
    public_path(path)
    return path


def workflow_section(reference):
    path, separator, anchor = reference.partition('#')
    if path != 'workflows/PLAYBOOKS.md' or not separator or not SLUG.fullmatch(anchor):
        raise ValueError('invalid workflow section: ' + reference)
    content = public_path(reading_path(path)).read_text(encoding='utf-8')
    sections = re.split(r'^## ', content, flags=re.M)[1:]
    matches = [s for s in sections if
               normalized(s.splitlines()[0]).replace(' ', '-') == anchor]
    if len(matches) != 1:
        raise ValueError('missing or ambiguous workflow section: ' + reference)
    return '## ' + matches[0].rstrip() + '\n'


def packet(team=None, include='', exclude='', personas='', brief=''):
    t, selected = select(team, include, exclude, personas, brief)
    covered = set()
    paths = ['RUN.md','core/AUDIT-CONTRACT.md','core/AUDIT-CONTINUITY.md','core/AUDIT-QUALITY-CHECK.md',
             'core/PROFILE-DEPTH.md','modes/GOOD-AND.md','workflows/CONSTRUCTIVE-REVIEW.md','techniques/CONTEXT-INTEROP.md']
    required = []
    for x in selected:
        path = 'personas/' + x['id'] + '.md'
        if not SLUG.fullmatch(x['id']) or x['path'] != path:
            raise ValueError('invalid profile path')
        f = public_path(path)
        m = meta(f)
        if m['visibility'] != 'public-cleared' or x['sha256'] != hashlib.sha256(f.read_bytes()).hexdigest():
            raise ValueError('unpublished or stale dossier: ' + path)
        paths.append(path)
        required.extend(m['required_readings'])
        covered.update(m['embedded_readings'])
    paths.extend(reading_path(p) for p in t['methods'] + t['techniques'] + required if p not in covered)
    if team == 'naming':
        paths.append('workflows/NAMING-PLAYBOOK.md')
    if team == 'launch':
        paths.extend(['RUN-PROJECT-AUDIT.md', 'core/AUDIT-MANIFEST.md'])
    header = ('# Great Minds review packet\n\nTeam: ' + t['purpose'] + '\nPanel: ' +
              ', '.join(p['name'] for p in selected) +
              '\n\nUse authorized current artifacts and project context. Read each selected dossier and embedded method. '
              'Record missing evidence as NOT ASSESSED. This packet supplies guidance for a review.\n\n')
    sections = []
    if team:
        reference = t['workflow']
        sections.append('<!-- BEGIN ' + reference + ' -->\n\n' + workflow_section(reference) +
                        '\n<!-- END ' + reference + ' -->')
    for path in dict.fromkeys(paths):
        content = public_path(path).read_text(encoding='utf-8')
        if PRIVATE_URL.search(content) or (path.startswith('personas/') and PROTECTED_PATH.search(content)):
            raise ValueError('protected source URL in ' + path)
        sections.append('<!-- BEGIN ' + path + ' -->\n\n' + content + '\n<!-- END ' + path + ' -->')
    return header + '\n\n'.join(sections)


def check_schema(value, spec, field):
    types = {'string': str, 'array': list, 'integer': int, 'object': dict, 'null': type(None)}
    expected = spec.get('type', [])
    if isinstance(expected,str):
        expected = [expected]
    if expected and type(value) not in [types[t] for t in expected]:
        raise ValueError('wrong type for ' + field)
    if 'const' in spec and (type(value) is not type(spec['const']) or value != spec['const']):
        raise ValueError('wrong constant ' + field)
    if 'enum' in spec and value not in spec['enum']:
        raise ValueError('invalid value for ' + field)
    if isinstance(value, str):
        if len(value.strip()) < spec.get('minLength', 0) or ('pattern' in spec and not re.fullmatch(spec['pattern'],value)):
            raise ValueError('invalid string ' + field)
    if type(value) is int and not spec.get('minimum', value) <= value <= spec.get('maximum', value):
        raise ValueError('out of range ' + field)
    if isinstance(value, list):
        if len(value) < spec.get('minItems', 0) or (spec.get('uniqueItems') and
            len({json.dumps(v, sort_keys=True) for v in value}) != len(value)):
            raise ValueError('empty or duplicate values in ' + field)
        for item in value:
            check_schema(item, spec.get('items', {}), field + '[]')
    if isinstance(value, dict):
        missing = set(spec.get('required', [])) - value.keys()
        if missing:
            raise ValueError('missing ' + field + '.' + ', '.join(sorted(missing)))
        for key, val in value.items():
            child = spec.get('properties', {}).get(key, spec.get('additionalProperties', {}))
            if child is False:
                raise ValueError('unexpected key ' + field + '.' + key)
            check_schema(val, child, field + '.' + key)


def embedded_text(path, dossier):
    src = public_path(reading_path(path))
    def retarget(m):
        url = m[2]
        if re.match(r'^[a-z]+:|^#|^/', url, re.I):
            return m[0]
        target, sep, anchor = url.partition('#')
        return m[1] + '(' + os.path.relpath(src.parent / target, dossier.parent) + sep + anchor + ')'
    return LINK.sub(retarget, src.read_text(encoding='utf-8').strip())


def check_embeds(body, paths, dossier):
    declared = re.findall(r'^## Embedded working material: `([^`\n]+)`$', body, re.M)
    closed = re.findall(r'^<!-- END EMBED: (.+?) -->$', body, re.M)
    if sorted(declared) != sorted(paths) or declared != closed:
        raise ValueError('embedded boundaries and declarations differ')
    for path in paths:
        tail = body.split('## Embedded working material: `' + path + '`\n', 1)[1].lstrip()
        intro, _, after = tail.partition('\n\n')
        copy, sep, _ = after.partition('\n<!-- END EMBED: ' + path + ' -->')
        if not sep or not intro.startswith('> Complete working method/reference') or copy != embedded_text(path, dossier):
            raise ValueError('embedded copy differs from ' + path)


def evidence_level(evidence, body, criteria):
    known = {k for level in criteria for k in level}
    if set(evidence) - known:
        raise ValueError('unknown maturity criterion')
    for key, excerpt in evidence.items():
        if not excerpt.strip() or excerpt not in body:
            raise ValueError('unresolved maturity evidence: ' + key)
    if len(set(evidence.values())) != len(evidence):
        raise ValueError('reused evidence for distinct maturity criteria')
    level = 0
    for i, required in enumerate(criteria[1:], 1):
        if not set(required) <= evidence.keys():
            break
        level = i
    return level


def check_source_locator(reference, persona):
    path, sep, label = reference.partition('#')
    source = public_path(path)
    if not sep:
        return
    text = source.read_text(encoding='utf-8')
    # Historical ledgers address table rows and source IDs as well as headings.
    if path == 'reference/COMMUNICATION-SOURCES.md':
        exists = label == persona['id'] and ('../personas/' + label + '.md)') in text
    elif path == 'reference/LEGACY-COMMUNICATION-ROUTER.md' and label == 'relevant-rows':
        surname = persona['name'].split()[-1]
        exists = any(l.startswith('|') and surname.casefold() in l.casefold() for l in text.splitlines())
    elif path == 'reference/PERSONALITY-SOURCES.md' and label == 'named-records':
        exists = persona['name'] in text
    else:
        title = normalized(label.replace('-', ' '))
        headings = re.findall(r'^#{1,6} (.+)$', text, re.M)
        exists = bool(title) and any((' ' + normalized(h) + ' ').startswith(' ' + title + ' ') for h in headings)
    if not exists:
        raise ValueError('missing source locator: ' + reference)


def row_for(file, path, schema, rules):
    data = file.read_bytes()
    m, body = parse_profile(data.decode('utf-8'))
    check_schema(m, schema, path)
    if m['id'] != file.stem or m['visibility'] != 'public-cleared':
        raise ValueError('invalid identity or visibility')
    if 'namespace' in m and m['namespace'] != qualified_id(m['id']).split('/')[0]:
        raise ValueError('inconsistent namespace')
    if m.get('qualified_id', qualified_id(m['id'])) != qualified_id(m['id']):
        raise ValueError('inconsistent qualified ID')
    if PRIVATE_URL.search(data.decode('utf-8')) or PROTECTED_PATH.search(data.decode('utf-8')):
        raise ValueError('protected source in public dossier')
    for field in FACETS:
        if set(m[field]) - set(rules['taxonomy'][field]):
            raise ValueError('unknown term in ' + field)
    if set(m['domains']) - set(rules['taxonomy']['disciplines']):
        raise ValueError('unknown domain')
    skills = [c['skill'] for c in m['capabilities']]
    if len(set(skills)) != len(skills) or set(skills) - set(rules['taxonomy']['skills']):
        raise ValueError('duplicate or unknown skill')
    level = evidence_level(m['maturity_evidence'], body, rules['maturity_criteria'])
    if level != m['maturity']:
        raise ValueError('unsupported maturity for ' + m['id'])
    for c in m['capabilities']:
        if (c['strength'] == 'bounded-application' and level < 2) or (c['strength'] == 'calibrated' and level < 5):
            raise ValueError('unsupported capability strength')
    for dep in m['required_readings']:
        reading_path(dep)
    for dep in m['embedded_sources']:
        check_source_locator(dep, m)
    check_embeds(body, m['embedded_readings'], file)
    sig = m['thinking_signature']
    return dict(id=m['id'],qualified_id=qualified_id(m['id']),name=m['name'],path=path,
                required_readings=m['required_readings'],embedded_readings=m['embedded_readings'],
                domains=m['domains'],aliases=m.get('aliases',[]),activation=m['activation'],
                archetypal_roles=sig['archetypal_roles'],work_strengths=sig['work_strengths'],
                status=m['status'],visibility=m['visibility'],origin=m['origin'],legacy_id=m.get('legacy_id'),
                **({'processing': m['processing']} if 'processing' in m else {}),
                **{key:m[key] for key in DISCOVERY}, maturity_label=rules['maturity_levels'][level],
                word_count=len(data.decode('utf-8').split()),sha256=hashlib.sha256(data).hexdigest())


def generated():
    rules = load('catalog/taxonomy.json')
    taxonomy = rules['taxonomy']
    if set(taxonomy) != {*FACETS, 'skills'} or any(not isinstance(v,list) or not v or
            len(v)!=len(set(v)) or any(not SLUG.fullmatch(x) for x in v) for v in taxonomy.values()):
        raise ValueError('invalid controlled taxonomy')
    if rules['maturity_levels'] != ['Candidate','Foundation','Developed','Deep','Comprehensive','Calibrated'] or len(rules['maturity_criteria']) != 6:
        raise ValueError('invalid maturity scale')
    criteria = rules['maturity_criteria']
    if criteria[0] or any(not isinstance(group,list) or not group for group in criteria[1:]):
        raise ValueError('invalid maturity evidence gates')
    all_keys = [key for group in criteria for key in group]
    if len(set(all_keys)) != len(all_keys) or any(not re.fullmatch('[a-z]+(?:_[a-z]+)*',k) for k in all_keys):
        raise ValueError('invalid or duplicate maturity criterion')
    schema = load('schemas/persona.schema.json')
    rows = []
    aliases = {}
    for file in sorted((ROOT/'personas').glob('*.md')):
        if file.name in NON_PROFILES or file.name.endswith('.local.md'):
            continue
        path = file.relative_to(ROOT).as_posix()
        try:
            row = row_for(public_path(path), path, schema, rules)
            for value in identities(row):
                if not value:
                    continue
                key = value.casefold().strip()
                if aliases.setdefault(key,row['id']) != row['id']:
                    raise ValueError('ambiguous identity: ' + value)
            rows.append(row)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            raise ValueError(path + ': ' + str(exc)) from exc
    ids = {p['id'] for p in rows}
    for p in rows:
        targets = [c['persona'] for c in p['connections']]
        if set(targets) - ids or p['id'] in targets or len(targets) != len(set(targets)):
            raise ValueError('invalid connection: ' + p['id'])
    panels = teams()
    seen = set()
    for t in panels:
        if PRIVATE_URL.search(json.dumps(t)) or PROTECTED_PATH.search(json.dumps(t)):
            raise ValueError('protected source in team metadata')
        for field in ('personas','keywords','methods','techniques'):
            if not isinstance(t[field],list) or any(not isinstance(v,str) or not v.strip() for v in t[field]):
                raise ValueError('invalid team ' + field)
        if (not SLUG.fullmatch(t['id']) or t['id'] in seen or not t['purpose'].strip() or
            set(t['personas']) - ids or not 1 <= len(t['personas']) <= 5 or len(set(t['personas'])) != len(t['personas'])):
            raise ValueError('bad team ' + t['id'])
        if 'skills' in t:
            skills = t['skills']
            if (not isinstance(skills, list) or not skills or
                any(skill not in taxonomy['skills'] for skill in skills) or len(set(skills)) != len(skills)):
                raise ValueError('bad team skills: ' + t['id'])
        if 'roster' in t:
            roster = t['roster']
            if (not isinstance(roster, dict) or len(roster) <= len(t['personas']) or
                set(roster) - ids or set(t['personas']) - set(roster) or
                any(not isinstance(focus, str) or not focus.strip() for focus in roster.values())):
                raise ValueError('bad team roster: ' + t['id'])
        seen.add(t['id'])
        workflow_section(t['workflow'])
        for path in t['methods'] + t['techniques']:
            reading_path(path)
    rows.sort(key=lambda p:p['name'].casefold())
    idx = dict(schema_version=1,project='Great Minds',namespace='great-minds',personas=rows)
    web = dict(personas=rows, teams=panels, taxonomy=taxonomy, maturity_levels=rules['maturity_levels'])
    table = ['# Great Minds — permanent named roster', '',
             'Each entry links to the full dossier and its evidence. Maturity describes documented coverage.', '',
             '| Name | Domains | Thinking strengths | Maturity | When to invite |','|---|---|---|---|---|']
    for row in rows:
        cells = ['[' + row['name'] + '](' + Path(row['path']).name + ')', ', '.join(row['domains']),
                 ', '.join(row['work_strengths']), row['maturity_label'], row['activation']]
        table.append('| ' + ' | '.join(c.replace('|', r'\|') for c in cells) + ' |')
    table.extend(['','See the [research queue for these dossiers](../research/RESEARCH-BACKLOG.md) and the [candidate list](RESEARCH-BACKLOG.md).',''])
    return {'catalog/index.json':json.dumps(idx,ensure_ascii=False,indent=2)+'\n',
            'personas/ROSTER.md':'\n'.join(table),
            'docs/data.js':'window.GREAT_MINDS = '+json.dumps(web,ensure_ascii=False,separators=(',',':'))+';\n'}


def reindex():
    files = generated()
    for path, content in files.items():
        dst = ROOT/path
        if dst.resolve() != dst:
            raise ValueError('redirected generated file: ' + path)
        dst.parent.mkdir(exist_ok=True)
        if not dst.exists() or dst.read_text(encoding='utf-8') != content:
            dst.write_text(content,encoding='utf-8')
    return len(catalog())


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if attr.get('id'):
            self.anchors.add(attr['id'])
        for key in ('href','src'):
            if attr.get(key):
                self.targets.append(attr[key])


def check_link(file, url):
    if re.match(r'^(?:https?|mailto):', url, re.I):
        return
    target, _, fragment = unquote(url).partition('#')
    if target.startswith('/') or re.match(r'^[a-z]+:', target, re.I):
        raise ValueError('nonportable or protected link ' + url)
    dest = Path(os.path.abspath(file.parent / target)) if target else file
    if not dest.is_relative_to(ROOT) or dest.resolve() != dest:
        raise ValueError('outside public edition: ' + url)
    rel = dest.relative_to(ROOT)
    if rel.parts and (rel.parts[0] not in PUBLIC_DIRS | {'scripts','tests'} and
                      not (len(rel.parts) == 1 and (rel.suffix == '.md' or rel.name in {'LICENSE','.gitignore'}))):
        raise ValueError('outside public edition: ' + url)
    if rel.name.endswith('.local.md') or any(part.startswith('.') and part != '.gitignore' for part in rel.parts) or rel.as_posix() == 'upstream/JEFFREY-PR-DRAFT.md':
        raise ValueError('protected link ' + url)
    if not dest.exists():
        raise ValueError('missing ' + url)
    if fragment and dest.is_file():
        contents = dest.read_text(encoding='utf-8')
        if dest.suffix == '.html':
            html = PageLinks()
            html.feed(contents)
            anchors = html.anchors
        elif dest.suffix == '.md':
            titles = re.findall(r'^#{1,6} +(.+)$', contents, re.M)
            anchors = {re.sub(r'[^\w -]', '', t.lower()).replace(' ', '-') for t in titles}
            anchors.update(re.findall(r'(?:id|name)="([^"]+)"', contents))
        else:
            return
        if fragment not in anchors:
            raise ValueError('missing anchor ' + url)


def tracked_local_files():
    """Check the index only in a Git checkout; an extracted Markdown kit also works."""
    if not (ROOT / '.git').exists() or not shutil.which('git'):
        return []
    def git(*args):
        result = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True)
        if result.returncode:
            raise ValueError('could not inspect this checkout for tracked local files')
        return os.fsdecode(result.stdout)
    if Path(git('rev-parse', '--show-toplevel').strip()).resolve() != ROOT:
        raise ValueError('unexpected Git root during local-file check')
    files = git('ls-files', '--cached', '-z', '--', 'private', 'migration', '_upstream',
                '.codex-work', '.env', '.env.*', '*.local.md',
                'upstream/JEFFREY-PR-DRAFT.md')
    return [p for p in files.split('\0') if p]


def validate():
    errors = []
    try:
        errors.extend('local-only file is tracked: ' + p for p in tracked_local_files())
        for asset in (ROOT/'docs').rglob('*'):
            if asset.is_symlink():
                errors.append('redirected browser asset: ' + asset.name)
            elif asset.suffix in {'.html', '.js', '.css', '.json'}:
                content = asset.read_text(encoding='utf-8')
                if PRIVATE_URL.search(content) or PROTECTED_PATH.search(content):
                    errors.append('protected reference in browser asset: ' + asset.name)
        for path, expected in generated().items():
            if public_path(path).read_text(encoding='utf-8') != expected:
                errors.append('stale generated file: ' + path)
        files = list(ROOT.glob('*.md'))
        for name in PUBLIC_DIRS:
            files.extend((ROOT/name).rglob('*.md'))
        for file in files:
            path = file.relative_to(ROOT).as_posix()
            if file.name.endswith('.local.md') or path == 'upstream/JEFFREY-PR-DRAFT.md':
                continue
            content = public_path(path).read_text(encoding='utf-8')
            if PRIVATE_URL.search(content):
                errors.append('protected source URL in ' + path)
            for match in LINK.finditer(content):
                try:
                    check_link(file, match[2])
                except ValueError as exc:
                    errors.append(path + ': ' + str(exc))
        for page in (ROOT/'docs').glob('*.html'):
            html = PageLinks()
            html.feed(public_path(page.relative_to(ROOT).as_posix()).read_text(encoding='utf-8'))
            for target in html.targets:
                try:
                    check_link(page, target)
                except ValueError as exc:
                    errors.append(page.name + ': ' + str(exc))
    except (ValueError, OSError, KeyError, TypeError, IndexError) as e:
        errors.append(str(e))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest='cmd', required=True)
    cmds.add_parser('list')
    q = cmds.add_parser('search')
    q.add_argument('query', nargs='?', default='')
    for flag, field in [('discipline','disciplines'),('skill','skills'),('artifact','artifact_types'),
                        ('activity','activities'),('approach','thinking_approaches')]:
        q.add_argument('--'+flag, dest=field)
    q.add_argument('--maturity', type=int, choices=range(6))
    cmds.add_parser('route').add_argument('query')
    q = cmds.add_parser('packet')
    group = q.add_mutually_exclusive_group(required=True)
    group.add_argument('--team')
    group.add_argument('--personas',default='')
    q.add_argument('--include',default='')
    q.add_argument('--exclude',default='')
    q.add_argument('--brief', default='', help='rank a team roster for this task')
    cmds.add_parser('reindex')
    cmds.add_parser('validate')
    o = parser.parse_args()
    try:
        if o.cmd == 'list':
            print('\n'.join(x['id']+' — '+x['name'] for x in catalog()))
        elif o.cmd == 'search':
            print(json.dumps(search(o.query, **{k:getattr(o,k) for k in (*FACETS,'skills','maturity')}),indent=2,ensure_ascii=False))
        elif o.cmd == 'route':
            print(json.dumps(route(o.query),indent=2,ensure_ascii=False))
        elif o.cmd == 'packet':
            print(packet(o.team,o.include,o.exclude,o.personas,o.brief))
        elif o.cmd == 'reindex':
            print('Reindexed', reindex(), 'public dossiers.')
        else:
            errors = validate()
            print('\n'.join(errors) if errors else f'PASS: {len(catalog())} public dossiers and {len(teams())} panels.')
            return int(bool(errors))
    except (ValueError,OSError,KeyError,TypeError) as e:
        print(str(e),file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
