# Actual-density complex rotations: author derivation

Status: AUTHOR_RESEARCH; no independent verification. This is a new
candidate all-order estimate, not an assumption named W. The full C155
target remains open beyond the explicitly stated interval.

## 1. Objects and proposed bound

Put A(theta)=sum theta_j^4, R(theta)=[2/(1+sqrt(1+4A(theta)))]^(1/2),
r_*=[(sqrt(5)-1)/2]^(1/2), Rmax=[(sqrt(21)-3)/2]^(1/2).
For D=rho K, gamma is the ACTUAL obstacle-outward normal derivative of
the total Dirichlet field with p(x)=exp(ik d.x), k>0, |d|=1.
Set J(theta)dtheta=dS_(rho R(theta)theta), g=J gamma, and

    J_l(t)=(2l+1)!! t^(-l) j_l(t),
    M_lm=rho^l int_S2 g(theta) R(theta)^l
                         J_l(k rho R(theta)) conjugate(Y_lm(theta))dtheta.

All harmonics are orthonormal for the usual area measure on S2. Define

    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2),       b0=Rb exp(-1/20).

The proposed conclusion is, for every fixed rho>0,k>0,d, and EVERY l>=0,

    ||M_l||_2 <= C(rho,k,d) sqrt(2l+1) (rho b0)^l,       (ROT)
    b0 < 125/147 < sqrt(sqrt(3)-1)=sqrt(2)q.

The constant is finite and independent of l and all multiplicities.
It is specified by the inverse norms of the explicit full operator below,
on a compact certified parameter set; no weighted inverse is assumed.

## 2. Exact chart distinction

For a real unit axis n let L_z=exp(z J_n), where J_n x=n cross x.
Then L_z^T L_z=I and det L_z=1 for complex z. For z=t+iy define

    A_z(theta)=A(L_z theta),   R_z=R(A_z),
    H_z(theta)=rho R_z(theta)L_z theta,
    F_z(theta)=L_z^(-1)H_z(theta)=rho R_z(theta)theta.

H_t is a reparametrization of the SAME physical surface for real t.
F_t is its co-rotated chart. Distances and normal contractions of the
Helmholtz kernel may be computed on F_z by complex orthogonal invariance.
The illumination must be p_z=exp(ik d.H_z), not exp(ik d.F_z).

The oriented surface vector and scalar area of F_z are

    N_z=rho^2 R_z^2 (theta-grad_S log R_z),
    J_z=(N_z.N_z)^(1/2),       n_z=N_z/J_z.

The branch of J_z is positive on the real axis. Section 3 proves that
it exists throughout the strip. The physical normal of H_z is L_z n_z
and its area factor is J_z. For real t, J_t(theta)=J_0(L_t theta).

## 3. Uniform complex chord certificate

The trigonometric polynomial t->A_t(theta)-3/5 has degree at most four
and real sup norm <=2/5. The vector-valued polynomial
t->grad_S A_t(theta) also has degree at most four and real norm <=2:
writing u_j=theta_j^2, its squared norm is
16(sum u_j^3-(sum u_j^2)^2)<=16(A-A^2)<=4.
These facts remain true for every rotation axis.

The degree-four Bernstein inequality, iterated, bounds every r-th
t-derivative by 4^r times the real sup norm. The same assertion for
vectors follows by scalar duality. Taylor expansion in iy therefore gives,
uniformly for |y|<=sigma,

    |A_(t+iy)-A_t| <= (2/5)(exp(4sigma)-1),
    |grad A_(t+iy)-grad A_t| <= 2(exp(4sigma)-1),
    Re A_(t+iy) >= 1/3-(2/5)(cosh(4sigma)-1).

One can verify the precise Bernstein input directly: for a trigonometric
polynomial T of degree n>=1, let x_r=(2r-1)pi/(2n), 1<=r<=2n, and
c_r=(-1)^(r+1)/(4n sin^2(x_r/2)). Finite geometric-series differentiation
gives sum_r c_r exp(ij x_r)=ij for -n<=j<=n. Thus
T'(t)=sum_r c_r T(t+x_r). Since sin(n x_r)=(-1)^(r+1), applying this
identity to sin(nt) at t=0 shows sum_r |c_r|=n. Taking the sup norm proves
the needed inequality and permits iteration. This also proves its
vector-valued version by applying each norm-one linear functional.

Only even Taylor derivatives affect the real part in the last line.
The straight segment from A_t to A_(t+iy) satisfies the same real lower
bound. The principal roots in R(A) are thus defined. If D=sqrt(1+4A),
then Re D>=D0 and |R|<=Rb. Differentiation gives

    R'=-R^3/(2D),
    R''=3R^5/(4D^2)+R^3/D^3.

Let C1=Rb^3/(2D0), C2=3Rb^5/(4D0^2)+Rb^3/D0^3, h=exp(1/5)-1.
Along every unit real tangent of S2, the chain rule now proves

    ||d(F_(t+iy)-F_t)|| <= rho D1,
    D1=h[(12/5)C1+(4/5)C2].

Indeed the zeroth radial difference contributes (2/5)h C1;
the gradient difference contributes 2h C1+(4/5)h C2.

For distinct real theta,phi, integrate this differential along a shortest
great-circle arc. Its length is at most (pi/2)|theta-phi|. On the real
surface, |F_t(theta)-F_t(phi)|>=rho r_*|theta-phi|, by the identity
|Rtheta-R'phi|^2=(R-R')^2+RR'|theta-phi|^2. Hence, with a the real chord,

    F_(t+iy)(theta)-F_(t+iy)(phi)=a+e,
    |e|<=epsilon |a|,   epsilon=pi D1/(2r_*) < 2/5.

Here and in these estimates vector norms are Hermitian Euclidean norms;
dots in the kernel radicand remain complex bilinear. It follows that

    Re[(a+e).(a+e)] >= (1-2epsilon-epsilon^2)|a|^2
                           > |a|^2/25.                 (CHORD)

This is a global two-point bound, not merely regularity of F_z.
Taking tangent limits gives positive definite real part of the complex
first fundamental matrix. Such a complex symmetric matrix is invertible:
if Gv=0, then Re(v*Gv)=v*(Re G)v>0 for v!=0, a contradiction.
Thus N_z.N_z never vanishes. The simply connected strip and its real
positive branch define J_z holomorphically. All derivatives in theta
are bounded uniformly on the compact set of axes, real angles modulo
2pi, and |y|<=sigma. Strict margins permit a slightly larger open strip.
More explicitly D0, Rb, D1 and epsilon are continuous functions of the
strip width; the displayed rational inequalities are strict at sigma.
Choose epsilon_width>0 so those positivity/nonvanishing inequalities hold
at sigma+epsilon_width. The same choice works for every axis and real
center because all preceding bounds were independent of them. Hence the
closed strip used in the inverse supremum lies INSIDE the analytic domain.

Here is an exact certificate for the constants, without decimal scans:

    cosh(1/5)<=50/49; D0^2>=1691/735>(151/100)^2;
    Rb^2<200/251<(25/28)^2; h<31/140; r_*>39/50; pi<22/7.

The exponential bound follows from n!>=2*3^(n-2) for n>=2, and the
cosh bound from (2n)!>=2^n. With r=25/28, C1<r^3/3 and
C2<r^5/3+8r^3/27. Rational arithmetic gives

    D1 < 640634375/3252759552,
    epsilon < 176174453125/444001678848 < 2/5.

The complete exact-arithmetic script is scripts/rotation_rationals.cjs.

## 4. One fixed Hilbert space and an operator-norm proof

Use H=L2(S2,dtheta), not a parameter-dependent surface space. Fix eta=1.
For the principal root r_z(theta,phi) of the chord square define
Phi_z=exp(ik r_z)/(4pi r_z). Let

    (C_z f)(theta)=int_S2 [partial_(N_z(phi),F_z(phi)) Phi_z(theta,phi)
                           -i eta Phi_z(theta,phi) J_z(phi)] f(phi)dphi,
    B_z=1/2 I+C_z.

The directional derivative in this formula is with respect to the source
point, with vector N_z (there is no additional area factor in that term).
This is the pulled-back combined-field Dirichlet operator.

The kernel is holomorphic off the diagonal. More is needed, and follows
as follows. CHORD bounds its square root below by a constant times
|theta-phi|. The analytic normal vector annihilates every source tangent,
so Taylor's formula gives

    N_z(phi).(F_z(theta)-F_z(phi))=O(|theta-phi|^2).

Consequently both layer kernels are bounded by C/|theta-phi| uniformly
on each compact parameter subset. This bound also holds on small complex
parameter circles. Cauchy's formula then bounds the Taylor coefficients
by C R^(-j)/|theta-phi|. Schur's test sums the Taylor series in operator
norm, proving operator-norm holomorphy with the same weak diagonal
singularity. No inference from pointwise analyticity alone is made.

For completeness this kernel estimate also proves the precise trace-ideal
regularity used below without a pseudodifferential extension theorem.
Delete pairs of distance<delta. The remaining kernel is Hilbert--Schmidt
with norm <=C sqrt(1+|log delta|). The deleted kernel has Schur norm
<=C delta. Approximation by these compact operators proves compactness,
and the singular-value bound, with delta=n^(-1/2), is

    s_n(C_z)<=C(1+sqrt(log(n+1)))/sqrt(n).

Thus C_z belongs to every Schatten class S_p, p>2, uniformly on compact
parameter sets. The same estimates apply to the deleted part. Taking
p=5/2 gives

    ||deleted||_3^3 <= ||deleted||^(1/2)||deleted||_(5/2)^(5/2)->0.

The cutoff operators are holomorphic in Hilbert--Schmidt norm; therefore
their locally uniform S3 limit C_z is S3-holomorphic. This pays the full
infinite operator tail. The leading operator is exactly 1/2 I throughout.

## 5. Invertibility through the WHOLE certified strip

For real t let (U_t f)(theta)=f(L_t theta). Orthogonal invariance of
distances, normals and area, with the chart distinction in section 2,
gives B_t=U_t B_0 U_t^(-1). U_t is unitary on the fixed H.

B_0 is invertible for every positive real k, including every interior
Dirichlet eigenfrequency. Here is the actual standard proof with signs.
On a real C-infinity compact surface the single and double boundary layers
map H^s continuously to H^(s+1) for each finite s. This precise real
mapping statement is carried by c154_proof.md, FIXED_PHYSICAL_FOUNDATION
section 2, whose proof uses smooth graph charts, the homogeneous degree
-1 leading kernels and their order -1 Fourier symbols, and Taylor
subtraction for smoother remainders. In the double layer the normal chord
vanishes quadratically. This uses the full smooth geometric kernel
structure, not merely the weak size estimate of section 4. It applies to
the fixed real quartic and the smooth positive pullback J. In particular
B_0 mu=0 with mu in L2 implies mu=-2C_0 mu in H1, then in H2, and by
iteration in every H^s. The classical smooth trace jumps can therefore
be applied to every kernel vector on the chosen L2 space. No complex
H^s->H^(s+1) mapping assertion is needed in this proof.
The double layer has traces (1/2+K) exterior and (-1/2+K) interior;
the normal traces of the single layer are (-1/2+K') exterior and
(1/2+K') interior. If B_0 mu=0, real weak-layer smoothing first makes
mu smooth. The exterior radiating potential (D-i eta S)mu has zero
Dirichlet trace and hence vanishes. Inside, its traces are v=-mu and
partial_nu v=-i eta mu=i eta v. Imaginary Green identity gives
eta int|v|^2=0 on the wall; both Cauchy data vanish, so v=0 and mu=0.
Since B_0 is identity/2 plus compact on H, it is invertible there.

Set A_z=2C_z and

    E_z=(I+A_z) exp(-A_z+A_z^2/2)-I,
    Delta(z)=det_F(I+E_z)=det_3(I+A_z).

The entire scalar series defining E starts at degree three. Schatten
Holder bounds show local uniform convergence in trace norm and trace-norm
holomorphy. The Fredholm determinant is holomorphic there, invariant
under unitary conjugation, and nonzero exactly when I+A_z is invertible:
the exponential is invertible, so I+E_z is invertible exactly then.

These determinant facts can be obtained directly from the trace-class
definition det_F(I+E)=sum_(j>=0) Tr(wedge^j E). The bound
|Tr(wedge^j E)|<=||E||_1^j/j! gives local uniform convergence. Finite-rank
approximation gives invariance and the product identity. For the zero
criterion, split by a finite orthogonal projection so that the infinite
diagonal block of E has norm<1. Its determinant is the nonzero exponential
of the convergent trace logarithm; the block factorization leaves a
finite-dimensional Schur determinant, which vanishes exactly when the
full operator is singular. This also proves the criterion for nonnormal E.

For every real t, Delta(t)=Delta(0)!=0 by unitary conjugacy. The identity
theorem makes Delta constant and nonzero on the connected strip where
section 4 constructed the family. Thus B_z^(-1) exists and is holomorphic
through that strip. No extension beyond its certified kernel domain is
claimed. This is the new input that a mere bounded real inverse or local
analyticity did not supply.

## 6. Continuation of the ACTUAL gamma with the correct surface form

For the physical total field, zero extension and outgoing uniqueness give
S_Gamma gamma=p throughout D and u^s=-S_Gamma gamma outside D.
Taking the INTERIOR normal trace gives

    (1/2+K'-i eta S)gamma=partial_nu p-i eta p.          (GAMMA)

No interior Dirichlet inverse occurs. Multiplying its pullback by J gives
the B_0 transpose equation on H with bilinear transpose (not adjoint).
For the full family define

    b_z(theta)=[ik d.L_z N_z(theta)-i eta J_z(theta)]
                                   exp(ik d.H_z(theta)),
    g_z=(B_z^tr)^(-1)b_z.

The transpose means int(Bf)h=int f(B^tr h); it is a bounded complex-linear
operation on operator space (real conjugation composed with Hilbert
adjoint). It preserves invertibility and holomorphy. Formula GAMMA and
uniqueness show g_t=U_t g_0 for real t. Thus g_z is a continuation of the
actual normal density TIMES its physical surface factor. No hypersingular
trace claim is needed. Both normals and illumination are those of H_z.

Continuity in the compact axis/angle/imaginary-parameter set and
invertibility give a finite constant

    Cg=sup_(n,0<=t<=2pi,|y|<=sigma) ||(B_(t+iy)^tr)^(-1)b_(t+iy)||_2.

This bound is allowed to depend on rho,k,d; no high-frequency uniformity
or artificial low spectral block is required.

## 7. The full degree-l row, including the radial growth

The exact entire Bessel series yields

    J_l(w)=sum_(j>=0) (-1)^j w^(2j)
               /[2^j j! product_(h=1)^j(2l+2h+1)],
    |J_l(w)|<=exp(|w|^2/6),       l>=0.

For each l define f_l=g R^l J_l(k rho R) and its axis-dependent orbit
f_(l,z)=g_z R_z^l J_l(k rho R_z). This is an H-valued holomorphic family,
equals U_t f_l for real t, and satisfies

    ||f_(l,z)||_2<=Cg exp((k rho Rb)^2/6) Rb^l = C0 Rb^l.

Let P_l be the complete degree-l orthogonal projection, with dimension
2l+1. It commutes with real rotations. Analytic continuation of its
finite-dimensional representation gives

    P_l f_(l,i sigma,n)=exp(-sigma H_l(n)) P_l f_l,

up to a harmless convention for the sign of the Hermitian generator
H_l(n), whose eigenvalues are all integers -l,...,l. Average the SQUARED
norm over axes. Conjugating a fixed-axis matrix by all real rotations,
irreducibility of harmonic degree l gives the scalar identity

    average_n exp(-2sigma H_l(n))
        = [sum_(m=-l)^l exp(-2sigma m)/(2l+1)] I
        >= exp(2sigma l)/(2l+1) I.

The scalar conclusion also follows directly from commutation with all
rotations and the usual raising/lowering matrices on the full harmonic
basis. All multiplicities are present. Therefore

    ||P_l f_l||_2<=sqrt(2l+1) exp(-sigma l) C0 Rb^l.

Since M_l is precisely rho^l times this entire coefficient row, this is
ROT. This argument quantifies harmonic amplification and radial growth
together; an unspecified positive strip would not suffice.
The exact J_l retains both exponential phases of j_l, including l=0;
the Helmholtz kernel throughout is the original outgoing kernel.
No phase, Gaunt coupling, or low resonance is deleted.

Finally Rb<25/28 and exp(-1/20)<20/21 give b0<125/147.
The other strict inequality is equivalent to
(37234/21609)^2<3, checked by exact integer arithmetic.

## 8. Prospective physical range and remaining task

Let c_* and r_c=sqrt(2)c_* have the fixed C154 definitions. Put

    rho_new=(147/125)r_c.

Then rho_new>rho_*=c_*/q by section 7. Also rho_new<1:
s_*>5 gives r_c^2<1/sqrt(5)<1/2, while 125/147>4/5.
For EVERY 0<rho<=rho_new, ROT gives an actual effective radius
rho b0<r_c, including the stated endpoint. The complete continued-field,
two-term sphere Green, and quartic same-branch argument is reconstructed
in PHYSICAL_BRIDGE.md as part of this same author proof.

At rho=1 this estimate only gives alpha_K<=b0, which exceeds r_c;
it does NOT give W. It is compatible with alpha_(rho K)>=rho r_c.
The strict input for the proposed collision range is rho b0<r_c,
not abstract operator contraction. It supplies no full-R bound as rho->1.

The generic finite-atomic-incidence countermodel remains intact: ROT is
specific to this quartic chart, and the final growth contradiction uses
one noncancelling coefficient-one plane. No atom-free general principle
is inferred from determinant or analyticity.

## Sources used and proof status

The real physical layer construction/signs are reconstructed from the
fully read c154_proof.md foundation (sections 1-2 at its end); its old
verification tag is not a proof of this new complex family.
Bernstein's degree-n derivative inequality and its finite interpolation
proof are in Queffelec--Zarouf, arXiv:1903.10801, Theorems 1.1-1.2,
pp.3-5. The vector extension and complex estimates above are new derivations.
Regularized determinant conventions are in Koutsonikos-Kouloumpis--Lesch,
arXiv:2202.12923v2, equations (1.1)-(1.5), Lemma 5. The operator-family
and invariance argument is derived above, not imported from a shape theorem.
Both downloaded primary sources are in downloads/c155/ with extracted text.
Author stress checks are recorded in native memory. Independent verification
must take place after this author turn; no formal proof or independent
acceptance exists.
