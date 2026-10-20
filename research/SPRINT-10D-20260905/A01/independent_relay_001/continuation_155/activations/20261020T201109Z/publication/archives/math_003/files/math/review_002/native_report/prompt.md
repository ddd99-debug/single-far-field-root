Run_id: 20261020T210505Z_7bec539f6614. Statement: # C155 scoped author theorem: actual-density rotation bound and new exclusion

AUTHOR_RESEARCH. Independent acceptance: NONE. Formal proof/Lean: NONE.
This statement is unconditional within its stated hypotheses; W and DC
are conclusions in the declared interval, not additional assumptions.
It does not assert the full C155 homothetic target.

Fix K={x in R3:sum_j(x_j^4+x_j^2)<1}, D_rho=rho K, 0<rho<1,
the original k>0, d in S2, and coefficient-one p(x)=exp(ik d.x).
Let U_B=p+u_B^s be the actual exterior sound-soft total field for B=K,D_rho,
with u_B^s(r theta)=exp(ikr)F_B(theta)/r+O(r^-2), and let
gamma=partial_(nu_D)U_D on Gamma=partial D. Normals point out of obstacles.
Every observation direction, frequency, harmonic phase and multiplicity
is retained.

Define

    r_*^2=(sqrt(5)-1)/2, Rmax^2=(sqrt(21)-3)/2,
    q^2=(sqrt(3)-1)/2,
    G(s)=2s^3-15s^2+24s+1,
    s_* is the unique root >3, with 5<s_*<129/25,
    c_*=[sqrt(s_*)(s_*-3)]^(-1/2), r_c=sqrt(2)c_*, rho_*=c_*/q,
    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2), b0=Rb exp(-1/20),
    rho_new=(147/125)r_c,
    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For every l>=0 and -l<=m<=l, using the full usual orthonormal harmonic
basis and exact spherical Bessel function, put

    J_l(t)=(2l+1)!! t^(-l)j_l(t),
    M_lm=int_Gamma gamma(xi)|xi|^l J_l(k|xi|)
                                      conjugate(Y_lm(xihat))dS_xi.

For Claim 3 the exact bilinear test convention is, with s=|xi|,

    H_n(t)=i t^(n+1) h_n^(1)(t)/(2n-1)!!, (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    c_n=4 pi i^n k^n/(2n-1)!!.

Thus M_lm=int_Gamma gamma t^+_lm and
int_Gamma gamma t^-_nnu=c_n conjugate(Y_nnu(d)).
Every residual pairing in Claim 3 is bilinear int gamma e; with the
linear-first Hilbert convention it is <gamma,conjugate(e)>.

Claim 1 (new all-order actual-response bound).
For every fixed rho,k,d there is a finite C(rho,k,d), independent of l,m,
such that

    ||M_l||_(ell2_m)<=C(rho,k,d) sqrt(2l+1)(rho b0)^l, all l>=0.

The same bound holds for rho=1 as a calibration. The constants satisfy

    r_c<b0<125/147<sqrt(2)q,
    rho_*<rho_new<1.

Claim 2 (new proper physical exclusion and a corollary).
For every original k,d, F_(D_rho)!=F_K whenever 0<rho<=rho_new.
In particular the previously unexcluded closed band [rho_*,rho_new]
is included. The stated endpoint is paid by b0<125/147.
Combining this new statement with the unchanged C154 collision energy
inequality gives F_(D_rho)!=F_K for every 0<rho<1 whenever 0<k<=k_new.
The frequency endpoint is included and k_new>k_dagger.
No maximality of the convenient algebraic rho cutoff is claimed;
the proof also works wherever rho b0<r_c.

Claim 3 (complete original dual certificate in the new ratio interval).
For 0<rho<=rho_new, the explicit full operator T and polynomial tests
in PROOF part C give, under the original collision equations,

    t^+_(lm)=sum_(n<=N_l,nu) a_(lm,nnu)t^-_(nnu)
               +int_Sigma beta_(lm)(x)Phi_k(x-xi)dS_x+e_(lm)(xi),

and, for a chosen rho b0<r1<r_c, the combined actual known contribution
and residual satisfy

    ||A_l||_(ell2_m)+(sum_m||e_(lm)||_(L2Gamma)^2)^(1/2)
                                  <=C'(1+l)^(1/2)r1^l.

Every discarded inner degree is covered by an explicit geometric tail.
No quantitative complexity bound on the selected polynomial degree L_l
is asserted. The estimate is for the sum of both known contributions.

Claim 4 (full-space strict actual pairing in either exclusion range).
Let E=ker(-Delta^D_(K\D)-k^2), T_rho w=partial_(nu_K)w|Sigma,
f=U_D|Sigma, and g_K=partial_(nu_K)U_K. Then f!=0,

    int_Sigma conjugate(f)T_rho w=0 for every w in E,
    Im int_Sigma conjugate(f)g_K=-k||F_D-F_K||_2^2<0,
    dist_(L2Sigma)(g_K,T_rho E)>=k||F_D-F_K||_2^2/||f||_2>0.

All eigenspace multiplicities and low modes are included. The bound is
for each actual fixed experiment, not uniform over k,rho,d.

Scope boundary.
The full target remains open. A conservative remaining set is

    rho_new<rho<1, k>k_new,
    k^2 Rmax^2>pi^2/(1-rho)^2+6,

inside the original curved region R. This is not replaced by a rectangle.
At rho=1 the actual diagonal collision is not excluded. No general
atomic-incidence theorem, frequency-independent exact radius theorem,
global W/DC beyond the declared range, C153 high-frequency theorem,
or broader CB/T_QN conclusion is asserted.
. Proof:
# C155 complete scoped author proof

AUTHOR_RESEARCH. Independent acceptance NONE; formalization NONE.
The exact scope is STATEMENT.md. W/DC are not assumed.


# BEGIN PART A: new actual-density rotation proof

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

For each actual obstacle E used here, write

    alpha_E(k,d)=limsup_(l->infinity) ||M_l(E;k,d)||_2^(1/l),

where M_l is the complete degree-l moment row of its actual normal density,
with the exact normalization above. A zero row has root zero; l=0 is not
part of this limsup. This notation asserts no frequency independence.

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

# END PART A: new actual-density rotation proof

# BEGIN PART B: full actual physical bridge

# Complete actual-field bridge for the rotation candidate

AUTHOR_RESEARCH. This reconstructs the full physical implication; it is not
an independent verification and does not assume W for the unresolved range.
Use the actual moment estimate ROT of ROTATION_DRAFT.md only in its stated
range. All physical normals point out of the obstacle; (Delta+k^2)Phi=-delta.

## 1. Original experiment and complete moments

Let U_D=p+u_D^s solve the exterior sound-soft problem, p=exp(ik d.x),
with its original fixed k>0,d in S2 and coefficient one. Its zero extension
obeys (Delta+k^2)U_D^0=gamma delta_Gamma. Consequently
U_D^0-p+S_Gamma gamma is an entire outgoing homogeneous solution and is zero.
For clarity, an entire outgoing homogeneous solution is zero by applying
Green's imaginary identity on a large ball, obtaining zero far-field
norm, and then all-mode Rellich uniqueness. Thus

    S_Gamma gamma=p in D,
    u_D^s=-S_Gamma gamma outside D.                    (P1)

For |x|>rho Rmax the full spherical addition expansion is

    Phi(x-xi)=ik sum_(l>=0,m) j_l(k|xi|)h_l^(1)(k|x|)
                                 Y_lm(xhat) conjugate(Y_lm(xihat)).

The coefficient ik is fixed by the radial Wronskian
j_l h_l'-j_l' h_l=i/t^2 and (Delta+k^2)Phi=-delta.
P1 gives b_lm=-ik^(l+1)M_lm/(2l+1)!!. With
H_l(t)=i t^(l+1)h_l^(1)(t)/(2l-1)!! (and (-1)!!=1), the exact series is

    u_D^s(r theta)=-sum_(l,m) M_lm H_l(kr)Y_lm(theta)
                                      /[(2l+1)r^(l+1)].           (P2)

No low degree or phase has been discarded.

## 2. Complete infinite tail and continuation of the same outgoing germ

The finite Hankel identity is

    H_l(t)=exp(it) sum_(j=0)^l b_lj(-it)^j,
    b_lj=(1/j!) product_(h=0)^(j-1) 2(l-h)/(2l-h),
    0<=b_lj<=1/j!.

At l=0 the empty polynomial is one. On every fixed bounded real t interval,
every fixed derivative order a is bounded uniformly in l: differentiating
the finite polynomial and using b_lj<=1/j! bounds its a-th derivative by
exp(|t|), and the product with exp(it) costs at most 2^a.

Suppose the actual complete row satisfies ||M_l||<=C sqrt(2l+1) r0^l.
For any R>r0, (P2) and every fixed number of spatial derivatives converge
absolutely and locally uniformly for r>=R. The addition identity
sum_m |Y_lm(theta)|^2=(2l+1)/(4pi), and its differentiated versions (or
the finite-dimensional spherical Laplacian estimate), cost only a fixed
power of (1+l). Radial derivatives of r^(-l-1) likewise cost only powers.
More explicitly a derivative of fixed total order a on a compact annulus
has its tail after L bounded by

    C_(a,R,R') sum_(l>L) (1+l)^(2a+2) (r0/R)^l.        (P3)

The harmless exponent 2a+2 is an overestimate. This is a complete infinite
geometric tail, not a finite fit. It defines a smooth Helmholtz solution
v for r>r0. It agrees with u_D^s in the original region r>rho Rmax by P2,
and therefore continues that actual germ. It is outgoing because it equals
the actual outgoing field outside a large sphere.

In the collision range of ROT, r0=rho b0<r_c. Choose a real s with
r0<s<r_c. The continued v has smooth traces psi=v|_(|xi|=s),
chi=partial_r v|_(|xi|=s). Green's identity in a truncated exterior
and the outgoing condition give the complete representation

    v(z)=int_(|xi|=s) [psi(xi) partial_(nu_xi)Phi(z-xi)
                                      -Phi(z-xi)chi(xi)]dS_xi.   (P4)

Both terms are retained. This sphere represents an already continued
field; it is not a substitute obstacle or a new freely chosen density.

## 3. Exact quartic escape and its minimum

Let P(z)=sum(z_j^4+z_j^2)-1 and Q={P=0}. Q is smooth: if all
P_j=2z_j(2z_j^2+1) vanish, each z_j^2 is 0 or -1/2, and P=-1-m/4!=0.
Define, for b>=0,

    a(b)^2=[6b^2-1+sqrt(32b^4-8b^2+3)]/2,
    Z(b)=(a(b)+ib,a(b)-ib,0).

The roots are positive real. The inner discriminant is >=5/2.
One has a>b, P(Z(b))=0, a(0)=q, and
a(b)=(1+sqrt(2))b+O(b^-1). To check a>b when b^2<1/4, use
32b^4-8b^2+3-(1-4b^2)^2=16b^4+2>0; the other case is immediate.

For completeness the global minimum is determined without a plot.
Let u=a+b,v=a-b. Substitution gives

    -u^4/2+3u^2v^2-v^4/2+2uv-1=0.

The positive v tends to infinity, v(0)=q and v'(0)=-1, so its minimum
is attained at an interior stationary point. There u'=2,v'=0, hence
u^3=3uv^2+v. With w=u/v this implies w>sqrt(3),
v^2=1/[w(w^2-3)], and G(w^2)=0 for G(s)=2s^3-15s^2+24s+1.
Since G'(s)=6(s-1)(s-4), G<0 on [3,4], and G increases thereafter
from G(5)=-4 to G(129/25)=3628/15625>0, there is exactly one root
s_*>3. Every stationary point is therefore the same one, and

    min_(b>=0)(a-b)=c_*=[sqrt(s_*)(s_*-3)]^(-1/2).

Put r_c=sqrt(2)c_*. The strict inequality r_c<r_* follows from
s_*>5: r_c^2<1/sqrt(5)<(sqrt(5)-1)/2.
Thus the WHOLE real outer wall is outside the sphere used in P4.

## 4. One holomorphic representation on the whole path

For any signed coordinate permutation H and z=HZ(b)=X+iY,

    |X|-|Y|=sqrt(2)(a-b)>=r_c>s.

For every source |xi|=s this gives

    Re[(z-xi).(z-xi)]=|X-xi|^2-|Y|^2>0.              (P5)

Define T_s={z: Re[(z-xi)^2]>0 for all |xi|=s}. It is open by compactness.
On T_s use the principal square root w_xi(z) of (z-xi)^2. Both kernels
in P4 are holomorphic there, their derivatives are locally uniformly
bounded over the sphere, and this is the same positive-root physical
branch at every real exterior point. Hence P4 defines one holomorphic
function V on T_s, with no sheet switches or discarded periods.

Under a full far-field collision, the outgoing difference u_D^s-u_K^s
has every spherical outgoing coefficient zero; it vanishes outside K
by Rellich/UCP. Thus U_D=U_K there and U_D=0 on the entire outer Sigma.
The holomorphic function p+V agrees with U_D near this real wall: both
are the same outgoing germ in their common connected real exterior.

Near HZ(0), the smooth complex wall Q has two complex local coordinates
whose real values parametrize a real outer wall patch. The restriction of
p+V vanishes on that real two-dimensional patch. Applying the one-variable
identity theorem in each coordinate proves a full complex surface zero
germ. The path HZ([0,infinity)) lies in a single connected component of
Q intersect T_s; the identity theorem on this complex manifold propagates
that SAME zero germ along the entire path. Therefore

    p(HZ(b))+V(HZ(b))=0 for every b>=0.                (P6)

## 5. Both Green terms versus the original coefficient-one plane

Let Vlead=(1+sqrt(2)+i,1+sqrt(2)-i,0) and
slead=sqrt(Vlead.Vlead)=2sqrt(1+sqrt(2))>0. Uniformly on the compact
source sphere,

    w_xi(HZ(b))=b slead-(HVlead).xi/slead+O(b^-1).

This is the principal root because the normalized radicand is
1+O(b^-1), the leading b slead is positive, and P5 already fixed the
branch. Its modulus is comparable to b and its imaginary part is bounded.
Thus Phi=O(1/b) at fixed original k. Also

    partial_(nu_xi)Phi
      =-exp(ikw)/(4pi w)(ik-1/w) ((z-xi).nu_xi)/w=O(1/b).

Both estimates are uniform on the source sphere; psi,chi have finite
integral norms. The complete V in P4 is therefore O(1/b).

Choose two distinct coordinates i,j with at least one d_i,d_j nonzero.
A signed permutation H can make
d.H(e1-e2)=-|d_i|-|d_j|=-beta<0. This only selects an allowed quartic
path, not a new experiment. Then |p(HZ(b))|=exp(k beta b).
This contradicts P6 and V=O(1/b). Together with the proved steps of the
author ROT derivation, it gives actual noncollision for every
0<rho<=rho_new=(147/125)r_c. The whole new proof remains subject to
independent checking; no earlier acceptance covers this assertion.

## 6. Full resonance-space pairing follows from the actual exclusion

Let E=ker(-Delta^D_(K\D)-k^2) be the entire Dirichlet eigenspace,
T w=partial_(nu_K)w|Sigma, f=U_D|Sigma, h=partial_(nu_K)U_D|Sigma,
and g_K=partial_(nu_K)U_K. Green's identity in the shell gives
int_Sigma conjugate(f)Tw=0 for every w in E, and
Im int_Sigma conjugate(f)h=0. Its inner normal is -nu_D.
For the outgoing exterior difference U_D-U_K, exterior Green flux gives

    Im int_Sigma conjugate(f)(h-g_K)=k||F_D-F_K||_2^2.

Consequently f!=0 in the exclusion range and

    Im int_Sigma conjugate(f)g_K=-k||F_D-F_K||_2^2<0,
    dist_(L2(Sigma))(g_K,T E)>=k||F_D-F_K||_2^2/||f||_2>0.

This quantifies over ALL multiplicities, including all low modes and
accidental crossings. There is no moving-spectrum inverse.

## 7. Calibrations and accurate scope

Applying exactly sections 2-5 to the ONE obstacle K and its own zero wall
shows alpha_K(k,d)>=r_c: otherwise its actual outgoing field would have
a representation sphere below r_c and the same plane contradiction.
Exact physical scaling gives

    gamma_(rho K;k,d)(rho y)=rho^-1 gamma_(K;rho k,d)(y),
    M_l(rho K;k,d)=rho^(l+1) M_l(K;rho k,d),
    alpha_(rho K)(k,d)=rho alpha_K(rho k,d)>=rho r_c.

No frequency independence or noncancellation theorem is inferred.
The rotation estimate is compatible with this lower bound because
b0>r_c: indeed Rb>=Rmax, exp(-1/20)>19/20,
Rmax^2>3/4, so b0^2>(3/4)(19/20)^2>1/2>r_c^2.
At rho=1 the true diagonal collision therefore remains unexcluded.

The coordinator's source-specific failed dual ansatz is now rigorously
diagnosed. If beta_out=gamma_K and a volume beta_in supported in
B_a, a=rho r_*/2, gave a homogeneous dual pair, v=Phi*beta_in would
have v=-p on Gamma because S_Sigma gamma_K=p throughout K.
Exterior uniqueness gives v=u_D^s outside D. Its volume-source moments
are the negatives of M_l, by P1 and uniqueness of each outgoing coefficient.
Their complete rows have root <=a, by the addition theorem and
Cauchy--Schwarz on the compact
volume source, whereas the preceding own-wall argument gives
alpha_D>=rho r_c>a. The strict last inequality follows from
r_*/2<r_c (for example c_*>9/20, r_*<1). Thus this particular actual
outer-density ansatz fails. It proves neither ker T*=0, DC false, nor
collision exclusion by itself. Arbitrary other dual densities remain.

The full C155 target remains open on the portion of the ORIGINAL curved
region with rho>rho_new. This proof does not replace it by a rectangle,
does not assert general atomic-incidence rigidity, and does not infer a
density singularity from the quartic characteristic point.

# END PART B: full actual physical bridge

# BEGIN PART C: explicit full joint dual and infinite tail

This records the exact dual construction before ROT was available. Its OPEN-D is paid by Part D only in the newly proved interval.

# Explicit joint-wall dual approximants and their exact limitation

AUTHOR_RESEARCH. This constructs the tests in (D), with an infinite-tail
bound. It does not prove (DC), W, or a physical exclusion. No inverse,
moving spectrum, free low block, or surrogate physical density is used.

## 0. Complete test definitions and actual known moments

All surface test pairings below are complex bilinear, int_Gamma gamma t.
Hilbert inner products, when explicitly bracketed, are linear in their
first variable. Set s=|xi|>=rho r_*>0 and use the exact functions

    J_l(t)=(2l+1)!! t^(-l)j_l(t),
    H_n(t)=i t^(n+1)h_n^(1)(t)/(2n-1)!!, with (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    mu_nnu=conjugate(Y_nnu(d)),
    c_n=4 pi i^n k^n/(2n-1)!!.

The first pairing equals M_lm by definition. To prove the second, expand
the actual identity S_Gamma gamma=p in any strict ball |x|<rho r_*.
The uniformly convergent separated addition theorem gives, for each n,nu,

    i k j_n(kr) int_Gamma gamma(xi) h_n^(1)(ks)
                       conjugate(Y_nnu(xihat))dS_xi
       =4 pi i^n j_n(kr) mu_nnu.

Since j_n(kr) is a nonzero analytic function of r, equality on an open
radial interval implies the coefficient identity without division at any
selected Bessel zero. Therefore the Hankel moment is
4 pi i^(n-1) mu_nnu/k. Multiplying by i k^(n+1)/(2n-1)!! proves

    int_Gamma gamma t^-_nnu=c_n mu_nnu.

This uses the actual original interior single-layer identity, not an
auxiliary incidence or a freely chosen density. Both phases in J_l and
the original outgoing phase in H_n are retained. All n and nu, including
n=0, are included. For the inner expansion in section 3, substituting
H_n shows explicitly that the coefficient (2n-1)!!/k^n times j_n(kr)
multiplies t^- to give exactly i k j_n(kr) h_n^(1)(ks), as required.

## 1. One fixed actual observation operator

Set s_min=rho r_*, S=rho Rmax, a=s_min/2, B=B_a(0), and
delta=(1-rho)r_*>0. Convexity and B_(r_*) subset K give
rho K+B_delta subset K; hence dist(Gamma,Sigma)>=delta.
Define, with the original outgoing kernel,

    T:L2(Gamma)->Y=L2(B,dy) direct-sum L2(Sigma,dS),
    Tf=(S_Gamma f|B, S_Gamma f|Sigma).

The full kernel is retained. Under collision the same actual gamma obeys
T gamma=y=(p|B,p|Sigma). The ball is only an observation region for the
already known interior identity. No ball Dirichlet inverse or artificial
eigenvalue exclusion is involved.

T is Hilbert--Schmidt, with

    ||T||^2 <= C0 := |Gamma|/(16 pi^2) *
                  (|B|/(s_min-a)^2 + |Sigma|/delta^2).

T is injective. If Tf=0, the single layer is zero in B, then throughout D
by analytic unique continuation. Its zero interior trace is also its
exterior Dirichlet trace. Exterior radiating uniqueness makes it zero
outside D; the normal jump gives f=0. This works for L2 densities in weak
trace spaces, including at every interior Dirichlet eigenfrequency.

Choose the explicit positive number C=1+C0 and Q=I-T* T/C on L2(Gamma).
Inner products are linear in their first variable. Q is positive with
||Q||=1. The equality follows because T* T is compact on the infinite
dimensional space. In particular strict wall separation does NOT produce
an ordinary uniform contraction factor for Q. Nevertheless Q^L tends
strongly to zero: each positive eigenvalue lambda of T* T gives the
factor (1-lambda/C)^L, and injectivity removes a zero eigenspace.
Dominated convergence in the complete spectral expansion proves the claim.
This is not a truncation of the actual low or high spectrum.

## 2. Explicit polynomial tests

For tau_lm=conjugate(t^+_lm) and an integer L>=1 define

    h_(L,lm) = C^-1 sum_(j=0)^(L-1) T Q^j tau_lm.

All operations are finite powers of one specified integral operator;
T* uses the conjugated kernel. Telescoping gives the exact Hilbert identity

    tau_lm = T* h_(L,lm) + Q^L tau_lm.

On conjugating it, the dual kernels have the required nonconjugated Phi.
Write beta_in=conjugate(h_in), beta_out=conjugate(h_out). The identity is

    t^+_lm(xi) = integral_B beta_in(y) Phi(y-xi)dy
               + integral_Sigma beta_out(x) Phi(x-xi)dS_x
               + conjugate(Q^L tau_lm)(xi).

All these coefficients depend only on the original geometry and k and
the prescribed target test, not on a freely chosen replacement gamma.

For any finite row of m, ||(Q^L tau_lm)_m||_(L2 row) tends to zero.
Also

    ||h_(L,lm)||_Y <= sqrt(L/C) ||tau_lm||_2.

Indeed the scalar filter is (1-(1-lambda/C)^L)/sqrt(lambda), bounded by
sqrt(L/C) using 1-(1-t)^L<=min(Lt,1) for 0<=t<=1.
This bound allows growth with L; it is not an exponential angular estimate.

## 3. Finite inner Hankel coefficients and the full discarded tail

For every n,nu define the explicit coefficient

    a_(lm,nnu) = (2n-1)!!/k^n *
        integral_B beta_in(y) j_n(k|y|) Y_nnu(yhat)dy.

The value at y=0 is interpreted by continuity, a measure-zero issue.
The spherical addition theorem, with |y|<=a<s_min<=|xi|, gives
the inner volume potential as sum a_(lm,nnu)t^-_nnu(xi).
For a finite cutoff N take I_l={(n,nu):0<=n<=N, |nu|<=n}; the entire
tail remains in e_lm, together with conjugate(Q^L tau_lm).

Here is a uniform bound that pays that infinite tail. The Bessel series
and the exact finite Hankel polynomial give, for positive r<=a, s<=S,

    |j_n(kr)| <= (kr)^n/(2n+1)!! * exp((ka)^2/6),
    |H_n(ks)| <= exp(kS).

For the second inequality, the coefficient of (-it)^j in exp(-it)H_n(t)
is b_nj=(1/j!)*product_(h=0)^(j-1) 2(n-h)/(2n-h), between zero and 1/j!.
This includes n=0. The harmonic addition bound is
|sum_nu Y_nnu(omega) conjugate(Y_nnu(theta))|<=(2n+1)/(4pi).
Therefore, putting E=exp((ka)^2/6+kS), the kernel tail after degree N is

    sup_(y in B, xi in Gamma) |tail_N Phi(y-xi)|
        <= E/(4pi s_min) * (a/s_min)^(N+1)/(1-a/s_min)
        = E/(4pi s_min) * 2^(-N).

Its contribution to the complete row of residuals is at most

    |Gamma|^(1/2)|B|^(1/2) E/(4pi s_min) * 2^(-N)
       * ||(h_(L,lm),in)_m||_(Y row).

This is a bound on every omitted degree and every multiplicity, not a
finite fit. The two-phase Hankel/Bessel definitions are unchanged.

For any chosen r0>0 and fixed l one can first choose L large enough that
the Q^L residual row is <=r0^l/2, then choose N by the displayed explicit
geometric bound to make its tail <=r0^l/2. Thus the residual part of (D)
can be made this small. No useful all-order cost or bound on A follows.
There is no claim that the resulting L_l is polynomial or exponential in l.

## 4. Actual correlation and first unpaid estimate

Pairing the finite identity with the actual gamma gives exactly

    M_lm = A_lm + integral_Gamma gamma e_lm,
    A_lm = sum_(n<=N,nu) a_(lm,nnu)c_n conjugate(Y_nnu(d))
           + integral_Sigma beta_out p.

Without truncating the inner potential, its combined known value is

    A_full,lm = <y,h_(L,lm)>_Y.

The equality follows from the full plane expansion on B: multiplication
of the displayed a coefficient by c_n cancels both double factorials
and powers of k, giving the coefficient 4pi i^n j_n. It retains the same
original direction and coefficient in both terms. The finite A differs
by the explicit inner plane-series tail; no sign is dropped.

The first unpaid bound for this construction is, for a joint selection
L_l,N_l that pays the residual bound,

    ||(A_lm)_m|| <= C1 (1+l)^q r0^l,  with r0<r_c.       (OPEN-D)

The elementary estimate gives only
||A_full,l||<=||y|| sqrt(L_l/C)||tau_l||_(L2 row), whose unfiltered root
is S=rho Rmax. Under the collision assumption one can instead use
<T gamma,h>=<gamma,(I-Q^L)tau>, but that yields the same ordinary radius.
It does not exploit or prove the required cancellation. Thus this is a
concrete dual construction with a certified representation tail, not DC.

At rho=1 the separation estimate and outer Hilbert--Schmidt construction
degenerate. For every strict rho<1 they are finite, but ||Q|| remains one.
This pinpoints why strict geometric separation alone does not pay OPEN-D.

## Dependencies and scope

The physical layer conventions/UCP/exterior uniqueness are reconstructed
in the fully read C154 carrying foundation. Spherical addition and finite
Hankel polynomials use DLMF 10.47, 10.49 and 10.50, with the explicit
normalizations and bounds above. The compact positive spectral theorem
is applied to the specified full T* T; all eigenvectors are retained.
No numerical scattering, scan, optimization, or model verification occurs.
The generic atomic-incidence countermodel in c154_diagnostics is not
excluded: density-range approximation alone says nothing about its A row.

# END PART C: explicit full joint dual and infinite tail

# BEGIN PART D: paid joint correlation and precise boundary

# Interaction with the actual two-wall relation after ROT

AUTHOR_RESEARCH. The new analytic input is ROTATION_DRAFT.md. This note
checks what it adds to the original joint dual problem, and what it does not.

## 1. A genuine dual certificate in the newly covered interval

Use exactly T,Q,h_(L,lm), finite inner coefficients a_(lm,nnu), beta_out,
and the complete tail estimate in DUAL_CONSTRUCTION.md. These are explicit
polynomials in the original full joint observation operator

    T gamma=(p|B,p|Sigma), B=B_(rho r_*/2),
    Q=I-T*T/C, C=1+C0.

They retain the same actual gamma, the whole outer trace, both phases,
all multiplicities, and every degree up to each cutoff. No inverse is
introduced and ||Q||=1 is still acknowledged.

Fix 0<rho<=rho_new and choose any r1 with rho b0<r1<r_c. For each l let
L_l be the least positive integer for which the complete row obeys

    (sum_m ||Q^(L_l) tau_lm||_2^2)^(1/2)<=r1^l/2.

It exists by the proved strong convergence, for this finite row of target
tests. This is an exact definition by a specified integral operator norm,
not a numerical fit or a claim of a cheap search. After L_l is fixed,
let N_l be the least nonnegative integer for which the explicit full
inner-kernel tail bound in DUAL_CONSTRUCTION.md is <=r1^l/2. It exists
by that geometric bound. Thus the representation has

    ||e_l||_(L2 row)<=r1^l.

Under collision, pairing this SAME representation with the SAME gamma
gives, componentwise,

    M_lm=A_lm+int_Gamma gamma e_lm
          =A_lm+<gamma,conjugate(e_lm)>.

Thus the row residual is the vector of these bilinear integrals, not
<gamma,e_lm>. Its norm is bounded by ||gamma||_2 ||e_l||_(L2 row) by
Cauchy--Schwarz. The new independently obtained ROT then gives

    ||A_l||+||e_l||_(L2 row)
      <= C_ROT sqrt(2l+1)(rho b0)^l+(||gamma||_2+1)r1^l
      <= C'(1+l)^(1/2)r1^l,                  r1<r_c.    (DC-ROT)

This pays the combined known contribution, without requiring the inner
and outer terms separately small. Constants are finite at every fixed
original k,rho,d; the coefficients use the actual fixed geometry and k.
No unproved rate for L_l is asserted. DC-ROT is mathematically supported
by the new actual-response bound; it is not a new exclusion beyond ROT.
Its logical order is ROT -> dual pairing -> DC-ROT -> physical bridge,
so it does not assume the physical noncollision it is intended to prove.

## 2. Why the new strip does not yet solve the remaining joint problem

Simultaneous real rotations of the inner and outer walls make the full
cross-wall kernel composition-conjugate too. Let

    H_(rho,z)(theta)=rho R(L_z theta)L_z theta,
    H_(1,z)(phi)=R(L_z phi)L_z phi.

Under collision the exact analytic identity on any common kernel domain is

    int_S2 Phi(H_(1,z)(phi)-H_(rho,z)(theta)) g_z(theta)dtheta
                                      =exp(ik d.H_(1,z)(phi)).   (J1)

It holds for real z by the original outer trace and extends only while
the full cross-wall operator is defined. A simple safe cross-wall domain
shrinks with 1-rho: the real separation is >=(1-rho)r_*, whereas the
complex source/target displacement is O(|Im z|) uniformly. Thus the
previous self-chord certificate cannot silently be reused for these cross
chords. Equation J1 is a real additional constraint, but estimating it in
ordinary or the currently established analytic norms does not invert its
smoothing singular values and yields no smaller moment radius.

The exact scaling/collision identity, with every row retained, is

    M_l(K;k,d)=rho^(l+1) M_l(K;rho k,d).                (J2)

The new bound supplies alpha_K(omega,d)<=b0 at BOTH original frequencies,
and the own-wall argument gives alpha_K(omega,d)>=r_c. A collision gives
alpha_K(k,d)=rho alpha_K(rho k,d); combining these facts yields precisely
rho b0>=r_c as a necessary condition. It gives no further factor of rho.
J2 at k is NOT J2 at rho k, so iterating it is unsupported.

Nor can the rotation strip be stacked around imaginary centers. At a
complex center its kernel chords and tangent metric must be checked anew.
Real composition-conjugacy fixes the determinant only on the connected
domain where a valid operator family has first been established. No
uniform strip certificate at complex centers was proved here.

The characteristic identity at the minimizer of a-b is also insufficient.
If a holomorphic total field locally divides as U=P h, then on P=0 the
Helmholtz equation gives

    2 grad P.grad h+(Delta P)h=0.

At grad P.grad P=0 this is a tangential compatibility constraint, but it
does not fix h, establish its continuation to that point, or force a
nonzero singular amplitude for the actual plane. No upper radius theorem
or frequency-independent exact radius follows from this local equation.

## 3. One precise first open inequality

For the still unresolved portion of the retained original curved region,
the first unpaid claim for full C155 is still the ACTUAL correlated estimate

    ||M_l(rho K;k,d)||_2 <= C(1+l)^N r0^l,
    some r0<r_c, all l>=0,                            (OPEN-C155)

under the full two-wall relation. Equivalently one may pay the combined
A and residual pairing for the displayed joint dual operator. The new
unconditional bound has radius rho b0; when this is >=r_c it does not
pay OPEN-C155. The failure to improve J1/J2 is missing evidence, not a
counterexample to W, DC, or the homothetic target.

The closed algebraic cutoff rho_new is conservative, not asserted maximal:
the displayed b0 itself pays every ratio with rho b0<r_c. No claim that
all ratios immediately above rho_new lack an estimate is intended.

A mathematically concrete alternative remains: prove an actual source
continuation domain beyond the certified rotation tube, checking every
complex chord and its surface form, or establish a singularity/amplitude
theorem making alpha_K(k,d) frequency independent and positive. Either
would need genuinely new global input; neither is supplied by the
characteristic identity, bounded inverse, or the current determinant.

## 4. Further exact corollary using the old curved energy bound

The fully read C154 proof shows that a collision forces

    k^2 Rmax^2 > pi^2/(1-rho)^2+6.

This is a claim about a symmetry component forced by collision, not about
every shell function. Combining it with the new closed ratio interval
gives the all-ratio cutoff

    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For 0<k<=k_new no 0<rho<1 can collide: rho<=rho_new is covered by ROT;
rho>rho_new makes the strict curved lower bound exceed k_new^2. The
frequency endpoint is included. This is a corollary of new ROT plus old
energy, not a new angular-energy result or numerical optimization.
The remaining set is kept curved:

    rho_new<rho<1, k>k_new,
    k^2 Rmax^2>pi^2/(1-rho)^2+6.

The earlier original R is preserved as the comparison domain; no claim
is made on a larger rectangular surrogate.

# END PART D: paid joint correlation and precise boundary

# BEGIN COMPLETE UNCHANGED C154 CARRYING BODY

This embedded old body supplies only the exact dependencies declared above.
Its old statements/verdicts do not certify the new proof.

# C154 candidate_002: complete author packet for independent native review

AUTHOR_RESEARCH. No independent review has run in this author activation. The coordinator owns the subsequent native review. Review the final scoped statement and every carrying proof body as a whole; old status labels are not mathematical premises. Conditional research notes outside this folder are not hypotheses of the physical theorem.


# BEGIN FINAL STATEMENT.md

# C154 regional source exclusion with a short angular corollary

AUTHOR_RESEARCH. Complete scoped candidate for whole-package independent
native review by the coordinator. No review has been invoked by this author.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

Fix the original \(k>0\), \(d\in S^2\), and coefficient-one plane
\(p(x)=e^{ikd\cdot x}\). Let
\[
 K=\{\sum_{j=1}^3(x_j^4+x_j^2)<1\},\quad D_\rho=\rho K,\quad
 \Omega_\rho=K\setminus\overline{D_\rho},\quad0<\rho<1.
\]
Let \(U_B=p+u_B^s\) be the actual sound-soft total field for \(B=K,D_\rho\),
with outgoing normalization
\(u_B^s(r\theta)=r^{-1}e^{ikr}F_B(\theta)+O(r^{-2})\).
The complete complex far fields and all observation angles are retained.

Define
\[
 q=\sqrt{(\sqrt3-1)/2},\quad
 G(s)=2s^3-15s^2+24s+1,\quad
 s_*\in(5,129/25),\ G(s_*)=0,
\]
\[
 c_*=[\sqrt{s_*}(s_*-3)]^{-1/2},\quad
 \rho_*=c_*/q,\quad R_{\max}=\sqrt{(\sqrt{21}-3)/2},
\]
\[
 k_\dagger={1\over R_{\max}}
       \sqrt{{\pi^2\over(1-\rho_*)^2}+6}.
\]
The root is unique; \(c_*>9/20\) and \(0<\rho_*<1\).

1. For every original \(k,d\), all \(0<\rho<\rho_*\) satisfy
   \(F_{D_\rho}\ne F_K\). The explicit subrange
   \(0<\rho\le9/(20q)\) is included.
2. A hypothetical collision for the original plane forces a nonzero
   symmetry component \(w\) in the complete shell eigenspace with no
   spherical harmonics of degree 0 or 1 on almost every sphere. Consequently
   \[
     k^2>{1\over R_{\max}^2}
                   \left({\pi^2\over(1-\rho)^2}+6\right).
   \]
   Combined with claim 1, this excludes every \(0<\rho<1\) whenever
   \(0<k\le k_\dagger\), including the frequency endpoint.
3. In either exclusion range put
   \(E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2)\),
   \(T_\rho w=\partial_{\nu_K}w|_{\partial K}\),
   \(f_\rho=U_{D_\rho}|_{\partial K}\), and \(g_K=\partial_{\nu_K}U_K\).
   Normals point out of the obstacles. Then \(f_\rho\ne0\), and
   \[
   \int_{\partial K}\overline{f_\rho}\,T_\rho w\,dS=0
                         \quad(w\in E_{\rho,k}),
   \]
   \[
   \Im\int_{\partial K}\overline{f_\rho}g_K\,dS
          =-k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2<0,
   \]
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
    \ge {k\|F_{D_\rho}-F_K\|_2^2\over\|f_\rho\|_2}>0 .
   \]
   This quantifies over the entire eigenspace, with all multiplicities.

All of candidate_001's claims remain included through the unchanged
regional proof and the stronger all-ratio frequency corollary above.
The angular lower bound is asserted for a component forced by a collision,
not for every shell test function.
A154 for arbitrary measures and the remaining original-plane regime
\(\rho\ge\rho_*,\,k>k_\dagger\) are not proved.

# END FINAL STATEMENT.md

# BEGIN FINAL PROOF.md

# Complete proof boundary and angular corollary

AUTHOR_RESEARCH. The full unchanged candidate_001, including its carrying
physical foundation, is supplied in `carried_candidate_001/`.
Its proof is consumed in full, not its author status or any historical verdict.
The regional source estimate, threshold algebra, principal branches,
physical zero propagation, and complete-space pairing are proved there.
This file supplies the only refinement.

## Lemma: a collision forces a nonzero component with angular degree at least two

Assume a collision for the original plane \(p\). The actual field \(U_D\)
vanishes on both walls. Signed coordinate permutations preserve both walls,
the Helmholtz equation, and the outgoing condition. Thus every finite
linear combination of spatial transforms of \(U_D\) is still zero on
both walls and is the actual field for the corresponding transformed
incident combination. These are consequences of the assumed original
collision; no new illumination measurement is hypothesized.

If at least two coordinates \(d_i,d_j\) are nonzero, apply the odd parity
projectors in \(x_i,x_j\) and the even projector in the remaining coordinate.
The projected incident field is
\[
 -\sin(kd_i x_i)\sin(kd_j x_j)\cos(kd_h x_h),
\]
which is not identically zero. The projected total field is odd in both
\(x_i,x_j\). No spherical harmonic of degree 0 or 1 has these parities.
Orthogonality under the two sign changes therefore removes those degrees
on every sphere where the field is defined.

If only one coordinate of \(d\) is nonzero, say \(d_i=\pm1\), first take
the even projection in all coordinates and then subtract its transform
under the swap of coordinates \(i,j\), with \(j\ne i\). The resulting
incident field is
\[
 \cos(kx_i)-\cos(kx_j)\ne0.
\]
The total field is even in all coordinates, so has no degree-one part.
Its spherical average is zero, since a coordinate swap preserves spherical
measure and the field is a difference under that swap. Thus it also has
no degree-zero part.

Call the projected shell field \(w\). It is nonzero. Otherwise unique
continuation would make its total field zero in the connected exterior
of \(D\), so its nonzero entire incident combination would be outgoing.
The entire outgoing uniqueness theorem from the carried foundation
forbids that. Therefore \(w\in H^1_0(\Omega_\rho)\) is a nonzero
Helmholtz eigenfunction at the original \(k^2\).

Extend \(w\) by zero outside the shell. Zero trace makes this an
\(H^1(\mathbb R^3)\) function. The extension preserves every parity and
permutation used above, because the shell is invariant. For almost every
radius its angular slice belongs to \(H^1(S^2)\) and has no degree 0 or 1.
This justifies using the full-sphere angular inequality even where a
sphere only partly intersects the shell.

## Lemma: adding the retained angular energy

The spherical harmonic eigenvalues of \(-\Delta_{S^2}\) are
\(\ell(\ell+1)\). The preceding degree exclusion gives
\[
 \int_{S^2}|\nabla_S w(r,\theta)|^2\,d\theta
        \ge6\int_{S^2}|w(r,\theta)|^2\,d\theta
\]
for almost every \(r\), using the zero extension.
Consequently
\[
 E_{\rm ang}:=\int_0^\infty\!\int_{S^2}|\nabla_S w|^2\,d\theta\,dr
       \ge {6\over R_{\max}^2}\|w\|_{L^2(\Omega_\rho)}^2 .          \tag{A1}
\]
The last step uses \(r\le R_{\max}\) on the support.

The calculation in Lemma 6 of the carried regional proof applies to the
RADIAL energy alone:
\[
 E_{\rm rad}:=\int\!\int r^2|\partial_r w|^2\,dr\,d\theta
  \ge\int_{\Omega_\rho}
       {\pi^2|w(x)|^2\over(1-\rho)^2R(\widehat x)^2}\,dx
  >{\pi^2\over(1-\rho)^2R_{\max}^2}\|w\|_2^2.                    \tag{A2}
\]
Strictness uses \(R<R_{\max}\) away from the eight body-diagonal
directions, which have volume measure zero. A nonzero \(L^2\) function
cannot be supported there. Density from compactly supported smooth
functions justifies A2 for \(H^1_0\), as in the carried proof.

The exact energy decomposition is
\(\int|\nabla w|^2=E_{\rm rad}+E_{\rm ang}\).
Since \(w\) is a nonzero shell eigenfunction, A1--A2 prove
\[
 k^2>{\pi^2/(1-\rho)^2+6\over R_{\max}^2}.                         \tag{A3}
\]
No angular energy was counted twice.

## Theorem

### statement

The complete scoped theorem is the three claims in `STATEMENT.md`.
It retains the original plane, physical object, and every eigenspace
multiplicity. It is not a claim to solve the unresolved full C154 target.

### proof

The complete carried regional proof proves claim 1 at every positive \(k\).
Thus a remaining collision must have \(\rho\ge\rho_*\).
In that interval the right side of A3 is at least \(k_\dagger^2\),
contradicting \(k\le k_\dagger\). The strict A3 proves the closed frequency
endpoint. This proves claim 2.

Lemma 7 of the carried proof is an identity for the actual full responses
and the entire eigenspace. Its strictness requires only noncollision,
which claims 1--2 now provide in the stated ranges. It therefore proves
claim 3 with exactly the same signs and complete-space distance bound.

No unproved local-density or source-cycle theorem enters this proof.
The remaining-regime research notes are explicitly outside its premises.

# END FINAL PROOF.md

# BEGIN FINAL DEPENDENCIES.md

# Dependency boundary

AUTHOR_RESEARCH, pending independent native review of the WHOLE candidate.

1. `carried_candidate_001/` contains the exact unchanged statement, proof,
   dependencies, scope, unproved boundary, carrying foundation, and freeze
   receipt of candidate_001. Its complete proof is consumed for the actual
   regional source estimate and the Green pairing. Every carrying old
   physical result and its assumptions are included there. Old correctness
   labels and the author's conclusions are not proof premises.
2. The only further mathematical input is the complete spherical harmonic
   decomposition on the unit sphere, with eigenvalues \(\ell(\ell+1)\).
   Its precise consequence used here is: an \(H^1(S^2)\) function
   orthogonal to degrees 0 and 1 has Dirichlet energy at least six times
   its squared \(L^2\) norm. This follows by expanding its energy and norm
   in the full orthonormal spherical harmonic basis.
3. Zero extension of \(H^1_0(\Omega)\) belongs to \(H^1(\mathbb R^3)\);
   this follows by extending compactly supported approximants by zero.
   Fubini and the polar-coordinate energy formula apply here because
   the shell is bounded away from the origin.
4. The group projections and their nonzero incident fields are proved
   in `PROOF.md`. They use only symmetry covariance and linearity of the
   same actual exterior problem. There is no uncontrolled inverse,
   missing eigenspace, spectral truncation, or high-frequency asymptotic.

The conditional source-cycle construction, analytic-density premise L,
and multipole estimate W in the research notes are NOT dependencies.
No external paper retrieval declined by the activation client is consumed.

Reproduce the new corollary by checking the two explicit projections and
adding the angular energy to the radial-only inequality already proved.
The source identities and threshold polynomial checks can be reproduced
with `node results/c154/scripts/exact_checks.cjs`; those checks are
author-side exact algebra, not independent proof verification.

# END FINAL DEPENDENCIES.md

# BEGIN FINAL SCOPE.md

# Scope and physical contribution

AUTHOR_RESEARCH. This separate candidate preserves candidate_001 and adds
only the short universally forced angular-energy corollary.

The substantive actual-source result remains the all-frequency exclusion
\(0<\rho<\rho_*\), where \(\rho_*\) is the exact algebraic threshold in
STATEMENT.md (approximately 0.747887, descriptive only).
It exceeds the old explicit small-ratio threshold
\(\rho_0=\sqrt2/(5r_*)\), approximately 0.359782.
The full exact old-coverage comparison is carried in candidate_001/SCOPE.md.
No novelty claim over every old spectral filter or the non-effective
fixed-direction high-frequency threshold is made.

The all-ratio frequency cutoff is increased from
\(\pi/[R_{\max}(1-\rho_*)]\) to
\(R_{\max}^{-1}\sqrt{\pi^2/(1-\rho_*)^2+6}\).
Both endpoints are included. This uses a nonzero symmetry component
necessarily generated by an assumed original collision. It does not
change the measured incident wave or infer a finite-mode physical field.
No effort is spent here optimizing higher symmetry-sector constants.

Complete eigenspace pairing and strict per-pair distance hold in exactly
the exclusion ranges. No uniform positive gap as \(\rho\to1\) is claimed.

The main remaining work was actually attempted in two different ways:
finite actual-density continuation after contact, and exact outgoing
multipole moment/high-low response equations. Their derivations and
failures are persisted separately. They are not part of the physical
exclusion claim and have not been used to close the remaining regime.

The global atom-free A154 estimate remains unproved. General CB and
nonhomothetic competitors are outside this candidate.
Independent native review of this complete candidate is coordinator-owned.

# END FINAL SCOPE.md

# BEGIN FINAL UNPROVED.md

# Exact remaining arrow

The three scoped claims in STATEMENT.md have complete author proofs and
are pending independent review. They do not solve all of C154.

For the remaining \(\rho\ge\rho_*,\,k>k_\dagger\), the selected continuation
route's first unpaid actual estimate is equation W in
`../ACTUAL_MULTIPOLE_ATTACK.md`:
\[
 \|({\cal F}_{\ell L}
  -{\cal F}_{\ell H}{\cal A}_{HH}^{-1}{\cal A}_{HL})\varphi_L
       -{\cal F}_{\ell H}{\cal A}_{HH}^{-1}p_H\|
 \le C(1+\ell)^M r_0^\ell,\qquad r_0<\sqrt2\,c_* .
\]
Here \({\cal A}\) is the full actual combined-field operator,
\(\varphi_L\) is fixed by its exact Schur complement, and \({\cal F}_\ell\)
is the normalized outgoing moment functional. All are explicitly defined
in that note. The ordinary high-block inverse is proved bounded, but
that does not bound this weighted, correlated expression. The raw source
moment norm has exact root growth \(\rho R_{\max}\), also proved there.
This is not an unspecified request for “more regularity.”

The alternative source-cycle route remains conditional on an actual
finite compact continued history with every period retained. A local
source chart and no critical real source are not that history.
The threshold contact can be removed under the provisional local-density
premise L, but L is not imported here and that implication does not
justify arbitrary ratios. The explicit finite displacement C7 tests the
larger-ratio obstruction for one proposed deformation, without declaring
a field singularity or excluding other paths.

The general measure estimate A154 remains unproved. Unknown collisions
have not been enumerated, and no verifier return has been received.

# END FINAL UNPROVED.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 STATEMENT.md

# C154 regional physical source exclusion

Status: AUTHOR_RESEARCH. This is a complete scoped candidate, not an independent
verification return. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

Fix the original \(k>0\), \(d\in S^2\), and coefficient-one incident field
\(p(x)=e^{ikd\cdot x}\). Put
\[
 K=\{x\in\mathbb R^3:\sum_{j=1}^3(x_j^4+x_j^2)<1\},\quad
 D_\rho=\rho K,\quad \Omega_\rho=K\setminus\overline{D_\rho},\quad 0<\rho<1.
\]
For \(B=K,D_\rho\), let \(U_B=p+u_B^s\) be the actual sound-soft total field,
with outgoing scattered field normalized by
\(u_B^s(r\theta)=e^{ikr}F_B(\theta)/r+O(r^{-2})\).
All observation directions and the complete complex far field are retained.

Define the exact constants
\[
 q=\sqrt{\frac{\sqrt3-1}{2}},\qquad
 G(s)=2s^3-15s^2+24s+1,\qquad
 s_*\in(5,129/25),\quad G(s_*)=0,
\]
\[
 c_*=\frac1{\sqrt{\sqrt{s_*}(s_*-3)}},\qquad
 \rho_*=\frac{c_*}{q},\qquad
 R_{\max}=\sqrt{\frac{\sqrt{21}-3}{2}},\qquad
 k_*=\frac{\pi}{R_{\max}(1-\rho_*)}.
\]
The specified root is unique. In particular
\[
 0<\rho_*<1,\qquad c_*>\frac9{20},\qquad
 \rho_*>\frac9{20q}>\frac{\sqrt2}{5r_*},
 \quad r_*=\sqrt{\frac{\sqrt5-1}{2}}.
\]
The decimal \(\rho_*\approx0.747887\) is descriptive only.

The claims submitted for later independent review are:

1. **New regional physical exclusion.** For every \(k>0,d\in S^2\) and
   \(0<\rho<\rho_*\), \(F_{D_\rho}\ne F_K\). Equivalently the original
   \(\delta_d\) is excluded from the true two-wall measure collision kernel.
   This includes the explicit closed subrange \(0<\rho\le9/(20q)\).
2. **Complete-shell consequence.** For every nonzero
   \(w\in H^1_0(\Omega_\rho)\),
   \[
   \frac{\int_{\Omega_\rho}|\nabla w|^2}
        {\int_{\Omega_\rho}|w|^2}
   >\frac{\pi^2}{(1-\rho)^2R_{\max}^2}.
   \]
   Consequently a hypothetical physical collision must obey both
   \(\rho\ge\rho_*\) and \(k(1-\rho)>\pi/R_{\max}\).
   In particular **all** \(0<\rho<1\) are excluded when \(0<k\le k_*\).
3. **Strict pairing on the entire eigenspace.** In either exclusion range,
   let
   \[
   E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2),\quad
   T_\rho w=\partial_{\nu_K}w|_{\partial K},\quad
   f_\rho=U_{D_\rho}|_{\partial K},\quad
   g_K=\partial_{\nu_K}U_K.
   \]
   Then \(f_\rho\ne0\),
   \[
   \int_{\partial K}\overline{f_\rho}\,T_\rho w=0
       \quad(w\in E_{\rho,k}),
   \qquad
   \Im\int_{\partial K}\overline{f_\rho}g_K
       =-k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2<0,
   \]
   and
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
   \ge\frac{k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2}
            {\|f_\rho\|_{L^2(\partial K)}}>0.
   \]
   No eigenvalue multiplicity or low channel is discarded.

These claims do not establish A154 for arbitrary measures, do not exclude
every remaining pair with \(\rho\ge\rho_*, k>k_*\), and do not solve general CB.
No full-target verified blueprint is asserted.

# END UNCHANGED CARRIED CANDIDATE_001 STATEMENT.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 PROOF.md

# C154 source estimate and complete physical consequences

AUTHOR_RESEARCH. Independent verification is coordinator-owned and has not
been invoked. The theorem is the scoped statement in STATEMENT.md.

## Fixed hypotheses and dependencies

All objects, frequency, direction, incidence coefficient, boundary conditions,
and radiation normalization are those in STATEMENT.md. The ordinary fixed
smooth-obstacle exterior Dirichlet theorem, all-mode Rellich implication,
interior analytic unique continuation, Green representation, and smoothness
of the actual normal traces are used with their exact scope in DEPENDENCIES.md.
No high-frequency theorem, old verdict, arbitrary density, or inverse
Herglotz map is a premise. Every new geometric and source estimate is below.

## Lemma 1: real and complex quartic geometry

Write \(P(z)=\sum(z_j^4+z_j^2)-1\) with bilinear complex squares.
On real space its Hessian is \(\operatorname{diag}(12x_j^2+2)>0\).
The real zero surface is compact, smooth, strictly convex, and encloses zero;
its dilates and their shells have connected exteriors and connected shells.
Its radial function \(R(\theta)>0\) satisfies
\[
 A(\theta)R^4+R^2=1,\qquad A(\theta)=\sum\theta_j^4\in[1/3,1].
\]
Thus \(r_*^2\le R^2\le R_{\max}^2\), with the constants in STATEMENT.md.
Equality \(R=R_{\max}\) occurs only at the eight body-diagonal directions,
because equality in \(\sum\theta_j^4\ge(\sum\theta_j^2)^2/3\) requires equal
coordinate squares.

The complex surface \(Q=\{P=0\}\) is smooth: simultaneous vanishing of all
\(P_j=2z_j(2z_j^2+1)\) would make each \(z_j^2\) either \(0\) or \(-1/2\).
Then \(P=-1-m/4\), \(m\in\{0,1,2,3\}\), never zero.
No global connectedness of \(Q\) is needed.

If \(\xi\in\rho\partial K\) and \(\xi_1=\xi_2=\tau\), the actual inner-wall
equation gives
\[
 2[(\tau/\rho)^4+(\tau/\rho)^2]
 +(\xi_3/\rho)^4+(\xi_3/\rho)^2=1.
\]
Consequently \(|\tau|\le\rho q\). Equality at the positive end is attained
only at \((\rho q,\rho q,0)\). This uses the actual homothetic source wall.

## Lemma 2: a global path and its exact minimum

For \(b\ge0\), define
\[
 D(b)=32b^4-8b^2+3,\qquad
 a(b)=\sqrt{\frac{6b^2-1+\sqrt{D(b)}}2},\qquad
 Z(b)=(a(b)+ib,a(b)-ib,0).
 \tag{1}
\]
Both roots in (1) are positive real roots. First \(D\ge5/2\).
Further
\[
 a(b)^2-b^2=\frac{4b^2-1+\sqrt{D(b)}}2>0.
\]
For \(b^2\ge1/4\) this is immediate; for \(b^2<1/4\), square positive
quantities and use \(D-(1-4b^2)^2=16b^4+2>0\).
Thus \(a>b\), and the roots define a real analytic path, holomorphic in a
neighborhood of each finite real parameter. Direct substitution gives
\[
 2(a^4-6a^2b^2+b^4)+2(a^2-b^2)-1=0,\quad P(Z(b))=0.
 \tag{2}
\]
At \(b=0\), \(a=q\), so the path starts on the original real wall.
As \(b\to\infty\),
\[
 a(b)=(1+\sqrt2)b+O(b^{-1}),\qquad a(b)-b=\sqrt2 b+O(b^{-1}).
 \tag{3}
\]

Let \(v(b)=a(b)-b>0\). It tends to infinity, while \(v(0)=q\) and
\(v'(0)=-1\). Therefore its global minimum is attained at an interior
stationary point. At any such point put \(u=a+b\), \(v=a-b\).
Equation (2) becomes
\[
 F(u,v)=-u^4/2+3u^2v^2-v^4/2+2uv-1=0.
 \tag{4}
\]
There \(v'=0\) means \(a'=1\), hence \(u'=2\), and differentiation gives
\[
 F_u=0,\qquad u^3=3uv^2+v.
 \tag{5}
\]
For \(w=u/v>1\), (5) implies \(w>\sqrt3\) and
\(v^2=1/[w(w^2-3)]\). Substituting this expression into (4) gives
\[
 2w^6-15w^4+24w^2+1=0.
 \tag{6}
\]
For \(s=w^2>3\), \(G'(s)=6(s-1)(s-4)\). The function is negative on
\([3,4]\), increases strictly for \(s>4\), and
\[
 G(3)=-8,\quad G(4)=-15,\quad G(5)=-4,\quad
 G(129/25)=3628/15625>0.
\]
It has exactly one root \(s_*>3\). Equations (5)-(6) determine uniquely
the positive \(v=c_*\), then \(u=\sqrt{s_*}c_*\), and then \(b=(u-v)/2\).
Every stationary point is therefore this same point. Since an interior
minimum exists, this proves
\[
 \min_{b\ge0}(a(b)-b)=c_*.
 \tag{7}
\]
In particular \(0<c_*<q\), and \(0<\rho_*<1\).
This argument checks all stationary possibilities; it does not infer a
global minimum from a plot or a selected numerical root.

For an explicit conservative bound set \(c=9/20\). Substitution of
\(a=b+c\) into the left side of (2) gives \(-f(b)\), where
\[
 f(b)=8b^4+\frac{36}5b^3-\frac{2529}{1000}b+\frac{41039}{80000}.
\]
The exact identity
\[
 f(b)=\left(b-\frac{23}{80}\right)^2
       \left(8b^2+\frac{59}5b+\frac{4899}{800}\right)
       +\frac{269}{16000}b+\frac{1397}{204800}>0
       \quad(b\ge0)
 \tag{8}
\]
is a positive rational certificate. For fixed \(b\), the left side of (2)
is a quadratic in \(a^2\) with positive leading coefficient, whose larger
root is \(a(b)^2\). A negative value at \((b+c)^2\) is strictly between
the two roots, hence \(a(b)>b+c\). Taking the attained minimum proves
\(c_*>9/20\), not merely a non-strict bound.

## Lemma 3: a legal source domain for the entire path

Fix \(0<\rho<\rho_*\) and the true inner wall \(\Gamma=\rho\partial K\).
For a real source \(\xi\in\Gamma\) write
\[
 Q_\xi(z)=(z-\xi)\cdot(z-\xi).
\]
Along (1),
\[
 Q_\xi(Z(b))
 =2(a^2-b^2)-2a(\xi_1+\xi_2)+|\xi|^2
   -2ib(\xi_1-\xi_2).
 \tag{9}
\]
At \(b=0\), all these numbers are positive real squared distances:
\((q,q,0)\notin\overline{D_\rho}\).
For \(b>0\), a radicand can be real only if \(\xi_1=\xi_2=\tau\).
Then Lemma 1 and (7) give
\[
 a-\tau\ge a-\rho q>b,\qquad
 Q_\xi(Z(b))=2(a-\tau)^2+\xi_3^2-2b^2>0.
 \tag{10}
\]
Thus no source radicand on this entire path lies in \((-\infty,0]\).

Define, without reference to a formally inverted operator,
\[
 \mathcal T_\Gamma=
 \{z\in\mathbb C^3: Q_\xi(z)\notin(-\infty,0]\text{ for every }\xi\in\Gamma\}.
 \tag{11}
\]
This is open: a compact source image disjoint from the closed cut has
positive distance from it, stable in a neighborhood of the target.
On it use the principal square root of every \(Q_\xi\). The choices are
holomorphic, jointly continuous in the real source, and agree with the
positive physical distance at real exterior points. On each compact target
subset, the radicands and roots stay uniformly away from their singular
sets, so the kernels and any fixed number of target derivatives are
uniformly bounded over the full source surface.

The signed coordinate permutation group preserves both \(K\) and \(\Gamma\).
Hence every \(H Z(b)\), with \(H\) in that group, also lies in
\(\mathcal T_\Gamma\): replace \(\xi\) by \(H^{-1}\xi\) in (9)-(10).
This changes the path only, not the incident wave or physical experiment.

## Lemma 4: the actual source representation and its zero propagation

Let \(\gamma=\partial_{\nu_D}U_D|_\Gamma\) be the actual normal derivative
of the fixed physical field. It is smooth, hence has finite \(L^1(\Gamma)\)
norm, for every fixed positive \(k,\rho\); interior Dirichlet resonances do
not invalidate the exterior problem.

With \(\Phi_k(z)=e^{ik\sqrt{z\cdot z}}/(4\pi\sqrt{z\cdot z})\), the exterior
Green formula and the bounded-domain Green identity for the entire \(p\) give
\[
 u_D^s=-D_kp-S_k\gamma+S_k\partial_{\nu_D}p,\quad
 D_kp-S_k\partial_{\nu_D}p=0\quad\hbox{outside }\overline D,
\]
and therefore
\[
 U_D(x)=p(x)-\int_\Gamma\Phi_k(x-\xi)\gamma(\xi)\,dS_\xi.
 \tag{12}
\]
The convention is \((\Delta+k^2)\Phi_k=-\delta\), with \(\nu_D\) outward
from the obstacle. Thus both original Green terms and their incident-wave
compensation have been retained. The density in (12) is never chosen freely
and no resonant single-layer inverse is used.

Use the principal roots from (11) to define the right side of (12) as a
single holomorphic function \(\mathcal U\) on \(\mathcal T_\Gamma\).
The uniform compact-set bounds in Lemma 3 and \(\|\gamma\|_{L^1}<\infty\)
justify holomorphy and differentiation under the complete integral.
It equals the physical total field on real exterior points.

Suppose the original complete far fields coincide. Their difference is
outgoing; the all-mode Rellich implication gives \(U_D=U_K\) outside \(K\).
The actual \(U_D\) is smooth across \(\partial K\), so its trace there is zero.
At \(HZ(0)\), the implicit function theorem represents \(Q\) by two complex
coordinates, with real parameter values describing an open real wall patch.
The restriction of \(\mathcal U\) to this graph vanishes on that real patch.
Applying the one-variable holomorphic identity theorem successively in the
two coordinates proves vanishing on an open complex surface neighborhood.

Now \(Q\cap\mathcal T_\Gamma\) is a complex manifold, and the continuous
image of \(b\in[0,\infty)\mapsto HZ(b)\) lies in one connected component.
The identity theorem for a holomorphic function on that component yields
\[
 \mathcal U(HZ(b))=0\qquad\hbox{for every }b\ge0.
 \tag{13}
\]
This uses a full complex surface zero germ, not one value at a curve endpoint.
It uses no extension across an unpaid source contact and no unproved global
connectedness or single-valuedness assertion.

## Lemma 5: the whole-source tail at the fixed original frequency

Put \(\alpha=1+\sqrt2\) and
\[
 V=(\alpha+i,\alpha-i,0),\qquad
 s_0=\sqrt{V\cdot V}=2\sqrt{1+\sqrt2}>0.
\]
By (3), \(HZ(b)=bHV+O(b^{-1})\). Uniformly for the fixed compact real
source surface,
\[
 Q_\xi(HZ(b))=b^2s_0^2-2b(HV)\cdot\xi+O(1),
\]
\[
 \sqrt{Q_\xi(HZ(b))}
   =bs_0-\frac{(HV)\cdot\xi}{s_0}+O(b^{-1}).
 \tag{14}
\]
To justify the branch and uniformity, divide the first identity by
\(b^2s_0^2\). It is \(1+O(b^{-1})\) uniformly; its analytic square-root
series near 1 has a uniform quadratic remainder. Since \(bs_0>0\), this
is precisely the same principal root as in (11), not a new tail branch.
In particular for some fixed \(B,C>0\), all \(b\ge B\) and \(\xi\in\Gamma\)
obey
\[
 |\sqrt{Q_\xi(HZ(b))}|\ge s_0 b/2,\qquad
 |\Im\sqrt{Q_\xi(HZ(b))}|\le C.
\]
Consequently the **complete actual source** satisfies
\[
 \left|\int_\Gamma \Phi_k(HZ(b)-\xi)\gamma(\xi)\,dS_\xi\right|
 \le \frac{e^{kC}}{2\pi s_0 b}\|\gamma\|_{L^1(\Gamma)}.
 \tag{15}
\]
All constants may depend on the fixed \(k,\rho\) and its actual response.
They are finite by the real exterior theorem and the displayed geometry;
no effective numerical density bound is needed for this contradiction.
There is no modal truncation and no \(k\to\infty\) limit.

Choose distinct indices \(i,j\) with at least one of \(d_i,d_j\) nonzero.
Choose a signed permutation \(H\) so
\[
 d\cdot H(e_1-e_2)=-|d_i|-|d_j|=-\beta<0.
\]
This is possible by choosing the two column signs independently, including
when one coordinate of \(d\) vanishes. Along this path the unchanged original
plane has modulus
\[
 |p(HZ(b))|=\exp(k\beta b).
 \tag{16}
\]
Equations (12)-(13) would equate (16) to the source in (15), impossible as
\(b\to\infty\). This proves the regional physical exclusion.

The extra structure is used exactly at (10) and (14): the homothetic quartic
source-plane bound excludes every kernel cut, and the quartic escape has
positive real leading squared radius. Estimate (15) avoids Hankel inversion
altogether. It does not assert that analytic angular decay pays a factorial loss.

## Lemma 6: strict complete-shell lower bound

For \(w\in C_c^\infty(\Omega_\rho)\), fix \(\theta\) and put
\(A=\rho R(\theta)\), \(B=R(\theta)\), \(h(r)=rw(r\theta)\).
Integration by parts, with \(h(A)=h(B)=0\), gives
\[
 \int_A^B r^2|\partial_rw|^2\,dr=\int_A^B|h'|^2\,dr,\qquad
 \int_A^B r^2|w|^2\,dr=\int_A^B|h|^2\,dr.
\]
The cross term \(-\int (|h|^2)'/r\) cancels the \(|h|^2/r^2\) term.
The one-dimensional Dirichlet inequality, integrated in \(\theta\), yields
\[
 \int_{\Omega_\rho}|\nabla w|^2
 \ge\int_{\Omega_\rho}
       \frac{\pi^2}{(1-\rho)^2R(\widehat x)^2}|w(x)|^2\,dx.
 \tag{17}
\]
Density extends (17) to \(H^1_0\); the weight is bounded and positive since
\(r_*\le R\le R_{\max}\).
By Lemma 1, this weight is strictly greater than
\(\pi^2/[(1-\rho)^2R_{\max}^2]\) away from finitely many rays, a set of full
three-dimensional measure in the shell. A nonzero \(L^2\) function cannot
be supported on those rays. Thus (17) is strictly greater than that constant
times \(\|w\|^2\) for every nonzero \(w\in H^1_0\).

Under a physical collision, \(w=U_D|_{\Omega_\rho}\) has zero values on both
walls and solves Helmholtz. It is nonzero: otherwise analytic unique
continuation gives \(U_D=0\) on the connected exterior, contradicting
\(p=-u_D^s=O(|x|^{-1})\) on real infinity. Green's identity gives its Rayleigh
quotient \(k^2\). Therefore
\[
 k(1-\rho)>\pi/R_{\max}.
 \tag{18}
\]
For \(0<k\le k_*\), (18) is incompatible with \(\rho\ge\rho_*\);
the complementary \(\rho<\rho_*\) range is excluded by Lemma 5.
This proves the closed frequency endpoint in STATEMENT.md. Strictness is
newly justified here, not silently inherited from an older non-strict bound.

## Lemma 7: all eigenspace multiplicities and the signed pairing

Let \(f=U_D|_{\partial K}\), \(h=\partial_{\nu_K}U_D|_{\partial K}\).
For any \(w\) in the complete Dirichlet eigenspace \(E_{\rho,k}\), Green's
identity in \(\Omega_\rho\) for \(\overline{U_D}\) and \(w\) gives
\(\int_{\partial K}\overline f\,T_\rho w=0\). On the inner wall both
Dirichlet values vanish; on the outer wall \(w=0\). The inner shell normal
is \(-\nu_D\) and the outer normal is \(\nu_K\).
The imaginary part of the energy identity for \(U_D\) in this shell is
\[
 \Im\int_{\partial K}\overline f\,h=0.
\]
In the exterior of \(K\), \(V_0=U_D-U_K\) is outgoing, has value \(f\),
normal derivative \(h-g_K\), and complete far field \(F_D-F_K\).
Green's identity in a large truncated exterior, whose inner normal is
\(-\nu_K\), and the differentiated outgoing asymptotic give
\[
 \Im\int_{\partial K}\overline f\,(h-g_K)
       =k\|F_D-F_K\|_{L^2(S^2)}^2.
\]
Subtracting proves the negative pairing in STATEMENT.md. It is strictly
negative because of Lemmas 5-6, not because a residual has been named.
If \(f=0\), exterior uniqueness for \(V_0\) would make the far-field
difference zero, so \(f\ne0\). Cauchy-Schwarz applied to
\(\ell(g_K-T_\rho w)=\ell(g_K)\), where
\(\ell(h)=\int\overline f h\), gives the stated distance bound.
This holds for every vector in the full eigenspace, including all crossings,
accidental multiplicities, and low angular channels.

## Theorem: regional original-plane-wave exclusion and frequency corollary

### statement

The complete scoped statement is STATEMENT.md, reproduced there with all
constants and quantifiers; it is not the unresolved full C154 target.

### proof

Lemmas 1-5 prove its regional physical exclusion and its explicit subrange.
Lemma 6 proves the strict complete-shell bound and the closed all-ratio
frequency corollary. Lemma 7 proves its complete-space strict pairing.

## Scope limitations, first open arrow, and reproduction

This proof is complete only for its declared regional theorem and corollary.
For the original main target the first open arrow is an actual source
continuation/tail estimate beyond the paid source domain for the remaining
\(\rho\ge\rho_*, k>k_*\) regime. A fixed-source kernel contact does not prove
an actual field singularity or exclude another path. UNPROVED.md gives the
precise estimate and the required further attack.

Reproduce the geometric identities and rational certificate directly from
(1)-(10); `node results/c154/scripts/exact_checks.cjs` independently checks
the polynomial identities using BigInt fractions and verifies restored
input hashes. Its computation is not a substitute for the analytic proof
and is not independent mathematical verification. No numerical optimization
or external paper theorem is needed for the theorem above.

# END UNCHANGED CARRIED CANDIDATE_001 PROOF.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 DEPENDENCIES.md

# Exact dependency boundary

Status: AUTHOR_RESEARCH. No correctness verdict is a mathematical premise.

## Carrying fixed physical theorem

**local-C152 / FIXED_PHYSICAL_FOUNDATION, sections 1–2** (no arXiv id).
Immutable carrier: `data/c154.refs/c153_proof.md`, commit
`7c5dbf5918ec50e930b9e90f4786c6d560f41dd3`, SHA-256
`7ad24b4542f9e7581381bdfb458b013c3982c772bcaaf77a5a3126ab1c0c533a`.
The complete embedded foundation body was read. Its complete body is also
included in `CARRYING_FOUNDATION.md` for the later independent reader.

The precise used statement is: for a fixed bounded \(C^\infty\) obstacle with
connected exterior in \(\mathbb R^3\), every fixed real \(k>0\) and smooth
Dirichlet datum have a unique outgoing exterior Helmholtz solution, smooth
up to the boundary. Its actual normal trace is smooth. It has the complete
differentiated far-field expansion \(u^s=e^{ikr}F/r+O(r^{-2})\),
\(\partial_ru^s=ik e^{ikr}F/r+O(r^{-2})\). Zero complete far field implies
zero outgoing field in the connected exterior. Its exterior Green formula,
with \((\Delta+k^2)\Phi=-\delta\) and obstacle-outward normals, is
\(u^s=D(u^s|_\Gamma)-S(\partial_\nu u^s)\).
Interior Dirichlet resonances are allowed.

The supplied body proves these facts using complete outgoing spherical modes,
Green flux, the all-frequency combined-field construction, its interior
impedance uniqueness argument, and boundary layer regularity. It does not
assume a simple eigenvalue or invert a resonant single-layer operator.
Both \(K\) and \(\rho K\) satisfy its hypotheses by Lemma 1 of PROOF.md.
The original plane wave has smooth boundary data.

## Elementary classical inputs with their used statements

1. A Helmholtz solution is real analytic in its open real domain. One proof
   is the harmonic lift \(e^{kt}u(x)\) in one higher dimension; harmonic
   derivative estimates give local factorial bounds. Consequently a solution
   zero on an open set vanishes on its connected domain.
2. The holomorphic implicit function theorem applies where a defining
   derivative is nonzero. A holomorphic function on a connected complex
   manifold that vanishes on a nonempty complex-open subset vanishes there
   identically. To obtain that subset from the real wall, PROOF.md explicitly
   uses two successive one-variable identity theorems.
3. For \(h\in H^1_0(A,B)\),
   \(\int|h'|^2\ge\pi^2(B-A)^{-2}\int|h|^2\). This follows from the complete
   sine expansion, or the one-dimensional Dirichlet variational principle.
   Density of compact smooth functions gives the stated Sobolev form.
4. On a bounded smooth shell, a Dirichlet eigenfunction is smooth up to the
   boundary; Green's identity is valid. Its full eigenspace is used throughout.
   The proof of the estimate does not require a list of eigenvalues.
5. Cauchy-Schwarz and compact-set differentiation under an integral with a
   fixed \(L^1\) density are used with the uniform kernel bounds displayed
   in PROOF.md.

## New carrying derivations

All of the following are proved in PROOF.md: the actual source-plane support
bound, the smooth global conjugate-coordinate path, its exact global minimum,
the positive rational certificate, cut avoidance for all source points, the
principal-root domain, full complex-surface zero propagation, the actual
\(O(b^{-1})\) source estimate, the unchanged-plane exponential contradiction,
strictness of the full-shell inequality, and complete-space pairing signs.
The exact arithmetic script checks identities; it is not an analytic proof
oracle or independent reviewer.

The coordinator's `ACTUAL_QUARTIC_PATH_001.md` and
`ACTUAL_QUARTIC_PATH_002.md` are author-side candidate inputs, not accepted
dependencies. Their equations have been reconstructed. The first note was
received after the author's initial diagnostic path computation; that
chronology does not establish novelty or independence of the final proof.

## Read context that is not a proof premise

The fixed seven-file task packet and the problem statement were read completely.
Complete old embedded bodies read for context or scope comparison include
PHYSICAL_TRACE_MATCH, RESONANCE_LEDGER, ATOMIC_AND_TWO_COPY,
PHYSICAL_EXCLUSION_SMALL_RHO, C143_PROOF_002, C143_DEPENDENCIES_002, and
C143_PROOF_007. Both retained C152 author diagnostics were also read completely.
The C143 entire-rigidity theorem is not needed by the frozen regional proof.

C153's high-frequency theorem and its acceptance are not carrying premises.
No numerical \(H(d)\), finite enumeration of actual collision points, old Xi
extension, or hidden multiplicity bound is used. The full C153 archive has
not been re-audited; reading selected complete embedded bodies is not claimed
to be reading the whole archive.

## External retrieval

Two native theorem searches returned unrelated results and supplied no theorem
used in this candidate. Built-in web search supplied no carrying scattering
theorem. The diagnostic Hankel discussion outside this candidate checks NIST
DLMF §§10.47, 10.50, and 10.19(i); those facts do not carry the regional proof.
No paper result has been substituted for the new actual source estimate.

# END UNCHANGED CARRIED CANDIDATE_001 DEPENDENCIES.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 SCOPE.md

# Scope, old coverage, and evidence status

This is a delta_d-specific physical exclusion for the original quartic and its
strict dilates, at the original fixed frequency and direction with coefficient
one. The measure collision operator is unchanged; the theorem excludes its
particular element delta_d. It does not prove A154 or atom-freeness of that
kernel for all finite measures.

The new source estimate is the whole-integral bound (15) in PROOF.md. It
includes the actual complete inner-wall response. The final Green pairing
annihilates the entire shell eigenspace, without finite-mode replacement.

## Comparison with the completely read older bodies

* C152 PHYSICAL_EXCLUSION_SMALL_RHO states the explicit all-frequency range
  \(0<\rho\le\rho_0=\sqrt2/(5r_*)\). Its coordinate path and halfspace tube
  do not give the conjugate-coordinate source-plane bound in this candidate.
* C143 packet002's unconditional central theorem requires the competitor to
  lie in the ball of radius \(3/10\). For a dilate this gives
  \(\rho R_{\max}\le3/10\) (with the source's stated containment convention).
  It is not the present range.
* C143's further source-contact theorem is necessary/conditional; it does
  not establish that all contacts are field singularities or provide an
  unconditional exclusion for the new band.
* C152's explicit all-ratio sector bounds are \(k^2\le19c_{\rm cube}\),
  and \(k^2\le24c_{\rm cube}\) for body-diagonal directions, with
  \(c_{\rm cube}=\pi^2/(4r_*^2)\). Its complete-shell Poincare argument is
  reused with strictness newly derived here; the new corollary depends on
  the new source cutoff, not on rebranding that spectral identity.

The increment is nonempty in exact arithmetic. Since \(q<5/8\) and \(r_*>3/4\),
\[
 \rho_*>\frac9{20q}>\frac{18}{25},
 \qquad \rho_0<\frac{4\sqrt2}{15}<\frac25<\frac{18}{25}.
\]
Thus \(\rho=2/3\), for example, lies strictly inside the new source range
and outside both old explicit small-source ranges. This is an illustration,
not a replacement of the theorem's arbitrary original parameters.

Also \(R_{\max}<1\) gives \(k_*>25\pi/7\), while even the larger old
body-diagonal threshold satisfies
\[
 \frac{\pi\sqrt{24}}{2r_*}<\frac{10\pi}{3}<\frac{25\pi}{7}.
\]
Therefore the explicit all-ratio low-frequency certificate strictly extends
the older stated one. No unknown spectral event is asserted to exist.

The new ratio theorem holds at every positive frequency independently of the
non-effective C153 \(H(d)\). We neither claim that a displayed frequency is
below an unknown \(H(d)\), nor that every point of the new band escaped every
possible old parameter-specific spectral filter. The increment is a new
unconditional, uniformly stated source certificate and an explicit larger
all-ratio frequency interval. It is not a new enumeration of collision points.

## Endpoint and remaining regime

The regional source theorem is open at \(\rho=\rho_*\). At the minimum point
of the path, the actual source \((\rho_*q,\rho_*q,0)\) has zero radicand.
This diagnoses that representation on that path only. It does not prove an
actual field singularity. The all-ratio frequency corollary includes \(k=k_*\)
because the shell lower bound is strictly stronger for every nonzero function.

Candidate_001 does not claim any regional-source exclusion for
\(\rho\ge\rho_*\) at arbitrary high fixed \(k\). The subsequent remaining-regime
research is recorded separately; it does not inherit acceptance from this file.

## Verification and novelty

Independent review: NOT_RUN, by the explicit coordinator-owned separation.
Lean/Horizon: NOT_RUN. No blueprint_verified.md is written.
The exact arithmetic log checks identities and input bytes only.
The exploratory floating computation is preserved but carries no theorem.
No literature-priority or world-first claim is made. Canonical/control state,
branches, PR91, old Goal, and other projects are untouched.

# END UNCHANGED CARRIED CANDIDATE_001 SCOPE.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 UNPROVED.md

# Explicit unresolved obligation

A154 is UNPROVED. The full C154 target is not solved by the regional theorem.

After candidate_001 the sole first open mathematical arrow is:

> For a hypothetical collision at a remaining fixed
> \(\rho\ge\rho_*,\ k>k_*,\ k(1-\rho)>\pi/R_{\max}\), obtain a continuation of
> the same actual zero-wall germ along a suitable unbounded complex quartic
> path, with its complete correlated source representation bounded by
> \(C/b\) (or another bound strictly smaller than the unchanged plane), through
> the interval not covered by the fixed-source principal-root domain.

This is a concrete source estimate, not the assertion that individual kernel
contacts are genuine field singularities. The continued object may need both
Green traces or a legal compact complex source cycle with the actual traces.
One must prove its existence, branch tracking, norm bound, and terminal branch
rather than declare a formal contour deformation.

The equivalent angular attack still lacks control of the complete correlated
high-order Cauchy extraction after the fixed-\(k\) factorial Hankel multiplier,
including low-to-high coupling. The literal homothetic operator identity does
not supply that estimate. These are alternative approaches to the same open
physical arrow, not additional hypotheses of the frozen theorem.

The frozen regional proof has no claimed unproved line within its declared
scope. Whether that proof passes independent review remains a separate gate.
Any later source-contact or deformation observations are author research
unless separately frozen and reviewed.

# END UNCHANGED CARRIED CANDIDATE_001 UNPROVED.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 CARRYING_FOUNDATION.md

# BEGIN COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
Role: carrying_derivation

# Fixed-obstacle physical and analytic foundation

AUTHOR_RESEARCH. This reconstructs the real physical inputs used below;
it imports no C150/C151 complex field domain. The obstacle in this file
is any fixed bounded C-infinity obstacle B with connected exterior in R^3;
the application is B=K or a fixed positive dilate of K. k is positive
real unless a local complex neighborhood is explicitly mentioned.

## 1. Conventions, uniqueness, and all radiation modes

Let Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), so
(Delta_x+k^2)Phi_k=-delta_y. The normal nu points out of B.
The total field is U_B=exp(ik delta.x)+u_B^s, with zero Dirichlet trace
and outgoing scattered field. The far-field normalization is

    u_B^s(r theta)=exp(ikr) A_B(theta;k,delta)/r+O(r^-2),
    partial_r u_B^s=ik exp(ikr) A_B/r+O(r^-2).

These expansions and their differentiated versions follow from the
outgoing Green representation on any enclosing sphere: expand its
smooth kernel for large r, uniformly with all angular derivatives.
No physical field is truncated in this argument.

For completeness the outgoing uniqueness input retains all spherical
harmonics. Outside an enclosing sphere every outgoing Helmholtz solution
has a complete expansion in h_l^(1)(kr)Y_lm(theta), obtained by projecting
the equation onto the orthonormal spherical harmonics and using the
radiation condition in each radial ODE. On spheres outside that initial
sphere the series and its derivatives converge in the required Sobolev
spaces. The nonzero outgoing leading coefficient of h_l^(1) shows that
zero complete far field forces every coefficient to be zero. Interior
analytic continuation on the connected exterior then makes the solution
zero everywhere. This is the version of Rellich's implication used here.

For zero exterior Dirichlet data Green's identity on a truncated exterior
has real volume terms. Its imaginary part, followed by the far-field
expansion, gives k||A||^2=0. The preceding all-mode argument proves
uniqueness at EVERY positive k, with no interior eigenvalue exclusion.

Interior analyticity/UCP can be seen without a boundary continuation
theorem: if (Delta+k^2)u=0, then exp(kt)u(x) is harmonic in (x,t).
Local harmonic derivative estimates give factorial bounds and hence real
analyticity. Zero Dirichlet and normal traces on a smooth surface allow
weak zero extension across that surface: integration by parts has neither
a value nor a derivative jump distribution. Interior elliptic regularity
and the same analyticity then give boundary Cauchy uniqueness.

## 2. Fixed-boundary combined-field construction

Write S_k phi=int_Gamma Phi_k phi and
D_k phi=int_Gamma partial_nu_y Phi_k phi. On Gamma the two traces are

    gamma_+ D=(1/2+K_k), gamma_- D=(-1/2+K_k),
    gamma_+ S=gamma_- S=S_k,
    partial_nu,+ S=(-1/2+K'_k),
    partial_nu,- S=(1/2+K'_k),
    partial_nu,+ D=partial_nu,- D.

Here + means the exterior side and all derivatives use the SAME nu.
The jump signs follow by comparison with the flat-plane Laplace kernel,
whose flux is -delta; the smooth Helmholtz remainder has no jump.
For a C-infinity compact surface the boundary S_k and K_k map H^s
continuously into H^(s+1), for each finite s. The specific reason is their
weak order-one singularity: in a smooth graph chart the single-layer
kernel has leading term a smooth coefficient times |t-t'|^-1 on a
two-dimensional tangent plane. The double-layer numerator
nu_y.(x-y)=O(|x-y|^2) gives the same order. Fourier transformation in
the tangent variables gives order -1 symbols; Taylor subtraction of
the smooth chart coefficients gives successively smoother remainders.
A finite partition of unity gives the stated Sobolev bound. In particular
they are compact on H^s by compact Sobolev embedding on Gamma.
These are local real layer-potential facts, not assumptions about a
continued complex density.

Fix any eta>0, independent of k, and seek

    u^s=(D_k-i eta S_k)phi,
    B(k)phi:=(1/2+K_k-i eta S_k)phi=-p|Gamma.             (F1)

B(k) is one half identity plus a compact operator on H^(1/2), hence
Fredholm of index zero. Its kernel is zero for every positive real k.
Indeed, if B(k)phi=0, compact-operator smoothing in this equation first
bootstraps phi to every Sobolev order, so the following traces are smooth.
The exterior potential v vanishes by section1. The jumps then give

    v_int=-phi, partial_nu v_int=-i eta phi=i eta v_int.

The imaginary part of the bounded-domain Green identity implies
eta int_Gamma |v_int|^2=0. Thus both Cauchy traces vanish, and UCP gives
v_int=0 and phi=0. This argument does not require invertibility of the
interior Dirichlet problem. Fredholm alternative proves invertibility
of B(k), and (F1) constructs the unique physical solution.
The same smoothing argument for smooth -p makes phi and the actual
normal derivative smooth. General H^(1/2) data give the usual local
H^1 solution and H^(-1/2) normal trace by the layer mapping bounds;
only smooth plane data are used in the subsequent derivations.

## 3. Analyticity in frequency of the COMPLETE far field

On the fixed compact Gamma, the power series for exp(ik|x-y|) and all
its k derivatives converge in the layer-operator norms just used, locally
uniformly in complex k. The leading singularity is independent of k,
and the compact source diameter bounds the remaining power-series
coefficients by C^n/n! with the corresponding finite derivative factors.
Consequently k->B(k) is operator-holomorphic. At any positive k0 its
inverse is locally holomorphic by the convergent Neumann series

    B(k)^-1 = [I+B(k0)^-1(B(k)-B(k0))]^-1 B(k0)^-1.

The boundary datum -exp(ik delta.y) is holomorphic in every H^s.
Formula (F1) therefore gives a locally holomorphic density in every
fixed Sobolev order. Its actual far field is

    A_B(theta;k,delta)
      =(1/(4pi)) int_Gamma
           [-ik theta.nu_y-i eta] exp(-ik theta.y) phi(k,y) dS_y. (F2)

This follows by expanding the same actual combined-field potential at
infinity. The map k->A_B(.;k,delta) is holomorphic into L^2(S^2), and
indeed into every fixed angular C^m space, near every positive real k0.
No assertion of one complex inverse neighborhood uniform in all k is
needed. The construction retains every observation angle and all modes.

## 4. Exact scale covariance with the original unit incident coefficient

Uniqueness applied after x=rho y gives

    U_{rho K}(x;k,delta)=U_K(x/rho;rho k,delta),
    A_{rho K}(theta;k,delta)=rho A_K(theta;rho k,delta).   (F3)

The incident plane on the right is exp(i rho k delta.(x/rho))=p(x).
The far-field factor rho comes from |x/rho|^-1 in dimension three.
This identity is valid at every positive k and each fixed rho>0.
An equality A_K(k)=rho A_K(rho k) at a single k is not an identity at
all k, nor can it be iterated with the same rho without additional data.

## Dependency boundary

Used foundational facts are the compact Sobolev embedding on a smooth
compact surface, the Fredholm alternative for identity plus compact,
Fourier characterization of local weakly singular kernels and standard
weak elliptic regularity. Their hypotheses and carrying layer arguments
are displayed here. No advanced external paper theorem or unread C151
ancestor is a premise. This file does not prove a high-frequency estimate.


# END COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
# END UNCHANGED CARRIED CANDIDATE_001 CARRYING_FOUNDATION.md


# Coordinator carrying clarification: entire outgoing uniqueness

This short standard implication is supplied explicitly for the symmetry
projection argument. It is an author-side mathematical contribution and is
part of the proof being submitted, not an independent verdict or a new
hypothesis.

Let \(h\) solve \((\Delta+k^2)h=0\) on all of \(\mathbb R^3\), \(k>0\),
and be outgoing outside a ball. Green's identity on a full real ball gives
\(\Im\int_{\partial B_R}\overline h\,\partial_rh=0\), because the volume
energy is real and there is no inner boundary or singular source. The complete
differentiated outgoing expansion supplied in the carrying foundation then
gives \(k\|h^\infty\|_{L^2(S^2)}^2=0\). All-mode Rellich implies \(h=0\)
outside that ball, and analytic unique continuation gives \(h=0\) everywhere.
Every finite signed-coordinate transform of an entire plane combination
remains entire; every such transform of an outgoing scattered field remains
outgoing. Hence the nonzero incident combinations displayed in candidate_002
cannot be the negatives of outgoing fields on the connected exterior.

# END COMPLETE UNCHANGED C154 CARRYING BODY

# Main scoped theorem

## statement

# C155 scoped author theorem: actual-density rotation bound and new exclusion

AUTHOR_RESEARCH. Independent acceptance: NONE. Formal proof/Lean: NONE.
This statement is unconditional within its stated hypotheses; W and DC
are conclusions in the declared interval, not additional assumptions.
It does not assert the full C155 homothetic target.

Fix K={x in R3:sum_j(x_j^4+x_j^2)<1}, D_rho=rho K, 0<rho<1,
the original k>0, d in S2, and coefficient-one p(x)=exp(ik d.x).
Let U_B=p+u_B^s be the actual exterior sound-soft total field for B=K,D_rho,
with u_B^s(r theta)=exp(ikr)F_B(theta)/r+O(r^-2), and let
gamma=partial_(nu_D)U_D on Gamma=partial D. Normals point out of obstacles.
Every observation direction, frequency, harmonic phase and multiplicity
is retained.

Define

    r_*^2=(sqrt(5)-1)/2, Rmax^2=(sqrt(21)-3)/2,
    q^2=(sqrt(3)-1)/2,
    G(s)=2s^3-15s^2+24s+1,
    s_* is the unique root >3, with 5<s_*<129/25,
    c_*=[sqrt(s_*)(s_*-3)]^(-1/2), r_c=sqrt(2)c_*, rho_*=c_*/q,
    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2), b0=Rb exp(-1/20),
    rho_new=(147/125)r_c,
    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For every l>=0 and -l<=m<=l, using the full usual orthonormal harmonic
basis and exact spherical Bessel function, put

    J_l(t)=(2l+1)!! t^(-l)j_l(t),
    M_lm=int_Gamma gamma(xi)|xi|^l J_l(k|xi|)
                                      conjugate(Y_lm(xihat))dS_xi.

For Claim 3 the exact bilinear test convention is, with s=|xi|,

    H_n(t)=i t^(n+1) h_n^(1)(t)/(2n-1)!!, (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    c_n=4 pi i^n k^n/(2n-1)!!.

Thus M_lm=int_Gamma gamma t^+_lm and
int_Gamma gamma t^-_nnu=c_n conjugate(Y_nnu(d)).
Every residual pairing in Claim 3 is bilinear int gamma e; with the
linear-first Hilbert convention it is <gamma,conjugate(e)>.

Claim 1 (new all-order actual-response bound).
For every fixed rho,k,d there is a finite C(rho,k,d), independent of l,m,
such that

    ||M_l||_(ell2_m)<=C(rho,k,d) sqrt(2l+1)(rho b0)^l, all l>=0.

The same bound holds for rho=1 as a calibration. The constants satisfy

    r_c<b0<125/147<sqrt(2)q,
    rho_*<rho_new<1.

Claim 2 (new proper physical exclusion and a corollary).
For every original k,d, F_(D_rho)!=F_K whenever 0<rho<=rho_new.
In particular the previously unexcluded closed band [rho_*,rho_new]
is included. The stated endpoint is paid by b0<125/147.
Combining this new statement with the unchanged C154 collision energy
inequality gives F_(D_rho)!=F_K for every 0<rho<1 whenever 0<k<=k_new.
The frequency endpoint is included and k_new>k_dagger.
No maximality of the convenient algebraic rho cutoff is claimed;
the proof also works wherever rho b0<r_c.

Claim 3 (complete original dual certificate in the new ratio interval).
For 0<rho<=rho_new, the explicit full operator T and polynomial tests
in PROOF part C give, under the original collision equations,

    t^+_(lm)=sum_(n<=N_l,nu) a_(lm,nnu)t^-_(nnu)
               +int_Sigma beta_(lm)(x)Phi_k(x-xi)dS_x+e_(lm)(xi),

and, for a chosen rho b0<r1<r_c, the combined actual known contribution
and residual satisfy

    ||A_l||_(ell2_m)+(sum_m||e_(lm)||_(L2Gamma)^2)^(1/2)
                                  <=C'(1+l)^(1/2)r1^l.

Every discarded inner degree is covered by an explicit geometric tail.
No quantitative complexity bound on the selected polynomial degree L_l
is asserted. The estimate is for the sum of both known contributions.

Claim 4 (full-space strict actual pairing in either exclusion range).
Let E=ker(-Delta^D_(K\D)-k^2), T_rho w=partial_(nu_K)w|Sigma,
f=U_D|Sigma, and g_K=partial_(nu_K)U_K. Then f!=0,

    int_Sigma conjugate(f)T_rho w=0 for every w in E,
    Im int_Sigma conjugate(f)g_K=-k||F_D-F_K||_2^2<0,
    dist_(L2Sigma)(g_K,T_rho E)>=k||F_D-F_K||_2^2/||f||_2>0.

All eigenspace multiplicities and low modes are included. The bound is
for each actual fixed experiment, not uniform over k,rho,d.

Scope boundary.
The full target remains open. A conservative remaining set is

    rho_new<rho<1, k>k_new,
    k^2 Rmax^2>pi^2/(1-rho)^2+6,

inside the original curved region R. This is not replaced by a rectangle.
At rho=1 the actual diagonal collision is not excluded. No general
atomic-incidence theorem, frequency-independent exact radius theorem,
global W/DC beyond the declared range, C153 high-frequency theorem,
or broader CB/T_QN conclusion is asserted.

## proof

Part A proves claim 1 on the explicit strip. Part B sections 1-5 completes claim 2
for the ratio interval, including the strict endpoint. Part D section 4 and the
complete carried C154 energy proof give its frequency corollary. Parts C and D
section 1 prove claim 3 with the full tail. Part B section 6 proves claim 4 for
the entire eigenspace in both exclusion ranges. This proves only the stated
scoped author theorem; FIRST_UNPROVED.md records the remaining full target.


# Exact author arithmetic material supplied to this review

This code and its recorded output only check the stated rational inequalities; they do not independently prove the analytic or physical theorem. They are supplied as complete author dependencies.

```javascript
// Exact rational inequalities only. No floating-point scattering or scan.
const fs=require('fs');
const gcd=(a,b)=>b?gcd(b,a%b):a;
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0){a=-a;b=-b}const g=gcd(a<0?-a:a,b);return {a:a/g,b:b/g}}
const add=(x,y)=>R(x.a*y.b+y.a*x.b,x.b*y.b);
const mul=(x,y)=>R(x.a*y.a,x.b*y.b);
const pow=(x,n)=>R(x.a**BigInt(n),x.b**BigInt(n));
const lt=(x,y)=>x.a*y.b<y.a*x.b;
const show=x=>`${x.a}/${x.b}`;
const r=R(25,28),c1=mul(pow(r,3),R(1,3));
const c2=add(mul(pow(r,5),R(1,3)),mul(pow(r,3),R(8,27)));
const D=mul(R(31,140),add(mul(R(12,5),c1),mul(R(4,5),c2)));
const eps=mul(R(550,273),D);
const checks={
  D0_lower:lt(pow(R(151,100),2),R(1691,735)),
  Rstrip_upper:lt(R(200,251),pow(r,2)),
  rstar_lower:lt(pow(add(mul(pow(R(39,50),2),R(2)),R(1)),2),R(5)),
  chord_relative_error:lt(eps,R(2,5)),
  root_improves_old:lt(pow(R(37234,21609),2),R(3)),
  root_upper:show(R(125,147)),
  epsilon_upper:show(eps), D_upper:show(D)
};
if(Object.values(checks).some(x=>x===false))throw new Error(JSON.stringify(checks));
fs.writeFileSync('results/c155/ROTATION_RATIONAL_CERTIFICATE.json',JSON.stringify(checks,null,2)+'\n');
process.stdout.write(JSON.stringify(checks,null,2)+'\n');

```

Recorded output:
```json
{
  "D0_lower": true,
  "Rstrip_upper": true,
  "rstar_lower": true,
  "chord_relative_error": true,
  "root_improves_old": true,
  "root_upper": "125/147",
  "epsilon_upper": "176174453125/444001678848",
  "D_upper": "640634375/3252759552"
}

```


Use AGENTS.md to verify the above proof for the statement.