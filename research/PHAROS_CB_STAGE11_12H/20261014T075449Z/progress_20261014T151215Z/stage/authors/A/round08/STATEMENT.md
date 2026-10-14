# Original relative-field modulus and the complete polarized source

PHAROS, stage 20261014T075449Z, author A, round08. AUTHOR_UNVERIFIED.
One integrated source-comparison manuscript; zero fact_submit and zero
helpers. This is a necessary-identity/method-evaluation result, not a
pair exclusion. The proof is PROOF.md together with SOURCE_COMPARISON.md.

Fix k>0 and d in S^2, and p(x)=exp(ik d.x), with coefficient one. Let
D_1,D_2 be the original nonempty bounded CB obstacles: their materials
are path connected, complete compact embedded one-sided smooth walls
Gamma_i are connected, and own exteriors G_i are connected. Their actual
sound-soft fields U_i=p+s_i solve (Delta+k^2)U_i=0 in G_i, have zero
trace on all Gamma_i, and outgoing s_i have equal complete complex FF4
far fields. Set nu_i to point from D_i into G_i and q_i=partial_nu_i U_i.
No field is continued as a PDE solution into material. Put

    W=U_1^0-U_2^0, S=q_1 dS_Gamma1-q_2 dS_Gamma2, L=Delta+k^2,
    rho=|W|, J=Im(bar W grad W), Sigma=Gamma_1 union Gamma_2.

The superscript 0 means mathematical zero extension. By accepted
edce6d1507222d53(1) and 4cd51a75ed22d09d(6), LW=S and W is compactly
supported; its own-wall smoothness also makes W globally Lipschitz.
For Phi_k=exp(ik|x|)/(4pi|x|) put Q_i=Phi_k*(q_i dS_Gamma_i). Then

    U_i^0=p-Q_i, W=Q_2-Q_1=-Phi_k*S.

All products with wall measures use continuous traces. Area on a common
wall is counted once with its combined source density.

1. Full modulus measure. There is a finite positive measure Lambda such that

    L rho=B+Lambda,
    B=1_{rho>0} Re[(bar W/rho)S],
    Lambda(R^3)=k^2 integral rho - integral B.                 (1)

It is the full weak limit, including wall mass, of

    [|J|^2+epsilon^2|grad W|^2]/(|W|^2+epsilon^2)^(3/2) dx.

On the open nonzero set outside Sigma its density is |J|^2/rho^3.
For a complete explicit description on zeros use the real phase family

    u_phi=Re(e^(-i phi)W), T_phi=(u_phi)_+,
    s_phi=Re(e^(-i phi)S), N_phi={x not in Sigma:u_phi=0,grad u_phi!=0}.

There is a finite positive measure mu_phi with

    L T_phi=1_{u_phi>0}s_phi+mu_phi,                         (2)
    Lambda=pi average_phi mu_phi, average=(2pi)^(-1) integral_0^(2pi).

The entire interior part of mu_phi is |grad u_phi| H^2|N_phi.
At a single oriented wall, let c_+,c_- be the one-sided derivatives
of u_phi in the SAME positive normal coordinate. Its wall part is

    1_{Tr u_phi=0}[(c_+)_+ +(-c_-)_+] dS.                  (3)

At a common tangent wall use the corresponding combined one-sided slopes
and count the sheet once. These statements hold surface-almost everywhere,
including zero trace sets with no open interior. No finite-perimeter
hypothesis is used. Critical interior zero strata have zero mu_phi mass.
There is no additional mass on any H^2-null set, in particular on the
transverse wall intersection curves. Tangential contact sets of positive
area are retained by the common-sheet formula, not declared null.

At a zero COMPLEX trace with one-sided complex slopes a_+,a_-, the
Lambda density is |a_+|+|a_-|. In particular, on Gamma_1 intersect G_2,
write v=Tr U_2 and t=partial_nu1 U_2. The full modulus wall density is

    v!=0: -Re(bar v q_1)/|v|,
    v=0:  |q_1-t|+|t|.                                   (4)

On Gamma_1 intersect D_2 it is |q_1|. On Gamma_2 intersect G_1, with
v=Tr U_1 and t=partial_nu2 U_1, the corresponding densities are
-Re(bar v q_2)/|v| and |t-q_2|+|t|; inside D_1 it is |q_2|.
At a common wall with nu_1=nu_2 the zero-trace density is |q_1-q_2|;
with nu_1=-nu_2 it is |q_1|+|q_2|. Formula (4) is not assigned zero
when v=0. Thus L rho itself is not claimed positive in the nonnested case.

2. Exact first and second phase harmonics. Write omega=W/rho on {rho>0}
and zero otherwise, and define H_2(W)=W^2/rho with value zero at W=0.
Then

    4 average e^(i phi)T_phi=W,
    4 average e^(i phi)mu_phi=1_{W=0}S,
    4 average e^(i phi)1_{u_phi>0}s_phi=1_{W!=0}S,           (5)
    3pi average e^(2i phi)T_phi=H_2(W).

Define a=1_{rho>0,x notin Sigma}|J|^2/rho^3. The complete second
harmonic source has the form

    L H_2(W)=B_2+K_2-3 omega^2 a dx,                      (6)
    B_2=1_{rho>0} omega^2[Re(bar omega S)+2i Im(bar omega S)].

Here K_2 is supported on {W=0}. Its interior part is the EXPLICIT measure

    3pi average e^(2i phi)|grad u_phi| H^2|(N_phi intersect {W=0}),

and its wall density at zero trace is

    a_+^2/|a_+|+a_-^2/|a_-|,                             (7)

with zero assigned only to a zero numerator and slope. On a regular
interior complex nodal sheet it is 2a_R^2/|a_R|, where a_R is its
normal derivative. Critical and H^2-null sets have no extra measure.
These formulas specify the whole zero-set contribution without assuming
all complex zeros form regular sheets. The scalar amplitude is the
zeroth harmonic; (6) is its first nontrivial phase-dependent successor
after the linear harmonic (5).

3. Original plane, all fluid pieces and the signed comparison. For any
smooth h near the compact support,

    integral h(B+Lambda)=integral rho Lh,
    integral h(B_2+K_2-3 omega^2 a dx)=integral H_2(W)Lh.   (8)

Taking h=bar p is legitimate and gives zero on the right. Taking
h=chi bar p gives the FULL defect
integral rho bar p(Delta chi-2ik d.grad chi), or the same expression
with rho replaced by H_2(W). Nonlinear weights are not entire tests.

For Z=W/p, j_0=Im(bar Z grad Z), D=d.grad, f_phi=Re(e^(-i phi)Z),
g_phi=Im(e^(-i phi)Z) and eta_phi its positive-part defect, the full
demodulated formulas are

    Delta(f_phi)_+=1_{f_phi>0}Re(e^(-i phi)S/p)
                       +2k 1_{f_phi>0}Dg_phi dx+eta_phi,
    Delta rho=B+2k (d.j_0)/rho dx+pi average eta_phi,       (9)
    |J|^2/rho^3=|j_0|^2/rho^3+2k(d.j_0)/rho+k^2 rho.

Quotients on zeros are zero. The volume load in (9) is retained; it
is not positive. On the unbounded common fluid W=0; on each hidden
common fluid W=U_1-U_2; on D_2 intersect G_1 it is U_1, and on
D_1 intersect G_2 it is -U_2. All integrals use these actual values.

Let C_k(z)=cos(k|z|)/(4pi|z|). At every x with rho(x)>0 the exact
compensating signed source is

    integral C_k(x-y)dLambda(y)
     + sum_i epsilon_i integral_Gamma_i C_k(x-y)
       Re[(1_{rho(y)>0}bar omega(y)-bar omega(x))q_i(y)]dS_y=0,
                      epsilon_1=1, epsilon_2=-1.          (10)

The potentials are absolutely defined and continuous. All q_i are the
original densities, including their unit-plane response. Equation (10)
extends the earlier nested cosine calculation with its signed nonzero
wall traces, combined common-wall slopes and hidden fields intact. No
novelty for the earlier nested calculation is claimed.

4. The actual orthogonal P-zero loop. In addition assume EXACTLY the
exposed orthogonal nowhere-zero-twist, D0 and P-identically-zero setting
of accepted 19b5305b7bbd1e8b. Its full definitions are carried without
change in ACCEPTED_SOURCE_INTERFACE.md. Thus s is periodic arclength,
e_1=nu_2,e_2=nu_1, T'=x e_1+y e_2, e_1'=-xT+tau e_2,
e_2'=-yT-tau e_1, walls are (t,f_1(s,t)),(-f_2(s,t),t), and
h_j=sqrt(|tau(0)|/|tau|)exp(-(j+1)integral_0^s delta/tau).
Rotate by the one actual constant phase so the two real origins are
n<m, both positive even, with amplitudes alpha h_n,beta h_m,
alpha>0, beta real nonzero. The rest of both actual phases is retained.
In (5)--(7) use this constant-rotated W and S for the following formulas.

The entire sufficiently small signed collars have Tr W=0 and

    mu_phi|Gamma1=(Re(e^(-i phi)q_1))_+ dS,
    mu_phi|Gamma2=(-Re(e^(-i phi)q_2))_+ dS.               (11)

The average records |q_i|. Relative to the FULL real source a_i=Re q_i,
the first contribution of b_i=Im q_i to that amplitude is

    |q_i|-|a_i|=[beta^2 m^2/(2alpha n)](h_m^2/h_n)
                         |t|^(2m-n-1)(1+O(t)),           (12)

on each wall. It loses the sign of beta. In contrast the second harmonic
has actual imaginary wall source

    Im(q_1^2/|q_1|)=2beta m h_m |t|^(m-1)+O(|t|^m),
    Im(q_2^2/|q_2|)=2sigma_n sigma_m beta m h_m
                                      |t|^(m-1)+O(|t|^m), (13)

where sigma_j=(-1)^(j/2). SOURCE_COMPARISON.md evaluates the complete
leading bulk compensation: after transverse rescaling its internal nodal
rays carry explicit delta AND delta-prime terms. This is a distributional
limit of the complete source, not a claim that the unscaled source has
an edge delta-prime. The formula retains the original real phase nodal
layers; treating (13) alone as a positive wall constraint is invalid.

Finally the polarized first harmonics in (11), with the required
lambda=-sigma_n sigma_m SUM when lambda=-1, recover the full original
two-wall skew. For a fixed even smooth cutoff chi, M_j=integral_R chi(t)t^jdt,
put c=(h_n h_m|tau|)^(-1/2), A=c I_R, Btest=c J_nm, with the ENTIRE
accepted primitives I_R,J_nm of 19b5305b7bbd1e8b. The real outgoing-kernel
skew of the weighted real source a_1dS_1-a_2dS_2 and the weighted
imaginary source b_1dS_1-lambda b_2dS_2 has the evaluated first logarithm

    -[2alpha beta nm M_n M_m sigma_n sign(tau)/pi]
      p_nm epsilon^(n+m+2)log(1/epsilon)+O(epsilon^(n+m+2)). (14)

Both cross-wall blocks, the same-wall cancellation and every higher
actual conormal section are included in the error estimate. Thus this
phase-family implementation does not delete p_nm. The original complete
relation remains R_nm+p_nm=0, together with D9 C0-8C9=0, exactly as
accepted in 19b5305b7bbd1e8b. Neither the all-zero coefficients nor the
discrete nonzero two-root alternative is excluded. Positivity of mu_phi
does not give a sign for (6), (10), or the skew (14).

The result is scoped understanding of this complete original-source
implementation. It is not a refutation of a general source inequality,
and general N/X/CB/SC uniqueness remains OPEN.
