# Scalar homogeneous first variations and the unchanged high-degree QTAIL

AUTHOR EXPLORATION WITH COMPLETE LOCAL ALGEBRA. This is not a fresh verifier
verdict. The possible extension to every first variation still needs the
all-m paired inversion stated at the end. Neither this statement nor that
extension would prove the original fixed-plane uniqueness conjecture.

Use the existing dimensionless normalization, a<b the first two positive
zeros of j1, A_r=j1'(r), rho=sqrt(1-t^2), chi=rho exp(i phi), and
h_l=j_l+i y_l. The seed is U_seed=j1(r)chi. Both wall values of j1 are
zero and y1(r)=-1/(r^2 A_r), with A_r nonzero. Every radial derivative below
is taken before evaluating at either wall. R_l=rho P_l'(t).

The already specified first total derivative is W=F-U_seed, where
F=u(r,t)+v(r,t)exp(2i phi), and v=conjugate(u) at both walls. This is the
forced M02 solution, not a freely adjustable source. Its selected incidence
path is I_epsilon=(1-epsilon)U_seed+epsilon exp(irt).

## 1. Complete scalar homogeneous kernel

Let an outgoing homogeneous addition have only azimuthal order one:

    G(r,t,phi)=sum_(l>=1) c_l h_l(r) R_l(t) exp(i phi),

with smooth traces at a and b and hence rapid spherical coefficients at
each fixed azimuthal order. Suppose G/chi is real at both walls away from
the poles. Equivalently, the imaginary part of its scalar coefficient
sum c_l h_l(r)R_l(t) is zero. Orthogonality/completeness of the associated
Legendre basis implies Im(c_l h_l(r))=0 for every l at both radii.

Write c_l=p_l+i q_l with p_l,q_l real. These two equations are

    p_l y_l(a)+q_l j_l(a)=0,
    p_l y_l(b)+q_l j_l(b)=0.

For l>=2, the nonzero determinant
D_l=y_l(a)j_l(b)-y_l(b)j_l(a) forces p_l=q_l=0. Its full proof is the
existing ground-state identity for z=rj1 on (a,b): the Dirichlet quadratic
form at angular potential 2/r^2 is nonnegative, and adding
(l(l+1)-2)/r^2 makes it strictly positive. D_l=0 would contradict that
positivity via the radial ODE and Wronskian. No numerical determinant
scan is being substituted for this all-degree argument.

For l=1 both j1 values vanish and y1(a),y1(b) are nonzero. Thus p1=0 and
q1 is an arbitrary real number eta. Since P1'=1, the entire scalar
homogeneous kernel is exactly

    G_eta=i eta h1(r) chi,   eta in R.                 (K)

Conversely this field is outgoing, smooth on every compact annulus, and
G_eta/chi=-eta y1 is real at the two walls. Its contribution to the real
first height is eta y1/A_r, a constant on each sphere, so the polar
condition is satisfied. This scalar classification does not assume that
other azimuthal pairs have already been excluded.

## 2. Exact second-source change

Set F_eta=F+G_eta and C(r)=i eta h1(r). Then
F_eta=u+C rho exp(i phi)+v exp(2i phi). The first boundary identity still
has a real height H_eta=-F_eta/(A_r chi).

For the derivative convention
U_epsilon=U_seed+epsilon W_eta+epsilon^2 V/2+o(epsilon^2),
the second real-wall identity, divided by chi and projected to imaginary
part, is

    Im(V/chi)=(2/A_r) Im(F_eta (F_eta)_r/chi^2).         (S)

This follows from
V+2H_eta(W_eta)_r+H_eta^2(U_seed)_(rr)+K(U_seed)_r=0,
using (U_seed)_r=A_r chi, (U_seed)_(rr)=-2A_r chi/r and
W_eta=F_eta-U_seed. The terms containing only real heights are real
after division by chi. No endpoint identity has been differentiated as
though its wall-dependent coefficients were fixed.

In the azimuthal average of F_eta (F_eta)_r/chi^2, the old terms are
(u v_r+v u_r)/rho^2. Every cross term with exactly one C factor has
azimuthal exponent +1 or -1, so its average is zero. The term with two
C factors is exactly C C'. If S_eta exp(i phi) is the scalar azimuthal
component of V, (S) gives

    Im(S_eta)=g_r+(2 rho/A_r) Im(C C'),
    g_r=2 Im(u v_r+v u_r)/(A_r rho).

At either root, h1=i y1 and h1'=A_r+i y1'. Therefore

    C C'=-eta^2 h1 h1'
         =eta^2 y1 y1'-i eta^2 A_r y1,
    g_(eta,r)=g_r-2 eta^2 y1(r) rho.                  (G)

This is an exact whole-source identity at both radii, not a high-degree
asymptotic. Since rho=R1, every coefficient of degree l>=2 is unchanged.
Thus dgamma_l, the real r_l and s_l in the outgoing scalar equations,
and the literal weighted condition

    for every N>=0, sum_(l>=2)(1+l)^N |s_l h_l(a)|<infinity

are unchanged for every real eta. A failure of QTAIL for the selected
M02 first derivative also holds for every addition (K).

The l=1 compatibility is retained, since
r^2 A_r (-2 eta^2 y1(r))=2 eta^2 at both endpoints. The low real
outgoing scalar coefficient r1=-a^2 A_a g_(a,1) changes by -2 eta^2;
it is finite and does not enter QTAIL. There is no hidden removal of a
low-mode obstruction.

## 3. Exact pending all-first-variation implication

Suppose, as an additional theorem to be proved, that every homogeneous
paired operator (Cm) of the current generic M02 proof is injective on
rapid traces for every integer m>=0, not only the four already checked
m=0,1,2,3. Then the complete homogeneous first-variation kernel is (K).

Indeed a smooth real height difference K1 on each sphere gives
G=-A_r chi K1 there. Its Fourier modes relative to azimuthal order one
obey G_(m+2)=conjugate(G_(-m)) for every m>=0. Outgoing Helmholtz
separation supplies the paired R_l^(m+2) and R_l^(m) expansions with
rapid inner traces, so homogeneous (Cm) injectivity kills each such
pair. The remaining order-one sector is (K) by Section 1. Completeness
of the Fourier series leaves no other modes; no uniform-in-m estimate
is needed to kill them one at a time. This argument uses smooth real
heights and smooth outgoing traces; any eventual branch statement must
specify differentiability sufficient to obtain those first and second
shape derivatives and retain the Sommerfeld condition under them.

Under that all-m theorem and the complete actual-source QTAIL failure,
no twice-differentiable branch with the selected affine incidence, both
initial j1 spheres, and these differentiability/radiation properties
can have two smooth real zero walls. This would cover every first
derivative through that seed. It would still leave other incidence paths,
other seeds, nonsmooth parameter dependence and the original fixed-plane
global inverse problem undecided.

The proposed all-m proof has a finite computational boundary: m>=128
starts at n=m+2>=130 and is controlled by the existing uniform tiny-tail
Neumann estimate. The remaining m=4,...,127 need exact finite interval
LU checks for heads m+2,...,129 and the same analytic joining argument.
This is an executable conjectural next step, not an accepted theorem.
