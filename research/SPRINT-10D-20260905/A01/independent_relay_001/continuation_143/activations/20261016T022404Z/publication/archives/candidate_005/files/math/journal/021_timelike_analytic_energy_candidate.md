# Timelike analytic energy construction at the actual first contact

AUTHOR_RESEARCH candidate, not independently reviewed. This attempts to
complete journal020's actual initial-patch input. The precise local claim
is continuation of the SAME full germ through its first real-source
incidence, under the original visible-start hypothesis. Far-branch
identification and T_Q1 are separate and remain unresolved.

## 1. The analytic mixed-problem lemma to be proved

Consider the real operator

    L=partial_x^2+partial_s^2-partial_T^2+kappa^2,

near a real analytic timelike wall N, and one side E of that wall. Suppose
a compact exterior portion of a past spacelike Cauchy patch, including
its wall corners and its lateral causal rim, has a holomorphic solution
germ f0 in a full neighborhood. Suppose this germ vanishes on the local
complexification of N near the initial corners. Assume the closed past
causal intersections of a small target neighborhood with the initial
surface are contained in that paid patch. All geometry is within one
small wall chart. Then the homogeneous Dirichlet mixed problem on E has
a smooth local solution U, and U is real analytic up to N near the target.
It agrees with any actual solution on a past subdomain where the same
Cauchy data and zero wall trace are already present.

The proof below is an energy/majorant proof specialized to this flat
Lorentz principal operator. In particular it does not invoke a general
analytic propagation theorem at glancing points. Its hypotheses require
the WHOLE closed initial patch, not just an incoming ray or smooth jets.

## 2. Smooth construction and the domain of dependence

Write the wall as x=f(s,T), with |f_T|<1 in the local chart. For the
actual quartic at Y, f_T=ell/n and

    ell/n=(b/z)(1+2b^2)/(1+2z^2)<b/z<89/100.            (E1)

Thus, after shrinking, |f_T|<9/10. Flatten it by x=r+f(s,T), with r>=0
on the exterior side. The principal equation, in this temporary chart,
has time coefficient -1, mixed time-normal term 2f_T partial_T partial_r,
and spatial matrix

    C=[[1+f_s^2-f_T^2,-f_s],[-f_s,1]].                 (E2)

Its determinant is 1-f_T^2>0 and its trace is positive. Hence C is
uniformly positive on a compact chart. Dirichlet data are U|_(r=0)=0.

Here is a local smooth construction, with the compatibility issue made
explicit. Enlarge the chart smoothly outside the causal region to a
bounded half-domain with artificial outer boundary. Extend f smoothly
there, retaining |f_T|<1. This is possible by extending its time derivative
with a convex cutoff, then integrating in T; no analytic extension outside
the causal region is needed. Choose a smooth function W, zero on the
boundary, which agrees with the actual initial holomorphic solution in
a neighborhood of the compact initial patch. Near r=0 the latter is
divisible by r, so a smooth extension of its quotient and ordinary real
cutoffs construct W. Its support can avoid the artificial outer boundary.

The compact initial patch has a full neighborhood on which LW=0. Choose
a short initial time interval on which this remains true in the causal
lens, and a smooth time cutoff chi equal to1 near the initial time and0
before leaving that interval. Solve for Z with zero Cauchy data and zero
Dirichlet data,

    L Z=(chi-1)LW, U=W+Z.                              (E3)

The forcing in (E3) vanishes in a whole initial time interval, so every
initial-boundary compatibility condition is automatic. Globally LU=chi LW;
this forcing is identically zero on a neighborhood of the entire causal
lens. U has the prescribed actual initial data and zero wall trace there.

For completeness the smooth existence step uses the following elementary
energy construction. In the flattened bounded domain expand Z in finite
Dirichlet basis spaces. The positive time coefficient gives ordinary
finite-dimensional second-order systems. Multiply the equation by bar(Z_T),
integrate by parts, and take real parts. The spatial matrix (E2) supplies
coercivity. The mixed term is a spatial derivative of |Z_T|^2 plus bounded
lower terms; its boundary contribution vanishes since Z_T=0 on the fixed
Dirichlet boundary. Adding ||Z||^2 to the energy absorbs the potential and
other zero-order terms. Gronwall gives bounds independent of dimension.
Weak compactness gives the energy solution. Apply the same argument to
time differences, and use spatial difference quotients tangential to the
fixed boundary; the equation and positive normal coefficient recover the
second normal derivatives. Iteration gives every Sobolev order because
the coefficients and forcing are smooth and all initial compatibility
conditions vanish. Sobolev embedding gives the claimed C-infinity solution.
The same energy inequality gives uniqueness.

Finite propagation in the physical Minkowski cone is obtained directly
from the stress-energy identity, using a future timelike multiplier tangent
to the moving wall. For a Dirichlet solution the gradient on the wall is
normal, so the flux through the wall is zero. The flux through a past-cone
lateral boundary is nonnegative. The mass sign here is harmless: use a
positive |U|^2 term in the energy and treat kappa^2 U as a lower-order term.
Consequently data or forcing outside that past cone do not affect the
solution inside. This justifies the artificial extensions in (E3), and
gives uniqueness against the actual field on any common past subdomain.

## 3. Analytic coordinates that prevent loss of normal derivatives

The previous flattening is convenient for smooth existence but not for
the analytic commutator estimate. Use instead Lorentzian Gaussian normal
coordinates (r,theta,t) around N. Parameterize N analytically by (theta,t),
with its t vector future timelike, and let n_L be its analytic unit
spacelike normal. The map is explicitly

    Psi(r,theta,t)=X_N(theta,t)+r n_L(theta,t).          (E4)

Its Jacobian is nonzero at r=0. The normal lines are straight Lorentz
geodesics. Since n_L has constant Lorentz square1 and is orthogonal to
the wall tangents, the metric in this chart has

    g_rr=1, g_ra=0, a in {theta,t}.

Shrinking keeps the tangential metric Lorentzian and partial_t timelike.
The pulled-back equation is therefore exactly of the form

    L U=partial_r^2 U+g^{ab}partial_a partial_b U
                         +h^r partial_r U+h^a partial_a U+kappa^2 U. (E5)

The coefficients are analytic in all three variables. Crucially the
second normal coefficient is the CONSTANT1 and there are no mixed
normal-tangential second derivatives. Tangential differentiation of (E5)
therefore has no uncontrolled second-normal commutator.

All analytic geometry bounds are paid from the actual polynomial wall.
For the quartic, solve P_M=0 for x using P_x=n>0, choose the branch of
sqrt(chi) positive at Y, and use (E4). A sufficiently small closed complex
chart has P_x away from0, chi away from0, and the Jacobian of (E4) away
from0. These are explicit polynomial/analytic functions of z,b and the
chosen chart, not unknown field data. On a smaller chart Cauchy estimates
give constants A,B>0 such that for every multiindex beta,

    ||partial^beta g^{ab}||_infinity,
    ||partial^beta h^j||_infinity <= A B^|beta| |beta|!. (E6)

One may obtain A as a finite coefficient bound on the larger complex
chart and B as its reciprocal margin. The strict margins n>0, chi>0 and
(E1) prove existence of that chart before any continuation of the field.
These geometry constants have no dependence on an unknown analytic
normal trace. The initial analytic field norm and radius are supplied by
journal020(C13)-(C15), using the actual source data and deformed cycle.

## 4. Tangential analytic energy estimate

Let D^alpha=partial_theta^(alpha1) partial_t^(alpha2), m=|alpha|.
The tangential fields commute and preserve r=0. Thus D^alpha U also has
homogeneous Dirichlet boundary data on the FULL constructed time slab.
Commuting (E5) gives

    L D^alpha U
      =-sum_(0<beta<=alpha) binom(alpha,beta)
             [(D^beta g^{ab}) partial_a partial_b D^(alpha-beta)U
                  +(D^beta h^j) partial_j D^(alpha-beta)U].        (E7)

The potential is constant. The identity (E7) retains all coefficient
derivatives. When |beta|=1, its highest derivative is a FIRST derivative
of a tangential derivative of order m; when |beta|=j>=2 it is controlled
by the energy of tangential order m-j+1. This is the key absence of loss.

Use the physical-time slices of a slightly larger causal lens whose apex
is AFTER the target. For each D^alpha U use the stress-energy multiplier
partial_t of (E4), which is uniformly future timelike and tangent to N.
The resulting energy is equivalent to its L2 first-derivative norm plus
its L2 norm. Dirichlet wall flux is zero and lateral causal flux is
nonnegative. Smooth coefficient bounds and coercivity give, with E_m the
maximum square-root energy over |alpha|=m, the upper Dini inequality

    E_m' <= C(m+1)E_m
       +C sum_(j=2)^m binom(m,j) B^j j! E_(m-j+1)
       +C sum_(j=1)^m binom(m,j) B^j j! E_(m-j).       (E8)

Increase C and B to absorb all finite coefficient counts and the j=1
principal term. This estimate has constants independent of m. The
multivariate binomial identity
sum_(|beta|=j,beta<=alpha)binom(alpha,beta)=binom(m,j)
justifies the displayed coefficients. The lower-order sum can be absorbed
in the same majorant as the principal sum. Taking the maximum of finitely
many energies is legitimate with an upper Dini derivative.

All initial derivatives in (E8), including time derivatives, are the
actual initial holomorphic derivatives. The physical-time surface is
noncharacteristic, so its higher time jets are fixed recursively by LU=0
and the Cauchy data; they agree with the given initial germ. Its corner
compatibility was paid in journal020. Cauchy estimates therefore give

    E_m(T0)<=M L0^(m+1)(m+1)!                         (E9)

with M,L0 finite and determined by (C13)-(C15), the chart and the initial
patch volume. No C^m source norm without factorial control is used here.

For clarity a convergent majorant follows directly. Choose L0>=max(1,2B)
and let L(T)=L0 exp(C1(T-T0)), with C1 sufficiently large in terms of C,B.
Set

    F_m(T)=M exp(C1(T-T0)) L(T)^(m+1)(m+1)!.           (E10)

For the principal lower-index term the exact ratio is

    binom(m,j)B^j j! F_(m-j+1)/F_m
      =[(m-j+2)(m-j+1)/(m+1)] B^j L^(1-j)
      <=(m+1)B^j L^(1-j).                            (E11)

For j>=2 the geometric sum is at most (m+1)B^2/(L-B), bounded by
(m+1)B since L>=2B. The lower-order sum has an even smaller factorial
ratio and is bounded by a constant times (m+1)F_m. Since
F_m'/F_m=C1(m+2), comparison and induction in m in (E8) prove

    E_m(T)<=F_m(T)                                    (E12)

throughout the finite local slab. The analytic radius decreases at most
exponentially; it does NOT have to survive by comparing an initial
complex radius with the elapsed travel time. This is why a very small
but paid initial source gap still suffices.

## 5. Normal derivatives and full analyticity up to the wall

Choose a fixed small spacetime half-box near the target, inside the larger
causal lens and the analytic chart. Integrating (E12) in physical time
gives L2 factorial bounds for D^alpha U and partial_r D^alpha U there.
The Jacobians and time foliations are uniformly equivalent on this box.

Recover all further normal derivatives from (E5). Here is a quantitative
majorant argument, avoiding an appeal to formal Taylor convergence. Let
C0,B0 bound all analytic coefficients and their derivatives as in (E6),
enlarging C0 to include their finite number and the potential. Choose
constants a>=2 and H>=1 sufficiently large that H>=2B0 and

    2C0/a^2+2C0/(aH)+2C0/(a^2 H)+2C0/(a^2 H^2)<1.    (E13)

Also enlarge H and M1 to dominate the two base normal orders0 and1 from
(E12). Induction in the normal order l gives, for every tangential alpha,

    ||partial_r^l D^alpha U||_L2
          <= M1 a^l H^(l+|alpha|)(l+|alpha|)!.         (E14)

To verify the induction, differentiate (E5) l times normally and alpha
times tangentially, and solve for partial_r^(l+2)D^alpha U. Every term on
the right has normal order at most l+1, so it is already bounded. For a
principal tangential term with k derivatives on its coefficient, the
ratio to the proposed order-N=l+|alpha|+2 bound is at most

    (C0/a^2)(B0/H)^k
         binom(N-2,k) k!(N-k)!/N! <=(C0/a^2)(B0/H)^k.

Summing over all splittings uses the same multivariate binomial identity.
Normal derivatives on that coefficient supply additional factors a^-j<=1.
The first-normal, first-tangential and zero-order terms similarly have
the other three prefactors in (E13). Their geometric sums are at most2.
Thus (E13) closes the induction. There is no normal derivative loss or
uncontrolled order-dependent constant in (E14).

On a smaller fixed half-box, the ordinary H2 Sobolev inequality in three
variables applied to each derivative, and (E14) two orders higher, give

    sup |partial^alpha U|<=M2 C2^|alpha| |alpha|!.      (E15)

The Sobolev constant is for a FIXED box and independent of alpha; the
factor (|alpha|+2)! is absorbed into C2^|alpha| |alpha|!. Taylor's formula
with remainder on this convex half-box then proves convergence to U,
with a positive radius controlled by C2. The same series at boundary
points extends across r=0. Hence U is real analytic on a full neighborhood
of the target, and has a holomorphic full three-variable extension.
Its PDE and zero boundary restriction continue by the identity theorem.

All field-dependent quantities in this estimate originate in the actual
initial source bound (C15). C,C0,B0,a,H depend only on the specified local
analytic quartic geometry, kappa, time slab and energy coercivity. No
unknown post-contact analytic norm is used to close the estimate.

## 6. Application to the actual quartic source germ

Take the initial patch and holomorphic data of journal020. Its full
corner zero identity supplies the compatibility in section2. Choose the
later causal apex only slightly beyond Y, so its whole initial footprint
is contained in the paid enlarged initial patch. The timelike graph and
analytic normal chart are paid by n>ell, chi>0 and (E1). Construct U on
the exterior P_M>0 with zero boundary trace as above.

On a smaller open exterior portion of the strict causal past of Y, the
actual source field of journal019 is defined throughout the domain of
dependence, has the same initial data, and has zero trace on the wall.
The local energy uniqueness just proved identifies U with that ACTUAL
field there. This is an open set in all three real Wick variables. Both
are holomorphic germs there, so equality holds in their full complex
neighborhoods. The analytic extension from (E15) is consequently a
continuation of the SAME incoming full Helmholtz germ through Y.

Apply the argument separately to the full sharp, whose actual initial
data and coefficient-one opposite phase were retained in journal020.
Both continued fields vanish on the full complex quartic germ at Y.
They therefore have genuine local holomorphic quotients by P there.
This last assertion is a consequence of the constructed analyticity and
wall identity; it is not an unpaid analytic-boundary premise or a pole
supplement imported into earlier packets.

The claim is local. The proof does not show that U after this crossing
equals a pointwise principal-root evaluation of the original real-source
integral, or that its continuation has a fixed compact actual cycle at
large z. The boundary condition used in the construction becomes
legitimate for this germ only because both agreement and full analyticity
were proved above. It does not authorize any other chosen extension.

## 7. Hostile tests and remaining audit points

The need for the CLOSED initial rim is real. For the flat wave equation
on x>0, functions f(t-x)-f(t+x) have zero Dirichlet trace. A smooth f flat
but nonanalytic at0 yields a smooth nonanalytic reflected front. Its
initial data on a past causal half-interval are nonanalytic at the
incoming rim point; it fails the whole-patch hypothesis in section1.
Finite jets alone would not exclude this example. The actual positive-q
source deformation in journal020 is what pays that missing initial rim.

The analytic commutator proof must use (E5). Using a generic flattened
operator while simply omitting derivatives of a variable normal-second
coefficient would be a gap. Lorentz Gaussian normal coordinates make
that coefficient exactly1, and (E7) is the complete commutator.

The energy lemma does not assume elliptic analytic regularity of D, does
not identify real source incidence with a physical singularity, and does
not impose a future trace on the original principal real-source formula.
It constructs a new smooth mixed solution, proves its analyticity and
then identifies its germ on a paid open set. This is the distinction in
coordinator023, with both obligations addressed.

Before freezing a complete packet, recheck the smooth construction's
local energy regularity, the exact factorial bookkeeping in (E8)-(E15),
and the entire initial footprint/corner inclusion. They are carrying
arguments, not inherited review verdicts. This journal is still AUTHOR_RESEARCH.

If this local proof survives those checks, the first OPEN research arrow
will be: its continued zero-wall germ -> a paid source-cycle/branch law
through the subsequent incidence interval, sufficient for an actual far
two-phase estimate. The present proof supplies no automatic such law.
