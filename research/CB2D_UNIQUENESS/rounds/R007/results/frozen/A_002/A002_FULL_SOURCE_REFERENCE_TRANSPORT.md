# R007 A002 — Complete-source reference transport and the remaining contact system

RH_MODE = RETHLAS_ONLY. Same native author A, same problem `cb2d/CB2D-R001-20261016`.
Author derivation; no independent acceptance is asserted. A001 is frozen at
`7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5`.
The pending R1 review is not an input to this derivation.

## Strongest new candidate and first open arrow

The complete original interior identity pays more than a smooth reference trace:
**the fixed-cut interior–exterior reference field extends to an entire function of
its interior characteristic coordinate**, on each actual finite path of the other
coordinate. This holds for both actual phases and arbitrary original smooth
geometry. Section 2 gives a proof using the full fixed-end jump and an endpoint
limit of the characteristic formula. No sourcewise interior-mode interchange is
used.

The two resulting reference components sum to the actual exterior field.
For the two original walls their differences are a determined entire
Helmholtz field, with opposite signs in the two components (Theorems 5.1 and
6.1). Thus the analytic outer representation inherits exactly the same inner
characteristic obstruction, up to an entire field. This does not erase it.

Consequently the reference field in B001's boundary system is analytic near a
mixed contact. The whole moving source arc is still present. Analyticity of this
reference alone is not analyticity of the complete boundary system: its arc
endpoint, geometry and density remain smooth unknowns coupled to the exterior
holomorphic graph. The exact remaining first arrow is to obtain continuation or
incompatibility of that actual endpoint system on the same positive-original-mu
witness, including its rank-degenerate portion. No mixed arrival is yet excluded.

## 1. Original source, fixed cut, and comparison with earlier work

Write D=D_-, G=C\\cl(D), Gamma=boundary D, gamma:[0,P]->Gamma positively
oriented by arclength, and a*=gamma(0)=gamma(P). The physical normal is -i gamma'.
Keep the original unit plane p=exp(lambda z+eta w), lambda eta=-kappa,
kappa=k^2/4, and both actual densities q=q_- and its physical conjugate. The
companion phase uses p^{-1} and E^c, not a second outgoing experiment.

For f=q or bar(q), let U_f^{sigma rho} be the complete fixed-cut source integral
of unchanged R002 N2b (4), with its correct p_f, E_f, J and both source logs.
The entire kernel is J(t)=sum_{j>=0}(-kappa t)^j/(j!)^2. Define

    A_f(t;z,w)=integral_t^P J((z-gamma(s))(w-bar(gamma(s)))) f(s) ds,
    B_f(z,w)=A_f(0;z,w).

The full original interior identity is U_f^{ii}=0 on D x D*. On compatible
fixed-cut traces, unchanged N2b (12) gives

    U_f^{ie}(z,bar(gamma(u))) = (i/2) A_f(u;z,bar(gamma(u))), z in D.       (1.1)

At the conjugate cut choose the exterior lift matched as u tends to P from
below. On THIS lift, (1.1) tends to zero. The other cut-side description differs
by the determined entire whole-wall period; it cannot be used with the same
reference label. This convention is maintained below.

For clarity, BOTH characteristic jumps are retained. In compatible local
charts, for either other-coordinate side and for each phase,

    [U_f]_{z:e-i}(b,w)=-(i/2)A_f(t;b,w),
    [U_f]_{w:e-i}(z,bar b)=+(i/2)A_f(t;z,bar b).                      (1.3)

Differentiating along the actual source face, with field derivatives taken
before restriction, gives

    [(U_f)_z]_{z:e-i}= i f/(2 tau)-(i/2) partial_z A_f,
    [(U_f)_w]_{z:e-i}=             -(i/2) partial_w A_f,
    [(U_f)_w]_{w:e-i}=-i f/(2 bar(tau))+(i/2) partial_w A_f,
    [(U_f)_z]_{w:e-i}=                         (i/2) partial_z A_f.   (1.4)

Every A_f here has the same fixed upper endpoint P. Its whole-circle B_f
increment is added whenever the ACTUAL arriving chart requires it. The
regular E_f integral has no jump, but remains inside both source fields in
(1.3); it is not removed from the equations. At the physical corner, on the
physical zero sheet, the two arc contributions cancel, giving
tau (U_f)_z=i f/2 and bar(tau)(U_f)_w=-i f/2. These are precisely the original
Dirichlet wall Cauchy traces and their physical conjugate companions.

R005 A001 already derives the principal block [-q,A;-bar(q),B] with determinant
-Delta, Delta=q B-bar(q) A. R005 A002 already proves nontrivial phase variation
and the nonconstant normal ratio; it does not give nondegeneracy on all mixed
arrival mass. B001 derives the exact real rank determinant d=|B|^2-|A|^2 and
the remaining complex residual. For q nonzero,

    |Delta| >= |q| ||B|-|A|| = |q| |d|/(|A|+|B|).                       (1.2)

Thus B's d!=0 implies the old symbol is nondegenerate. Delta=0 implies d=0;
the converses need not hold. This algebra is comparison, not a new exclusion.
The R004/R005 reflection curvature remainder and R006 h-forcing remain intact.

## 2. Entire continuation of the mixed reference in its interior coordinate

### Statement and hypotheses

For each complete original phase, on a specified finite path in the logarithmic
cover of G*, the function V_f=U_f^{ie}, initially on D x G*, has a holomorphic
extension to C x a neighborhood of that path. The extension agrees with the
original integral on D x G* on the same lift. This claim concerns the mixed
reference, not the exterior physical field U_f^{ee}.

Fix z0 in D, w*=bar(a*), and the cut-side lift specified after (1.1). Let
h_f(w)=V_f(z0,w). For a finite piecewise smooth path l from w* into G* and then
to w, with its actual log transport, the extension is

    Vhat_f(z,w) = integral_l J((z-z0)(w-eta)) h_f'(eta) d eta.             (2.1)

Equivalently, since h_f(w*)=0,

    Vhat_f(z,w) = h_f(w)
        +(z-z0) integral_l J'((z-z0)(w-eta)) h_f(eta) d eta.              (2.2)

All regular E/log contributions and the actual plane remain inside h_f. The
formula is not a replacement density, an asymptotic kernel or a truncated series.

### Independent proof from the complete source decomposition

This argument establishes the domain extension directly, before any endpoint
limit or characteristic formula. Split the ACTUAL complete kernel as

    C_f(z,w)=p_f(z,w)-integral_0^P E_f(t_s(z,w)) f(s) ds,
    Z_f^sigma(z,w)=(1/(4 pi)) integral_0^P J(t_s(z,w)) ell_z^sigma(s;z) f(s) ds,
    W_f^rho(z,w)=(1/(4 pi)) integral_0^P J(t_s(z,w)) ell_w^rho(s;w) f(s) ds.

The source logs are exactly N2b (2)-(3), with the fixed cut. C_f is entire
on C^2. Z_f^i is holomorphic on D x C, since its log has no w dependence.
W_f^i is holomorphic on C x D*, since its log has no z dependence. On D x D*,
the complete original identity says

    C_f+Z_f^i=-W_f^i.                                                (2.a)

These two expressions therefore define one holomorphic function T_f on

    (D x C) union (C x D*).                                         (2.b)

It extends to an entire function of two variables. Here is a full elementary
proof of that extension fact. Choose z0 in D,w0 in D* and r>0 such that both
closed radius-r disks lie in the indicated domains. Let a_mn be the common
Taylor coefficients at (z0,w0). For every R>r, Cauchy's formula on the
polydisks of radii (r,R) and (R,r), both contained in (2.b), gives

    |a_mn| <= min(M_1(R) r^{-m} R^{-n}, M_2(R) R^{-m} r^{-n})
             <= sqrt(M_1(R) M_2(R)) (r R)^{-(m+n)/2}.                 (2.c)

For any prescribed compact polydisk of radius L, choose R so that sqrt(rR)>L.
The double Taylor series then converges absolutely and uniformly there by
two geometric series. Since L is arbitrary, it defines an entire T_f. It
equals the original expressions locally and then on their connected domains
by the identity theorem. No claim about filling the zero surface S occurs.

Consequently the actual specified references have the extensions

    X_f=T_f+W_f^e       on C x the exterior w cover,
    Y_f=C_f+Z_f^e-T_f   on the exterior z cover x C.                  (2.d)

They agree respectively with U_f^{ie} and U_f^{ei} on their original product
domains by (2.a). Their homogeneous Helmholtz equations follow from equality
there and holomorphic uniqueness. Every regular E term and each actual
opposite plane is in C_f; no source term was removed. This also gives the
additive splitting U_f^{ee}=X_f+Y_f algebraically, on matched refined lifts.
The nontrivial domain step is (2.c), not a claimed cancellation of source
singularities from U_f^{ee}.

### Characteristic formula and independent endpoint reconstruction

For z in a compact subset of D, the z-source factors are separated from Gamma.
The remaining w-log integral is a smooth-density logarithmic potential on a
smooth curve. It has a continuous one-sided trace, locally uniformly in z;
subtracting the local source Taylor value also gives its finite derivative
traces. This is the same elementary logarithmic/Cauchy trace argument in the
unchanged N2b proof. At the cut the source parameter has an endpoint, but the
fixed full integral has a local exterior lift; the two source endpoints are
the same geometric point. Formula (1.1) with u approaching P identifies its
trace as zero, uniformly on compact z subsets. The alternative sheet differs
by the full entire B_f period. We use the zero-trace lift only to start the path.

Take w_epsilon on an inward-to-G* short normal segment ending at w*. For
z in D, apply the characteristic formula to the complete V_f with data
g_epsilon(z)=V_f(z,w_epsilon) and h_f(w)=V_f(z0,w):

    V_f(z,w)=h_f(w_epsilon)J((z-z0)(w-w_epsilon))
      +integral_z0^z J((z-zeta)(w-w_epsilon)) g_epsilon'(zeta) d zeta
      +integral_w_epsilon^w J((z-z0)(w-eta)) h_f'(eta) d eta.             (2.3)

The z path lies compactly in D. The first two terms tend to zero: the trace
converges uniformly on compact subsets of D, and the same is true of its z
derivative by the ordinary Cauchy formula on slightly larger compact subsets.
For the last term use integration by parts, which requires only continuous
h_f at the starting endpoint. Its limit is (2.2). Thus (2.1)-(2.2) equal the
complete original V_f on D along the specified w path.

For any compact z set and finite path l, the entire J series and its derivatives
converge uniformly on the compact set of their arguments. Formula (2.2) is
therefore entire in z. Varying the path endpoint in a small disk in G* proves
joint holomorphy. Overlapping path charts agree by their equality for z in D
and the identity theorem in z. This proves the claimed extension without
crossing a source contour with an unproved analytic density.

For completeness, (2.3) follows by differentiating the J series and using
tJ''+J'+kappa J=0. It has the displayed characteristic data. A zero-data
difference obeys the coefficient recurrence
(m+1)(n+1)a_{m+1,n+1}=-kappa a_{mn}, so is zero locally and then along the
chosen paths. This proof does not depend on acceptance of A001. QED.

### Growth, sheets, and scope

For each fixed finite path and compact endpoint chart there are constants C,N
such that

    |Vhat_f(z,w)| <= C(1+|z|)^N exp(C sqrt(1+|z|)).                      (2.4)

This follows directly from the factorial-squared J series in (2.2); for example
|J(t)| <= exp(2 sqrt(kappa |t|)), and J' has the same type of majorant.
The constants depend on the actual path and data; there is no uniform bound
over unbounded winding or endpoints. A deck increment 2pi i m in the w log
adds (im/2) B_f, with the sign fixed by the source formula. Since B_f is entire,
it does not affect entire extendibility in z, but does affect values and zeros.
The analogous U_f^{ei} extends entirely in w, with the opposite source-face
jump and its own actual matching. No positive mass is replaced by a source arc.

The conclusion uses the original interior zero identity essentially. An
arbitrary smooth source with the same displayed layer kernel does not have
the zero characteristic datum used in (2.3). It also does not assert that
Vhat_f is the original ee branch after crossing z=Gamma. The full arc defect
in section 3 is precisely their difference on the contact face.

### The reference is not freely prescribed: exact density reconstruction

The new continuation is only in z. It does not make the one-variable datum
h_f analytic through its w-source boundary. Indeed that datum still records
the complete original density. On the fixed source-cut boundary lift, (1.1)
at z0 gives

    h_f(bar(gamma(u)))=(i/2) integral_u^P
           J((z0-gamma(s))(bar(gamma(u))-bar(gamma(s)))) f(s) ds.

Differentiate this true boundary trace, keeping its full kernel. Since the
endpoint kernel is one,

    f(u)=2i bar(tau(u)) h_f'(bar(gamma(u)))
       +bar(tau(u)) integral_u^P partial_w J_s(z0,bar(gamma(u))) f(s) ds. (2.5)

For the FIXED original smooth geometry this is a genuine backwards Volterra
equation. Its continuous kernel is bounded by M on the compact triangle. The
r-th iterate is bounded by M^r P^r/r!, so the Neumann series gives uniqueness
and reconstruction from the full actual boundary datum. No resonant mode is
discarded. This is a reconstruction statement, not an independent source
restriction or a new exclusion.

In the free-boundary contact problem the geometry is not an analytic given
coefficient, and h_f's trace at bar(gamma(u)) is not supplied by its values
near the remote exterior contact c through any already proved continuation.
Thus (2.5) locates the information that has NOT become analytic: it lies at
the transverse characteristic source boundary. Treating the two reference
fields as freely adjustable analytic right sides would lose this relation.

## 3. Continued reference in the complete local equations

Work at the same regular mixed collar b=gamma(t), w=g(t)=phi(gamma(t)), with
actual fixed integer n. Put

    F_f(t;z,w)=Vhat_f(z,w)-(i/2)A_f(t;z,w)+(in/2)B_f(z,w),
    P_f=partial_z F_f,      Q_f=partial_w F_f,

where partial derivatives hold t fixed. The reference and every F_f(t;.,.)
are now holomorphic on a full bidisk about the contact, for each fixed real t.
Their dependence on the moving t is still through the actual gamma and f.
The complete two-phase equations are

    F_q(t;b,g)=F_barq(t;b,g)=0,
    tau P_f+g' Q_f+i f/2=0,                    tau=gamma'(t),            (3.1)
    partial_t F_f(t;z,w)=(i/2)J((z-b)(w-bar b)) f(t).                   (3.2)

At z=b, J=1, giving (3.1). All of the regular kernel, whole-wall n terms and
fixed-cut reference remain. Formula (3.2) is an exact evolution of analytic
functions of two field variables, not a scalar analytic ODE in the boundary
parameter. In particular, it still contains bar(b) and the actual density.

Taking the conjugate of the q equation and using f_barq=bar(q) gives

    tau P_barq+bar(tau) overline(P_q)
        +g' Q_barq+bar(g') overline(Q_q)=0.                            (3.3)

Here the bars are ordinary conjugates of values in this equation; they do not
identify the reflected field with conjugation at the mixed point. For d!=0,
(3.3) gives B001's unique real solution for g', while (3.1) retains its complex
residual. The complete coupled system and its coverage are analyzed next.

The physical zero wall does not add a second independent boundary equation
after this source identity has been imposed. On its matching physical lift,
the w jump and U^{ii}=0 give, writing X_f=Vhat_f and Y_f for the symmetric
entire-in-w reference constructed from U_f^{ei},

    X_f(b,bar b)=(i/2)A_f(t;b,bar b),
    Y_f(b,bar b)=-(i/2)A_f(t;b,bar b),                               (3.4)

as traces; hence U_f^{ee}(b,bar b)=0. With the mixed chart's integer n retained
instead, its expression F_f(t;b,bar b) would be (i n/2) B_f(b,bar b), subject
to the specified transport to that physical point. It need not be zero.
Thus adding a zero wall condition on the mixed sheet without transporting
its actual integer would manufacture an extra equation. Formula (3.4) is
the legitimate physical condition already encoded by the full source.

## 4. Exact rank, compatibility, and the unpaid analytic-regularity implication

Put A=Q_q, B=Q_barq and C=-tau P_barq-bar(tau) overline(P_q), evaluated at the
actual (t,b,g). Equation (3.3) is

    B g' + overline(A) overline(g') = C.                               (4.1)

Its real determinant is d=|B|^2-|A|^2. If d!=0, the unique solution is

    g' = Psi = [overline(B) C-overline(A) overline(C)]/d.               (4.2)

The remaining equation is the COMPLEX residual

    R_q=tau P_q+Q_q Psi+i q/2=0.                                    (4.3)

Given one common zero, (4.1)-(4.3) preserve both zero equations. Equation
(4.2) alone preserves only the conjugacy combination, exactly as B001 notes.
On the actual collar (4.3) already holds; treating it as a new independent
constraint after deriving it from the two zeros is circular.

If d=0 and (A,B) is nonzero, the real rank is one and consistency requires
overline(B) C-overline(A) overline(C)=0. One real velocity remains free. If
A=B=0, consistency requires C=0 and (3.1) must still be imposed separately.
No rank-degenerate set is deleted. The zero set of |B/A|^2-1 is not the zero
set of a holomorphic function, so the old nonconstant ratio theorem does not
make it original-mu null. The inherited finite-order source phase result also
does not control its mismatch with this ratio on a positive-measure set.

There are two distinct determinants here. The complex gradient determinant of
the frozen-t analytic fields is

    P_q Q_barq-P_barq Q_q = -i Delta/(2 tau),
    Delta=q Q_barq-bar(q) Q_q,                                       (4.4)

by (3.1). Thus Delta!=0 makes the two frozen-t equations transverse in the
two complex field variables. It does not make the REAL parameter dependence
of the frozen fields analytic. Formula (3.2) supplies that dependence exactly.
This separates a genuine complex implicit-function theorem from the missing
analytic evolution theorem.

For an explicit way to retain the remainder, fix t0 in the actual collar and
let R_f(z,w)=F_f(t0;z,w), which is holomorphic on a full contact bidisk by
section 2. Then the complete equations are equivalently

    0=R_f(b(t),g(t))
      +(i/2) integral_t0^t
          J((b(t)-b(s))(g(t)-bar(b(s)))) f(s) ds,                     (4.5)
    f_barq=bar(f_q),       b'=tau,       |tau|=1,
    g(t)=phi(b(t)),        phi holomorphic on the actual exterior collar.

The entire whole-wall term and the original fixed reference are in R_f; they
were not reset when t0 was chosen. Equation (4.5) is a local integral identity
with the original source histories, not a new source cut. In particular it
does not authorize moving P while leaving V unchanged.

One can see the principal cancellation without losing the remainder. With
K(t,s)=J((b(t)-b(s))(g(t)-bar(b(s)))), conjugate the q equation and add the
bar(q) equation to obtain

    0=R_barq(b,g)+overline(R_q(b,g))
       +(i/2) integral_t0^t [K(t,s)-overline(K(t,s))] bar(q(s)) ds.     (4.6)

At s=t, K=1 and the endpoint density cancels. But K-overline(K) is generally
nonzero for s<t at an off-physical mixed point. Its first-order expansion near
s=t is

    K(t,s)-overline(K(t,s))
      =-kappa (t-s) [tau(t)(g(t)-bar(b(t)))
             -bar(tau(t))(bar(g(t))-b(t))]+O((t-s)^2).                (4.7)

This is the full kernel's first Taylor term, used only to display the surviving
remainder; equation (4.6), not a truncation of it, is the equation retained.
The remainder is one integration order smoother at its endpoint, but it is
not zero and is not an analytic function of t merely because J is entire.
Its derivatives contain the actual smooth b, q and their derivatives.

This identifies the exact analytic-regularity problem after the new source
input is used. A proof would need an analytic regularity theorem for (4.5)
with the exterior holomorphic-graph constraint, the original density
realization and all of (4.6), then a proof of coverage or a treatment of
Delta=0/d=0. Neither the algebraic implicit-function theorem at fixed t nor
the old elliptic principal block proves that theorem. We do not assert the
stronger theorem false; we have not proved it. No smooth ODE is relabelled
analytic. A001's abstract example did not have this source identity, so it is
also not a counterexample to this sharpened system.

### Abstract test of the fixed-parameter implicit-function shortcut

This test is nonphysical and has no scattering source or incident experiment.
It refutes only the inference that a smooth family of transverse, entire
Helmholtz equations must have an analytic moving root. Let a(t)=0 for t<=0
and a(t)=exp(-1/t^2) for t>0, fix c, and put Z=z-a(t), W=w-c. Define

    K_1(v)=sum_{j>=0} (-kappa)^j v^j/[j!(j+1)!],
    H_1(t;z,w)=Z K_1(ZW),       H_2(t;z,w)=W K_1(ZW).                 (4.8)

The series gives vK_1''+2K_1'+kappa K_1=0; direct differentiation therefore
gives (partial_z partial_w+kappa)H_j=0. For every fixed t these fields are
entire. Their common root (a(t),c) is transverse: the complex Jacobian there
is the identity, since K_1(0)=1. Their unique nearby moving root is nevertheless
not analytic in t. This proves exactly why (4.4) alone cannot be used as an
analytic-parameter implicit-function theorem. The example has neither the
original density conjugacy nor (4.5)'s physical realization and says nothing
against a stronger regularity theorem using those missing conditions.

## 5. A different source-specific attack: exact characteristic splitting

This section uses the complete interior identity and the actual two sources,
not another principal-symbol calculation. For each phase let

    X_f = entire-in-z extension of U_f^{ie},
    Y_f = entire-in-w extension of U_f^{ei},

with the fixed cut and ii-compatible initial logs used in section 2. The
letters X_f,Y_f here denote fields, not the open global target X2.

### Theorem 5.1 — complete additive splitting

On the product of the individual logarithmic covers of G and G*, refining
the actual total-log lift and with its matching physical initial value,

    U_f^{ee}(z,w)=X_f(z,w)+Y_f(z,w).                                  (5.1)

Here X_f is holomorphic on C x the cover of G*, and Y_f on the cover of G x C.
Each component retains its actual monodromy. In particular a loop in w adds
im B_f/2 to X_f, and a loop in z adds im B_f/2 to Y_f. Their sum has the
original total logarithmic increment. The SUM descends to the original
total-log cover. Its components separately need the indicated refinement:
changing a refinement while preserving the total integer changes X_f and
Y_f by opposite entire multiples of i B_f/2. An actual chosen path determines
the refinement used in the calculation; no integer is selected to enforce
a zero. In particular this is not a pair of single-valued fields on the
unlifted product when the original period is nonzero. All assertions about
local singularities and the entire transition are unchanged by a compatible
refinement, because its differences are entire.

### Proof

Take a source subarc away from the cut. For z=b=gamma(t) and w in D*, the
unchanged fixed-end jump gives

    U_f^{ei}(b,w)=-(i/2)A_f(t;b,w).                                   (5.2)

The construction symmetric to (2.2) for Y_f has smooth z traces, locally
uniformly on compact sets of its entire w coordinate. One way to check this
without assuming an analytic boundary is to use its characteristic integral
with a fixed interior w0. Its data are the smooth one-sided trace of
U_f^{ei}(z,w0); its kernel is entire and the endpoint path is finite. Formula
(5.2), initially for w in D*, therefore identifies the entire w trace of
Y_f(b,w) with -(i/2)A_f(t;b,w) for ALL w.

The full exterior jump consequently reads

    U_f^{ee}(b,w)=X_f(b,w)+Y_f(b,w), w in G*.                         (5.3)

For fixed w in a small exterior disk, subtract the right side of (5.1) from
the left. The difference is holomorphic in the exterior z half-chart,
continuous to its smooth boundary arc, and zero there by (5.3). Extend it by
zero to the interior half-chart. Integrals around small triangles vanish by
splitting at the smooth arc and taking a limiting offset; the trace terms
cancel. Morera's theorem makes the extension holomorphic, hence identically
zero. Thus (5.1) holds on an open exterior product and then throughout the
connected actual cover. The log increments follow from the original source
formula and H_f=-B_f. QED.

The direct algebraic reconstruction is also visible in (2.d): its two terms
sum to C_f+Z_f^e+W_f^e, exactly the original full exterior source. The boundary
proof above independently checks the source-face and sheet matching. Neither
proof identifies a mixed reference with the physical exterior field.

The proof has not exchanged a divergent sourcewise interior cylindrical-mode
series. R005 A006's obstruction to that exchange remains valid. Only compact
path integrals of the entire J kernel were used, after the complete source
field and its interior zero were identified.

### Original plane information in the two components

Section 2 gives square-root exponential growth of X_f in z on each fixed
finite w path; symmetrically Y_f has that growth in w on each fixed finite z
path. The original compact-source estimate for U_f^{ee}-p_f, including E and
the full logarithm, has the same growth when the other coordinate is fixed
away from its source. Combining that estimate with (5.1) yields

    Y_q(z,w)=exp(lambda z+eta w)+O((1+|z|)^N exp(C sqrt(1+|z|))),
    Y_barq(z,w)=exp(-lambda z-eta w)+O((1+|z|)^N exp(C sqrt(1+|z|))),      (5.4)

as z tends to infinity on a fixed sector and fixed sheet, w fixed in G*.
Likewise, with z fixed in G,

    X_q(z,w)=exp(lambda z+eta w)+O((1+|w|)^N exp(C sqrt(1+|w|))),
    X_barq(z,w)=exp(-lambda z-eta w)+O((1+|w|)^N exp(C sqrt(1+|w|))).      (5.5)

Every coefficient of the displayed plane is the original one; no normalized
or adjustable incident factor has been introduced. Log factors can be
absorbed in the polynomial, and no assertion is uniform over all sheet turns.

Equations (5.4)-(5.5) prove constant linear independence of the two X phases
and separately of the two Y phases. For example, a relation a X_q+b X_barq=0
first gives a=0 on a ray where Re(eta w) tends to +infinity linearly, since
the first plane dominates all square-root exponential errors. The opposite
ray gives b=0. The same argument applies to Y with lambda z. These are
statements about the original source fields, not a free-density model.

They do not give a sign for a mixed pairing, a nonvanishing pointwise Delta,
or a bound for the rank-degenerate set. The incoming and outgoing roles of
the two physical phases are not interchanged.

## 6. Two original walls: the transition between their splittings is entire

Now keep the actual distinct sources q_- on Gamma_- and q_+ on Gamma_+.
The original full interior identities are S_-q_-=p in D_- and S_+q_+=p in D_+.
On the physical annulus U_-=S_+q_+-S_-q_-, while U_-=U_+ on G_+.
No statement equates q_- and q_+. Distributionally,

    (Delta+k^2)(U_- 1_A)=q_- delta_Gamma- -q_+ delta_Gamma+,            (6.1)

with the actual annular Cauchy traces. This retains the full annular eigenspace.
It is the source-realization constraint, not an inverse at a nonresonant k.

For each phase construct X_{-,f},Y_{-,f} and X_{+,f},Y_{+,f} as in section 5
using each wall's own fixed source cut. Match their sums on the actual common
physical exterior lift. The original far-field equality gives B_{-,f}=B_{+,f}
as entire functions. The proof is the full J/angular source representation,
followed by the physical-open-set identity theorem; it identifies whole-wall
periods only. This was also checked in frozen A001 section 2.

### Theorem 6.1 — entire transition

There is a determined entire Helmholtz field K_f on C^2 such that, initially
on the actual common exterior domains,

    X_{-,f}-X_{+,f}=K_f,
    Y_{-,f}-Y_{+,f}=-K_f.                                            (6.2)

The transition is not asserted zero. It depends on the chosen fixed cuts and
their actual matched initial lifts; a cut change changes the reference fields
by the prescribed entire arc/period terms. It cannot be chosen to cancel a
contact residual.

### Proof

The first difference in (6.2) is holomorphic on C x G_+*. Its individual w
periods cancel because B_-=B_+, so it descends from the cover. The negative
second difference is holomorphic on G_+ x C and similarly descends in z.
The two differences agree on G_+ x G_+* by (5.1) and the original equality
U_-=U_+ on that common lift. Thus they glue on

    (C x G_+*) union (G_+ x C).                                     (6.3)

Here is a direct extension argument, avoiding an unproved global filling of S.
Choose R with the closed conjugate outer material inside |eta|<R. On |w|<R
define

    K_f(z,w)=(1/(2 pi i)) integral_|eta|=R
                 [X_{-,f}(z,eta)-X_{+,f}(z,eta)]/(eta-w) d eta.       (6.4)

This is entire in z and holomorphic for |w|<R. For z in G_+, the integrand
equals Y_{+,f}(z,eta)-Y_{-,f}(z,eta), an entire eta function. The Cauchy
formula therefore identifies (6.4) with that second difference. For w in
G_+* with |w|<R, identity in the entire z variable identifies it also with
the first difference. Increasing R gives compatible extensions covering C^2.
Their PDE is inherited on a nonempty open set and then everywhere by
holomorphic uniqueness. QED.

With conjugacy-compatible initial source logs and reflected coordinate paths,
the two phases are coupled, not independent transition data. Define
R^#(z,w)=overline(R(bar(w),bar(z))). Conjugating the original ie source
integral exchanges its two coordinate sides, changes E to E^c and q to bar(q),
and gives X_q^#=Y_barq and Y_q^#=X_barq. Equality on the original mixed
domains and holomorphic uniqueness preserve these relations after the entire
coordinate extensions. Thus

    K_barq=-K_q^#.                                                   (6.5)

A different compatible path refinement must carry its determined entire
period changes through this identity; it cannot discard them. In particular
(6.5) uses the exchanged point (bar(w),bar(z)); it is not pointwise
conjugation at a mixed point and supplies no positive difference of the two
original radiation quantities.

The two coordinate growth estimates for K_f are again of square-root
exponential type, separately on compact sets of the other coordinate. For
one coordinate this follows by applying (6.4) on a fixed exterior circle and
using (2.4); for the other use its symmetric construction. This does not force
K_f=0. The original nonzero entire B_f itself belongs to this growth class and
solves the same PDE. B_q is nonzero because zero far field would make the
outgoing scattered field zero, leaving the nowhere-zero unit plane with zero
trace on an entire sound-soft wall, which is impossible. Thus a growth-only
uniqueness argument for the entire transition would already fail on an
existing original-source entire field. No new scattering example is used.

### What this pays at the actual mixed contact

At any finite z-mixed contact (b,c), c in G_-*, the field X_{-,f} is analytic
on a full bidisk by section 2. Hence the nonextendibility of the actual full
phase in the z direction is exactly the nonextendibility of Y_{-,f} there.
On the common domain, (6.2) says that analytic continuation of Y_{+,f} toward
that contact differs from Y_{-,f} by the entire, already determined K_f.
Adding K_f cannot remove or create a local z singularity.

The outer wall's analytic Cauchy germ therefore identifies a continuation
which inherits the inner characteristic obstruction. It does not by itself
remove the obstruction. This is an exact two-source statement, stronger than
saying abstractly that a contour move might fail. It identifies the complete
component carrying the obstruction and the only entire transition allowed
by the two actual source representations. It still supplies no continuation
of Y_{-,f} across b and no contradiction at a one-sided mixed zero.

No claim that p-S_+q_+ inside D_+ equals U_- was used. The inner and outer
reference components each began from their own true zero interior identity;
their sums were compared only on the common exterior before (6.4) was applied.
The entire extension in (6.4) is an extension of a DIFFERENCE of reference
components, not an extension of U_- or of the original surface S.

## 7. Reproducibility, comparison, and remaining coverage

The proof objects in this file are the reference continuation (2.1)-(2.4),
the complete splitting (5.1), the original opposite-plane asymptotics
(5.4)-(5.5), and the entire two-source transition (6.2). They are author
derivations requiring fresh nonauthor reconstruction. They do not rely on
the pending R1 verdict or on acceptance of A001's contact equivalence.

Relative to R005's symbol/phase papers, the new input is that the COMPLETE
interior source zero supplies an entire-coordinate reference, proved using a
fixed-cut boundary datum. The principal symbol and real-rank algebra are
explicitly inherited/comparison calculations. Relative to R006, no h-forcing
or ambient Green volume is deleted. Relative to A001, the input here is the
source interior identity and its two source-face jumps, not an already
extendible graph. The result pays reference analyticity without assuming
analytic inner geometry or density. It does not pay the moving endpoint.

There is also a useful limit on the novelty claim. The split logarithm
already gives an elementary decomposition into a term entire in w and a
term entire in z, with an entire remainder. Existence of SOME such splitting
is not claimed as a new source exclusion. What sections 2 and 5 prove is that
the SPECIFIED original ie/ei reference fields, normalized by the same fixed
source cut and the zero interior identity, themselves have those continued
domains and give the exact split with the correct jumps. The entire
two-source transition then compares these actual objects. This pays a
specific reference-domain debt; it is not a uniqueness theorem in disguise.

To reproduce the new argument, first match the u->P cut-side lift in (1.1).
Independently check the two Cauchy coefficient bounds in (2.c). The radii
(r,R) and (R,r) range inside the actual cross (2.b) for every finite R, so
their geometric-mean estimate really gives an entire function. Then take
the limit in (2.3) on compact interior z sets before extending z. Check
the endpoint integration by parts and the actual full-wall deck. For (5.1),
identify the entire w trace in (5.2) before using boundary uniqueness. For
(6.2), first cancel the equal entire periods and prove equality on the common
exterior, then use (6.4). These are exact derivations; no numerical certificate
or external theorem is imported. Targeted native/web literature retrieval
found general analytic free-boundary literature, but no theorem from it is
used to close the specific nonlinear endpoint system.

The inherited C conclusion stays exactly mu(Mixed)>0 for the same original
source, normalized S and disk angular mu under hypothetical N2. All local
formulas here apply on its existing regular fixed-sheet collars; no new
positive-measure subset is claimed to contain an arc. No class of its mixed
arrivals has been proved null or excluded. In particular d=0, Delta=0,
critical source points outside the regular localization, other fixed-sheet
charts, corner coexistence, infinity, endpoint/circulation terms, full
resonance and hidden fluid are retained. No compact filling or global finite
degree is inferred from the entirely different extension domain (6.3).

**First unproved arrow:** the complete original endpoint/holomorphic-graph
system (4.5), with its actual two-source realization, is incompatible with
the same-S positive-original-mu mixed witness (or forces a continuation whose
global end accounting actually excludes that witness). Reference analyticity
and the entire transition alone do not prove this arrow.

M, general N2, X2 and CB2D remain open. This is a substantive second-stage
role handoff, not completion or termination of the whole R007 round.

**Terminal verdict: CHECKPOINT.**
