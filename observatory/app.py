"""USRF scientific workspace. Uses pinned upstream engines directly."""
import math
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from bhruler3.geometry import CAPS,landmarks,kerr_isco,kerr_orbit
from bhruler3.optics import ray,critical_impact,kerr_shadow,shadow_mask
from vig.asymptotic import descriptor
from vig.physical_inverse import radius_bounds,local_audit
from bhcodex.observable_inference import selection,posterior,log_signature
from bhcodex.unified import comparison
from usrf.geometry import synthetic_signature
from usrf.provenance import load_lock
ROOT=Path(__file__).resolve().parents[1]
st.set_page_config(page_title="USRF Beta.1",layout="wide")
st.title("Unified Spacetime Observatory")
st.caption("Beta.1 development | Computed geometry and synthetic inference, not astronomical measurements.")
panel=st.sidebar.radio("Laboratory",["Exterior","Optics","Interior","Inverse","Identifiability","Evidence","Catalog","Review","Comparison","Emission","3D geometry","Nuisance inference","NEC certificate","Infall transfer","Observable design"])
model=st.sidebar.selectbox("Metric",list(CAPS))
u=0. if CAPS[model]==0 else st.sidebar.slider("Deformation fraction",0.,.95,.5)*CAPS[model]
if panel=="Exterior":
    st.json(landmarks(model,u))
    a=st.slider("Kerr signed spin",-.99,.99,0.)
    r=kerr_isco(a)
    st.metric("Kerr ISCO / M",r)
    df=pd.DataFrame([dict(r=x,**kerr_orbit(x,a)) for x in np.linspace(r,20,100)])
    st.line_chart(pd.DataFrame(dict(r=df.r,azimuthal=df.omega,radial=np.sqrt(df.radial2.clip(lower=0)),vertical=np.sqrt(df.vertical2))).set_index("r"))
elif panel=="Optics":
    b=critical_impact(model,u);st.metric("Critical impact / M",b)
    if st.button("Trace rays"):
        rows=[];fig,ax=plt.subplots()
        for ratio in [.98,1.02]:
            v=ray(model,u,ratio*b)
            rows.append(dict(ratio=ratio,status=v["status"],residual=v["residual"]))
            ax.plot(v["r"]*np.cos(v["phi"]),v["r"]*np.sin(v["phi"]),label=f"{ratio}: {v['status']}")
        ax.set_aspect("equal");ax.legend();ax.set(xlabel="x/M",ylabel="y/M",title="Equatorial null trajectories")
        st.pyplot(fig);plt.close(fig);st.dataframe(rows)
    _,mask=shadow_mask(model,u);st.image(mask,caption="Geometric capture mask, not emission")
    a=st.slider("Kerr curve spin",-.99,.99,.9)
    inc=st.slider("Inclination (degrees)",5.,90.,60.)
    x,y=kerr_shadow(a,math.radians(inc));fig,ax=plt.subplots()
    ax.plot(x,y);ax.set_aspect("equal");ax.set(xlabel="alpha/M",ylabel="beta/M",title="Analytic Kerr critical curve at infinity")
    st.pyplot(fig);plt.close(fig)
elif panel=="Interior":
    st.json(descriptor(model,u))
    st.caption("Outer turning prescription; not a globally maximal slice or measurable interior volume.")
elif panel=="Inverse":
    I=st.slider("Cumulative weighted measure",0.,1.,.5);d=st.slider("Assumed lower D bound",.2,1.,.8)
    lo,hi=radius_bounds(I,2.,d)
    st.json({"lower_radius":float(lo),"upper_radius":float(hi)})
    if st.button("Evaluate local NEC example"):st.json(local_audit(1e-6))
    st.caption("Local sampled strict NEC only; no global physical completion.")
elif panel=="Identifiability":
    m=st.number_input("Assumed mass (solar masses)",min_value=1.,value=10.)
    d=st.number_input("Assumed distance (pc)",min_value=1.,value=1000.)
    st.json(synthetic_signature(model,u,m,d))
    if model!="schwarzschild" and st.button("Compute information"):
        st.dataframe(selection(model,[math.log(m),u*u],np.eye(4)*.01**2))
        st.caption("Information benchmark uses the upstream fixed radius and distance convention; synthetic covariance.")
    if model!="schwarzschild" and st.button("Compute benchmark posterior"):
        y=log_signature(model,[math.log(10),u*u])
        th,wt,ev=posterior(model,y,np.eye(4)*.01**2,21)
        st.dataframe(pd.DataFrame(dict(mass_msun=np.exp(th[:,0]),q=th[:,1],weight=wt)).sort_values("weight",ascending=False))
        st.caption("Synthetic 10-solar-mass benchmark, fixed distance, uniform discrete priors; not a measured posterior.")
elif panel=="Evidence":
    st.json(comparison(model,u));st.dataframe(load_lock(ROOT/"engine-lock.json")["engines"])
elif panel=="Catalog":
    st.caption("Versioned published estimates, not consensus or model-independent measurements.")
    st.dataframe(pd.read_csv(ROOT/"catalog/mass_estimates.csv"))
    st.dataframe(pd.read_csv(ROOT/"catalog/constraints.csv"))
    st.dataframe(pd.read_csv(ROOT/"catalog/emission.csv"))
elif panel=="Comparison":
    from usrf.experiments import comparison_table,record
    selected=st.multiselect("Metrics",list(CAPS),default=list(CAPS))
    fraction=st.slider("Deformation fraction for comparison",0.,.95,.5)
    if st.button("Compare selected metrics") and selected:
        rows=[(m,fraction*CAPS[m]) for m in selected]
        df=comparison_table(rows);st.dataframe(df)
        st.download_button("Export comparison CSV",df.to_csv(index=False),"comparison.csv")
        import json
        st.download_button("Export experiment manifest",json.dumps(record({"models":rows},ROOT/"engine-lock.json"),indent=2),"experiment.json")
elif panel=="Emission":
    from bhruler3.transfer import image
    st.caption("Static supported grey shell. Arbitrary units; not an accretion or EHT image.")
    opacity=st.slider("Grey opacity",0.,.2,.02)
    if st.button("Generate toy image"):
        x,raw,out=image(model,u,n=31,opacity=opacity)
        fig,ax=plt.subplots();ax.imshow(out,origin="lower",extent=[x[0],x[-1],x[0],x[-1]],cmap="magma");ax.set(xlabel="Impact x / M",ylabel="Impact y / M");st.pyplot(fig);plt.close(fig)
        st.download_button("Export image grid CSV",pd.DataFrame(out).to_csv(index=False),"toy_image.csv")
elif panel=="3D geometry":
    from usrf.experiments import embedding
    st.caption("Schwarzschild constant-time equatorial spatial exterior embedding only; not a physical view of a black hole.")
    x,y,z=embedding();fig=plt.figure();ax=fig.add_subplot(projection="3d");ax.plot_surface(x,y,z,cmap="viridis");st.pyplot(fig);plt.close(fig)
elif panel=="Nuisance inference":
    from bhcodex.nuisance import marginal
    st.caption("Synthetic benchmark: Gaussian log mass/distance priors and uniform radius/deformation grid.")
    if st.button("Compute marginalized posterior"):
        y=log_signature(model,[math.log(10),u*u],8,1000)
        p=marginal(model,y,np.eye(4)*.01**2,n=21,rn=15)
        df=pd.DataFrame(dict(q=p["theta"][:,0],R=p["theta"][:,1],weight=p["weights"]))
        st.dataframe(df);st.download_button("Export posterior CSV",df.to_csv(index=False),"posterior.csv")
elif panel=="NEC certificate":
    from vig.nec_certificate import certify
    st.caption("Outward-rounded bounds for the explicit singular charged reference; not a regular-center or matter-action result.")
    if st.button("Verify closed parameter interval"):st.json(certify())
elif panel=="Infall transfer":
    from bhruler3.infall import transfer_infall,thin_reference
    from bhruler3.transfer import transfer
    st.caption("Prescribed grey-shell emissivity; radial free-fall test emitters, not a self-consistent gas.")
    if st.button("Compare static and free-fall"):
        d=pd.DataFrame([dict(b=b,infall=transfer_infall(model,u,b,opacity=0)["intensity"],static=transfer(model,u,b,opacity=0)["intensity"]) for b in [3.,4.,6.,8.]])
        st.line_chart(d.set_index("b"));st.dataframe(d)
        st.download_button("Export transfer CSV",d.to_csv(index=False),"transfer.csv")
elif panel=="Observable design":
    from bhcodex.robust_information import design
    st.caption("Local Gaussian deformation information, synthetic covariance and varied nuisance priors.")
    if model!="schwarzschild" and st.button("Evaluate observable pairs"):
        a=pd.DataFrame(design(model,.01**2*.35**abs(np.arange(4)[:,None]-np.arange(4))))
        s=a.groupby("subset").information_nats.agg(["min","median","max"]).reset_index()
        st.dataframe(s);st.download_button("Export design CSV",s.to_csv(index=False),"design.csv")
elif panel=="Review":
    st.markdown((ROOT/"docs/REVIEW.md").read_text(encoding="utf-8"))
