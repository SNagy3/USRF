import argparse,json,subprocess,hashlib
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .experiments import comparison_table,record,embedding
from .provenance import load_lock,verify
def run(out,engine_root=None):
    from bhruler3.geometry import CAPS
    from bhruler3.transfer import transfer
    from vig.global_nec import baseline_bounds,audit
    from bhcodex.nuisance import marginal
    from bhcodex.observable_inference import log_signature
    from bhcodex.precision_exterior import dymnikova
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    verify(load_lock(),engine_root)
    models=[(m,.5*c) for m,c in CAPS.items()]
    c=comparison_table(models);c.to_csv(out/"comparison.csv",index=False)
    rows=[]
    for m,u in models:
        for b in [3.,4.,6.,8.]:
            x=transfer(m,u,b);rows.append(dict(model=m,u=u,b=b,intensity=x["intensity"],origin="toy_static_shell"))
    d=pd.DataFrame(rows);d.to_csv(out/"emission.csv",index=False)
    fig,ax=plt.subplots()
    for m,g in d.groupby("model"):ax.plot(g.b,g.intensity,marker="o",label=m)
    ax.set(xlabel="Impact parameter / M",ylabel="Arbitrary intensity",title="Toy static shell, not a telescope image");ax.legend(fontsize=7);fig.tight_layout();fig.savefig(out/"emission.png",dpi=160);plt.close(fig)
    y=log_signature("hayward",[np.log(10),.25],8,1000);p=marginal("hayward",y,np.eye(4)*.01**2,n=31,rn=21)
    pd.DataFrame(dict(q=p["theta"][:,0],R=p["theta"][:,1],weight=p["weights"])).to_csv(out/"posterior.csv",index=False)
    fig,ax=plt.subplots();ax.scatter(p["theta"][:,0],p["theta"][:,1],c=p["weights"],s=15);ax.set(xlabel="q",ylabel="R / M",title="Synthetic nuisance-marginal posterior");fig.tight_layout();fig.savefig(out/"posterior.png",dpi=160);plt.close(fig)
    x,y,z=embedding();fig=plt.figure();ax=fig.add_subplot(projection="3d");ax.plot_surface(x,y,z,cmap="viridis");ax.set_title("Schwarzschild spatial exterior embedding");fig.savefig(out/"embedding.png",dpi=160);plt.close(fig)
    report=dict(source_commit=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),models=len(c),emission_cases=len(d),posterior_points=len(p["weights"]),posterior_weight_sum=float(p["weights"].sum()),baseline_nec=baseline_bounds(),sampled_nec=audit(1e-7),dymnikova=dymnikova(),scope="synthetic or computed; no interior observation or real likelihood")
    (out/"report.json").write_text(json.dumps(report,indent=2));(out/"experiment.json").write_text(json.dumps(record(dict(models=models,opacity=.02,noise_covariance="identity times .01 squared",q=.25)),indent=2))
    print(json.dumps(report))
    if max(c.max_consistency_error)>1e-6 or abs(report["posterior_weight_sum"]-1)>1e-12 or min(report["baseline_nec"].values())<=0:raise SystemExit("atlas gate")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--output",required=True);p.add_argument("--engine-root");a=p.parse_args();run(a.output,a.engine_root)
