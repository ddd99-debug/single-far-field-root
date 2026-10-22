# MAIN24 — full original-source normal logarithm on an actual regular vortex arc

Main personal carrying proof,2026-10-14. AUTHOR_UNVERIFIED.
This develops MAIN23's coefficient beyond the flat normal model. It is
not a native fact, a N contradiction, or a claim that every pair has a
regular rank-two zero arc. N08 independently owns the same assigned
test; no new dispatch or receipt of this later note is presumed.

## 1. Exact scope and assertion

Keep the original strictly nested pair, unit p, entire E, canonical
e_a, bounded phi_a and psi_a, source f_a=a psi_a and response v_a of
accepted ddd197d425ff2446. Put mu=rho a, rho=|U|. In a compact embedded
INTERIOR regular rank-two zero arc, choose arclength s and a smooth
orthonormal normal frame. In coordinates x=gamma(s)+y_j e_j(s),

 U(s,y)=D(s)y+O(|y|²),
 D=[[Re A,Re B],[Im A,Im B]],   detD!=0,  G=D^T D.

Here D y denotes the two real components of U. All compact subarcs
are separated from physical walls, endpoints of the larger chart and
other zero strata. The frame is not assumed torsion-free or constant.

Let phi denote a circle representative of the ACTUAL phi_a and put

 b=int_0^(2pi) phi(theta)(cos theta,sin theta)^T dtheta,
 c(s)=|detD(s)| D(s)^-1 b/(2pi).                         (24.1)

The candidate conclusion is the uniform normal expansion

 v_a(gamma(s)+y_j e_j(s))-v_a(gamma(s))
                  =(c(s).y)log|y|+O(|y|)               (24.2)

on every such compact subarc. The O(|y|) is uniform in normal direction.
The coefficient is unchanged by adding ANY fixed vector of the ENTIRE
E, including every multiplicity. No derivative of phi is assumed.
The same statement applies to each member of an epsilon-dependent E
family separately; no uniform bound on the smooth remainder of that
family is inferred.

The auxiliary identity theta_*(mu dx)=kappa dtheta, 2pi kappa=int mu>0,
is internally proved by testing div J=0 with chi_e(rho)H(theta): the
cutoff error is bounded by C|gradU|² on {0<rho<2e} and tends to zero.
All nonconstant phase Fourier moments vanish. Constant phase would
contradict the accepted original conormal-phase entrance. Consequently
the pushforward of a dx has density at least kappa/||rho||infty; a-null
and Lebesgue-null circle sets agree. Bounded phi_a therefore gives an
unambiguous L-infinity Lebesgue class in (24.1). This circle identity
is prior MAIN21/N07 mathematics, not claimed new here.

## 2. Pay the rough angular composition by an exact change of angle

For y=r v(alpha), v=(cos alpha,sin alpha), let g=v^TGv. Smooth Taylor
expansion and the two-by-two Cayley-Hamilton identity give

 rho²=r²g+O(r³),  mu=detG/g+O(r),
 a=detG/(r g^(3/2))+O(1).                              (24.3)

All estimates are uniform on the fixed compact chart. Tangential U
derivatives are O(r), and the metric/Jacobian errors are O(r); they do
not alter the displayed 1/r coefficient. Since detD is bounded away
from zero, alpha->arg U(s,r v(alpha)) is, for all sufficiently small r,
a smooth circle diffeomorphism of degree sign(detD). It and its inverse
are smooth in (s,r) down to r=0. This follows by writing U/r=Dv+O(r):
the leading angular derivative is detD/g, bounded away from zero.

Denote its inverse angle by alpha_r(s,theta), with absolute Jacobian.
For any smooth angular vector weight, the transformed coefficients
are smooth in (s,r,theta). In particular

 r a(s,r v(alpha_r)) v(alpha_r)|dalpha_r/dtheta|
                =|detD|D^-1 u(theta)+O(r),             (24.4)

where u(theta)=(cos theta,sin theta). At r=0 this uses
v=D^-1u/|D^-1u|, g=|D^-1u|^-2 and
|dalpha/dtheta|=g/|detD|. The O(r) in (24.4) is uniform.

In these EXACT coordinates the rough function is simply phi(theta),
not phi(theta+O(r)). Since p-e_a is smooth and equals its curve value
plus O(r), integration gives the actual first angular moment

 r int_0^(2pi) f_a(s,r v(alpha))v(alpha)dalpha
              =M(s)+O(r),
 M(s)=-|detD(s)|D(s)^-1 b.                              (24.5)

The constant p(gamma)-e_a(gamma) integrates to zero against u. Its
other angular source components are NOT discarded. Uniform boundedness
of phi pays the O(r) error in this integral, even if phi has no pointwise
continuity. Moreover M is smooth in s, since D is smooth and b is one
fixed global vector. A pointwise O(1) error for f_a relative to the
naively composed leading angle is neither needed nor asserted.
Also |f_a(s,y)|<=C/|y| on the tube, an immediate bound from (24.3).

## 3. Reduce the actual outgoing response to its local Newton potential

Use a smooth tube cutoff equal one on a neighborhood of the compact
subarc. The full accepted response is the free outgoing potential of
f_a minus the complete inner-wall outgoing Dirichlet correction.
The correction solves homogeneous Helmholtz on this separated tube,
so its normal increments are O(r). The source outside the cutoff is
separated from the smaller tube and has finite mass; its potential is
smooth there. Finally Phi_k-N=ik/(4pi)+O(|x|), N=1/(4pi|x|), has bounded
first derivatives locally; its convolution with this finite mass has
O(r) normal increments. Thus it suffices to compute the local Newton
potential W=N*(cutoff f_a). No inner/outer response is set to zero.

The bound |f_a|<=C/dist(x,C) gives the uniform source-mass estimate
int_B(x,l)|f_a|<=C l² in this tube. To verify it directly, use tubular
coordinates: a ball meeting C is contained in a cylinder of length
O(l) and radius O(l), whose integral of 1/r is O(l²); a ball at
distance>=2l from C has integral at most Cl³/dist(x,C)<=Cl².
For intermediate distances enlarge to a meeting cylinder. Smooth
Jacobian factors are uniformly bounded. This estimate also holds for
the absolute value of the cut-off density.

Fix x0=gamma(s), h=y_j e_j(s), r=|h|. Split the potential increment
at |x'-x0|=4r. The near part is O(r): dyadic annuli centered at x0
and x0+h, with the mass estimate, bound each Newton potential there
by Cr. On the far part Taylor expansion of N gives

 W(x0+h)-W(x0)
   =h.int_(|x'-x0|>4r) grad N(x0-x')f_a(x')dx'+O(r).   (24.6)

Indeed the error is bounded by
Cr² int_(distance>4r) distance^-3 |f_a|, which is O(r)
by the same dyadic mass bound. Fixed cutoffs and separated parts add
only O(r). This is an absolute error estimate, not a differentiability
assumption on W or on phi.

## 4. The complete curved gradient integral and its coefficient

Write x'=gamma(s+t)+rho v_j(alpha)e_j(s+t) in a fixed small chart.
Set R=(t²+rho²)^1/2. Taylor expansion of the embedding gives

 (x'-x0).e_j(s)=rho v_j(alpha)+O(R²),
 |x'-x0|=R(1+O(R)),  dx'=(1+O(rho))rho drho dalpha dt.

The normal component of grad N(x0-x') is therefore
rho v_j/(4pi R³)+O(1/R), with the positive sign from differentiating
1/|x-x'| at x=x0. The geometric error contributes a bounded integral:
|f_a|<=C/rho cancels the polar Jacobian, and
int drho dt/R is finite. The Jacobian error in the main kernel has
the same bound. All curvature, frame and longitudinal corrections
are thus paid, not treated as another logarithmic coefficient.

Replacing the actual radial exclusion by R>4r changes the gradient
integral by O(1): the symmetric difference lies in R comparable to r,
and its integral is bounded by the mass estimate times C/r². One may
likewise use a fixed rectangular chart cutoff; differences away from
the center are uniformly bounded. Using the EXACT moment (24.5),
the remaining normal integral is

 (1/(4pi)) int_(R>4r) rho [M(s+t)+O(rho)]/R³ drho dt.  (24.7)

The O(rho) remainder is integrable uniformly, since
int rho²/(t²+rho²)^(3/2) drho dt is finite on the rectangle.
Replacing M(s+t) by M(s) also costs O(1): M is smooth, and
int rho |t|/(t²+rho²)^(3/2) drho dt is finite. This is where the
exact angular change of variables avoids differentiating phi.

For rho>=4r, integration in t gives 2/rho+O(rho) away from a fixed
outer cutoff. For 0<rho<4r, restricting to R>4r gives a uniformly
bounded double integral. Consequently (24.7) equals

              M(s)/(2pi) log(1/r)+O(1).                (24.8)

Combining (24.6) and (24.8) gives (24.2), since c=-M/(2pi).
All estimates are uniform on the compact subarc. The proof uses the
actual rough canonical source, not a frozen arbitrary angular load.
Smooth E additions have O(r) normal increments and leave c unchanged.

## 5. Full canonical and original-source meaning; no extra physical sign

The normal equations F_a(U)=F_a(bar U)=0 imply

 b=(1/kappa)int_Omega a(p-e_a)(Re U,Im U)^T dx.          (24.9)

Indeed subtracting phi in either real-phase integral gives zero, and
theta_*(mu dx)=kappa dtheta evaluates its phi part. This relation
retains the full resonance minimizer and does not say b=0. The actual
outer source identity p=S_+r in D_+ further writes the SAME vector as

 b=(1/kappa)int_Omega a(S_+r-e_a)(Re U,Im U)^T dx,       (24.10)

and p=U+S_-q gives its complete inner-source version. These are
legitimate original layer identities, not continuation of U through
material. Every volume integral is absolutely convergent by bounded
fields and a in L1. No q/r value or E coefficient is adjustable.

The vector b is shared by ALL regular interior vortex arcs of this
same field/canonical projection. Thus if b!=0, c(s)!=0 on every
such arc; the supremum of the normal increment has a strictly positive
r|log r| leading coefficient on each compact chart, and no smooth
E correction can make that response C1 there. If b=0, the proved
normal increment is O(r) on each such chart; no full gradient or
global regularity assertion follows from that alone.

This does not create the missing N contradiction. The actual response
is allowed this logarithmic gradient. Even after its curve trace is
matched by an E function, rlogr increments have FINITE local weighted
quotient energy: dividing by rho~r leaves log r, and rho² times its
squared normal derivative is locally integrable. MAIN22's logarithmic
trace-distance cost concerns the curve VALUE, a separate quantity.
Neither (24.9) nor (24.10) forces b or that value-distance to vanish
or be nonzero. Outer nonradiation, every required nodal trace and the
opposite inner-plane return all remain unpaid. Degenerate zeros and
wall divisors are outside this local regular-arc assertion.

The coefficient is coordinate-consistent: rotating the chosen real
phase of U rotates D and b by the same orthogonal matrix; changing
the normal frame transforms D and y oppositely. The physical vector
sum_j c_j e_j and (24.2) are unchanged. No model computation, new
external theorem, physical source variation or native acceptance is
used in this main proof attempt.
