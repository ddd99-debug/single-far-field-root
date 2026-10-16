# A paid closed exterior Cauchy patch from the actual source cycle

AUTHOR_RESEARCH. Same first contact and initial visibility as journals018-019.
This continues the actual timelike continuation calculation. Coordinator
notes024-025 independently suggest the orientation and compact-rim test.
The construction below uses one explicit source deformation, so its full
entry identity and overlaps are paid together. No claim of far-branch reset
or T_Q1 is made. All older journal and frozen packet bytes remain unchanged.

## 1. Compact separation of the remaining backward sources

Put Y=(z,b,i b), R=(z,b,0), and let S={v in Gamma_D:q_Y(v)=0}.
The first-contact disk gives q_Y(v) outside the negative real axis, with
q_Y(v)>=0 whenever it is real. The compact set S lies on the real circle

    v3=0, (v1-z)^2+(v2-b)^2=b^2.

Every point of S obeys the first-contact inequality theta>=-b'. Its
forward subset, theta>=theta_+ plus the endpoint (z,0,0), is compact.
Journal018 supplies actual common-fluid collars there, equality of BOTH
scattered Cauchy traces with s_K, and full complex neighborhoods where the
same actual s_K is holomorphic with the displayed positive-problem bounds.
These facts persist on relatively open source patches around that compact
forward subset; no analytic regularity of Gamma_D is assumed.

Choose a real smooth function psi on Gamma_D with 0<=psi<=1, equal to1
near all forward first sources, and with compact support in those paid
source collars. This is a deformation function, not an analytic density.
Shrink its support to the common forward-arc neighborhood of journal018.
Let S_0=S intersect {psi=0}. If S_0 is nonempty, it is a compact set of
strictly backward sources. Journal017's exact factorization therefore gives

    d(v)=grad P(Y).(v-Y) <= -eta <0 on S_0,             (C1)

where eta=-max_(S_0)d is a positive number determined by the actual compact
source geometry. If S_0 is empty, the source deformation below already
removes every first incidence in a full target neighborhood of Y.

## 2. One explicit positive-q deformation, with both Green terms

For targets y near Y and real source v in supp(psi), write r0=y3-v3.
The source collars can be chosen with |v3|<b/8, and the target ball with
|y3-i b|<b/8. Thus |r0|>3b/4. Choose a fixed lambda>0 small enough that
lambda<b^2/16 and the displacements below stay in the paid actual ambient
reference neighborhoods. Define, for 0<=s<=1,

    T_(y,s)(v)_1=v1, T_(y,s)(v)_2=v2,
    T_(y,s)(v)_3=y3-sqrt[(y3-v3)^2+s lambda psi(v)].     (C2)

The root in (C2) is the holomorphic root near r0, NOT a newly selected
principal root of that source expression. It is fixed by value r0 at
s=0. The complete small product has |s lambda psi/r0^2|<1/8, so that
this root is single valued and nonzero. Extend T as the identity off
supp(psi). The vanishing of psi near the patch boundaries makes a smooth
deformation of the entire real source cycle. Its central property is EXACT:

    q_y(T_(y,s)(v))=q_y(v)+s lambda psi(v).              (C3)

The displacement is bounded by 2lambda/b. Choose lambda additionally so
this is smaller than a fixed eighth of the paid ambient source radius on
the support. All moved sources, not merely their endpoints, then carry
the SAME actual s_K and its gradient. For fixed real v the map (C2) is
holomorphic in all three target variables; it remains smooth in v.

The original complete exterior representation is

    s_D(y)=integral_(Gamma_D)
                 [s_D(v) partial_nu_v Phi_+(y-v)
                           -Phi_+(y-v) partial_nu_v s_D(v)]dS_v,
    s_D|Gamma=-p, partial_nu s_D=gamma_D-partial_nu p.    (C4)

On the moved support use the complete ambient two-form

    alpha_y[w]=iota_(w grad_v Phi_+ - Phi_+ grad_v w)
                                      (dv1 wedge dv2 wedge dv3),
    w=s_K.                                            (C5)

Both functions solve Helmholtz, so d_v alpha=0 off q=0. Its restriction
to the original oriented real source patches is exactly (C4), by the
actual collar trace equality. On the unmoved complement keep the original
two traces in (C4). No moved value trace is set to -p, no normal trace is
discarded, and no cutoff is inserted into w.

For every incoming target with all original q values avoiding the
negative real axis, (C3) avoids zero along the whole deformation: adding
a nonnegative real number cannot create zero from a value off that axis.
The target kernel roots therefore lift continuously from their original
positive-real-source roots. The real three-chain swept by (C2) lies in
the paid ambient source region wherever it moves. Stokes with (C5), and
the unchanged matching boundaries, proves EXACT equality of the deformed
integral with (C4) for the full incoming target germ.

The orientation on the new chain is its pushforward from Gamma_D. For
fixed y the actual differential in a real source tangent direction is

    d(T_3)=(r0/r_s)dv3-(s lambda/(2r_s))dpsi,
    r_s=sqrt[r0^2+s lambda psi].                       (C6)

Thus the whole surface Jacobian and both trace factors are transported;
this is not a scalar-density prescription. For example its surface area
factor is at most L^2 with

    L=3+2lambda ||dpsi||_infinity/b.                    (C7)

The estimate is deliberately loose. It follows from |r_s|>b/2 and
|r0/r_s|<2 on the chosen product.

The same construction, with Phi_- and w=s_K^sharp, applies to the FULL
sharp field. Its original traces are -p^- and bar(gamma_D)-partial_nu p^-.
The root deformation is identical, not a new illumination or phase choice.

## 3. The whole closed exterior past disk has a positive source gap

Fix 0<h<1 and let T=hb. In Wick coordinates let

    Sigma_T={ (X,t0): t0=b-T, |X-(z,b)|<=T,
                                P_M(X,t0)>=0 }.        (C8)

This is the CLOSED exterior part of the past Cauchy disk. Its strict
disk interior is paid by journal019(J10). A rim point has the unique form

    y_h(a)=(1-h)Y+h a

with a on the original real incidence circle. For EVERY real source v,

    q_(y_h(a))(v)=(1-h)q_Y(v)+h|a-v|^2.                (C9)

If its imaginary part is zero then v3=0, and both summands are nonnegative.
Therefore q_(y_h(a))(v)=0 if and only if v=a in S. In particular, each rim
target has at most ONE incident source, even when S at Y is nonisolated.
On the entire closed past disk, all q values avoid the negative real axis.

For v=a in S_0, the Wick polynomial along this null segment satisfies

    P_M(y_h(a))=h d(a)+h^2 R(h,a), |R(h,a)|<=H b^2,    (C10)
    H=2+12(||Y||+sqrt(2)b)^2.

Indeed the Hermitian norm of a-Y is sqrt(2)b. The original diagonal
quartic Hessian has operator norm at most 2+12||y||^2, unchanged in norm
by the real orthogonal and Wick coordinate maps. Taylor's integral
remainder gives (C10). Choose

    h<min(1/2, eta/(2H b^2))                            (C11)

and also small enough for the complete disk and its collars to lie in
the already chosen local target neighborhood. Then every source in S_0
has its rim point strictly on P_M<0. None is in Sigma_T.

For all targets of Sigma_T and all original real sources, the modified
kernel argument is

    q_new(y,v)=q_y(v)+lambda psi(v).                    (C12)

It cannot be negative real. It cannot be zero in the strict disk interior.
On the rim, zero would require v=a in S and psi(a)=0, but (C10)-(C11)
exclude that point from Sigma_T. Compactness therefore pays the actual
strict gap

    g= min_(Sigma_T x Gamma_D)
           dist(q_new(y,v),(-infinity,0]) >0.           (C13)

This is a concrete positive minimum over the explicitly constructed
actual source cycle and compact initial patch. Positivity has been proved;
it is not a renamed unknown continuation norm. The case S_0 empty uses
the same argument directly at Y and a small full target ball.

Let R1>=1 bound ||y-v|| for the displayed real-source product and a unit
target collar. From (C12), a full complex target displacement e changes
q_new by at most 2R1||e||+||e||^2. Hence a full neighborhood of Sigma_T
of radius less than min(1,g/(8R1+4)), further reduced only to preserve
the paid source neighborhoods of (C2), has all modified arguments away
from the cut and with modulus at least g/2. The same principal kernel
roots work on that ENTIRE neighborhood. It supplies one consistent
holomorphic deformed-source integral, rather than separate balls with
unpaid overlap choices.

## 4. Actual analytic data, norms, wall corners and entry matching

The deformed integral is holomorphic in all target variables on that
neighborhood: parameterize its chain by the original compact real source
surface, use (C2) and (C6), and differentiate under a uniform gap. On moved
patches the actual s_K is holomorphic; the original smooth traces on the
unmoved complement are fixed amplitudes. Holomorphic dependence of a
family of smooth chains is enough here; no analytic Gamma_D is asserted.

For a fully explicit finite majorant, let Q and R2 bound respectively
|q_new| and ||y-T_(y,1)(v)|| on the resulting compact target-source collar.
Set g0=g/2 and

    K0=exp(kappa sqrt(Q))/(4pi sqrt(g0)),
    K1=exp(kappa sqrt(Q))(kappa sqrt(Q)+1)R2/(4pi g0^(3/2)). (C14)

These bound the complete kernel and its source gradient. Let M0,M1 be
the actual reference-field bounds (A7) of journal018, on the chosen moved
source support; those bounds are already expressed in N_K, area(Gamma_K)
and explicit source geometry. The integral (C4)-(C5) is bounded by

    area(Gamma_D)[K1+kappa K0]+||gamma_D||_L1 K0
      +L^2 area(supp psi)[M0 K1+M1 K0].                (C15)

This overcounts the moved part and is harmless. The finite L1 norm is of
the SAME actual smooth positive-problem trace, not a free density. The
full sharp satisfies the same bound. Add the original entire p or p^-
to bound the total fields. Their coefficient-one phases remain intact.
Cauchy estimates on the supplied full target collar now give genuine
factorial bounds for this INITIAL patch. This use of analyticity is
different from journal019's finite-jet estimates at the unresolved target.

On the strict past disk this field equals the actual incoming full germ,
by (C3)-(C5). The full zero restriction on the local two-variable quartic
there was paid in journal019. At every initial-wall corner of Sigma_T,
the deformed field is holomorphic on a full target ball and the wall is
a connected analytic graph after shrinking the ball. That wall graph
contains points from the strict past disk. The identity theorem therefore
continues zero to the entire local wall graph. This pays ALL initial
Dirichlet compatibility conditions, not only u=0 at a corner point.

The closed initial patch can be enlarged slightly within these paid
neighborhoods. In particular choose a small later apex neighborhood of Y
whose past intersections with t=t0 and the exterior stay in this enlarged
patch. Compactness and the strict source gap pay such an enlargement.
This is the domain needed for a local exterior mixed problem whose
solution is to be shown analytic near Y. Initial derivatives and corner
data come from the actual holomorphic field just constructed.

## 5. Scope and the next analytic estimate

This proves the initial-patch step proposed in coordinator025, including
the same full germ and all two-form source directions. The explicit
positive-q deformation also pays the overlaps simultaneously. It does
not require an assumption that isolated intersections can be removed in
an arbitrarily small collar: the positive shift, its entry path, its
actual ambient source radius and its source gap were specified.

It has not yet proved a full target extension at Y when S_0 is nonempty.
That requires analytic regularity of the constructed homogeneous
Dirichlet KG problem on P_M>0. The analytic energy argument being tested
uses Lorentzian Gaussian normal coordinates: their normal second-order
coefficient is exactly1, so tangential differentiation has no commutator
containing an uncontrolled second normal derivative. This offers an
actual factorial estimate from (C15), rather than an appeal to smooth
regularity or to an unnamed analytic trace.

Even if that argument succeeds, the resulting continuation can carry a
different source branch after the incidence interval. Packet003's exit
matching and packet004's possible actual periods are not bypassed. No
far-field contradiction or new unconditional competitor class follows
from this local initial-patch construction alone.
