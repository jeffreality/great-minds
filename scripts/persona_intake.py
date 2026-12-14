"""Start a private persona research record and acquire local research media."""

import io
import json
import re
import unicodedata
import zipfile
from http.client import HTTPException
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPCookieProcessor, HTTPRedirectHandler, Request, build_opener, urlopen


MAX_BOOK_SIZE = 128 * 1024 * 1024
BOOK_SUFFIXES = {'.pdf', '.epub', '.mobi', '.azw3', '.djvu'}
SOURCE_SUFFIXES = BOOK_SUFFIXES | {'.md', '.txt', '.vtt', '.srt', '.mp3', '.m4a', '.wav', '.mp4'}
PERSON_ID = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')


def slug_for(name):
    ascii_name = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode()
    return '-'.join(re.findall(r'[a-z0-9]+', ascii_name.lower()))


def private_directory(root, *parts):
    directory = root.joinpath('private', *parts)
    if directory.resolve() != directory:
        raise ValueError('redirected private workspace')
    current = root
    for part in ('private', *parts):
        current = current / part
        current.mkdir(mode=0o700, exist_ok=True)
    return directory


def check_id(slug):
    if not PERSON_ID.fullmatch(slug):
        raise ValueError('provide a lowercase ASCII slug with --slug')


def open_library(query):
    fields = 'key,title,author_name,first_publish_year'
    url = 'https://openlibrary.org/search.json?' + urlencode(
        {'q': query, 'fields': fields, 'limit': 8})
    with urlopen(Request(url, headers={'User-Agent': 'Great Minds persona research'}), timeout=8) as response:
        return json.loads(response.read(512 * 1024))['docs']


def search_links(name, context):
    subject = f'"{name}"'
    if context:
        subject += ' ' + context
    return [
        ('Interviews and transcripts', 'https://www.google.com/search?' +
         urlencode({'q': subject + ' interview transcript'})),
        ('Authored material and primary sources', 'https://www.google.com/search?' +
         urlencode({'q': subject + ' books essays lectures official'})),
    ]


def intake(root, name, slug, context, existing, offline):
    check_id(slug)
    directory = private_directory(root, 'research', slug)
    record = directory / 'INTAKE.md'
    if record.is_symlink():
        raise ValueError('redirected intake record')
    if record.exists():
        return record, False
    links = search_links(name, context)
    rows = [
        f'# Research intake for {name}', '',
        f'**Identity context** — {context or "Confirm using primary sources."}',
        f'**Dossier** — `personas/{slug}.md` ({ "existing" if existing else "proposed"})',
        f'**Voice** — `voices/{slug}.md` if a substantial attributed corpus supports repeatable patterns',
        f'**Source files** — `private/media/todo/{slug}/` before processing, then `private/media/{slug}/`', '',
        '## Search leads', '',
        *[f'- [{label}]({url})' for label, url in links],
        '', '## Book leads from Open Library', '',
    ]
    if offline:
        rows.append('Online bibliography lookup skipped.')
    else:
        try:
            candidates = open_library(f'"{name}"')
        except (OSError, ValueError, KeyError, HTTPException):
            rows.append('Open Library lookup unavailable. Use the search leads above.')
        else:
            for candidate in candidates:
                key = candidate.get('key', '')
                title = candidate.get('title')
                if not title or not re.fullmatch(r'(?:/works/)?OL\d+W', key):
                    continue
                authors = ', '.join(candidate.get('author_name') or []) or 'author unresolved'
                work = key if key.startswith('/') else '/works/' + key
                rows.append(f'- {title} — {authors}, '
                            f'{candidate.get("first_publish_year", "year unresolved")} · '
                            f'https://openlibrary.org{work}')
            if not rows[-1].startswith('- '):
                rows.append('The search returned no usable book leads.')
    rows += [
        '', 'Treat search results as leads until identity, edition, and relevance are verified.',
        '', '## Research ledger', '',
        'Record inspected ranges, authorship, access, and unresolved gaps here.',
        '', 'Continue with RUN-ADD-PERSONA.md and the persona research protocol.', '',
    ]
    try:
        with record.open('x', encoding='utf-8') as stream:
            stream.write('\n'.join(rows))
    except FileExistsError:
        return record, False
    return record, True


def https_url(url):
    parts = urlsplit(url)
    if parts.scheme != 'https' or not parts.hostname or parts.username or parts.password:
        raise ValueError('use an HTTPS URL without embedded credentials')
    return parts


class BookRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        https_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def check_book(data, suffix):
    if suffix == '.pdf':
        return b'%PDF-' in data[:1024]
    if suffix in {'.mobi', '.azw3'}:
        return data[60:68] == b'BOOKMOBI'
    if suffix == '.djvu':
        return data.startswith(b'AT&TFORM')
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as book:
            with book.open('mimetype') as marker:
                return marker.read(32).strip() == b'application/epub+zip'
    except (KeyError, OSError, RuntimeError, zipfile.BadZipFile):
        return False


def read_media(file=None, url=None):
    if file:
        with Path(file).open('rb') as stream:
            data = stream.read(MAX_BOOK_SIZE + 1)
    else:
        https_url(url)
        try:
            request = Request(url, headers={'User-Agent': 'Great Minds persona research'})
            with build_opener(BookRedirect(), HTTPCookieProcessor()).open(request, timeout=30) as response:
                data = response.read(MAX_BOOK_SIZE + 1)
        except (OSError, HTTPException):
            raise ValueError('book download failed. Use an accessible direct link or import the file.') from None
    if len(data) > MAX_BOOK_SIZE:
        raise ValueError('book exceeds the 128 MiB import limit')
    return data


def media_destination(root, slug, filename, *, queued=True):
    check_id(slug)
    if slug == 'todo':
        raise ValueError('todo is reserved for the media queue')
    suffix = Path(filename).suffix.lower()
    if (not filename or filename.startswith('.') or '/' in filename or '\\' in filename or
            any(ord(char) < 32 for char in filename) or suffix not in SOURCE_SUFFIXES):
        raise ValueError('provide a valid research source filename')
    parts = ('media', 'todo', slug) if queued else ('media', slug)
    destination = private_directory(root, *parts) / filename
    if destination.exists() or destination.is_symlink():
        raise ValueError('book already exists: ' + destination.name)
    return destination


def save_media(root, slug, file=None, url=None, filename=None):
    filename = filename or (Path(file).name if file else '')
    if Path(filename).suffix.lower() not in BOOK_SUFFIXES:
        raise ValueError('provide a book filename ending in PDF, EPUB, MOBI, AZW3, or DJVU')
    destination = media_destination(root, slug, filename)
    data = read_media(file, url)
    if not check_book(data, destination.suffix.lower()):
        raise ValueError('the source does not match the book format. Use the actual file, not a catalog page.')
    with destination.open('xb') as stream:
        stream.write(data)
    return destination
