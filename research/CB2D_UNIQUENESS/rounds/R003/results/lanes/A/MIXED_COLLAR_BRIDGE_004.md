# R003/A: check of the proposed mixed collar and the exact retained source system

RH_MODE=RETHLAS_ONLY. Author-side bounded follow-up. The original uniqueness target remains unresolved. The result below uses the SAME actual component and actual source; no analytic inner wall or proper coordinate projection is introduced. Terminal verdict: CHECKPOINT.

## 1. Input and author-side check of M's new collar

Read in full: `math/M_MIXED_COLLAR_004.md`, `math/M_ANGULAR_ARRIVALS_001.md`, and again R002 `lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md`. Their precise hashes and actual ranges are in `runtime/A/READ_LEDGER.jsonl`. The prior M004 and source regularity dependencies were already read. This is an author check, not the required independent final audit of M's theorem.

M's claim concerns the actual determinant D=VH#-V#H and its normalized actual component S. A regular point on the initial physical outer-wall germ has D=a(z,w)(w-s(z))^m, with a nonzero and s' nonzero. For F=partial_z^(m-1)D, the leading term is

    F=m! a(-s')^(m-1)(w-s(z))+O((w-s(z))^2).

Thus F vanishes on a nonempty open part of S and hence on all of connected S, while both F_z and F_w are not identically zero there. This fixed global derivative construction is valid; it does not assume that D is globally reduced.

Given the stated C-infinity one-sided source traces, F_z and F_w are actual holomorphic source functions with finite continuous traces at finite product-boundary points. Composition with M's disk cover has the corresponding angular limit, because the characteristic coordinates have finite angular limits. M's no-growth angular-uniqueness lemma therefore excludes their zero traces on a set of positive angular measure. This is a legal extension from entire tests to globally holomorphic source functions with continuous one-sided traces; an arbitrary smooth boundary function would not suffice.

At a good mixed arrival (b,c), b in Gamma and c strictly in G*, F_w(b,c)!=0. The explicit finite-order reflected extension of F in a smooth tubular coordinate permits the real implicit-function theorem. On the actual exterior side the resulting graph w=phi(z) is holomorphic. On a fixed smaller one-sided chart F_w stays bounded away from zero; repeated implicit differentiation then gives all boundary derivatives of phi on that same arc. This avoids any need to take an uncontrolled intersection of neighborhoods as the differentiability order grows.

The graph really belongs to the same actual C: near a late arriving interior point, C is a one-dimensional analytic subset of the regular graph F=0 and so agrees with that graph locally. On the connected graph, the preimage of the closed analytic component C is an analytic subset containing an open set; it is the whole graph. Equivalently one can continue its defining analytic equations. The actual R-L0 is a fixed integer multiple of 2pi i on a connected late tail, and the two original zero equations continue identically on the graph with that same integer. Since F_w stays nonzero, the graph is nonsingular and its local normalization lift is unique.

I find no new gap in this MIXED-collar implication, conditional on M's stated angular theorem and already reconstructed one-sided source regularity. I do not infer a collar at an arbitrary corner, positive mass of mixed arrivals, continuation across Gamma, or an inner-wall Schwarz function.

## 2. Fixed source cut, actual sheet, and the complete two mixed identities

Let gamma:[0,T]->Gamma be the fixed positive unit-speed source parametrization from N2b, with a fixed cut a_*=gamma(0)=gamma(T). Choose the small source interval I away from that cut. The collar supplies

    z(t)=gamma(t), w(t)=phi(gamma(t)), t in I,
    w(t) in G*, phi'(gamma(t))!=0.

Let

    tau_s(t)=(gamma(t)-gamma(s))(w(t)-conj(gamma(s))),
    J(u)=sum_{j>=0}(-k^2 u/4)^j/(j!)^2,
    B_r(t)=integral_0^T J(tau_s(t)) r(s) ds,
    A_{t,r}(t)=integral_t^T J(tau_s(t)) r(s) ds.

Here r is either the original q or conj(q), never an independently selected density. Define the compatible mixed source values

    M(t)=U^{ie}(gamma(t),w(t)),
    M#(t)=U^{#;ie}(gamma(t),w(t)).

These are the complete specified source integrals. Explicitly,

    M(t)=p(gamma(t),w(t))-integral_0^T E(tau_s(t))q(s)ds
       +(1/(4pi)) integral_0^T J(tau_s(t))
          [ell_z^i(s;gamma(t))+ell_w^e(s;w(t))]q(s)ds,   (2.1)

with the original coefficient-one p. The companion replaces p by p^(-1), E by E#=E-(i/2)J, and q by conj(q), retaining the same logarithms. One-sided limits from D are understood in the z variable.

Let n be the ACTUAL constant integer by which the arriving branch differs from the compatible N2b reference ee branch on this collar. Since H=-B_q, increasing R by 2pi i n adds +(i n/2)B_q to U, and analogously for U#. N2b's mixed jump therefore reads

    0=U_actual^{ee}=M-(i/2)A_{t,q}+(i n/2)B_q,
    0=U_actual^{#;ee}=M#-(i/2)A_{t,conj(q)}+(i n/2)B_conj(q).

Set

    chi_t(s)=1_[t,T](s)-n,
    K_q(t)=integral_0^T chi_t(s) J(tau_s(t))q(s)ds,
    K_bar(t)=integral_0^T chi_t(s) J(tau_s(t))conj(q(s))ds.

The exact retained identities are

    M=(i/2)K_q, M#=(i/2)K_bar.                          (2.2)

The choice of n is fixed by the actual arriving lift. No cut or integer is adjusted to make these equations vanish.

## 3. Differentiation with both moving characteristic coordinates

Both gamma(t) and w(t) move. Write

    v(t)=w'(t)=phi'(gamma(t)) gamma'(t),
    T_s'(t)=gamma'(t)(w(t)-conj(gamma(s)))
                   +(gamma(t)-gamma(s))v(t),
    L_q(t)=integral_0^T chi_t(s) J'(tau_s(t)) T_s'(t) q(s)ds,
    L_bar(t)=integral_0^T chi_t(s) J'(tau_s(t)) T_s'(t) conj(q(s))ds.

The prime on J means derivative in its scalar argument; T_s' is the displayed derivative of tau_s. The moving lower source endpoint contributes exactly -q(t), because tau_t(t)=0 and J(0)=1. Thus

    K_q'=-q(t)+L_q(t), K_bar'=-conj(q(t))+L_bar(t).

Differentiating (2.2), with the full mixed terms retained, gives

    q(t)=L_q(t)+2i M'(t),
    conj(q(t))=L_bar(t)+2i (M#)'(t),                    (3.1)

where

    M'=gamma' U_z^{ie}+v U_w^{ie},
    (M#)'=gamma' U_z^{#;ie}+v U_w^{#;ie}.               (3.2)

The sign agrees independently with N2b equations (21)--(22): adding the actual full-wall sheet term produces chi_t in the source integral, while the local Cauchy jump remains i q/(2 gamma'). The collar tangent relation U_z^{ee}+phi' U_w^{ee}=0 then yields exactly (3.1).

This is a pair of nonlocal integral identities with forcing by the complete mixed-source derivatives. It is not a homogeneous local equation for q. In particular the incident contribution to M' is

    (ik/2)[exp(-i alpha)gamma'+exp(i alpha)v] p(gamma(t),w(t)),

and the derivative of every regular E source term and logarithmic mixed term in (2.1) remains. No separate vanishing of that forcing has been proved.

The source cut is fixed before differentiation. Replacing it by the moving point gamma(t) would also change the mixed branch and its logarithms. It cannot eliminate the moving-endpoint term while leaving M' unchanged.

## 4. No sign follows from the two-phase alternating correlation

Eliminating the endpoint density from a cross-multiplied version of (3.1) yields the exact identity

    K_bar q-K_q conj(q)
      =K_bar L_q-K_q L_bar
         +4[M# M'-M (M#)'].                            (4.1)

Indeed substitute q=L_q+2iM' and conj(q)=L_bar+2i(M#)', then use K_q=-2iM and K_bar=-2iM#. This is an alternating correlation, not a norm.

At the off-physical point (gamma(t),w(t)), the kernel J(tau_s(t)) is generally complex, and

    K_bar(t) is not asserted to equal conj(K_q(t)),
    M#(t) is not asserted to equal conj(M(t)).

Physical conjugation instead evaluates the other phase at the REFLECTED point (conj(w(t)),conj(gamma(t))), which lies on the other source face. It supplies the reflected equation, not a same-point positive square. Thus neither (3.1) nor (4.1) can currently be combined with the full physical identity integral_Gamma q conj(H)ds<0 by substituting the off-physical kernels.

The collar also carries B's constant action Psi=0, but differentiating a constant action along a graph where U=U#=0 is automatic. Its nonlocal primitive value is additional data; the derivative identity does not erase the forcing in (3.1) or turn (4.1) into a positive pairing.

## 5. Exact local Helmholtz stress test of a proposed local-only closure

This tests only the possible inference that two conjugate Helmholtz phases, a regular mixed collar, and zero traces force the inner normal derivative to vanish. It is not an obstacle-scattering construction, does not use a closed compact source, and does not satisfy the original plane-wave-plus-outgoing condition.

Fix 0<a<k and beta=sqrt(k^2-a^2)>0. In physical coordinates let

    V(x,y)=sin(a x) exp(i beta y),
    V#(x,y)=sin(a x) exp(-i beta y).

Both solve (Delta+k^2)V=0, are conjugate on the real plane, and are not constant multiples of one another. Both vanish on x=0 and x=ell:=pi/a. With characteristic coordinates z=x+iy,w=x-iy,

    V(z,w)=sin(a(z+w)/2) exp(beta(z-w)/2),
    V#(z,w)=sin(a(z+w)/2) exp(-beta(z-w)/2).

The second zero curve is w=phi(z)=2ell-z. Near the inner source line z=i y, take the exterior side Re z>0; then phi(z) lies strictly in Re w>0 on a sufficiently small collar, phi'=-1, and both phases vanish on this entire graph. The physical inner normal derivative is nevertheless

    partial_x V(0,y)=a exp(i beta y),

which is nowhere zero. The ordinary straight-wall Helmholtz odd-reflection relations also hold exactly for both phases. Thus a purely local Helmholtz/zero-graph/reflection argument cannot establish the desired source vanishing. Any successful bridge must use the original global compact-source and outgoing data, precisely the information retained in M and M# in (2.1).

The stress test does not assert that the actual q can satisfy the complete compact-source system (2.2)--(3.1). It prevents promotion of a local-only inference to such a claim.

## 6. Scope, first unpaid implication, and reproduction

The regular mixed collar makes an entire source ARC available, so differentiation and moving-endpoint calculations are now justified pointwise. This is stronger input than a single uncontrolled end. The result is the fully retained system (2.2), (3.1), and (4.1), not a new contradiction.

The first unpaid implication is: **the two complete mixed-source identities on a regular actual collar, with their fixed arriving sheet, are incompatible with the original unit-plane-wave density**. More concretely, the attempted local closure fails at the step that sets M' and (M#)' to zero or replaces them by a positive same-point conjugate pairing. Those substitutions are unsupported; the exact right-hand sides are (2.1) and (3.2).

Off-diagonal corner-only arrival mass remains outside this collar calculation. No conclusion about full N2 or the arbitrary-intersection branch follows.

Reproduce by reading M's fixed-derivative argument and the angular-limit hypothesis, checking the local implicit graph against the closed actual component, fixing the source cut and actual deck integer, applying N2b (13)--(14), and differentiating both characteristic coordinates before separating the endpoint term. Direct multiplication checks (4.1); direct differentiation checks the local Helmholtz stress test. Native search request/actual response `runtime/A/search_007_*` were preserved. The returned harmonic transmission and unrelated operator theorems did not give the required Helmholtz source bridge; no external theorem from that search was imported. No numerical claim or partial whole-problem verifier call was made.

Status: author derivation and author-side input check, pending fresh review. CHECKPOINT.
