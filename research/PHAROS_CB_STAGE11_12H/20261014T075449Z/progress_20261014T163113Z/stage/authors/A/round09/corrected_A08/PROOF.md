# Complete nonnested modulus and polarized source proof

PHAROS. AUTHOR_UNVERIFIED. This body and SOURCE_COMPARISON.md form one
attempt. No new result in either body is an accepted predecessor. No
fact_submit, helper, physical modification or numerical computation occurs.

## 1. Original fields and the exact weak chain calculation

Use the original pair in STATEMENT.md. Accepted edce6d1507222d53(1)
gives smoothness up to each own wall, the full single-layer representation
and L U_i^0=q_i dS_i. Accepted 4cd51a75ed22d09d(6) gives compactness of
W=U_1^0-U_2^0 without identifying hidden fluid. A smooth zero-trace field
in a smooth wall chart is bounded by a constant times its distance to the
wall and has bounded first derivatives on a compact collar. Extending
by zero therefore gives a Lipschitz function there. A finite wall cover
and compactness of supp W give a global Lipschitz bound for W.

The full pointwise domain decomposition, up to the walls, is

    W=0 in E and D_1 intersect D_2,
    W=U_1 in M_1=D_2 intersect G_1,
    W=-U_2 in M_2=D_1 intersect G_2,
    W=U_1-U_2 in H=(G_1 intersect G_2) minus closure(E).     (1.1)

The open complement of the two walls can have arbitrarily many components.
On every one W is smooth and LW=0. Exhaustions below are countable local
exhaustions of this open set; no finite component count is needed.

Write Q=|W|^2, A=Re(bar W grad W), J=Im(bar W grad W),
r_e=(Q+e^2)^(1/2) and rho_e=r_e-e. The weak equation for W may be
tested against compactly supported Lipschitz functions of W times a
smooth test. To justify this directly, mollify that Lipschitz product:
the mollifications converge in H^1 and uniformly, hence both its
gradient integral and the integrals of its continuous trace against
the finite wall measure converge. Apply this separately to Re W and
Im W. The ordinary derivatives of the smooth map sqrt(Q+e^2) then give

    Delta rho_e=B_e+Lambda_e-k^2 Q/r_e dx,
    B_e=Re[(bar W/r_e)S],
    Lambda_e=(|J|^2+e^2|grad W|^2)/r_e^3 dx.              (1.2)

The algebra used is Q|grad W|^2-|A|^2=|J|^2, coordinate by coordinate.
This argument applies to the original distributional source and never
continues Helmholtz through material. At fixed e the source term B_e
is present at nonzero wall traces; it is not the all-zero-wall calculation
of a47c11bc04d476f2.

All terms have support in one compact ball K. Testing (1.2) by one near K,

    0<=Lambda_e(K)=k^2 integral Q/r_e-integral B_e
                         <=k^2 integral rho+|S|(K).       (1.3)

Since |bar W/r_e|<=1, dominated convergence on both complete walls gives
B_e -> B=1_{rho>0}Re(bar W S/rho) in total variation. Also rho_e -> rho
uniformly, and Q/r_e -> rho in L^1. Thus Lambda_e has a unique full
distributional limit Lrho-B. Bound (1.3) extends its positive functional
from smooth to continuous tests by uniform approximation, and the compact
Riesz representation theorem gives a finite positive measure Lambda.
Uniform approximation using the SAME bound proves full weak convergence,
not just convergence of a subsequence. Its mass is the claimed (1).

The precise external statement here is: every positive real linear
functional on C(K) for compact metric K is integration against a unique
finite positive Radon measure. Source: Terence Tao, 245B Notes 12,
2 March 2009, Theorem 24, compact case of its proof in Section 2;
https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/ .
The statement, Definition 8 and the compact-case proof were read. Here K
is a closed Euclidean ball, positivity follows from Lambda_e>=0, and the
functional is bounded by (1.3). No Kato, coarea or BV chain-rule theorem
is imported. The argument borrows the regularization idea of accepted
a47c11bc04d476f2, proof 0.2 and 9, without its nested hypotheses.

## 2. All real positive parts and their critical sets

Fix phi and put u=Re(e^(-i phi)W), s=Re(e^(-i phi)S). Let H_0 be smooth,
nondecreasing, zero on (-infinity,0], one on [1,infinity), and set
beta_e(t)=integral_0^t H_0(v/e)dv. In particular beta_e'(0)=0. The same
weak testing as in Section 1 gives

    Delta beta_e(u)=H_0(u/e)s-k^2 H_0(u/e)u dx+mu_e,
    mu_e=e^(-1)H_0'(u/e)|grad u|^2 dx>=0.                (2.1)

The compact support and test one imply
mu_e(K)<=k^2 integral|u|+|s|(K), uniformly in phi and e.
The source term converges in total variation to 1_{u>0}s, including the
trace value H_0(0)=0. The volume term converges to -k^2 u_+. The measure
argument of Section 1 yields the full finite positive limit

    mu_phi=L(u_phi)_+-1_{u_phi>0}s_phi.                  (2.2)

Inside the complement of Sigma it is supported on u_phi=0. At a regular
zero, smooth implicit coordinates and integration by parts on its two
sides give exactly |grad u_phi| H^2 on that level sheet.

Here is a direct proof excluding critical interior mass. Work in a
compact smooth subdomain avoiding Sigma. Set g=grad u and choose a smooth
cutoff chi_delta=chi(|g|^2/delta^2), equal to one for |g|<=delta and zero
for |g|>=2delta. For a nonnegative smooth test v supported there,

    integral v chi_delta dmu_phi
      =-integral_{u>0} g.grad(v chi_delta)
                        -integral_{u>0}v chi_delta Delta u. (2.3)

The grad v term tends to zero. The derivative-cutoff term is bounded by
C_v integral_{delta<=|g|<=2delta}|D^2u| and tends to zero by dominated
convergence. Every component of D^2u vanishes almost everywhere on
{grad u=0}: on coordinate lines the derivative of a C^1 function is
zero at accumulation points of its zero set, and its isolated zeros
are countable; Fubini applied to the components of grad u proves this
assertion. The last integral in (2.3) therefore tends to zero as well.
Dominated convergence against the finite mu_phi proves zero measure
on the critical zero set. A countable exhaustion covers every open
fluid or material piece. There is no unresolved interior critical term.

For later use, a nonnegative cutoff v_r on B_(2r)(x), one on B_r(x),
with |grad v_r|<=C/r, gives from (2.2)

    mu_phi(B_r(x))<=C||grad(u_phi)_+||_infinity r^2
           +Ck^2||u_phi||_infinity r^3+|S|(B_(2r)(x))<=C_0 r^2. (2.4)

The last bound is uniform in phi because the two complete smooth compact
walls have uniform area bounds in small balls and bounded q_i. The same
argument in (1) gives Lambda(B_r)<=C_1r^2. Covers by balls of arbitrarily
small sum of squared radii show that these measures give no mass to an
H^2-null set. This is the justified meaning of no edge mass; it does not
discard a positive-area contact set.

## 3. Exact wall restrictions, including tangential contact

First take a patch of one wall disjoint from the other. Let t be its
oriented signed distance, and write a_+,a_- for the one-sided complex
normal derivatives of W. Its continuous trace is v. If v!=0,

    (partial_t rho)_+-(partial_t rho)_-
                           =Re[(bar v/|v|)(a_+-a_-)].      (3.1)

If v=0, the two Taylor expansions W=t a_++O(t^2), W=t a_-+O(t^2)
give instead the jump |a_+|+|a_-|. The assertion includes a zero slope:
there rho=O(t^2) along that normal and the normal derivative tends to zero.
For u_phi and its positive part the respective formula is

    v_phi>0: c_+-c_-,  v_phi<0:0,
    v_phi=0: (c_+)_+ +(-c_-)_+,                           (3.2)

where v_phi=Re(e^(-i phi)v), c_±=Re(e^(-i phi)a_±).

These formulas identify measures even when the trace zero set is not
open. Use a test v_0(s)eta(t/delta), eta equal to one near zero, in the
distributional Laplacian. Terms differentiating v_0 or the smooth collar
Jacobian are bounded by C delta. In the normal derivative term change
t=delta z. The one-sided normal derivatives above exist at each fixed
s and are uniformly bounded, so dominated convergence gives their jump
times v_0. Testing the finite measure by this shrinking strip converges
to its restriction to the wall. The k^2 volume term tends to zero.
Thus (3.1)--(3.2) identify the entire surface restriction, not merely
the contribution on open nonzero-slope patches. Tangential derivatives
of a smooth zero trace vanish almost everywhere on its zero set by the
same coordinate-line argument used in Section 2.

Transverse intersections of two smooth walls are locally smooth curves,
so (2.4) removes their mass. At the remaining intersections their
normals are parallel. To justify a common-sheet calculation without an
open coincidence assumption, write the second surface as t=h(s) in a
normal chart of the first. Apply the SAME strip argument. At h(s)!=0,
the other surface leaves the shrinking strip pointwise. At h(s)=0 the
two one-sided zero-extension derivatives are combined before taking
the jump. The normal derivatives stay bounded uniformly; dominated
convergence in s retains exactly the contact set. At surface-almost
every point of h=0, grad h=0 by the zero-set derivative argument, so the
two tangent planes agree and the area Jacobian is one. A locally finite
chart cover and partition of unity complete this argument. It also shows
that no measure supported on an exceptional contact edge has been assumed
away: an H^2-null part is removed by (2.4); any remaining area part is
computed by the combined slope formula.

The actual slopes and sources are as follows.

* On Gamma_1 intersect G_2, v=-U_2, a_+=q_1-partial_nu1 U_2,
  a_-=-partial_nu1 U_2 and a_+-a_-=q_1.
* On Gamma_1 intersect D_2, v=0, a_+=q_1,a_-=0.
* On Gamma_2 intersect G_1, v=U_1, a_+=partial_nu2 U_1-q_2,
  a_-=partial_nu2 U_1 and a_+-a_-=-q_2.
* On Gamma_2 intersect D_1, v=0, a_+=-q_2,a_-=0.
* At a common wall choose the positive normal nu_1. When nu_2=nu_1,
  a_+=q_1-q_2,a_-=0. When nu_2=-nu_1, a_+=q_1,a_-=q_2.

These yield (3)--(4) of the statement. At a zero trace the relevant
critical condition is that BOTH one-sided slopes vanish; q_1=0 alone
does not imply it on a cross wall. The common trace and combined source
also prevent double counting a common patch.

## 4. Averaging, reconstruction, and the next phase harmonic

Formula (2.2) shows that integrals of smooth tests against mu_phi are
measurable in phi. Uniform mass bounds extend this to continuous tests.
Positive averaging defines a finite measure, with Borel restrictions
obtained by monotone approximation. For any complex z,

    average (Re(e^(-i phi)z))_+=|z|/pi,
    average e^(i phi)(Re(e^(-i phi)z))_+=z/4,
    average e^(2i phi)(Re(e^(-i phi)z))_+=z^2/(3pi|z|),   (4.1)

where the last expression is zero at z=0. Integrate over the half circle
where cos(phi-arg z)>0 to verify all constants.

The zeroth identity in (4.1) and (2.2) give Lambda=pi average mu_phi:
at W!=0 the average of 1_{u_phi>0}s_phi is B/pi, and it is zero at
W=0. The resulting COMPLETE formula is

    Lambda|_(R3 minus Sigma)
          =pi average |grad u_phi|H^2|N_phi,
    Lambda|_Sigma=1_{W=0}(|a_+|+|a_-|)dS.               (4.2)

Off W=0 the first density equals |J|^2/rho^3, either by differentiating
rho or by the same circle integral. On W=0, (4.2) is an explicit
positive nodal integral over ALL real projections. It classifies the
remaining measure without an assumption about regular complex nodal
sheets. If W=0 and grad W=0 in the interior, each projection is critical
there, so this set has zero Lambda measure. If Re W and Im W have
independent gradients, their common zero set is locally a curve and
(2.4) applies. On a regular common zero sheet W=t A with A nonzero,
the normal jump gives 2|A|. No unproved wall limit of an interior
nodal-geometry theorem is involved.

The first harmonic of (2.2) gives L W=S. More precisely, at W!=0 put
theta=arg W and z=e^(-i theta)S. Over the positive cosine half-circle,
4 average e^(i phi)Re(e^(-i phi)S)=S; the term of frequency two has
zero integral on a half-circle of length pi. At W=0 the indicator is
zero. This proves the two separate identities (5), including the entire
source on zero wall traces. It shows exactly which source information
is lost if the phase family is replaced just by its average.

Set F_2(z)=z^2/|z|, F_2(0)=0. It is globally Lipschitz: its differential
away from zero has norm at most two, and segments through zero are
handled using |F_2(z)|=|z|. Thus H_2(W) is compactly supported Lipschitz.
Its Laplacian is a finite complex measure by the second harmonic of
(2.2), with uniformly bounded variations under that integral.

At a nonzero wall trace omega=W/rho, its differential is

    DF_2(W)[s]=omega^2[Re(bar omega s)+2i Im(bar omega s)]. (4.3)

Equivalently, direct integration of e^(2i phi)1_{u_phi>0}s_phi gives
(4.3)/(3pi). Away from walls and zeros write W=rho exp(i theta) only
locally. Real and imaginary parts of LW=0 imply

    Lrho=rho|grad theta|^2,
    2grad rho.grad theta+rho Delta theta=0.

Differentiating rho exp(2i theta) therefore gives

    L H_2(W)=-3 exp(2i theta)rho|grad theta|^2.           (4.4)

The density is integrable by (4.2). At zero trace the one-sided normal
derivatives of F_2(W) are F_2(a_+) and -F_2(-a_-); F_2 is even, giving
F_2(a_+)+F_2(a_-). The strip argument of Section 3 applies since F_2(W)
is Lipschitz. The remaining interior zero restriction is exactly
3pi average e^(2i phi)|grad u_phi|H^2|(N_phi intersect {W=0}).
It has no critical or H^2-null mass by Section 2 and has density
2F_2(a_R) on a regular complex nodal sheet. This proves every term
of (6)--(7). In particular the positive measures mu_phi do not make
their second complex Fourier coefficient positive.

## 5. The complete demodulation load

Let Z=W/p, Sigma_p=S/p and D=d.grad. Multiplication by the actual smooth
unit plane gives

    (Delta+2ikD)Z=Sigma_p.                               (5.1)

For f_phi=Re(e^(-i phi)Z), g_phi=Im(e^(-i phi)Z), this means
Delta f_phi=2kDg_phi+Re(e^(-i phi)Sigma_p). Apply the positive-part
regularization of Section 2 with its ENTIRE right side. It gives (9).
The total masses of its positive eta_phi are bounded by
2k integral|DZ|+|S|(K), so full weak limits and averaging are justified.
The scalar critical-set proof works with this smooth volume load as well.

At a nonzero point write Z=rho exp(i vartheta). Averaging the half-circle
identity for Dg_phi gives

    pi average 1_{f_phi>0}Dg_phi=(d.j_0)/rho,
                    j_0=Im(bar Z grad Z).

This quotient is bounded by |DZ| and is set to zero on zeros. Weak
derivatives of a Lipschitz function vanish almost everywhere on its zero
set (apply the coordinate-line argument), so no volume term is lost
there. Also J=j_0+k d rho^2. Expanding its square gives exactly (9).
Consequently the singular parts of pi average eta_phi and Lambda agree,
while the absolutely continuous parts differ by the printed drift and
k^2rho terms. In total masses,

    integral B+pi average eta_phi(K)+2k integral(d.j_0)/rho=0. (5.2)

There is no assertion of a sign for the last integral. Combining it with
the demodulated phase energy returns integral B+Lambda(K)=k^2 integral
rho, including the original Helmholtz volume term. Deleting it would
change the equation. No global choice of phase is needed in this proof.

## 6. Entire tests, actual nonlinear Green defect, and source potentials

For smooth h near K, distributional symmetry of L gives (8); multiply
h by a large cutoff one on K to make it a legitimate compact test.
For h=bar p this is an entire solution, so both right sides are zero.
For h=chi bar p the exact right side is
integral rho bar p(Delta chi-2ikDchi), or its H_2 analogue. This is
the cutoff payment used in SOURCE_COMPARISON.md, not an omitted cap.
Likewise for EVERY phi,

    integral bar p[1_{u_phi>0}s_phi+mu_phi]=0.            (6.1)

All conjugations in (6.1) are retained: multiplying a real-part source
by a complex test is not the same as moving that test inside Re.

For an explicit check of a nonlinear phase weight put g_e=bar W/r_e.
The same weak product rule as Section 1 gives its complete defect:

    Lg_e=bar S/r_e-bar W Re(bar W S)/r_e^3
       +[-2A.grad bar W-bar W|grad W|^2+k^2bar W Q]/r_e^3 dx
       +3bar W|A|^2/r_e^5 dx,                            (6.2)
    L(bar p g_e)=bar p[Lg_e-k^2g_e-2ikDg_e].

Here Q=|W|^2,A=Re(bar W grad W). The source and all volume terms are
well defined for e>0. The exact Green comparison is

    integral bar p g_e dS
       =integral W bar p[d(Lg_e)-(k^2g_e+2ikDg_e)dx].    (6.3)

Weak H^1 integration by parts justifies this for the compact Lipschitz
functions; the measures have the continuous traces needed on both walls.
The right side of (6.3) is not known to vanish and cannot be discarded by an entire-test identity. Equations (1.2), (6.2), (6.3)
are the full paid defect when a nonlinear phase is proposed as an
entire test. Singular e-limits are taken in the measure construction,
not by deleting terms at zeros.

The original single layers give Q_i=p in D_i and U_i=p-Q_i in G_i,
so W=Q_2-Q_1 on the WHOLE space. On Gamma_1 its trace is Q_2-p;
on Gamma_2 it is p-Q_1. This supplies the actual q expressions in (4),
and every volume density uses these same two full potentials and their
own-side derivatives. At infinity W is zero because the fields agree
on E; no hidden equality is used to remove a finite volume integral.

For an equally explicit version of the SECOND harmonic, on Gamma_i in
the other own fluid let v be the other actual field and let
t=partial_nu_i v. At v!=0 its signed surface density is, for either i,

    -v^2/|v|^3 [Re(bar v q_i)+2i Im(bar v q_i)].          (6.3a)

At v=0 its zero-trace density is F_2(q_i-t)+F_2(t); F_2 is even, so
this covers the sign reversal on wall 2. On a buried wall the density
is F_2(q_i). At a common wall it is F_2(q_1-q_2) for equal normals and
F_2(q_1)+F_2(q_2) for opposite normals. Here v=p-Q_other throughout
its actual fluid, so the original unit-plane term remains inside every
quotient. The bulk a on a hidden common component is exactly

    |Im[(bar U_1-bar U_2)(grad U_1-grad U_2)]|^2/|U_1-U_2|^3,

on its nonzero set. On the two one-material pieces it is the respective
|Im(bar U_i grad U_i)|^2/|U_i|^3. These densities, (6.3a), and the
explicit zero-set K_2 are the entire original-q expression in (6).

The signed NONZERO-TRACE surface parts B and B_2 occur only at hidden
common-fluid interfaces. Indeed, at a point of Gamma_1 intersect G_2
outside closure(H), a small chart is separated from Gamma_2 and its
own-fluid side belongs to E. Equality there and the own zero trace force
U_2=0 at the point. The same argument holds for wall 2. Common and buried
walls already have W=0. Thus these signed measures are supported on
boundary(H). This locates the actual compensating source, without
removing its signed pairing or assuming H empty.

Since L Phi_k=-delta and the convolved factor is compact,

    Phi_k*(B+Lambda)=-rho, Phi_k*S=-W.                   (6.4)

Convolution commutes with L in these distribution identities. The
characteristic Fourier identity for S=LW gives hat S(k theta)=0.
The spherical integral
sin(k|z|)/(4pi|z|)=k/(16pi^2) integral_S2 exp(ik theta.z)dtheta
therefore gives (Im Phi_k)*S=0. For the real measure B+Lambda its
imaginary convolution also vanishes by (6.4). Thus C_k*(B+Lambda)=-rho
and C_k*S=-W. All these potentials have pointwise continuous meanings:
the ball bounds in (2.4) and the smooth surface bounds imply, by summing
dyadic annuli, integral_(|x-y|<r)|x-y|^(-1)d|M|(y)<=Cr for each measure
in question. Removing a uniformly small diagonal part proves continuity
of its potential and absolute convergence of the pairings.

At rho(x)>0 take Re(bar omega(x) times the second real-kernel equation)
and subtract it from the first. This proves exactly (10). It retains
the signed phase difference at a nonzero wall trace, the positive kink
part of Lambda at zero walls, every interior phase density, and all
hidden-fluid values. It has no automatic sign: both the cosine kernel
and the actual phase-difference source are signed. This is the precise
source remainder of this method, rather than a freely named error.

## 7. Complete physical phase tests before the loop specialization

One can also test the positive parts against the two actual relative
phases without an entire-test error. Rotate by a constant and write
W=R+iI, S=A_s+iB_s. For u_phi=R cos phi+I sin phi, the weak symmetric
Green identity for the compact H^1 pair I,T_phi gives

    integral I dmu_phi
      =cos phi integral 1_{u_phi>0}Im(bar W S),           (7.1)

and the pair R,T_phi gives

    integral R dmu_phi
      =-sin phi integral 1_{u_phi>0}Im(bar W S).          (7.2)

For example, I Re(e^(-i phi)S)-u_phi B_s
=cos phi(I A_s-R B_s)=-cos phi Im(bar W S), which fixes the sign
in (7.1). The zero-trace parts cause no missing product: both R and I
vanish there. Each side is finite by compact Lipschitz bounds.
On Gamma_1 intersect G_2 and Gamma_2 intersect G_1 respectively,

    Im(bar W S)=-Im(bar U_2 q_1)dS,
    Im(bar W S)=-Im(bar U_1 q_2)dS,                      (7.3)

with zero on buried or common zero-trace walls. The full original sources
remain in these signed cross-wall quantities. The cutoff versions have
the full commutator terms 2grad chi.grad+Delta chi; they are not (7.1)
with an arbitrary weight inserted at no cost. These exact identities
provide another explicit check of the compensation of a phase-signed
nodal measure, not a nonnegative mixed source norm.

The loop computations and the exact connection to R_nm+p_nm are completed
in SOURCE_COMPARISON.md. They are part of this same unverified proof,
not a downstream use of an unverified intermediate fact.
