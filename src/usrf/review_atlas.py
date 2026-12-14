"""Thin integration of the NEC certificate, Doppler transfer and design tests."""
import argparse,json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .provenance import verify,load_lock
def run(out,engine_root=None):
    from vig.nec_certificate import certify
    from bhruler3.infall import transfer_infall,thin_reference
    from bhruler3.transfer import transfer
    from bhcodex.robust_information import design
    verify(load_lock(),engine_root)
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    c=certify();(out/"nec_certificate.json").write_text(json.dumps(c,indent=2))
    rows=[]
    for m,u in [("schwarzschild",0),("hayward",.5),("simpson_visser",1.)]:
        for b in [3.,4.,6.,8.]:
            i=transfer_infall(m,u,b,opacity=0)["intensity"];r=thin_reference(m,u,b)
            rows.append(dict(model=m,b=b,infall=i,static=transfer(m,u,b,opacity=0)["intensity"],relative_error=abs(i/r-1)))
    d=pd.DataFrame(rows);d.to_csv(out/"transfer.csv",index=False)
    fig,ax=plt.subplots()
    for m,g in d.groupby("model"):
        ax.plot(g.b,g.infall,label=m+" infall",marker="o");ax.plot(g.b,g.static,label=m+" static",linestyle="--")
    ax.set(xlabel="Impact parameter / M",ylabel="Arbitrary intensity",title="Prescribed grey-shell emission");ax.legend(fontsize=7);fig.tight_layout();fig.savefig(out/"transfer.png",dpi=160);plt.close(fig)
    C=.01**2*.35**abs(np.arange(4)[:,None]-np.arange(4))
    a=pd.DataFrame([r for m in ["hayward","bardeen","dymnikova","simpson_visser","reissner_nordstrom"] for r in design(m,C)])
    s=a.groupby(["model","subset"]).information_nats.agg(["min","median","max"]).reset_index();s.to_csv(out/"design_summary.csv",index=False)
    fig,ax=plt.subplots(figsize=(10,5))
    for m,g in s.groupby("model"):ax.plot(g.subset,g["median"],marker="o",label=m)
    ax.tick_params(axis="x",rotation=55);ax.set_ylabel("Local deformation information (nats)");ax.legend(fontsize=8);fig.tight_layout();fig.savefig(out/"design.png",dpi=160);plt.close(fig)
    report=dict(transfer_cases=len(d),max_transfer_error=float(d.relative_error.max()),design_rows=len(a),certificate_cells=c["cells"],scope="computed geometry and synthetic likelihood, not astronomical calibration")
    (out/"report.json").write_text(json.dumps(report,indent=2));print(json.dumps(report))
    if report["max_transfer_error"]>.002:raise SystemExit("review atlas gate")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--output",required=True);p.add_argument("--engine-root");a=p.parse_args();run(a.output,a.engine_root)
