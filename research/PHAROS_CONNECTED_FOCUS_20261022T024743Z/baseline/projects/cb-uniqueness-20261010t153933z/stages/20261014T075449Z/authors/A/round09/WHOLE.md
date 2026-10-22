# A09 exact whole submission body

# A09 complete original-relative-field source theorem

This submission reviews one complete scoped necessary-identity/source-method theorem. General N/X/CB/SC remains open. The accepted interface reproduced first fixes every finite-loop definition used by part 4 of the theorem below. It is quoted from fact 19b5305b7bbd1e8b, whose current native status is accepted; its historical candidate/status sentences are preserved as archival text. Its local symbols are confined to that interface: in particular its geometric Lambda and B differ from the modulus measure Lambda and signed wall measure B in the theorem. No conclusion of that accepted fact is submitted here as new. The main theorem follows the interface, with all its numbered clauses unchanged.

# Exact accepted interface carried for A08

The following is the complete native fact_get statement for fact
19b5305b7bbd1e8b, read in this round. Historical AUTHOR_UNVERIFIED labels
inside its accepted payload are preserved, not reinterpreted as its current
native status. A08 uses this accepted fact and does not resubmit or regenerate
its coefficients. Its exact full source consumer was also read separately.

# Complete third-period remainder and original two-origin source restriction

Stage 20261014T075449Z, author A, controlled round06. PHAROS.
AUTHOR_UNVERIFIED: a complete candidate derivation, not an accepted fact.
No fact_submit, helper or independent review is made in this round.
Accepted inputs: 49bf9327e2f93d1d, ca96da6a801f83a9,
aa913544e84338bb, e134fee5ad2d6fa8, 2c98210dc59fde04.
The sealed A07 is a candidate being reconstructed, not a predecessor fact.

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_1,D_2 in R^3. Their materials are path connected; their complete
boundaries Gamma_i are connected, compact, embedded, one-sided and
C-infinity; their own exteriors G_i=R^3 minus closure(D_i) are connected.
The prescribed incident wave is p(x)=exp(ik d dot x), with coefficient
one. The actual fields U_i=p+s_i solve (Delta+k^2)U_i=0 in their own
G_i, vanish on their entire Gamma_i, and have outgoing s_i. The full
complex far-field convention is

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose the
original walls have a smooth embedded closed curve gamma in
Gamma_1 intersect Gamma_2 intersect boundary(E), with orthogonal
material-to-own-fluid unit normals nu_1,nu_2 there. Use arclength s
modulo L>0, orientation T=gamma'=nu_1 cross nu_2, and e_1=nu_2,e_2=nu_1.
Define real smooth periodic x,y,tau by

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

Assume tau is nowhere zero. The actual wall graphs in
gamma(s)+X e_1(s)+Y e_2(s) are (t,f_1(s,t)) and (-f_2(s,t),t),
where f_i(s,t)=O(t^2). Write f_(i,r)=[t^r]f_i, including Taylor
factorials, and put

    a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3),
    c=f_(1,4), g=f_(2,4), d1=f_(1,5), d2=f_(2,5),
    delta=b+f, u=delta/tau, v=(f-b)/2, l=-tau'/(2tau),
    psi(s)=integral_0^s u, psi(L)=0, w=exp(2psi),
    rho_j=w^j/tau, A_j H=tau H'+2j tau u H,
    h_n=sqrt(|tau(0)|/|tau|)exp(-(n+1)psi).

Every derivative means d/ds. h_n at a negative parameter is an
algebraic test normalization, never a physical origin.

Here are the full geometric source definitions:

    Kc=x^2+y^2, V0=k^2+Kc/4, Vstar=V0-tau^2+l'+l^2,
    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    Jop z=z''+4lz'+(Kc-9tau^2+4l'+4l^2)z,
    Gminus=xy(l'+l^2-tau^2)+(x xi2+y xi1)l
          +tau(x xi1-y xi2)+Kc xy/4+(x eta2+y eta1)/4+5xi1xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
                         +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
      +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
      -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
      +u^2(-2ae-ax+ey+v+xy/2)
      +u[-2(ae)'-a'x+e'y+v']+v tau^2,
    Q=d1-d2+B,
    V=[(ae)'+(a'x-e'y)/2-v'/2+u(2ae+ax-ey-v-xy/2)]/tau
                              +3(ay+ex)/2+(x^2-y^2)/2,
    Lambda=(a^2-e^2)/2, H4=a^4-6a^2e^2+e^4.

Assume D0: integral rho_1 Q=integral rho_1 R=0.
Define the based INTERVAL operator for any smooth load

    T_j H=w^-j integral_0^s rho_j H,
    I=T_1 Q, J=T_1 R.

It is periodic only when its complete load has zero rho_j-period.
It obeys T_j A_j H=H-w^-j H(0) on periodic H. In particular I,J
are periodic on D0. This convention retains every basepoint term.

Define the complete rational parameter prescription as follows. A
relative-degree-r array V_r has cosine/sine pairs at tags q representing
frequency n+q. V_0 has pair (0,1) at q=0; for r=1 only q=1 occurs;
for r>=2 the tags are 2-r,4-r,...,r. Put

    T_q(C,S)=(C'+[l-(n+1)u]C-tau(n+q)S,
              S'+[l-(n+1)u]S+tau(n+q)C).

The multiplication map M(B0,C0) sends a pair (P,Q0) at q to
((B0P-C0Q0)/2,(C0P+B0Q0)/2) at q+1 and
((B0P+C0Q0)/2,(-C0P+B0Q0)/2) at q-1. Write M_r=M(x,y),
M_b=M(xi1,xi2), M_e=M(eta1,eta2), and, in the printed order,

    Qhat_j=(j+1)M_r^j T^2+j(j+1)M_r^(j-1)M_b T
           +(j+1)Kc M_r^j/4+j(j+1)M_r^(j-1)M_e/4
           +5j(j-1)(j+1)M_r^(j-2)M_b^2/24+k^2 1_(j=0).

Terms with zero prefactor are omitted before a negative power is read.
All derivatives act on complete coefficients to their right.
For r<k and 1<=h<=k-r define finite polynomials

    d_(r,q,h)=sum_(z=0)^h (-1)^(h-z)
                  binom(n+(r+q)/2,z)binom((r-q)/2,h-z),
    a_(i,m,h)=sum_(j1+...+jh=m; all jv>=1) product_v f_(i,jv+1),
    U_(1,k)=sum_(r<k,q,h) a_(1,k-r,h)d_(r,q,h)
                       [cos(hpi/2)c_(r,q)+sin(hpi/2)s_(r,q)],
    U_(2,k)=sum_(r<k,q,h) a_(2,k-r,h)d_(r,q,h)
                 [cos((q+h)pi/2)c_(r,q)+sin((q+h)pi/2)s_(r,q)].

Binomials have their finite falling-factorial meaning. Form
G_r=-sum_(j=0)^(r-2)Qhat_j V_(r-2-j). At q<r the particular pair is
G_(r,q)/[(r-q)(2n+r+q)]. The top cosine is minus U_(1,r) minus
the sum of particular cosines. At odd r the top sine is
-sin(rpi/2)[U_(2,r)+sum_(q<r)sin(qpi/2)p_(r,q)^s].
The even top sines are prescribed below. Every rebuild retains both
entire wall sums, every Qhat_0,...,Qhat_6, and the full old functions.

Set

    Z1=-n^2(n+3)Lambda/(n+2)-n(n+3)I/(n+2)
                         -2nJ/[(n+1)(n+2)]-nV/(n+2).

Build through degree five with s_(2,2)=Z1,s_(4,4)=0 and define

    E2=U_(1,6)+U_(2,6)+G_(6,-4)^c/[10(n+1)]
                      +G_(6,0)^c/[6(n+3)]+G_(6,4)^c/[2(n+5)].

Assume the entire second polynomial P of fact 49bf9327e2f93d1d is
identically zero, equivalently all full second periods vanish. Put

    C4(n)=n^4 H4(0)/24+n^3[I(0)Lambda(0)+H4(0)/4-a(0)e(0)v(0)],
    Z2=C4(n)w^-2-(n+5)/(n+4)T_2 E2.

Rebuild through degree seven with s_(2,2)=Z1,s_(4,4)=Z2,s_(6,6)=0.
Define

    E3=U_(1,8)-U_(2,8)+G_(8,-6)^c/[14(n+1)]
          +G_(8,-2)^c/[10(n+3)]+G_(8,2)^c/[6(n+5)]
                                      +G_(8,6)^c/[2(n+7)],
    G(n)=integral_0^L rho_3 E3(n;s)/n ds,
    e_j=[n^j]_(infinity)E3,
    C0=integral rho_3(e1-16e3),
    C9=6 Res_(n=-1)G, C1=2 Res_(n=-3)G,
    Delta(n)=G(n)-C0-C9/[(n+1)(n+7)]-C1/[(n+3)(n+5)].

Coincident signed modes at actual even n are combined as polynomials;
zero sine modes vanish. Negative poles are only algebraic parameter
residues. These prescriptions use all wall coefficients through nine.

For the source conclusion define, using these SAME finite arrays,

    S5=d1+d2, D5=d1-d2, I_R=wJ,
    (Pc,Ps)=-(1/4)[Qhat_0 V_2+Qhat_1 V_1+Qhat_2 Vlead]_(tag2,n=-3),
    R2=Res_(n=-3)E2, K=-2T_2 R2, R3=Res_(n=-3)E3,
    H3=R3+Ps S5-K D5, Ps0=Ps+(3/4)Vstar J,
    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4.

The Vlead,V_1,V_2 in the Ps formula are the regular lower first-state
arrays at n=-3. Thus Vlead has (0,1) at tag0, V_1 has (3a,3e) at tag1,
and V_2 has (3tau u/2,[Vstar-8tau^2+4lu+4u^2+2u']/8) at tag0 and
(3(2ae-v),3(J-V)) at tag2.

Let Rminus=Res_(n=-1)E2, let H0 be its full coefficient independent
of J,J',J'',J''' BEFORE substituting their source equations, and put

    H00=H0-Vstar S5/4, L5=H00-HcR-2IR,
    Q5=Vstar S5+4L5,
    g1=[n]_(infinity)E2, S7=f_(1,7)+f_(2,7),
    D7=f_(1,7)-f_(2,7), B6=g1-S7, Q7=S7+B6,
    J5(s)=integral_0^s rho_2 Q5, T7(s)=integral_0^s rho_2 Q7,
    C9low=C9+(3/2)integral rho_3 Vstar D7+12integral rho_3 J S7,
    C0low=C0-integral rho_3[6(e f_(1,8)+a f_(2,8))
                                           +f_(1,9)-f_(2,9)].

The lower accepted P-zero identities make J5,T7 periodic and zero
at 0,L. The labels "low" are these complete specified coefficient
extractions; no residual is omitted. For any positive even n<m let
z_j=(j+4)^2, D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1), and define

    J_nm=(D9/2)J5+12D1 T7, p_nm=integral rho_1 R J_nm,
    R_nm=(2D9/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
           +2D9 integral rho_2 I_R L5
           +D1[C9low-(3/2)integral rho_3 Vstar D7
                                      +12integral rho_3 J B6].

All these functions and scalars are fixed by the original complete
recurrence. They are not independent physical source choices.

**Candidate theorem.** The complete parameter remainder is identically
zero as a rational function: Delta(n)=0. In particular

    G(n)=C0+C9/[(n+1)(n+7)]+C1/[(n+3)(n+5)],
    C0=integral rho_3 e1.

This is independent of both earlier homogeneous constants, with all
their forced descendants included. It holds for arbitrary smooth
geometric data at the stated D0/P-zero scope, including actual origin
n=2. No convergence of a formal tower is used.

If the original full far fields are equal, the two actual real phases
give distinct positive even origins n<m. Put z_j=(j+4)^2,
D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1). Then

    D9 C1+D1 C9=0, D9 C0-8C9=0.

Either C0=C1=C9=0, so G is identically zero, or all three coefficients
are nonzero and

    C0=8C9/D9=-8C1/D1, C1 C9<0,
    -C1/C9=[(z_n-1)/(z_n-9)][(z_m-1)/(z_m-9)],
    1<-C1/C9<=49/33.

The endpoint 49/33 occurs exactly at n=2,m=4; the ratio belongs to
the displayed discrete set. No division by a possibly zero coefficient
is needed for the first two equations or the case split.

The complete original-source meaning is the pair of equations

    R_nm+p_nm=0,
    D9{C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                               +f_(1,9)-f_(2,9)]}-8C9=0,

where all quantities have the ENTIRE finite definitions above and are
expanded and derived in SOURCE_COMPARISON.md. In particular R_nm is
the retained A05(11.4) remainder; it is not set to zero separately.
The source comparison tests the actual lower identities and retains
the signed terms integral rho_1 R J5, integral rho_1 R T7, and the
seventh-wall difference weighted by Vstar. It establishes no
additional sign or pointwise rigidity on the all-zero branch.

The proof corrects the sealed raw n^3 wall/bulk tables by retaining
K0=[n^0]Z2: the wall column gains ae(u^2-tau^2)K0/2 and the bulk
column its negative. These terms cancel in the complete E3. All
requested combined generation and primitive residuals vanish exactly.

This candidate is a finite identity and necessary actual-source
restriction. It does not exclude P=0, construct a physical counterpair,
identify hidden-fluid fields, extend a physical PDE through material,
or prove general N/X/CB/SC uniqueness. Native acceptance remains absent.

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

# A09 complete proof and carried sources

The entire corrected A08 proof follows. Only G1 and G2 prose qualifications were made; no formula or numbered claim was changed. All file names mentioned inside the archived bodies identify sections reproduced literally in this proof, so no path-only proof obligation is deferred. The historical A08 zero-submission and reading labels refer to A08; they do not assert the current native verdict. No unverified checker, author, or main-agent finding is a proof premise. The accepted definition interface is repeated in full after both mathematical proof bodies. The historical scope/exposure records are then retained in full, followed by the current direct-dependency and primary-source audits. The source comparison, every nodal layer, both original source columns, and every signed compensation term belong to this one submitted object.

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
# Full polarized consumer at the original orthogonal loop

PHAROS. AUTHOR_UNVERIFIED, part of the single A08 proof. No submission.
All formulas below concern the original actual fields. They neither vary
a density nor construct a physical pair. Accepted 19b5305b7bbd1e8b is
the whole finite-period/source input, including Delta=0 and both actual
relations. Its exact statement is carried in ACCEPTED_SOURCE_INTERFACE.md.
The A05 author comparison and the old nested phase scrutiny were read as
overlap checks, not used as accepted results.

## 1. Both actual phase columns, with their whole forced tails

Use the exact setting of statement part 4. The actual common one-sided
jet and two distinct real origins follow from e134fee5ad2d6fa8 and the
entrance already retained in ca96da6a801f83a9. Rotate by its one constant
phase phi_0, and in this file write q_i for e^(-i phi_0)q_i and W for
e^(-i phi_0)W. This is a mathematical description of the same physical
field; the original p remains fixed, and its rotated occurrence is always
e^(-i phi_0)p. Write a_i=Re q_i,b_i=Im q_i.

Let a=f_(1,2), e=f_(2,2), sigma_j=(-1)^(j/2),
gamma_n=alpha>0,gamma_m=beta!=0. The accepted complete first odd section
and the actual conormal calculation in ca96da6a801f83a9 give

    q_1[j]=gamma_j j h_j t^(j-1)
                    {1+[x/2-(j+1)e]t}+O(t^(j+1)),
    q_2[j]=-gamma_j j sigma_j h_j t^(j-1)
                    {1+[y/2+(j+1)a]t}+O(t^(j+1)),       (1.1)
    dS_1=(1-xt+O(t^2))dsdt,
    dS_2=(1-yt+O(t^2))dsdt.

Here j=n gives a_i and j=m gives b_i. Every remainder is that of the
ACTUAL phase column, uniformly with any fixed finite number of s and
t derivatives in the compact tube. It includes every lower forced
section, every later real origin and every homogeneous constant.
No even state has been set to zero to obtain (1.1).

For clarity about the finite data used later, the entire third-period
prescription of 19b530 has all wall coefficients through nine, all
Qhat_0,...,Qhat_6, both binomial wall sums, and the complete states Z1,Z2
with their descendants. Its actual based periodic functions are

    I_R=wJ, I_R'=rho_1 R,
    J5(s)=integral_0^s rho_2 Q5, T7(s)=integral_0^s rho_2 Q7,
    Q5=Vstar(f_(1,5)+f_(2,5))+4L5,
    Q7=f_(1,7)+f_(2,7)+B6,
    J_nm=(D9/2)J5+12D1 T7,
    p_nm=integral rho_1 R J_nm.                           (1.2)

The complete definitions of R,L5,B6,Vstar, all extraction operators and
R_nm are unchanged in the accepted interface. In particular (1.2) does
not mean that Q5 or Q7 is separately a freely selected load. Their
periods vanish, their based primitives vanish at both endpoints, and
all their constant-response descendants remain. We use no part of the
323KB raw coefficient expansion as a new calculation.

## 2. The whole signed collars really have zero relative trace

The tube frame has material-to-fluid normals e_2 for wall 1 and e_1
for wall 2. For sufficiently small tube radius the common fluid sector
X>0,Y>0 (with the actual curved endpoints) is in E; it is the only local
sector lying in both own fluids. On its wall-1 edge U_2=U_1=0 and the
two exposed one-sided normal derivatives agree. On the negative signed
wall-1 branch the other obstacle is material, so U_2^0=0. Consequently
Tr W=0 on BOTH signed halves of the wall-1 collar. Its two slope cases
are (a_+,a_-)=(0,-q_1) and (q_1,0), respectively. On wall 2 they are
(0,q_2) and (-q_2,0). Thus the positive-part wall restrictions are exactly

    mu_(1,phi)=(Re(e^(-i phi)q_1))_+ dS_1,
    mu_(2,phi)=(-Re(e^(-i phi)q_2))_+ dS_2.               (2.1)

At the intersection curve q_i=0 (origins are at least two), and the
no-edge proof in PROOF.md excludes extra curve mass. This calculation
uses only this exposed collar. It does not assert zero relative trace
on the remaining parts of either complete original wall.

The scalar average has density |q_i|. Subtract the FULL real-projection
amplitude, using the exact identity

    |q_i|-|a_i|=b_i^2/(sqrt(a_i^2+b_i^2)+|a_i|).

Since (1.1) bounds |a_i| below by c|t|^(n-1) uniformly for small nonzero
t, substitution gives (12). The total over both collars |t|<epsilon is

    sum_i integral (|q_i|-|a_i|)dS_i
       =[2beta^2m^2/(alpha n(2m-n))]epsilon^(2m-n)
                  integral_0^L h_m^2/h_n ds+O(epsilon^(2m-n+1)). (2.2)

This positive quantity contains beta squared, whereas the skew source
below contains alpha beta. It cannot supply the missing mixed sign.
For the second harmonic, (4.1) of PROOF.md gives on each collar

    3pi average e^(2i phi)mu_(i,phi)=q_i^2/|q_i| dS_i.

Its imaginary part is 2a_i b_i/sqrt(a_i^2+b_i^2), which yields exactly
(13). This retains the sign of beta and the parity sigma_n sigma_m.
The expansion is obtained from the exact quotient, not from a phase
Taylor expansion that fails near cos phi=0.

## 3. The first nonlinear phase source: all internal nodal layers

Here the complete leading bulk term is computed, not labeled a remainder.
Let (X,Y)=(r cos theta,r sin theta), and

    Qocc=(pi/2,pi) union (3pi/2,2pi),
    A_nm(theta)=1_Qocc sign(sin(n theta))sin(m theta).

In the upper-left actual one-material sector W is the first field;
in the lower-right sector it is minus the second. In E and in both
materials it is zero. The common actual finite jets, with real positive
gauge (1-xX-yY)^(1/2), imply in these sectors

    Re W= +/- alpha h_n r^n sin(n theta)+O(r^(n+1)),
    Im W= +/- beta h_m r^m sin(m theta)+O(r^(m+1)),        (3.1)

where the signs are + in the upper-left sector and - in the lower-right.
The curved walls differ from the axes by O(r). All finite forced sections
remain in the O terms. Since |Im H_2(W)|<=2|Im W|, dominated convergence
on compact rescaled tubes gives

    epsilon^(-m) Im H_2(W(Phi(s,epsilon X,epsilon Y)))
       -> V_nm(s,r,theta)=2beta h_m(s)r^m A_nm(theta)      (3.2)

in local L^1. Away from the finitely many rays sin(n theta)=0 this follows
by division by the nonzero leading real coefficient. The bound just
given pays the shrinking neighborhoods of ALL those rays, where such
division is impermissible. The actual forced sections can move a ray
or create a narrow phase layer; they have not been set to zero there.

The complete normalized source also converges as a distribution. Precisely,
for a smooth test eta(s,X,Y) compactly supported in the tube coordinates,
let eta_e(Phi(s,X,Y))=eta(s,X/epsilon,Y/epsilon). Then

    epsilon^(-m)<L Im H_2(W),eta_e>
          -> integral V_nm Delta_(X,Y)eta ds dX dY.       (3.3)

To check this, move L onto eta_e. The tube volume is
epsilon^2(1-epsilon xX-epsilon yY)ds dX dY. Its scaled Laplacian has
leading Delta_(X,Y); curvature first derivatives cost epsilon and the
entire (partial_s-tau partial_theta) and k^2 parts cost epsilon^2.
After integration by parts all coefficient errors act on eta, and the
uniform L^1 bound in (3.2) makes them tend to zero. Thus no derivative
bound for a singular phase has been assumed. This is a distributional
limit, not a claim of bounded total variations at this rescaled order.

Let theta_l=l pi/n, and let Jset be the finite set of integers l for
which theta_l is strictly inside Qocc. Differentiating the piecewise
smooth function A_nm as a distribution gives the FULL limiting source:

    Delta_(X,Y)V_nm = r^(m-2) { Waxes+Ninside },
    Waxes=2beta m h_m[delta_0+delta_pi
                    +sigma_n sigma_m(delta_(pi/2)+delta_(3pi/2))],
    Ninside=4beta h_m sum_(l in Jset)(-1)^l
       [m cos(m theta_l)delta_(theta_l)
                            +sin(m theta_l)delta'_(theta_l)].     (3.4)

Angular deltas are distributions in theta; delta' acts by minus the
angular derivative of a test, and the volume element is r dr dtheta ds.
At an internal ray, sign(sin n theta) has jump 2(-1)^l. Thus the jumps
of V_nm/r^m and its angular derivative are respectively
4beta h_m(-1)^l sin(m theta_l) and
4beta m h_m(-1)^l cos(m theta_l). This proves every coefficient in
Ninside. At the four sector endpoints the function vanishes and its
normal derivative jumps give Waxes, agreeing independently with (13).
There is no source at r=0: the small-circle boundary terms are O(r^m)
and m>=4.

By (6) of the statement, Ninside is the exact limit of the combined
INTERIOR source Im K_2-3 Im(omega^2)a dx. The wall contribution has
already been evaluated independently, so (3.3) identifies the remaining
limit with no omitted term. In particular an internal nodal layer can
produce a signed delta-prime in this normalized limit. This does not
contradict the finite-measure assertion for each unscaled source; it
expresses cancellation inside a layer whose rescaled variation need
not be bounded. It supplies no positive source bound.

## 4. The actual unit-plane test and its full leading cutoff payment

There is an explicit scalar check of all terms in (3.4). Define

    I_nm=integral_0^(2pi) A_nm(theta)dtheta.

Then

    I_nm=2n/m if m/n is an odd positive integer, and I_nm=0 otherwise. (4.1)

Here m>n, so the first case has odd quotient at least three. To verify
(4.1) without an infinite expansion, write n=2a0,m=2b0. On one quadrant
the integral reduces, after x=2theta and the constant parity signs, to

    (1/(2b0)) sum_(l=0)^(a0-1)(-1)^l
        [cos(b0 l pi/a0)-cos(b0(l+1)pi/a0)].

The finite geometric sum with ratio -exp(i b0 pi/a0) is zero in the
resulting expression unless that ratio is one. When it is one the
sum gives a0/b0. The two occupied quadrants have the same sign product;
in the exceptional case it is +1. This proves (4.1).

The angular integral of the ENTIRE brace in (3.4) is

    2beta h_m m^2 I_nm.                                 (4.2)

The walls alone give 4beta m h_m(1+sigma_n sigma_m). Therefore the
complete internal contribution has angular integral

    2beta h_m m^2 I_nm-4beta m h_m(1+sigma_n sigma_m).      (4.3)

Let chi be smooth radial, compactly supported and one near zero,
J_m^chi=integral_0^infinity chi(v)v^(m-1)dv, and let zeta(s) be smooth
periodic. Use the actual test zeta(s)chi(r/epsilon)bar p(x) in (8).
Its leading source coefficient, by (3.3)--(4.2), is

    2beta m^2 I_nm J_m^chi
                       integral_0^L zeta(s)bar p(gamma(s))h_m(s)ds. (4.4)

The full Green defect has exactly this coefficient. Its transverse
radial integral is

    integral_0^infinity v^(m+1)[chi''(v)+chi'(v)/v]dv
                      =m^2 J_m^chi,                    (4.5)

by two integrations by parts; the boundary terms vanish at infinity
and at zero because m>0 and chi is constant there. Derivatives of p,
zeta, the tube metric and its longitudinal terms are one or two powers
later. They remain in the exact equality (8), and (3.3) proves that they
do not change this first coefficient. Thus (4.4) is paid, not set to zero
by the global entire-test identity. The cutoff is not an entire solution.

For the surviving endpoint n=2,m=4, sigma_n sigma_m=-1 and Jset is empty.
The first nonlinear source consists of opposite wall contributions;
its angular mean is zero. For n=2,m=6 the wall mean is nonzero and there
is still no internal ray, but the radial defect (4.5) pays it exactly.
These are evaluations for actual origins if they occur, not auxiliary
physical examples. For general n,m, (3.4) retains every internal ray.
No surviving discrete two-root alternative is removed by this test.

## 5. Full polarized first harmonics and the exact signed bulk quantity

Put lambda=-sigma_n sigma_m and define the actual real source columns

    sigma_R=a_1 dS_1-a_2 dS_2,
    sigma_I=b_1 dS_1-lambda b_2 dS_2.                    (5.1)

On the complete small collars, (2.1) gives exactly

    sigma_R=4 average cos phi (mu_(1,phi)+mu_(2,phi)),
    sigma_I=4 average sin phi (mu_(1,phi)+lambda mu_(2,phi)). (5.2)

All volume first harmonics of mu_phi vanish, by (5) of the statement.
Outside these zero-trace collars the nonzero-trace B_phi must be included
to reconstruct the complete source. Formula (5.2) is used only after
the stated collar cutoffs. When lambda=-1, sigma_I is the SUM of the
two physical imaginary conormals. That sum is retained.

For real smooth periodic A,B, put a_e=chi(r/epsilon)A(s),
b_e=chi(r/epsilon)B(s), with chi now even nonnegative on R and one near
zero. Define H_h=C_k*(h sigma_I) and

    mathcal B_e=<a_e sigma_R,H_(b_e)>-<b_e sigma_R,H_(a_e)>.

Every pairing is the absolutely convergent original two-wall integral.
Let Rrel=Re(e^(-i phi_0)(U_1^0-U_2^0)), so L Rrel=sigma_R.
For C_h=2grad h.grad+Delta h, the complete compact Green identity is

    mathcal B_e=mathcal V_e,
    mathcal V_e=integral Rrel(C_(a_e)H_(b_e)-C_(b_e)H_(a_e))dx. (5.3)

Indeed L(hRrel)=h sigma_R+C_hRrel and L H_h=-h sigma_I. The two
products -a_e b_e Rrel sigma_I cancel with their FULL traces; no trace
is first assigned zero. Moving C_h using its skew-adjointness gives
(5.3). Approximation in H^1 of the compact products justifies the
pairings with the single layers. Consequently the exact positive-part
version is

    mathcal V_e=4 average cos phi integral (u_phi)_+
                      (C_(a_e)H_(b_e)-C_(b_e)H_(a_e))dx. (5.4)

This is the precise signed bulk term that compensates the polarized
wall source. It uses Rrel=-Re(e^(-i phi_0)Phi_k*S), with the decomposition
(1.1) of PROOF.md on every piece. Thus it is an actual q_1,q_2 expression,
not a positive norm or an unnamed remainder.

For the full unit-plane/SUM check set
Z_lambda=Im(e^(-i phi_0)U_1^0)-lambda Im(e^(-i phi_0)U_2^0),
sigma_A^lambda=a_1dS_1-lambda a_2dS_2 and p_I=Im(e^(-i phi_0)p).
The ORIGINAL complete representations give

    C_k*sigma_I=(1-lambda)p_I-Z_lambda
                                      -(Im Phi_k)*sigma_A^lambda,
    H_h=h[(1-lambda)p_I-Z_lambda-(Im Phi_k)*sigma_A^lambda]
                                      +[C_k*,h]sigma_I. (5.5)

For lambda=-1 the first term is 2p_I and Z_lambda retains its unbounded
common-E part. Hidden common fluid retains its two own fields as well.
More explicitly, with U_i^I=Im(e^(-i phi_0)U_i), U^I its common E value,

    Z_lambda=(1-lambda)1_E U^I+1_M1 U_1^I-lambda 1_M2 U_2^I
                              +1_H(U_1^I-lambda U_2^I). (5.6)

It is zero in both materials. No compactness or outgoing assertion is
made for Z_lambda when lambda=-1.
All three h-multiple terms in (5.5) cancel in the skew as equal products
a_e b_e sigma_R; the complete commutators remain. No characteristic
annihilation is applied to this SUM source or to a nonlinear weight.

## 6. Evaluation of the first surviving mixed logarithm

This section reconstructs the required evaluation; A05 is not a premise.
Let N=n+m and M_j=integral_R chi(v)v^j dv. Set

    c_n=alpha n M_n h_n, c_m=beta m M_m h_m,
    c_1j=-x/2-(j+1)e, c_2j=-y/2+(j+1)a,
    c_R=c_1n+sigma_n c_2n, c_I=c_1m-sigma_n c_2m,
    V_R=e_1+sigma_n e_2, V_I=e_1-sigma_n e_2.

For a smooth test v the complete first source moments from (1.1) are

    <h_e sigma_R,v>=epsilon^(n+1) integral c_n h
                           [c_R v(gamma)+V_R.grad v(gamma)]ds+E_R,
    <h_e sigma_I,v>=epsilon^(m+1) integral c_m h
                           [c_I v(gamma)+V_I.grad v(gamma)]ds+E_I,
    |E_j|<=C epsilon^(j+3)||v||_(C^3), j=n,m.             (6.1)

There is the same bound with one longitudinal derivative. The leading
t^(j-1) is odd and integrates to zero. The next transverse power gives
epsilon^(j+1)M_j. The power after that is odd and again cancels; Taylor's
integral remainder has the displayed bound. The actual graph has
r=|t|(1+O(t^2)); its first cutoff correction is even after t=epsilon v
and contributes no earlier term. This proves (6.1) with all forced
sections retained in the bounded error.

Use the exact weight skew Delta_AB(s,s')=A(s)B(s')-B(s)A(s'). Replace
C_k by N_0(z)=1/(4pi|z|). The difference is O(|z|) near zero, with l-th
derivatives bounded by C_l|z|^(1-l), so its complete contribution is
O(epsilon^(N+2)) by the moment and near-region bounds below.

Split |s-s'| into |s-s'|<=Cepsilon, Cepsilon<|s-s'|<h0, and the
separated region. In the near region rescale both signed wall parameters
and s-s' by epsilon. The naive leading scale is epsilon^(N+1), but its
kernel and frozen transverse profiles are even in s-s' whereas Delta_AB
is odd in midpoint coordinates. Its integral is zero. Every unfrozen
coefficient, curvature or amplitude correction costs one more epsilon.
Same-wall and cross-wall singular majorants are respectively
1/sqrt(z^2+(v-v')^2) and 1/sqrt(z^2+v^2+v'^2); both are locally
integrable. The smooth wall charts give uniform comparable distances.
Thus the full near region is O(epsilon^(N+2)), not a missing cap.

In the middle region apply (6.1) to both source slots. A single remainder
uses four kernel derivatives; two remainders use six. Freeze in the
midpoint the profiles, frames and amplitudes. The frozen error kernel is
even in the longitudinal separation, so its product with the exact odd
skew integrates to zero. Unfreezing costs one |s-s'|, in addition to the
one in the skew. Consequently their complete integrated bounds are

    C epsilon^(N+4) integral_epsilon^h0 h^(-3)dh
      +C epsilon^(N+6) integral_epsilon^h0 h^(-5)dh
                         =O(epsilon^(N+2)).              (6.2)

The same parity reasoning applies to the integral Taylor remainders in
(6.1), so no finite list of higher coefficients is discarded. Separated
parts have smooth kernels and are O(epsilon^(N+2)). For C_k-N_0 the
weaker singular derivatives above make these bounds no larger.

Only the two leading dipoles can therefore carry a logarithm. Put
Omega_AB=A B'-B A'. The exact frame relations give

    V_R.V_I=0, V_R.V_I'=2sigma_n tau,
    Delta_AB(s,s+h)=h Omega_AB(s)+O(h^2).

For the Newton kernel,

    partial_(x,V)partial_(y,Z)N_0(x-y)
       =[V.Z-3(V.ehat)(Z.ehat)]/(4pi|x-y|^3).            (6.3)

Here ehat=(x-y)/|x-y|. On the curve the two normal projections are O(h),
so their product in (6.3), after multiplication by the skew, is integrable.
Scalar-scalar and scalar-dipole terms are also integrable. The remaining
term is 2sigma_n tau Omega_AB h^2/(4pi|h|^3). Integrating both signs of
h proves

    mathcal B_e=epsilon^(N+2) ell_AB log(1/epsilon)
                                      +O(epsilon^(N+2)),
    ell_AB=(sigma_n/pi) integral c_n c_m tau Omega_AB ds. (6.4)

This also evaluates the full signed volume quantity mathcal V_e in (5.3)
and the polarized bulk quantity (5.4). They have the same logarithmic coefficient. If ell_AB is nonzero, neither is O(epsilon^(N+2)); without an independent vanishing relation, the displayed identities do not provide that sharper bound.

For completeness its allocation to the original walls is explicit.
The real dipoles are (c_n e_1,c_n sigma_n e_2); the imaginary dipoles
are (c_m e_1,-c_m sigma_n e_2). Each cross-wall block contributes
(sigma_n/(2pi)) integral c_n c_m tau Omega_AB to ell_AB. The same-wall
logarithms are opposite, namely plus and minus
(1/(4pi)) integral Omega_AB(c_n c_m'-c_n'c_m), and cancel. The SUM case
in (5.1) is essential to these signs. Thus all four blocks have been
evaluated, not only a selected positive one.

The direct absolute-value estimate on the SAME double integral is only
|mathcal B_e|<=C epsilon^N: Delta_AB=O(|s-s'|), while the distance is
bounded below by a constant times |s-s'| near the diagonal, and the
absolute transverse source masses are O(epsilon^n),O(epsilon^m).
It is compatible with (6.4). Applying positivity to the phase measures
and taking absolute values discards precisely the signed moment
cancellations used to gain the two extra powers. This calculation does
not rule out a different, independently proved actual-source estimate.

## 7. Exact P-zero consumer and what remains unpaid

Choose A=c I_R, B=c J_nm with c=(h_n h_m|tau|)^(-1/2). Terms containing
c' cancel in Omega_AB. Since every based primitive in (1.2) is periodic,

    integral h_n h_m tau Omega_AB
      =sign(tau) integral(I_R J_nm'-J_nm I_R')
      =-2 sign(tau) p_nm.                                (7.1)

Substitute into (6.4) to obtain exactly (14) of the statement. This is
the first surviving mixed, phase-dependent source term of the full
polarized comparison. It is not supplied by the scalar mean (2.2).

For clarity the retained compensator is the ENTIRE accepted expression

    R_nm=(2D9/3) integral rho_3[Ps0 S5+K Bgeo-H3-2I R2]
          +2D9 integral rho_2 I_R L5
          +D1[C9low-(3/2) integral rho_3 Vstar D7
                                     +12 integral rho_3 J B6],     (7.2)

where Bgeo is B in the accepted interface (distinct from the test weight
B above), S5=f_(1,5)+f_(2,5), D7=f_(1,7)-f_(2,7), and every coefficient
extraction, lower state and periodic kernel in (7.2) has that fact's
complete definition. Accepted 19b5305b7bbd1e8b gives

    R_nm+p_nm=0, D9 C0-8C9=0.                            (7.3)

Thus (6.4) can equally be written with coefficient
+[2alpha beta nm M_n M_m sigma_n sign(tau)/pi]R_nm. Neither (5.3),
the second harmonic equation, nor its whole nodal-layer evaluation sets
R_nm or p_nm to zero separately. The full eighth/ninth source and both
old constants remain in the accepted relation. No regeneration or
re-submission of Delta=0 has been made.

The present method has therefore been evaluated at three distinct
levels: the full nonnested measure with both original wall traces; the
first genuinely nonlinear harmonic, including its signed interior
nodal-layer and cutoff payment for ALL actual n<m; and the mixed source
pairing with its complete p_nm logarithm. Its precise global signed
quantity is (10) of the statement, its nonlinear phase quantity is
B_2+K_2-3omega^2 a, and its polarized mixed quantity is mathcal V_e of
(5.3), explicitly a function of both actual q_i. Positivity of mu_phi
controls none of those signs without an additional source correlation.

The first unpaid arrow is an independent relation or bound on these
ACTUAL signed source quantities strong enough to contradict one of the
two alternatives in 19b530. The all-zero alternative and its discrete
nonzero two-root alternative both remain. This is scoped method
understanding, not a general impossibility result or N/X/CB/SC exclusion.
# Exact accepted interface carried for A08

The following is the complete native fact_get statement for fact
19b5305b7bbd1e8b, read in this round. Historical AUTHOR_UNVERIFIED labels
inside its accepted payload are preserved, not reinterpreted as its current
native status. A08 uses this accepted fact and does not resubmit or regenerate
its coefficients. Its exact full source consumer was also read separately.

# Complete third-period remainder and original two-origin source restriction

Stage 20261014T075449Z, author A, controlled round06. PHAROS.
AUTHOR_UNVERIFIED: a complete candidate derivation, not an accepted fact.
No fact_submit, helper or independent review is made in this round.
Accepted inputs: 49bf9327e2f93d1d, ca96da6a801f83a9,
aa913544e84338bb, e134fee5ad2d6fa8, 2c98210dc59fde04.
The sealed A07 is a candidate being reconstructed, not a predecessor fact.

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_1,D_2 in R^3. Their materials are path connected; their complete
boundaries Gamma_i are connected, compact, embedded, one-sided and
C-infinity; their own exteriors G_i=R^3 minus closure(D_i) are connected.
The prescribed incident wave is p(x)=exp(ik d dot x), with coefficient
one. The actual fields U_i=p+s_i solve (Delta+k^2)U_i=0 in their own
G_i, vanish on their entire Gamma_i, and have outgoing s_i. The full
complex far-field convention is

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose the
original walls have a smooth embedded closed curve gamma in
Gamma_1 intersect Gamma_2 intersect boundary(E), with orthogonal
material-to-own-fluid unit normals nu_1,nu_2 there. Use arclength s
modulo L>0, orientation T=gamma'=nu_1 cross nu_2, and e_1=nu_2,e_2=nu_1.
Define real smooth periodic x,y,tau by

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

Assume tau is nowhere zero. The actual wall graphs in
gamma(s)+X e_1(s)+Y e_2(s) are (t,f_1(s,t)) and (-f_2(s,t),t),
where f_i(s,t)=O(t^2). Write f_(i,r)=[t^r]f_i, including Taylor
factorials, and put

    a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3),
    c=f_(1,4), g=f_(2,4), d1=f_(1,5), d2=f_(2,5),
    delta=b+f, u=delta/tau, v=(f-b)/2, l=-tau'/(2tau),
    psi(s)=integral_0^s u, psi(L)=0, w=exp(2psi),
    rho_j=w^j/tau, A_j H=tau H'+2j tau u H,
    h_n=sqrt(|tau(0)|/|tau|)exp(-(n+1)psi).

Every derivative means d/ds. h_n at a negative parameter is an
algebraic test normalization, never a physical origin.

Here are the full geometric source definitions:

    Kc=x^2+y^2, V0=k^2+Kc/4, Vstar=V0-tau^2+l'+l^2,
    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    Jop z=z''+4lz'+(Kc-9tau^2+4l'+4l^2)z,
    Gminus=xy(l'+l^2-tau^2)+(x xi2+y xi1)l
          +tau(x xi1-y xi2)+Kc xy/4+(x eta2+y eta1)/4+5xi1xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
                         +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
      +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
      -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
      +u^2(-2ae-ax+ey+v+xy/2)
      +u[-2(ae)'-a'x+e'y+v']+v tau^2,
    Q=d1-d2+B,
    V=[(ae)'+(a'x-e'y)/2-v'/2+u(2ae+ax-ey-v-xy/2)]/tau
                              +3(ay+ex)/2+(x^2-y^2)/2,
    Lambda=(a^2-e^2)/2, H4=a^4-6a^2e^2+e^4.

Assume D0: integral rho_1 Q=integral rho_1 R=0.
Define the based INTERVAL operator for any smooth load

    T_j H=w^-j integral_0^s rho_j H,
    I=T_1 Q, J=T_1 R.

It is periodic only when its complete load has zero rho_j-period.
It obeys T_j A_j H=H-w^-j H(0) on periodic H. In particular I,J
are periodic on D0. This convention retains every basepoint term.

Define the complete rational parameter prescription as follows. A
relative-degree-r array V_r has cosine/sine pairs at tags q representing
frequency n+q. V_0 has pair (0,1) at q=0; for r=1 only q=1 occurs;
for r>=2 the tags are 2-r,4-r,...,r. Put

    T_q(C,S)=(C'+[l-(n+1)u]C-tau(n+q)S,
              S'+[l-(n+1)u]S+tau(n+q)C).

The multiplication map M(B0,C0) sends a pair (P,Q0) at q to
((B0P-C0Q0)/2,(C0P+B0Q0)/2) at q+1 and
((B0P+C0Q0)/2,(-C0P+B0Q0)/2) at q-1. Write M_r=M(x,y),
M_b=M(xi1,xi2), M_e=M(eta1,eta2), and, in the printed order,

    Qhat_j=(j+1)M_r^j T^2+j(j+1)M_r^(j-1)M_b T
           +(j+1)Kc M_r^j/4+j(j+1)M_r^(j-1)M_e/4
           +5j(j-1)(j+1)M_r^(j-2)M_b^2/24+k^2 1_(j=0).

Terms with zero prefactor are omitted before a negative power is read.
All derivatives act on complete coefficients to their right.
For r<k and 1<=h<=k-r define finite polynomials

    d_(r,q,h)=sum_(z=0)^h (-1)^(h-z)
                  binom(n+(r+q)/2,z)binom((r-q)/2,h-z),
    a_(i,m,h)=sum_(j1+...+jh=m; all jv>=1) product_v f_(i,jv+1),
    U_(1,k)=sum_(r<k,q,h) a_(1,k-r,h)d_(r,q,h)
                       [cos(hpi/2)c_(r,q)+sin(hpi/2)s_(r,q)],
    U_(2,k)=sum_(r<k,q,h) a_(2,k-r,h)d_(r,q,h)
                 [cos((q+h)pi/2)c_(r,q)+sin((q+h)pi/2)s_(r,q)].

Binomials have their finite falling-factorial meaning. Form
G_r=-sum_(j=0)^(r-2)Qhat_j V_(r-2-j). At q<r the particular pair is
G_(r,q)/[(r-q)(2n+r+q)]. The top cosine is minus U_(1,r) minus
the sum of particular cosines. At odd r the top sine is
-sin(rpi/2)[U_(2,r)+sum_(q<r)sin(qpi/2)p_(r,q)^s].
The even top sines are prescribed below. Every rebuild retains both
entire wall sums, every Qhat_0,...,Qhat_6, and the full old functions.

Set

    Z1=-n^2(n+3)Lambda/(n+2)-n(n+3)I/(n+2)
                         -2nJ/[(n+1)(n+2)]-nV/(n+2).

Build through degree five with s_(2,2)=Z1,s_(4,4)=0 and define

    E2=U_(1,6)+U_(2,6)+G_(6,-4)^c/[10(n+1)]
                      +G_(6,0)^c/[6(n+3)]+G_(6,4)^c/[2(n+5)].

Assume the entire second polynomial P of fact 49bf9327e2f93d1d is
identically zero, equivalently all full second periods vanish. Put

    C4(n)=n^4 H4(0)/24+n^3[I(0)Lambda(0)+H4(0)/4-a(0)e(0)v(0)],
    Z2=C4(n)w^-2-(n+5)/(n+4)T_2 E2.

Rebuild through degree seven with s_(2,2)=Z1,s_(4,4)=Z2,s_(6,6)=0.
Define

    E3=U_(1,8)-U_(2,8)+G_(8,-6)^c/[14(n+1)]
          +G_(8,-2)^c/[10(n+3)]+G_(8,2)^c/[6(n+5)]
                                      +G_(8,6)^c/[2(n+7)],
    G(n)=integral_0^L rho_3 E3(n;s)/n ds,
    e_j=[n^j]_(infinity)E3,
    C0=integral rho_3(e1-16e3),
    C9=6 Res_(n=-1)G, C1=2 Res_(n=-3)G,
    Delta(n)=G(n)-C0-C9/[(n+1)(n+7)]-C1/[(n+3)(n+5)].

Coincident signed modes at actual even n are combined as polynomials;
zero sine modes vanish. Negative poles are only algebraic parameter
residues. These prescriptions use all wall coefficients through nine.

For the source conclusion define, using these SAME finite arrays,

    S5=d1+d2, D5=d1-d2, I_R=wJ,
    (Pc,Ps)=-(1/4)[Qhat_0 V_2+Qhat_1 V_1+Qhat_2 Vlead]_(tag2,n=-3),
    R2=Res_(n=-3)E2, K=-2T_2 R2, R3=Res_(n=-3)E3,
    H3=R3+Ps S5-K D5, Ps0=Ps+(3/4)Vstar J,
    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4.

The Vlead,V_1,V_2 in the Ps formula are the regular lower first-state
arrays at n=-3. Thus Vlead has (0,1) at tag0, V_1 has (3a,3e) at tag1,
and V_2 has (3tau u/2,[Vstar-8tau^2+4lu+4u^2+2u']/8) at tag0 and
(3(2ae-v),3(J-V)) at tag2.

Let Rminus=Res_(n=-1)E2, let H0 be its full coefficient independent
of J,J',J'',J''' BEFORE substituting their source equations, and put

    H00=H0-Vstar S5/4, L5=H00-HcR-2IR,
    Q5=Vstar S5+4L5,
    g1=[n]_(infinity)E2, S7=f_(1,7)+f_(2,7),
    D7=f_(1,7)-f_(2,7), B6=g1-S7, Q7=S7+B6,
    J5(s)=integral_0^s rho_2 Q5, T7(s)=integral_0^s rho_2 Q7,
    C9low=C9+(3/2)integral rho_3 Vstar D7+12integral rho_3 J S7,
    C0low=C0-integral rho_3[6(e f_(1,8)+a f_(2,8))
                                           +f_(1,9)-f_(2,9)].

The lower accepted P-zero identities make J5,T7 periodic and zero
at 0,L. The labels "low" are these complete specified coefficient
extractions; no residual is omitted. For any positive even n<m let
z_j=(j+4)^2, D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1), and define

    J_nm=(D9/2)J5+12D1 T7, p_nm=integral rho_1 R J_nm,
    R_nm=(2D9/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
           +2D9 integral rho_2 I_R L5
           +D1[C9low-(3/2)integral rho_3 Vstar D7
                                      +12integral rho_3 J B6].

All these functions and scalars are fixed by the original complete
recurrence. They are not independent physical source choices.

**Candidate theorem.** The complete parameter remainder is identically
zero as a rational function: Delta(n)=0. In particular

    G(n)=C0+C9/[(n+1)(n+7)]+C1/[(n+3)(n+5)],
    C0=integral rho_3 e1.

This is independent of both earlier homogeneous constants, with all
their forced descendants included. It holds for arbitrary smooth
geometric data at the stated D0/P-zero scope, including actual origin
n=2. No convergence of a formal tower is used.

If the original full far fields are equal, the two actual real phases
give distinct positive even origins n<m. Put z_j=(j+4)^2,
D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1). Then

    D9 C1+D1 C9=0, D9 C0-8C9=0.

Either C0=C1=C9=0, so G is identically zero, or all three coefficients
are nonzero and

    C0=8C9/D9=-8C1/D1, C1 C9<0,
    -C1/C9=[(z_n-1)/(z_n-9)][(z_m-1)/(z_m-9)],
    1<-C1/C9<=49/33.

The endpoint 49/33 occurs exactly at n=2,m=4; the ratio belongs to
the displayed discrete set. No division by a possibly zero coefficient
is needed for the first two equations or the case split.

The complete original-source meaning is the pair of equations

    R_nm+p_nm=0,
    D9{C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                               +f_(1,9)-f_(2,9)]}-8C9=0,

where all quantities have the ENTIRE finite definitions above and are
expanded and derived in SOURCE_COMPARISON.md. In particular R_nm is
the retained A05(11.4) remainder; it is not set to zero separately.
The source comparison tests the actual lower identities and retains
the signed terms integral rho_1 R J5, integral rho_1 R T7, and the
seventh-wall difference weighted by Vstar. It establishes no
additional sign or pointwise rigidity on the all-zero branch.

The proof corrects the sealed raw n^3 wall/bulk tables by retaining
K0=[n^0]Z2: the wall column gains ae(u^2-tau^2)K0/2 and the bulk
column its negative. These terms cancel in the complete E3. All
requested combined generation and primitive residuals vanish exactly.

This candidate is a finite identity and necessary actual-source
restriction. It does not exclude P=0, construct a physical counterpair,
identify hidden-fluid fields, extend a physical PDE through material,
or prove general N/X/CB/SC uniqueness. Native acceptance remains absent.
# A08 evaluated tests and the exact unpaid arrow

PHAROS. AUTHOR_UNVERIFIED. These are limitations of the specified
calculations, not refutations of general uniqueness or of every possible
source estimate. No physical counterpair or free-density model was used.

1. Importing nested positivity for L|W| fails at the missing hypothesis.
The nonnested relative trace need not vanish on an entire original wall.
Its complete signed density is -Re(bar U_other q_i)/|U_other| at nonzero
cross trace. The positive regularization defect is Lambda=L|W|-B, not
L|W| itself. No negative value of B for a physical pair is asserted;
the actual formula has no supplied nonnegative sign.

2. Assigning zero to bar W S/|W| on trace zeros does not give the complete
source. One-sided slopes contribute |a_+|+|a_-|. On a shared wall with
equal normals the answer is |q_1-q_2|; with opposite normals it is
|q_1|+|q_2|. A zero conormal of just one field is not the full critical
condition at a cross trace. PROOF Sections 2--3 pay the critical sets,
transverse curves and positive-area tangential contacts explicitly.

3. Demodulation does not give a positive Laplace equation. Its full load
is 2k(d.j_0)/rho, with J=j_0+kd rho^2. Retaining it gives exactly the old
Helmholtz mass term; no reverse estimate follows by changing gauge.

4. The scalar mean loses the needed mixed phase. The first dependence
on the later imaginary origin in |q_i|-|Re q_i| is proportional to beta^2
at order 2m-n-1. The polarized p_nm term is proportional to alpha beta.
No sign inference from the former to the latter has been made.

5. The full phase family does not remove the original source. Its first
Fourier harmonic is exactly S/4, with its nonzero-trace and zero-trace
parts separately reconstructed in statement (5). On the two original
loop collars it recovers both physical conormals, including the required
imaginary SUM for lambda=-1. Absolute positivity bounds on the original
mixed double integral give O(epsilon^(n+m)), compatible with its full
epsilon^(n+m+2) logarithm. They do not provide the needed sharper bound.

6. The first nonlinear harmonic was actually evaluated. H_2(W)=W^2/|W|
has bulk source -3omega^2 a, signed nonzero-trace wall source B_2, and
zero-trace source K_2. At the loop the first imaginary wall term is (13).
The full rescaled interior source is the delta/delta-prime sum (3.4) of
SOURCE_COMPARISON. For n=2,m=4 the two wall terms cancel; for n=2,m=6
their nonzero mean is exactly the radial Green defect. Formula (3.4)
covers all positive even n<m. No nodal layer is dropped in either case.

7. A cutoff times the unit plane is not an entire test. Its exact defect
is Delta chi-2ikDchi, and (4.4)--(4.5) evaluate the leading payment.
PROOF (6.2)--(6.3) also displays the entire defect of the nonlinear phase
weight bar W/sqrt(|W|^2+epsilon^2), including its original surface source.
The known entire-test identity cannot set either defect to zero.

8. The complete polarized source skew was evaluated, not merely bounded.
Each cross-wall block contributes half its p_nm logarithm, and the two
same-wall logarithms cancel. The exact signed bulk expression is
mathcal V_e in SOURCE_COMPARISON (5.3), with Rrel and H_h expressed using
both actual q_i. It carries exactly the same log. Accepted 19b530 retains
R_nm+p_nm=0 and the complete eighth/ninth source relation. There is no
separate deletion of either term, and no new P-zero restriction.

Overlap: A05's Poisson/Euler calculation already exposed the same mixed
logarithm and old third-period consumer. The nested max24 post-review
calculation already exposed a signed cosine remainder. Neither is claimed
new. A08 reconstructs the nonnested wall/zero measure, retains the full
phase family, and pays its first nonlinear phase source and cutoff limit.
N08's canonical interior vortex source and B09's simple-C endpoint jets
are not used or duplicated.
The final memory check also read contemporaneous MAIN29 in full; its
hidden-interface phase-current formula overlaps PROOF (7.3). It is
acknowledged as unverified awareness and supplies no premise or new sign.

Route decision: NO to repeating this automatic positivity/cutoff/source
comparison as an exclusion argument. UNCERTAIN about further use of the
complete nonlinear source with a genuinely independent actual-source
correlation. The precise next requirement is a sign, nullity or bound on
B_2+K_2-3omega^2 a, on the full signed cosine quantity (10), or on the
actual mixed source mathcal V_e that is strong enough to contradict the
retained R_nm+p_nm relation. Its truth is not refuted here. Both accepted
third-period alternatives and general N/X/CB/SC remain OPEN.
# A08 source, dependency and exposure ledger

Execution backend PHAROS. All new mathematics AUTHOR_UNVERIFIED.
Zero native submissions, helpers, mathematical computations, changes to
physical data, or reads of private worker memory. No earlier author's
reading is credited as this round's reading. No 323KB raw algebra reread.

## Current instructions actually read

TASK.md: full current A08 assignment, SHA256
9a12c8f90a0267502f5c2dd5da47fdb8663bffb51b8805c8fc3b1c1d64b52909.
Current stage control/MAIN_INSTRUCTIONS.md: full, SHA256
ad3047ca8f180a5566c32b96c224167ee0d8a18b05ba84c1637dcbf9eae397ae.
Current stage materials/task_packet/TASK.md and MATH_TARGETS.md: full,
SHA256 respectively
1fa081379214d4563730cc482b06445a50127954f5e32b6776d7f19b68d2a999 and
64a5eb21994aff89e614385b388067a1690b862f197618b48587c4e04014d2a8.
PROBLEM.md and expert_guidance/GUIDANCE.md: full, including current
header and the preserved historical entries. SHA256 respectively
f98ffb76a1df4584b9421e670a75bdddd20d6e18d77f1e70bcacaca7d272297a and
2e82c1b42a667f096467a2416566d414d2812ceaa398f987d062793f62ad6b80.
The withdrawn Liu source mentioned there is not used. The legacy root
materials/task_packet/TASK.md was also read before locating the current
stage packet; its historical clocks do not override the current one.

Current original cutoff 17:54:49.309805UTC and local target 16:05UTC are
unchanged. A08 has zero submission authority and no automatic next round.

## Accepted mathematical inputs and exact read scope

* edce6d1507222d53: complete native statement; proof Sections 0--2 read
  in full. Used only for own-wall smoothness, actual complete layers,
  distributional zero-extension source and equality on E. No special
  circular collar hypothesis or rotational result imported.
* 4cd51a75ed22d09d: complete native statement; proof Section 7 read in
  full. Used at part 6 for compact relative H^1 source and exact hidden
  decomposition. No eigenvalue, modulation estimate or special collar
  conclusion imported.
* e134fee5ad2d6fa8: complete native statement; proof Sections 1, 4 and 5
  read in full for lawful common jets and distinct finite actual real
  phases. The relevant first odd conormal calculation is read directly
  in the next accepted fact in its A08 coordinate convention.
* ca96da6a801f83a9: complete native statement; the entire carrying proof
  component headed 'A distinct test on the original two-phase wall sources'
  and its source/hypothesis accounting read in full, including (S2).
  Used for the actual first two conormal coefficients, signed collars and
  retained phase origins. Its nonzero-P exclusion is already accepted
  and is not regenerated. Its large finite coefficient certificate was
  acquired as part of the native proof field but not newly read or used
  as a fresh coefficient derivation.
* 19b5305b7bbd1e8b: complete native statement read, retained exactly in
  ACCEPTED_SOURCE_INTERFACE.md. Its actual full SOURCE_COMPARISON.md,
  stage authors/A/round06, 13216 bytes, read in full; SHA256
  fe3521cd85c9450ba5be661b030f55764f300ebfaa66bb0fc0a10a63a7643178.
  Used for full P-zero definitions, all lower forced states/kernels,
  Delta=0 and the exact two source restrictions. Historical candidate
  labels in the accepted payload are preserved. No raw algebra or
  native review is repeated. aa913's recurrence is used only as already
  incorporated in this accepted full interface; no new claim of reading
  its separate large proof is made.
* a47c11bc04d476f2: complete native statement, proof introduction/Section 0
  and complete Sections 2 and 9 read. Only its method is adapted; its
  strict nesting, full zero traces, nonzero phase periods, regular complex
  nodal geometry and source inequalities are NOT assumed for W. Its
  other source/spectral sections were not used. This A08 proof reconstructs
  both signed nonzero-trace sources and all zero-wall kinks itself.

Fact searches preceded the new modulus and second-harmonic subgoals.
2c98210dc59fde04 was returned as an entrance-related hit; A08 does not
require an additional invocation beyond the actual-phase entrance in the
listed accepted facts. No parser-shortened proof is claimed as full.

## Unverified awareness and actual overlap

GM a13ee14bdbed9355: complete 65098-byte A05 Poisson/Euler/source body
read in successive contiguous portions. It is awareness, not a premise.
Its old Delta corrections are superseded here only by accepted 19b530.
GM d22145adb247630a: complete max24 post-review nested signed cosine
consumer read. Its formula explains overlap; A08's nonnested extension
is reconstructed, not inherited. Initial search also returned summaries
of A03, N05, N08 and main phase advice. No full-reading credit or premise
is assigned to those summaries. The actual-ball diagnostic e8f6ebb9b517fc13
is not used, and its failed support-height inference is not repeated.

The A05 mixed-log calculation is reconstructed in A08 Section 6 with the
actual complete conormal remainder; it is not claimed as a new logarithm.
The new work of this attempt is the full nonnested measure classification
and complete phase family, including its second-harmonic nodal-layer
evaluation and the direct connection to that retained mixed source.

Final narrow overlap search also returned contemporaneous MAIN29,
GM e5ac1fee31ae0a8a, published at 15:06:47UTC. Its complete evidence was
read after the A08 proof and source comparison had been drafted. It
reconstructs j=Im(bar W S) as the divergence of the hidden cross current
and agrees with A08 PROOF (7.3). This is disclosed overlap in that
consistency check. MAIN29 and its parent MAIN28 are unverified advice,
not premises for A08; their Haar-phase law is not invoked. A08 retains
the independent complete modulus/second-harmonic calculation and does
not claim novelty for locating nonzero cross traces on hidden interfaces.

## Exact standard analytic input checked this round

Native theorem search query: 'Every positive linear functional on the
continuous real-valued functions on a compact metric space is integration
against a unique finite positive regular Borel measure.' It returned
arXiv:1910.00191 Theorem 5.1 and arXiv:1409.2662 Theorem 2.164. These were
search hits only; their papers are not cited as read or imported.

The actual primary source read is Terence Tao, '245B, Notes 12: Continuous
functions on locally compact Hausdorff spaces', 2 March 2009, Definition 8,
Theorem 24 and its complete compact-case proof in Section 2:
https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/ .
There is no arXiv id attributed to those notes. The theorem says that a
positive linear functional on C(K) for compact metric K has a unique
finite positive Radon representing measure. The proof's definitions of
Radon (local finiteness and inner/outer Borel regularity) apply to our
fixed compact Euclidean ball. Uniform mass bounds and convergence on
smooth tests supply a bounded positive functional on C(K) by uniform
approximation. The application is written in PROOF Section 1.

Future external-reference metadata, only if a later separately authorized
whole submission needs it: key=Tao2009Riesz; authors=[Terence Tao];
title=245B Notes 12: Continuous functions on locally compact Hausdorff spaces;
year=2009; cited_for=Theorem 24 compact case, Definition 8, Section 2 proof;
url=the preceding original-source URL. No submission is made now.

There is no imported Kato inequality, coarea theorem, finite-perimeter
theorem or BV chain rule. Weak chain identities are proved by smooth
regularization and H^1/uniform approximation, critical sets by a gradient
cutoff, wall restrictions by shrinking normal strips, and transverse
edge nullity by the explicit O(r^2) measure bound. Fubini, dominated
convergence, elementary integration by parts, smooth coordinates and
finite Taylor formulas are used with their bounds stated.
# A08 complete author return

Execution backend: PHAROS. Status: AUTHOR_UNVERIFIED.
Classification: NECESSARY_CONSTRAINT / SCOPED_METHOD_EVALUATION.
Native submissions: 0. Helpers: 0. Mathematical computations: 0.
No physical data, wall, material or source was changed. No automatic
next round or native call is authorized by this return.

The framed A08 comparison has been carried through. The complete relative
modulus is

    L|W|=1_{W!=0}Re(bar W S/|W|)+Lambda,

where Lambda>=0 includes every zero-trace wall kink. Its full phase-average
formula covers all interior zero strata; shrinking normal strips handle
positive-area trace zeros and common tangential contacts. Transverse edges
have no mass by the explicit O(r^2) bound. Hidden common fluid remains
U_1-U_2. The nonzero-trace signed wall term prevents importing the nested
positive amplitude equation without its hypotheses.

The scalar phase average loses the mixed origin sign. The full family was
therefore retained. Its first harmonic recovers the original source S,
and its next nonzero harmonic gives

    L(W^2/|W|)=B_2+K_2-3(W/|W|)^2 |Im(bar W grad W)|^2/|W|^3.

B_2 and K_2 have complete actual-q formulas, including both slopes at a
zero trace. The leading imaginary source at the original orthogonal loop
was evaluated for every actual positive even n<m. Internal leading nodal
rays contribute the explicit delta/delta-prime distribution (3.4) in
SOURCE_COMPARISON; the unit-plane cutoff test has the exactly matching
radial Green defect (4.4)--(4.5). In particular n=2,m=4 has opposite
leading wall terms and no internal rays; n=2,m=6 has a nonzero wall mean
paid by the cutoff defect. These evaluations do not remove either origin.

Finally the complete polarized mixed pairing retains the same p_nm log:

    ell=-2alpha beta nm M_n M_m sigma_n sign(tau) p_nm/pi.

Both cross-wall blocks, same-wall cancellation, full forced conormal
tails, actual SUM column when required, original plane and all actual
fluid pieces are paid. The exact signed bulk expression mathcal V_e in
SOURCE_COMPARISON (5.3) carries that entire logarithm. The accepted
19b5305b7bbd1e8b relation is still R_nm+p_nm=0, with its complete
eighth/ninth source relation also retained.

Neither the all-zero coefficient alternative nor the discrete nonzero
two-root alternative is excluded. There is no new source-specific opposite
sign, nullity or bound. The precise signed quantities that remain are
statement (10), B_2+K_2-3omega^2 a, and mathcal V_e. Their complete formulas
use the original q_i and fixed p; no free density stands in for them.

Novelty/overlap is limited explicitly: the nested cosine remainder and
A05 logarithm are older calculations. A08 reconstructs the nonnested
complete measure and evaluates the additional polarized nonlinear source;
it does not claim another discovery of those older identities. The native
accepted finite certificate was neither regenerated nor resubmitted.

Route worth continuing: **uncertain**, with **no** recommendation to repeat
the same positivity, entire-test or cutoff manipulation. A useful next
step needs an independently derived original-source restriction on the
displayed signed quantities. This calculation does not refute existence
of such a restriction. General N/X/CB/SC remain OPEN.

Complete bodies: STATEMENT.md, PROOF.md, SOURCE_COMPARISON.md;
definitions: ACCEPTED_SOURCE_INTERFACE.md; limitations: FAILED_TESTS.md;
dependency/exposure ledger: SOURCE_READINGS.md. WHOLE.md is their full
concatenation with this result, and CONTENTS.sha256 binds the saved bytes.
The whole GM receipt/readback is in GM_RECORD.json. The required native
worker report is written separately under worker_report/stage11r2a/.

No native verification, independent review or formalization is claimed.
This local return is not whole-stage closure and does not change the Goal.

# A09 exact direct dependencies

The five direct predecessor IDs are:
edce6d1507222d53, 4cd51a75ed22d09d, e134fee5ad2d6fa8,
ca96da6a801f83a9, 19b5305b7bbd1e8b.

1. edce6d1507222d53: statement part 1 and proof Sections 0--2 supply own-wall smoothness, the full own-fluid and own-material layer representation, distributional zero extension, and equality only on E. No rotational or special circular-collar conclusion is used.
2. 4cd51a75ed22d09d: statement part 6 and proof Section 7 supply compact relative H^1 support and the decomposition including every hidden common-fluid component. Its modulation, spectral, and special-collar conclusions are not used.
3. e134fee5ad2d6fa8: statement (A)--(B), proof Section 1 and Sections 4--5 supply lawful common one-sided jets and the finite distinct actual real-phase entrance. Coordinate names are translated through the accepted ca96/19b convention; no analytic material extension is asserted.
4. ca96da6a801f83a9: the complete source companion, especially (S2), supplies both first odd conormal coefficients, area/orientation conventions and retained actual phases. All forced tails stay in the smooth Taylor remainders. Its nonzero-P exclusion is already accepted and is not regenerated.
5. 19b5305b7bbd1e8b: the full statement and complete source consumer supply the exact P-zero definitions, periodic based primitives, all prior constants/descendants, Delta=0 and both surviving source restrictions. The complete statement is carried literally in this package. The 323,193-byte proof was acquired as a native field; its raw coefficient certificate was not reread or regenerated.

Current native fact_get(with_proof=true) succeeded for all six inputs including a47. Native response objects and extracted exact statement/proof strings are saved in dependencies/. fact_search preceded the review. Complete statements of edce, 4cd, e134, ca96, and 19b were read. Actual proof reading was edce lines 1--366; 4cd 523--599; e134 91--119, 253--405 and 499--end; ca96 586--790; 19b 471--514 and 539--844. The accepted source-consumer reading includes all its source rows, not a preview.

a47c11bc04d476f2 is METHOD GUIDANCE ONLY, not a direct dependency. Its nested hypotheses are not imposed on the original general pair, and no conclusion of that nested theorem is used as a premise. The present complete proof reconstructs the regularization, critical-set and wall arguments. Its full native object was acquired; no claim of a fresh full proof reading is made. Older A08 reading claims stay historical.

The quoted 19b source interface contains its own predecessor citations; those are its existing verified ancestral edges, not new direct uses or new claims to reread their algebra. A05, MAIN29, the old nested source comparison, and sub54's opinion are unverified awareness only. MAIN33 is excluded from this review.

The original selected five facts were retrieved from the native graph, not inferred accepted from global memory. Native success is a current reading; the checker's earlier failed reads/fallback are separately preserved and are not relabelled as current calls.

# A09 original-source audit and applicability

This audit is part of the complete submitted proof. The primary references below are retained even when an analytic assertion enters through an accepted predecessor. Exact source records are saved under sources/. Earlier author/checker claims of reading are not this round's reading.

## Compact Riesz representation: direct input

Terence Tao, 245B Notes 12: Continuous functions on locally compact Hausdorff spaces, 2 March 2009, Definition 8, Theorem 24 and Section 2 compact-case proof. Source:
https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/

Used statement: if K is compact metric and I:C(K;R)->R is positive and linear, a unique finite positive Radon measure represents I. Here Radon means finite on compact sets and inner/outer Borel regular. K is a fixed closed Euclidean ball containing all supports. The uniform mass estimate extends the smooth-test limit by uniform approximation; positivity and linearity survive. Uniqueness and that same estimate give the full continuous-test limit. This pays the exact hypotheses; no monotonicity of regularized densities is assumed.

Definition 8, the theorem, uniqueness and the complete compact-case proof were read from the original page in this round. The arXiv search returned 1510.06386 Theorem 3 and 1908.03774 Theorem 3.15; those are search hits, not cited dependencies or read papers. The lecture notes have no arXiv ID attributed here.

## Exterior source representation: inherited via edce and e134

S. N. Chandler-Wilde, I. G. Graham, S. Langdon, E. A. Spence, Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering, Acta Numerica 21 (2012), 89--305; DOI 10.1017/S0962492912000037.
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf

For a bounded Lipschitz material with connected Lipschitz exterior, (2.12)/Theorem 2.10 give the unique outgoing locally-H^1 exterior Helmholtz solution for complete H^(1/2) Dirichlet data. Theorems 2.20--2.21 give S(partial_n u)-D(trace u)=u in material/zero outside, and D(trace u)-S(partial_n u)=u outside/zero in material. Here n points from material into fluid and S,D use Phi=exp(ik|x-y|)/(4pi|x-y|) and its n_y derivative. Sommerfeld is partial_r u-iku=o(r^-1), uniformly. Lemmas 2.5--2.7 give the smooth far field and zero-far-field uniqueness.

Locations: (1.2) printed p.92; (2.9), pp.104--105; Lemmas 2.5--2.7 and Theorem 2.10, pp.105--106; Theorems 2.20--2.21, pp.116--117; existence argument Theorem 2.27/Corollary 2.28(i), pp.126--127. A09 read the original local paper text at lines 150--215, 730--860, 1295--1345, 1742--1804 and 8998--9026. The last passage defines domain as connected. Its PDF was hashed, not newly visually read. The source hypotheses hold for each original smooth complete wall and connected own exterior, never for a fictitious common wall. FF4 is 4pi times the paper's far-field coefficient. No real-frequency interior inverse is used.

## Analyticity and boundary regularity: inherited via edce/e134

John K. Hunter, Notes on Partial Differential Equations, revised 18 June 2014 (title page checked).
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf

Theorem 2.10 and Corollary 2.11, printed pp.24--25: C^2 harmonic functions are real analytic; equal full jets on a connected open set imply equality. The lift exp(kt)u(x) applies this to Helmholtz components in actual connected fluid only.

Theorems 4.28, 4.30--4.31, printed pp.114--116, with (4.34)--(4.35), pp.110--111: for uniformly elliptic divergence-form coefficients of class C^(j+1), an H_0^1 weak solution on a bounded C^(j+2) open set with H^j right side lies in H^(j+2), with an estimate including its L^2 norm; the interior analogue is local. The actual leading matrix is Id. Cutoff truncation near the original zero wall and bootstrap give own-wall smoothness, without a nonresonance hypothesis.

A09 read those statements, the analyticity/open-and-closed proof, and boundary flattening/tangential/normal derivative argument in the original PDF text. No full-book or ancestral textbook reading is claimed.

## Scope and access limits

The literature theorem query for the PDE sources returned unrelated regularity papers; no theorem from those hits is used. The exact primary references above provide the grounding. No arXiv identifier is fabricated for them. The compact Riesz theorem is the only newly imported functional-analytic theorem. Interior finite boundary order is supplied by the accepted internal proof of e134, whose Section 5 was read, not by an unlisted external unique-continuation theorem.

The saved local CWGLS PDF SHA256 is bacd7d051e87345c6a5f84da0956976417b857fbe82fa388f0bc2766a56e3d32; text SHA256 is d58b630a3207385f4d410eb1a54a3f120129f0f87747b531ec128b1ca7d7d1c8. Hunter was read through web-returned text, with no new local-PDF acquisition claim. Tao was read from the original web page. All web returns and theorem searches are archived. The checker source audit's p.90 location for CWGLS (1.2) is corrected here to the actual displayed p.92; this is a bibliographic correction only.

No Kato, coarea, finite-perimeter or BV-chain theorem is imported. The withdrawn Liu arXiv:1610.03237v8 warning was checked in expert guidance; v7 is not used as a uniqueness dependency. No statement in this object relies on it.
