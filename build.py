#!/usr/bin/env python3
"""Generate the single-file handbook and optional upload zip deterministically."""
import argparse
from pathlib import Path
import zipfile
import json
ROOT=Path(__file__).resolve().parent
SKILL=ROOT/"skill"/"jyotishcore"
REF=SKILL/"references"
def handbook():
    parts=["# JyotishCore Universal — portable AI handbook\n\n"
           "Version 1.0.0. This text contains the workflow and educational references; it is not an executable engine. "
           "If code execution and precise calculation tools are unavailable, request verified chart values. Do not fabricate positions, "
           "sources or future certainty. Do not access external services with personal details without explicit consent. "
           "The system is not scientifically established to predict events.\n\n"]
    skill=(SKILL/"SKILL.md").read_text()
    parts.append("## Consultation workflow\n"+skill.split("---",2)[2].strip()+"\n")
    paths=sorted((REF/"knowledge").rglob("*.md"))+[REF/"methodology"/p for p in ["workflow.md","ethics.md","calculation-contract.md"]]+[REF/"engine.md",REF/"SOURCES.md"]
    for p in paths:
        parts.append("\n---\n\n## Reference: "+p.relative_to(REF).as_posix()+"\n\n"+p.read_text().strip()+"\n")
    parts.append("\n## System coverage\n\n```json\n"+(REF/"methodology"/"systems.json").read_text().strip()+"\n```\n")
    books=json.loads((REF/"catalog-books.json").read_text())
    articles=json.loads((REF/"catalog-articles.json").read_text())
    parts.append("\n## Bibliographic source index (metadata only)\n")
    parts.extend(f"- {x['id']}: {x['title']}\n" for x in books)
    parts.append("\n### Article reference IDs and URLs (not article text)\n")
    parts.extend(f"- {x['id']}: {x['index_title']} — {x.get('canonical_url','')}\n" for x in articles)
    return "\n".join(parts)
def buildzip(dest):
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(dest,"w",zipfile.ZIP_DEFLATED) as z:
        for p in sorted(SKILL.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts and p.suffix not in (".pyc",".pyo"):
                info=zipfile.ZipInfo(str(Path("jyotishcore")/p.relative_to(SKILL)),(2026,1,1,0,0,0))
                info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o644<<16
                z.writestr(info,p.read_bytes())
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--check",action="store_true");p.add_argument("--output",type=Path,default=ROOT/"dist")
    a=p.parse_args();f=ROOT/"AI-HANDBOOK.md";h=handbook()
    if a.check:
        if not f.is_file() or f.read_text()!=h:raise SystemExit("handbook out of date; run build.py")
        print("Handbook reproducible");return
    f.write_text(h);buildzip(a.output/"jyotishcore-skill.zip")
    print("Generated AI-HANDBOOK.md and jyotishcore-skill.zip")
if __name__=="__main__":main()
