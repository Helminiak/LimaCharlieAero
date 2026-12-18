#!/usr/bin/env python3
"""Build a self-contained offline review draft from dist/.

No network calls are made by this builder. It rewrites root-relative links to
relative file paths, disables external anchors and form actions, adds an
offline banner, and injects a capture-phase submit interceptor so no form can
reach a live provider. Output defaults outside the repository.
"""
from __future__ import annotations
import argparse, base64, json, re, shutil, sys, zipfile
from pathlib import Path
from lxml import html as LH

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = Path('/home/joe/.local/state/lca-epr-01/p4/offline-draft')
BANNER = 'Offline review draft — external links and live forms are disabled; no data leaves this browser.'
INTERCEPT = """<script>
(function(){
  document.addEventListener('submit', function(e){
    var f = e.target;
    if (!f || f.tagName !== 'FORM' || !f.hasAttribute('data-offline-url')) return;
    e.preventDefault(); e.stopImmediatePropagation();
    var s = document.querySelector('#form-status');
    if (s) { s.hidden = false; s.textContent = 'Offline review draft — no message was sent. Live forms are disabled.'; s.scrollIntoView({block:'nearest'}); }
    else { var n = document.createElement('p'); n.className = 'offline-form-status'; n.setAttribute('role','status'); n.textContent = 'Offline review draft — form submission disabled; no data sent.'; f.appendChild(n); }
  }, true);
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a');
    if (a && a.hasAttribute('data-offline-url')) { e.preventDefault(); }
  }, true);
})();
</script>"""
STYLE = """<style>
.offline-draft-banner{position:relative;z-index:9999;padding:9px 16px;background:#0e2a47;color:#fff;font:600 13px/1.4 system-ui,sans-serif;text-align:center;border-bottom:2px solid #f2b134}
.offline-disabled-link{cursor:not-allowed;text-decoration:underline dotted;opacity:.85}
.offline-disabled-link::after{content:' [external link disabled offline]';font-size:.78em;font-weight:500}
.offline-form-status{margin-top:12px;padding:10px 12px;border-left:4px solid #f2b134;background:#0e2a47;color:#fff}
</style>"""


def is_external(url: str) -> bool:
    return url.lower().startswith(('http://', 'https://', 'mailto:', 'tel:', 'sms:'))


def localize(url: str) -> str:
    if not url or not url.startswith('/'):
        return url
    rest = url[1:]
    if rest == '':
        return 'index.html'
    path, sep, tail = rest.partition('#')
    path2, qsep, query = path.partition('?')
    if path2.endswith('/') or path2 == '':
        path2 = path2 + 'index.html'
    elif '.' not in Path(path2).name:
        path2 = path2 + '.html'
    out = path2 + (qsep + query if qsep else '') + (sep + tail if sep else '')
    return out


def localize_srcset(value: str) -> str:
    out = []
    for part in value.split(','):
        bits = part.strip().split()
        if not bits:
            continue
        bits[0] = localize(bits[0])
        out.append(' '.join(bits))
    return ', '.join(out)


def build(src: Path, out: Path, zip_path: Path | None) -> dict:
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    shutil.copytree(src, out, dirs_exist_ok=True)
    fonts = {}
    for f in (out / 'assets/fonts').glob('*.woff2'):
        fonts[f.name] = 'data:font/woff2;base64,' + base64.b64encode(f.read_bytes()).decode('ascii')
    def embed_fonts(text: str) -> str:
        def repl(m):
            url = m.group(1)
            base = url.rsplit('/', 1)[-1]
            return 'url("' + fonts[base] + '")' if base in fonts else m.group(0)
        return re.sub(r'url\(["\']?([^)"\']+\.woff2)["\']?\)', repl, text)
    for cssf in (out / 'assets').glob('*.css'):
        cssf.write_text(embed_fonts(cssf.read_text(encoding='utf-8', errors='ignore')), encoding='utf-8')
    stats = {'html_files': 0, 'external_links_disabled': 0, 'localized_links': 0,
             'forms_disabled': 0, 'srcsets_localized': 0, 'warnings': []}
    for p in sorted(out.rglob('*.html')):
        doc = LH.parse(str(p))
        root = doc.getroot()
        # Disable external/interactive hrefs before localizing.
        for a in list(root.xpath('//a[@href]')):
            href = a.get('href') or ''
            if is_external(href):
                a.attrib.pop('href', None)
                a.attrib.pop('target', None)
                a.attrib.pop('rel', None)
                a.set('data-offline-url', href)
                a.set('title', 'External link disabled in offline draft: ' + href)
                a.set('aria-disabled', 'true')
                cls = (a.get('class') or '').split()
                if 'offline-disabled-link' not in cls:
                    cls.append('offline-disabled-link')
                a.set('class', ' '.join(cls).strip())
                stats['external_links_disabled'] += 1
        for link in list(root.xpath('//link[@href]')):
            href = link.get('href') or ''
            if is_external(href):
                link.getparent().remove(link)
                stats['external_links_disabled'] += 1
        for form in root.xpath('//form[@action]'):
            action = form.get('action') or ''
            if is_external(action) or action:
                form.attrib.pop('action', None)
                form.attrib.pop('method', None)
                form.set('data-offline-url', action)
                stats['forms_disabled'] += 1
        for el in root.iter():
            for attr in ('href', 'src', 'poster', 'action'):
                if attr not in el.attrib:
                    continue
                val = el.attrib[attr]
                if is_external(val) and attr in ('src', 'poster'):
                    el.attrib.pop(attr, None)
                    el.set('data-offline-url', val)
                    stats['warnings'].append(f'{p.name}: disabled external {attr} {val}')
                    continue
                if val.startswith('/'):
                    el.set(attr, localize(val)); stats['localized_links'] += 1
            for attr in ('srcset', 'imagesrcset'):
                if attr in el.attrib:
                    el.set(attr, localize_srcset(el.attrib[attr])); stats['srcsets_localized'] += 1
            style = el.get('style')
            if style and 'url(/' in style:
                def fix(m):
                    return m.group(1) + localize(m.group(2)) + m.group(3)
                el.set('style', re.sub(r'(url\([\"\']?)(/[^)\"\']+)([\"\']?\))', fix, style))
        for pl in list(root.xpath('//link[@rel="preload"][@as="font"]')):
            pl.getparent().remove(pl)
        for st in root.xpath('//style'):
            if st.text:
                st.text = embed_fonts(st.text)
        head = root.find('head')
        if head is None:
            head = LH.Element('head'); root.insert(0, head)
        head.append(LH.fromstring(STYLE))
        body = root.find('body')
        if body is None:
            body = LH.Element('body'); root.append(body)
        banner = LH.fromstring(f'<div class="offline-draft-banner" role="status">{BANNER}</div>')
        body.insert(0, banner)
        body.append(LH.fromstring(INTERCEPT))
        html_out = LH.tostring(root, encoding='unicode', method='html', doctype='<!doctype html>')
        p.write_text(html_out, encoding='utf-8')
        stats['html_files'] += 1
    # Safety scan: no navigable external URLs or live form actions remain.
    leftovers = []
    pat = re.compile(r'(?:href|src|action)\s*=\s*["\'](?:https?:|mailto:|tel:|sms:)', re.I)
    for p in sorted(out.rglob('*.html')):
        text = p.read_text(encoding='utf-8', errors='ignore')
        for m in pat.finditer(text):
            leftovers.append(f'{p.name}: {m.group(0)}')
    if leftovers:
        stats['warnings'].extend('LEFTOVER ' + x for x in leftovers[:20])
        raise SystemExit(f'Offline package still has external navigable attributes: {leftovers[:5]}')
    # Also scan for remote CSS/JS resources (should be none).
    for p in sorted(out.rglob('*.css')):
        text = p.read_text(encoding='utf-8', errors='ignore')
        if re.search(r'url\(\s*["\']?https?://', text):
            stats['warnings'].append(f'remote CSS URL in {p.name}')
    if zip_path:
        zip_path.parent.mkdir(parents=True, exist_ok=True)
        if zip_path.exists():
            zip_path.unlink()
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
            for f in sorted(out.rglob('*')):
                if f.is_file():
                    z.write(f, f.relative_to(out))
    return stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(ROOT / 'dist'))
    ap.add_argument('--out', default=str(DEFAULT_OUT))
    ap.add_argument('--zip', default=str(DEFAULT_OUT) + '.zip')
    args = ap.parse_args()
    stats = build(Path(args.src), Path(args.out), Path(args.zip) if args.zip else None)
    stats['output'] = str(Path(args.out))
    stats['zip'] = args.zip
    print(json.dumps(stats, indent=2))


if __name__ == '__main__':
    main()
