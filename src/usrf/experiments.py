"""Experiment records and thin orchestration, not duplicated field equations."""
import hashlib,json,math
from pathlib import Path
import numpy as np
import pandas as pd
from .geometry import evaluate
from .provenance import load_lock
def comparison_table(models):
    rows=[]
    for m,u in models:
        a=evaluate(m,u)
        rows.append(dict(model=m,u=u,origin=a["origin"],
            K_norm=a["exterior"]["K_norm"],C_norm=a["interior"]["C_norm"],
            max_consistency_error=max(v for k,v in a["consistency"].items() if k.startswith("delta_"))))
    return pd.DataFrame(rows)
def record(parameters,lock_path="engine-lock.json"):
    lock=load_lock(lock_path)
    payload=dict(parameters=parameters,engines=lock["engines"],origin="computed_or_synthetic",schema=1)
    encoded=json.dumps(payload,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    payload["experiment_id"]=hashlib.sha256(encoded).hexdigest()
    return payload
def embedding(rmax=15.,n=81):
    """Schwarzschild equatorial constant-time exterior spatial embedding only."""
    if rmax<=2 or n<3:raise ValueError("domain")
    r=np.linspace(2.,rmax,n);t=np.linspace(0,2*math.pi,n)
    R,T=np.meshgrid(r,t)
    return R*np.cos(T),R*np.sin(T),2*np.sqrt(2*(R-2))
