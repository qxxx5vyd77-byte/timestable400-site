#!/usr/bin/env python3
"""Byte-for-byte URL check for a static GitHub Pages tree.

Modes:
  manifest REPO OUT [REF] write sha256 manifest of every public file at a git
                         commit (default HEAD); use the commit before your change
  check MANIFEST BASEURL fetch every manifest path from BASEURL, compare sha256;
                         also fetch extensionless form of .html pages (GitHub Pages
                         serves /privacy as privacy.html) when --pages-mode given
  links REPO             check that every relative href/src in .html files resolves
"""
import hashlib, json, os, re, subprocess, sys, urllib.request, urllib.parse

def public(path):
    # Jekyll (GitHub Pages default) skips dot- and underscore-prefixed segments
    return not any(seg.startswith(('.', '_')) for seg in path.split('/'))

def manifest(repo, out, ref='HEAD'):
    files = subprocess.check_output(['git', '-C', repo, 'ls-tree', '-r', '--name-only', ref], text=True).split('\n')
    m = {}
    for f in filter(None, files):
        if not public(f):
            continue
        blob = subprocess.check_output(['git', '-C', repo, 'show', f'{ref}:{f}'])
        m[f] = {'sha256': hashlib.sha256(blob).hexdigest(), 'bytes': len(blob)}
    json.dump(m, open(out, 'w'), indent=1, sort_keys=True)
    print(f'{len(m)} public files in manifest')

def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.status, r.read()

def check(man, base, pages_mode):
    m = json.load(open(man))
    ok = bad = 0
    targets = [(p, p, v) for p, v in m.items()]
    targets.append(('', 'index.html', m['index.html']))  # site root
    if pages_mode:
        targets += [(p[:-5], p, m[p]) for p in m if p.endswith('.html') and p != 'index.html']
    for url_path, src, v in targets:
        url = base.rstrip('/') + '/' + urllib.parse.quote(url_path)
        try:
            st, body = fetch(url)
            same = hashlib.sha256(body).hexdigest() == v['sha256']
        except Exception as e:
            st, same = repr(e)[:60], False
        ok += same; bad += (not same)
        print(f"{'OK  ' if same else 'FAIL'} {st} /{url_path}  (expects {src})")
    print(f'\n{ok} OK, {bad} FAIL of {ok+bad} URLs')
    return bad == 0

def links(repo):
    bad = 0
    for root, _, fs in os.walk(repo):
        if '/.git' in root or '/.claude' in root:
            continue
        for f in fs:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f)
            for ref in re.findall(r'(?:href|src)="([^"]+)"', open(p, encoding='utf-8').read()):
                if re.match(r'^(mailto:|https?:|#|data:)', ref):
                    continue
                tgt = os.path.normpath(os.path.join(root, ref.split('#')[0].split('?')[0]))
                if os.path.isdir(tgt):
                    tgt = os.path.join(tgt, 'index.html')
                exists = os.path.exists(tgt)
                bad += not exists
                print(f"{'OK  ' if exists else 'FAIL'} {os.path.relpath(p, repo)} -> {ref}")
    print(f'{bad} broken internal links')
    return bad == 0

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'manifest':
        manifest(sys.argv[2], sys.argv[3], *sys.argv[4:5])
    elif mode == 'check':
        sys.exit(0 if check(sys.argv[2], sys.argv[3], '--pages-mode' in sys.argv) else 1)
    elif mode == 'links':
        sys.exit(0 if links(sys.argv[2]) else 1)
