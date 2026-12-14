"""Verify exact source checkouts or PEP 610 VCS install metadata."""
import importlib
import importlib.metadata as md
import json
import subprocess
from pathlib import Path
def load_lock(path="engine-lock.json"):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    if data["schema"]!=1:raise ValueError("unsupported lock schema")
    return data
def verify(lock,root=None):
    rows=[]
    for p in lock["engines"]:
        dist=md.distribution(p["package"])
        module=importlib.import_module(p["module"])
        if root is not None:
            checkout=(Path(root)/p["name"]).resolve()
            actual=subprocess.check_output(["git","-C",str(checkout),"rev-parse","HEAD"],text=True).strip()
            if not Path(module.__file__).resolve().is_relative_to(checkout):
                raise RuntimeError(f"import not from pinned checkout: {p['name']}")
            if subprocess.check_output(["git","-C",str(checkout),"status","--porcelain","--untracked-files=no"],text=True).strip():
                raise RuntimeError(f"modified tracked source: {p['name']}")
        else:
            raw=dist.read_text("direct_url.json")
            info=json.loads(raw) if raw else {}
            actual=info.get("vcs_info",{}).get("commit_id")
        if actual!=p["sha"]:raise RuntimeError(f"unverified engine source: {p['name']} ({actual})")
        rows.append(dict(engine=p["name"],commit=actual,package_version=dist.version))
    return rows
