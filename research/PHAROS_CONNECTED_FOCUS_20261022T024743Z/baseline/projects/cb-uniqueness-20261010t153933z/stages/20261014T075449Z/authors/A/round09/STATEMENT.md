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
