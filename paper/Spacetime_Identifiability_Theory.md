# Spacetime Identifiability Theory
## Conditional geometric reconstruction, physical equivalence and observational sensitivity in spherical black hole metrics

Stephen L. Nagy | USRF Beta.1 research manuscript | 14 December 2026

**Status:** author-internal technical manuscript distributed for scientific review. No claim of peer review, scientific priority, observational discovery or universal black hole reconstruction.

## Abstract
We examine the information contained in circular geodesic frequency profiles and in a prescribed family of spherically symmetric interior spacelike graphs. Exterior profiles permit conditional inversion of two metric functions, whereas the complete calibrated interior turning-volume curve determines a weighted Abel density. The latter need not determine the metric. We give exact measure-preserving transformations in areal gauge and a finite-amplitude example in which an asymptotically Reissner–Nordström reference with a singular center satisfies effective-stress null energy conditions while admitting distinct metrics with equal selected interior data and identical exterior geometry. A reproducible outward-rounded certificate verifies the deformation interval. Synthetic exterior likelihoods additionally illustrate practical loss of sensitivity after marginalizing astrophysical nuisance parameters. These results concern defined geometric data maps, not measured black hole interior volumes. Numerical checks support the derivations but do not substitute for independent mathematical or observational validation.

## 1. Definitions and data maps
Use G=c=M=1; the asymptotic Killing time normalization is fixed. In a spherical areal coordinate r consider the ingoing metric
$$ds^2=-A(r)dv^2+2D(r)dv\,dr+r^2d\Omega^2,\qquad D>0.$$
Where A is nonzero, diagonalize by dv=dt+(D/A)dr to obtain B=D²/A. General radial gauges use a separate areal function R(r); formulas invoking the areal coordinate do not extend across an areal-coordinate turning point without modification. Kerr radii are Boyer–Lindquist, not areal. Define exterior data E as selected frequency profiles, and interior data I as calibrated functions of the graph momentum, not boundary observations. Equality of E and I is equivalence relative to this data map. Inequivalence refers to fixed normalized spherical structure; the invariant sphere area and normalized Killing norm cannot be changed by relabeling the radial coordinate.

## 2. Conditional exterior inverse
For static A,B>0, timelike circular equatorial geodesics have conserved energy E=A dt/dτ and angular momentum L=r² dφ/dτ. The radial first integral is B(dr/dτ)²=E²/A-1-L²/r². Its value and first radial derivative vanish at a circular orbit, giving
$$E^2=\frac{2A^2}{2A-rA'},\qquad L^2=\frac{r^3 A'}{2A-rA'}.$$
Require A'>0 and 2A-rA'>0. Converting angular motion to coordinate time gives Ωφ²=A'/(2r). Linearizing the radial first integral at fixed E,L yields the proper-time squared epicycle from minus half the second derivative of the right-hand side divided by B. Converting to coordinate time with A/E gives
$$\Omega_r^2=\frac{A''-2(A')^2/A+3A'/r}{2B}.$$
Thus on a calibrated stable circular domain [a,b] with known A(b), continuous exact profiles and nonzero Ωr² determine
$$ A(r)=A(b)-\int_r^b 2s\Omega_\phi^2(s)\,ds,\quad
B(r)=\frac{A''-2(A')^2/A+3A'/r}{2\Omega_r^2}.$$
The asymptotic variant requires A(∞)=1 and convergence. Differentiation of noisy profiles and division near marginal stability are ill-conditioned. The result does not reconstruct outside the data domain, infer the areal calibration from observations, or constitute a Kerr inverse.

## 3. Classical interior turning curves and Abel inversion
On a spacelike radial graph v(r), the induced radial squared length is S=-A(v')²+2Dv'>0, and the volume functional is 4π∫r²√S dr. Because v is cyclic, C=4πr²(D-Av')/√S is constant on stationary graphs. With c=C/(4π)>0, w=-Ar⁴, z=c², algebra on the selected branch yields
$$\frac{dv}{dr}=\frac{Dr^4}{\sqrt{z-w}(\sqrt{z-w}+\sqrt z)},\qquad \frac{dV}{dr}=\frac{4\pi Dr^4}{\sqrt{z-w}}.$$
Fix the outer horizon r+, and a strictly decreasing w(r) on (r*,r+) with w(r+)=0 and maximum w* at the inner endpoint. For 0<z<w*, choose the first accessible turning root w(r_turn)=z; integrate from that root to r+. This is a restricted classical graph, not a global maximal-slice theorem. The constant-radius critical benchmark is Ccrit=4π√w*, which equals 3√3π for Schwarzschild. For Schwarzschild w=2r³-r⁴, maximum at r=3/2, w*=27/16. Volume rate in SI is Cnorm·3√3π r_g³/t_g, with r_g=GM/c², t_g=GM/c³.

Let J(w)=D(r(w))r(w)⁴|dr/dw|, locally integrable on [0,w*). Then
$$y(z)=\frac{V(z)}{4\pi}=\int_0^z\frac{J(w)}{\sqrt{z-w}}dw.$$
For x<w*, Tonelli (positive density) and the beta integral ∫_w^x[(z-w)(x-z)]^-1/2 dz=π yield
$$I(x)=\int_0^xJ(w)dw=\frac1\pi\int_0^x\frac{y(z)}{\sqrt{x-z}}dz.$$
The cumulative I is unique and J=I' almost everywhere. The time curve is the integral of J divided by √(z-w)(√(z-w)+√z), so it adds no independent information given exact V as a function of calibrated C. In reciprocal areal gauge D=1 with known r+, r⁵=r+⁵-5I and A=-w/r⁴, provided r remains positive. Without reciprocal gauge the density alone does not fix r. If Dmin≤D≤Dmax independently, the radius satisfies r+⁵-5I/Dmin≤r⁵≤r+⁵-5I/Dmax.

For two continuous volume functions with ||δy||∞≤η, |δI(x)|≤2√x η/π. In reciprocal gauge and with the same horizon, if both radii exceed rmin>0, the mean-value theorem gives |δr|≤2√x η/(π rmin⁴). Recovering J requires differentiation: for an L-Lipschitz reference density, a forward difference of I over h inside [0,wmax] has error at most 4√wmax η/(πh)+Lh/2. These are conditional stability bounds, not unrestricted density stability or instrument errors.

## 4. Exact non-identifiability
Take an increasing φ(r) equal to identity near the endpoints of the sampled branch, and set
$$\widetilde w(r)=w(\phi(r)),\quad
\widetilde D(r)=D(\phi(r))\phi'(r)\frac{\phi(r)^4}{r^4},\quad
\widetilde A(r)=-\widetilde w(r)/r^4.$$
A change of integration variable proves equality of the complete selected V(C) and v(C) on the same physical C interval. Local endpoint data and exterior geometry are unchanged. The operation is not a coordinate pullback since r remains the invariant areal radius. Where w is strictly monotonic and φ differs, the normalized Killing norm differs at fixed sphere area. Hidden regions outside the sampled path add further ambiguity.

For a turning family with competing interior maxima, the first connected root is selected by z-w≥0 along the path from the horizon. Several traversed preimages of w contribute summed densities; path membership may change with z. In a toy geometry with two maxima and a shared density support included in both deeper segments but in neither outer segment, replacing (J1,J2) by (J1+εh,J2-εh) leaves their sum unchanged and therefore preserves both accessible families. This does not solve general multibranch inversion.

## 5. Physical constraints and an explicit NEC-equivalent family
In areal EF gauge ∂r is null and R_rr=2D'/(rD), from the warped-product Ricci formula. Under Einstein effective stress (8πT=G), NEC entails D'≥0. For a compact modification of a reciprocal reference matching D=1 at both endpoints this forces D=1. With known r+ and critical areal radius r*, equality of full J to a reciprocal reference also implies ∫D r⁴dr=∫r⁴dr; monotonicity with D(r+)=1 gives D≤1, hence D=1. This is conditional rigidity, not uniqueness of the hidden core. In a static Schwarzschild-matched gap A>0, D=1 likewise follows. Writing A=1-2m/r yields 8πρ=2m'/r², p_r=-ρ and 8πp_t=-m''/r. Tangential NEC implies (m'/r²)'≤0; vacuum matching gives m'=0 at both ends, forcing constant mass throughout.

A different conclusion holds for nonreciprocal references with strict NEC on the perturbation support. Let
$$A_0=1-2/r+0.36/r^2,\quad D_0=\exp[-0.001(1-s(r))],$$
where s=0 below 1.4, s=1 above 1.7, and s=10t³-15t⁴+6t⁵ for t=(r-1.4)/0.3 between. Both horizons (0.2 and 1.8) have regular EF coefficients, the exterior is exactly RN, and the center remains singular. The effective stress is not attributed to a particular matter action. On the entire r>0 domain away from horizons, radial NEC has the sign of (log D)' as seen directly from R_rr. In a trapped interval the orthonormal tangential null contraction times 8πD² is
$$T_{\rm num}=A''/2+(D^2-A)/r^2-(A'/2+A/r)(\log D)'.$$
For A>0 the corresponding expression has the additional term 2A(log D)'/r. These follow from the mixed Einstein tensor, with the timelike eigenvector exchanged between t and r in the trapped region. Near both horizons D is constant and NEC extends by continuity in the regular EF metric.

For the baseline, D²≥1-0.002; s'≤1.875/0.3; A'/2+A/r=(r-1)/r²≤1/4. In the transition (strictly trapped) the tangential numerator is at least
$$\frac{0.72}{1.7^4}-\frac{0.002}{1.4^2}-\frac{0.001(1.875)}{4(0.3)}>0.0836.$$
Below 1.4, D is constant and the numerator is at least (0.72-0.002·1.4²)/r⁴>0. Above 1.7 the metric is RN with nonnegative radial and positive tangential NEC. D is monotonic everywhere. On the compact support [1.45,1.65] both contractions are strict.

Define φ=r+ε·256u⁴(1-u)⁴ on that support, u=(r-1.45)/0.2, and identity outside. This piecewise polynomial is C³; the transformed metric is at least C². The support is entirely within the strictly monotonic outer turning interval (critical radius (3+√(9-8·0.36))/4, outer horizon 1.8). Apply the transformation of section 4. For ε in [-10^-7,10^-7], outward-rounded interval arithmetic at 40 decimal working digits encloses every radius cell and the entire parameter interval jointly. The certified strict floors are -A>.079, φ'>.99999, D>.997, (log D)'>.0011 and T_num>.086. The transition argument also lies strictly between .16 and .84. All comparisons are interval comparisons, not tests at points. See the certificate source and recorded output. Outside support, the analytic baseline inequalities are unchanged. Consequently the complete defined family preserves classical NEC, selected interior volume and time functions, and exterior geometry, while differing in Killing norm at fixed areal radius. The proof depends on the interval arithmetic implementation for the quantified interval; strict reference margins independently yield a sufficiently small open interval by continuity. No regular center, maximal extension, global hyperbolicity, stability, DEC, or specific matter action is established.

## 6. Observational sensitivity
The computational exterior signature vector uses two orbital frequencies, critical angular diameter and a static emitter redshift. These are synthetic signatures: emission-ring diameters are not equal by definition to geometric critical diameters. The prescribed static and radial infall grey-shell transfer models evaluate g³j times rest-frame path length weighted by foreground optical depth. For free-fall from rest at infinity, E_photon=1 and radial sign σ of the future photon,
$$\nu_e=[1+\sigma\sqrt{(1-A)(1-Ab^2/r^2)}]/A.$$
A static observer has ν_o=1/√A_o. Use g=ν_o/ν_e, dℓ=ν_e dλ. Independent radial quadrature controls the optically thin implementation. The velocity is geodesic but the radiation coefficients are prescribed, not a self-consistent accretion solution.

The log-signature model is affine in log mass and log distance. For y=b(q,R)+Hx+noise, with Gaussian nuisance x~N(μ,P) and measurement covariance C, integrating x yields y|q,R~N(b+Hμ,C+HPHᵀ). Numerical midpoint integration over bounded q and R gives approximate model evidence; priors and bounds are model-dependent assumptions. For a local linearized scalar deformation with independent Gaussian prior variance σ_q² and nuisance Jacobian J_n, marginal information is
$$\mathcal I_q=\frac12\log[1+\sigma_q^2 d_q^T(C+J_nP_nJ_n^T)^{-1}d_q].$$
The formula is exact for that Gaussian surrogate, not global nonlinear information. Dymnikova illustrates precision limitations: writing q=u², x=r³/(2q), its log-frequency difference from Schwarzschild is ½log(1-(1+3x)e^-x). Use log1p rather than subtracting rounded frequencies. At q=.4661,r=8 the difference is about -2.43×10^-236. This is not exact equality and is not a universal statement about all radii or signatures.

## 7. Computational evidence and reproducibility
The scientific parent USRF f7cbf4759f5db27ad0a5a13345944559c99aed1e passed 322 tests (BHRuler 50, VIG 96, BHCodex 144, USRF 32). Exact engine parents: BHRuler 7476ba13847b4835f6a93440d9d94c9fa4e79f41; VIG 83722eab6aec853b4a60f9f10478dd3b2d24c9ca; BHCodex 3955b1f4eaac12cb6ddbdf9af0843384d5f173b5. The release workflow retests pinned release commits. Cross-engine comparison uses six shared static families and declared areal-radius conversions. Numerical agreement is not experimental truth, and some methods share derivations.

| Benchmark | Recorded parent result |
|---|---:|
| Static consistency cases | 56 |
| Maximum absolute normalized ISCO difference | 1.21014e-13 |
| Maximum normalized critical volume difference | 1.97065e-15 |
| Relative unit-conversion difference | 4.44089e-16 |
| Ray classification failures / cases | 0 / 12 |
| Independent BHRuler infall transfer maximum relative discrepancy (20 cases) | 1.93432e-5 |
| Global-reference curve comparison maximum scaled discrepancy (42 cases) | 4.00416e-12 |
| NEC radial interval cells | 512 |
| Local observable-design rows | 810 |
| Same-prior randomized PIT in central 90% interval | 273 / 300 |

Per-family PIT counts: Bardeen 57/60, Dymnikova 54/60, Hayward 54/60, RN 52/60 and Simpson–Visser 56/60. This tests self-consistency under a finite generating grid, not empirical coverage. Best median pair information in nats: RN .035176, Bardeen .020160, Hayward .001436, Simpson–Visser .000026, Dymnikova unresolved median. No universal ranking or observational discrimination follows. The archived parent evidence manifest has 23 verified files; raw calibration counts were independently recomputed. See the workflow logs and release evidence for fresh outputs. All data origins are declared.

## 8. Relation to prior work and limitations
Abel inversion, geodesic reconstruction, relativistic transfer and Gaussian information formulas are established mathematics. Ryan (1995) studies multipolar information in gravitational-wave inspirals. Hashimoto and Watanabe (2021) and Xu and Wu (2023) already study holographic interior reconstruction using complexity; our data map is classical C-parametrized, horizon-terminated turning data, not boundary holographic complexity. Visser (1992) analyzes nonvacuum spherical black holes and horizon structure. Kocherlakota and Rezzolla (2022) explicitly analyze degeneracies between geometry and emission in spherical black hole imaging; the synthetic emission calculation here is a control, not a novelty claim in that domain. The specific effective-NEC equivalence family and its quantitative certificate are candidates for external mathematical scrutiny, not established priority. A comprehensive literature review, independent replication, astrophysical likelihood with radiative/instrument calibration, regular-center completion, rotating and dynamical inverse, and quantum volume correspondence remain open.

## 9. Conclusion
The selected geometric inverse problem distinguishes uniqueness within restricted metric classes from exact equivalence in broader classes and from practical indistinguishability under finite sensitivity. A quantified NEC-compatible example shows that the specified classical energy condition alone does not remove all exact ambiguity. Conversely, boundary constraints can force rigidity in reciprocal or vacuum-matched classes. The framework is a reproducible collection of conditional statements, numerical benchmarks and falsifiable assumptions, not a replacement for general relativity or a demonstrated observational theory.

## References
1. F. D. Ryan, Phys. Rev. D 52, 5707 (1995), https://doi.org/10.1103/PhysRevD.52.5707.
2. M. Visser, Phys. Rev. D 46, 2445 (1992), https://doi.org/10.1103/PhysRevD.46.2445.
3. K. Hashimoto and R. Watanabe, JHEP 09, 165 (2021), https://doi.org/10.1007/JHEP09(2021)165.
4. Xu and Wu, JHEP 07, 083 (2023), https://doi.org/10.1007/JHEP07(2023)083.
5. P. Kocherlakota and L. Rezzolla, MNRAS 513, 1229–1243 (2022), https://doi.org/10.1093/mnras/stac891.
6. Z. Younsi et al., relativistic radiative transfer, https://arxiv.org/abs/1207.4234.
7. EHT Collaboration, M87* (2019), https://doi.org/10.3847/2041-8213/ab0ec7; Sgr A* (2022), https://doi.org/10.3847/2041-8213/ac6736.
8. Project proof and benchmark sources: BHRuler, VIG-Framework and BHCodex, exact commits in engine-lock.json. Scientific parent evidence: https://github.com/SNagy3/USRF/actions/runs/49338203692 and https://github.com/SNagy3/BHCodex/actions/runs/49338020966.

## Review statement
This version is released solely as a reproducible research pre-release for critical review. No reviewer has approved the manuscript; no DOI or existing published record is changed.
