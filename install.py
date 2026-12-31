#!/usr/bin/env python3
"""Copy the repository's self-contained offline skill to an agent's discovery directory."""
import argparse
import shutil
import sys
from pathlib import Path

PATHS={"codex":".agents/skills","claude":".claude/skills","gemini":".gemini/skills"}
def install(target,base,dry_run=False):
    source=Path(__file__).resolve().parent/"skill"/"jyotishcore"
    if not (source/"SKILL.md").is_file():raise ValueError("skill directory missing")
    if any(p.is_symlink() for p in source.rglob("*")):raise ValueError("source contains symlinks")
    names=["codex","claude"] if target=="all" else [target] # Gemini also discovers .agents/skills
    destinations=[]
    for n in names:
        dest=base/PATHS[n]/"jyotishcore"
        if not dest.resolve().is_relative_to(base.resolve()):raise ValueError("destination escapes chosen base")
        if dest.exists() or dest.is_symlink():raise FileExistsError(f"{dest}: already exists; installer never replaces existing skills")
        destinations.append(dest)
    for dest in destinations:
        print(("Would install: " if dry_run else "Installing: ")+str(dest))
        if not dry_run:
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copytree(source,dest,ignore=shutil.ignore_patterns("__pycache__","*.pyc","*.pyo"))
    return destinations
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--target",choices=[*PATHS,"all"],required=True)
    p.add_argument("--scope",choices=["project","user"],default="project")
    p.add_argument("--project",type=Path,default=Path.cwd())
    p.add_argument("--dry-run",action="store_true")
    a=p.parse_args()
    try:
        base=(Path.home() if a.scope=="user" else a.project).resolve()
        if not base.is_dir():raise ValueError("base directory does not exist")
        install(a.target,base,a.dry_run)
    except (OSError,ValueError) as e:
        print(e,file=sys.stderr);return 2
    print("Review SKILL.md, open the appropriate agent, and invoke JyotishCore. No package, key or network setup required.")
    return 0
if __name__=="__main__":raise SystemExit(main())
