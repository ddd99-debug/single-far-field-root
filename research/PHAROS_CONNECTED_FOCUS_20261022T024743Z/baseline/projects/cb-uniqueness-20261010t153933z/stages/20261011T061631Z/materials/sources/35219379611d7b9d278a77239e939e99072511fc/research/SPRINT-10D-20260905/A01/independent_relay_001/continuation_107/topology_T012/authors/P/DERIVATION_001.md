# P: complete record of a failed real whole-wall correction attempt

AUTHOR_DERIVATION, not a terminal theorem, independent review or verifier result.
RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra/ultra; upstream execution identity UNKNOWN.
All formulas below concern the one actual C107 device. No numerical field evaluation was made.

## 1. Hypotheses, fixed source and exact finite response

Normalize y=k O^T x with Oe3=d. The prescribed incident is exactly p(y)=exp(iZ).
Set a=12, h1=4, h2=8,

    W=(X^2+Y^2)^2-4a^2 X^2, w=W/(4a^3),
    psi=XY/(2a)+X^2/(10a)+Y/7, zeta=Z-psi,
    F_geom=w^2+zeta^2, D_j={F_geom<hj^2}.

Let A=partial D1, B=partial D2. These are the entire compact analytic genus-two walls.
The fixed materials are CB, not SC; the exterior of each is connected. Closure D1 is
inside D2, with a documented distance lower bound 1/41. Original coordinates restore
the distance factor 1/k. The geometry source is ACTUAL_GEOMETRY_AND_SOURCE.md,
fully read, not an assumed matched or small-residual state. No proof that the
particular R is zero or nonzero is offered here.

Every hole and every waist/transition is retained. Define U_j=p+s_j in the actual
G_j=R3\closure D_j, with zero Dirichlet trace on its WHOLE boundary, and s_j outgoing.
P_j is the complete outgoing Dirichlet solution operator, so s_j=P_j[-p].
This is an actual unique forward solution, not a freedom to choose its density.

For an explicit finite-domain realization put X_j=B64\closure D_j and let V_j
be its H1 functions with zero whole inner trace. The exact weak problem is

 int_Xj (grad U_j.grad conjugate(v)-U_j conjugate(v))
      -<Lambda64 gamma U_j,gamma v>
   = <partial_r p-Lambda64 p,gamma v>  for every v in V_j.

Lambda64 acts on every Y_lm as h_l^(1)'(64)/h_l^(1)(64).
The denominator is nonzero at positive real argument; no mode or multiplicity
is suppressed. The inhomogeneous original-plane load on S64 remains on the
right. The full forward inverse exists for this fixed geometry by the complete
C069/C065 outgoing foundation; this does not bound a matching inverse.

For real normal-graph deformations, use actual ambient collar diffeomorphisms.
Pullback replaces the volume matrix and mass by

    det(DPhi) DPhi^-1 DPhi^-T,   det(DPhi),

and keeps the outer load unchanged because Phi is identity near S64. This gives
a genuine local C2 forward map by the fixed inverse/Neumann argument in C069.
It supplies only finite, presently unevaluated constants in the actual local
neighborhood. No internal interface or shell Dirichlet inverse is introduced;
there is consequently no discarded internal resonance condition.

Normals and area are actual. With planar gradients and t=zeta, set

 N=(w w_X-t psi_X, w w_Y-t psi_Y,t),  nu=N/|N|.

The normal is out of the material, since grad F_geom=2N. For clarity, one whole
surface integration can be assembled from all eight sign charts
X=epsilon sqrt((s^2-4a^3 u)/(4a^2)),
Y=eta sqrt(s-X^2), Z=psi(X,Y)+tau sqrt(h^2-u^2),
where u=w, s=X^2+Y^2, epsilon,eta,tau are independently +/-1, and all radicals
are positive in chart interiors. On each chart,

    dS = a |N|/(4|XYt|) du ds.

Indeed det partial(w,s)/partial(X,Y)=-4XY/a, and coarea for u^2+t^2=h^2
gives the displayed factor. Seams are coordinate degeneracies on the smooth
whole wall, not ports or removed caps; charts can be replaced there by ordinary
regular-level charts. This formula is bookkeeping, not a dimensional reduction.
The rational identities underlying it passed the tiny exact code check.

## 2. Exact declared correction equation and its dependencies

Use T=U1|B, a1=partial_nu1 U1|A, q=partial_nu2 U1|B,
b=partial_nu2 U2|B, E=Tr_B P1, Lambda=the outgoing DtN of D2,
and G=the complete outgoing Dirichlet-to-far-field map for D2.
All functions and operators are for the actual fixed device and p.

The following are old identities, reconstructed rather than inferred from
acceptance labels:

    U1-U2=P2 T in G2,
    q-b=Lambda T, R=G T,
    K rho=-E(a1 rho),
    DT[rho,r]=K rho+q r,
    DR[rho,r]=G[K rho+b r].                         (2.1)

The first line follows from the homogeneous outgoing difference and uniqueness.
The true shape derivatives solve P_j[-rho_j partial_nu_j U_j] on their own
exteriors. Restriction of the inner derivative to B gives K rho. Subtracting
the outer derivative produces (2.1). G is injective by full far-field Rellich
and exterior Dirichlet uniqueness. Thus the declared exact far-field Newton
condition is precisely

    T+K rho+b r=0, rho,r REAL.                      (2.2)

The trace Newton condition has q instead of b. Differentiating G T must also
differentiate G's geometry: its contribution cancels r Lambda T. No root,
small-T assertion or norm equivalence between trace and far field is used.

Complete used internal sources:
C069P c81550f7d2eacffa95bd38a15c73a9ef4ba989ba, full sections and appendices;
C065P af09427b0c5d05e6d16cfdc7d7c0c1fbaf3f4977, full fixed foundation;
C099B 65d9288b3bc168e004cf5577084035f2cf162f92, full derivation;
C099annihilator 6087d9999eeb63da885cc7bc75feabc4d4fc7cc0, full derivation;
C104target 242cedd4d428123cf7c3715adedcad8c1fb814cb, full source-provenance test.
Only their displayed fixed smooth-exterior, real-shape and Green identities are
used. C104's old special seed, spectrum and homotopy are NOT imported.

## 3. The actual construction attempt: eliminate the real outer velocity

Statement of the attempted step: for H=T+K rho, choose a real whole-wall r
that cancels H+b r and whose C^(2,alpha) cost stays within the legal geometry
neighborhood. This is the actual source (2.2), not an arbitrary test residual.

At a point where b!=0, minimizing |H+b r|^2 over real r gives

 r0=-Re(conjugate(b)H)/|b|^2,
 H+b r0=i b Im(conjugate(b)H)/|b|^2.                (3.1)

Therefore an exact step requires

    A_b rho=-J,
    A_b rho=Im(conjugate(b)K rho),
    J=Im(conjugate(b)T).                           (3.2)

The full kernel is, without omitted factors,

 (A_b rho)(x)
   =-int_A Im[conjugate(b(x)) a1(y) partial_nu_y G1^+(y,x)]
                  rho(y) dS_y.                    (3.3)

G1^+ is the actual outgoing D1 Green function, including scattering feedback
between both loop regions, the waist and the outside. The complete kernel
and actual surface measure enter (3.3). Smoothness across the positive
A/B separation is not a preimage theorem. No two-dimensional kernel or
independent pair of complex loop amplitudes is assigned.

At zeros of b the equation requires the full complex H=0, and the exact global
condition is -H in b C-infinity(B;R). Phase cancellation and H=0 on the zero
set alone are insufficient: the old local countertest b=x^2+y^2, H=x is
real and vanishes at that zero, but H/b is not even continuous. That example
is only algebraic, not a claim about this device's b jet. Neither a lower
bound for |b| nor its zero geometry has been established here.

This is where the proposed correction needs an actual source estimate.
Writing (3.2) alone is old preparation and does not establish P1.

## 4. Complete test of a regularized whole-wall repair

The next attempted repair removes all division through zeros of b:

    r_lambda=-Re(conjugate(b)H)/(|b|^2+lambda), lambda>0,
    e_lambda=H+b r_lambda=P_lambda H.              (4.1)

This is the exact pointwise minimizer of |H+b r|^2+lambda r^2 for real r.
It is a genuine smooth full-wall velocity for every smooth rho, regardless
of zeros of b; no numerical minimization was run. Lambda here is the DtN;
the scalar lambda in (4.1) is only a regularization parameter.

As a real-linear map at each point, P_lambda has eigenvalues
lambda/(|b|^2+lambda) parallel to b and 1 perpendicular to b.
At b=0 it is the identity. Consequently

 ||P_lambda^-1||_(L2->L2) <= 1+||b||_infty^2/lambda. (4.2)

The proposed hope was that an appropriate actual inner velocity would then
finish the complete residual. The following old-source calculation rejects
that exact-step hope for every fixed lambda>0 off root.

Define the Hermitian adjoint Lambda*=Lambda_in and

    M=Im int_B conjugate(T)Lambda T,
    Psi=i(q-Lambda* T).                            (4.3)

For the chosen far-field convention M=gamma||R||^2, gamma>0. In the convention
s=e^(ir)f/r+O(r^-2), gamma=1; with s=e^(ir)f/(4pi r), gamma=1/(16pi^2).
Only the invariant flux M is used below. It is strictly positive iff T!=0,
equivalently R!=0. The starting pair's status is not decided.

Proof of the actual-source annihilator:
The shell is D2\closure D1, and U1=0 on its inner wall. Green pairing U1
with the complete P1 g gives

    E* q=a1+E* Lambda* T.

The incoming adjoint identity follows from the bilinear reciprocal outgoing
Green identity and complex conjugation; it changes no physical incident.
Thus E*Psi=i a1 and (Psi,K rho)_R=0 for every real rho. The true shell
current gives Im int_B conjugate(T)q=0. Therefore

    (Psi,T)_R=-M,
    (Psi,T+K rho)_R=-M.                            (4.4)

Here (v,w)_R=Re int conjugate(v)w. These calculations include the whole
inner and outer surfaces; no eigenvalue assumption occurs.

For M>0, Psi!=0 and (4.4) yields ||H||_2>=M/||Psi||_2.
Combining with (4.2) proves the explicit tested failure

 ||e_lambda||_2
   >= [lambda/(lambda+||b||_infty^2)] M/||Psi||_2 >0
   for EVERY smooth real rho, if R!=0.             (4.5)

By injectivity of G, DR+R=G e_lambda cannot be exactly zero under this
fixed-positive-lambda selection rule. This is a complete source-specific
failure test of the ATTEMPTED RULE, an OLD_COROLLARY of the fully read
source annihilator, not a new D result. The constants are actual quantities,
not evaluated physical numerics.

Limits of the test:
- (4.5) is a boundary-trace bound. Compact G supplies no corresponding
  quantitative positive far-field lower bound from it.
- Its bound tends to zero as lambda goes to zero. It does not exclude a
  bounded successful zero-regularization sequence.
- It does not exclude nonlinear roots or regularized iterative convergence.
- It says nothing adverse if R=0; that possibility is not settled here.
- It does not exclude a different full real outer choice jointly with rho.

Thus a fixed regularization cannot be promoted to the requested exact legal
Newton step. No further repeated regularization trial is useful without
new source/cost information.

## 5. Additional actual source checks, not separate main results

The actual phase forcing has a fixed signed integral:

    int_B J=M.                                    (5.1)

Indeed q=b+Lambda T and the shell current give
Im int conjugate(T)b=-M; complex conjugation gives (5.1).
Therefore the outer-only pointwise cancellation does not solve the source
off root; the remaining phase is not a free removable amplitude.

More precisely let V=P1[-a1 rho], W=V^infinity. A full second Green identity
on the shell gives

 <q,K rho>=<T,Lambda K rho>-int_A rho|a1|^2.

Subtract <Lambda T,K rho> and use the polarized radiation form to obtain

 int_B Im[conjugate(b)(T+K rho)]
      =M+2 gamma Re<R,W>.                         (5.2)

An exact joint correction must have Re<R,W>=-||R||^2/2. This is only one
source-relative moment. Its compensation does not solve the function (3.2).
This is an old optical/Green calibration; it is not presented as P1 or D.

A loop-local exact-Newton diagnostic also follows. Suppose R!=0 and r
vanishes on a nonempty open subset of B. In (2.2) H=T+K rho is the trace
of U1+P1[-a1 rho], which is real analytic in an open neighborhood of B
because B is separated from A, even if rho is only smooth. B is connected
and analytic. Thus H=0 on the patch implies H=0 throughout B. Equation
(4.4) then contradicts M>0. In particular exact outer actuation supported
only near the two loops with a fixed open waist cannot accomplish the
Newton cancellation at an unmatched pair. This is an OLD_COROLLARY
diagnostic, not an exclusion of allowed unrestricted whole-wall controls.

## 6. Nonlinear legal margins actually checked, and the unsolved cost

The frozen geometric separation lower bound is 1/41. If each actual normal
graph has supremum displacement at most 1/164, the set-distance estimate alone
preserves boundary distance at least 1/82. The same estimate in original units
is divided by k. This is only a convenient sufficient gap budget; it is not
the full embedding/diffeomorphism condition.

There must also be a fixed C1 collar-map bound ensuring invertibility,
positive reach/normal-chart margins, and a small C^(2,alpha) norm ensuring the
forward inverse neighborhood. Let delta_* be a positive minimum of these
ACTUAL fixed-geometry local bounds and the stated displacement budget.
C069 establishes existence of such a delta_* and a finite C_R with

 ||R(rho,r)-R(0,0)-DR[rho,r]||_L2(S2)
       <= C_R ||(rho,r)||_(C^(2,alpha))^2

inside that neighborhood. Neither delta_*'s scattering part nor C_R has been
quantitatively bounded here. For (4.1), differentiation of the denominator
produces inverse powers of lambda, along with the actual derivatives of b
and H. A small pointwise r_lambda bound does not give the required C2 cost.
The elementary bound |r_lambda|<=|H|/(2 sqrt(lambda)) alone is insufficient.

At lambda=0 the unproved obligations are not replaced by any limiting claim.
One must obtain a genuine real smooth rho solving (3.2), the stronger smooth
division across b zeros, and quantitative control of rho and r inside delta_*,
then handle the true quadratic remainder or an already proved root-preserving
argument. No fictional matched base, convergent Newton sequence, or small R
has been assumed. This is the first unsupported arrow of the attempted
construction.

## 7. Check of the lead's two-coordinate diagnostic

I independently derived the gauged equation for U=e^(i psi)V(w,zeta).
Putting V=e^(i zeta)T gives exactly the lead's

 |grad w|^2 T_ww+Delta w T_w
 -2 grad w.grad psi T_wzeta+(1+|grad psi|^2)T_zetazeta
 +(2i-Delta psi)T_zeta=0.

The coefficients and their four-sign projections are verified by the exact
rational script in this directory. X-odd/Y-even isolates T_zetazeta;
X-even/Y-odd then isolates T_wzeta; the remaining identity is a quadratic
polynomial in s=X^2+Y^2 on a nonempty interval of each level w>h.
Its coefficients force T_ww=T_w=T_zeta=0. Thus U=Cp on an open actual
fluid set, then throughout the connected exterior, contradicting the own
Dirichlet wall and unit plane/outgoing condition. The lead's full saved proof
was read and its equations agree. No independence of verdicts is claimed,
and this common diagnostic is not counted as P1/D or new mathematics.

## 8. Reproducibility, scope and disposition

Read the exact actual-geometry file and the complete five internal sources
listed in section 2, with hashes in EXPOSURE_MANIFEST.json. Reconstruct
(2.1) directly from the two outgoing derivatives, (3.1) by real pointwise
completion of a square, and (4.3)-(4.5) by whole-shell Green pairing and the
two real eigenvalues of P_lambda. This reproduces the bounded failed rule
without a floating solve, all-mode scan or software installation.

Tiny code: node exact_geometry_algebra.mjs, run from this P directory or with
its workspace-relative path. It checks twelve rational polynomial identities.
The first attempted Python command exited 1 with empty output; that actual
failure and source are retained. Node execution exited 0. Neither execution
solves scattering, measures R, certifies a geometric inverse or supports
a claim about novelty. No external search result is used as a proof premise.

Correctness level: complete author derivations of old identities and a failed
rule, not independently reviewed or verified.
Novelty: old general mechanism/corollaries; exact-object freshness UNRESOLVED.
Terminal contribution: no P1, P2 or eligible new D; no CB/SC completion.
Verification: NOT_SUBMITTED, because no carrying result was obtained.

First open arrow: actual full source -> smooth real joint correction with
complete all-mode, zero-set divisibility and nonlinear positive-gap cost.

