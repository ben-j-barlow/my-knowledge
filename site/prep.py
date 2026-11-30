#!/usr/bin/env python3
"""Prepare wiki/ for the Quartz build.

Usage: prep.py <wiki_dir> <content_dir>

- skips log.md and any page with `publish: false` in frontmatter
- wiki/overview.md becomes the home page (index.md); wiki/index.md becomes catalog.md
- links into raw/ and outputs/ (not published) become plain text
"""
import re, shutil, sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
if dst.exists():
    shutil.rmtree(dst)
dst.mkdir(parents=True)

DEAD = re.compile(r"\[([^\]]*)\]\((?:\.\./|\./)*(?:raw|outputs|Clippings)/[^)]*\)")
PRIVATE = re.compile(r"\A---\n.*?^publish:\s*false\s*$.*?^---", re.S | re.M)

def rename(rel: Path) -> Path:
    if rel == Path("index.md"):
        return Path("catalog.md")
    if rel == Path("overview.md"):
        return Path("index.md")
    return rel

def fix_links(text: str) -> str:
    text = DEAD.sub(r"\1", text)
    # root index/overview were renamed above
    text = re.sub(r"\]\(((?:\.\./)*)index\.md", r"](\1catalog.md", text)
    text = re.sub(r"\]\(((?:\.\./)*)overview\.md", r"](\1index.md", text)
    return text

kept = skipped = 0
for f in sorted(src.rglob("*.md")):
    rel = f.relative_to(src)
    text = f.read_text()
    if rel.name == "log.md" or PRIVATE.match(text):
        skipped += 1
        continue
    out = dst / rename(rel)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(fix_links(text))
    kept += 1
print(f"prep: kept {kept}, skipped {skipped}")
