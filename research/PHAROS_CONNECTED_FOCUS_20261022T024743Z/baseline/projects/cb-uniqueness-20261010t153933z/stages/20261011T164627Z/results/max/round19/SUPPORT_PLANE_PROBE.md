# Actual support-plane propagation and the full cap-localization defect

Worker max, controlled round19, stage20261011T164627Z.
Execution backend: PHAROS.
Status: WHOLE AUTHOR DERIVATION / UNVERIFIED. ZERO fact_submit calls.
This is one source-resolved method probe, not a new accepted fact or a proof of N/CB/SC.
All identities below concern the original hypothetical matching pair, except the explicitly
labelled operator-only test in Section 9.

## 1. Original objects, actual regular level, and scope of predecessors

Fix k>0 and d in S^2 before the original strictly nested CB obstacles D_- and D_+
are chosen. Their materials are path connected, their full smooth embedded one-sided
boundaries Gamma_- and Gamma_+ are connected, and their own exteriors are connected.
Assume closure(D_-) is compactly contained in D_+, and their full complex far fields
for the sole coefficient-one incident plane p(X)=exp(ik d.X) agree.

Accepted fact ccec61f8b1a236b2 supplies the actual field U=U_-, smooth on the closed
shell and on every closed region separated from Gamma_-, with

    (Delta+k^2)U=0 in G_-,  U=0 on both complete original walls,
    U=p+s,  s outgoing,  U=U_+ outside D_+.

Put q=partial_nu- U and r=partial_nu+ U, with both normals pointing out of their
materials. Neither density is freely selected. Accepted e1a550f65eb9c368 supplies,
independently of its additional local-divisor assumptions, a nonzero integer phase
period on each nonzero component of the full shell. It is used only in Section 10.
Accepted184062570f94c998 has compact-interior scope and supplies no sign estimate
in this note. The unverified round17 source screen is motivation, not a premise.

Write X=y+t d, with y in d-perp identified isometrically with R^2. Let

    h_- = max_closure(D_-) t,    h_+ = max_closure(D_+) t.

These are finite. If delta=dist(closure(D_-),R^3\D_+)>0 and X_- attains h_-,
then X_-+(delta/2)d belongs to D_+, so h_+>=h_-+delta/2>h_-.

Choose t0 in (h_-,h_+) that is a regular value of t restricted to Gamma_+.
For completeness this choice needs only the following elementary smooth critical-value
argument, not a generic-shape assumption. In a compact surface chart let H be the
height function. At a critical point where some second derivative is nonzero,
one equation partial_i H=0 defines a smooth curve. The critical points on that curve
are critical points of its one-dimensional height restriction. For a C^1 function
on an interval, the image of its zero-derivative set has length zero: cover that set
by the open set where the derivative has absolute value less than epsilon, decompose
into intervals, and bound the sum of image lengths by epsilon times the interval
length. Compact restrictions and a countable cover give the assertion for these curves.
At critical points where the whole Hessian vanishes, squares of side a meeting that
set have height-image length at most omega(a)a^2, with omega(a)->0, by uniform
second-order Taylor remainder. There are O(a^-2) squares in a compact chart.
Their total image length tends to zero. Finitely many compact charts and countably
many curve neighborhoods prove that critical values have measure zero.
Thus a regular t0 exists in the nonempty support gap.

Put z=t-t0 and define the actual slice and cap

    E={y:(y,t0) in D_+},       K=D_+ intersect {t>t0},
    Sigma=Gamma_+ intersect {t>t0},   c=exp(ik t0).

E is a nonempty bounded smooth planar open set, possibly disconnected. Nonemptiness
follows by taking a path in D_+ from a point with height above t0 to a point in D_-.
The height-level regularity makes Gamma_+ transverse to the plane; its intersection
with that plane is the smooth compact boundary of E. Closure(K) is a compact
manifold with corners: at its rim the two defining boundary gradients are independent.
In particular it has finitely many components and a Lipschitz boundary. Each cap
component has a nonempty bottom, since a path in D_+ from it to D_- must cross the
plane before leaving that cap component. No graph, convexity, single-cap, or
connected-slice assumption has been used.

Every point of the entire half-space t>=t0 has positive distance from closure(D_-).
Thus U is an actual homogeneous Helmholtz solution on a neighborhood of that
entire closed half-space. Set

    f(y)=U(y,t0),       g(y)=partial_t U(y,t0).

f and g are smooth and real analytic. Since f=c+O(|y|^-1), f cannot vanish on any
nonempty planar open set: vanishing there would, by analyticity on the connected
plane, imply f=0 everywhere. In particular u=1_E f is nonzero.

The zero trace f|partial E=0 is the actual outer-wall condition. Therefore the zero
extension u belongs to H^1(R^2), has compact support, and its gradient is
1_E grad_y f. One direct justification is a boundary-distance cutoff eta_a:
eta_a=0 within distance a of partial E, eta_a=1 beyond2a and |grad eta_a|<=C/a.
Since |f|<=C dist(y,partial E), eta_a f ->1_E f in H^1. The strip where they
differ has area O(a). A subsequent interior mollification supplies smooth compact
approximants. We will not replace f itself by an L^2 trace.

## 2. Complete physical source representation, without an inverse

Let Phi_k(X)=exp(ik|X|)/(4pi|X|), so (Delta+k^2)Phi_k=-delta_0.
Green's second identity on a large ball minus closure(D_-) gives, for a fluid
observation point, the large-sphere Green integral minus the complete inner
single layer. The plane part of the sphere integral is p. For the scattered
part, the leading outgoing terms cancel in the Wronskian and the remainder
integral tends to zero, using the actual outgoing expansion and its radial derivative.
The same identity for an observation point inside D_- has no delta contribution.
Consequently

    U(X)=p(X)-L_-(X) in G_-,
    L_-(X)=integral_Gamma- Phi_k(X-Z) q(Z)dS_Z,
    L_-(X)=p(X) in D_-.

Applying the same identity to the outer obstacle, and using the matching field
to identify its actual exterior derivative with r, gives

    L_+(X)=integral_Gamma+ Phi_k(X-Z) r(Z)dS_Z=p(X) in D_+.

Thus U=L_+-L_- in the full shell. All sources on both complete original walls
remain. No real-frequency layer inverse or resonance exclusion enters.

At the support plane these formulas give

    f(y)=c-integral_Gamma- Phi_k((y,t0)-Z) q(Z)dS_Z,                 (2.1)
    g(y)=ikc-integral_Gamma- partial_t Phi_k((y,t0)-Z) q(Z)dS_Z.   (2.2)

The positive gap to Gamma_- justifies all local derivatives. These are the only
physical plane data used in the propagation formulas below.

## 3. All modes, grazing, and the actual non-L2 trace space

Use the horizontal Fourier convention

    hat v(xi)=integral_R2 exp(-iy.xi)v(y)dy,
    v(y)=(2pi)^-2 integral_R2 exp(iy.xi)hat v(xi)dxi.

Define beta(xi)=sqrt(k^2-|xi|^2), positive real for |xi|<k and positive imaginary
for |xi|>k. At |xi|=k it is zero. Write alpha=sqrt(|xi|^2-k^2) on |xi|>k.
For Z on Gamma_-, write Z=(Z_y,Z_t), and put

    Q_-(xi)=integral_Gamma- q(Z) exp[-i xi.Z_y+i beta(xi)(t0-Z_t)]dS_Z,
    a(xi)=-i Q_-(xi)/(2 beta(xi)),  |xi|!=k.                    (3.1)

The Fourier transform of the actual scattered trace s0=f-c is the locally
integrable function a, interpreted by its integrable limit at the grazing circle.
The full actual representation, for every z>=0, is

    U(y,t0+z)=c exp(ikz)
           +(2pi)^-2 integral_R2 exp[iy.xi+i beta(xi)z] a(xi)dxi, (3.2)

and in tempered distributions

    hat f=(2pi)^2 c delta_0+a,       hat g=(2pi)^2 ikc delta_0+Q_-/2.  (3.3)

Here is a derivation with an explicit valid limiting procedure. Replace k in
Phi_k by k+i epsilon, epsilon>0, keeping the fixed density q. Horizontal Fourier
transformation of its distributional equation yields

    (partial_z^2+beta_epsilon^2)hat Phi=-delta_0(z),
    beta_epsilon=sqrt((k+i epsilon)^2-|xi|^2), Im beta_epsilon>0.

Decay at both ends of the z-axis and the derivative jump -1 give

    hat Phi(xi,z)=i exp(i beta_epsilon |z|)/(2 beta_epsilon).

Passing epsilon to zero proves the real-frequency Weyl formula. In the present
application t0-Z_t>=t0-h_->0. Near the grazing circle the absolute integrand is
bounded by C ||xi|-k|^-1/2, which is integrable in R^2. At large |xi| it is
bounded by C exp[-(t0-h_-)alpha]/alpha. Multiplication by any horizontal
polynomial, and any fixed number of vertical beta factors, retains integrability.
These bounds justify the limit, source Fubini, and differentiation at z>=0.
The complex frequency is a kernel regularization only; no new physical incident
field or changed-frequency measurement is introduced.

In particular a belongs to L^1(R^2), while a need not belong to L^2: a nonzero
grazing numerator gives the familiar logarithmic L^2 divergence. s0=O(|y|^-1)
and its fixed-height vertical derivative is O(|y|^-2), the latter also following
directly by differentiating the separated compact source. Thus s0 belongs to

    {v: integral (1+|y|^2)^(-sigma)|v|^2dy<infinity} for every sigma>0,

while the full f is in that weighted space for sigma>1. We claim no unweighted
L^2 property of either the coefficient-one plane or the general scattered trace.
The Fourier formula is stronger than a formal product of distributions: its
spectrum is exactly the delta at0 plus an L^1 density.

Every propagating mode |xi|<k has factor exp(i beta z); every evanescent mode
|xi|>k has factor exp(-alpha z). At grazing the propagation multiplier tends
to1, and the derivative multiplier tends to0. The density a can be singular
there, while i beta a=Q_-/2 has a continuous limit. No delta supported on the
grazing circle or independently chosen z-linear grazing solution is inserted.
Those terms do not arise from the actual source formula. This avoids inferring a
radiation condition merely by selecting one root of an arbitrary tempered ODE.

For the actual trace define the upward Dirichlet-to-Neumann action

    T f=F_y^-1(i beta hat f)=g.                                  (3.4)

The action is defined by (3.3), not by multiplying an arbitrary distribution
by a nonsmooth symbol. On H^1(R^2), T:H^1->L^2 is the Fourier multiplier i beta.
Set B and A to be the real self-adjoint multipliers

    b(xi)=sqrt(k^2-|xi|^2) 1_(|xi|<k),
    a_ev(xi)=sqrt(|xi|^2-k^2) 1_(|xi|>k).

Then T=iB-A. The names a and a_ev distinguish the actual trace spectrum from
the evanescent multiplier. Bc=kc, Ac=0. Both B s0 and A s0 belong to L^2:
their Fourier densities b a and a_ev a are bounded at grazing and decay at
infinity. Hence all localized pairings used below are well defined.

## 4. What whole-plane positivity actually says

For v in H^1(R^2),

    Im integral_R2 bar v T v
       =(2pi)^-2 integral_(|xi|<k) beta |hat v|^2 dxi
       =: Q(v)>=0.                                            (4.1)

The evanescent self term is real and negative in integral bar v T v; it has
not been deleted from T. If v is nonzero and compactly supported, Q(v)>0.
Indeed zero would make its continuous Fourier transform zero on the open
frequency disk. The Fourier transform of a compactly supported L^1 function
is real analytic (differentiate its power series under the compact integral);
analytic continuation and Fourier uniqueness then give v=0.

There is also an actual finite scattered-flux formula, even when s0 is not L^2:

    integral_R2 Im(bar s0 partial_t s0)
       =(2pi)^-2 integral_(|xi|<k) beta |a|^2 dxi
       =k/(16pi^2) integral_(theta.d>0)|F_far(theta)|^2 dS_theta. (4.2)

The physical integral is absolutely convergent because its integrand is
O(|y|^-3). To justify Parseval, use the complex-frequency source regularization
from Section3. For epsilon>0 its traces are in L^2 and give
(2pi)^-2 integral Re(beta_epsilon)|a_epsilon|^2. Near grazing this integrand
is bounded by C ||xi|-k|^-1/2; the high-frequency part decays exponentially.
The physical product has a uniform integrable O(|y|^-3) bound. Dominated
convergence proves (4.2). For its last equality use the COMPLETE inner-source
far field

    F_far(theta)=-integral_Gamma- exp(-ik theta.Z)q(Z)dS_Z,

theta=(xi+beta d)/k on the upper hemisphere, and dxi=k beta dS_theta.
This calculation contains all original inner-source radiation.

We do not square the delta in (3.3), assign the infinite incident plane a finite
unweighted flux, or assert convergence of a sharp-cutoff finite part of the total
plane current. None is needed. Equation(4.1) will be applied only to the actual
compact slice u, not to f.

## 5. Exact cap flux and complete nonlocal split

The current J=Im(bar U grad U) satisfies div J=0. On Sigma it is zero because
U=0 there, including points with r=0. On the bottom the cap's outward normal
is -d. The divergence theorem on the actual Lipschitz cap therefore gives

    integral_E Im(bar f g)dy=0.                                (5.1)

There is no missing top plane: the rest of the boundary is exactly Sigma.
The corner rim has surface measure zero. The same identity holds on each cap
component with its whole bottom slice, which may itself have several components.

Let u=1_E f and v=f-u. Define T v=T f-T u. This is a legitimate locally L^2
function; its constant part is ikc and its remainder is in L^2.
The full localization identity is

    0=Q(u)+X_E,       X_E=Im integral_R2 bar u T v,              (5.2)
    Q(u)>0,           X_E=-Q(u)<0.                             (5.3)

These are necessary identities under the hypothetical original pair.
In particular the original cap does not justify deleting the complementary
plane trace. Positivity of its compact self term forces a negative mixed term.

Every spectral contribution to that mixed term is explicit. With uhat=hat u,
v=c+(s0-u), and the conventions of Section3,

    X_E = k Re[c conjugate(uhat(0))]
       +(2pi)^-2 Re integral_(|xi|<k)
                          beta conjugate(uhat)(a-uhat) dxi
       -(2pi)^-2 Im integral_(|xi|>k)
                          alpha conjugate(uhat)(a-uhat) dxi.   (5.4)

The final term is the evanescent CROSS contribution. Its self part is real,
but its actual cross part has no such reason to vanish. All three terms are
finite: uhat is an H^1 Fourier function, b a and a_ev a are L^2, and u is
compactly supported. The plane contribution has its actual coefficient c;
it is not absorbed into an auxiliary L^2 spectrum.

For a smooth cutoff eta_a as in Section1, put u_a=eta_a f. Exact algebra gives

    Im integral bar u_a T f=Q(u_a)+Im integral bar u_a T(f-u_a).

The left side tends to(5.1), and H^1 convergence u_a->u gives the two limits
in(5.2). This supplies a smoothing justification without claiming that the
cutoff field solves the homogeneous equation.

An optional spatial version shows exactly which nonlocal kernel is involved.
Off the diagonal, the kernel of T is

    tau_k(w)=exp(ik|w|)(1-ik|w|)/(2pi |w|^3).                  (5.5)

It follows by differentiating at z=0 the half-space Poisson kernel

    P_z(w)=-2partial_z Phi_k(w,z)
          =z exp(ik sqrt(|w|^2+z^2))
             (1-ik sqrt(|w|^2+z^2))/(2pi (|w|^2+z^2)^(3/2)).
                                                                    (5.6)

The complementary-plane integral in(5.2) can be written with tau_(k+i epsilon)
and then epsilon down to0. At infinity this is an Abel prescription for the
constant plane; the source part is absolutely integrable there. At a rim,
f vanishes on both sides at least linearly. Locally the absolute cross integrand
is bounded by C ab/(s^2+(a+b)^2)^(3/2), where a,b are the two normal distances
and s the tangential difference. Integration in s bounds it by C ab/(a+b)^2,
which is integrable in a,b. Thus this prescription retains the true edge limit.
Equivalently, multiplier convergence T_epsilon u->Tu in L^2 and
T_epsilon s0->T s0 locally, together with T_epsilon c=i(k+i epsilon)c,
proves the same Abel limit. No principal-value diagonal term is silently dropped:
the two arguments have disjoint interiors, and the edge limit has just been specified.

## 6. The original outer-wall source created by zero extension

Define W=1_K U in the open half-space H={t>t0}, and let W=0 outside K within H.
Because U=0 on Sigma, W belongs locally to H^1(H). Its first derivative is
1_K grad U. Green's formula against a compact test in H gives the exact source

    (Delta+k^2)W=-r delta_Sigma in H.                           (6.1)

There is no double-layer term on Sigma because its value trace is zero.
The bottom lies on the boundary of H; its Dirichlet trace is the nonzero u.
The source r delta_Sigma is part of the original outer conormal density.
Erasing it would replace the physical cap by a different problem.

For Z=(Z_y,t0+a), a>0, write Z*=(Z_y,t0-a), and let

    G_H(X,Z)=Phi_k(X-Z)-Phi_k(X-Z*).

It has L_X G_H=-delta_Z in H and zero bottom trace. Green's formula on K,
with bottom normal -d, yields for X in H away from Sigma

    W(X)=P_(t-t0)*u(y)+integral_Sigma G_H(X,Z) r(Z)dS_Z.         (6.2)

For X in K it is the usual interior Green formula; for X outside closure(K)
the same formula with no delta point gives zero. Continuity gives the remaining
value traces. This derivation needs no uniqueness theorem for arbitrary
non-L2 half-space boundary data.

Taking its upward derivative at the bottom gives, in L^2(R^2),

    1_E g = T u + H_r,                                        (6.3)

where H_r is the actual source trace of the second term. Away from the rim,

    H_r(y)=integral_Sigma P_(Z_t-t0)(y-Z_y) r(Z)dS_Z.           (6.4)

Here is the trace-limit justification at all pieces of the rim. Since U=0 on
Gamma_+, the weak derivative of 1_(D_+)U in the half-space is
1_(D_+)partial_t U, without a wall delta in that first derivative. Its slices
converge in L^2 to1_E g as z decreases to0: U and its derivative are bounded
on the fixed compact cap neighborhood, and the characteristic slices converge
almost everywhere away from the measure-zero regular rim. On the Poisson term,
partial_z(P_z*u)=F^-1(i beta exp(i beta z)uhat) tends toTu in L^2 because
u is in H^1 and |exp(i beta z)|<=1. Hence the source derivative has the
L^2 limit H_r=1_E g-Tu. Formula(6.4) follows by ordinary differentiation at
points a positive distance from the rim; the L^2 trace determines its rim limit.
One may pair first away from the rim and exhaust; Cauchy--Schwarz gives the limit.
No uniform classical derivative bound at the rim is assumed.

Consequently the EXACT same localization remainder has the original-source form

    X_E=M_E:=Im integral_R2 bar u H_r=-Q(u)<0.                 (6.5)

On E, (6.3) and g=Tf give H_r=T(f-u); outside E, H_r=-Tu.
Only the first equality is needed in the pairing, since u=0 outside E.

Expanding the actual bottom data in this pairing gives the explicit mixed source

    M_E=Im integral_E [
            conjugate(c)
             -integral_Gamma- conjugate(Phi_k((y,t0)-Z))
                                     conjugate(q(Z))dS_Z ]
            [integral_Sigma P_(Z'_t-t0)(y-Z'_y)r(Z')dS_Z'] dy. (6.6)

The trace prescription of(6.4) applies to this formula. It contains a plane--outer
term and a full-inner-source--outer-cap term. The outer density is the restriction
of the original r, not a selected load; the rest of Gamma_+ still occurs in the
complete equality L_+=p in Section2. No lower wall source has been erased or
replaced by a freely prescribed plane density.

## 7. Outer-source Fourier identity, including all evanescent and grazing terms

Define the actual cap-source functions

    R_Sigma(xi)=integral_Sigma exp[-i xi.Z_y+i beta(Z_t-t0)]r(Z)dS_Z,
    C_Sigma(xi)=integral_Sigma exp(-i xi.Z_y)
                                  cos[beta(Z_t-t0)]r(Z)dS_Z,
    S_Sigma(xi)=integral_Sigma exp(-i xi.Z_y)
                             sin[beta(Z_t-t0)]/beta r(Z)dS_Z.  (7.1)

The sine quotient is a at beta=0, where a=Z_t-t0. For |xi|>k it is
sinh(alpha a)/alpha; the cosine is cosh(alpha a). These possibly growing
terms are retained, not discarded by an upper propagating frequency cutoff.

The Fourier transform of(6.4), understood by its L^2 trace, is R_Sigma.
To see this without an unproved edge interchange, Fourier transform(6.2) at
positive z in distributions and then use its established L^2 derivative limit.
For each bounded xi set, dominated convergence over compact Sigma gives the
displayed R_Sigma. Since the limit is L^2, it identifies the same Fourier
function globally.

For z>h_+-t0 the cap field W is identically zero. In that region, Fourier
transformation of G_H gives

    hat G_H(xi,z;Z)
      =exp(-i xi.Z_y) exp(i beta z) sin(beta a)/beta.

Thus the compact-support cancellation of the original zero-extended cap is

    uhat=-S_Sigma,                                          (7.2)
    R_Sigma=C_Sigma-i beta uhat,
    hat(1_E g)=C_Sigma.                                    (7.3)

For fixed xi these expressions are continuous through grazing, using the
sine quotient. The cancellations in(7.2) include the exponentially growing
sinh terms at large evanescent frequency. They are constraints on the actual
r; we do not bound individual terms by pretending those cancellations absent.

The full mixed identity is therefore

    M_E=(2pi)^-2 Im integral_R2 conjugate(uhat)R_Sigma dxi
       =-Q(u).                                             (7.4)

Both uhat and R_Sigma are L^2, so this is an ordinary Fourier pairing.
Its propagating and evanescent pieces may be written separately:

    M_prop=(2pi)^-2 integral_(|xi|<k)
                         [Im(conjugate(uhat)C_Sigma)-beta|uhat|^2],
    M_ev=(2pi)^-2 integral_(|xi|>k)
                          Im(conjugate(uhat)C_Sigma),
    M_E=M_prop+M_ev.                                        (7.5)

For evanescent beta=i alpha, R_Sigma=C_Sigma+alpha uhat, whose last term
has real self pairing. The evanescent MIXED pairing with C_Sigma remains.
By(7.3) the sum of the C_Sigma pairings is exactly the zero bottom current,
not a new positive quantity. This is an explicit check that the source
relation and angular spectrum reproduce(5.1) rather than sign its restriction.

For an individual cap component, replace K,Sigma,E by that component and its
full wall/bottom pieces. All proofs and formulas hold. In the corresponding
v=f-u, every other cap's bottom remains in the complement. Mutual cap
couplings are not lost by assuming a single cap.

## 8. The two attempted original-pair positivity estimates

Attempt A was to deduce positive bottom current from the upward spectrum.
The correct equation is(5.2), with Q(u)>0 AND the nonzero mixed term X_E.
Equation(5.4) identifies the plane, propagating and evanescent cross terms.
No norm of the exterior trace is bounded by the compact self norm through
this algebra; indeed the plane is not even in that unweighted norm.

Attempt B was to use the complete outer zero trace to turn the cutoff into
a source-free upward solution. Equation(6.1) is the missing source, and
(6.6) is its exact original-pair pairing. The resulting full source identity
is(6.5), not M_E>=0. Passing through the all-mode source formulas(7.2)-(7.5)
does not improve the sign: the cap conormal data precisely restore the
same cancellation.

A new sufficient original-pair estimate would be, for at least one actual regular
t0 in the support gap (or one actual cap component),

    M_E > -Q(u).                                           (SP)

The stronger M_E>=0 would also suffice since Q(u)>0. SP would contradict the
necessary equality(6.5). It has NOT been proved. Merely asserting SP after
writing(6.5) renames the gap. None of the accepted facts cited here supplies a
bound on the mixed double-source term(6.6) that yields SP.

This does not prove that every future source-sensitive use of the half-space
is impossible. It identifies and retains the specific term unpaid by global
Fourier positivity and by source-free cutoff propagation.

## 9. A minimal operator-only falsification of automatic localization

This paragraph tests only the universal implication
"Im<Tw,w>>=0 on the whole plane forces its flux localized to E to be nonnegative".
It is NOT a new physical field, obstacle, incidence, actual q/r, or counterpair.
E and k can be kept fixed; no parameter/mode/geometry search is involved.

Take any nonzero real a0 in C_c^infinity(E). Let B be the same multiplier as above.
B a0 is real analytic because its Fourier transform has compact frequency support.
It is nonzero: otherwise hat a0 vanishes on the open frequency disk and hence
a0=0. Therefore B a0 cannot vanish on the nonempty open exterior of closure(E).
Choose a nonnegative smooth bump psi supported in a small exterior open patch
where B a0 is nonzero, and put

    b0=-M psi B a0, M>0,      w=a0+b0.

These are real smooth compactly supported functions with disjoint interior
supports. Self-adjointness of B and the reality of A give

    Im integral_E bar w T w
       =Q(a0)+integral_R2 a0 B b0
       =Q(a0)-M integral_R2 psi |B a0|^2.                    (9.1)

For large M this is negative, whereas the full-plane flux Q(w) is nonnegative.
The evanescent localized term is exactly zero for this REAL test, since
integral_E a0 A w is real; no mode was omitted from T. The test functions also
vanish on a neighborhood of the slice edge, so edge discontinuities do not
explain the failure. This proves that positive outgoing Fourier flux by itself
has no nonnegative spatial-localization property. It does not show that this
chosen w is realized by the original pair, or refute the conjectural physical
estimate SP/TW.

Status of countercheck: automatic operator-level localization REFUTED by(9.1);
original-pair source estimate NOT REFUTED and NOT PROVED.

## 10. Demodulation retains a bottom term and does not close TW

Put F=U/p=a_F+i b_F, Psi=1-F=A_F+i B_F, and T_F=(A_F-1)_+=(-a_F)_+.
These names distinguish the envelope from the far field and from Fourier T.
On the actual cap,

    Delta A_F=2k partial_t B_F.

T_F vanishes on Sigma but need not vanish on the artificial bottom. Green's
formula, or smooth approximations to the Lipschitz positive part, gives

    integral_K |grad T_F|^2
       =-2k integral_K T_F partial_t B_F
         -integral_E T_F(y,t0) partial_t A_F(y,t0)dy.          (10.1)

The bottom derivative is the actual full-source expression

    partial_t A_F(y,t0)
        =-Re{c^-1[g(y)-ik f(y)]}
        =-Re{c^-1[T f(y)-ik f(y)]}.                          (10.2)

Thus replacing it by a compact-trace upward derivative omits the same
complement/source term. Zero cap current(5.1) is an imaginary quadratic
pairing; it does not sign the nonlinear real pairing in(10.1).
Moreover the old phase-period theorem does not assert that this top cap
contains a nonzero winding loop or a nonzero T_F. Its quantifier is every
whole nonzero component of the full shell.

For completeness, the original whole-component consumer remains as follows.
Let C be a component of {U!=0} in the shell. Accepted e1a550f65eb9c368 gives
a closed loop on C with nonzero phase period. Multiplication by p^-1 subtracts
a globally exact phase, so F has the same winding. It must meet the negative
real ray; hence T_F is nonzero. Both physical walls and the relative nodal
boundary of C have F=0. The zero extension of the fixed smooth shell field is
Lipschitz, so |F|<=C dist(X,partial C). Boundary-distance cutoffs then prove
T_F in H_0^1(C) without assuming a regular nodal boundary: the bounded errors
are supported on a boundary strip whose volume tends to zero. Testing the
same equation yields

    I_C:=integral_C T_F partial_t B_F
        =-(1/(2k))integral_C |grad T_F|^2<0.                 (10.3)

This re-derives the old screen's identity from the accepted period clause,
rather than importing an unverified note. A NEW physical estimate I_C>=0 for
one entire C would give a contradiction. The support-plane formulas here give
neither that inequality nor its equivalent source control. The cap bottom
term and the difference between K and C are both retained.

## 11. Literature actually read and the applicability boundary

AH2005: Tilo Arens and Thorsten Hohage, On radiation conditions for rough
surface scattering problems, IMA J. Appl. Math.70(6)(2005),839–847,
DOI10.1093/imamat/hxh065. The published PDF was downloaded and extracted
once as downloads/Arens_Hohage_2005.pdf/.txt; all of pages839–847, including
the proofs, were read this round. Primary bibliographic record:
https://academic.oup.com/imamat/article/70/6/839/852095
Published-file retrieval:
https://citeseerx.ist.psu.edu/document?doi=18289f9cac83555ca2da51214a114b6fedd57b40&repid=rep1&type=pdf

The precise useful statement is Proposition5: in TWO spatial dimensions, a
field satisfying their UPRC integral with bounded continuous line trace has
an angular-spectrum formula as the bilinear H^-sigma/H^sigma pairing for
1/2<sigma<1. Their Lemma2 proves F(L-infinity(R^m)) is contained in
H^-sigma for sigma>m/2 and compact spatial truncation converges in that norm.
Lemma4 proves the one-dimensional propagation kernel is in H^sigma for
sigma<1 by subtracting its square-root singularities. Theorem3 and its proof
also retain the exceptional z-linear grazing solutions before an extra growth
condition removes them; Theorem6 compares UPRC and their pole condition.

This is not a black-box THREE-dimensional bounded-plane theorem: their
sigma>m/2 versus sigma<1 argument leaves no interval when m=2 horizontal
dimensions. That is why Section3 uses the explicit actual compact-source
spectrum, with delta plus L^1 density, and proves the limit itself.
The definitions, source convention and dimensional limitation were checked.
No claim that the whole actual total field satisfies Sommerfeld radiation is made.

Chandler-Wilde–Monk2005 was located as a potentially relevant 2D/3D L2
variational source. Three direct author-host fetches failed (certificate/connection),
and no carrying theorem from that unread file is used. No small-height,
graph-wall or low-frequency conclusion is imported. Two Matlas searches
returned no applicable theorem; this bounded failure is not a novelty claim.
The withdrawn Liu1610.03237 paper is excluded per current GUIDANCE.

The basic formulas in Sections2–10 are written out internally and are not
claimed novel. Their role is to expose the actual original-source remainder,
with the precise spaces and all trace limits.

## 12. FIRST_UNPAID_ARROW and handoff

PAID WITHIN THIS UNVERIFIED AUTHOR PROOF:
actual strict support gap and regular multi-cap geometry;
complete original source representation;
coefficient-one plane plus all propagating/evanescent/grazing modes;
valid non-L2 limiting formulation;
zero actual cap-bottom current;
strict positive compact-slice self flux;
the full nonlocal localization cross term and its smoothing limit;
the actual outer conormal source under zero extension;
its all-mode cap-source identities and mixed double-source pairing;
and a local operator-only refutation of automatic positivity localization.

FIRST_UNPAID_ARROW:
the actual original q,r and two-wall equations must imply a new bound on(6.6),
strong enough for M_E>-Q(u) at one actual regular support slice, or a genuinely
different bound that gives I_C>=0 on one complete nonzero component.
Nothing in the current angular spectrum or zero-cap Green formulas pays it.

Route assessment: NO for deducing a contradiction from global Fourier positivity
plus source-free propagation of a spatial cutoff; UNCERTAIN for a new estimate
on the actual mixed original-source pairing. General N/X/CB/SC remain open.
No new fact, verifier call, helper, physical construction, mathematical computation,
Git/outward action, account/model change, or new Goal is part of this probe.

