# USRF
Unified Spacetime Research Framework: exterior geometry, interior volume and spacetime identifiability

**Stephen L. Nagy | Beta.1 research checkpoint (pre-release)**

USRF is the integration layer for [BHRuler](https://github.com/SNagy3/BHRuler), [Verum Interior Gauge](https://github.com/SNagy3/VIG-Framework), and [BHCodex](https://github.com/SNagy3/BHCodex). The engines remain separately maintained, versioned and citable; USRF does not duplicate their mathematical implementations.

| Engine | Role | Exact development source |
|---|---|---|
| BHRuler | Exterior dynamics and optics | [`8c008c6a8338`](https://github.com/SNagy3/BHRuler/commit/15a122718f2bbc53f8bf9a7865d411907dfd257f) |
| VIG-Framework | Interior geometry and conditional inverse | [`7ab830ae6e10`](https://github.com/SNagy3/VIG-Framework/commit/2f9a5535b396dd999e4300e4b396e5000da9eb2f) |
| BHCodex | Geometric identifiability and inference | [`9433033c8ab5`](https://github.com/SNagy3/BHCodex/commit/481cddb8cc6a99190630e015bf6b748c9549da41) |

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

Research atlas branch adds toy emission, nuisance marginalization, exact-version Linux constraints and exportable comparison records. For the verified environment use Python 3.12 on Linux and add `-c constraints-py312-linux.txt` to install commands. This is not a hash-locked distribution. See docs/BETA1_ATLAS_SCOPE.md.

## Scientific review checkpoint
See [the consolidated manuscript](paper/Spacetime_Identifiability_Theory.md) and [review protocol](docs/SCIENTIFIC_REVIEW.md). The scientific parent f7cbf4759f5db27ad0a5a13345944559c99aed1e passed 322 tests; the publishing workflow repeats validation at the release commit. The release is not peer reviewed.
