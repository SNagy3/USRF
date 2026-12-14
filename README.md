# USRF
Unified Spacetime Research Framework: exterior geometry, interior volume and spacetime identifiability

**Stephen L. Nagy | Beta.1 development foundation (not a published release)**

USRF is the integration layer for [BHRuler](https://github.com/SNagy3/BHRuler), [Verum Interior Gauge](https://github.com/SNagy3/VIG-Framework), and [BHCodex](https://github.com/SNagy3/BHCodex). The engines remain separately maintained, versioned and citable; USRF does not duplicate their mathematical implementations.

| Engine | Role | Exact development source |
|---|---|---|
| BHRuler | Exterior dynamics and optics | [`8c008c6a8338`](https://github.com/SNagy3/BHRuler/commit/8c008c6a83386e37cc43756c1ad220841fe71260) |
| VIG-Framework | Interior geometry and conditional inverse | [`7ab830ae6e10`](https://github.com/SNagy3/VIG-Framework/commit/7ab830ae6e1063135c2f0f67bd8c12f8c76a3d98) |
| BHCodex | Geometric identifiability and inference | [`9433033c8ab5`](https://github.com/SNagy3/BHCodex/commit/9433033c8ab58635dd6d908ffd4986b1c6eee2da) |

## Quick start
Python 3.10+ and Git required. Use an isolated virtual environment. The requirements file pins engine commits, not all transitive dependencies.
```sh
git clone https://github.com/SNagy3/USRF.git
cd USRF
python -m venv .venv
# Activate .venv (Windows PowerShell: .venv\Scripts\Activate.ps1)
python -m pip install -r requirements-engines.txt
python -m pip install -e ".[dev,ui]"
python -m pytest -q
python -m usrf.validate --output evidence
python -m streamlit run observatory/app.py
```
The Observatory includes exterior orbits, vacuum optics, interior descriptors, inverse bounds, synthetic identifiability, cross-engine evidence, catalog and review. All synthetic results are marked as such. No measured interior volume, radiation image prediction, global maximality or independent peer review is implied.

## Reproducibility
Engine pins: [engine-lock.json](engine-lock.json). CI installs exact checkouts, verifies their HEADs and import locations, runs the upstream test suites and USRF tests, and regenerates a joint consistency report with checksums. The environment record is captured at execution; this is not a fully locked transitive environment yet.

See [standards](standards/CONVENTIONS.md), [theorem registry](theorems/REGISTRY.md), [master scope](docs/MASTER_SCOPE.md), [review gates](docs/REVIEW.md) and [working manuscript](paper/Spacetime_Identifiability_Theory.md). Existing engine releases are unchanged.

MIT software license; upstream articles, datasets and citations retain their own terms. Cite the exact upstream commits and published source estimates used in any analysis.
