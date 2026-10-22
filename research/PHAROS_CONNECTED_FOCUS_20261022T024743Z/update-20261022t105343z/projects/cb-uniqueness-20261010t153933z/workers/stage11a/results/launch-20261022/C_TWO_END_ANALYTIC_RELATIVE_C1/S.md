# A fixed-mouth two-end family with relative parameter control

Worker stage11a, continuation round, execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED. No fact submission is authorized or made.
This is one complete theorem candidate, with its proof in P.md. It is not
an accepted predecessor. The old candidate d24a21d997b0ac61 is reconstructed
inside the proof, rather than used as a premise.

## Definitions, experiment, and norms

Fix k>0 and d in the real unit sphere S² before choosing any material.
The only physical incident field is p(x)=exp(ik d·x), with coefficient one.
A legal CB material is a nonempty bounded open subset of R³ with path
connected material, connected compact C∞ embedded one-sided complete
boundary, and connected complete exterior. Its total sound-soft field
U=p+s solves (Delta+k²)U=0 on that exterior, vanishes on the entire wall,
and has an outgoing scattered part. FF4 means

    s(R omega)=exp(ikR) F(omega)/(4 pi R)+O(R^-2).

All spatial integrals use Euclidean volume or induced surface area;
angular integrals use area on S² of total mass 4 pi. All weak form pairings
below are complex bilinear. Every energy test explicitly conjugates its
second argument. Matrix * is the Hermitian adjoint, t is the bilinear
transpose, and Re is entrywise real part. H¹ has squared norm integral
(|u|²+|grad u|²); H¹_0 is the closure of compactly supported smooth
functions. Form duals and matrix norms are induced norms. C^m on a fixed
compact smooth observation region includes all derivatives through m in
a fixed finite atlas. For a Banach space X,

    ||f||_{C¹(I;X)}=sup_{q in I}(||f(q)||_X+||f'(q)||_X), I=[-1,1].

Here and throughout, the prime follows the actual diagonal root and all
moving moment functionals. No uniformity in the fixed observation region
or in m is claimed.

## The actual family

Construct geometry in dimensionless coordinates z=kx=(x1,y), rho=|y|.
Choose the unit axial vector e1, once after d is fixed, so that the
frequency-one total field of the filled ball B_(4pi), for exp(id·z),
has nonzero outward normal derivative at 4pi e1. Such an axis exists
by the argument in P.md section 14. This is a choice of the orientation
of the physical body, not of its incident wave. One precise selection
rule is to take the first qualifying vector in a fixed enumeration of
a countable dense subset of S². No later parameter changes this axis.
The filled housing is B_(4pi). The two closed reference chambers C_- and
C_+ are radius-pi balls centered at -2pi e1 and +2pi e1. Let D be the unit
disk in R², with full real L²-orthonormal Dirichlet eigensystem
(mu_n²,chi_n), repeated with multiplicity, chi_1>0, and mu=mu_1.
For 0<h<1 define

    lambda_h=sqrt(mu²/h²-1),
    B_h(q)=lambda_h+(3 log(1/h)+q)/(2pi),
    r_h(q)=mu/sqrt(1+B_h(q)²),       r0=r_h(0).              (1)

The square root is positive for real q. Its analytic continuation used
in the proof is the branch near B_h(0), on |q|<4 for small h.

Choose once a smooth theta with values in [0,1], equal to one on
[-3pi/2,3pi/2], zero outside [-5pi/2,5pi/2]. Put a0(x1)=h+(r0-h)theta(x1),
and define

    f0=((4pi)²-|z|²)/(8pi),
    f_±=(|z∓2pi e1|²-pi²)/(2pi),
    ft=(rho²-a0(x1)²)/(2a0(x1)).

Fix a nonnegative even C∞ mollifier on R⁴, supported in its unit ball,
with integral one. Let m_delta be its convolution at scale delta=h⁴
with the minimum of the four coordinates. The base material is

    D_h^base={z:m_delta(f0,f_-,f_+,ft)>0}.                  (2)

Set M=6 and C=M+2. Choose fixed smooth real functions chi and beta with
0<=chi,beta<=1, chi(s)=0 for s<=M, chi(s)=1 for s>=M+1,
beta(s)=1 for s<=4 and beta(s)=0 for s>=9. Set

    xi_h(x1)=chi((x1+pi)/r0) chi((pi-x1)/r0),
    Y_h(x1,y)=(0,xi_h(x1) beta(|y|²/r0²)y),
    c_h(q)=r_h(q)/r0-1,
    Phi_h(q)=Id+c_h(q)Y_h.                                (3)

For real q this deformation is supported strictly between the chambers,
at distance at least M r0 from their poles. It is the identity on every
rounded mouth neighborhood, both chambers, both outer passages, and
the exterior of the housing. Its inner core between x1=-pi+C r0 and
x1=pi-C r0 is an exact cylinder of radius r_h(q). The two transition
regions have length O(r0) and stay away from the rounded lips.

Choose fixed smooth real vector fields X_-,X_+ with disjoint supports
near equatorial patches of the two chamber walls, separated from all
poles and from the support of Y_h. Their chamber-outward normal
components are nonnegative and not identically zero. For small real
t=(t_-,t_+) put T_t=Id+t_-X_-+t_+X_+. The final physical material is

    D_h(q,t)=k^-1 T_t(Phi_h(q)(D_h^base)).                 (4)

Thus (4) is a new family: its lips are fixed in q. It is not the old
q-dependent mollified-min family. They coincide at q=0 before tuning.
No assertion about the latter's parameter analyticity is made.

## Actual moments, sources, and constants

Let C_i(t)=T_t(C_i). On the physical chamber k^-1 C_i(t) take the
positive L²-normalized ground state psi_i(t), extended by zero. The
reference pair at t=0 has complete eigenspace at k² of dimension two;
the two states at nonzero t need not have eigenvalue k².

Truncate the full actual fluid at B_(8pi/k), with exact outgoing sphere
DtN Lambda_out. Let V be the subspace of H¹(B_(8pi/k)) vanishing a.e.
on the material, ell_i(u)=integral psi_i(t)u, and W=V intersect ker ell.
Define

    a(u,v)=integral(grad u·grad v-k²uv)
                         -<Lambda_out gamma u,gamma v>,
    L_d(v)=<(partial_r-Lambda_out)p,gamma v>.

The full moment lifts z_i, background v_d, matrix Z and load b are

    ell_j(z_i)=delta_ij,    a(z_i,w)=0             (w in W),
    ell(v_d)=0,            a(v_d,w)=L_d(w)         (w in W),
    Z_ij=a(z_j,z_i),        b_i=L_d(z_i).                    (5)

No transverse, cavity-complement, or spherical mode is truncated.
Let F_i be the full FF4 far field of z_i and set

    s_i=||F_i||_L²(S²), S=diag(s_-,s_+),
    Fhat_i=F_i/s_i, Zhat=S^-1 Z S^-1, bhat=S^-1 b,
    eta=k/(16pi²).                                         (6)

These s_i are actual measured column norms, not controls.

On the dimensionless filled sphere |z|=4pi set y_±=±4pi e1.
Let P_i be the outgoing frequency-one Poisson field with boundary
distribution delta_(y_i), P_i^F its FF4 far field, N_i=||P_i^F||_2.
Let Lambda be that sphere's outgoing DtN, with normal into its exterior.
Its smooth off-diagonal kernel at (y_-,y_+) is written Lambda_-+.

The disk trace space X=H^(1/2)_(00)(D) is the completion of C_c∞(D)
with squared norm

    sum_n mu_n |integral_D f chi_n|²
           +integral_(R²)|zeta| |Fourier(E0 f)(zeta)|² dzeta.

E0 is zero extension and Fourier has factor (2pi)^-1 in dimension two.
D0 and H0 are the bilinear extensions of the first and second energy
forms, as maps X to its continuous bilinear dual X'. Let

    f_in=(D0+H0)^-1 1,       A=integral_D f_in chi_1,
    Q=1/(sqrt(2)pi²),       gamma0=2mu Q A²,
    tau_h=h³ exp(-pi lambda_h),
    K=k/(2mu A² N_-N_+),    E=-k Re Lambda_-+/(N_-N_+),
    f_i^0=P_i^F/N_i,        H_i^0(x)=k P_i(kx)/N_i,
    G^0_ij=integral_(S²) conjugate(f_i^0) f_j^0,
    M(q)=[[0,E-K exp(-q)],[E-K exp(-q),0]]-i eta G^0.        (7)

The constants A,N_i,K are positive; G^0 is real symmetric positive
definite. V_d^ball is the actual total field of the filled physical
housing B_(4pi/k), for the same coefficient-one p.

## Theorem candidate

For all sufficiently small h and q in I the following hold.

1. The materials (4) are legal CB materials, with boundary genus one.
The entire operator on W has a uniformly bounded inverse in H¹ and
its form dual. There is a unique small real root t_h(q)=O(h³), in a
fixed O(h³) ball, satisfying

    Re Z_--(q,t_h(q))=Re Z_++(q,t_h(q))=0.                 (8)

The root is real analytic and ||t_h||_{C¹(I)}=O(h³). All subsequent
objects are evaluated at exactly this root.

2. The actual columns have s_i>0, Z is invertible, and exactly

    Z=Re Z-i eta F*F,       b_i=F_i(-d),
    U_[D_h][p]=v_d+z Z^-1 b,                              (9)
    (Delta+k²)z_j=R_j-sum_i psi_i Z_ij,
    (Delta+k²)v_d=R_bg+sum_i psi_i b_i.                   (10)

The last equations are for material-zero extensions. R_j and R_bg
are their complete material-outward conormal distributions on the
entire actual wall. There is no artificial sphere source. All cross
entries of F*F and both volume sources are retained.

3. For every fixed integer m>=0 and every fixed compact smooth exterior
observation region O with closure contained in {|kx|>4pi},

    ||s_i/(sqrt(k) gamma0 N_i tau_h)-1||_{C¹(I)} ->0,
    ||Fhat_i-f_i^0||_{C¹(I;C^m(S²))} ->0,
    ||z_i/s_i-H_i^0||_{C¹(I;C^m(O))} ->0,
    ||bhat-(f_i^0(-d))_i||_{C¹(I;C²)} ->0,
    ||v_d-V_d^ball||_{C¹(I;C^m(O))} ->0,
    ||Zhat-M||_{C¹(I;C^(2x2))} ->0.                       (11)

Here C² denotes the two-dimensional complex coefficient space, not a
twice differentiable norm. In particular, with the actual normalization,

    ||Psi_h-(E-K exp(-q))||_{C¹(I)} ->0,
    Psi_h(q)=Re Z_-+/(s_-s_+).                            (12)

4. Delete only the off-diagonal full transverse DtN blocks of the
protected inner core, keeping its diagonal blocks and all other
forms, and call the resulting two-moment matrix Z^0. It is an auxiliary
condensed form, not another physical obstacle. At the same root,

    ||(Re Z_-+-Re Z^0_-+)/(s_-s_+)+K exp(-q)||_{C¹(I)} ->0,
    ||Re Z^0_-+/(s_-s_+)-E||_{C¹(I)} ->0.                  (13)

Thus the exterior real interaction is included at its own order.

5. The full normalized matrix inverses stay bounded. On the same O,

    U_[D_h][p] -> V_d^ball+H^0 M(q)^-1 (f_i^0(-d))_i
                                           in C¹(I;C^m(O)). (14)

For small h, Psi_h'>=K/(2e) throughout I. Hence q is one genuine real
control of the actual normalized off-diagonal entry, after the two
real diagonal controls have been used for (8). For every q0 in
[-1/2,1/2], the inverse on the image of [q0-1/4,q0+1/4] has derivative
at most 2e/K and its image contains

    [Psi_h(q0)-K/(8e), Psi_h(q0)+K/(8e)].                 (15)

The normalizations in (11)--(13), not chosen weights, give this radius.

The axial choice also ensures that (f_i^0(-d))_i is nonzero. On every
fixed O with nonempty interior the derivative of the limiting field
in (14) is nonzero for every q in I, with a positive uniform lower
bound in C^m(O). The actual original-plane response derivative has
the same positive lower bound up to a factor of two for small h.
Thus the real control is detectable in the actual original response,
as well as in its two-moment matrix.

## Exact scope

The physical conclusions concern (4), not an unexplained complex
continuation of (2) with r0 replaced by r_h(q). The proof also reconstructs
the old real C⁰ formula, but gives no relative C¹ theorem for that old
moving-rounding family.

This candidate supplies one real edge control with its linked load,
columns and background. Its limiting column span is fixed and
two-dimensional. It supplies no arbitrary symmetric-matrix synthesis,
no freely specified original-plane load or whole exterior target, no
additional chambers or modes, and no second complete real zero wall.
An independent whole-wall construction with both real equations, legal
geometry, and exact same-plane full FF4 matching is still required for
the original counterexample. No original pair or general uniqueness
claim follows here. All conclusions remain AUTHOR_UNVERIFIED.
