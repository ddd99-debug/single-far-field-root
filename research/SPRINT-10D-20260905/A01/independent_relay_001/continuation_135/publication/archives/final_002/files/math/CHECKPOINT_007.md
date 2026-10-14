# Fixed-frequency pure-delta attempt: the exact spectral displacement term

Author research checkpoint, same T0. This file studies the original pure-delta compatibility, not a rotational subfamily. Packet001 remains unchanged. The phase/current route is not being replayed: its exact predecessors and contribution correction are in CONTRIBUTION_CORRECTION_001.md.

## Unpaid step selected

Assume provisionally that the original fixed pair has e in E with S_+r_e=p_k throughout D_+. Can the outgoing realization and the positive shell energy make this exact coincidence impossible at k, rather than merely unstable under variation? The following calculation retains the precise term that a spectral/absorption continuation argument would have to eliminate.

## Full exact identity at another frequency

Fix the GEOMETRY. Write U_-(k)=e on the full shell and let U_-(kappa) be the actual solution for the same inner obstacle, incident exp(i kappa d.x), at any positive real kappa. No equality of the two obstacles' data is assumed at kappa. Put

    t(kappa)=U_-(kappa)|Gamma_+.

For every z in the WHOLE E at the original k, Green's identity on the full shell gives

    integral_Gamma+ t(kappa) conjugate(r_z)
       =(kappa^2-k^2) integral_Omega U_-(kappa) conjugate(z).   (1)

Proof: the volume integral of (L_k U_-(kappa)) conjugate(z)-U_-(kappa)L_k conjugate(z) is (k^2-kappa^2) times the displayed volume pairing. The boundary formula is minus integral t(kappa) conjugate(r_z): z has zero traces, U_-(kappa)=0 on the complete inner wall, and the shell normals are nu_+ and -nu_-. Thus both original walls are used, with the actual same-e outer derivative. No modal truncation, independently chosen normal, or nearby-frequency zero trace was inserted.

For z=e this yields the exact estimate, without any continuity theorem,

    ||t(kappa)||_L2(Gamma+)
      >= |kappa^2-k^2| |<U_-(kappa),e>_L2(Omega)|
                         / ||r_e||_L2(Gamma+).               (2)

r_e is nonzero. If it vanished, e would have zero Dirichlet and Neumann data on the whole outer wall; its zero extension across a small outer patch would solve Helmholtz, and interior unique continuation would force the actual U_-(k) to vanish on an open subset of its connected exterior, contradicting its unit plane asymptotics.

Under the usual local continuity of the fixed-obstacle scattering solution as a function of the positive frequency, (1) has the limit

    lim_(kappa->k) integral_Gamma+ [t(kappa)/(kappa^2-k^2)]
                                      conjugate(r_z)
       = <e,z>_L2(Omega).                                   (3)

Only the projections in (3) are asserted; no existence of the full divided trace limit is needed. In particular, for sufficiently close kappa != k,

    ||t(kappa)||_L2(Gamma+)
       >= |kappa^2-k^2| ||e||_L2(Omega)^2
                              /(2||r_e||_L2(Gamma+)).        (4)

The fixed-obstacle continuity interface used for (3)--(4) is explicit: the outgoing exterior Dirichlet solution for fixed smooth compact boundary and smoothly frequency-dependent incident traces is continuous in local H1, and hence in L2 on this shell, at every real k>0. It follows by a combined-potential equation with fixed nonzero real coupling: its boundary operator is norm-continuous in kappa, is invertible at k, and stays invertible nearby by the Neumann-series inverse formula. Interior resonances of an individual single-layer operator do not enter. This standard interface is disclosed; (1)--(2) do not depend on it and are the directly derived exact part of this checkpoint. No newly downloaded paper theorem is used.

## Same calculation on the full compatible space

More generally freeze any alpha_i in K at k and use its SAME angular distribution with H_kappa alpha_i as nearby incidence. For z=e_j at k, (1) becomes

    integral_Gamma+ t_i(kappa) conjugate(r_j)
       =(kappa^2-k^2) <U_i^-(kappa),e_j>.

Its projected first-order coefficient is the positive L2 Gram matrix of the independent e_i. It can have any allowed eigenvalue multiplicity. Thus even the strongest paid positivity here is positivity of a SPECTRAL DISPLACEMENT, not a bound on the fixed-k atomic determinant. It does not distinguish a pure delta, a delta plus smooth correction, or an order-one profile.

## First failed arrow

The invalid step would be to replace t(kappa) in (1) by zero near k, or to discard its divided limit because t(k)=0. Exact fixed-frequency equal data say only t(k)=0. Equations (3)--(4) instead force a NONZERO transverse term. This is compatible with an isolated equality at k and does not contradict it. Spectral discreteness, outgoing continuity, and positivity of this Gram therefore do not close T_N.

The actual cap construction in CHECKPOINT_002 is an exact order-zero compatible geometry at its fixed k and obeys the same identity and positive limit. It tests any atom-independent attempt to forbid such crossings by positivity alone. Its balanced atoms do not test the still unpaid pure-delta-specific implication.

## Researched boundary

The missing physical information is at the SINGLE original frequency: an additional relation between the correlated reproduction sources and the zero-order atomic coefficients (or the smooth coset) that forbids the pure delta_d. The precise spectral term above supplies no such relation. The phase-period route also supplies none beyond its historical necessary condition, and the exact flux route repeats one radiation identity on the two walls.

Correctness: (1)--(2) are complete fixed-domain Green calculations; (3)--(4) disclose their standard continuity interface. Novelty: no worldwide novelty or new N coverage is claimed for this familiar spectral identity. T_N contribution: it identifies and preserves the actual nonzero term in one concrete attempted positive-energy exclusion, rather than assuming equality at unmeasured frequencies. This is a researched boundary of these selected mechanisms, not exhaustion of all mathematical methods and not a proof that T_rank or T_N is false.
