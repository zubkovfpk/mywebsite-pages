#!/usr/bin/env python3
"""Rule (owner, 02.12.2026): page and block headings and the text under them use the full width of their block –
no max-width narrower than the block. Covered: .hero-title, .hero-sub, .page-hero p, .section-title, .section-lead,
.cta-band p/h2. Fails if a CSS rule targeting them sets max-width other than none/100%."""
import re, sys
from pathlib import Path
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
bad = []
for css in root.rglob('*.css'):
    if '.git' in css.parts: continue
    text = re.sub(r'/\*.*?\*/', '', css.read_text('utf-8', errors='ignore'), flags=re.S)
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', text):
        sel, body = m.group(1), m.group(2)
        if not re.search(r'\.hero-(?:sub|title)\b|\.page-hero\s+p\b|\.section-(?:title|lead)\b|\.cta-band\s+(?:p|h2)\b|\.case-point\s+p\b', sel): continue
        for v in re.findall(r'max-width\s*:\s*([^;]+)', body):
            if v.strip() not in ('none', '100%'):
                bad.append(f'{css.relative_to(root)}: {sel.strip()[:80]} -> max-width: {v.strip()}')
for b in bad: print(b)
print(f'{len(bad)} heading/lead width violation(s)' if bad else 'Heading and lead width OK.')
sys.exit(1 if bad else 0)
