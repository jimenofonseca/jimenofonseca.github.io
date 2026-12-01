#!/usr/bin/env python3
"""
Build /CVR/ — a password-protected CV.

    python3 build-cv.py

The repo is public, so the PDF never goes into git as a file: it is
base64-embedded in a page that StatiCrypt encrypts, and the decrypted page
turns it back into a PDF in the browser. Inputs are gitignored:

    private-src/cv.pdf            the CV
    private-src/.cv-password      the password, one line
"""

import base64, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
PDF  = os.path.join(ROOT, 'private-src', 'cv.pdf')
PASS = os.path.join(ROOT, 'private-src', '.cv-password')
OUT  = os.path.join(ROOT, 'CVR', 'index.html')
SALT = '3c1f0d5a9b7e4c26a8d2f61e0b9c7a45'  # not secret; fixed so "Remember me" survives rebuilds

PAGE = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta name="robots" content="noindex, nofollow" />
<title>Jimeno Fonseca — Lebenslauf</title>
<style>
  html, body { margin: 0; height: 100%; background: #0c0c0c; color: #f5f5f4;
               font: 14px/1.4 system-ui, -apple-system, sans-serif; }
  header { display: flex; justify-content: space-between; align-items: center;
           height: 44px; padding: 0 16px; box-sizing: border-box; }
  a { color: #6aa5f0; }
  iframe { display: block; width: 100%; height: calc(100% - 44px); border: 0; background: #fff; }
</style>
</head>
<body>
<header><span>Jimeno Fonseca — Lebenslauf</span><a id="dl" download="Jimeno-Fonseca-Lebenslauf.pdf">PDF herunterladen</a></header>
<iframe id="pdf" title="Jimeno Fonseca — Lebenslauf"></iframe>
<script>
  var bytes = Uint8Array.from(atob("__PDF__"), function (c) { return c.charCodeAt(0); });
  var url = URL.createObjectURL(new Blob([bytes], { type: 'application/pdf' }));
  document.getElementById('pdf').src = url;
  document.getElementById('dl').href = url;
</script>
</body>
</html>
"""


def main():
    for f in (PDF, PASS):
        if not os.path.exists(f):
            sys.exit(f'missing {os.path.relpath(f, ROOT)}')
    with open(PDF, 'rb') as f:
        data = f.read()
    if not data.startswith(b'%PDF'):
        sys.exit(f'{os.path.relpath(PDF, ROOT)} is not a PDF')
    with open(PASS, encoding='utf-8') as f:
        password = f.read().strip()

    html = PAGE.replace('__PDF__', base64.b64encode(data).decode('ascii'))
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, 'index.html')
        with open(src, 'w', encoding='utf-8') as f:
            f.write(html)
        subprocess.run(
            ['npx', '-y', 'staticrypt@3.5.4', src, '-d', os.path.join(tmp, 'out'),
             '--config', 'false', '--salt', SALT, '--short', '--remember', '30',
             '--template-title', 'Jimeno Fonseca — Lebenslauf',
             '--template-instructions', 'Bitte geben Sie das erhaltene Passwort ein.',
             '--template-button', 'Öffnen', '--template-placeholder', 'Passwort',
             '--template-remember', 'Angemeldet bleiben',
             '--template-error', 'Falsches Passwort',
             '--template-color-primary', '#0b4fa8', '--template-color-secondary', '#0c0c0c'],
            env={**os.environ, 'STATICRYPT_PASSWORD': password},
            check=True, capture_output=True, text=True)
        with open(os.path.join(tmp, 'out', 'index.html'), encoding='utf-8') as f:
            out = f.read()

    # The prompt page is what crawlers see; keep it out of search.
    out = out.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow" />', 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(out)
    print(f'wrote {os.path.relpath(OUT, ROOT)} ({len(out) // 1024} KB) from a {len(data) // 1024} KB PDF')


if __name__ == '__main__':
    main()
