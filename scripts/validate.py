#!/usr/bin/env python3
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
READMES = ('README.md', 'README.zh-CN.md', 'README.zh-TW.md', 'README.ja.md', 'README.ko.md', 'README.es.md', 'README.pt.md', 'README.fr.md', 'README.de.md')
CATEGORIES = {'narration', 'ads', 'podcast', 'character', 'dialect-multilingual', 'customer-service', 'education', 'social-video', 'emotion-control'}
KINDS = {'published', 'Freebeat original recipe'}
SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*$')
ANCHOR = re.compile(r'^<a id="([^\"]+)"></a>$', re.MULTILINE)
FREEBEAT_LINK = re.compile(r'\*\*\[[^\]\n]+\]\[freebeat\]\*\* <!-- freebeat -->')
FREEBEAT_DESTINATION = re.compile(r'^\[freebeat\]: [^\n]+$', re.MULTILINE)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def is_https_url(value):
    if not isinstance(value, str) or re.search(r'[\s<>()]', value):
        return False
    try:
        url = urlsplit(value)
        return url.scheme == 'https' and bool(url.hostname) and url.username is None
    except ValueError:
        return False


def load_styles():
    styles = {}
    for line in (DATA / 'mai-voice-styles.tsv').read_text(encoding='utf-8').splitlines():
        parts = line.split('\t')
        require(len(parts) == 2 and parts[0] and parts[1], 'data/mai-voice-styles.tsv: malformed row')
        require(parts[0] not in styles, f'data/mai-voice-styles.tsv: duplicate voice {parts[0]}')
        styles[parts[0]] = set(parts[1].split(', '))
    require(len(styles) == 97, f'data/mai-voice-styles.tsv: expected 97 voices, found {len(styles)}')
    return styles


def validate_recipe(recipe, index, styles):
    require(isinstance(recipe, dict), f'recipe {index}: expected a JSON object')
    slug = recipe.get('slug')
    require(isinstance(slug, str) and SLUG.fullmatch(slug), f'recipe {index}: invalid slug {slug!r}')
    fields = ('title', 'category', 'text', 'variant', 'voice', 'style', 'output_format', 'language', 'why_it_works', 'kind', 'author', 'source_url', 'source_name', 'source_author')
    for field in fields:
        value = recipe.get(field)
        require(isinstance(value, str) and value.strip(), f'{slug}: missing or invalid {field}')
    require(recipe['category'] in CATEGORIES, f'{slug}: unknown category')
    require(recipe['variant'] in {'mai-voice-2.1', 'flash'}, f'{slug}: unknown variant')
    require(recipe['voice'] in styles, f'{slug}: unknown voice {recipe["voice"]!r}')
    require(recipe['style'] in styles[recipe['voice']], f'{slug}: style {recipe["style"]!r} is not supported by {recipe["voice"]}')
    require(recipe['output_format'] in {'mp3', 'wav', 'ogg_opus'}, f'{slug}: invalid output_format')
    require(1 <= len(recipe['text']) <= 5000, f'{slug}: text must be 1–5,000 characters')
    require(recipe['kind'] in KINDS, f'{slug}: unknown provenance kind')
    require(recipe['author'] == ('Freebeat' if recipe['kind'] == 'Freebeat original recipe' else recipe['source_author']), f'{slug}: incorrect author attribution')
    require(is_https_url(recipe['source_url']), f'{slug}: source_url must be a public HTTPS URL')


def validate_catalog(recipes, styles):
    require(isinstance(recipes, list) and recipes, 'data/prompts.json: expected a non-empty recipe list')
    seen = set()
    for index, recipe in enumerate(recipes, 1):
        validate_recipe(recipe, index, styles)
        slug = recipe['slug']
        require(slug not in seen, f'duplicate slug: {slug}')
        seen.add(slug)
        path = DATA / 'prompts' / f'{slug}.txt'
        require(path.exists() and path.read_text(encoding='utf-8') == recipe['text'] + '\n', f'{path.relative_to(ROOT)}: spoken text differs from data/prompts.json')
    files = {p.stem for p in (DATA / 'prompts').glob('*.txt')}
    require(files == seen, 'data/prompts: recipe files differ from data/prompts.json')


def check_freebeat_destination(name, markdown, freebeat_url, refresh):
    updated, count = FREEBEAT_DESTINATION.subn(lambda _: f'[freebeat]: {freebeat_url}', markdown)
    require(count == 1, f'{name}: expected one Freebeat link destination')
    require(refresh or updated == markdown, f'{name}: Freebeat link differs from data/config.json')
    return updated


def validate_readme(name, markdown, recipes, styles):
    anchors = list(ANCHOR.finditer(markdown))
    hero_end = anchors[0].start() if anchors else len(markdown)
    require(len(FREEBEAT_LINK.findall(markdown[:hero_end])) == 1, f'{name}: the hero needs one Freebeat link')
    blocks = {}
    for anchor, following in zip(anchors, anchors[1:] + [None]):
        aid = anchor[1]
        if aid.startswith('recipe-'):
            require(aid not in blocks, f'{name}: duplicate recipe anchor {aid}')
            end = following.start() if following else len(markdown)
            blocks[aid] = markdown[anchor.end():end]
    require(list(blocks) == [f"recipe-{r['slug']}" for r in recipes], f'{name}: recipe list or order differs from data/prompts.json')
    require(len(FREEBEAT_LINK.findall(markdown)) == len(recipes) + 1, f'{name}: expected one Freebeat link per recipe and one hero link')
    for recipe in recipes:
        block = blocks[f"recipe-{recipe['slug']}"]
        required = [f"### {recipe['title']}", recipe['source_author'], recipe['author'], f"](data/prompts/{recipe['slug']}.txt)", f"[{recipe['source_name']}]({recipe['source_url']})", f"`{recipe['variant']}`", f"`{recipe['voice']}`", f"`{recipe['style']}`", f"`{recipe['language']}`", f"\n```text\n{recipe['text']}\n```\n", recipe['why_it_works']]
        require(all(value in block for value in required), f'{name}: incomplete recipe {recipe["slug"]}')
        require(len(FREEBEAT_LINK.findall(block)) == 1, f'{name}: expected one Freebeat link for {recipe["slug"]}')
    require('## Voice and style reference' in markdown or '## 声音与风格参考表' in markdown or '## 聲音與風格參考表' in markdown or '## 音声とスタイルのリファレンス' in markdown or '## 음성 및 스타일 참고표' in markdown or '## Referencia de voces y estilos' in markdown or '## Referência de vozes e estilos' in markdown or '## Référence des voix et styles' in markdown or '## Referenz für Stimmen und Stile' in markdown, f'{name}: missing voice/style reference section')
    for voice, values in styles.items():
        require(f'`{voice}`' in markdown, f'{name}: missing voice {voice} from reference table')
        for value in values:
            require(value in markdown, f'{name}: missing style {value} from voice table')


def check_sources(recipes):
    statuses = {}
    for url in sorted({r['source_url'] for r in recipes}):
        response = subprocess.run(['curl', '--http1.1', '--location', '--max-redirs', '5', '--max-time', '25', '--silent', '--show-error', '--output', '/dev/null', '--write-out', '%{http_code}', '--', url], capture_output=True, text=True)
        status = response.stdout.strip()
        require(response.returncode == 0 and re.fullmatch(r'[23][0-9]{2}', status), f'source check failed: {url} ({status or "no HTTP status"})')
        statuses[url] = int(status)
        print(f'HTTP {status} {url}')
    cache = DATA / 'source-verification.json'
    contents = json.dumps(statuses, indent=2) + '\n'
    if cache.exists() and cache.read_text(encoding='utf-8') == contents:
        print(f'Verified {len(statuses)} source URLs. Cache unchanged.')
    else:
        cache.write_text(contents, encoding='utf-8')
        print(f'Verified {len(statuses)} source URLs. Updated data/source-verification.json.')


def main():
    parser = argparse.ArgumentParser(description='Validate the MAI Voice 2.1 recipe gallery.')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check-sources', action='store_true')
    mode.add_argument('--refresh-freebeat-links', action='store_true')
    args = parser.parse_args()
    try:
        recipes = json.loads((DATA / 'prompts.json').read_text(encoding='utf-8'))
        config = json.loads((DATA / 'config.json').read_text(encoding='utf-8'))
        freebeat_url = config['freebeat_url']
        require(is_https_url(freebeat_url), 'data/config.json: invalid freebeat_url')
        styles = load_styles()
        validate_catalog(recipes, styles)
        updates = {}
        for name in (*READMES, 'SKILL.md'):
            path = ROOT / name
            markdown = path.read_text(encoding='utf-8')
            updated = check_freebeat_destination(name, markdown, freebeat_url, args.refresh_freebeat_links)
            if name in READMES:
                validate_readme(name, updated, recipes, styles)
            if updated != markdown:
                updates[path] = updated
        for path, markdown in updates.items():
            path.write_text(markdown, encoding='utf-8')
        if args.refresh_freebeat_links:
            print(f'Refreshed Freebeat links in {len(updates)} Markdown files.')
        variants = Counter(r['variant'] for r in recipes)
        print(f"Validated {len(recipes)} recipes ({variants['mai-voice-2.1']} MAI-Voice-2.1, {variants['flash']} Flash), {len(READMES)} README files, {len(styles)} voices, and {len(recipes)} spoken-text files.")
        if args.check_sources:
            check_sources(recipes)
    except (KeyError, TypeError, ValueError, OSError) as error:
        print(f'Validation failed: {error}', file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
