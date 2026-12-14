"""Thin adapter; no independent metric solver is implemented here."""
import math
def evaluate(model,u):
    from bhruler3.geometry import CAPS,landmarks
    from vig.asymptotic import descriptor
    from bhcodex.unified import comparison
    if model not in CAPS or not math.isfinite(u) or u<0 or (u!=0 and u>=CAPS[model]):
        raise ValueError("outside shared subextremal spherical domain")
    return {"model":model,"u_over_M":u,"origin":"computed_geometry",
            "exterior":landmarks(model,u),"interior":descriptor(model,u),
            "consistency":comparison(model,u)}
def synthetic_signature(model,u,mass_msun=10.,distance_pc=1000.,radius_over_M=8.):
    from bhcodex.observable_inference import record
    if not math.isfinite(mass_msun) or mass_msun<=0:raise ValueError("mass")
    return record(model,math.log(mass_msun),u*u,R=radius_over_M,distance_pc=distance_pc)
