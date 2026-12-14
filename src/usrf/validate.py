"""Reproducible integration benchmark; agreement does not validate nature."""
import argparse,json,hashlib,subprocess,sys
from pathlib import Path
import numpy as np
import pandas as pd
from .provenance import load_lock,verify
from .geometry import evaluate
def run(out,lock_path="engine-lock.json",root=None):
    from bhruler3.geometry import CAPS
    from bhruler3.optics import critical_impact,ray
    from bhcodex.unified import unit_comparison
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    pins=verify(load_lock(lock_path),root)
    rows=[];rays=[]
    for model,cap in CAPS.items():
        for u in ([0.] if cap==0 else np.linspace(0,.99*cap,11)):
            p=float(u);x=evaluate(model,p);rows.append(x["consistency"])
        p=.5*cap;b=critical_impact(model,p)
        for ratio,expected in [(.98,"captured"),(1.02,"escaped")]:
            a=ray(model,p,b*ratio)
            rays.append(dict(model=model,u=p,ratio=ratio,status=a["status"],expected=expected,residual=a["residual"]))
    df=pd.DataFrame(rows);df.to_csv(out/"static_consistency.csv",index=False)
    rf=pd.DataFrame(rays);rf.to_csv(out/"ray_checks.csv",index=False)
    units=pd.DataFrame([unit_comparison(m) for m in [5.,10.,1e6,6.5e9,1e11]])
    units.to_csv(out/"units.csv",index=False)
    report=dict(source_commit=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
       engines=pins,static_cases=len(df),maxima={c:float(df[c].max()) for c in df if c.startswith("delta_")},
       ray_cases=len(rf),ray_failures=int((rf.status!=rf.expected).sum()),max_ray_residual=float(rf.residual.max()),
       unit_cases=len(units),max_unit_error=float(units.error.max()),scope="pinned computed geometry; no observation or independent review")
    (out/"report.json").write_text(json.dumps(report,indent=2)+"\n")
    (out/"environment.txt").write_text(subprocess.check_output([sys.executable,"-m","pip","freeze"],text=True))
    print(json.dumps(report,indent=2))
    if max(report["maxima"].values())>1e-6 or report["ray_failures"] or report["max_ray_residual"]>1e-7 or report["max_unit_error"]>1e-12:
        raise SystemExit("USRF integration gate failed")
def main():
    p=argparse.ArgumentParser();p.add_argument("--output",required=True);p.add_argument("--lock",default="engine-lock.json");p.add_argument("--engine-root");a=p.parse_args();run(a.output,a.lock,a.engine_root)
if __name__=="__main__":main()
