# Continuous full-response endpoint certificate

## Scope

This is the method and exact dependency boundary, not an assertion that pending computations have finished. It applies to the active zonal beta box of GEOMETRY.md. The two fields always solve separate COMPLETE exterior problems for the same original unit plane. No trace on the opposite wall is used.

## Fixed-domain direct theorem used

Let D be a bounded smooth obstacle with connected exterior and let k>0. Given smooth whole Dirichlet data g, there is exactly one outgoing solution e of (Delta+k²)e=0 on the entire exterior with trace g. It is smooth up to the boundary and has a far-field expansion with every fixed angular derivative. At our normalized k=1, the outgoing multipliers h_l'(R)/h_l(R) on a surrounding sphere have strictly positive imaginary part, hence the homogeneous exterior problem is injective; a compact perturbation of the coercive zero-frequency form gives surjectivity. The full derivation, spherical nonvanishing argument, regularity and outgoing expansion have been read in phase074/SUBMITTED_PROOF_REQ2.md Appendix F (lines253–294). This precise fixed-domain theorem supplies no uniform inverse for arbitrary moving shapes.

## Uniform explicit stability on this box

In coordinates centered at its OWN center, r∈[29/5,39/5] and |grad_S r|<=8. Therefore |x|<8, x·nu>29/10, and boundary area A<512pi. Applying the exact multiplier

Q=2Re[(x·grad(conj e)+conj e+i|x|conj e)grad e]-x(|grad e|²-|e|²)

gives div Q=|e_r-ie|²+|grad_tan^r e|²>=0. The outer outgoing flux tends to0. On the inner wall, expanding Q·nu and using Cauchy–Schwarz yields

||partial_nu e||₂ <= C1 ||grad_Gamma g||₂+C0||g||₂,
C1=2R/a0+sqrt(R/a0)<8, C0=2(1+R)/a0<7.

The FULL signed Green formula is e=integral(g partial_nu Phi-Phi partial_nu e), Phi=e^(i|x-y|)/(4pi|x-y|). Both terms contribute to the far-field bound. For the FF1 convention e~e^(ir)FF1/r,

||FF1_e||₂<=sqrt(A/(4pi))[8||grad_Gamma g||₂+8||g||₂].

If b>=sup_Gamma|g| and b1>=sup_mu|d_mu(g composed with wall)|, then ||g||₂<=sqrt(A)b and ||grad_Gamma g||₂<=sqrt(A)b1/(29/5). Thus

||FF1_e||₂<512[(40/29)b1+8b],
||f_e||₂<2048pi[(40/29)b1+8b] <(45056/7)[(40/29)b1+8b].

The same signed representation gives a pointwise error bound smaller than this L² majorant because its pointwise factor is1/sqrt(4pi) times the displayed L² bound. In particular forward-point errors are not inferred from arbitrary L²-smallness.

This is a continuous PDE inverse estimate; no finite QR conditioning or sampling density is used. Its complete elementary proof is in Appendix F0 of the same source (lines181–252), reread for this task.

## Whole wall and outgoing trial

At each frozen endpoint the local total trial is V=e^(ir mu)+sum_(n=0)^72 c_n h_n(r)/h_n(6)P_n(mu), times the incident center phase e^(±2i). Every c_n is its written decimal rational. All singularities are at its OWN center inside the obstacle. Therefore U−V is outgoing on the whole actual exterior with whole trace −V, and the preceding estimate applies directly. The omitted physical response is bounded by this defect; no asserted tail of an unknown fitted density is needed.

`whole_trace_certificate.py CASE` encloses V composed with the entire meridian, including both poles, by order20 Taylor jets at512 exact rational cell midpoints, with exact dyadic outward arithmetic. For the complex tube distance1/64 around[-1,1], the box implies |r|>28/5, |exp(ir)|,|exp(ir mu)|<2 and |P_n|<=(5/4)^n. Consequently the finite Hankel inverse-power formula gives

K=2+2sum_n |c_n|_1 min(6,6^(n+1)/(2n−1)!!) (5/4)^n sum_(m=0)^n (n+m)!/[2^m m!(n−m)!(28/5)^(m+1)].

With delta=1/512 and t0=delta/(1/64)=1/8, the omitted Taylor tails are K t0^21/(1−t0) for value and64K t0^20(21−20t0)/(1−t0)² for the mu derivative. Exact interval endpoints include these tails and all rounding. This argument covers the continuous wall, rather than using holdout values as a certificate.

## Entire angular norm

Write F± for the finite local FF1 polynomials. Their entire translated difference is E F+−E^−1 F−, E=exp(2i(1−mu)). Its squared norm is

2pi[integral_(−1)^1(|F+|²+|F−|²)−2Re(e^(4i)integral_(−1)^1e^(−4i mu)F+conj(F−))].

`all_angle_certificate.py` encloses polynomial integrals exactly and every exponential moment by a100-term Taylor expansion plus its full explicit remainder. Machin's arctangent identity encloses pi with alternating-series remainder. This is not angular quadrature. Multiplication by4pi gives the current f convention.

For each endpoint j, let N_j be its exact finite-trial norm interval and E_j the sum of the two whole-response error bounds above. Then the complete actual physical norm lies in (N_j.lower−E_j.upper,N_j.upper+E_j.upper)/k. Comparing successive intervals can certify finite non-diagonal decreases. It proves neither a current Jacobian nor a uniform iteration estimate; those are separate objects handled by A1 and later work.

## Reproduction and first open gate

Run the source builders and exact certificates from this directory with the installed interpreter. `CERT_INPUTS.json` contains all exact endpoint geometry and trial coefficients; hash binding is required before final submission. The first open computational gate until outputs return is that every continuous wall majorant be small enough for disjoint actual norm intervals. A large majorant would mean this certificate failed, not actual residual growth.
