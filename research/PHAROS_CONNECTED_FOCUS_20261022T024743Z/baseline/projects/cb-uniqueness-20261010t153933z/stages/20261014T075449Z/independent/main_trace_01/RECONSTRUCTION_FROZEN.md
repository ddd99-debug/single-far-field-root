# Frozen reconstruction before the remaining author proofs

Native helper sub47; ADVICE ONLY. Frozen 2026-10-14, immediately after the
10:19:09 UTC clock read. No fact submission, worker, child, computation,
Goal change or author-manuscript edit. This file will not be revised after
the remaining proof reading begins; corrections belong in AUDIT.md.

## Exposure and procedural deviation

The intended protocol was statement/definitions/accepted-input first,
then a frozen reconstruction, then the author proofs. My initial reads
were overbroad: I saw MAIN11 lines 1--65, including section 1's identities,
coercivity claim and O(epsilon^(-1/2)) coefficient bound; I also saw MAIN08
lines 1--38 and 85--116, including the exact ground-state identity and
fixed smooth-response cost. A heading/keyword search exposed isolated
MAIN08 formula lines. Thus this is a statement-informed and partially
proof-exposed reconstruction, NOT a blind reconstruction and NOT strict
compliance with the requested pre-proof firewall. I have not yet read
MAIN09, MAIN10, MAIN11 from line 66 onward, or the intervening MAIN08 proof.
The complete accepted a47c11bc04d476f2 statement and proof, graph lines
1--1435, were read before this freeze. Prior user-supplied issue descriptions
also inform this check.

Native fact_search and fact_get(with_proof=true) were each attempted with
the project basename and absolute project path; all returned tool errors.
Fallback: the saved native full S/P hashes equal ENTRY_FACT_BINDINGS, and
the current graph hash equals its binding (details in the eventual sources
ledger). No fresh successful native retrieval is claimed.

## Exact object reconstructed

For the original strictly nested physical pair of a47, keep its fixed unit
plane, common actual smooth shell field U, both walls and their q/r,
rho=|U| zero extended, a=|J|^2/rho^3 on {rho>0}, mu=rho*a, and

    (Delta+k^2)rho=a dx+sigma,
    sigma=2|a_R| H^2|R+|q|dS_-+|r|dS_+.

The accepted fact supplies all of this measure, including no extra critical
mass. Put r_e=(rho^2+e^2)^(1/2) ON the shell and

    E_e(w)=int r_e^2 |grad(w/r_e)|^2,
    P_e(w)=int V_e |w|^2,
    V_e=mu/(rho^2+e^2)+e^2|grad rho|^2/(rho^2+e^2)^2
                                      +k^2 e^2/(rho^2+e^2),
    Q(w)=int(|grad w|^2-k^2|w|^2).

E is the full finite-dimensional complex zero-Dirichlet eigenspace at
k^2. The actual response v is H^1, has zero inner trace, and is stipulated
to satisfy the full resonant compatibility F(E)=0. The claimed minimum is

    lim e min_{z in E} E_e(v+z)
      =pi/4 [int_Gamma+ |r||Tr_+v|^2
          +min_{z in E} int_R |Tr_R(v+z)|^2 2|a_R|dH^2].

This is a necessary-cost statement. It does not say the cost vanishes,
does not prove actual source compatibility, and gives no uniqueness.

## My reconstruction and failure tests

1. The measure limit should be derived on the full space from a Lipschitz
   primitive G_e(rho), G_e'(0)=0, G_e''(t)=e^3/(t^2+e^2)^2. Its limiting
   slope is pi/4. The distribution chain rule must include sigma with
   coefficient G_e'(0)=0 at each positive e. Passing to the limit then
   creates pi/4 times sigma. Restricting the limiting measure to the OPEN
   shell would wrongly erase both wall masses. Integration over the shell
   at positive e must be interpreted as a full-space measure supported
   in its closure throughout this argument.

2. For smooth compact h, positivity and the rho equation give

       int |h|^2 dnu
          =-2 Re int bar(h) grad h.grad rho+k^2 int rho|h|^2
          <=C||h||_H1^2,  nu=a dx+sigma.

   This should construct a continuous H1 trace into L2(nu), hence sigma.
   A similar test of the G_e equation, dropping its nonpositive a term,
   should give a UNIFORM H1 bound for m_e=e^3|grad rho|^2/(rho^2+e^2)^2 dx.
   Then smooth density gives fixed-H1 convergence and polarization.
   Extension independence needs proof: if an ambient H1 extension is zero
   on the shell, the above integration identity has zero right side.
   Ordinary wall traces and local regular-sheet traces should agree by
   smooth approximation. Arbitrary point values on the whole nodal set
   cannot be used.

3. The energy identity follows from grad r_e's zero normal trace on BOTH
   walls. It is exact for H1 w by fixed-e density. The phase part of eV_e
   satisfies e mu/(rho^2+e^2)<=a/2 and converges pointwise to zero; its
   H1 continuity is controlled by nu, not by treating a as bounded.
   Thus no C1 claim about the old f_a response should be necessary.

4. Uniform coercivity on E must depend on the ACTUAL plane-plus-outgoing
   field. A constant-phase U on any nonempty open fluid patch would make
   a real linear combination of Re U and Im U vanish there and, by unique
   continuation in the connected own exterior, everywhere. Its incident
   plane behavior rules this out. Hence J cannot vanish on an open set.
   On a patch where any nonzero z in E is nonzero, mu is positive somewhere.
   This makes int mu|z|^2/(rho^2+1) positive for all nonzero z. Compactness
   of the finite-dimensional unit sphere gives a fixed positive constant.
   A proof using only one ball and unique continuation of z must check
   connectedness of the shell or argue separately on each component.

5. The exposed coefficient bound O(e^(-1/2)) looks plausible: use a fixed
   competitor v, the triangle inequality for the energy seminorm and the
   E coercivity. It does NOT imply bounded minimizers or allow automatic
   exchange of limit and minimum.

6. Let K be the kernel of Tr_sigma on E (only the interior-sheet part
   matters because all modes vanish on the walls). K's smooth members
   vanish pointwise on each regular nodal patch. On a compact regular
   sheet with signed normal distance t, U=tA, |A|>=c>0 and z_K=tB.
   Coefficients O(e^(-1/2)) imply z_K=O(sqrt(e)) on |t|<=L e for fixed L.
   Thus unbounded invisible modes cannot cancel that local limiting mass.
   They also vanish on physical walls and obey the same estimate there.

7. In a complement H of K, finitely many compact regular patches should
   make the local trace Gram form positive definite. Reason: the full
   trace norm is positive on the finite-dimensional unit sphere of H;
   nested finite patch exhaustion converges to it, uniformly on that
   sphere (or use finite intersections of kernels). The bounded total
   scaled energy and the preceding K estimate then bound the H coefficients.
   After a subsequence H coefficients converge. For each finite patch set
   and fixed L, normal rescaling gives the pi/4 one-sided and pi/2 two-sided
   masses as L grows. Fixed-H1 v is handled by its uniform trace estimates.
   Exhaust regular patches, then L, and use positivity to get the liminf.
   No extra energy on critical strata can reduce the lower bound; a fixed
   minimizing competitor and the full fixed-H1 limit give the matching
   upper bound, excluding a missing positive term in the minimum limit.

8. With inner product conjugate-linear in its first argument, let
   M_ij=int_R bar(e_i)e_j d sigma_R, b_i=int_R bar(e_i)Tr_R v d sigma_R,
   C=int_R |Tr_R v|^2 d sigma_R. Then b is orthogonal to ker M, and
   min=C-b^*M^dagger b, with coefficients -M^dagger b+ker M. A formula
   using unconjugated b in this convention would be wrong.

9. Actual-source compatibility and H1 entrance remain to be checked from
   complete source definitions, not presumed from the old author's N02.
   In particular F(E)=0 is stronger than a bare inner-zero outgoing
   response. If Lv=f, weak Green testing against z in E gives
   Q(v,z)=-int f bar(z), so the exact definition and sign of F matter.
   Canonical nonradiation must not be imported to prove this compatibility.

## Provisional assessment before the remaining proof read

I see a coherent route to the claimed limit, but the decisive vulnerable
steps are uniform weak trace continuity, finite regular-patch coercivity,
and invisible-mode estimates for unbounded minimizers. The correct
constants should be pi/4 on either one-sided physical wall and pi/2 on
each two-sided interior sheet. The remaining physical upper bound appears
to require additional source information: an exact leading cost by itself
does not establish that it is zero, nor an opposite inner return.
