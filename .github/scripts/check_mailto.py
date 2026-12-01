#!/usr/bin/env python3
"""Rule (owner, 02.12.2026): email addresses on the site are plain text – no mailto: links or mailto form actions
(free-form letters bypass the forms, spam filtering and future intake agents). brandbook/brand/logo-preview are excluded."""
import sys
from pathlib import Path
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
bad = [str(p.relative_to(root)) for p in root.rglob('*.html')
       if '.git' not in p.parts and 'brand' not in p.parts and p.name not in ('brandbook.html', 'logo-preview.html')
       and 'mailto:' in p.read_text('utf-8', errors='ignore')]
for b in bad: print('mailto:', b)
print(f'{len(bad)} page(s) with mailto' if bad else 'No mailto links.')
sys.exit(1 if bad else 0)
