# C002 — complete weighted moments and actual shell transfer

AUTHOR_RESEARCH; direct analytic derivation, no service/review claim. This is a standard complete interface, not a C121 terminal contribution.

## Hypotheses and actual domains

Use the original k>0 and p(x)=exp(ik d.x), |d|=1, coefficient one. Let A compactly contained in B be smooth positive radial materials about the same center, with strictly positive complete wall gap. Their open shell Omega=B\cl(A) is connected. Let v belong to the COMPLETE complex Dirichlet eigenspace E_k(Omega), and set q=partial_nuB v, t=partial_nuA v, with BOTH normals pointing outward from the named material. Thus the shell outward normal at A is -nuA. No simplicity or symmetry is assumed. Smooth boundary elliptic regularity gives smooth traces; the formulas also have their usual trace-duality reading.

Choose xc in A and 0<r<R<dist(xc,partial A). All spherical harmonics Y_lm are real, orthonormal on S², and ALL -l<=m<=l are retained. The auxiliary kernel is Phi_k=exp(ik|x-y|)/(4pi|x-y|), so (Delta+k²)Phi_k=-delta. Its single layers are defined as mathematical potentials on both sides of a wall. An interior potential value is not an assumed continuation of a physical unknown through solid.

## Exact calculation: transfer across the actual complete shell

Green's formula for the zero-trace shell field gives

    v(x)=Sscript_B q(x)-Sscript_A t(x),  x in Omega.        (2.1)

For x in A or x outside cl B the same two potentials have zero difference. The proof is Green's second identity in Omega with the point x outside Omega, using both actual traces and normals. Consequently

    Sscript_B q = Sscript_A t in A AND outside cl B.        (2.2)

The second equality identifies the complete outgoing farfields of these two auxiliary sources, not a free density law. Testing Green's identity directly against every h_l^(1)(k|x-xc|)Y_lm gives

    mu_lm^B(q)=mu_lm^A(t), ALL l,m,                        (2.3)

where mu_lm^Gamma(f)=integral_Gamma h_l^(1)(k|y-xc|)Y_lm(direction) f(y)dS. The singularity xc lies strictly outside the shell, so these test fields are lawful on its closure. For regular tests j_lY_lm, the corresponding regular moments agree too. There is no deletion of resonances or m modes. This is the first concrete source calculation: outer moments are tied to the actual INNER trace of the SAME v.

The sign can also be checked distributionally: extending v by zero outside Omega gives (Delta+k²)v_zero=-(q delta_partialB-t delta_partialA); convolution with Phi gives (2.1).

## A lawful weighted complete sequence space

For |x-xc|<R, the outgoing kernel addition formula gives

    Sscript_B q(x)=ik sum_lm j_l(k rho)Y_lm(theta) mu_lm^B(q). (2.4)

The expansion converges in every C^s norm on compact subballs because the source surface has positive clearance. No unweighted ell² claim is made. Define

    I_l(r)=integral_0^r |j_l(k rho)|² rho² d rho >0.

Angular Parseval and monotone passage through nonnegative terms give the EXACT norm identity

    ||Sscript_B q-p||²_L²(B_r(xc))
       =sum_lm I_l(r)|ik mu_lm^B(q)-p_lm|²,              (2.5)

    p_lm=4pi exp(ik d.xc) i^l Y_lm(d).

In particular the plane coefficient vector has weighted norm squared 4pi r³/3, since |p|=1. The moments belong to ell² with weights k² I_l(r), and the target to the corresponding affine space. All infinitely many coefficients and their phases enter. To monitor angular regularity one may insert (1+l(l+1))^s, obtaining the exact L² norm after applying (1-Delta_S²)^(s/2). No claim of full spatial H^s equivalence is needed.

This weighting avoids every zero of j_l at a selected sphere, because the radial INTEGRAL I_l is strictly positive. It also avoids assuming delta_d in L²(S²). As r is strictly smaller than the source radius, (2.4) and its differentiated series have a complete analytic tail on each compact subball; no numerical tail is truncated in (2.5).

## Complete Cauchy identification, including resonance

The following are equivalent for an arbitrary smooth q on partial B:

(i) all moments satisfy mu_lm(q)=p_lm/(ik)=-(i/k)p_lm;
(ii) Sscript_B q=p on B_r(xc);
(iii) Sscript_B q=p throughout B;
(iv) S_Bq=p|partialB AND partial_nu^+Sscript_Bq+q=partial_nu p.

(i)<->(ii) follows from (2.5). Interior unique continuation proves (ii)->(iii) since B is connected. Continuity and the jump partial_nu^+Sscript-partial_nu^-Sscript=-q give (iii)->(iv). Conversely (iv) gives zero interior Cauchy data for Sscript_Bq-p; local uniqueness, or zero extension across the complete boundary followed by unique continuation, proves (iii). These arguments use no inverse of the single-layer trace.

When these hold, p-Sscript_Bq is B's actual sound-soft exterior total field: its trace is zero and -Sscript_Bq is outgoing. Its normal is q by the derivative identity. For the actual shell field, (2.1)-(2.3) then give Sscript_A t=p in A and p-Sscript_A t=v throughout Omega. The potential p-Sscript_A t vanishes on the whole inner wall by continuity and is A's original-plane total field on its OWN whole exterior. Thus the complete matching implication pays both Cauchy components and every actual zero wall.

## Scope and first unresolved arrow

Equations (2.1)-(2.5) are exact but provide no new matched geometry and no uniform continuation stability. A small weighted ball norm need not control a distant boundary residual. The transfer (2.3) is a consequence of actual shell membership, not a new selection of t or q. The first open arrow is: find, or exclude in a new nontrivial geometric class, actual joint (a,b,v) for which the entire phase vector ik mu_lm(q) equals p_lm. No interface equivalence proves this arrow.

Reproduction: apply the stated Green identity with the given normal orientations; project the standard kernel expansion onto each real harmonic; integrate angular Parseval radially. No computational claim, external paper theorem, or numerical datum is used.
