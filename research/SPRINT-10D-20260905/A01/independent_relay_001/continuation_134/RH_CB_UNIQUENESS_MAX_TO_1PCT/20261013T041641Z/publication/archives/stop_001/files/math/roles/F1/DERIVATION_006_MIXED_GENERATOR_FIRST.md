# F1 derivation 006 — actual transverse-translation / axial-rotation word

Continuation authorized 2026-10-13; independent AUTHOR F1, no descendants.
Requested gpt-6-astra / ultra; effective model/effort/backend UNKNOWN.
J-U001 unchanged; FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
This record does not repeat the abstract operator countertests.

## Actual object and generators

Fix the ORIGINAL k,d,p and actual own-fluid U=p+s, whole wall Gamma,
material-outward nu and q=partial_nu U. All formulas below apply separately
to j=1,2 and then subtract, using the common full FF4 F only at infinity.
Let a be a real constant vector with a.d=0. Set

    T=a.grad, b(x)=d cross x, R=b.grad, c=d cross a,
    [T,R]=T_c=c.grad.

Both Tp=Rp=0 and both commute with Delta+k^2. Thus TU,RU,TRU,RTU
are the corresponding derivatives of s, are outgoing, and solve Helmholtz
on the SAME own fluid. No physical field is evaluated in solid.
On the sphere put R_S=(d cross omega).grad_S. The exact leading farfields are

    F_T=i k(a.omega)F,
    F_R=R_S F,
    F_TR=i k(a.omega)R_S F,
    F_RT=R_S[i k(a.omega)F]=F_TR-i k(c.omega)F.

The commutator is retained; it is not silently replaced by commuting words.
All angular derivatives and radiation tails are full, without truncation.

## Complete actual first and second boundary traces

Write alpha=a.nu, beta=b.nu, t=a-alpha nu, r=b-beta nu.
Let H=div_Gamma nu and S=D_Gamma nu (sphere-outward convention).
Write u=|q|^2 and J=Im(conjugate(q)grad_Gamma q).

At the wall, the exact own-fluid Hessian gives

    Hess(U) nu=grad_Gamma q-Hq nu.

For a Killing field X=A x+a, A skew, write xi=X.nu and x_T=X-xi nu.
Then

    f_X=(XU)|Gamma=xi q,
    g_X=partial_nu(XU)=x_T.grad_Gamma q-H xi q.              (6.1)

The diagonal contribution (A nu).nu q is zero because A is skew.
In particular f_T=alpha q, f_R=beta q with their corresponding g's.

Acting T on RU gives

    f_TR=beta t.grad_Gamma q+alpha r.grad_Gamma q
                              +(t.grad_Gamma beta-H alpha beta)q. (6.2)

Acting R on TU gives

    f_RT=alpha r.grad_Gamma q+beta t.grad_Gamma q
                              +(r.grad_Gamma alpha-H alpha beta)q.

Now grad_Gamma alpha=S t and
grad_Gamma beta=S r-(d cross nu). Hence

    t.grad beta-r.grad alpha=(d cross a).nu=c.nu=gamma,

and f_TR-f_RT=gamma q, exactly the original commutator.

No normal second-word jet has been dropped: for any Helmholtz field w
with full Cauchy data (f,g), the Killing derivative has data

    f_{Xw}=x_T.grad f+xi g,
    g_{Xw}=x_T.grad g+(A nu-S x_T).grad f
                              -xi[H g+Delta_Gamma f+k^2 f]. (6.3)

In particular (6.3), with (f_R,g_R) or (f_T,g_T), is the full normal
trace of TRU or RTU, including curvature, all q derivatives, and k^2 q.
It follows by differentiating in normal coordinates and using
partial_nu^2 w=-H g-Delta_Gamma f-k^2 f. It will not enter the next Green
pairing because the first field there is U, whose COMPLETE wall trace
is zero; this is an exact zero, not a neglected term.

## Mixed first-derivative Green form and its residual terms

Use the sesquilinear Green flux

    H_Gamma(v,w)=integral_Gamma
          [conjugate(f_v)g_w-conjugate(g_v)f_w]/(2i).

For outgoing Helmholtz v,w, the own-fluid Green identity, with inner
fluid normal -nu, gives

    H_Gamma(v,w)=k/(16 pi^2) integral_S2 conjugate(F_v) F_w. (6.4)

Insert (6.1), without discarding the complex phase of q. Curvature cancels
pointwise, leaving

    H_Gamma(TU,RU)
       = 1/2 integral (alpha r+beta t).J
           +1/(4i) integral (alpha r-beta t).grad_Gamma u.

For Killing fields div_Gamma t=-H alpha and div_Gamma r=-H beta, and

    div_Gamma(alpha r-beta t)=-gamma.

Since the COMPLETE wall is smooth and closed, surface integration by parts
therefore gives the exact result

    H_Gamma(TU,RU)=Xi/2-i Pi_c/4,                          (6.5)
    Xi=integral_Gamma (alpha r+beta t).J,
    Pi_c=integral_Gamma (c.nu)|q|^2.

Thus the remaining source moments are a weighted tangential phase current
and the ordinary transverse force, not an unweighted symmetric pressure
moment.

## Concrete second-order identity, including the original plane

For an outgoing w with farfield G, the mixed flux with U=p+s is

    H_Gamma(U,w)=i G(d)/2
                    +k/(16 pi^2) integral conjugate(F) G.  (6.6)

The first term must be retained before specializing: the outgoing Green
representation gives integral_{S_R}[conjugate(p)partial_r w
-w partial_r conjugate(p)]=-G(d). Dividing by 2i gives iG(d)/2.
The scattered/scattered term is (6.4). These constants reproduce the FF4
optical theorem when w=s.

For w=TRU, G(d)=i k(a.d)R_SF(d)=0. For w=RTU, R_S vanishes at d, so
again G(d)=0. This vanishing is checked; it is not an assumption that
the plane-wave contribution may always be omitted.

At the wall U=0, so

    H_Gamma(U,TRU)=-1/(2i) integral conjugate(q) f_TR.

Inserting (6.2), and integrating the REAL q-derivative part, gives

    integral conjugate(q) f_TR = Pi_c/2+i Xi.

Indeed
div_Gamma(beta t+alpha r)=t.grad beta+r.grad alpha-2H alpha beta,
which cancels precisely the explicit curvature and symmetric derivative
coefficients in (6.2). Therefore

    H_Gamma(U,TRU)=i Pi_c/4-Xi/2=-H_Gamma(TU,RU).           (6.7)

Similarly H_Gamma(U,RTU)=-H_Gamma(RU,TU). Their antisymmetric combination
is exactly the force identity for [T,R]=T_c; their symmetric combination is
exactly the real mixed radiation pairing, with residual Xi.

## Explicit all-mode right-hand sides and pair subtraction

Let Z=integral_S2 (a.omega) conjugate(F) R_S F.
From (6.4),

    H_Gamma(TU,RU)=-i k^2 Z/(16 pi^2).

R_S is divergence-free on the full sphere and R_S(a.omega)=-c.omega.
Hence Re Z=1/2 integral (c.omega)|F|^2, and (6.5) yields

    Pi_c=k^2/(8 pi^2) integral (c.omega)|F|^2,
    Xi=k^2/(8 pi^2) Im integral (a.omega)conjugate(F)R_SF.   (6.8)

For the actual matching pair, BOTH Pi_c and Xi therefore agree. These are
individual whole-wall identities evaluated on the same measured F; taking
their difference gives zero. Equation (6.7) supplies no extra two-wall
condition beyond this mixed radiation form.

## First gap and precise next deduction

The unsupported inference would be:
    equality of Xi and Pi_c -> recovery of C1's symmetric pressure moment
    integral x_l dm_i=-2 integral A_il.

The traces in (6.5)-(6.8) do not contain that moment: Xi retains the
actual tangential phase current, while Pi_c is only constant force.
Next compute the polarized stress Green identity for a generic affine
generator and compare its symmetric strain term with C1's SAME tensor G.
This will test whether any would-be moment recovery has inserted a
non-Killing generator, a nonzero Kp, or an unpaid bulk commutator.

## Dependencies, checks and limits

Read full C1 FIRST_DERIVATION_001 and DERIVATION_002 and full B1
DERIVATION_002_SOURCE_RADIATION_MATRIX plus its PRIOR_DELTA_004 comparison.
The B29 proof itself is not imported; B1's comparison is provenance only.
The mixed calculation here is derived explicitly, without using acceptance
labels. It extends the same established Green mechanism and makes no
novelty claim.

All surface q, curvature and derivative terms are shown in (6.1)-(6.3);
their exact cancellations are isolated rather than silently deleted.
The own fields and normals are unchanged, hidden common fluid is never
identified, and no new geometry or incident measurement is supplied.
N/X/CB/SC remain OPEN.

