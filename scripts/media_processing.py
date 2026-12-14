"""Track private source processing by person, file contents and model."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sqlite3

from persona_intake import SOURCE_SUFFIXES, check_id, media_destination, private_directory

DEFAULT_MODEL = 'GPT-6.2-Sol medium fast'


def register(commands):
    parser = commands.add_parser('processing', help='inspect and record private research passes')
    actions = parser.add_subparsers(dest='action', required=True)
    status = actions.add_parser('status', help='show queued files and completed model passes')
    status.add_argument('file', type=Path, nargs='?', help='check one source instead of listing the queue')
    status.add_argument('--person', help='filter by persona slug')
    status.add_argument('--model', help='check whether this model processed each file')
    requeue = actions.add_parser('requeue', help='queue an existing source for another model pass')
    complete = actions.add_parser('complete', help='record finished research and archive the source')
    for action in (requeue, complete):
        action.add_argument('file', type=Path, help='source file in the private media directory')
        action.add_argument('--model', help=f'processing model label (default: {DEFAULT_MODEL})')
    complete.add_argument('--verified-model', action='store_true',
                          help='the researcher verified the runtime model and preset')
    complete.add_argument('--coverage', required=True, help='sections actually inspected')
    complete.add_argument('--output', type=Path, action='append', required=True,
                          help='dossier, voice file, or research receipt; repeat for multiple outputs')


@contextmanager
def ledger(root):
    path = private_directory(root, 'research') / 'media-processing.sqlite3'
    if path.is_symlink():
        raise ValueError('redirected processing ledger')
    db = sqlite3.connect(path, timeout=15)
    db.row_factory = sqlite3.Row
    try:
        with db:
            db.execute('''CREATE TABLE IF NOT EXISTS runs (
                person TEXT NOT NULL, sha256 TEXT NOT NULL, filename TEXT NOT NULL,
                model TEXT NOT NULL, attribution TEXT NOT NULL, coverage TEXT NOT NULL,
                outputs TEXT NOT NULL, completed_at TEXT NOT NULL)''')
            db.execute('''CREATE INDEX IF NOT EXISTS source_runs ON runs (person, sha256)''')
            db.execute('''CREATE TABLE IF NOT EXISTS requests (
                person TEXT NOT NULL, sha256 TEXT NOT NULL, model TEXT NOT NULL,
                PRIMARY KEY (person, sha256))''')
        yield db
    finally:
        db.close()


def source_key(root, file):
    absolute = file.absolute()
    if absolute.resolve() != absolute or not absolute.is_file():
        raise ValueError('choose an existing source file without symlinks')
    media = root / 'private/media'
    try:
        relative = absolute.relative_to(media)
    except ValueError:
        raise ValueError('source must be in this checkout’s private media directory') from None
    parts = relative.parts
    queued = len(parts) == 3 and parts[0] == 'todo'
    if (not queued and len(parts) != 2) or absolute.suffix.lower() not in SOURCE_SUFFIXES:
        raise ValueError('expected a supported source in a person’s media or todo directory')
    person = parts[-2]
    check_id(person)
    digest = hashlib.sha256()
    with absolute.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return absolute, person, digest.hexdigest(), queued


def status(root, db, person=None, model=None, file=None):
    if person:
        check_id(person)
    media = root / 'private/media'
    if file:
        files = [file]
    else:
        files = sorted(path for path in [*media.glob('*/*'), *media.glob('todo/*/*')]
                       if path.suffix.lower() in SOURCE_SUFFIXES and path.is_file() and not path.is_symlink())
    rows = []
    for file in files:
        if person and file.parent.name != person:
            continue
        path, slug, digest, queued = source_key(root, file)
        history = [dict(run) for run in db.execute(
            'SELECT * FROM runs WHERE person=? AND sha256=? ORDER BY rowid', (slug, digest))]
        for run in history:
            run['outputs'] = json.loads(run['outputs'])
        request = db.execute('SELECT model FROM requests WHERE person=? AND sha256=?',
                             (slug, digest)).fetchone()
        row = dict(file=str(path.relative_to(root)), person=slug, sha256=digest,
                   state='todo' if queued else ('processed' if history else 'unrecorded'),
                   requested_model=request['model'] if request else (DEFAULT_MODEL if queued else None),
                   runs=history)
        if model is not None:
            row['processed_with_model'] = any(run['model'] == model for run in history)
        rows.append(row)
    return rows


def change(root, db, args):
    with db:
        db.execute('BEGIN IMMEDIATE')
        path, person, digest, queued = source_key(root, args.file)
        request = db.execute('SELECT model FROM requests WHERE person=? AND sha256=?',
                             (person, digest)).fetchone()
        model = args.model or (request['model'] if request else DEFAULT_MODEL)
        if not model.strip():
            raise ValueError('provide a model label')
        if args.action == 'requeue':
            db.execute('INSERT OR REPLACE INTO requests VALUES (?, ?, ?)', (person, digest, model))
            if not queued:
                path.rename(media_destination(root, person, path.name))
            return dict(person=person, sha256=digest, requested_model=model)

        if request and request['model'] != model:
            raise ValueError('the model differs from the queued request; requeue with the new model')
        coverage = args.coverage.strip()
        if not coverage:
            raise ValueError('record the source sections inspected')
        outputs = {}
        for file in args.output:
            output = file.absolute()
            if (not output.is_file() or output.resolve() != output or not output.is_relative_to(root)
                    or output.suffix != '.md' or output == path
                    or output.relative_to(root).parts[0] not in {'personas', 'voices', 'research', 'private'}):
                raise ValueError('record an existing Markdown dossier, voice file, or research receipt')
            outputs[str(output.relative_to(root))] = hashlib.sha256(output.read_bytes()).hexdigest()
        attribution = 'verified' if args.verified_model else 'assumed'
        recorded = datetime.now(timezone.utc).isoformat(timespec='seconds')
        details = json.dumps(outputs, sort_keys=True)
        latest = db.execute('''SELECT model, attribution, coverage, outputs, completed_at FROM runs
                              WHERE person=? AND sha256=? ORDER BY rowid DESC LIMIT 1''',
                            (person, digest)).fetchone()
        if request or not latest or tuple(latest)[:4] != (model, attribution, coverage, details):
            db.execute('INSERT INTO runs VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                       (person, digest, path.name, model, attribution, coverage, details, recorded))
        else:
            recorded = latest['completed_at']
        if queued:
            path.rename(media_destination(root, person, path.name, queued=False))
        db.execute('DELETE FROM requests WHERE person=? AND sha256=?', (person, digest))
    return dict(person=person, sha256=digest, model=model, attribution=attribution, completed_at=recorded)


def run(root, args):
    with ledger(root) as db:
        result = status(root, db, args.person, args.model, args.file) if args.action == 'status' else change(root, db, args)
    print(json.dumps(result, ensure_ascii=False, indent=2))
