Run_id: 20260909T013709Z_d8872ccb9a18. Statement: # Statement: exact flat-correction range and parameter tests

Use frequency k=1, a<b the first two positive roots of j_1,
Psi(theta)=theta_x+i theta_y, t=theta_z, U_0=j_1(r)Psi,
kappa_R=j_1'(R), R=a,b, h_l=j_l+i y_l,
E_l=(2l+1)!! and Y_l=Psi P_l'(t), l>=1.

Let E be the globally smooth complex Helmholtz solutions on R^3,
with the C-infinity compact-open topology. Let O_a be the outgoing
Helmholtz solutions for r>a, smooth up to r=a. Let H be the
distribution-Herglotz subspace of E:
v(x)=<g(omega),exp(i x.omega)>, g in D'(S^2).
It is not restricted to finite measures. Shape functions f_a,f_b
are arbitrary real C-infinity sphere functions. Define

    L(v,s,f_a,f_b)_R=(v+s)(R theta)+kappa_R Psi f_R.

“Rapid” means faster decay than every negative power of l.
“Supergeometric” means sup_l T^l|c_l|<infinity for every T>0.

1. Coefficient criteria. In the +1 azimuthal sector, the regular
   field sum z_l j_l(r)Y_l is in E exactly when z_l/E_l is
   supergeometric; it is in H exactly when z_l is polynomially
   bounded. The outgoing field sum d_l h_l(r)Y_l is in O_a exactly
   when d_l h_l(a) is rapid. Norm factors
   ||Y_l||_2^2=4pi l(l+1)/(2l+1) change none of these classes.

2. Exact range with arbitrary real shape freedom. For any real
   rapid sequence q_l, l>=2, put
   Q_a=0 and Q_b=i sum_(l>=2)q_l Y_l. Then

       Q in L(E,O_a,real smooth shapes)
                           iff q_l is supergeometric;
       Q in L(H,O_a,real smooth shapes)
                           iff E_l b^(-l)q_l is polynomially bounded.

   These loads satisfy the full three-component degree-one trace
   resonance condition before any shape corrections.
   In particular q_l=eta^l, 0<eta<1, gives analytic
   resonance-compatible data outside the entire range.
   The choice q_l=(2b)^l/E_l gives entire-angular data in the
   entire range but outside the distribution-Herglotz range.
   Multiplying either load by exp(-1/epsilon^2), zero at epsilon=0,
   gives a smooth-flat boundary-valued family retaining the
   respective nonzero-parameter range property.

3. Failure of a continuous inverse family despite pointwise
   finite-Herglotz range. Fix 0<eta<1 and a real smooth bump rho
   supported in [-1,1] with rho(0)=1. Set t_n=2^(-n),
   delta_n=t_n/8 and L_n=n^2, n>=2. For t>0 put

       Q_a(t)=0,
       Q_b(t)=i sum_(n>=2)rho((t-t_n)/delta_n)eta^(L_n)Y_(L_n),

   and put Q(t)=0 for t<=0. This is C-infinity and flat at zero
   in C-infinity(S^2)^2, with zero degree-one projections.
   Every value has a preimage with a finite-harmonic smooth
   Herglotz density. Nevertheless there is no family of preimages
   for which v(t) is continuous at zero in E and s(t,a .) is
   continuous at zero in L^2. The real shape functions may be
   arbitrary and need not be continuous. In fact the proof
   excludes even boundedness of these two field norms along
   the specified t_n, using one fixed radius r>b/eta.

4. An exact nonlinear positive test in a restricted auxiliary
   incident sector. For real e sufficiently small let

       V_e=Psi[j_1(r)+3e t j_2(r)].

   This has a finite-harmonic smooth Herglotz density.
   There are real analytic functions g_R(e,t), R=a,b, defined
   on a neighborhood of e=0, -1<=t<=1, such that

       V_e((R+g_R(e,t))theta)=0 on the whole sphere,
       g_R(e,t)=3et-18e^2 t^2/R+O(e^3)

   in every fixed sphere derivative norm.
   The associated radial obstacles D_a(e),D_b(e) are positive,
   strictly nested, distinct bounded one-sided real analytic
   deformed balls with connected individual exteriors.
   Their physical scattered fields for the common incident V_e
   are both zero, and hence their full complex far fields agree
   exactly and are zero.

   The approximate graphs R+3et have actual boundary defects
   (18kappa_R/R)e^2 t^2 Psi+O(e^3), nonzero for small e!=0.
   Taking e=exp(-1/epsilon^2), zero at epsilon=0, the real
   graph corrections g_R(e,t)-3et are C-infinity-flat and remove
   those nonzero flat defects exactly.

Scope. Items 1–3 concern a fixed base linearization and deliberately
chosen loads. They assert no range classification for a nonlinear
moving-boundary map, and do not identify these loads with the
specific flat residual of any canonical/Borel assembly. Item 4
has a different variable auxiliary illumination; its first
epsilon derivative is zero, not p-U_0, and every V_e vanishes
on the real z axis, unlike a coefficient-one plane wave.
None of these assertions settles the original fixed-plane
obstacle uniqueness/exact-pair alternative or a continuation
of the prescribed plane tangent to that plane.

PROOF.md supplies the complete proof, including the all-degree
radial resonance argument and the outgoing/entire convergence
claims. No old verification verdict or numerical cutoff is
a mathematical premise.

. Proof:
# Exact flat-correction tests at a dipole shell: complete independent proof

This is an independent reconstruction of FC1–FC4 in the observed native
FLAT_CORRECTION_ATTACK.md, SHA-256
fa726e019f19df5f307991c4cd904064baf5f75e950dc983d4c630e08eb499a3.
It supplies the radial and coefficient arguments in full. No previous
verification verdict, canonical plane-tangent construction, infinite
formal recursion, or Borel construction is a premise. The accompanying
STATEMENT.md is the precise statement to submit with this proof.

## 1. Definitions and the full linear map

Use frequency one. Let a<b be the first two positive roots of the spherical
Bessel function j_1. Put Psi(theta)=theta_x+i theta_y, t=theta_z,
U_0(r,theta)=j_1(r)Psi(theta), and kappa_R=j_1'(R), R=a,b.
Let h_l=j_l+i y_l, D_l=(2l-1)!! and E_l=(2l+1)!!.

The incident space E consists of all globally smooth complex solutions of
(Delta+1)v=0 on R^3, with the C-infinity topology on compact real sets.
The outgoing space O_a consists of outgoing solutions on r>a, smooth up
to the sphere r=a. No entire extension of an arbitrary element of O_a
towards the origin is assumed. H is the space of distribution-Herglotz
fields <g(omega),exp(i x.omega)> with g in D'(S^2).
A smooth density in particular defines a finite complex measure.

For arbitrary real smooth f_a,f_b define the real-linear map

    L(v,s,f_a,f_b)_R=(v+s)(R theta)+kappa_R Psi(theta)f_R(theta).    (1.1)

These are the first derivatives of the two whole boundary traces at the
base field and spheres. The conclusions below are about this fixed map;
a nonlinear inverse at perturbed surfaces is not inferred.

Write Y_l=Psi P_l'(t), l>=1. These are pure degree l, azimuthal order +1
harmonics, with

    N_l=||Y_l||_2^2=4 pi l(l+1)/(2l+1).                            (1.2)

Indeed the Legendre equation, multiplied by P_j and integrated by parts,
gives the orthogonality of P_l' in weight 1-t^2, and diagonal norm
2l(l+1)/(2l+1); integration in phi supplies the factor 2 pi.
Here and below coefficients in this unnormalized basis differ from
orthonormal spherical coefficients only by sqrt(N_l).
A sequence is rapid if every polynomial times it is bounded, and is
supergeometric if sup_l T^l |c_l|<infinity for every T>0.
Polynomial normalization changes neither class.

## 2. Whole radial estimates and every finite resonance

All radial facts used later are proved here. The regular series is

    j_l(r)=r^l/E_l sum_(s>=0) (-r^2/4)^s/[s!(l+3/2)_s].             (2.1)

It follows by substitution of r^l sum a_s r^(2s) into the radial ODE,
with its usual leading coefficient 1/E_l. It converges normally on
complex compact r-sets and its normalized sum tends to one uniformly
on each such compact as l tends to infinity. For example its difference
from one is bounded by exp(|r|^2/[4(l+3/2)])-1.

The finite outgoing formula is

    h_l(r)=(-i)^(l+1)e^(ir)/r
             sum_(q=0)^l i^q(l+q)!/[q!(l-q)!(2r)^q].              (2.2)

It follows from h_0=-i e^(ir)/r, h_1=-e^(ir)(1+i/r)/r and the
recurrence h_(l+1)=(2l+1)h_l/r-h_(l-1), by direct substitution.
Reversing this finite sum gives

    i r^(l+1)h_l(r)/D_l
       =e^(ir) sum_(s=0)^l (-ir)^s p_(l,s)/s!,
    p_(l,s)=product_(q=0)^(s-1) 2(l-q)/(2l-q).                    (2.3)

The empty product equals one; 0<p_(l,s)<=1 and p_(l,s)->1 for each
fixed s. The dominating series M^s/s! proves convergence in (2.3)
to one uniformly on each compact complex r-set. In particular, for
positive real radii in a fixed compact interval,

    j_l(r)=r^l/E_l (1+o(1)),
    y_l(r)=-D_l r^(-l-1)(1+o(1)).                                (2.4)

For use in the all-degree phase proof, set Q_l(r)=r^2|h_l(r)|^2
on the positive real axis. Its exact finite expansion is

    Q_l(r)=sum_(q=0)^l C_(l,q)r^(-2q),
    C_(l,q)=(l+q)!/(l-q)! * binom(2q,q)/4^q.                     (2.5)

Here is also a direct derivation, without a sign assumption on a
product expansion. Set u=r h_l and L=l(l+1). The radial equation
u''+(1-L/r^2)u=0 implies

    Q'''+4(1-L/r^2)Q'+4L Q/r^3=0.

Formula (2.2) makes Q a finite even polynomial in 1/r with constant
term one. Substitution into this third-order identity gives

    C_(l,q+1)/C_(l,q)
       =(2q+1)[L-q(q+1)]/[2(q+1)].

This uniquely gives (2.5), terminates at q=l, and proves positivity.
In particular Q_0=1, Q_1=1+r^(-2), Q_l>Q_1 for l>=2, and
the last coefficient is D_l^2. Thus h_l never vanishes for r>0 and

    |h_l(r)|>=D_l r^(-l-1).                                      (2.6)

The Wronskian is j_l y_l'-j_l' y_l=1/r^2. To verify its constant,
the ODE first makes r^2 times it constant and (2.2), or the
large-r finite leading sine/cosine terms, gives one. Therefore a
continuous argument alpha_l of h_l has alpha_l'=1/Q_l>0.

The roots of j_1=(sin r-r cos r)/r^2 obey tan r=r.
Its first two positive roots are uniquely in (pi,3pi/2) and
(2pi,5pi/2): tan r-r is strictly increasing between its vertical
asymptotes, with the indicated endpoint signs; on (0,pi) it has
no positive zero of sin r-r cos r. Consequently

    a=pi+arctan a, b=2pi+arctan b,
    pi<b-a<3pi/2.                                                (2.7)

The phase alpha_1 increases by exactly pi between a,b. Its real
part j_1 vanishes at the endpoints and nowhere between, and h_1
never vanishes. For l>=2, Q_l>Q_1 yields a phase increment strictly
between zero and pi. Hence

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a)>0, l>=2.                    (2.8)

For l=0, Delta_0=sin(b-a)/(ab) is nonzero by (2.7); for l=1
it is zero. This establishes the full resonance list.

Substituting (2.4) into Delta_l, and using
D_l/E_l=1/(2l+1), proves

    Delta_l=(b/a)^l/[a(2l+1)](1+o(1)).                            (2.9)

The smaller term has relative factor (a/b)^(2l+1)(1+o(1)).
All asymptotic multipliers here are bounded and bounded away
from zero on a sufficiently large tail. Finite nonresonant
degrees are controlled by (2.8), rather than by a numerical cutoff.
Finally kappa_R=cos R is nonzero: differentiation of j_1 and
sin R=R cos R give the formula, and cos R cannot vanish at a root.

## 3. Coefficient criteria, including the actual outgoing condition

A field in E has, in the +1 azimuthal sector, the expansion
sum z_l j_l(r)Y_l. Projection onto Y_l gives the radial ODE;
smoothness at the origin excludes its y_l solution.
Orthogonality on any sphere of fixed radius r gives

    |z_l j_l(r)|sqrt(N_l)<=||v(r .)||_2.

By (2.4), j_l(r)>=r^l/(2E_l) for all sufficiently large l.
Since r can be arbitrarily large, z_l/E_l is supergeometric.

Conversely that condition gives an entire field, in fact holomorphic
on C^3. To check the origin as well as complex compacts, let
H_l(x)=r^lY_l(theta), a homogeneous harmonic polynomial. The full
solid-wave identity is

    j_l(r)Y_l(theta)
       =H_l(x) sum_(s>=0) (-1)^s(x.x)^s/
                             [2^s s!(2l+2s+1)!!].                (3.1)

On each complex ball |x|<=M, the finite Legendre formula for H_l
bounds it by C^l(1+l)^q M^l, for a fixed q. The remaining series
has magnitude at most E_l^(-1) exp(C_M/(2(2l+3))).
This proves normal convergence of this sector field and all derivatives
on every complex compact. In particular the +1 azimuthal projection
of any field in E has this extension, by equality of its spherical
projections. No complex continuation hypothesis on the outgoing
field is used.

For H, the precise criterion is polynomial growth of z_l.
On the sphere, normalized harmonics and their fixed derivatives
have polynomial bounds in l. One proof uses the addition formula
for their pointwise norm and the rotation generators, whose
operator norm in degree l is at most sqrt(l(l+1)); local spatial
derivatives are finite smooth combinations of rotation words.
A finite-order distribution therefore has polynomial harmonic
coefficients. Conversely a polynomially growing coefficient
sequence defines a distribution: repeated application of the
spherical Laplacian to a test function makes its coefficients
decay faster than every power, including the degree multiplicity.
The Funk–Hecke identity, with bilinear distribution pairing, is

    int exp(i x.omega)Y_l(omega)domega
                 =4 pi i^l j_l(r)Y_l(theta).                     (3.2)

It can be checked by rotational invariance and the integral
Legendre formula for j_l. Thus polynomial z_l correspond exactly
to distribution densities; the harmless phase i^l and norm factors
do not change polynomial growth. For a finite sequence the density
is the smooth function sum z_l Y_l/(4 pi i^l).

For an outgoing solution smooth to r=a the +1 sector is
sum d_l h_l(r)Y_l, and d_l h_l(a) is rapid.
Here the usual necessity of a pure outgoing radial solution can
be obtained from the radial ODE and the Sommerfeld condition,
one degree at a time.

The converse, used below, includes a uniform radiation estimate.
If t_l=d_l h_l(a) is rapid, (2.2) and the reversed-sum estimate give
for real r>=a

    sum_(q=0)^l (l+q)!/[q!(l-q)!(2r)^q]
                                      <=e^a D_l a^(-l).
    |h_l(r)|<=e^a D_l a^(-l)/r,
    |r(partial_r-i)h_l(r)|<=(l+1)e^a D_l a^(-l)/r.                 (3.3)

The second line follows by differentiating e^(ir)r^(-q-1).
By (2.6), |d_l|D_l a^(-l)<=a|t_l|. Since all fixed derivatives
of Y_l grow at most polynomially, (3.3) summed over l yields
u=O(1/r) and r(partial_r-i)u=O(1/r), uniformly in angle.
Thus the sum is outgoing. The finite polynomial formula gives
all fixed radial derivatives on a<=r<=M bounded by polynomial
factors times |t_l|; alternatively differentiate (2.2) a fixed
number of times. All such series converge smoothly to the boundary.
No unproved interchange of an infinite sum and a large-radius
asymptotic is needed.

These arguments establish every criterion in FC1. They also apply
to projections of fields with other azimuthal sectors present.

## 4. The shape-invariant block and its complete range

Let q_l, l>=2, be real and rapid, and prescribe

    Q_a=0, Q_b=i sum_(l>=2)q_lY_l.                                (4.1)

Take arbitrary real smooth shape functions in (1.1).
The +1 azimuthal projection of Psi f_R is Psi times the azimuthal
average of f_R. This average is real. Its expansion in the real
orthogonal polynomials P_l', with weight 1-t^2, has real
coefficients. Therefore no such shape term contributes to the
imaginary coefficients in the +1 sector. This includes completely
nonaxisymmetric shapes: their other azimuthal modes go to other
sectors and cannot change this projection.

Let z_l,d_l be the incident/outgoing +1 coefficients. On real radii,

    Im(z_l j_l+d_l h_l)
                     =(Im z_l+Im d_l)j_l+(Re d_l)y_l.

Hence the whole equations L=Q necessarily give, for l>=2,

    Im z_l+Im d_l=A_l=-q_l y_l(a)/Delta_l,
    Re d_l=B_l=q_l j_l(a)/Delta_l.                                (4.2)

All A_l,B_l are real. Sections 2–3 show that

    A_l=E_l b^(-l)q_l(1+o(1)),
    B_l=q_l a^(2l+1)/(D_l b^l)(1+o(1)).                           (4.3)

These statements mean fixed multipliers tending to one, including
when q_l=0; they are not relative assertions dividing by a zero load.

If v is entire, z_l/E_l is supergeometric. Rapid outgoing trace
and (2.6) give |d_l|<=C_N (1+l)^(-N)a^(l+1)/D_l.
Thus d_l/E_l is supergeometric as well, because D_lE_l grows
faster than every exponential (already D_l>=l! and
E_l>=(l+1)! suffice). Equation (4.2) forces A_l/E_l
supergeometric; (4.3) forces q_l supergeometric.
If v is distribution-Herglotz, z_l is polynomially bounded,
while d_l is rapid, so A_l is polynomially bounded. By (4.3)
this is exactly polynomial boundedness of E_l b^(-l)q_l.

Both conditions suffice for the whole equations, not just their
invariant projection. Define

    z_l=i A_l, d_l=B_l,
    v=sum i A_l j_lY_l, s=sum B_l h_lY_l,
    f_R=-kappa_R^(-1)sum B_l j_l(R)P_l'(t).                       (4.4)

The imaginary traces follow from (4.2). The real trace of v+s is
sum B_l j_l(R)Y_l, exactly cancelled by the real f_R.
If q is supergeometric, v is entire by Section 3.
The trace B_l h_l(a) is bounded by a constant times
|q_l|(a/b)^l, up to finitely many modes, and hence rapid.
The shape series is real smooth, since its coefficients decay
rapidly and fixed derivatives of P_l' have polynomial bounds.
For the weighted-polynomial condition v is H, by the same
construction and criterion; this stronger condition also implies
q supergeometric. Thus the exact equivalences are proved:

    Q in L(E,O_a,real smooth shapes) iff q is supergeometric;
    Q in L(H,O_a,real smooth shapes)
                iff E_l b^(-l)q_l is polynomially bounded.       (4.5)

Neither assertion characterizes finite-measure Herglotz densities
by polynomial coefficients. H in the second equivalence is the
finite-order-distribution class.

Because the load has only l>=2, P_1 Q_a=P_1 Q_b=0. It satisfies
the full three-component l=1 trace compatibility, and thus the
weaker one-real-dimensional current condition, before any shapes
are added. No finite resonance is concealed by the test.

## 5. Two explicit range countertests

For 0<eta<1 let q_l=eta^l. This is rapid but not supergeometric.
The derivative of the Legendre generating series gives

    Q_b=i Psi[eta(1-2eta t+eta^2)^(-3/2)-eta].                     (5.1)

Alternatively its convergent harmonic series defines exactly
the same load, so no generating-function citation is required
to define the counterexample. Its nearest real branch point
is (eta+eta^(-1))/2>1; hence it is real analytic near the sphere.
It satisfies the entire l=1 resonance condition but has no
entire-incident preimage, even with arbitrary real smooth shapes.
Scalar multiplication by exp(-1/epsilon^2), extended by zero at
zero, produces a C-infinity-flat smooth-boundary-valued family,
still outside the range at each nonzero parameter.

In contrast q_l=(2b)^l/E_l is supergeometric, so its load belongs
to the entire range and extends holomorphically to the complex
angular quadric. Its weighted sequence E_l b^(-l)q_l=2^l is
not polynomially bounded, so it has no distribution-Herglotz
preimage. The same scalar flat multiplication preserves this
distinction.

These are chosen loads, not the actual residual of the canonical
plane-tangent or any prescribed Borel assembly.

## 6. Pointwise finite-Herglotz range without a continuous inverse family

Fix eta in (0,1), a real C-infinity bump rho supported in [-1,1]
with rho(0)=1, and set

    t_n=2^(-n), delta_n=t_n/8, L_n=n^2, n>=2.
    Q_a(t)=0,
    Q_b(t)=i sum_(n>=2)rho((t-t_n)/delta_n)eta^(L_n)Y_(L_n)
                                                        for t>0, (6.1)

with Q(t)=0 for t<=0. The support intervals are pairwise disjoint,
so at every nonzero t at most one term occurs.
A fixed parameter derivative order k and sphere derivative order m
of its nth term are bounded by

    C_(k,m)2^(nk) n^M eta^(n^2).                                 (6.2)

For every additional power p this is o(2^(-np)).
Since t is comparable to 2^(-n) on that term's support, every
derivative extends continuously as zero at zero, flat in each
smooth boundary seminorm. Off the accumulating endpoint
the definition is manifestly smooth, including support edges.
Each value has at most one harmonic and (4.4) supplies a
finite-harmonic smooth-Herglotz preimage.

Suppose nevertheless that preimages could be chosen with v(t)
continuous at zero in E and s(t,a .) continuous there in L^2.
No continuity or bound of their real shape functions is assumed.
Choose one fixed real radius r>b/eta. At t=t_n and l=L_n,
the forced identity (4.2) and orthogonality imply

    |A_l j_l(r)|sqrt(N_l)
       <=||v(t_n,r .)||_2
           +||s(t_n,a .)||_2 |j_l(r)|/|h_l(a)|.                  (6.3)

Indeed |A_l|<=|z_l|+|d_l|, and the two relevant coefficients
are bounded by the respective L^2 norms on those spheres.
Continuity at zero bounds both norms uniformly.
The ratio on the right tends to zero: its magnitude is at most
C a^(l+1)r^l/(D_l E_l). But (2.4) and (4.3) give the lower bound

    |A_l j_l(r)|sqrt(N_l)>=c sqrt(N_l)(eta r/b)^l
                                           tending to infinity. (6.4)

This is a contradiction. It even excludes preimages satisfying
just those two local boundedness conditions along this sequence.
The obstruction belongs to the topology of this fixed linear
range problem. It does not decide the behavior of a correlated
nonlinear residual or an exact solution manifold.

## 7. A genuine exact flat correction with finite smooth Herglotz illumination

For a real scalar e, define the finite regular-wave field

    V_e(x)=j_1(r)Psi+e j_2(r)Psi P_2'(t)
          =Psi[j_1(r)+3 e t j_2(r)].                             (7.1)

It is entire, and (3.2) gives the smooth density

    g_e(omega)=(4pi)^(-1)[i^(-1)Psi(omega)
                     +e i^(-2)Psi(omega)P_2'(omega_z)].           (7.2)

For R=a,b consider the real scalar equation

    F_R(g,e,t)=j_1(R+g)+3 e t j_2(R+g)=0.                         (7.3)

At g=e=0 its g derivative is kappa_R!=0, uniformly in t in [-1,1].
The finite-dimensional real analytic implicit-function theorem,
applied on a neighborhood of this compact interval, supplies
one common e_0>0 and unique small real analytic g_R(e,t).
Local solutions coincide by their small-solution uniqueness;
this also proves a single solution on an open neighborhood of
the entire parameter interval. All fixed derivative bounds
are uniform after decreasing e_0.

At the roots, the recurrence and radial ODE give

    j_2(R)=-kappa_R, j_2'(R)=3kappa_R/R,
    j_1''(R)=-2kappa_R/R.

Therefore Taylor substitution in (7.3) yields

    g_R(e,t)=3 e t-18 e^2 t^2/R+O(e^3),                          (7.4)
    V_e((R+3 e t)theta)
                    =(18kappa_R/R)e^2 t^2 Psi+O(e^3).            (7.5)

For clarity, with g=3et+c e^2, the e^2 coefficient of F_R is
kappa_R c+(kappa_R/R)(-9+27)t^2, so c=-18t^2/R.
The remainders hold in every fixed sphere derivative norm by
the analytic implicit solution. At a fixed real direction
with t Psi!=0, the leading coefficient in (7.5) is nonzero.
Thus the approximate graphs have an actual nonzero defect.

After reducing e_0, R+g_R remains positive and the difference
of the b and a radii stays greater than (b-a)/2. Hence

    D_R(e)={r theta:0<=r<R+g_R(e,theta_z)}

is an open bounded star-shaped ball with real analytic, one-sided
boundary; the origin is an interior point. The two obstacles are
strictly nested and distinct. A positive radial graph has connected
exterior: every exterior point can be moved radially out to a
large common sphere, which is connected.

Equation (7.3) proves whole-boundary zero of V_e on both surfaces,
including the poles. Thus s=0 is a radiating scattered field for
each obstacle with that common incident V_e. It is the physical
one by exterior Dirichlet uniqueness. A short justification of
the uniqueness used here is as follows. If an outgoing solution
w has zero inner Dirichlet data, Green's identity on a truncated
exterior gives zero imaginary outer flux. At an enclosing sphere,
expand w=sum d_lm h_l(r)Y_lm. The Wronskian implies the imaginary
flux equals sum |d_lm|^2 in an orthonormal basis, since
r^2 Im(conj(h_l)h_l')=1. Smooth traces justify the sum.
It follows that every d_lm is zero. Unique continuation in the
connected exterior gives w=0. This argument also shows that the
two scattered far fields in the construction are exactly zero.

Finally let e(epsilon)=exp(-1/epsilon^2) for epsilon!=0 and e(0)=0.
The exact correction from the approximate radius R+3e t is
g_R(e,t)-3e t. It is C-infinity-flat in epsilon in every fixed
sphere norm: (7.4) writes it as e^2 times a smooth function of
e,t, and differentiation introduces only polynomial powers of
1/epsilon times such exponentials. It removes the nonzero flat
defect (7.5) exactly, not just through finitely many orders.

This is an auxiliary incident family. Its derivative at zero
in epsilon vanishes; it does not have the prescribed tangent
p-U_0. Moreover V_e vanishes on the entire real z axis, while
a coefficient-one plane wave is nowhere zero, so no member is
that incident plane. The zero-field choice is not being used:
V_e is a nontrivial field with a degree-one coefficient fixed
equal to one.

## 8. Precisely excluded inferences and dependency boundary

Sections 4–6 disprove universal solvability or continuity claims
for the stated unrestricted load spaces of the fixed linear map.
They do not identify any chosen countertest with the specific
flat defect generated by a canonical/Borel construction. Section 7
is a positive example in a phase-aligned, variable-illumination
subclass. It does not supply the prescribed plane tangent,
a continuation to that plane, or a fixed-plane counterexample.

The proof above includes all radial, harmonic-coefficient,
projection, tail, parameter, and graph arguments carrying
FC1–FC4. It uses only the ordinary finite-dimensional analytic
implicit-function theorem, the radial Helmholtz ODE, basic
spherical harmonic calculus, and elliptic unique continuation
in the explicit standard form stated in Section 7.
It needs no retained numerical certificate or old full-problem
claim. The older finite-order and linear-scale proofs were read
for provenance and comparison; none of their unproved assertions
is left as a hypothesis of this reconstruction.


# Fresh complete verification boundary

Verify the ENTIRE four-part statement and complete self-contained proof, with no old verification label or canonical seed as premise. Check all-degree radial identities, reversed Hankel sum, phase/nonresonance list and signs, both directions of entire/distribution-Herglotz/outgoing coefficient criteria including uniform Sommerfeld and boundary smoothness. Verify that arbitrary REAL smooth shape freedom in every azimuthal sector cannot change the chosen imaginary m=1 block, both range iff directions, all explicit infinite countertests and parameter quantifiers, and the no-continuous-preimage contradiction allowing arbitrary noncontinuous shapes. Verify the actual nonzero entire smooth-Herglotz phase-aligned illumination, exact scalar implicit graph with full boundary zero including poles, nonlinear flat repair and actual scattered fields exactly zero for the two admissible nonempty radial obstacles. Explicitly retain that illumination varies, never equals a coefficient-one plane, has the wrong first tangent, and the tested loads are not the particular canonical Borel residual. No original uniqueness or fixed-plane physical pair is asserted. All elementary carrying calculations are included, not just a finite numerical cutoff.


Use AGENTS.md to verify the above proof for the statement.