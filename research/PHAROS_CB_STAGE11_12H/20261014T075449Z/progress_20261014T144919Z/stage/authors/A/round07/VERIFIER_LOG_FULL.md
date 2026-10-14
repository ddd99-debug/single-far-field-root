started_at_utc: 2026-10-14T14:13:41.811201+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a13ac3-0a04-7641-9f89-5ecbf214a380
--------
user
Run_id: 20261014T141341Z_88d853339ae1. Statement: # Complete third-period remainder and original two-origin source restriction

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
. Proof:
# The complete parameter remainder: finite generation and periodic primitive

PHAROS, stage 20261014T075449Z, author A round06. AUTHOR_UNVERIFIED.
This is one continuous candidate proof. Its statement is STATEMENT.md;
its complete source consumer is SOURCE_COMPARISON.md. The whole assembly
also includes the independently generated expanded coefficient certificate,
the exact residuals, and the full local primitive T0. No new fact is cited.

Accepted mathematical inputs are 49bf9327e2f93d1d (complete second row),
ca96da6a801f83a9 (complete second-period collapse and signed source),
aa913544e84338bb (complete third transport and both constant responses),
e134fee5ad2d6fa8 and 2c98210dc59fde04 (actual two-phase entrance).
The old A07 and its nonauthor audit are development material only. This
round does not import an external theorem or use a numerical sample.

## 1. Accepted full recurrence and legitimate calculation gauges

Use all definitions and hypotheses of STATEMENT.md. Put
rho=xX+yY, D=partial_s-tau(-Y partial_X+X partial_Y), beta=D rho.
The accepted positive real conjugation W=(1-rho)^(1/2)U has operator

    Lcal=Delta_perp+D((1-rho)^-2 D)+k^2+Kc/[4(1-rho)^2]
                  +(D beta)/[2(1-rho)^3]+5beta^2/[4(1-rho)^4].  (1.1)

Its complete degree-raising pieces are exactly the Qhat_j in the
statement. Expanding the three powers of 1-rho gives their coefficients
(j+1), j(j+1), (j+1)/4, j(j+1)/4, 5j(j-1)(j+1)/24. Ordered products
retain every mixed derivative. The finite harmonic inverse has divisor
(r-q)(2n+r+q), since a degree-n+r tag-q mode has complex exponents
n+(r+q)/2 and (r-q)/2. Expanding its values at (t,f_1) and (-f_2,t)
gives the two wall sums in the statement. Thus the calculation uses the
entire accepted row, not a mode selection within that row.

In the based interval convention A_j T_j=1 and

    T_j A_j H=H-w^-j H(0).                                 (1.2)

To prove this, differentiate w^j H; its derivative is rho_j A_j H.
Consequently the unique missing term is exactly its basepoint value.
There is a homogeneous kernel span{w^-j}; it is not removed.

Before choosing gauges the normalized first and second states are

    Z1(C)=Cw^-1-(n+3)/(n+2)T_1 E1,
    Z2(C,C4)=C4w^-2-(n+5)/(n+4)T_2 E2(C).                  (1.3)

The accepted first primitive and (1.2) give the displayed Z1 in the
statement on choosing C=-n^2(n+3)Lambda(0)/(n+2)-nV(0)/(n+2).
This includes the full I,J,V functions, not just their periods.

By aa913544e84338bb the complete propagated changes are

    Delta_C E2=eta w^-1 E_(n+2)^(1),
    Delta_C Z2=eta z_(n+2)(0)/h_n,
    Delta_C E3=eta w^-1 E_(n+2)^(2)(0),
    Delta_C4 E3=eta w^-2 E_(n+4)^(1).                    (1.4)

The changes of G are eta(n+6)D_(n+2)/[n(n+7)] and
eta(n+6)O_(n+4)^(1)/[n(n+7)], respectively. Both vanish on D0/P=0.
The notation D_j and O_j^(1) is precisely that fact's full second and
first periods. Hence parameter-dependent old constants may be used for
this scalar calculation. The actual fields retain their own constants;
we do not change their incident wave, phases, or higher coefficients.

Write g_j=[n^j]E2 at infinity. The accepted full second calculation gives

    g6=g5=0, g4=-A2(H4/24),
    g3=A2(-I Lambda-5H4/24+aev).                         (1.5)

Here and below (1.5)'s third identity uses the complete source A1I=Q.
With C4 from the statement, (1.2) yields

    Z2=n^4 H4/24+n^3(I Lambda+H4/4-aev)
                     +n^2 K2+n K1+K0+n^-1 Kminus1+O(n^-2),
    A2 K2=-g2-g3+4g4=:F2,
    A2 K1=-g1-g2+4g3-16g4=:F1.                         (1.6)

The factor expanded here is -(n+5)/(n+4)=-1-1/n+4/n^2-16/n^3+...
K2,K1,K0,Kminus1 are coefficients of the ENTIRE state (1.3). They
are not independent inverse choices. In this gauge K2(0)=K1(0)=0;
neither this observation nor the gauge permits deleting their forcing.

All these coefficients are periodic, with every derivative. Indeed the
complete interval sources are rational in n with fixed denominators.
Their zero periods hold at every positive even n on D0/P=0. Clearing
those denominators shows that all endpoint differences vanish as
rational identities. The same holds after each s derivative. In
particular the Laurent coefficients at infinity are periodic.

## 2. Small origins, all parameter poles, and Green reflection

For an actual positive even n, two tags giving opposite frequencies
represent the same cosine and opposite sine. Their transverse divisors
are both (n+r)^2-(n+q)^2. Their polynomial extensions, longitudinal
derivatives, and wall substitutions therefore combine consistently.
A zero sine is identically zero. At n=2,r=7 the tags -5 and 1 give
frequencies -3 and 3 and the same divisor 72. More generally all
particular exponents n+(r+q)/2 are at least n+1, and (r-q)/2>=1.
No division or reconstruction assumes n>2. At negative ODD pole tags
we use rational coefficient extraction, not an extra wall equation.

For the denominator audit put a_j=n+j, unrelated to the wall function a.
Each particular inverse introduces only a_((r+q)/2), and differentiation
or T_j integration adds no parameter factor. Using tag support gives
the following whole particular denominators, in increasing-tag order:

    r=2: a1;
    r=3: a1, a2;
    r=4: a1, a1a2, a1a2a3;
    r=5: a1, a1a2, a1a2a3, a1a2a4.                    (2.1)

Before Z2 is restored the harmonic bounds are a1a2, a1a2,
a1a2a3, a1a2a3a4. At each tag the incoming factors in (2.1) exclude
the newly introduced factor: a contribution from a lower harmonic
can move upward by at most the degree of its transverse multiplier.
This proves the indicated simple, rather than repeated, pole bounds.

The only a4 candidate in the degree-six wall load is the first shift
of the degree-five particular together with its forced odd harmonic.
The derivative multiplier is

    (n+q)-(n+5)sin(5pi/2)sin(qpi/2).

Dividing it by (5-q)(2n+5+q), at q=-3,-1,1,3, gives respectively
-1/(2a1), 1/6, -1/(2a3), 1/2. Thus a4 cancels pointwise there.
The final projected bulk introduces only a1,a3,a5. Consequently

    den(E2) divides a1a2a3a5,
    den(Z2) divides a1a2a3a4.                            (2.2)

The a5 cancels against the numerator n+5 in (1.3). The polynomial
basepoint gauge creates no pole. The extra degree-five response to
Z2 is -(n+4)Z2(a,e), so its possible a4 also cancels in that response.
Rebuilding the complete last two rows gives

    r=6: a1, a1a2, a1a2a3, a1a2a3a4, a1a2a3a4a5;
    r=7: a1, a1a2, a1a2a3, a1a2a3a4,
                                      a1a2a3a4a5, a1a2a3a4a6.

Their harmonic bounds are a1...a5 and a1...a6. The degree-seven
first-shift factors, after combining its full odd correction, are
-1/(2a1),1/10,-1/(2a3),1/6,-1/(2a5),1/2.
They cancel the final a6. The four final bulk tags have incoming
denominators 1,a1a2,a1a2a3a4,a1a2a3a4a5 and introduce a1,a3,a5,a7.
Therefore, for the COMPLETE local source,

    Dstar(n)E3(n) is polynomial,
    Dstar=(n+1)(n+2)(n+3)(n+4)(n+5)(n+7),               (2.3)

with only simple possible poles. At n=0 the combined leading sine
H0 is zero and both gauges vanish. Every inverse is regular. Induction
in the full polynomial recursion gives zero combined sections and
E3(0)=0. Hence division by n introduces no further pole.

We next prove the period reflection, retaining the whole operator and
moving walls. For positive even n put t=-n-8 and construct the two
finite columns A,B through relative degree seven. The negative column
is a finite Laurent test on r>0. The lower equations and both wall
conditions hold there: they are rational identities in the parameter,
valid on all positive even parameters, and hence after denominators
are cleared. Every old forced state is periodic on D0/P=0.

For h=1-rho and vector v0=(1,tau Y,-tau X), the complete product rule is

    B Lcal A-A Lcal B=div Jgreen,
    Jgreen=B grad_perp A-A grad_perp B
                       +v0 h^-2(B D A-A D B).             (2.4)

The scalar potentials cancel in (2.4) but were retained when forming
both columns. Integrate over the actual annular sector between the
two original moving wall graphs and over the whole s-circle. Take
the coefficient of r^-1 in the radial integrand. A radial derivative
has zero residue; the s derivative integrates to zero. Derivatives
of the angular endpoints are exactly the moving-wall conormal terms.
The s-current residue uses only total relative advance six, so it is
a finite periodic expression including all old states.

Let S_(n,i),S_(t,i) be the first unused wall coefficients. The lateral
residue is

    t h_t(S_(n,1)-sigma_t S_(n,2))
                   -n h_n(S_(t,1)-sigma_n S_(t,2)),

where sigma_j=(-1)^(j/2). No other lateral term has that degree:
lower wall values are zero, normal/measure corrections raise the
degree, and the D conormal term is at least two degrees higher.
The first unused volume sources pair with the opposite leading sines;
sin(t theta)=-sin((n+8)theta) and conversely. Combining volume and
wall terms gives

    integral_0^L (h_t R_n-h_n R_t) ds=0,
    R_n=(n+8)h_n E3(n), R_t=(t+8)h_t E3(t).               (2.5)

Since h_n h_t=tau(0)rho_3 and n+8=-t, t+8=-n, (2.5) is
nt tau(0)[G(t)-G(n)]=0. This factor is nonzero. Thus

    G(n)=G(-n-8).                                        (2.6)

Clearing the finite denominator extends (2.6) to the rational family.
The unpaired possible pole -2 must disappear, since its reflection
-6 is regular. The simple central pole -4 must disappear since
reflection reverses its residue. Writing z=(n+4)^2, we obtain

    G(n)=Pstar(z)+C9/(z-9)+C1/(z-1),                     (2.7)

where Pstar is a real polynomial. All possible lower rational terms
have been covered by this argument; no Taylor truncation establishes
(2.7) on its own.

## 3. Independent generation of the entire needed coefficients

The exact coefficient ring is the rational differential-polynomial
ring in the jets of a,e,c,g,d1,d2, the sixth through ninth wall
coefficients, l,u,v,x,y,I,J,V and K2,K1,K0,Kminus1, together with
tau,k^2. The derivation sends each jet to the next, k^2 to zero, and
tau to -2l tau. The raw generation does NOT impose A1I=Q, A1J=R
or any source sign. V and all its derivatives are initially retained
as independent symbols, and every mixed longitudinal derivative is
generated by the product rule.

Here is a finite coefficient prescription sufficient to reproduce
every entry of the attached expanded certificate. In relative degree
r retain parameter powers p>=r-5. Expand the inverse by

    1/[(r-q)(2n+r+q)]
       =sum_(j>=0) (-1)^j(r+q)^j/[(r-q)2^(j+1)n^(j+1)],   (3.1)

through the retained cutoff, and use the full falling-factorial wall
polynomials. If [n^p]V_r at a fixed tag is (C_p,S_p), the corresponding
coefficient of T V_r is

    (C_p'+(l-u)C_p-q tau S_p-uC_(p-1)-tau S_(p-1),
     S_p'+(l-u)S_p+q tau C_p-uS_(p-1)+tau C_(p-1)).        (3.2)

Ordinary finite convolution gives every product in Qhat and every
wall coefficient. Equations (3.1),(3.2), the two multiplication maps,
the finite composition sum, and the two harmonic corrections specify
each rational number in the certificate without a numerical choice
of geometry or parameter. This is an explicit coefficient recurrence.

The cutoff is exact, not an asymptotic approximation to the result.
For a term n^p at relative degree r call r-p its deficit. A wall shift
of advance h raises the n power by at most h, so it cannot reduce
the deficit. A Qhat source followed by a particular inverse raises
n degree by at most one and transverse degree by at least two; it
also cannot reduce the deficit. A final projected bulk term has the
same property. Derivatives do not raise n degree. Thus a discarded
deficit greater than five never contributes to g1 at degree six or
e3 at degree eight, or to any of their higher coefficients.

The first state required by this argument is EXACTLY

    Z1=-Lambda n^2-(Lambda+I)n+(2Lambda-I-V)
       +(-4Lambda+2I-2J+2V)n^-1
       +(8Lambda-4I+6J-4V)n^-2
       +(-16Lambda+8I-14J+8V)n^-3+O(n^-4).              (3.3)

For the second state we retain every term shown in (1.6), including
K0 and Kminus1 and their derivatives. The next terms have deficit
at least six. All wall coefficients through nine are inserted in
the wall compositions before the cutoff is taken.

The new generator stage11r2a_a06_generate.py implements precisely
(3.1)--(3.3) and the accepted full maps. It reads NO sealed coefficient
table and no prior generation program. Its new output prints separate
wall, bulk and combined coefficients for all g6,...,g1 and e8,...,e3.
The raw term counts of the combined polynomials are

    g6,g5,g4,g3,g2,g1: 0,0,7,45,227,612;
    e8,e7,e6,e5,e4,e3: 0,0,10,56,284,1432.              (3.4)

Counts are an inventory, not a proof. The actual expanded expressions,
coefficient recurrence, and exact subtractions are included in the
whole assembly. The second new script parses the old tables only
AFTER the independent generation and subtracts them as comparison
targets. It also evaluates the full primitive residuals, rather than
only the groups already paid by the earlier audit.

All combined generation differences and all complete old raw sums
are zero. There is one exact correction to the two separate raw
third-source coefficients at power three:

    [n^3](U_(1,8)-U_(2,8))
        =W3_old+ae(u^2-tau^2)K0/2,
    [n^3](complete projected bulk)
        =B3_old-ae(u^2-tau^2)K0/2.                       (3.5)

The original W3_old,B3_old omitted this O(1) second-state contribution.
It is not a nonzero remainder in E3: the two terms cancel exactly.
The full new raw tables retain them. No Kminus1 or derivative of
either discarded-size state survives in the combined e8,...,e3.
Equation (3.5), not setting K0 to zero, repairs the raw certificate.
The old second-table heading also means U_(1,6)+U_(2,6).

There is also a structural check on the whole small-state tail. For
an n-independent function Z let B32(n)Z denote the complete third-row
change caused by adding Z at relative degree four, with every later
response rebuilt. Derivatives of Z first occur in the degree-two
particular at parameter order zero, so they reach at most order n^2
after its two remaining wall advances. In the next particular and
the final bulk the same count gives at most n^2. Thus the possible
n^4,n^3 coefficients of B32 are multiplication operators. Evaluate
them on Z=w^-2. This gives the entire first-row column of origin
N=n+4, with leading amplitude h_N. Differentiating the accepted
complete first primitive gives

    E1(N)=N^2 A1Lambda+NQ+2NR/[(N+1)(N+3)]+N A1V/(N+3).

It is O(N^2). Since w^-2 never vanishes, both multiplication
coefficients vanish. Therefore B32(n)Z=O(n^2) for every smooth Z,
and the entire O(1) part of Z2 cannot change e3. The explicit
cancellation (3.5) pays this fact separately in the raw columns.

Here is the complete residual scope paid by the coefficient certificate:

* all coefficients g6,...,g1 and e8,...,e3 generated from the full maps;
* all separate wall/bulk columns, with (3.5) at the two affected entries;
* the full sums W3+B3=e3 and W5+B5=e5, and the redundant power-four sum;
* the entire K1,K2 grouping, the entire Gaux reduction, FI, and FC below.

The statement is a differential-polynomial identity. To see why it
applies to arbitrary smooth data, evaluate each finite jet symbol at
an arbitrary point of the smooth circle. Product and derivative rules
commute with that evaluation. In the reduction below localize the ring
at tau, which is permitted because tau is nowhere zero. Substituting
the actual ODEs for I,J,K1,K2 is then a homomorphism into smooth
functions. No free prescription of physical jets, sampling density,
analyticity, or numerical interpolation is used. The software return
status alone is not a mathematical premise or native acceptance.

## 4. All high coefficients and the full e3 primitive

Put H6=a^6-15a^4e^2+15a^2e^4-e^6. The independently generated
complete high sums give

    e8=e7=0,
    e6=A3(H6/720),
    e5=A3(7H6/360+I H4/24-ae(a^2-e^2)v/6)
                           -(5a^4/24)(A1I-Q).            (4.1)

These are equalities before integration. The two power-seven columns
are opposite ae(a^2-3e^2)(3a^2-e^2)(u^2-tau^2)/720.
At power six their sum is tau(H6'+6uH6)/720. At power five
the I' and I coefficients in the sum are respectively
tau(H4-5a^4)/24 and tau(H4'+6uH4-10ua^4)/24; its remaining part is

    7tau(H6'+6uH6)/360
      -(tau/6)[(ae(a^2-e^2)v)'+6uae(a^2-e^2)v]+5a^4Q/24.

This accounts for the complete fifth-wall difference and all of B in
(4.1), rather than treating the inverse source as zero. The attached
raw columns pay the remaining finite expansion coefficient by coefficient.

For the last coefficient define

    H=6a^2-e^2+(u^2-tau^2)/4,
    SJ=-(5a^4-6a^2e^2+5e^4)/12,
    SI=-133(a^4+e^4)/12+23a^2e^2/2-6aev-Lambda V,
    Tlocal=T0+[(11/2)SJ-aev]V,
    Pk=Lambda K1+(I+8Lambda)K2.                         (4.2)

T0 is the entire local polynomial printed in Appendix A below.
All of its fourth/fifth
wall coefficients, derivatives, and curvature terms are retained.
Let e3^0 be the coefficient obtained by setting K1,K2 and their
derivatives to zero in the generated e3, with all other sources kept.
Its complete K1 and K2 dependence is

    e3=e3^0+A3(Pk)+(a^2/2)A2 K1+(H-I)A2 K2.             (4.3)

For example the K1' and K2' coefficients are
tau(a^2-e^2/2) and tau[10a^2-5e^2+(u^2-tau^2)/4].
The undifferentiated K2 term includes the full Q. The first identity
A1I=Q is used in (4.3); none of K2's forcing or kernel is discarded.

With the FULL F1,F2 of (1.6), including the seventh-wall part of g1,
put Gaux=e3^0+(a^2/2)F1+(H-I)F2. The exact remaining identities are

    Gaux-A3(-I^3/3-6Lambda I^2+SJ J)=I FI+FC,
    FI=A2 SI,
    FC=SI Q+A3 Tlocal.                                  (4.4)

All three are full identities, not statements modulo a period. Their
expanded FI and FC, and the complete zero residuals, are included in
the whole assembly. The substitutions are precisely

    tau'=-2l tau, I'=Q/tau-2uI,
    I''=[Q'+(2l-2u)Q]/tau+(4u^2-2u')I,
    J'=R/tau-2uJ,
    V'=(the full displayed formula for V)'.              (4.5)

To organize the check of (4.4), its I^2 coefficient is -Q-6A1Lambda,
and its J coefficient is A2SJ. Differentiating -I^3/3-6Lambda I^2
and SJ J accounts for these complete coefficients and their source
remainders. The remaining I coefficient is A2SI and the remaining
constant is SI Q+A3Tlocal, including all lower-derivative local terms.
The full coefficient certificate tests these latter terms too.

Several whole-source groups make the cancellations particularly
transparent. The explicit sixth/seventh part of e3 is
2a^2e f_(1,6)-2a^3 f_(2,6)+(a^2/2)(f_(1,7)+f_(2,7)); it cancels
the corresponding part of (a^2/2)g1. It remains present in F1, not
silently absent from the actual equation for K1. The fifth-wall part
of FC, writing D5=d1-d2,S5=d1+d2, is exactly

    SI D5-(tau/2)[(ae)'+6uae]S5-(tau ae/2)S5'.            (4.6)

It is the fifth-wall part of SIQ+A3Tlocal because T0 contains
-ae S5/2. The entire fourth-wall part is

    c[2e SI+tau(Cc'+6uCc)]+tau Cc c'
      +g[2a SI+tau(Cg'+6uCg)]+tau Cg g',
    Cc=11a^3/3-ae^2+ev, Cg=a^2e-av-11e^3/3.             (4.7)

The source-quadratic group in e3 is (2ac+eg)(2ag+2ec+D5);
it cancels the opposite group from I' substitution. The complete k^2
terms cancel after J' substitution using [k^2]R=v/2-ae. Equations
(4.6),(4.7) and these cancellations do not replace the other groups:
the finite polynomial identities (4.4) include every one of them.

Now A3(I SI)=I A2SI+SI A1I. Insert (1.6) and (4.4) in (4.3) to obtain

    e3=A3 Phi,
    Phi=Lambda K1+(I+8Lambda)K2-I^3/3-6Lambda I^2
                            +SJ J+SI I+Tlocal.            (4.8)

The full residual of (4.8), generated independently rather than
starting from a claimed e3 output, is the zero polynomial after the
actual state equations. The omitted-size states have already canceled
in (3.5). Every function in Phi is smooth periodic. Therefore

    rho_3 e3=(w^3 Phi)',
    integral_0^L rho_3 e3=[w^3 Phi]_0^L=0.               (4.9)

No Laurent inverse in s, false inverse uniqueness, or dropped endpoint
term is used in this conclusion.

## 5. The entire rational function and the exact remainder

The gauges and finite maps give V_r=O(n^r), E3=O(n^8). By (4.1)
E3=O(n^6); (2.7)'s polynomial part therefore has degree at most four
in n. The e6 and e5 terms have zero complete periods, the former and
latter by (4.1), A1I=Q, and periodicity. Reflection then leaves at most
a quadratic polynomial A(n+4)^2+C0, where

    A=integral rho_3 e3,
    C0=integral rho_3(e1-16e3).                          (5.1)

This is an identity for the WHOLE rational function, since its poles
and all possible polynomial degrees were established in Section 2.
Equation (4.9) makes A zero. Hence for the complete finite prescription

    Delta(n)=0,
    G(n)=C0+C9/[(n+1)(n+7)]+C1/[(n+3)(n+5)],
    C0=integral rho_3 e1.                               (5.2)

The parameter values in (5.2) are unrestricted except at its possible
poles, with ordinary removable values where a residue vanishes. It
is not an instance table or a highest-coefficient conclusion.

For comparison with the sealed prescription let
L(n;s)=Dstar(n)E3(n;s). Its residue normalization is

    C9=-(1/24)integral rho_3 L(-1;s),
    C1=-(1/24)integral rho_3 L(-3;s).                    (5.3)

Indeed Dstar'(-1)=144, Dstar'(-3)=16, the factors from 1/n are -1
and -1/3, and the two fraction residues are 1/6 and 1/2. This also
checks the normalizations used in the actual-source consumer.

## 6. Actual two-origin consumer and remaining source question

Facts e134fee5ad2d6fa8 and 2c98210dc59fde04 supply two independent
real phases of the actual prescribed-plane response and finite
transverse orders. At each fixed order the real periodic leading
kernel has dimension one, spanned by h_n. Constant elimination of
their leading coefficients therefore supplies distinct positive even
origins n<m. All statements concern original fluid-side jets at the
exposed loop; fields in hidden common fluid are not identified.

Each phase retains its own old constants and its complete last forced
state. Fact aa913544e84338bb gives its necessary third period
K_n=n(n+7)G(n)/(n+6)=0. The factors are nonzero, and (1.4) removes
dependence of this scalar on both actual old constants. Thus

    G(n)=G(m)=0.                                        (6.1)

Write z_j=(j+4)^2 and D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1).
All these denominators are positive, and z_m-z_n>0. Subtracting
(5.2) at the two origins, then substituting back, gives without
dividing by a source coefficient

    D9 C1+D1 C9=0, D9 C0-8C9=0.                        (6.2)

If C9=0 then C1=C0=0. Conversely if any one of C0,C1,C9 vanishes,
(6.2) forces all three to vanish. If they do not vanish, C0 and C9
have the same sign, C1 has the opposite sign, and

    -C1/C9=(1+8/(z_n-9))(1+8/(z_m-9)).                 (6.3)

The two factors exceed one and strictly decrease as their even origin
increases. Among distinct positive even origins the largest product
is (35/27)(63/55)=49/33, attained only at 2,4. The lower endpoint one
is not attained. This proves all alternatives in the statement.
It also retains the discrete, rather than continuous, allowable ratio.

SOURCE_COMPARISON.md derives (6.2) in the original complete residue
variables, with the full R_nm+p_nm and the eighth/ninth source. Its
weighted-lower-period test gives an explicit retained signed primitive,
not a sign. Thus the all-zero branch has not been excluded. The first
remaining physical arrow is a new actual-source relation that forbids
the simultaneous full scalar equations in that file. It is not another
unpaid coefficient-generation identity in the present candidate.

## Appendix A. Entire local T0

Here a1=a',a2=a'',e1=e',e2=e'',u1=u',x1=x',y1=y'. The symbols
d1,d2 remain the original fifth wall coefficients.

    T0 = -551*a^6/180 + 67*a^4*e^2/12 + a^4*l*u/6 - 11*a^4*tau^2/12 - 5*a^4*u^2/6 + a^4*u1/12
       + a^3*a1*l/6 - 5*a^3*a1*u/3 + a^3*a2/12 + 11*a^3*c/3 - 5*a^3*e*tau*u/12 + 37*a^3*e*v/6 - 5*a^3*e1*tau/3
       - a^3*l*u*y/12 - 11*a^3*tau^2*y/24 - 21*a^3*tau*u*x/8 + a^3*tau*x1/8 + 5*a^3*u^2*y/12 - a^3*u*y1/24 - a^3*u1*y/24
       + a^2*a1*e*tau/2 - 67*a^2*e^4/12 - a^2*e*e1*u/2 + a^2*e*g + a^2*e*tau^2*x/4 - 3*a^2*e*tau*u*y/4 - a^2*tau*u*v/2 + a^2*v^2
       + a*a1*e^2*u/2 - a*a1*e*tau*y/4 + a*a1*e*u*x/4 - a*a1*tau*v/2 - a*c*e^2 - a*d1*e/2 - a*d2*e/2
       - 5*a*e^3*tau*u/12 - 37*a*e^3*v/6 + a*e^2*e1*tau/2 + a*e^2*tau^2*y/4 + 3*a*e^2*tau*u*x/4 + a*e*e1*tau*x/4 + a*e*e1*u*y/4
       + a*e*l*tau^3/4 - a*e*l*tau*u^2/4 - a*e*tau^3*u/8 + a*e*tau*u^3/8 + a*e*tau*u*u1/4 + 3*a*e*tau*u*x^2/8 + 3*a*e*tau*u*y^2/8
       + a*e1*u*v/2 - a*g*v - a*tau^2*v*x/8 + 3*a*tau*u*v*y/4 + a*u^2*v*x/8 - 5*a1*e^3*tau/3 - a1*e*u*v/2 + c*e*v
       + 551*e^6/180 - e^4*l*u/6 + 11*e^4*tau^2/12 + 5*e^4*u^2/6 - e^4*u1/12 - e^3*e1*l/6 + 5*e^3*e1*u/3 - e^3*e2/12 - 11*e^3*g/3
       - e^3*l*u*x/12 - 11*e^3*tau^2*x/24 + 21*e^3*tau*u*y/8 - e^3*tau*y1/8 + 5*e^3*u^2*x/12 - e^3*u*x1/24 - e^3*u1*x/24
       - e^2*tau*u*v/2 - e^2*v^2 - e*e1*tau*v/2 - e*tau^2*v*y/8 - 3*e*tau*u*v*x/4 + e*u^2*v*y/8.

The additional appendices below carry the complete source comparison,
independently generated raw coefficient certificate, full FI/FC
polynomials and exact residual record. All are parts of this same
author proof; no isolated formula is promoted to an accepted fact.


# Appendix B. Complete original-source comparison

# Actual two-origin consumer with every original residue source

PHAROS. AUTHOR_UNVERIFIED, one component of the A06 whole proof.
Use the complete original geometry, weights, primitive operators and
finite arrays defined in STATEMENT.md. G is the FULL third period,
not a selected contribution. The new whole derivation gives Delta=0;
its native status remains unverified. No wall or physical source is
varied in the following coefficient extractions.

## 1. Complete residue definitions, including both fifth-wall channels

The full Q=d1-d2+B, R, V, I=T1Q, J=T1R and Vstar are those in the
statement. Define I_R=wJ, so I_R'=rho_1 R and I_R(0)=I_R(L)=0.
At the algebraic parameter n=-3 set L_s=partial_s+l+2u and

    Vlead: tag0=(0,1),
    V1: tag1=(3a,3e),
    V2: tag0=(3tau u/2,M/8), tag2=(3(2ae-v),3(J-V)),
    M=Vstar-8tau^2+4lu+4u^2+2u'.

These are the regular full input arrays before the first -3 pole.
Their signs can also be checked directly from
c20=-n tau u/2 and c22=nv+n(n+1)ae. Put

    (Pc,Ps)=-(1/4)[Qhat_0 V2+Qhat_1 V1+Qhat_2 Vlead]_(tag2,n=-3),
    R2=Res_(n=-3)E2,
    K=-2T_2 R2,
    R3=Res_(n=-3)E3,
    S5=d1+d2, D5=d1-d2,
    H3=R3+Ps S5-K D5.                                  (1.1)

All operations in (1.1) are from the complete fixed recurrence. In
particular R2 is obtained with the degree-four top sine zero, and
R3 is obtained after propagating the whole second-state residue K
through every intervening row. The full second-period collapse in
fact ca96da6a801f83a9 has no pole at -3, so integral rho_2 R2=0.
Thus K is periodic and A2K=-2R2, with its based representative and
homogeneous kernel retained. Equation (1.1) is a finite definition
of H3; it is not a label for an unspecified discarded term.

Only Qhat_0 on the tag2 sine in V2 contains J. Put Wc=2ae-v and
Dloc=[Qhat_1 V1+Qhat_2 Vlead]^s_(tag2,n=-3). The local coefficient
independent of J is explicitly

    Ps0=(3/4)[(L_s^2+V0-tau^2)V+2tau L_s Wc+tau'Wc]
                            -3[R'+(4l+2u)R]/(4tau)-Dloc/4.

Indeed L_s J=R/tau+lJ, whence

    (L_s^2+V0-tau^2)J
                  =Vstar J+[R'+(4l+2u)R]/tau,
    Ps=Ps0-(3/4)Vstar J.                               (1.2)

The first residue section has relative degree four; its particular
tag2 is (Pc,Ps) and its harmonic tag4 is (-Pc,K). Its last possible
fifth-wall shift has derivative factors -1 at tag2 and +1 at tag4,
with second-wall sine signs -1,+1. It contributes

    R3|_(explicit fifth)=-Ps S5+K D5.                    (1.3)

Every descendant of that residue section is kept in R3. The next
fresh -3 pole has tag 6-r in relative degree r. A harmonic first
created by a fifth or higher wall coefficient cannot reach this tag:
the transverse raising degree bounds its tag displacement. Subsequent
wall shifts of a residue born at relative degree four have advance
at most four. This proves that H3 has no further explicit fifth-or-
higher wall term in this coefficient decomposition. I,J,K and all
the lower geometric functions remain the actual correlated ones.

The inner-pole normalization C1=2Res_(-3)G, including the factor
1/n=-1/3, yields the complete identity

    C1=-(2/3)integral rho_3[H3-Ps S5+K D5].             (1.4)

Use A3(KI)=K A1I+I A2K=K(D5+B)-2I R2 and integrate its
periodic derivative. This transforms, without deleting a source,

    C1=(2/3)integral rho_3[Ps S5+K B-H3-2I R2].         (1.5)

## 2. Accepted lower constraints and their legitimate weighted use

The accepted second-period P-zero residue in ca96da6a801f83a9 is

    integral rho_2 Q5=0,
    Q5=Vstar S5+4L5, L5=H00-HcR-2IR,
    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4.    (2.1)

For complete specificity H00 is obtained as follows: compute the
ENTIRE Rminus=Res_(n=-1)E2 by the recurrence of the statement. Extract
its coefficient H0 independent of J,J',J'',J''' before the primitive
substitutions and put H00=H0-Vstar S5/4. This is the complete four-row
residue prescription accepted in ca96, containing every remaining
curvature, wall and mixed-derivative term. It is not a free load.

The other full P-zero condition is integral rho_2 g1=0, where
g1=[n]E2. Its explicitly displayed highest wall part is

    g1=S7+B6,
    S7=f_(1,7)+f_(2,7),
    B6=4(e f_(1,6)-a f_(2,6))+g1low.                    (2.2)

Here g1low is exact coefficient extraction from the FULL g1 after
subtracting the two displayed contributions. Its complete expanded
expression is in the independently generated E2[1] certificate.
The factor 4 is n(n+5)-n(n+1), divided by n: the first product comes
from the complete degree-five harmonic response and the second from
the displaced degree-one section. Define

    Q7=S7+B6,
    J5(s)=integral_0^s rho_2 Q5,
    T7(s)=integral_0^s rho_2 Q7.                         (2.3)

Both based functions vanish at 0,L and are smooth periodic. J5 here
denotes this function, not the earlier scalar fifth-wall integral.
All weights and sources in (2.1)--(2.3) belong to the fixed geometry.

For any smooth periodic eta, the full integration by parts is

    integral rho_2 eta Q5=-integral eta' J5,
    integral rho_2 eta Q7=-integral eta' T7.              (2.4)

The endpoint terms vanish because the based full primitives vanish
at both endpoints. Thus an old scalar zero cannot be multiplied by
a nonconstant weight at no cost. With eta=I_R and rho_3J=rho_2I_R,
(2.4) gives

    integral rho_3 Vstar J S5
                 =-integral rho_1 R J5-4integral rho_2 I_R L5.

Inserting (1.2) in (1.5) therefore yields

    C1=(2/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
                       +(1/2)integral rho_1 R J5
                                +2integral rho_2 I_R L5. (2.5)

This is a full expression with the old inverse, the second inverse
residue, both fifth-wall channels, and the actual weighted source.

## 3. Complete seventh, eighth and ninth contributions

The seventh coefficients enter E2 as nS7 and its second forced state
as -n(n+5)/(n+4)T_2 S7. In this SPLIT expression T_2 S7 means the
based INTERVAL primitive. Only the combined source Q7 has zero
period; S7 by itself need not. The propagated split column has only
possible parameter poles -4,-5,-6,-7, so it is regular at -1,-3.
This regularity needs no false periodicity for the split primitive.

The direct degree-two displacement into E3/n has coefficients

    s20 D7+(n+2)Z1 S7/n,
    D7=f_(1,7)-f_(2,7),
    s20=-[ell_n'+ell_n^2-n^2tau^2+V0]/[4(n+1)],
    ell_n=l-(n+1)u.

Their two -1 residues are -Vstar/4 and -2J. The outer-pole
normalization is six, so the COMPLETE source has

    C9=C9low-(3/2)integral rho_3 Vstar D7
                                     -12integral rho_3 J S7. (3.1)

C9low is the coefficient independent of the two seventh-wall labels
in the full rational recurrence, equivalently C9 minus the two exact
contributions displayed in (3.1). This coefficient includes the
complete earlier sources and inverse states. No bulk term at this
relative degree contains eighth or ninth coefficients. Fact
aa913544e84338bb's full ninth/eighth contribution, including the
odd response, is

    C0=C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                                      +f_(1,9)-f_(2,9)]. (3.2)

The coefficient 6 is the difference n(n+7)-n(n+1), divided by n.
The constant definition is C0=integral rho_3(e1-16e3); the e3 part
has no eighth/ninth dependence and has zero integral in the completed
candidate proof. Thus (3.2) has not omitted a high-coefficient source.
C0low means subtraction of exactly these explicit contributions from
the full finite C0, not an unknown error.

Applying the full second identity (2.4) with eta=I_R to (3.1) gives

    C9=C9low-(3/2)integral rho_3 Vstar D7
            +12integral rho_1 R T7+12integral rho_3 J B6.  (3.3)

The signed seventh-wall difference and full B6 survive. In particular
one must not replace the last two terms by zero using integral rho_2Q7=0.

## 4. The retained A05(11.4) source and the actual simultaneous rows

Let n<m be the two ACTUAL positive even origins, z_j=(j+4)^2 and
D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1). Define

    J_nm=(D9/2)J5+12D1 T7,
    p_nm=integral rho_1 R J_nm,
    R_nm=(2D9/3)integral rho_3[Ps0 S5+K B-H3-2I R2]
             +2D9 integral rho_2 I_R L5
             +D1[C9low-(3/2)integral rho_3 Vstar D7
                                      +12integral rho_3 J B6]. (4.1)

These definitions retain exactly the A05(11.4) source, including every
lower term. Equations (2.5),(3.3) imply the full identity

    D9 C1+D1 C9=R_nm+p_nm.                              (4.2)

There is no division by Vstar, R, a primitive, or a possibly zero
residue. The source expression is valid at their zeros.

The newly reconstructed full collapse and the accepted actual-period
consumer give G(n)=G(m)=0. Consequently the restriction on the
ORIGINAL sources is exactly

    R_nm+p_nm=0,
    D9{C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                               +f_(1,9)-f_(2,9)]}-8C9=0, (4.3)

with C9 the complete (3.3). These replace A05's Delta-corrected
equations because the whole remainder has now been paid in this
author proof. They do not replace R_nm by zero. All constants and
wall sources in (4.3) arise from the original fields and geometry.

The algebraic alternatives are exhaustive. If C9=0, (4.3) forces
C1=C0=0. If C9 is nonzero then

    C1=-(D1/D9)C9, C0=8C9/D9,
    C1 C9<0, C0 C9>0,
    1<-C1/C9<=49/33,

and the ratio must equal the discrete product
[(z_n-1)/(z_n-9)][(z_m-1)/(z_m-9)]. Equality at the upper endpoint
requires n=2,m=4. All denominators D9,D1 are strictly positive.
If C0=0 or C1=0 the same two undivided equations first imply
C9=0, and then the all-zero alternative. No zero-coefficient branch
was lost by forming a ratio.

## 5. Full all-zero test and the precise failed sign inference

On the all-zero branch the complete additional scalar restrictions,
in addition to D0 and the two accepted P-zero rows, are

    0=integral rho_3[Ps0 S5+K B-H3-2I R2]
                 +(3/4)integral rho_1 R J5
                               +3integral rho_2 I_R L5,
    0=C9low-(3/2)integral rho_3 Vstar D7
                 +12integral rho_1 R T7+12integral rho_3 J B6,
    0=C0low+integral rho_3[6(e f_(1,8)+a f_(2,8))
                                      +f_(1,9)-f_(2,9)]. (5.1)

These are precisely C1=C9=C0=0 after retaining their whole sources.
They are not equations setting any summand to zero. In particular
the full lower identity (2.1) used against the actual multiplier wPs
gives, for any real constant c0,

    (3/2)C1=integral rho_2[(wPs-c0 Vstar)S5
                         +wK B-wH3-2wI R2-4c0 L5].       (5.2)

By (1.2) the multiplier contains -(3/4)Vstar I_R. Its derivative
cost in (2.4) is exactly the retained term integral rho_1 R J5,
together with the displayed L5 contribution. This is a concrete
failure of that proposed scalar-substitution sign certificate: it
does not produce a nonnegative density whose zero forces a primitive
to vanish. The term is not merely an unnamed lower-order error.

For the combined residue the exact primitive expression is

    p_nm=-integral I_R rho_2[(D9/2)Q5+12D1 Q7]
         =(1/2)integral[I_R' J_nm-I_R J_nm'].             (5.3)

All endpoint contributions have been paid. Equation (5.3) is a skew
pairing, not a square. The full remainder R_nm in (4.1) compensates
it in (4.3). Moreover (3.3) separately retains
-(3/2)integral rho_3 Vstar D7. Neither accepted lower scalar gives
a sign for this actual difference. The complete weighted-source
substitution therefore supplies no further sign or pointwise rigidity
from (5.1). This is a conclusion about the specific operations
(2.4),(5.2),(5.3), not an impossibility theorem for other methods.

One cannot prove a physical sign claim by choosing the wall coefficients
or the primitives independently: they are correlated actual functions.
No such choice, physical counterpair, donor, or material alteration has
been made here. A deeper actual-source correlation might still imply
rigidity, and its truth is unresolved by this certificate.

For completeness the existing complete own-wall current also remains
intact. Fact ca96da6a801f83a9 gives, with q_i=partial_(nu_i)U_i,
delta_i=d dot nu_i, d_Ti=d-delta_i nu_i and the common full far field F,

    Fgap=k/(16pi^2)integral_S2[1-(d dot omega)^2]|F|^2>0,
    integral_Gamma_i delta_i Im(conjugate(q_i)
                                      d_Ti dot grad_Gamma_i q_i)
                           =-k^2 Fgap.

If Cwall_i is the signed original shrinking-collar contribution, the
ENTIRE complementary own-wall contribution is
Rwall_i=-k^2Fgap-Cwall_i. The accepted collar expansion gives
Cwall_i -> 0, so the complements tend to -k^2Fgap. Nothing in this
identity cancels one of the full terms in (5.1) or turns (5.3) into
a norm. A05's author-level Euler comparison is not imported as a
mathematical premise or counted as an additional source constraint.

The outstanding physical task is to derive an independent restriction
on the actual correlated quantities in (5.1) that rules out either
the discrete nonzero-residue alternative or the all-zero alternative.
The present complete finite identity does not supply that restriction.
General N/X/CB/SC and the P-zero source closure remain OPEN.


# Appendix C. Independently generated full coefficient certificate

# Independent finite-row coefficients

AUTHOR_UNVERIFIED computational evidence.

## W2

```text
W2[6] = 0

W2[5] = 1/12*tau**2*a**3*e - 1/12*tau**2*a*e**3 - 1/12*a**3*e*u**2 + 1/12*a*e**3*u**2

W2[4] = 3/4*tau**2*a**3*e - 1/12*tau**2*a**3*x + 1/4*tau**2*a**2*e*y + 1/4*tau**2*a**2*v - 3/4*tau**2*a*e**3 + 1/4*tau**2*a*e**2*x + 1/2*tau**2*a*e*I - 1/12*tau**2*e**3*y - 1/4*tau**2*e**2*v - 1/6*tau*a**4*u - 1/6*tau*a**3*a1 + 1/6*tau*a**3*u*y + tau*a**2*e**2*u + 1/2*tau*a**2*e*e1 + 1/2*tau*a**2*e*u*x + 1/2*tau*a*a1*e**2 - 1/2*tau*a*e**2*u*y - 1/6*tau*e**4*u - 1/6*tau*e**3*e1 - 1/6*tau*e**3*u*x + 1/6*a**3*e*l*u - 1/4*a**3*e*u**2 + 1/12*a**3*e*u1 + 1/6*a**3*e1*u + 1/12*a**3*u**2*x + 1/2*a**2*a1*e*u - 1/4*a**2*e*u**2*y - 1/4*a**2*u**2*v - 1/6*a*e**3*l*u + 1/4*a*e**3*u**2 - 1/12*a*e**3*u1 - 1/2*a*e**2*e1*u - 1/4*a*e**2*u**2*x - 1/2*a*e*u**2*I - 1/6*a1*e**3*u + 1/12*e**3*u**2*y + 1/4*e**2*u**2*v

W2[3] = 1/32*tau**5*u + 1/8*tau**4*a*x + 1/8*tau**4*e*y + 1/4*tau**3*a**2*u + 1/4*tau**3*a*a1 - 1/8*tau**3*a*u*y + 1/4*tau**3*e**2*u + 1/4*tau**3*e*e1 + 1/8*tau**3*e*u*x - 5/48*tau**3*u**3 + 2*tau**2*a**3*e - 5/12*tau**2*a**3*x + 5/4*tau**2*a**2*e*y + 2*tau**2*a**2*v - 1/2*tau**2*a**2*x*y - 5/2*tau**2*a*e**3 + 5/4*tau**2*a*e**2*x - 1/2*tau**2*a*e*x**2 + 1/2*tau**2*a*e*y**2 + 9/2*tau**2*a*e*I + 1/2*tau**2*a*e*V - 1/4*tau**2*a*e1*u + 1/2*tau**2*a*g - 1/2*tau**2*a*u**2*x + 1/2*tau**2*a*v*y - 1/2*tau**2*a*x*I + 1/4*tau**2*a1*e*u - 5/12*tau**2*e**3*y - 3/2*tau**2*e**2*v + 1/4*tau**2*e**2*x*y - 1/2*tau**2*e*c - 1/2*tau**2*e*u**2*y + 1/2*tau**2*e*v*x + 1/2*tau**2*e*y*I + 1/2*tau**2*v*I - 13/12*tau*a**4*u - 1/3*tau*a**3*a1 - 13/12*tau*a**3*u*y - 1/12*tau*a**3*y1 - tau*a**2*a1*y + 21/4*tau*a**2*e**2*u + 2*tau*a**2*e*e1 - 1/4*tau*a**2*e*u*x - 1/4*tau*a**2*e*x1 - tau*a**2*e1*x - 1/4*tau*a**2*u**3 - tau*a**2*u*x**2 + tau*a**2*u*y**2 - 3*tau*a**2*u*I - tau*a**2*I1 + 5/2*tau*a*a1*e**2 - tau*a*a1*e*x - 1/4*tau*a*a1*u**2 - tau*a*a1*I - 5/4*tau*a*e**2*u*y + 1/4*tau*a*e**2*y1 + tau*a*e*e1*y + 4*tau*a*e*u*v + tau*a*e*u*x*y + tau*a*e*v1 + tau*a*e1*v + 1/8*tau*a*u**3*y + tau*a*u*v*x + tau*a*u*y*I + 1/2*tau*a1*e**2*y + tau*a1*e*v - 5/6*tau*e**4*u - 5/6*tau*e**3*e1 - 5/12*tau*e**3*u*x + 1/12*tau*e**3*x1 + 1/2*tau*e**2*e1*x - 1/4*tau*e**2*u**3 + 1/2*tau*e**2*u*x**2 - 1/2*tau*e**2*u*y**2 + 2*tau*e**2*u*I + 1/2*tau*e**2*I1 - 1/4*tau*e*e1*u**2 + tau*e*e1*I - 1/8*tau*e*u**3*x - tau*e*u*v*y + tau*e*u*x*I + 1/32*tau*u**5 - 1/12*k2*a**3*e + 1/12*k2*a*e**3 - a**5*e + 3/2*a**4*v - a**3*e**3 - 1/12*a**3*e*l**2 + 1/3*a**3*e*l*u - 1/12*a**3*e*l1 - 7/4*a**3*e*u**2 + 1/6*a**3*e*u1 - 1/48*a**3*e*x**2 - 1/48*a**3*e*y**2 - 1/6*a**3*e1*l - 2/3*a**3*e1*u - 1/12*a**3*e2 + a**3*g - 1/6*a**3*l*u*x - 1/2*a**3*u**2*x - 1/12*a**3*u*x1 - 1/12*a**3*u1*x - 1/2*a**2*a1*e*l - a**2*a1*e1 - a**2*a1*u*x - 1/4*a**2*a2*e + 3/2*a**2*e**2*v + a**2*e*c + 1/2*a**2*e*l*u*y + 1/2*a**2*e*u**2*y + 1/4*a**2*e*u*y1 + 1/4*a**2*e*u1*y + a**2*e1*u*y + 1/2*a**2*d1 - 1/2*a**2*d2 + 1/2*a**2*l*u*v + 1/2*a**2*u**2*v + 1/2*a**2*u**2*x*y + a**2*u*v1 + 1/4*a**2*u1*v - 1/2*a*a1**2*e + a*a1*e*u*y + a*a1*u*v + 1/12*a*e**3*l**2 - 1/3*a*e**3*l*u + 1/12*a*e**3*l1 + 3/4*a*e**3*u**2 - 1/6*a*e**3*u1 + 1/48*a*e**3*x**2 + 1/48*a*e**3*y**2 + 1/2*a*e**2*e1*l - a*e**2*e1*u + 1/4*a*e**2*e2 + 1/2*a*e**2*l*u*x + 1/4*a*e**2*u*x1 + 1/4*a*e**2*u1*x + 1/2*a*e*e1**2 + a*e*e1*u*x + a*e*l*u*I + 1/2*a*e*u**2*x**2 - 1/2*a*e*u**2*y**2 - 3/2*a*e*u**2*I - 1/2*a*e*u**2*V + a*e*u*I1 + 1/2*a*e*u1*I + 1/4*a*e1*u**3 + a*e1*u*I - 1/2*a*g*u**2 + 1/8*a*u**4*x - 1/2*a*u**2*v*y + 1/2*a*u**2*x*I + 1/6*a1*e**3*l - 1/3*a1*e**3*u + 1/2*a1*e**2*e1 + 1/2*a1*e**2*u*x - 1/4*a1*e*u**3 + a1*e*u*I + 1/12*a2*e**3 - 1/6*e**3*l*u*y - 1/12*e**3*u*y1 - 1/12*e**3*u1*y - 1/2*e**2*e1*u*y - 1/2*e**2*l*u*v - 1/4*e**2*u**2*x*y - 1/2*e**2*u*v1 - 1/4*e**2*u1*v - e*e1*u*v + 1/2*e*c*u**2 + 1/8*e*u**4*y - 1/2*e*u**2*v*x - 1/2*e*u**2*y*I - 1/2*u**2*v*I

W2[2] = -3/32*tau**5*u - 1/24*tau**4*a*x - 1/24*tau**4*e*y + tau**3*a**2*l - 3/8*tau**3*a**2*u + 1/2*tau**3*a*a1 + tau**3*a*l*y - 9/4*tau**3*a*u*y - 1/24*tau**3*a*y1 + tau**3*e**2*l - 3/8*tau**3*e**2*u + 1/2*tau**3*e*e1 - tau**3*e*l*x + 9/4*tau**3*e*u*x + 1/24*tau**3*e*x1 - 3/8*tau**3*l*u**2 + 3/16*tau**3*u**3 + 3/16*tau**3*u*u1 + 3/16*tau**3*u*x**2 + 3/16*tau**3*u*y**2 - 5/3*tau**2*a**3*e - 41/48*tau**2*a**3*x + 33/16*tau**2*a**2*e*y + 31/4*tau**2*a**2*v - 3*tau**2*a**2*x*y - 11/6*tau**2*a*e**3 + 33/16*tau**2*a*e**2*x - 3/4*tau**2*a*e*x**2 + 3/4*tau**2*a*e*y**2 + 15*tau**2*a*e*I + tau**2*a*e*J + 3*tau**2*a*e*V + 5/4*tau**2*a*e1*l - 3*tau**2*a*e1*u - 3/8*tau**2*a*e2 + 5/2*tau**2*a*g + 1/2*tau**2*a*l*u*x - 2*tau**2*a*u**2*x - 1/4*tau**2*a*u*x1 - 1/4*tau**2*a*u1*x + 3/2*tau**2*a*v*y + 1/2*tau**2*a*x**3 - 1/2*tau**2*a*x*y**2 - 5/2*tau**2*a*x*I - 1/2*tau**2*a*x*V - 5/4*tau**2*a1*e*l + 3*tau**2*a1*e*u + 1/4*tau**2*a1*u*x + 3/8*tau**2*a2*e - 41/48*tau**2*e**3*y - 17/4*tau**2*e**2*v + 5/4*tau**2*e**2*x*y - 5/2*tau**2*e*c + 1/2*tau**2*e*l*u*y - 2*tau**2*e*u**2*y - 1/4*tau**2*e*u*y1 - 1/4*tau**2*e*u1*y + 3/2*tau**2*e*v*x - 1/2*tau**2*e*x**2*y + 1/2*tau**2*e*y**3 + 5/2*tau**2*e*y*I + 1/2*tau**2*e*y*V + 1/4*tau**2*e1*u*y + 1/2*tau**2*c*x + 1/2*tau**2*g*y + 1/4*tau**2*d1 + 1/4*tau**2*d2 - 1/2*tau**2*v*x**2 + 1/2*tau**2*v*y**2 + 2*tau**2*v*I + 1/2*tau**2*v*V - 71/12*tau*a**4*u + 5/6*tau*a**3*a1 - 1/24*tau*a**3*l*y - 131/12*tau*a**3*u*y + 5/8*tau*a**3*y1 - 9/2*tau*a**2*a1*y + 35/4*tau*a**2*e**2*u - 3/2*tau*a**2*e*e1 - 1/8*tau*a**2*e*l*x - 39/4*tau*a**2*e*u*x + 3/8*tau*a**2*e*x1 - 9/2*tau*a**2*e1*x - 1/2*tau*a**2*l*u**2 - 1/8*tau*a**2*u**3 + 1/4*tau*a**2*u*u1 - 4*tau*a**2*u*x**2 + 4*tau*a**2*u*y**2 - 37/2*tau*a**2*u*I - 3*tau*a**2*u*V + tau*a**2*x*x1 - tau*a**2*y*y1 - 7*tau*a**2*I1 - tau*a**2*V1 + 2*tau*a*a1*e**2 - 3/2*tau*a*a1*e*x - 1/2*tau*a*a1*l*u - tau*a*a1*u**2 - 1/4*tau*a*a1*u1 + tau*a*a1*x**2 - tau*a*a1*y**2 - 6*tau*a*a1*I - tau*a*a1*V + 1/8*tau*a*e**2*l*y + 3/4*tau*a*e**2*u*y + 3/8*tau*a*e**2*y1 + 3/2*tau*a*e*e1*y + 8*tau*a*e*u*v + 2*tau*a*e*v1 - 1/2*tau*a*e*x*y1 - 1/2*tau*a*e*x1*y + 2*tau*a*e1*v - tau*a*e1*x*y + 4*tau*a*c*u + tau*a*c1 + 3/4*tau*a*l*u**2*y + 7/24*tau*a*u**3*y - 1/2*tau*a*u**2*y1 - 1/8*tau*a*u*u1*y + 1/2*tau*a*u*v*x - tau*a*u*x**2*y + tau*a*u*y**3 + 11/2*tau*a*u*y*I + tau*a*u*y*V - 1/2*tau*a*v*x1 - tau*a*v1*x - tau*a*y*I1 - 1/2*tau*a*y1*I + 7/4*tau*a1*e**2*y + 2*tau*a1*e*v - tau*a1*e*x*y + tau*a1*c + 1/4*tau*a1*u**2*y - tau*a1*v*x - 25/6*tau*e**4*u - 8/3*tau*e**3*e1 + 1/24*tau*e**3*l*x + 23/12*tau*e**3*u*x + 1/8*tau*e**3*x1 + 7/4*tau*e**2*e1*x - 1/2*tau*e**2*l*u**2 - 1/8*tau*e**2*u**3 + 1/4*tau*e**2*u*u1 + tau*e**2*u*x**2 - tau*e**2*u*y**2 + 23/2*tau*e**2*u*I + 2*tau*e**2*u*V - 1/2*tau*e**2*x*x1 + 1/2*tau*e**2*y*y1 + 7/2*tau*e**2*I1 + 1/2*tau*e**2*V1 - 1/2*tau*e*e1*l*u - tau*e*e1*u**2 - 1/4*tau*e*e1*u1 - tau*e*e1*x**2 + tau*e*e1*y**2 + 6*tau*e*e1*I + tau*e*e1*V + 4*tau*e*g*u + tau*e*g1 - 3/4*tau*e*l*u**2*x - 7/24*tau*e*u**3*x + 1/2*tau*e*u**2*x1 + 1/8*tau*e*u*u1*x - 1/2*tau*e*u*v*y - tau*e*u*x**3 + tau*e*u*x*y**2 + 11/2*tau*e*u*x*I + tau*e*u*x*V + 1/2*tau*e*v*y1 + tau*e*v1*y - tau*e*x*I1 - 1/2*tau*e*x1*I + tau*e1*g - 1/4*tau*e1*u**2*x + tau*e1*v*y - tau*c*u*y + tau*g*u*x - 1/8*tau*l*u**4 + 1/32*tau*u**5 - 3/16*tau*u**3*u1 - 3/16*tau*u**3*x**2 - 3/16*tau*u**3*y**2 + 2*tau*u*v**2 + tau*u*v*x*y + tau*v*v1 - 1/12*k2*a**3*e - 1/4*k2*a**2*v + 1/12*k2*a*e**3 - 1/2*k2*a*e*I + 1/4*k2*e**2*v - 9*a**5*e + 27/2*a**4*v - 7*a**3*e**3 - 1/12*a**3*e*l**2 + 19/6*a**3*e*l*u - 1/12*a**3*e*l1 - 67/12*a**3*e*u**2 + 19/12*a**3*e*u1 - 1/48*a**3*e*x**2 - 1/48*a**3*e*y**2 + 2*a**3*e*I + 5/6*a**3*e1*l - 35/6*a**3*e1*u + 5/12*a**3*e2 + 9*a**3*g + 1/12*a**3*l**2*x + 7/6*a**3*l*u*x + 1/12*a**3*l*x1 + 1/12*a**3*l1*x - 11/4*a**3*u**2*x + 7/12*a**3*u*x1 + 7/12*a**3*u1*x + 1/48*a**3*x**3 + 1/48*a**3*x*y**2 + 1/48*a**3*x2 + 1/2*a**2*a1*e*l - 7/2*a**2*a1*e*u - 4*a**2*a1*e1 + a**2*a1*l*x - 3*a**2*a1*u*x + 1/2*a**2*a1*x1 + 1/4*a**2*a2*e + 1/2*a**2*a2*x + 21/2*a**2*e**2*v + 9*a**2*e*c - 1/4*a**2*e*l**2*y - 3/2*a**2*e*l*u*y - 1/4*a**2*e*l*y1 - 1/4*a**2*e*l1*y + 7/4*a**2*e*u**2*y - 3/4*a**2*e*u*y1 - 3/4*a**2*e*u1*y - 1/16*a**2*e*x**2*y - 1/16*a**2*e*y**3 - 1/16*a**2*e*y2 - a**2*e1*l*y + 3*a**2*e1*u*y - 1/2*a**2*e1*y1 - 1/2*a**2*e2*y + 9/2*a**2*d1 - 9/2*a**2*d2 - 1/4*a**2*l**2*v - 3/2*a**2*l*u*v - a**2*l*u*x*y - a**2*l*v1 - 1/4*a**2*l1*v + a**2*u**2*v + a**2*u**2*x*y + 3*a**2*u*v1 - 1/2*a**2*u*x*y1 - 1/2*a**2*u*x1*y - 3/4*a**2*u1*v - 1/2*a**2*u1*x*y - 1/16*a**2*v*x**2 - 1/16*a**2*v*y**2 - 3*a**2*v*I - 1/2*a**2*v2 - 1/2*a*a1**2*e + 1/2*a*a1**2*x - a*a1*e*l*y - a*a1*e*u*y - 1/2*a*a1*e*y1 - a*a1*e1*y - a*a1*l*v - a*a1*u*v - a*a1*u*x*y - a*a1*v1 - 1/2*a*a2*e*y - 1/2*a*a2*v + 2*a*e**5 + 1/12*a*e**3*l**2 - 7/6*a*e**3*l*u + 1/12*a*e**3*l1 + 7/12*a*e**3*u**2 - 7/12*a*e**3*u1 + 1/48*a*e**3*x**2 + 1/48*a*e**3*y**2 + 2*a*e**3*I + 1/2*a*e**2*e1*l - 3/2*a*e**2*e1*u + 1/4*a*e**2*e2 - 2*a*e**2*g - 1/4*a*e**2*l**2*x - 1/2*a*e**2*l*u*x - 1/4*a*e**2*l*x1 - 1/4*a*e**2*l1*x - 3/4*a*e**2*u**2*x - 1/4*a*e**2*u*x1 - 1/4*a*e**2*u1*x - 1/16*a*e**2*x**3 - 1/16*a*e**2*x*y**2 - 1/16*a*e**2*x2 + 1/2*a*e*e1**2 - a*e*e1*l*x - a*e*e1*u*x - 1/2*a*e*e1*x1 - 1/2*a*e*e2*x - 1/2*a*e*l**2*I - a*e*l*u*x**2 + a*e*l*u*y**2 + 2*a*e*l*u*I + a*e*l*u*V - a*e*l*I1 - 1/2*a*e*l1*I - 3/4*a*e*u**2*x**2 + 3/4*a*e*u**2*y**2 - 3/2*a*e*u**2*I - a*e*u**2*J - a*e*u*x*x1 + a*e*u*y*y1 + 2*a*e*u*I1 + a*e*u*V1 - 1/2*a*e*u1*x**2 + 1/2*a*e*u1*y**2 + a*e*u1*I + 1/2*a*e*u1*V - 1/8*a*e*x**2*I - 1/8*a*e*y**2*I - 1/2*a*e*I2 - 1/2*a*e1**2*x - 3/4*a*e1*l*u**2 - a*e1*l*I - 1/2*a*e1*u**3 - 3/4*a*e1*u*u1 - a*e1*u*x**2 + a*e1*u*y**2 + 4*a*e1*u*I + a*e1*u*V - a*e1*I1 - 5/8*a*e2*u**2 - 1/2*a*e2*I + a*g*l*u + 1/2*a*g*u**2 + 1/2*a*g*u1 - 2*a*g*I + a*g1*u - 1/2*a*l*u**3*x + a*l*u*v*y - a*l*u*x*I - 7/24*a*u**3*x1 - 3/4*a*u**2*u1*x + a*u**2*v*y - 1/2*a*u**2*x**3 + 1/2*a*u**2*x*y**2 + a*u**2*x*I + 1/2*a*u**2*x*V + 1/2*a*u*v*y1 + a*u*v1*y - a*u*x*I1 - 1/2*a*u*x1*I + 1/2*a*u1*v*y - 1/2*a*u1*x*I - 1/2*a1**2*e*y - 1/2*a1**2*v + 1/6*a1*e**3*l + 5/6*a1*e**3*u + 3/2*a1*e**2*e1 - 1/2*a1*e**2*l*x + 1/2*a1*e**2*u*x - 1/4*a1*e**2*x1 - a1*e*e1*x + 3/4*a1*e*l*u**2 - a1*e*l*I + 1/2*a1*e*u**3 + 3/4*a1*e*u*u1 - a1*e*u*x**2 + a1*e*u*y**2 + 4*a1*e*u*I + a1*e*u*V - a1*e*I1 + a1*g*u + a1*u*v*y + 1/12*a2*e**3 - 1/4*a2*e**2*x + 5/8*a2*e*u**2 - 1/2*a2*e*I - 3*e**4*v - 2*e**3*c + 1/12*e**3*l**2*y + 1/6*e**3*l*u*y + 1/12*e**3*l*y1 + 1/12*e**3*l1*y - 1/4*e**3*u**2*y + 1/12*e**3*u*y1 + 1/12*e**3*u1*y + 1/48*e**3*x**2*y + 1/48*e**3*y**3 + 1/48*e**3*y2 + 1/2*e**2*e1*l*y - 1/2*e**2*e1*u*y + 1/4*e**2*e1*y1 + 1/4*e**2*e2*y - e**2*d1 + e**2*d2 + 1/4*e**2*l**2*v + 1/2*e**2*l*u*v + 1/2*e**2*l*u*x*y + 1/2*e**2*l*v1 + 1/4*e**2*l1*v + 3/2*e**2*u**2*v + 1/4*e**2*u**2*x*y - 1/2*e**2*u*v1 + 1/4*e**2*u*x*y1 + 1/4*e**2*u*x1*y + 1/4*e**2*u1*v + 1/4*e**2*u1*x*y + 1/16*e**2*v*x**2 + 1/16*e**2*v*y**2 - 3*e**2*v*I + 1/4*e**2*v2 + 1/2*e*e1**2*y + e*e1*l*v + e*e1*u*v + e*e1*u*x*y + e*e1*v1 + 1/2*e*e2*v - e*c*l*u - 1/2*e*c*u**2 - 1/2*e*c*u1 - 2*e*c*I - e*c1*u - 1/2*e*l*u**3*y + e*l*u*v*x + e*l*u*y*I - 7/24*e*u**3*y1 - 3/4*e*u**2*u1*y + e*u**2*v*x + 1/2*e*u**2*x**2*y - 1/2*e*u**2*y**3 - e*u**2*y*I - 1/2*e*u**2*y*V + 1/2*e*u*v*x1 + e*u*v1*x + e*u*y*I1 + 1/2*e*u*y1*I + 1/2*e*u1*v*x + 1/2*e*u1*y*I + 1/2*e1**2*v - e1*c*u + e1*u*v*x - 1/2*c*u**2*x - 1/2*g*u**2*y - 1/4*d1*u**2 - d1*I - 1/4*d2*u**2 + d2*I + l*u*v*I + 1/2*u**2*v*x**2 - 1/2*u**2*v*y**2 - u**2*v*I - 1/2*u**2*v*V + u*v*I1 + 1/2*u1*v*I

W2[1] = 7/32*tau**5*u + 151/96*tau**4*a*x + 151/96*tau**4*e*y - 1/16*tau**3*k2*u + 2*tau**3*a**2*l + 7/8*tau**3*a**2*u + 3/2*tau**3*a*a1 + 41/16*tau**3*a*l*y - 163/32*tau**3*a*u*y + 11/48*tau**3*a*y1 + 2*tau**3*e**2*l + 7/8*tau**3*e**2*u + 3/2*tau**3*e*e1 - 41/16*tau**3*e*l*x + 163/32*tau**3*e*u*x - 11/48*tau**3*e*x1 - 5/16*tau**3*l**2*u + 3/4*tau**3*l*u**2 + 1/16*tau**3*l1*u - 17/24*tau**3*u**3 - 3/8*tau**3*u*u1 - 25/64*tau**3*u*x**2 - 25/64*tau**3*u*y**2 - 1/8*tau**2*k2*a*x - 1/8*tau**2*k2*e*y - 9/2*tau**2*a**3*e + 13/6*tau**2*a**3*x - 17/4*tau**2*a**2*e*y + 17/4*tau**2*a**2*v - 143/24*tau**2*a**2*x*y - 1/2*tau**2*a*e**3 - 25/8*tau**2*a*e**2*x - 53/24*tau**2*a*e*x**2 + 53/24*tau**2*a*e*y**2 + 17*tau**2*a*e*I + 5*tau**2*a*e*J + 6*tau**2*a*e*V + 15/4*tau**2*a*e1*l - 17/2*tau**2*a*e1*u - 9/8*tau**2*a*e2 + 13/2*tau**2*a*g - 5/4*tau**2*a*l**2*x + 115/16*tau**2*a*l*u*x - 1/8*tau**2*a*l*x1 + 1/4*tau**2*a*l1*x - 309/32*tau**2*a*u**2*x - 29/16*tau**2*a*u*x1 - 27/8*tau**2*a*u1*x + 41/8*tau**2*a*v*y - 9/16*tau**2*a*x**3 - 41/16*tau**2*a*x*y**2 - 33/8*tau**2*a*x*I - tau**2*a*x*J - tau**2*a*x*V + 7/32*tau**2*a*x2 - 15/4*tau**2*a1*e*l + 17/2*tau**2*a1*e*u - 3/8*tau**2*a1*u*x + 9/8*tau**2*a2*e + 25/24*tau**2*e**3*y + 5/4*tau**2*e**2*v + 95/48*tau**2*e**2*x*y - 13/2*tau**2*e*c - 5/4*tau**2*e*l**2*y + 115/16*tau**2*e*l*u*y - 1/8*tau**2*e*l*y1 + 1/4*tau**2*e*l1*y - 309/32*tau**2*e*u**2*y - 29/16*tau**2*e*u*y1 - 27/8*tau**2*e*u1*y + 41/8*tau**2*e*v*x - 41/16*tau**2*e*x**2*y - 9/16*tau**2*e*y**3 + 33/8*tau**2*e*y*I + tau**2*e*y*J + tau**2*e*y*V + 7/32*tau**2*e*y2 - 3/8*tau**2*e1*u*y - 1/4*tau**2*d1 - 1/4*tau**2*d2 + 1/4*tau**2*v*x**2 - 1/4*tau**2*v*y**2 + 2*tau**2*v*I + tau**2*v*J + 1/2*tau**2*v*V - 1/4*tau*k2*a**2*u - 1/4*tau*k2*a*a1 + 1/4*tau*k2*a*u*y - 1/4*tau*k2*e**2*u - 1/4*tau*k2*e*e1 - 1/4*tau*k2*e*u*x + 1/16*tau*k2*u**3 - 11/2*tau*a**4*u + 3*tau*a**3*a1 + 1/3*tau*a**3*l*y - 85/6*tau*a**3*u*y + 29/6*tau*a**3*y1 - tau*a**2*a1*y - 14*tau*a**2*e**2*u - 13*tau*a**2*e*e1 + 1/2*tau*a**2*e*l*x - 15*tau*a**2*e*u*x + 9/2*tau*a**2*e*x1 - 5*tau*a**2*e1*x - 1/4*tau*a**2*l**2*u + 11/4*tau*a**2*l*u**2 + tau*a**2*l*u1 + 1/4*tau*a**2*l*x**2 - 1/4*tau*a**2*l*y**2 + 3/4*tau*a**2*l1*u - 31/8*tau*a**2*u**3 - 33/8*tau*a**2*u*u1 - 97/16*tau*a**2*u*x**2 - 1/16*tau*a**2*u*y**2 - 57/2*tau*a**2*u*I - 6*tau*a**2*u*J - 19/2*tau*a**2*u*V + 71/24*tau*a**2*x*x1 - 71/24*tau*a**2*y*y1 - 12*tau*a**2*I1 - 2*tau*a**2*J1 - 4*tau*a**2*V1 - 7*tau*a*a1*e**2 + tau*a*a1*e*x - 1/4*tau*a*a1*l**2 + 7/2*tau*a*a1*l*u + 3/4*tau*a*a1*l1 - 27/4*tau*a*a1*u**2 - 11/4*tau*a*a1*u1 - 1/16*tau*a*a1*x**2 - 49/16*tau*a*a1*y**2 - 9*tau*a*a1*I - 2*tau*a*a1*J - 3*tau*a*a1*V + tau*a*a2*l - 3/2*tau*a*a2*u - 1/4*tau*a*e**2*l*y + 3*tau*a*e**2*u*y - 3/4*tau*a*e**2*y1 - tau*a*e*e1*y - tau*a*e*l*x*y + 32*tau*a*e*u*v - 11*tau*a*e*u*x*y + 7/12*tau*a*e*x*y1 + 7/12*tau*a*e*x1*y + 2*tau*a*e1*v - 3*tau*a*e1*x*y + 6*tau*a*c*u + 3*tau*a*c1 + 1/8*tau*a*l**2*u*y - 33/16*tau*a*l*u**2*y - 11/8*tau*a*l*u*y1 - tau*a*l*u1*y - 1/4*tau*a*l*v*x - 1/4*tau*a*l*y*I - 7/8*tau*a*l1*u*y + 7/3*tau*a*u**3*y + 5/16*tau*a*u**2*y1 + 9/4*tau*a*u*u1*y - 7/2*tau*a*u*v*x - 111/32*tau*a*u*x**2*y + 113/32*tau*a*u*y**3 + 9/2*tau*a*u*y*I + 2*tau*a*u*y*J + 5/2*tau*a*u*y*V + 15/32*tau*a*u*y2 + 3/8*tau*a*u1*y1 + 1/4*tau*a*v*x1 - 3/2*tau*a*v1*x + 1/2*tau*a*x**2*y1 + tau*a*x*x1*y - 3/2*tau*a*y**2*y1 - 9/2*tau*a*y*I1 - tau*a*y*V1 - 9/4*tau*a*y1*I - 1/2*tau*a*y1*V + 2*tau*a1*e**2*y + 2*tau*a1*e*v - 3*tau*a1*e*x*y + tau*a1*c - 1/4*tau*a1*l*u*y - 1/4*tau*a1*u**2*y - 1/8*tau*a1*u*y1 - 1/2*tau*a1*v*x - 1/8*tau*a2*u*y - 5/2*tau*e**4*u - 3*tau*e**3*e1 - 1/12*tau*e**3*l*x + 13/6*tau*e**3*u*x - 13/12*tau*e**3*x1 - 2*tau*e**2*e1*x - 1/4*tau*e**2*l**2*u + 11/4*tau*e**2*l*u**2 + tau*e**2*l*u1 - 1/8*tau*e**2*l*x**2 + 1/8*tau*e**2*l*y**2 + 3/4*tau*e**2*l1*u - 31/8*tau*e**2*u**3 - 33/8*tau*e**2*u*u1 - 65/16*tau*e**2*u*x**2 - 33/16*tau*e**2*u*y**2 + 33/2*tau*e**2*u*I + 4*tau*e**2*u*J + 11/2*tau*e**2*u*V - 23/48*tau*e**2*x*x1 + 23/48*tau*e**2*y*y1 + 6*tau*e**2*I1 + tau*e**2*J1 + 2*tau*e**2*V1 - 1/4*tau*e*e1*l**2 + 7/2*tau*e*e1*l*u + 3/4*tau*e*e1*l1 - 27/4*tau*e*e1*u**2 - 11/4*tau*e*e1*u1 - 49/16*tau*e*e1*x**2 - 1/16*tau*e*e1*y**2 + 9*tau*e*e1*I + 2*tau*e*e1*J + 3*tau*e*e1*V + tau*e*e2*l - 3/2*tau*e*e2*u + 6*tau*e*g*u + 3*tau*e*g1 - 1/8*tau*e*l**2*u*x + 33/16*tau*e*l*u**2*x + 11/8*tau*e*l*u*x1 + tau*e*l*u1*x + 1/4*tau*e*l*v*y - 1/4*tau*e*l*x*I + 7/8*tau*e*l1*u*x - 7/3*tau*e*u**3*x - 5/16*tau*e*u**2*x1 - 9/4*tau*e*u*u1*x + 7/2*tau*e*u*v*y - 113/32*tau*e*u*x**3 + 111/32*tau*e*u*x*y**2 + 9/2*tau*e*u*x*I + 2*tau*e*u*x*J + 5/2*tau*e*u*x*V - 15/32*tau*e*u*x2 - 3/8*tau*e*u1*x1 - 1/4*tau*e*v*y1 + 3/2*tau*e*v1*y + 3/2*tau*e*x**2*x1 - tau*e*x*y*y1 - 9/2*tau*e*x*I1 - tau*e*x*V1 - 1/2*tau*e*x1*y**2 - 9/4*tau*e*x1*I - 1/2*tau*e*x1*V + tau*e1*g + 1/4*tau*e1*l*u*x + 1/4*tau*e1*u**2*x + 1/8*tau*e1*u*x1 + 1/2*tau*e1*v*y + 1/8*tau*e2*u*x - 5/2*tau*c*u*y + 1/2*tau*c*y1 + 5/2*tau*g*u*x - 1/2*tau*g*x1 + 3/16*tau*l**2*u**3 + 3/8*tau*l*u**2*u1 + 3/8*tau*l*u**2*x**2 + 3/8*tau*l*u**2*y**2 + 3/16*tau*l1*u**3 + 1/32*tau*u**5 + 1/64*tau*u**3*x**2 + 1/64*tau*u**3*y**2 + 1/8*tau*u**2*u2 + 3/8*tau*u**2*x*x1 + 3/8*tau*u**2*y*y1 + 3/32*tau*u*u1**2 + 3/16*tau*u*u1*x**2 + 3/16*tau*u*u1*y**2 - 2*tau*u*v**2 + 3*tau*u*v*x*y + tau*v*v1 - 1/2*tau*v*x*y1 - 1/2*tau*v*x1*y - 3/2*k2*a**3*e + k2*a**2*v + 1/2*k2*a*e**3 - 1/2*k2*a*e*I - 1/2*k2*a*e*V + 1/4*k2*a*e1*u - 1/2*k2*a*g + 1/8*k2*a*u**2*x - 1/4*k2*a1*e*u - 1/2*k2*e**2*v + 1/2*k2*e*c + 1/8*k2*e*u**2*y - 1/2*k2*v*I - 10*a**5*e + 13*a**4*v - 12*a**3*e**3 - 3/2*a**3*e*l**2 + 8*a**3*e*l*u - 3/2*a**3*e*l1 - 4*a**3*e*u**2 + 4*a**3*e*u1 - 3/8*a**3*e*x**2 - 3/8*a**3*e*y**2 + 6*a**3*e*I + 2*a**3*e*V + 5*a**3*e1*l - 5*a**3*e1*u + 5/2*a**3*e2 + 18*a**3*g - 2/3*a**3*l**2*x + 13/3*a**3*l*u*x - 2/3*a**3*l*x1 - 2/3*a**3*l1*x - 13/6*a**3*u**2*x + 13/6*a**3*u*x1 + 13/6*a**3*u1*x - 1/6*a**3*x**3 - 1/6*a**3*x*y**2 - 1/6*a**3*x2 + 3*a**2*a1*e*l - 3*a**2*a1*e*u - a**2*a1*e1 + 2*a**2*a1*l*x - 2*a**2*a1*u*x + a**2*a1*x1 + 3/2*a**2*a2*e + a**2*a2*x + 18*a**2*e**2*v + 2*a**2*e*c + a**2*e*l**2*y - 2*a**2*e*l*u*y + a**2*e*l*y1 + a**2*e*l1*y + a**2*e*u**2*y - a**2*e*u*y1 - a**2*e*u1*y + 1/4*a**2*e*x**2*y + 1/4*a**2*e*y**3 + 1/4*a**2*e*y2 - 2*a**2*e1*l*y - a**2*e1*y1 - a**2*e2*y + 5*a**2*d1 - 5*a**2*d2 + a**2*l**2*v + 1/2*a**2*l**2*x*y - 1/2*a**2*l*u*v - a**2*l*u*x*y - 2*a**2*l*v1 + 1/2*a**2*l*x*y1 + 1/2*a**2*l*x1*y + a**2*l1*v + 1/2*a**2*l1*x*y + 1/4*a**2*u**2*v + 1/2*a**2*u**2*x*y + 2*a**2*u*v1 - 1/2*a**2*u*x*y1 - 1/2*a**2*u*x1*y - 1/4*a**2*u1*v - 1/2*a**2*u1*x*y + 1/4*a**2*v*x**2 + 1/4*a**2*v*y**2 - 9*a**2*v*I - 3*a**2*v*V - a**2*v2 + 1/8*a**2*x**3*y + 1/8*a**2*x*y**3 + 1/8*a**2*x*y2 + 5/24*a**2*x1*y1 + 1/8*a**2*x2*y - a*a1**2*e + 2*a*a1*e*l*y - 2*a*a1*e*u*y + a*a1*e*y1 - 2*a*a1*e1*y + 2*a*a1*l*v + a*a1*l*x*y - 2*a*a1*u*v - a*a1*u*x*y - a*a1*v1 + 1/2*a*a1*x*y1 + 1/2*a*a1*x1*y + a*a2*e*y + a*a2*v + 1/2*a*a2*x*y - 2*a*e**5 + 1/2*a*e**3*l**2 + 1/2*a*e**3*l1 + 1/8*a*e**3*x**2 + 1/8*a*e**3*y**2 + 6*a*e**3*I + 2*a*e**3*V + a*e**2*e1*l - a*e**2*e1*u + 1/2*a*e**2*e2 + 10*a*e**2*g + 1/2*a*e**2*l**2*x + 2*a*e**2*l*u*x + 1/2*a*e**2*l*x1 + 1/2*a*e**2*l1*x - a*e**2*u**2*x + a*e**2*u*x1 + a*e**2*u1*x + 1/8*a*e**2*x**3 + 1/8*a*e**2*x*y**2 + 1/8*a*e**2*x2 + a*e*e1**2 + 2*a*e*e1*l*x - 2*a*e*e1*u*x + a*e*e1*x1 + a*e*e2*x + 1/2*a*e*l**2*x**2 - 1/2*a*e*l**2*y**2 - 1/2*a*e*l**2*I - 1/2*a*e*l**2*V + 5/2*a*e*l*u*x**2 - 5/2*a*e*l*u*y**2 + a*e*l*u*I + 2*a*e*l*u*J - a*e*l*u*V + a*e*l*x*x1 - a*e*l*y*y1 - a*e*l*I1 - a*e*l*V1 + 1/2*a*e*l1*x**2 - 1/2*a*e*l1*y**2 - 1/2*a*e*l1*I - 1/2*a*e*l1*V - 3/4*a*e*u**2*x**2 + 3/4*a*e*u**2*y**2 - 1/2*a*e*u**2*I + a*e*u**2*J - 3/2*a*e*u**2*V + 5/2*a*e*u*x*x1 - 5/2*a*e*u*y*y1 + a*e*u*I1 + 2*a*e*u*J1 - a*e*u*V1 + 5/4*a*e*u1*x**2 - 5/4*a*e*u1*y**2 + 1/2*a*e*u1*I + a*e*u1*J - 1/2*a*e*u1*V + 1/8*a*e*x**4 - 1/8*a*e*x**2*I - 1/8*a*e*x**2*V + 1/4*a*e*x*x2 + 5/24*a*e*x1**2 - 1/8*a*e*y**4 - 1/8*a*e*y**2*I - 1/8*a*e*y**2*V - 1/4*a*e*y*y2 - 5/24*a*e*y1**2 - 1/2*a*e*I2 - 1/2*a*e*V2 + 3/4*a*e1*l**2*u + 9/4*a*e1*l*u**2 + 3/4*a*e1*l*u1 + a*e1*l*x**2 - a*e1*l*y**2 - 3*a*e1*l*I - a*e1*l*V + 3/4*a*e1*l1*u + 5/4*a*e1*u**3 + 9/4*a*e1*u*u1 + 9/16*a*e1*u*x**2 + 41/16*a*e1*u*y**2 + 3*a*e1*u*I + 2*a*e1*u*J + a*e1*u*V + 1/4*a*e1*u2 + a*e1*x*x1 - a*e1*y*y1 - 3*a*e1*I1 - a*e1*V1 + 5/4*a*e2*l*u + 7/8*a*e2*u**2 + 5/8*a*e2*u1 + 1/2*a*e2*x**2 - 1/2*a*e2*y**2 - 3/2*a*e2*I - 1/2*a*e2*V + 1/2*a*e3*u + 12*a*c*v - 1/2*a*g*l**2 - 2*a*g*l*u - 1/2*a*g*l1 + a*g*u**2 - a*g*u1 - 1/8*a*g*x**2 - 1/8*a*g*y**2 - 6*a*g*I - 2*a*g*V - a*g1*l + a*g1*u - 1/2*a*g2 - 4*a*r2 + 3/4*a*l**2*u**2*x - 1/2*a*l**2*v*y + 1/2*a*l**2*x*I + 1/2*a*l*u**3*x + 7/8*a*l*u**2*x1 + 3/2*a*l*u*u1*x - 3*a*l*u*v*y + a*l*u*x**3 - a*l*u*x*y**2 - a*l*u*x*I - a*l*u*x*V - 1/2*a*l*v*y1 - a*l*v1*y + a*l*x*I1 + 1/2*a*l*x1*I + 3/4*a*l1*u**2*x - 1/2*a*l1*v*y + 1/2*a*l1*x*I + 3/8*a*u**4*x + 7/24*a*u**3*x1 + 3/4*a*u**2*u1*x + 3/2*a*u**2*v*y + 1/16*a*u**2*x**3 + 17/16*a*u**2*x*y**2 + 1/2*a*u**2*x*I + a*u**2*x*J - 1/2*a*u**2*x*V + 9/32*a*u**2*x2 + 7/8*a*u*u1*x1 + 1/2*a*u*u2*x - 3/2*a*u*v*y1 + 2*a*u*v1*y + 3/2*a*u*x**2*x1 - a*u*x*y*y1 - a*u*x*I1 - a*u*x*V1 - 1/2*a*u*x1*y**2 - 1/2*a*u*x1*I - 1/2*a*u*x1*V + 3/8*a*u1**2*x - 3/2*a*u1*v*y + 1/2*a*u1*x**3 - 1/2*a*u1*x*y**2 - 1/2*a*u1*x*I - 1/2*a*u1*x*V - 1/8*a*v*x**2*y - 1/8*a*v*y**3 - 1/8*a*v*y2 - 1/2*a*v1*y1 - 1/2*a*v2*y + 1/8*a*x**3*I + 1/8*a*x*y**2*I + 1/2*a*x*I2 + 1/2*a*x1*I1 + 1/8*a*x2*I - a1*e**3*l + a1*e**3*u - a1*e**2*e1 - 2*a1*e**2*u*x - 2*a1*e*e1*x - 3/4*a1*e*l**2*u - 9/4*a1*e*l*u**2 - 3/4*a1*e*l*u1 + a1*e*l*x**2 - a1*e*l*y**2 - 3*a1*e*l*I - a1*e*l*V - 3/4*a1*e*l1*u - 5/4*a1*e*u**3 - 9/4*a1*e*u*u1 - 41/16*a1*e*u*x**2 - 9/16*a1*e*u*y**2 + 3*a1*e*u*I + 2*a1*e*u*J + a1*e*u*V - 1/4*a1*e*u2 + a1*e*x*x1 - a1*e*y*y1 - 3*a1*e*I1 - a1*e*V1 - a1*g*l + a1*g*u - a1*l*v*y - 1/2*a1*v*y1 - 1/2*a2*e**3 - 5/4*a2*e*l*u - 7/8*a2*e*u**2 - 5/8*a2*e*u1 + 1/2*a2*e*x**2 - 1/2*a2*e*y**2 - 3/2*a2*e*I - 1/2*a2*e*V - 1/2*a2*g - 1/2*a2*v*y - 1/2*a3*e*u + 5*e**4*v - 6*e**3*c - 1/6*e**3*l**2*y + 1/3*e**3*l*u*y - 1/6*e**3*l*y1 - 1/6*e**3*l1*y - 1/6*e**3*u**2*y + 1/6*e**3*u*y1 + 1/6*e**3*u1*y - 1/24*e**3*x**2*y - 1/24*e**3*y**3 - 1/24*e**3*y2 + e**2*d1 - e**2*d2 - 1/2*e**2*l**2*v - 1/4*e**2*l**2*x*y - 7/2*e**2*l*u*v - e**2*l*u*x*y - 1/4*e**2*l*x*y1 - 1/4*e**2*l*x1*y - 1/2*e**2*l1*v - 1/4*e**2*l1*x*y + 7/4*e**2*u**2*v + 1/2*e**2*u**2*x*y - 1/2*e**2*u*x*y1 - 1/2*e**2*u*x1*y - 7/4*e**2*u1*v - 1/2*e**2*u1*x*y - 1/8*e**2*v*x**2 - 1/8*e**2*v*y**2 - 9*e**2*v*I - 3*e**2*v*V - 1/16*e**2*x**3*y - 1/16*e**2*x*y**3 - 1/16*e**2*x*y2 - 5/48*e**2*x1*y1 - 1/16*e**2*x2*y - 2*e*e1*l*v - e*e1*l*x*y + 2*e*e1*u*v + e*e1*u*x*y + e*e1*v1 - 1/2*e*e1*x*y1 - 1/2*e*e1*x1*y - e*e2*v - 1/2*e*e2*x*y + 1/2*e*c*l**2 + 2*e*c*l*u + 1/2*e*c*l1 - e*c*u**2 + e*c*u1 + 1/8*e*c*x**2 + 1/8*e*c*y**2 - 6*e*c*I - 2*e*c*V + e*c1*l - e*c1*u + 1/2*e*c2 - 12*e*g*v + 4*e*r1 + 3/4*e*l**2*u**2*y - 1/2*e*l**2*v*x - 1/2*e*l**2*y*I + 1/2*e*l*u**3*y + 7/8*e*l*u**2*y1 + 3/2*e*l*u*u1*y - 3*e*l*u*v*x - e*l*u*x**2*y + e*l*u*y**3 + e*l*u*y*I + e*l*u*y*V - 1/2*e*l*v*x1 - e*l*v1*x - e*l*y*I1 - 1/2*e*l*y1*I + 3/4*e*l1*u**2*y - 1/2*e*l1*v*x - 1/2*e*l1*y*I + 3/8*e*u**4*y + 7/24*e*u**3*y1 + 3/4*e*u**2*u1*y + 3/2*e*u**2*v*x + 17/16*e*u**2*x**2*y + 1/16*e*u**2*y**3 - 1/2*e*u**2*y*I - e*u**2*y*J + 1/2*e*u**2*y*V + 9/32*e*u**2*y2 + 7/8*e*u*u1*y1 + 1/2*e*u*u2*y - 3/2*e*u*v*x1 + 2*e*u*v1*x - 1/2*e*u*x**2*y1 - e*u*x*x1*y + 3/2*e*u*y**2*y1 + e*u*y*I1 + e*u*y*V1 + 1/2*e*u*y1*I + 1/2*e*u*y1*V + 3/8*e*u1**2*y - 3/2*e*u1*v*x - 1/2*e*u1*x**2*y + 1/2*e*u1*y**3 + 1/2*e*u1*y*I + 1/2*e*u1*y*V - 1/8*e*v*x**3 - 1/8*e*v*x*y**2 - 1/8*e*v*x2 - 1/2*e*v1*x1 - 1/2*e*v2*x - 1/8*e*x**2*y*I - 1/8*e*y**3*I - 1/2*e*y*I2 - 1/2*e*y1*I1 - 1/8*e*y2*I + e1*c*l - e1*c*u - e1*l*v*x - 1/2*e1*v*x1 + 1/2*e2*c - 1/2*e2*v*x + c*l*u*x - 1/2*c*u**2*x + 1/2*c*u*x1 + 1/2*c*u1*x + g*l*u*y - 1/2*g*u**2*y + 1/2*g*u*y1 + 1/2*g*u1*y + 1/2*d1*l*u - 1/4*d1*u**2 + 1/4*d1*u1 - 3*d1*I - d1*V + 1/2*d2*l*u - 1/4*d2*u**2 + 1/4*d2*u1 + 3*d2*I + d2*V + t1 + t2 - 1/2*l**2*v*I - l*u*v*x**2 + l*u*v*y**2 + l*u*v*I + l*u*v*V - l*v*I1 - 1/2*l1*v*I + 1/4*u**2*v*x**2 - 1/4*u**2*v*y**2 - 1/2*u**2*v*I - u**2*v*J + 1/2*u**2*v*V - u*v*x*x1 + u*v*y*y1 + u*v*I1 + u*v*V1 - 1/2*u1*v*x**2 + 1/2*u1*v*y**2 + 1/2*u1*v*I + 1/2*u1*v*V - 1/8*v*x**2*I - 1/8*v*y**2*I - 1/2*v*I2

```

## B2

```text
B2[6] = 0

B2[5] = -1/12*tau**2*a**3*e + 1/12*tau**2*a*e**3 + 1/12*a**3*e*u**2 - 1/12*a*e**3*u**2

B2[4] = -3/4*tau**2*a**3*e + 1/12*tau**2*a**3*x - 1/4*tau**2*a**2*e*y - 1/4*tau**2*a**2*v + 3/4*tau**2*a*e**3 - 1/4*tau**2*a*e**2*x - 1/2*tau**2*a*e*I + 1/12*tau**2*e**3*y + 1/4*tau**2*e**2*v - 1/6*tau*a**3*u*y - 1/2*tau*a**2*e*u*x + 1/2*tau*a*e**2*u*y + 1/6*tau*e**3*u*x - 1/6*a**3*e*l*u + 1/4*a**3*e*u**2 - 1/12*a**3*e*u1 - 1/6*a**3*e1*u - 1/12*a**3*u**2*x - 1/2*a**2*a1*e*u + 1/4*a**2*e*u**2*y + 1/4*a**2*u**2*v + 1/6*a*e**3*l*u - 1/4*a*e**3*u**2 + 1/12*a*e**3*u1 + 1/2*a*e**2*e1*u + 1/4*a*e**2*u**2*x + 1/2*a*e*u**2*I + 1/6*a1*e**3*u - 1/12*e**3*u**2*y - 1/4*e**2*u**2*v

B2[3] = -1/32*tau**5*u - 1/8*tau**4*a*x - 1/8*tau**4*e*y - 1/4*tau**3*a**2*u - 1/4*tau**3*a*a1 + 1/8*tau**3*a*u*y - 1/4*tau**3*e**2*u - 1/4*tau**3*e*e1 - 1/8*tau**3*e*u*x + 5/48*tau**3*u**3 - 5/2*tau**2*a**3*e + 5/12*tau**2*a**3*x - 5/4*tau**2*a**2*e*y - 3/2*tau**2*a**2*v + 1/4*tau**2*a**2*x*y + 5/2*tau**2*a*e**3 - 5/4*tau**2*a*e**2*x + 1/2*tau**2*a*e*x**2 - 1/2*tau**2*a*e*y**2 - 9/2*tau**2*a*e*I - 1/2*tau**2*a*e*V + 1/4*tau**2*a*e1*u - 1/2*tau**2*a*g + 1/2*tau**2*a*u**2*x - 1/2*tau**2*a*v*y + 1/2*tau**2*a*x*I - 1/4*tau**2*a1*e*u + 5/12*tau**2*e**3*y + 3/2*tau**2*e**2*v - 1/4*tau**2*e**2*x*y + 1/2*tau**2*e*c + 1/2*tau**2*e*u**2*y - 1/2*tau**2*e*v*x - 1/2*tau**2*e*y*I - 1/2*tau**2*v*I - 5/12*tau*a**3*u*y + 1/12*tau*a**3*y1 + 1/2*tau*a**2*a1*y - 5/4*tau*a**2*e*u*x + 1/4*tau*a**2*e*x1 + 1/2*tau*a**2*e1*x + 1/4*tau*a**2*u**3 + 1/2*tau*a**2*u*x**2 - 1/2*tau*a**2*u*y**2 + tau*a*a1*e*x + 1/4*tau*a*a1*u**2 + 5/4*tau*a*e**2*u*y - 1/4*tau*a*e**2*y1 - tau*a*e*e1*y - tau*a*e*u*x*y - 1/8*tau*a*u**3*y - tau*a*u*v*x - tau*a*u*y*I - 1/2*tau*a1*e**2*y + 5/12*tau*e**3*u*x - 1/12*tau*e**3*x1 - 1/2*tau*e**2*e1*x + 1/4*tau*e**2*u**3 - 1/2*tau*e**2*u*x**2 + 1/2*tau*e**2*u*y**2 + 1/4*tau*e*e1*u**2 + 1/8*tau*e*u**3*x + tau*e*u*v*y - tau*e*u*x*I - 1/32*tau*u**5 + 1/12*k2*a**3*e - 1/12*k2*a*e**3 + 1/12*a**3*e*l**2 - 1/3*a**3*e*l*u + 1/12*a**3*e*l1 + 3/4*a**3*e*u**2 - 1/6*a**3*e*u1 + 1/48*a**3*e*x**2 + 1/48*a**3*e*y**2 + 1/6*a**3*e1*l - 1/3*a**3*e1*u + 1/12*a**3*e2 + 1/6*a**3*l*u*x + 1/12*a**3*u*x1 + 1/12*a**3*u1*x + 1/2*a**2*a1*e*l - a**2*a1*e*u + 1/2*a**2*a1*e1 + 1/2*a**2*a1*u*x + 1/4*a**2*a2*e - 1/2*a**2*e*l*u*y - 1/4*a**2*e*u*y1 - 1/4*a**2*e*u1*y - 1/2*a**2*e1*u*y - 1/2*a**2*l*u*v - 1/4*a**2*u**2*x*y - 1/2*a**2*u*v1 - 1/4*a**2*u1*v + 1/2*a*a1**2*e - a*a1*e*u*y - a*a1*u*v - 1/12*a*e**3*l**2 + 1/3*a*e**3*l*u - 1/12*a*e**3*l1 - 3/4*a*e**3*u**2 + 1/6*a*e**3*u1 - 1/48*a*e**3*x**2 - 1/48*a*e**3*y**2 - 1/2*a*e**2*e1*l + a*e**2*e1*u - 1/4*a*e**2*e2 - 1/2*a*e**2*l*u*x - 1/4*a*e**2*u*x1 - 1/4*a*e**2*u1*x - 1/2*a*e*e1**2 - a*e*e1*u*x - a*e*l*u*I - 1/2*a*e*u**2*x**2 + 1/2*a*e*u**2*y**2 + 3/2*a*e*u**2*I + 1/2*a*e*u**2*V - a*e*u*I1 - 1/2*a*e*u1*I - 1/4*a*e1*u**3 - a*e1*u*I + 1/2*a*g*u**2 - 1/8*a*u**4*x + 1/2*a*u**2*v*y - 1/2*a*u**2*x*I - 1/6*a1*e**3*l + 1/3*a1*e**3*u - 1/2*a1*e**2*e1 - 1/2*a1*e**2*u*x + 1/4*a1*e*u**3 - a1*e*u*I - 1/12*a2*e**3 + 1/6*e**3*l*u*y + 1/12*e**3*u*y1 + 1/12*e**3*u1*y + 1/2*e**2*e1*u*y + 1/2*e**2*l*u*v + 1/4*e**2*u**2*x*y + 1/2*e**2*u*v1 + 1/4*e**2*u1*v + e*e1*u*v - 1/2*e*c*u**2 - 1/8*e*u**4*y + 1/2*e*u**2*v*x + 1/2*e*u**2*y*I + 1/2*u**2*v*I

B2[2] = 3/32*tau**5*u + 1/4*tau**4*a*e + 1/24*tau**4*a*x + 1/24*tau**4*e*y - 1/4*tau**4*v + 1/8*tau**4*x*y - 1/2*tau**3*a**2*u - 5/4*tau**3*a*a1 - 1/2*tau**3*a*l*y + 5/2*tau**3*a*u*y - 1/12*tau**3*a*y1 + 1/8*tau**3*a1*y - 3/4*tau**3*e**2*u - 3/4*tau**3*e*e1 + 1/2*tau**3*e*l*x - tau**3*e*u*x + 1/12*tau**3*e*x1 + 3/8*tau**3*e1*x + 3/8*tau**3*l*u**2 - 3/16*tau**3*u**3 - 3/16*tau**3*u*u1 + 1/16*tau**3*u*x**2 - 7/16*tau**3*u*y**2 + 1/2*tau**3*u*I + 1/4*tau**3*I1 - 7/3*tau**2*a**3*e + 41/48*tau**2*a**3*x - 33/16*tau**2*a**2*e*y - 4*tau**2*a**2*v + 3/4*tau**2*a**2*x*y + 10/3*tau**2*a*e**3 - 33/16*tau**2*a*e**2*x + 1/4*tau**2*a*e*u**2 + 3/4*tau**2*a*e*x**2 - 3/4*tau**2*a*e*y**2 - 14*tau**2*a*e*I - tau**2*a*e*J - 3*tau**2*a*e*V - 1/4*tau**2*a*e1*l + 3/2*tau**2*a*e1*u - 1/8*tau**2*a*e2 - 3*tau**2*a*g + tau**2*a*l*u*x - 3/4*tau**2*a*u**2*x - 1/2*tau**2*a*u*x1 - 1/2*tau**2*a*u1*x - 3/2*tau**2*a*v*y - 1/2*tau**2*a*x**3 + 1/2*tau**2*a*x*y**2 + 5/2*tau**2*a*x*I + 1/2*tau**2*a*x*V + 1/4*tau**2*a1*e*l - 1/2*tau**2*a1*e*u + 1/4*tau**2*a1*e1 - 3/4*tau**2*a1*u*x + 1/8*tau**2*a2*e + 41/48*tau**2*e**3*y + 5/2*tau**2*e**2*v - 3/4*tau**2*e**2*x*y + 2*tau**2*e*c + tau**2*e*l*u*y - 5/4*tau**2*e*u**2*y - 1/2*tau**2*e*u*y1 - 1/2*tau**2*e*u1*y - 3/2*tau**2*e*v*x + 1/2*tau**2*e*x**2*y - 1/2*tau**2*e*y**3 - 5/2*tau**2*e*y*I - 1/2*tau**2*e*y*V - 5/4*tau**2*e1*u*y - 1/2*tau**2*c*x - 1/2*tau**2*g*y - 1/2*tau**2*d1 - 1/4*tau**2*u**2*x*y - 1/4*tau**2*u*v1 + 1/2*tau**2*v*x**2 - 1/2*tau**2*v*y**2 - 3*tau**2*v*I - 1/2*tau**2*v*V + 1/2*tau**2*x*y*I + 1/24*tau*a**3*l*y - 13/12*tau*a**3*u*y + 1/8*tau*a**3*y1 + 3/4*tau*a**2*a1*y + 1/8*tau*a**2*e*l*x - 9/4*tau*a**2*e*u*x + 3/8*tau*a**2*e*x1 + 3/4*tau*a**2*e1*x + 1/2*tau*a**2*l*u**2 - tau*a**2*u**3 - 3/4*tau*a**2*u*u1 - 1/2*tau*a**2*x*x1 + 1/2*tau*a**2*y*y1 + 3/2*tau*a*a1*e*x + 1/2*tau*a*a1*l*u - 5/4*tau*a*a1*u**2 - 1/4*tau*a*a1*u1 - tau*a*a1*x**2 + tau*a*a1*y**2 - 1/2*tau*a*a2*u - 1/8*tau*a*e**2*l*y + 9/4*tau*a*e**2*u*y - 3/8*tau*a*e**2*y1 - 3/2*tau*a*e*e1*y + 1/2*tau*a*e*x*y1 + 1/2*tau*a*e*x1*y + tau*a*e1*x*y - 3/4*tau*a*l*u**2*y - 13/24*tau*a*u**3*y + 5/8*tau*a*u**2*y1 + 3/8*tau*a*u*u1*y - 1/2*tau*a*u*v*x + tau*a*u*x**2*y - tau*a*u*y**3 - 5/2*tau*a*u*y*I - tau*a*u*y*V + 1/2*tau*a*v*x1 + tau*a*v1*x + tau*a*y*I1 + 1/2*tau*a*y1*I - 1/2*tau*a1**2*u - 3/4*tau*a1*e**2*y + tau*a1*e*x*y - 3/8*tau*a1*u**2*y + tau*a1*v*x + tau*a1*y*I - 1/24*tau*e**3*l*x + 13/12*tau*e**3*u*x - 1/8*tau*e**3*x1 - 3/4*tau*e**2*e1*x + 1/2*tau*e**2*l*u**2 - 3/4*tau*e**2*u**3 - 3/4*tau*e**2*u*u1 + 1/2*tau*e**2*x*x1 - 1/2*tau*e**2*y*y1 + 1/2*tau*e*e1*l*u - 7/4*tau*e*e1*u**2 - 1/4*tau*e*e1*u1 + tau*e*e1*x**2 - tau*e*e1*y**2 - 1/2*tau*e*e2*u + 3/4*tau*e*l*u**2*x - 23/24*tau*e*u**3*x - 5/8*tau*e*u**2*x1 - 3/8*tau*e*u*u1*x + 1/2*tau*e*u*v*y + tau*e*u*x**3 - tau*e*u*x*y**2 - 5/2*tau*e*u*x*I - tau*e*u*x*V - 1/2*tau*e*v*y1 - tau*e*v1*y + tau*e*x*I1 + 1/2*tau*e*x1*I - 1/2*tau*e1**2*u - 1/8*tau*e1*u**2*x - tau*e1*v*y + tau*e1*x*I + tau*c*u*y - tau*g*u*x + 1/8*tau*l*u**4 - 1/32*tau*u**5 + 3/16*tau*u**3*u1 - 1/16*tau*u**3*x**2 + 7/16*tau*u**3*y**2 - 1/2*tau*u**3*I - 1/4*tau*u**2*I1 - tau*u*v*x*y + tau*u*x**2*I - tau*u*y**2*I + 1/12*k2*a**3*e + 1/4*k2*a**2*v - 1/12*k2*a*e**3 + 1/2*k2*a*e*I - 1/4*k2*e**2*v + 1/12*a**3*e*l**2 - 7/6*a**3*e*l*u + 1/12*a**3*e*l1 - 23/12*a**3*e*u**2 - 7/12*a**3*e*u1 + 1/48*a**3*e*x**2 + 1/48*a**3*e*y**2 + 1/6*a**3*e1*l - 7/6*a**3*e1*u + 1/12*a**3*e2 - 1/12*a**3*l**2*x - 1/6*a**3*l*u*x - 1/12*a**3*l*x1 - 1/12*a**3*l1*x - 3/4*a**3*u**2*x - 1/12*a**3*u*x1 - 1/12*a**3*u1*x - 1/48*a**3*x**3 - 1/48*a**3*x*y**2 - 1/48*a**3*x2 + 1/2*a**2*a1*e*l - 7/2*a**2*a1*e*u + 1/2*a**2*a1*e1 - 1/2*a**2*a1*l*x - 1/2*a**2*a1*u*x - 1/4*a**2*a1*x1 + 1/4*a**2*a2*e - 1/4*a**2*a2*x + 1/4*a**2*e*l**2*y + 1/2*a**2*e*l*u*y + 1/4*a**2*e*l*y1 + 1/4*a**2*e*l1*y + 7/4*a**2*e*u**2*y + 1/4*a**2*e*u*y1 + 1/4*a**2*e*u1*y + 1/16*a**2*e*x**2*y + 1/16*a**2*e*y**3 + 1/16*a**2*e*y2 + 1/2*a**2*e1*l*y + 1/2*a**2*e1*u*y + 1/4*a**2*e1*y1 + 1/4*a**2*e2*y + 1/4*a**2*l**2*v + 1/2*a**2*l*u*v + 1/2*a**2*l*u*x*y + 1/2*a**2*l*v1 + 1/4*a**2*l1*v + 13/4*a**2*u**2*v + 3/4*a**2*u**2*x*y + 1/2*a**2*u*v1 + 1/4*a**2*u*x*y1 + 1/4*a**2*u*x1*y + 1/4*a**2*u1*v + 1/4*a**2*u1*x*y + 1/16*a**2*v*x**2 + 1/16*a**2*v*y**2 + 1/4*a**2*v2 + 1/2*a*a1**2*e - 1/2*a*a1**2*x + a*a1*e*l*y + a*a1*e*u*y + 1/2*a*a1*e*y1 + a*a1*e1*y + a*a1*l*v + a*a1*u*v + a*a1*u*x*y + a*a1*v1 + 1/2*a*a2*e*y + 1/2*a*a2*v - 1/12*a*e**3*l**2 + 7/6*a*e**3*l*u - 1/12*a*e**3*l1 + 11/12*a*e**3*u**2 + 7/12*a*e**3*u1 - 1/48*a*e**3*x**2 - 1/48*a*e**3*y**2 - 1/2*a*e**2*e1*l + 7/2*a*e**2*e1*u - 1/4*a*e**2*e2 + 1/4*a*e**2*l**2*x + 1/2*a*e**2*l*u*x + 1/4*a*e**2*l*x1 + 1/4*a*e**2*l1*x + 7/4*a*e**2*u**2*x + 1/4*a*e**2*u*x1 + 1/4*a*e**2*u1*x + 1/16*a*e**2*x**3 + 1/16*a*e**2*x*y**2 + 1/16*a*e**2*x2 - 1/2*a*e*e1**2 + a*e*e1*l*x + a*e*e1*u*x + 1/2*a*e*e1*x1 + 1/2*a*e*e2*x + 1/2*a*e*l**2*I + a*e*l*u*x**2 - a*e*l*u*y**2 - 2*a*e*l*u*I - a*e*l*u*V + a*e*l*I1 + 1/2*a*e*l1*I - 1/2*a*e*u**4 + 3/4*a*e*u**2*x**2 - 3/4*a*e*u**2*y**2 + 7/2*a*e*u**2*I + a*e*u**2*J + a*e*u*x*x1 - a*e*u*y*y1 - 2*a*e*u*I1 - a*e*u*V1 + 1/2*a*e*u1*x**2 - 1/2*a*e*u1*y**2 - a*e*u1*I - 1/2*a*e*u1*V + 1/8*a*e*x**2*I + 1/8*a*e*y**2*I + 1/2*a*e*I2 + 1/2*a*e1**2*x + 3/4*a*e1*l*u**2 + a*e1*l*I + 3/4*a*e1*u*u1 + a*e1*u*x**2 - a*e1*u*y**2 - 2*a*e1*u*I - a*e1*u*V + a*e1*I1 + 5/8*a*e2*u**2 + 1/2*a*e2*I - a*g*l*u - 1/2*a*g*u1 - a*g1*u + 1/2*a*l*u**3*x - a*l*u*v*y + a*l*u*x*I - 1/4*a*u**4*x + 7/24*a*u**3*x1 + 3/4*a*u**2*u1*x - a*u**2*v*y + 1/2*a*u**2*x**3 - 1/2*a*u**2*x*y**2 - 1/2*a*u**2*x*V - 1/2*a*u*v*y1 - a*u*v1*y + a*u*x*I1 + 1/2*a*u*x1*I - 1/2*a*u1*v*y + 1/2*a*u1*x*I + 1/2*a1**2*e*y + 1/2*a1**2*v - 1/6*a1*e**3*l + 7/6*a1*e**3*u - 1/2*a1*e**2*e1 + 1/2*a1*e**2*l*x + 1/2*a1*e**2*u*x + 1/4*a1*e**2*x1 + a1*e*e1*x - 3/4*a1*e*l*u**2 + a1*e*l*I - a1*e*u**3 - 3/4*a1*e*u*u1 + a1*e*u*x**2 - a1*e*u*y**2 - 2*a1*e*u*I - a1*e*u*V + a1*e*I1 - 1/4*a1*e1*u**2 + a1*e1*I - a1*g*u - 1/4*a1*u**3*x - a1*u*v*y + a1*u*x*I - 1/12*a2*e**3 + 1/4*a2*e**2*x - 5/8*a2*e*u**2 + 1/2*a2*e*I - 1/12*e**3*l**2*y - 1/6*e**3*l*u*y - 1/12*e**3*l*y1 - 1/12*e**3*l1*y - 3/4*e**3*u**2*y - 1/12*e**3*u*y1 - 1/12*e**3*u1*y - 1/48*e**3*x**2*y - 1/48*e**3*y**3 - 1/48*e**3*y2 - 1/2*e**2*e1*l*y - 1/2*e**2*e1*u*y - 1/4*e**2*e1*y1 - 1/4*e**2*e2*y - 1/4*e**2*l**2*v - 1/2*e**2*l*u*v - 1/2*e**2*l*u*x*y - 1/2*e**2*l*v1 - 1/4*e**2*l1*v - 7/4*e**2*u**2*v - 3/4*e**2*u**2*x*y - 1/2*e**2*u*v1 - 1/4*e**2*u*x*y1 - 1/4*e**2*u*x1*y - 1/4*e**2*u1*v - 1/4*e**2*u1*x*y - 1/16*e**2*v*x**2 - 1/16*e**2*v*y**2 - 1/4*e**2*v2 - 1/2*e*e1**2*y - e*e1*l*v - e*e1*u*v - e*e1*u*x*y - e*e1*v1 - 1/2*e*e2*v + e*c*l*u + e*c*u**2 + 1/2*e*c*u1 + e*c1*u + 1/2*e*l*u**3*y - e*l*u*v*x - e*l*u*y*I + 1/4*e*u**4*y + 7/24*e*u**3*y1 + 3/4*e*u**2*u1*y - e*u**2*v*x - 1/2*e*u**2*x**2*y + 1/2*e*u**2*y**3 + 1/2*e*u**2*y*V - 1/2*e*u*v*x1 - e*u*v1*x - e*u*y*I1 - 1/2*e*u*y1*I - 1/2*e*u1*v*x - 1/2*e*u1*y*I - 1/2*e1**2*v + e1*c*u + 1/4*e1*u**3*y - e1*u*v*x - e1*u*y*I + 1/2*c*u**2*x + 1/2*g*u**2*y + 1/2*d1*u**2 - l*u*v*I + 1/4*u**4*v + 1/8*u**4*x*y + 1/4*u**3*v1 - 1/2*u**2*v*x**2 + 1/2*u**2*v*y**2 + 1/2*u**2*v*V - 1/2*u**2*x*y*I - u*v*I1 - u*v1*I - 1/2*u1*v*I

B2[1] = 3/4*tau**5*l - 19/32*tau**5*u + 3/4*tau**4*a*e - 71/96*tau**4*a*x - 71/96*tau**4*e*y - 3/4*tau**4*v + 3/8*tau**4*x*y + 1/16*tau**3*k2*u + 1/2*tau**3*a**2*u - 7/4*tau**3*a*a1 + 7/16*tau**3*a*l*y + 51/32*tau**3*a*u*y - 61/48*tau**3*a*y1 - 5/8*tau**3*a1*y - 1/4*tau**3*e**2*u - 1/4*tau**3*e*e1 - 7/16*tau**3*e*l*x + 45/32*tau**3*e*u*x + 25/48*tau**3*e*x1 + 11/8*tau**3*e1*x + 5/16*tau**3*l**2*u - 3/2*tau**3*l*u**2 - 1/2*tau**3*l*u1 - 7/4*tau**3*l*x**2 - 7/4*tau**3*l*y**2 - 1/16*tau**3*l1*u + 19/24*tau**3*u**3 + 5/4*tau**3*u*u1 + 683/192*tau**3*u*x**2 + 491/192*tau**3*u*y**2 + 3/2*tau**3*u*I + 1/2*tau**3*u*V + 1/24*tau**3*u2 + 1/8*tau**3*x*x1 + 5/8*tau**3*y*y1 + 3/4*tau**3*I1 + 1/4*tau**3*V1 + 1/8*tau**2*k2*a*x + 1/8*tau**2*k2*e*y + tau**2*a**3*e - 1/24*tau**2*a**3*x + 9/8*tau**2*a**2*e*y - 4*tau**2*a**2*v + 47/48*tau**2*a**2*x*y + 2*tau**2*a*e**3 + 9/8*tau**2*a*e**2*x - 5/2*tau**2*a*e*l*u + 5/4*tau**2*a*e*u**2 - 1/4*tau**2*a*e*u1 + 53/24*tau**2*a*e*x**2 - 53/24*tau**2*a*e*y**2 - 14*tau**2*a*e*I - 5*tau**2*a*e*J - 5*tau**2*a*e*V - 5/4*tau**2*a*e1*l + 2*tau**2*a*e1*u - 5/8*tau**2*a*e2 - 5*tau**2*a*g + 5/4*tau**2*a*l**2*x - 95/16*tau**2*a*l*u*x - 5/8*tau**2*a*l*x1 - 1/4*tau**2*a*l1*x + 173/32*tau**2*a*u**2*x + 19/16*tau**2*a*u*x1 + 5/4*tau**2*a*u1*x - 17/8*tau**2*a*v*y + 9/16*tau**2*a*x**3 + 9/16*tau**2*a*x*y**2 + 33/8*tau**2*a*x*I + tau**2*a*x*J + tau**2*a*x*V + 5/32*tau**2*a*x2 + 1/4*tau**2*a1*e*l + 1/4*tau**2*a1*e1 - 11/4*tau**2*a1*l*x + 19/4*tau**2*a1*u*x + 1/2*tau**2*a1*x1 + 1/8*tau**2*a2*e + 5/8*tau**2*a2*x - 1/24*tau**2*e**3*y - 1/2*tau**2*e**2*v - 47/48*tau**2*e**2*x*y + 2*tau**2*e*c + 5/4*tau**2*e*l**2*y - 79/16*tau**2*e*l*u*y - 5/8*tau**2*e*l*y1 - 1/4*tau**2*e*l1*y + 157/32*tau**2*e*u**2*y + 27/16*tau**2*e*u*y1 + 7/4*tau**2*e*u1*y - 17/8*tau**2*e*v*x + 9/16*tau**2*e*x**2*y + 9/16*tau**2*e*y**3 - 33/8*tau**2*e*y*I - tau**2*e*y*J - tau**2*e*y*V + 5/32*tau**2*e*y2 - 9/4*tau**2*e1*l*y + 17/4*tau**2*e1*u*y + 3/4*tau**2*e1*y1 + 7/8*tau**2*e2*y - tau**2*c*x - tau**2*g*y - 3/2*tau**2*d1 + 2*tau**2*l*u*v - 1/2*tau**2*l*u*x*y + 1/4*tau**2*l*v1 - tau**2*u**2*v + 1/4*tau**2*u**2*x*y - 3/4*tau**2*u*v1 - 3/8*tau**2*u*x*y1 + 9/8*tau**2*u*x1*y + 1/4*tau**2*u1*x*y + 1/4*tau**2*v*x**2 - 1/4*tau**2*v*y**2 - 5*tau**2*v*I - tau**2*v*J - 3/2*tau**2*v*V + 1/8*tau**2*v2 - 1/2*tau**2*x**3*y + 1/2*tau**2*x*y**3 + 3/2*tau**2*x*y*I + 1/2*tau**2*x*y*V + 1/4*tau*k2*a**2*u + 1/4*tau*k2*a*a1 - 1/4*tau*k2*a*u*y + 1/4*tau*k2*e**2*u + 1/4*tau*k2*e*e1 + 1/4*tau*k2*e*u*x - 1/16*tau*k2*u**3 - 1/12*tau*a**3*l*y + 13/6*tau*a**3*u*y + 5/12*tau*a**3*y1 + 5/2*tau*a**2*a1*y - 1/4*tau*a**2*e*l*x + 6*tau*a**2*e*u*x + 3/4*tau*a**2*e*x1 + 3/2*tau*a**2*e1*x + 1/4*tau*a**2*l**2*u - 5/2*tau*a**2*l*u**2 - 1/2*tau*a**2*l*u1 - 1/8*tau*a**2*l*x**2 + 1/8*tau*a**2*l*y**2 - 1/4*tau*a**2*l1*u + 19/4*tau*a**2*u**3 + 15/4*tau*a**2*u*u1 + 33/16*tau*a**2*u*x**2 - 31/16*tau*a**2*u*y**2 + 1/4*tau*a**2*u2 + 25/48*tau*a**2*x*x1 - 25/48*tau*a**2*y*y1 + 3*tau*a*a1*e*x + 1/4*tau*a*a1*l**2 - 2*tau*a*a1*l*u - 1/4*tau*a*a1*l1 + 15/2*tau*a*a1*u**2 + 3/2*tau*a*a1*u1 + 17/16*tau*a*a1*x**2 - 15/16*tau*a*a1*y**2 - 1/2*tau*a*a2*l + 3/2*tau*a*a2*u + 1/4*tau*a*a3 + 1/4*tau*a*e**2*l*y - 6*tau*a*e**2*u*y - 3/4*tau*a*e**2*y1 - 3*tau*a*e*e1*y + tau*a*e*l*x*y - 9*tau*a*e*u*x*y - 7/12*tau*a*e*x*y1 - 7/12*tau*a*e*x1*y - tau*a*e1*x*y - 1/8*tau*a*l**2*u*y + 25/16*tau*a*l*u**2*y + 9/8*tau*a*l*u*y1 + 3/4*tau*a*l*u1*y + 1/4*tau*a*l*v*x + 1/4*tau*a*l*y*I + 5/8*tau*a*l1*u*y - 2/3*tau*a*u**3*y + 3/16*tau*a*u**2*y1 + 5/4*tau*a*u*u1*y - 11/2*tau*a*u*v*x - 49/32*tau*a*u*x**2*y + 47/32*tau*a*u*y**3 - 9/2*tau*a*u*y*I - 2*tau*a*u*y*J + 1/2*tau*a*u*y*V - 19/32*tau*a*u*y2 - 5/8*tau*a*u1*y1 - 1/8*tau*a*u2*y - 1/4*tau*a*v*x1 - 1/2*tau*a*v1*x - 1/2*tau*a*x**2*y1 - tau*a*x*x1*y + 3/2*tau*a*y**2*y1 + 3/2*tau*a*y*I1 + tau*a*y*V1 + 3/4*tau*a*y1*I + 1/2*tau*a*y1*V - 1/2*tau*a1**2*l + 3/2*tau*a1**2*u + 3/4*tau*a1*a2 - 3/2*tau*a1*e**2*y - tau*a1*e*x*y + 3/2*tau*a1*l*u*y + 3/2*tau*a1*u**2*y - 1/4*tau*a1*u*y1 + 3/8*tau*a1*u1*y - 1/2*tau*a1*v*x - tau*a1*x**2*y + tau*a1*y**3 + 3/2*tau*a1*y*I + tau*a1*y*V + 7/8*tau*a2*u*y + 1/12*tau*e**3*l*x - 13/6*tau*e**3*u*x - 5/12*tau*e**3*x1 - 5/2*tau*e**2*e1*x + 1/4*tau*e**2*l**2*u - 2*tau*e**2*l*u**2 - 1/2*tau*e**2*l*u1 + 1/8*tau*e**2*l*x**2 - 1/8*tau*e**2*l*y**2 - 1/4*tau*e**2*l1*u + 4*tau*e**2*u**3 + 3*tau*e**2*u*u1 - 31/16*tau*e**2*u*x**2 + 33/16*tau*e**2*u*y**2 + 1/4*tau*e**2*u2 - 25/48*tau*e**2*x*x1 + 25/48*tau*e**2*y*y1 + 1/4*tau*e*e1*l**2 - 3*tau*e*e1*l*u - 1/4*tau*e*e1*l1 + 8*tau*e*e1*u**2 + 2*tau*e*e1*u1 - 15/16*tau*e*e1*x**2 + 17/16*tau*e*e1*y**2 - 1/2*tau*e*e2*l + 5/2*tau*e*e2*u + 1/4*tau*e*e3 + 1/8*tau*e*l**2*u*x - 73/16*tau*e*l*u**2*x - 9/8*tau*e*l*u*x1 - 3/4*tau*e*l*u1*x - 1/4*tau*e*l*v*y + 1/4*tau*e*l*x*I - 5/8*tau*e*l1*u*x + 20/3*tau*e*u**3*x + 57/16*tau*e*u**2*x1 + 13/4*tau*e*u*u1*x + 11/2*tau*e*u*v*y - 47/32*tau*e*u*x**3 + 49/32*tau*e*u*x*y**2 - 9/2*tau*e*u*x*I - 2*tau*e*u*x*J + 1/2*tau*e*u*x*V + 19/32*tau*e*u*x2 + 5/8*tau*e*u1*x1 + 1/8*tau*e*u2*x + 1/4*tau*e*v*y1 + 1/2*tau*e*v1*y - 3/2*tau*e*x**2*x1 + tau*e*x*y*y1 + 3/2*tau*e*x*I1 + tau*e*x*V1 + 1/2*tau*e*x1*y**2 + 3/4*tau*e*x1*I + 1/2*tau*e*x1*V - 1/2*tau*e1**2*l + 5/2*tau*e1**2*u + 3/4*tau*e1*e2 - 5/2*tau*e1*l*u*x + 15/4*tau*e1*u**2*x + 5/4*tau*e1*u*x1 + 1/8*tau*e1*u1*x + 1/2*tau*e1*v*y - tau*e1*x**3 + tau*e1*x*y**2 + 3/2*tau*e1*x*I + tau*e1*x*V + 1/8*tau*e2*u*x - 1/2*tau*c*u*y - 1/2*tau*c*y1 - tau*c1*y + 1/2*tau*g*u*x + 1/2*tau*g*x1 + tau*g1*x + 7/48*tau*l**2*u**3 - 1/2*tau*l*u**4 - 7/8*tau*l*u**2*u1 - 15/8*tau*l*u**2*x**2 - 7/8*tau*l*u**2*y**2 - tau*l*u**2*I - 1/2*tau*l*u*I1 - 17/48*tau*l1*u**3 + 3/32*tau*u**5 + 3/8*tau*u**3*u1 + 127/64*tau*u**3*x**2 - 1/64*tau*u**3*y**2 + 3/2*tau*u**3*I - 1/2*tau*u**3*V + 3/2*tau*u**2*x*x1 - tau*u**2*y*y1 + 7/4*tau*u**2*I1 - 1/4*tau*u**2*V1 - 3/32*tau*u*u1**2 + 3/16*tau*u*u1*x**2 - 21/16*tau*u*u1*y**2 + 3/2*tau*u*u1*I + tau*u*v*x*y - tau*u*x**4 + tau*u*x**2*y**2 + tau*u*x**2*V - tau*u*y**4 - tau*u*y**2*V + 1/2*tau*u*I2 + 1/4*tau*u1*I1 + 1/2*tau*v*x*y1 + 1/2*tau*v*x1*y + tau*v1*x*y - tau*x**2*I1 - tau*x*x1*I + tau*y**2*I1 + tau*y*y1*I + 1/2*k2*a**3*e - 1/2*k2*a**2*v - 1/2*k2*a*e**3 + 1/2*k2*a*e*I + 1/2*k2*a*e*V - 1/4*k2*a*e1*u + 1/2*k2*a*g - 1/8*k2*a*u**2*x + 1/4*k2*a1*e*u + 1/2*k2*e**2*v - 1/2*k2*e*c - 1/8*k2*e*u**2*y + 1/2*k2*v*I + 1/2*a**3*e*l**2 + 5*a**3*e*l*u + 1/2*a**3*e*l1 + 19/2*a**3*e*u**2 + 5/2*a**3*e*u1 + 1/8*a**3*e*x**2 + 1/8*a**3*e*y**2 + a**3*e1*l + 5*a**3*e1*u + 1/2*a**3*e2 + 1/6*a**3*l**2*x + 5/3*a**3*l*u*x + 1/6*a**3*l*x1 + 1/6*a**3*l1*x + 19/6*a**3*u**2*x + 5/6*a**3*u*x1 + 5/6*a**3*u1*x + 1/24*a**3*x**3 + 1/24*a**3*x*y**2 + 1/24*a**3*x2 + 3*a**2*a1*e*l + 15*a**2*a1*e*u + 3*a**2*a1*e1 + a**2*a1*l*x + 5*a**2*a1*u*x + 1/2*a**2*a1*x1 + 3/2*a**2*a2*e + 1/2*a**2*a2*x - 1/2*a**2*e*l**2*y - 4*a**2*e*l*u*y - 1/2*a**2*e*l*y1 - 1/2*a**2*e*l1*y - 8*a**2*e*u**2*y - 2*a**2*e*u*y1 - 2*a**2*e*u1*y - 1/8*a**2*e*x**2*y - 1/8*a**2*e*y**3 - 1/8*a**2*e*y2 - a**2*e1*l*y - 4*a**2*e1*u*y - 1/2*a**2*e1*y1 - 1/2*a**2*e2*y - 1/2*a**2*l**2*v - 1/4*a**2*l**2*x*y - 7*a**2*l*u*v - 2*a**2*l*u*x*y - a**2*l*v1 - 1/4*a**2*l*x*y1 - 1/4*a**2*l*x1*y - 1/2*a**2*l1*v - 1/4*a**2*l1*x*y - 25/2*a**2*u**2*v - 4*a**2*u**2*x*y - 7*a**2*u*v1 - a**2*u*x*y1 - a**2*u*x1*y - 7/2*a**2*u1*v - a**2*u1*x*y - 1/8*a**2*v*x**2 - 1/8*a**2*v*y**2 - 1/2*a**2*v2 - 1/16*a**2*x**3*y - 1/16*a**2*x*y**3 - 1/16*a**2*x*y2 - 5/48*a**2*x1*y1 - 1/16*a**2*x2*y + 3*a*a1**2*e + a*a1**2*x - 2*a*a1*e*l*y - 8*a*a1*e*u*y - a*a1*e*y1 - 2*a*a1*e1*y - 2*a*a1*l*v - a*a1*l*x*y - 14*a*a1*u*v - 4*a*a1*u*x*y - 2*a*a1*v1 - 1/2*a*a1*x*y1 - 1/2*a*a1*x1*y - a*a2*e*y - a*a2*v - 1/2*a*a2*x*y - 1/2*a*e**3*l**2 - 3*a*e**3*l*u - 1/2*a*e**3*l1 - 13/2*a*e**3*u**2 - 3/2*a*e**3*u1 - 1/8*a*e**3*x**2 - 1/8*a*e**3*y**2 - 3*a*e**2*e1*l - 9*a*e**2*e1*u - 3/2*a*e**2*e2 - 1/2*a*e**2*l**2*x - 4*a*e**2*l*u*x - 1/2*a*e**2*l*x1 - 1/2*a*e**2*l1*x - 8*a*e**2*u**2*x - 2*a*e**2*u*x1 - 2*a*e**2*u1*x - 1/8*a*e**2*x**3 - 1/8*a*e**2*x*y**2 - 1/8*a*e**2*x2 - 3*a*e*e1**2 - 2*a*e*e1*l*x - 8*a*e*e1*u*x - a*e*e1*x1 - a*e*e2*x - 1/2*a*e*l**2*x**2 + 1/2*a*e*l**2*y**2 + 1/2*a*e*l**2*I + 1/2*a*e*l**2*V + 2*a*e*l*u**3 - 5/2*a*e*l*u*x**2 + 5/2*a*e*l*u*y**2 - 5*a*e*l*u*I - 2*a*e*l*u*J + a*e*l*u*V - a*e*l*x*x1 + a*e*l*y*y1 + a*e*l*I1 + a*e*l*V1 - 1/2*a*e*l1*x**2 + 1/2*a*e*l1*y**2 + 1/2*a*e*l1*I + 1/2*a*e*l1*V + 5/2*a*e*u**4 + 3*a*e*u**2*u1 - 21/4*a*e*u**2*x**2 + 21/4*a*e*u**2*y**2 - 11/2*a*e*u**2*I - a*e*u**2*J + 7/2*a*e*u**2*V - 5/2*a*e*u*x*x1 + 5/2*a*e*u*y*y1 - 5*a*e*u*I1 - 2*a*e*u*J1 + a*e*u*V1 - 5/4*a*e*u1*x**2 + 5/4*a*e*u1*y**2 - 5/2*a*e*u1*I - a*e*u1*J + 1/2*a*e*u1*V - 1/8*a*e*x**4 + 1/8*a*e*x**2*I + 1/8*a*e*x**2*V - 1/4*a*e*x*x2 - 5/24*a*e*x1**2 + 1/8*a*e*y**4 + 1/8*a*e*y**2*I + 1/8*a*e*y**2*V + 1/4*a*e*y*y2 + 5/24*a*e*y1**2 + 1/2*a*e*I2 + 1/2*a*e*V2 - a*e1**2*x - 3/4*a*e1*l**2*u - 3/4*a*e1*l*u**2 - 3/4*a*e1*l*u1 - a*e1*l*x**2 + a*e1*l*y**2 + a*e1*l*I + a*e1*l*V - 3/4*a*e1*l1*u + 1/4*a*e1*u**3 - 3/4*a*e1*u*u1 - 41/16*a*e1*u*x**2 + 39/16*a*e1*u*y**2 - 5*a*e1*u*I - 2*a*e1*u*J + a*e1*u*V - 1/4*a*e1*u2 - a*e1*x*x1 + a*e1*y*y1 + a*e1*I1 + a*e1*V1 - 5/4*a*e2*l*u - 5/8*a*e2*u**2 - 5/8*a*e2*u1 - 1/2*a*e2*x**2 + 1/2*a*e2*y**2 + 1/2*a*e2*I + 1/2*a*e2*V - 1/2*a*e3*u + 1/2*a*g*l**2 + a*g*l*u + 1/2*a*g*l1 + 7/2*a*g*u**2 + 1/2*a*g*u1 + 1/8*a*g*x**2 + 1/8*a*g*y**2 + a*g1*l + a*g1*u + 1/2*a*g2 - 3/4*a*l**2*u**2*x + 1/2*a*l**2*v*y - 1/2*a*l**2*x*I + 1/2*a*l*u**3*x - 7/8*a*l*u**2*x1 - 3/2*a*l*u*u1*x + 3*a*l*u*v*y - a*l*u*x**3 + a*l*u*x*y**2 - a*l*u*x*I + a*l*u*x*V + 1/2*a*l*v*y1 + a*l*v1*y - a*l*x*I1 - 1/2*a*l*x1*I - 3/4*a*l1*u**2*x + 1/2*a*l1*v*y - 1/2*a*l1*x*I + 7/8*a*u**4*x + 7/24*a*u**3*x1 + 3/4*a*u**2*u1*x + 13/2*a*u**2*v*y - 17/16*a*u**2*x**3 + 31/16*a*u**2*x*y**2 - 7/2*a*u**2*x*I - a*u**2*x*J + 3/2*a*u**2*x*V - 9/32*a*u**2*x2 - 7/8*a*u*u1*x1 - 1/2*a*u*u2*x + 3/2*a*u*v*y1 + 3*a*u*v1*y - 3/2*a*u*x**2*x1 + a*u*x*y*y1 - a*u*x*I1 + a*u*x*V1 + 1/2*a*u*x1*y**2 - 1/2*a*u*x1*I + 1/2*a*u*x1*V - 3/8*a*u1**2*x + 3/2*a*u1*v*y - 1/2*a*u1*x**3 + 1/2*a*u1*x*y**2 - 1/2*a*u1*x*I + 1/2*a*u1*x*V + 1/8*a*v*x**2*y + 1/8*a*v*y**3 + 1/8*a*v*y2 + 1/2*a*v1*y1 + 1/2*a*v2*y - 1/8*a*x**3*I - 1/8*a*x*y**2*I - 1/2*a*x*I2 - 1/2*a*x1*I1 - 1/8*a*x2*I - a1**2*e*y - a1**2*v - 1/2*a1**2*x*y - a1*e**3*l - 3*a1*e**3*u - 3*a1*e**2*e1 - a1*e**2*l*x - 4*a1*e**2*u*x - 1/2*a1*e**2*x1 - 2*a1*e*e1*x + 3/4*a1*e*l**2*u + 15/4*a1*e*l*u**2 + 3/4*a1*e*l*u1 - a1*e*l*x**2 + a1*e*l*y**2 + a1*e*l*I + a1*e*l*V + 3/4*a1*e*l1*u + 27/4*a1*e*u**3 + 15/4*a1*e*u*u1 - 39/16*a1*e*u*x**2 + 41/16*a1*e*u*y**2 - 5*a1*e*u*I - 2*a1*e*u*J + a1*e*u*V + 1/4*a1*e*u2 - a1*e*x*x1 + a1*e*y*y1 + a1*e*I1 + a1*e*V1 + 1/2*a1*e1*l*u + 13/4*a1*e1*u**2 + 1/4*a1*e1*u1 - a1*e1*x**2 + a1*e1*y**2 + a1*e1*I + a1*e1*V + a1*g*l + a1*g*u + a1*g1 + 3/4*a1*l*u**2*x + a1*l*v*y - a1*l*x*I + 11/4*a1*u**3*x + 5/8*a1*u**2*x1 + 3/4*a1*u*u1*x + 3*a1*u*v*y - a1*u*x**3 + a1*u*x*y**2 - a1*u*x*I + a1*u*x*V + 1/2*a1*v*y1 + a1*v1*y - a1*x*I1 - 1/2*a1*x1*I - 1/2*a2*e**3 - 1/2*a2*e**2*x + 5/4*a2*e*l*u + 25/8*a2*e*u**2 + 5/8*a2*e*u1 - 1/2*a2*e*x**2 + 1/2*a2*e*y**2 + 1/2*a2*e*I + 1/2*a2*e*V + a2*e1*u + 1/2*a2*g + 9/8*a2*u**2*x + 1/2*a2*v*y - 1/2*a2*x*I + 1/2*a3*e*u + 1/6*e**3*l**2*y + 5/3*e**3*l*u*y + 1/6*e**3*l*y1 + 1/6*e**3*l1*y + 19/6*e**3*u**2*y + 5/6*e**3*u*y1 + 5/6*e**3*u1*y + 1/24*e**3*x**2*y + 1/24*e**3*y**3 + 1/24*e**3*y2 + e**2*e1*l*y + 5*e**2*e1*u*y + 1/2*e**2*e1*y1 + 1/2*e**2*e2*y + 1/2*e**2*l**2*v + 1/4*e**2*l**2*x*y + 4*e**2*l*u*v + 2*e**2*l*u*x*y + e**2*l*v1 + 1/4*e**2*l*x*y1 + 1/4*e**2*l*x1*y + 1/2*e**2*l1*v + 1/4*e**2*l1*x*y + 8*e**2*u**2*v + 4*e**2*u**2*x*y + 4*e**2*u*v1 + e**2*u*x*y1 + e**2*u*x1*y + 2*e**2*u1*v + e**2*u1*x*y + 1/8*e**2*v*x**2 + 1/8*e**2*v*y**2 + 1/2*e**2*v2 + 1/16*e**2*x**3*y + 1/16*e**2*x*y**3 + 1/16*e**2*x*y2 + 5/48*e**2*x1*y1 + 1/16*e**2*x2*y + e*e1**2*y + 2*e*e1*l*v + e*e1*l*x*y + 8*e*e1*u*v + 4*e*e1*u*x*y + 2*e*e1*v1 + 1/2*e*e1*x*y1 + 1/2*e*e1*x1*y + e*e2*v + 1/2*e*e2*x*y - 1/2*e*c*l**2 - 3*e*c*l*u - 1/2*e*c*l1 - 13/2*e*c*u**2 - 3/2*e*c*u1 - 1/8*e*c*x**2 - 1/8*e*c*y**2 - e*c1*l - 3*e*c1*u - 1/2*e*c2 - 3/4*e*l**2*u**2*y + 1/2*e*l**2*v*x + 1/2*e*l**2*y*I - 3/2*e*l*u**3*y - 7/8*e*l*u**2*y1 - 3/2*e*l*u*u1*y + 3*e*l*u*v*x + e*l*u*x**2*y - e*l*u*y**3 + e*l*u*y*I - e*l*u*y*V + 1/2*e*l*v*x1 + e*l*v1*x + e*l*y*I1 + 1/2*e*l*y1*I - 3/4*e*l1*u**2*y + 1/2*e*l1*v*x + 1/2*e*l1*y*I - 13/8*e*u**4*y - 29/24*e*u**3*y1 - 9/4*e*u**2*u1*y + 13/2*e*u**2*v*x + 31/16*e*u**2*x**2*y - 17/16*e*u**2*y**3 + 7/2*e*u**2*y*I + e*u**2*y*J - 3/2*e*u**2*y*V - 9/32*e*u**2*y2 - 7/8*e*u*u1*y1 - 1/2*e*u*u2*y + 3/2*e*u*v*x1 + 3*e*u*v1*x + 1/2*e*u*x**2*y1 + e*u*x*x1*y - 3/2*e*u*y**2*y1 + e*u*y*I1 - e*u*y*V1 + 1/2*e*u*y1*I - 1/2*e*u*y1*V - 3/8*e*u1**2*y + 3/2*e*u1*v*x + 1/2*e*u1*x**2*y - 1/2*e*u1*y**3 + 1/2*e*u1*y*I - 1/2*e*u1*y*V + 1/8*e*v*x**3 + 1/8*e*v*x*y**2 + 1/8*e*v*x2 + 1/2*e*v1*x1 + 1/2*e*v2*x + 1/8*e*x**2*y*I + 1/8*e*y**3*I + 1/2*e*y*I2 + 1/2*e*y1*I1 + 1/8*e*y2*I + e1**2*v + 1/2*e1**2*x*y - e1*c*l - 3*e1*c*u - e1*c1 - 3/4*e1*l*u**2*y + e1*l*v*x + e1*l*y*I - 3/4*e1*u**3*y - 5/8*e1*u**2*y1 - 3/4*e1*u*u1*y + 3*e1*u*v*x + e1*u*x**2*y - e1*u*y**3 + e1*u*y*I - e1*u*y*V + 1/2*e1*v*x1 + e1*v1*x + e1*y*I1 + 1/2*e1*y1*I - 1/2*e2*c - 1/8*e2*u**2*y + 1/2*e2*v*x + 1/2*e2*y*I - c*l*u*x - 3/2*c*u**2*x - 1/2*c*u*x1 - 1/2*c*u1*x - c1*u*x - g*l*u*y - 3/2*g*u**2*y - 1/2*g*u*y1 - 1/2*g*u1*y - g1*u*y - d1*l*u - 3/2*d1*u**2 - 1/2*d1*u1 - d11*u + 1/2*l**2*v*I - l*u**3*v - 1/2*l*u**3*x*y - 3/4*l*u**2*v1 + l*u*v*x**2 - l*u*v*y**2 + l*u*v*I - l*u*v*V + l*u*x*y*I + l*v*I1 + l*v1*I + 1/2*l1*v*I - 5/4*u**4*v - 5/8*u**4*x*y - 7/4*u**3*v1 - 11/24*u**3*x*y1 - 7/24*u**3*x1*y - 3/2*u**2*u1*v - 3/4*u**2*u1*x*y + 5/4*u**2*v*x**2 - 5/4*u**2*v*y**2 + 7/2*u**2*v*I + u**2*v*J - 3/2*u**2*v*V - 5/8*u**2*v2 + 1/2*u**2*x**3*y - 1/2*u**2*x*y**3 + 3/2*u**2*x*y*I - 1/2*u**2*x*y*V - 3/4*u*u1*v1 + u*v*x*x1 - u*v*y*y1 + u*v*I1 - u*v*V1 + u*v1*x**2 - u*v1*y**2 + u*v1*I - u*v1*V + u*x*y*I1 + 1/2*u*x*y1*I + 1/2*u*x1*y*I + 1/2*u1*v*x**2 - 1/2*u1*v*y**2 + 1/2*u1*v*I - 1/2*u1*v*V + 1/2*u1*x*y*I + 1/8*v*x**2*I + 1/8*v*y**2*I + 1/2*v*I2 + v1*I1 + 1/2*v2*I

```

## E2

```text
E2[6] = 0

E2[5] = 0

E2[4] = -1/6*tau*a**4*u - 1/6*tau*a**3*a1 + tau*a**2*e**2*u + 1/2*tau*a**2*e*e1 + 1/2*tau*a*a1*e**2 - 1/6*tau*e**4*u - 1/6*tau*e**3*e1

E2[3] = -1/2*tau**2*a**3*e + 1/2*tau**2*a**2*v - 1/4*tau**2*a**2*x*y - 13/12*tau*a**4*u - 1/3*tau*a**3*a1 - 3/2*tau*a**3*u*y - 1/2*tau*a**2*a1*y + 21/4*tau*a**2*e**2*u + 2*tau*a**2*e*e1 - 3/2*tau*a**2*e*u*x - 1/2*tau*a**2*e1*x - 1/2*tau*a**2*u*x**2 + 1/2*tau*a**2*u*y**2 - 3*tau*a**2*u*I - tau*a**2*I1 + 5/2*tau*a*a1*e**2 - tau*a*a1*I + 4*tau*a*e*u*v + tau*a*e*v1 + tau*a*e1*v + tau*a1*e*v - 5/6*tau*e**4*u - 5/6*tau*e**3*e1 + 2*tau*e**2*u*I + 1/2*tau*e**2*I1 + tau*e*e1*I - a**5*e + 3/2*a**4*v - a**3*e**3 - a**3*e*u**2 - a**3*e1*u + a**3*g - 1/2*a**3*u**2*x - a**2*a1*e*u - 1/2*a**2*a1*e1 - 1/2*a**2*a1*u*x + 3/2*a**2*e**2*v + a**2*e*c + 1/2*a**2*e*u**2*y + 1/2*a**2*e1*u*y + 1/2*a**2*d1 - 1/2*a**2*d2 + 1/2*a**2*u**2*v + 1/4*a**2*u**2*x*y + 1/2*a**2*u*v1

E2[2] = 1/4*tau**4*a*e - 1/4*tau**4*v + 1/8*tau**4*x*y + tau**3*a**2*l - 7/8*tau**3*a**2*u - 3/4*tau**3*a*a1 + 1/2*tau**3*a*l*y + 1/4*tau**3*a*u*y - 1/8*tau**3*a*y1 + 1/8*tau**3*a1*y + tau**3*e**2*l - 9/8*tau**3*e**2*u - 1/4*tau**3*e*e1 - 1/2*tau**3*e*l*x + 5/4*tau**3*e*u*x + 1/8*tau**3*e*x1 + 3/8*tau**3*e1*x + 1/4*tau**3*u*x**2 - 1/4*tau**3*u*y**2 + 1/2*tau**3*u*I + 1/4*tau**3*I1 - 4*tau**2*a**3*e + 15/4*tau**2*a**2*v - 9/4*tau**2*a**2*x*y + 3/2*tau**2*a*e**3 + 1/4*tau**2*a*e*u**2 + tau**2*a*e*I + tau**2*a*e1*l - 3/2*tau**2*a*e1*u - 1/2*tau**2*a*e2 - 1/2*tau**2*a*g + 3/2*tau**2*a*l*u*x - 11/4*tau**2*a*u**2*x - 3/4*tau**2*a*u*x1 - 3/4*tau**2*a*u1*x - tau**2*a1*e*l + 5/2*tau**2*a1*e*u + 1/4*tau**2*a1*e1 - 1/2*tau**2*a1*u*x + 1/2*tau**2*a2*e - 7/4*tau**2*e**2*v + 1/2*tau**2*e**2*x*y - 1/2*tau**2*e*c + 3/2*tau**2*e*l*u*y - 13/4*tau**2*e*u**2*y - 3/4*tau**2*e*u*y1 - 3/4*tau**2*e*u1*y - tau**2*e1*u*y - 1/4*tau**2*d1 + 1/4*tau**2*d2 - 1/4*tau**2*u**2*x*y - 1/4*tau**2*u*v1 - tau**2*v*I + 1/2*tau**2*x*y*I - 71/12*tau*a**4*u + 5/6*tau*a**3*a1 - 12*tau*a**3*u*y + 3/4*tau*a**3*y1 - 15/4*tau*a**2*a1*y + 35/4*tau*a**2*e**2*u - 3/2*tau*a**2*e*e1 - 12*tau*a**2*e*u*x + 3/4*tau*a**2*e*x1 - 15/4*tau*a**2*e1*x - 9/8*tau*a**2*u**3 - 1/2*tau*a**2*u*u1 - 4*tau*a**2*u*x**2 + 4*tau*a**2*u*y**2 - 37/2*tau*a**2*u*I - 3*tau*a**2*u*V + 1/2*tau*a**2*x*x1 - 1/2*tau*a**2*y*y1 - 7*tau*a**2*I1 - tau*a**2*V1 + 2*tau*a*a1*e**2 - 9/4*tau*a*a1*u**2 - 1/2*tau*a*a1*u1 - 6*tau*a*a1*I - tau*a*a1*V - 1/2*tau*a*a2*u + 3*tau*a*e**2*u*y + 8*tau*a*e*u*v + 2*tau*a*e*v1 + 2*tau*a*e1*v + 4*tau*a*c*u + tau*a*c1 - 1/4*tau*a*u**3*y + 1/8*tau*a*u**2*y1 + 1/4*tau*a*u*u1*y + 3*tau*a*u*y*I - 1/2*tau*a1**2*u + tau*a1*e**2*y + 2*tau*a1*e*v + tau*a1*c - 1/8*tau*a1*u**2*y + tau*a1*y*I - 25/6*tau*e**4*u - 8/3*tau*e**3*e1 + 3*tau*e**3*u*x + tau*e**2*e1*x - 7/8*tau*e**2*u**3 - 1/2*tau*e**2*u*u1 + tau*e**2*u*x**2 - tau*e**2*u*y**2 + 23/2*tau*e**2*u*I + 2*tau*e**2*u*V + 7/2*tau*e**2*I1 + 1/2*tau*e**2*V1 - 11/4*tau*e*e1*u**2 - 1/2*tau*e*e1*u1 + 6*tau*e*e1*I + tau*e*e1*V - 1/2*tau*e*e2*u + 4*tau*e*g*u + tau*e*g1 - 5/4*tau*e*u**3*x - 1/8*tau*e*u**2*x1 - 1/4*tau*e*u*u1*x + 3*tau*e*u*x*I - 1/2*tau*e1**2*u + tau*e1*g - 3/8*tau*e1*u**2*x + tau*e1*x*I - 1/4*tau*u**3*x**2 + 1/4*tau*u**3*y**2 - 1/2*tau*u**3*I - 1/4*tau*u**2*I1 + 2*tau*u*v**2 + tau*u*x**2*I - tau*u*y**2*I + tau*v*v1 - 9*a**5*e + 27/2*a**4*v - 7*a**3*e**3 + 2*a**3*e*l*u - 15/2*a**3*e*u**2 + a**3*e*u1 + 2*a**3*e*I + a**3*e1*l - 7*a**3*e1*u + 1/2*a**3*e2 + 9*a**3*g + a**3*l*u*x - 7/2*a**3*u**2*x + 1/2*a**3*u*x1 + 1/2*a**3*u1*x + a**2*a1*e*l - 7*a**2*a1*e*u - 7/2*a**2*a1*e1 + 1/2*a**2*a1*l*x - 7/2*a**2*a1*u*x + 1/4*a**2*a1*x1 + 1/2*a**2*a2*e + 1/4*a**2*a2*x + 21/2*a**2*e**2*v + 9*a**2*e*c - a**2*e*l*u*y + 7/2*a**2*e*u**2*y - 1/2*a**2*e*u*y1 - 1/2*a**2*e*u1*y - 1/2*a**2*e1*l*y + 7/2*a**2*e1*u*y - 1/4*a**2*e1*y1 - 1/4*a**2*e2*y + 9/2*a**2*d1 - 9/2*a**2*d2 - a**2*l*u*v - 1/2*a**2*l*u*x*y - 1/2*a**2*l*v1 + 17/4*a**2*u**2*v + 7/4*a**2*u**2*x*y + 7/2*a**2*u*v1 - 1/4*a**2*u*x*y1 - 1/4*a**2*u*x1*y - 1/2*a**2*u1*v - 1/4*a**2*u1*x*y - 3*a**2*v*I - 1/4*a**2*v2 + 2*a*e**5 + 3/2*a*e**3*u**2 + 2*a*e**3*I + 2*a*e**2*e1*u - 2*a*e**2*g + a*e**2*u**2*x - 1/2*a*e*u**4 + 2*a*e*u**2*I - 1/2*a*e1*u**3 + 2*a*e1*u*I + 1/2*a*g*u**2 - 2*a*g*I - 1/4*a*u**4*x + a*u**2*x*I + 2*a1*e**3*u + a1*e**2*e1 + a1*e**2*u*x - 1/2*a1*e*u**3 + 2*a1*e*u*I - 1/4*a1*e1*u**2 + a1*e1*I - 1/4*a1*u**3*x + a1*u*x*I - 3*e**4*v - 2*e**3*c - e**3*u**2*y - e**2*e1*u*y - e**2*d1 + e**2*d2 - 1/4*e**2*u**2*v - 1/2*e**2*u**2*x*y - e**2*u*v1 - 3*e**2*v*I + 1/2*e*c*u**2 - 2*e*c*I + 1/4*e*u**4*y - e*u**2*y*I + 1/4*e1*u**3*y - e1*u*y*I + 1/4*d1*u**2 - d1*I - 1/4*d2*u**2 + d2*I + 1/4*u**4*v + 1/8*u**4*x*y + 1/4*u**3*v1 - u**2*v*I - 1/2*u**2*x*y*I - u*v1*I

E2[1] = 3/4*tau**5*l - 3/8*tau**5*u + 3/4*tau**4*a*e + 5/6*tau**4*a*x + 5/6*tau**4*e*y - 3/4*tau**4*v + 3/8*tau**4*x*y + 2*tau**3*a**2*l + 11/8*tau**3*a**2*u - 1/4*tau**3*a*a1 + 3*tau**3*a*l*y - 7/2*tau**3*a*u*y - 25/24*tau**3*a*y1 - 5/8*tau**3*a1*y + 2*tau**3*e**2*l + 5/8*tau**3*e**2*u + 5/4*tau**3*e*e1 - 3*tau**3*e*l*x + 13/2*tau**3*e*u*x + 7/24*tau**3*e*x1 + 11/8*tau**3*e1*x - 3/4*tau**3*l*u**2 - 1/2*tau**3*l*u1 - 7/4*tau**3*l*x**2 - 7/4*tau**3*l*y**2 + 1/12*tau**3*u**3 + 7/8*tau**3*u*u1 + 19/6*tau**3*u*x**2 + 13/6*tau**3*u*y**2 + 3/2*tau**3*u*I + 1/2*tau**3*u*V + 1/24*tau**3*u2 + 1/8*tau**3*x*x1 + 5/8*tau**3*y*y1 + 3/4*tau**3*I1 + 1/4*tau**3*V1 - 7/2*tau**2*a**3*e + 17/8*tau**2*a**3*x - 25/8*tau**2*a**2*e*y + 1/4*tau**2*a**2*v - 239/48*tau**2*a**2*x*y + 3/2*tau**2*a*e**3 - 2*tau**2*a*e**2*x - 5/2*tau**2*a*e*l*u + 5/4*tau**2*a*e*u**2 - 1/4*tau**2*a*e*u1 + 3*tau**2*a*e*I + tau**2*a*e*V + 5/2*tau**2*a*e1*l - 13/2*tau**2*a*e1*u - 7/4*tau**2*a*e2 + 3/2*tau**2*a*g + 5/4*tau**2*a*l*u*x - 3/4*tau**2*a*l*x1 - 17/4*tau**2*a*u**2*x - 5/8*tau**2*a*u*x1 - 17/8*tau**2*a*u1*x + 3*tau**2*a*v*y - 2*tau**2*a*x*y**2 + 3/8*tau**2*a*x2 - 7/2*tau**2*a1*e*l + 17/2*tau**2*a1*e*u + 1/4*tau**2*a1*e1 - 11/4*tau**2*a1*l*x + 35/8*tau**2*a1*u*x + 1/2*tau**2*a1*x1 + 5/4*tau**2*a2*e + 5/8*tau**2*a2*x + tau**2*e**3*y + 3/4*tau**2*e**2*v + tau**2*e**2*x*y - 9/2*tau**2*e*c + 9/4*tau**2*e*l*u*y - 3/4*tau**2*e*l*y1 - 19/4*tau**2*e*u**2*y - 1/8*tau**2*e*u*y1 - 13/8*tau**2*e*u1*y + 3*tau**2*e*v*x - 2*tau**2*e*x**2*y + 3/8*tau**2*e*y2 - 9/4*tau**2*e1*l*y + 31/8*tau**2*e1*u*y + 3/4*tau**2*e1*y1 + 7/8*tau**2*e2*y - tau**2*c*x - tau**2*g*y - 7/4*tau**2*d1 - 1/4*tau**2*d2 + 2*tau**2*l*u*v - 1/2*tau**2*l*u*x*y + 1/4*tau**2*l*v1 - tau**2*u**2*v + 1/4*tau**2*u**2*x*y - 3/4*tau**2*u*v1 - 3/8*tau**2*u*x*y1 + 9/8*tau**2*u*x1*y + 1/4*tau**2*u1*x*y + 1/2*tau**2*v*x**2 - 1/2*tau**2*v*y**2 - 3*tau**2*v*I - tau**2*v*V + 1/8*tau**2*v2 - 1/2*tau**2*x**3*y + 1/2*tau**2*x*y**3 + 3/2*tau**2*x*y*I + 1/2*tau**2*x*y*V - 11/2*tau*a**4*u + 3*tau*a**3*a1 + 1/4*tau*a**3*l*y - 12*tau*a**3*u*y + 21/4*tau*a**3*y1 + 3/2*tau*a**2*a1*y - 14*tau*a**2*e**2*u - 13*tau*a**2*e*e1 + 1/4*tau*a**2*e*l*x - 9*tau*a**2*e*u*x + 21/4*tau*a**2*e*x1 - 7/2*tau*a**2*e1*x + 1/4*tau*a**2*l*u**2 + 1/2*tau*a**2*l*u1 + 1/8*tau*a**2*l*x**2 - 1/8*tau*a**2*l*y**2 + 1/2*tau*a**2*l1*u + 7/8*tau*a**2*u**3 - 3/8*tau*a**2*u*u1 - 4*tau*a**2*u*x**2 - 2*tau*a**2*u*y**2 - 57/2*tau*a**2*u*I - 6*tau*a**2*u*J - 19/2*tau*a**2*u*V + 1/4*tau*a**2*u2 + 167/48*tau*a**2*x*x1 - 167/48*tau*a**2*y*y1 - 12*tau*a**2*I1 - 2*tau*a**2*J1 - 4*tau*a**2*V1 - 7*tau*a*a1*e**2 + 4*tau*a*a1*e*x + 3/2*tau*a*a1*l*u + 1/2*tau*a*a1*l1 + 3/4*tau*a*a1*u**2 - 5/4*tau*a*a1*u1 + tau*a*a1*x**2 - 4*tau*a*a1*y**2 - 9*tau*a*a1*I - 2*tau*a*a1*J - 3*tau*a*a1*V + 1/2*tau*a*a2*l + 1/4*tau*a*a3 - 3*tau*a*e**2*u*y - 3/2*tau*a*e**2*y1 - 4*tau*a*e*e1*y + 32*tau*a*e*u*v - 20*tau*a*e*u*x*y + 2*tau*a*e1*v - 4*tau*a*e1*x*y + 6*tau*a*c*u + 3*tau*a*c1 - 1/2*tau*a*l*u**2*y - 1/4*tau*a*l*u*y1 - 1/4*tau*a*l*u1*y - 1/4*tau*a*l1*u*y + 5/3*tau*a*u**3*y + 1/2*tau*a*u**2*y1 + 7/2*tau*a*u*u1*y - 9*tau*a*u*v*x - 5*tau*a*u*x**2*y + 5*tau*a*u*y**3 + 3*tau*a*u*y*V - 1/8*tau*a*u*y2 - 1/4*tau*a*u1*y1 - 1/8*tau*a*u2*y - 2*tau*a*v1*x - 3*tau*a*y*I1 - 3/2*tau*a*y1*I - 1/2*tau*a1**2*l + 3/2*tau*a1**2*u + 3/4*tau*a1*a2 + 1/2*tau*a1*e**2*y + 2*tau*a1*e*v - 4*tau*a1*e*x*y + tau*a1*c + 5/4*tau*a1*l*u*y + 5/4*tau*a1*u**2*y - 3/8*tau*a1*u*y1 + 3/8*tau*a1*u1*y - tau*a1*v*x - tau*a1*x**2*y + tau*a1*y**3 + 3/2*tau*a1*y*I + tau*a1*y*V + 3/4*tau*a2*u*y - 5/2*tau*e**4*u - 3*tau*e**3*e1 - 3/2*tau*e**3*x1 - 9/2*tau*e**2*e1*x + 3/4*tau*e**2*l*u**2 + 1/2*tau*e**2*l*u1 + 1/2*tau*e**2*l1*u + 1/8*tau*e**2*u**3 - 9/8*tau*e**2*u*u1 - 6*tau*e**2*u*x**2 + 33/2*tau*e**2*u*I + 4*tau*e**2*u*J + 11/2*tau*e**2*u*V + 1/4*tau*e**2*u2 - tau*e**2*x*x1 + tau*e**2*y*y1 + 6*tau*e**2*I1 + tau*e**2*J1 + 2*tau*e**2*V1 + 1/2*tau*e*e1*l*u + 1/2*tau*e*e1*l1 + 5/4*tau*e*e1*u**2 - 3/4*tau*e*e1*u1 - 4*tau*e*e1*x**2 + tau*e*e1*y**2 + 9*tau*e*e1*I + 2*tau*e*e1*J + 3*tau*e*e1*V + 1/2*tau*e*e2*l + tau*e*e2*u + 1/4*tau*e*e3 + 6*tau*e*g*u + 3*tau*e*g1 - 5/2*tau*e*l*u**2*x + 1/4*tau*e*l*u*x1 + 1/4*tau*e*l*u1*x + 1/4*tau*e*l1*u*x + 13/3*tau*e*u**3*x + 13/4*tau*e*u**2*x1 + tau*e*u*u1*x + 9*tau*e*u*v*y - 5*tau*e*u*x**3 + 5*tau*e*u*x*y**2 + 3*tau*e*u*x*V + 1/8*tau*e*u*x2 + 1/4*tau*e*u1*x1 + 1/8*tau*e*u2*x + 2*tau*e*v1*y - 3*tau*e*x*I1 - 3/2*tau*e*x1*I - 1/2*tau*e1**2*l + 5/2*tau*e1**2*u + 3/4*tau*e1*e2 + tau*e1*g - 9/4*tau*e1*l*u*x + 4*tau*e1*u**2*x + 11/8*tau*e1*u*x1 + 1/8*tau*e1*u1*x + tau*e1*v*y - tau*e1*x**3 + tau*e1*x*y**2 + 3/2*tau*e1*x*I + tau*e1*x*V + 1/4*tau*e2*u*x - 3*tau*c*u*y - tau*c1*y + 3*tau*g*u*x + tau*g1*x + 1/3*tau*l**2*u**3 - 1/2*tau*l*u**4 - 1/2*tau*l*u**2*u1 - 3/2*tau*l*u**2*x**2 - 1/2*tau*l*u**2*y**2 - tau*l*u**2*I - 1/2*tau*l*u*I1 - 1/6*tau*l1*u**3 + 1/8*tau*u**5 + 3/8*tau*u**3*u1 + 2*tau*u**3*x**2 + 3/2*tau*u**3*I - 1/2*tau*u**3*V + 1/8*tau*u**2*u2 + 15/8*tau*u**2*x*x1 - 5/8*tau*u**2*y*y1 + 7/4*tau*u**2*I1 - 1/4*tau*u**2*V1 + 3/8*tau*u*u1*x**2 - 9/8*tau*u*u1*y**2 + 3/2*tau*u*u1*I - 2*tau*u*v**2 + 4*tau*u*v*x*y - tau*u*x**4 + tau*u*x**2*y**2 + tau*u*x**2*V - tau*u*y**4 - tau*u*y**2*V + 1/2*tau*u*I2 + 1/4*tau*u1*I1 + tau*v*v1 + tau*v1*x*y - tau*x**2*I1 - tau*x*x1*I + tau*y**2*I1 + tau*y*y1*I - k2*a**3*e + 1/2*k2*a**2*v - 10*a**5*e + 13*a**4*v - 12*a**3*e**3 - a**3*e*l**2 + 13*a**3*e*l*u - a**3*e*l1 + 11/2*a**3*e*u**2 + 13/2*a**3*e*u1 - 1/4*a**3*e*x**2 - 1/4*a**3*e*y**2 + 6*a**3*e*I + 2*a**3*e*V + 6*a**3*e1*l + 3*a**3*e2 + 18*a**3*g - 1/2*a**3*l**2*x + 6*a**3*l*u*x - 1/2*a**3*l*x1 - 1/2*a**3*l1*x + a**3*u**2*x + 3*a**3*u*x1 + 3*a**3*u1*x - 1/8*a**3*x**3 - 1/8*a**3*x*y**2 - 1/8*a**3*x2 + 6*a**2*a1*e*l + 12*a**2*a1*e*u + 2*a**2*a1*e1 + 3*a**2*a1*l*x + 3*a**2*a1*u*x + 3/2*a**2*a1*x1 + 3*a**2*a2*e + 3/2*a**2*a2*x + 18*a**2*e**2*v + 2*a**2*e*c + 1/2*a**2*e*l**2*y - 6*a**2*e*l*u*y + 1/2*a**2*e*l*y1 + 1/2*a**2*e*l1*y - 7*a**2*e*u**2*y - 3*a**2*e*u*y1 - 3*a**2*e*u1*y + 1/8*a**2*e*x**2*y + 1/8*a**2*e*y**3 + 1/8*a**2*e*y2 - 3*a**2*e1*l*y - 4*a**2*e1*u*y - 3/2*a**2*e1*y1 - 3/2*a**2*e2*y + 5*a**2*d1 - 5*a**2*d2 + 1/2*a**2*l**2*v + 1/4*a**2*l**2*x*y - 15/2*a**2*l*u*v - 3*a**2*l*u*x*y - 3*a**2*l*v1 + 1/4*a**2*l*x*y1 + 1/4*a**2*l*x1*y + 1/2*a**2*l1*v + 1/4*a**2*l1*x*y - 49/4*a**2*u**2*v - 7/2*a**2*u**2*x*y - 5*a**2*u*v1 - 3/2*a**2*u*x*y1 - 3/2*a**2*u*x1*y - 15/4*a**2*u1*v - 3/2*a**2*u1*x*y + 1/8*a**2*v*x**2 + 1/8*a**2*v*y**2 - 9*a**2*v*I - 3*a**2*v*V - 3/2*a**2*v2 + 1/16*a**2*x**3*y + 1/16*a**2*x*y**3 + 1/16*a**2*x*y2 + 5/48*a**2*x1*y1 + 1/16*a**2*x2*y + 2*a*a1**2*e + a*a1**2*x - 10*a*a1*e*u*y - 4*a*a1*e1*y - 16*a*a1*u*v - 5*a*a1*u*x*y - 3*a*a1*v1 - 2*a*e**5 - 3*a*e**3*l*u - 13/2*a*e**3*u**2 - 3/2*a*e**3*u1 + 6*a*e**3*I + 2*a*e**3*V - 2*a*e**2*e1*l - 10*a*e**2*e1*u - a*e**2*e2 + 10*a*e**2*g - 2*a*e**2*l*u*x - 9*a*e**2*u**2*x - a*e**2*u*x1 - a*e**2*u1*x - 2*a*e*e1**2 - 10*a*e*e1*u*x + 2*a*e*l*u**3 - 4*a*e*l*u*I + 5/2*a*e*u**4 + 3*a*e*u**2*u1 - 6*a*e*u**2*x**2 + 6*a*e*u**2*y**2 - 6*a*e*u**2*I + 2*a*e*u**2*V - 4*a*e*u*I1 - 2*a*e*u1*I - a*e1**2*x + 3/2*a*e1*l*u**2 - 2*a*e1*l*I + 3/2*a*e1*u**3 + 3/2*a*e1*u*u1 - 2*a*e1*u*x**2 + 5*a*e1*u*y**2 - 2*a*e1*u*I + 2*a*e1*u*V - 2*a*e1*I1 + 1/4*a*e2*u**2 - a*e2*I + 12*a*c*v - a*g*l*u + 9/2*a*g*u**2 - 1/2*a*g*u1 - 6*a*g*I - 2*a*g*V + 2*a*g1*u - 4*a*r2 + a*l*u**3*x - 2*a*l*u*x*I + 5/4*a*u**4*x + 7/12*a*u**3*x1 + 3/2*a*u**2*u1*x + 8*a*u**2*v*y - a*u**2*x**3 + 3*a*u**2*x*y**2 - 3*a*u**2*x*I + a*u**2*x*V + 5*a*u*v1*y - 2*a*u*x*I1 - a*u*x1*I - a*u1*x*I - a1**2*e*y - a1**2*v - 1/2*a1**2*x*y - 2*a1*e**3*l - 2*a1*e**3*u - 4*a1*e**2*e1 - a1*e**2*l*x - 6*a1*e**2*u*x - 1/2*a1*e**2*x1 - 4*a1*e*e1*x + 3/2*a1*e*l*u**2 - 2*a1*e*l*I + 11/2*a1*e*u**3 + 3/2*a1*e*u*u1 - 5*a1*e*u*x**2 + 2*a1*e*u*y**2 - 2*a1*e*u*I + 2*a1*e*u*V - 2*a1*e*I1 + 1/2*a1*e1*l*u + 13/4*a1*e1*u**2 + 1/4*a1*e1*u1 - a1*e1*x**2 + a1*e1*y**2 + a1*e1*I + a1*e1*V + 2*a1*g*u + a1*g1 + 3/4*a1*l*u**2*x - a1*l*x*I + 11/4*a1*u**3*x + 5/8*a1*u**2*x1 + 3/4*a1*u*u1*x + 3*a1*u*v*y - a1*u*x**3 + a1*u*x*y**2 - a1*u*x*I + a1*u*x*V + a1*v1*y - a1*x*I1 - 1/2*a1*x1*I - a2*e**3 - 1/2*a2*e**2*x + 9/4*a2*e*u**2 - a2*e*I + a2*e1*u + 9/8*a2*u**2*x - 1/2*a2*x*I + 5*e**4*v - 6*e**3*c + 2*e**3*l*u*y + 3*e**3*u**2*y + e**3*u*y1 + e**3*u1*y + e**2*e1*l*y + 5*e**2*e1*u*y + 1/2*e**2*e1*y1 + 1/2*e**2*e2*y + e**2*d1 - e**2*d2 + 1/2*e**2*l*u*v + e**2*l*u*x*y + e**2*l*v1 + 39/4*e**2*u**2*v + 9/2*e**2*u**2*x*y + 4*e**2*u*v1 + 1/2*e**2*u*x*y1 + 1/2*e**2*u*x1*y + 1/4*e**2*u1*v + 1/2*e**2*u1*x*y - 9*e**2*v*I - 3*e**2*v*V + 1/2*e**2*v2 + e*e1**2*y + 10*e*e1*u*v + 5*e*e1*u*x*y + 3*e*e1*v1 - e*c*l*u - 15/2*e*c*u**2 - 1/2*e*c*u1 - 6*e*c*I - 2*e*c*V - 4*e*c1*u - 12*e*g*v + 4*e*r1 - e*l*u**3*y + 2*e*l*u*y*I - 5/4*e*u**4*y - 11/12*e*u**3*y1 - 3/2*e*u**2*u1*y + 8*e*u**2*v*x + 3*e*u**2*x**2*y - e*u**2*y**3 + 3*e*u**2*y*I - e*u**2*y*V + 5*e*u*v1*x + 2*e*u*y*I1 + e*u*y1*I + e*u1*y*I + e1**2*v + 1/2*e1**2*x*y - 4*e1*c*u - e1*c1 - 3/4*e1*l*u**2*y + e1*l*y*I - 3/4*e1*u**3*y - 5/8*e1*u**2*y1 - 3/4*e1*u*u1*y + 3*e1*u*v*x + e1*u*x**2*y - e1*u*y**3 + e1*u*y*I - e1*u*y*V + e1*v1*x + e1*y*I1 + 1/2*e1*y1*I - 1/8*e2*u**2*y + 1/2*e2*y*I - 2*c*u**2*x - c1*u*x - 2*g*u**2*y - g1*u*y - 1/2*d1*l*u - 7/4*d1*u**2 - 1/4*d1*u1 - 3*d1*I - d1*V - d11*u + 1/2*d2*l*u - 1/4*d2*u**2 + 1/4*d2*u1 + 3*d2*I + d2*V + t1 + t2 - l*u**3*v - 1/2*l*u**3*x*y - 3/4*l*u**2*v1 + 2*l*u*v*I + l*u*x*y*I + l*v1*I - 5/4*u**4*v - 5/8*u**4*x*y - 7/4*u**3*v1 - 11/24*u**3*x*y1 - 7/24*u**3*x1*y - 3/2*u**2*u1*v - 3/4*u**2*u1*x*y + 3/2*u**2*v*x**2 - 3/2*u**2*v*y**2 + 3*u**2*v*I - u**2*v*V - 5/8*u**2*v2 + 1/2*u**2*x**3*y - 1/2*u**2*x*y**3 + 3/2*u**2*x*y*I - 1/2*u**2*x*y*V - 3/4*u*u1*v1 + 2*u*v*I1 + u*v1*x**2 - u*v1*y**2 + u*v1*I - u*v1*V + u*x*y*I1 + 1/2*u*x*y1*I + 1/2*u*x1*y*I + u1*v*I + 1/2*u1*x*y*I + v1*I1 + 1/2*v2*I

```

## W3

```text
W3[8] = 0

W3[7] = -1/240*tau**2*a**5*e + 1/72*tau**2*a**3*e**3 - 1/240*tau**2*a*e**5 + 1/240*a**5*e*u**2 - 1/72*a**3*e**3*u**2 + 1/240*a*e**5*u**2

W3[6] = -1/12*tau**2*a**5*e + 1/240*tau**2*a**5*x - 1/48*tau**2*a**4*e*y - 1/48*tau**2*a**4*v + 5/18*tau**2*a**3*e**3 - 1/24*tau**2*a**3*e**2*x - 1/12*tau**2*a**3*e*I + 1/24*tau**2*a**2*e**3*y + 1/8*tau**2*a**2*e**2*v - 1/12*tau**2*a*e**5 + 1/48*tau**2*a*e**4*x + 1/12*tau**2*a*e**3*I - 1/240*tau**2*e**5*y - 1/48*tau**2*e**4*v + 1/120*tau*a**6*u + 1/120*tau*a**5*a1 - 1/120*tau*a**5*u*y - 1/8*tau*a**4*e**2*u - 1/24*tau*a**4*e*e1 - 1/24*tau*a**4*e*u*x - 1/12*tau*a**3*a1*e**2 + 1/12*tau*a**3*e**2*u*y + 1/8*tau*a**2*e**4*u + 1/12*tau*a**2*e**3*e1 + 1/12*tau*a**2*e**3*u*x + 1/24*tau*a*a1*e**4 - 1/24*tau*a*e**4*u*y - 1/120*tau*e**6*u - 1/120*tau*e**5*e1 - 1/120*tau*e**5*u*x - 1/120*a**5*e*l*u + 1/24*a**5*e*u**2 - 1/240*a**5*e*u1 - 1/120*a**5*e1*u - 1/240*a**5*u**2*x - 1/24*a**4*a1*e*u + 1/48*a**4*e*u**2*y + 1/48*a**4*u**2*v + 1/36*a**3*e**3*l*u - 5/36*a**3*e**3*u**2 + 1/72*a**3*e**3*u1 + 1/12*a**3*e**2*e1*u + 1/24*a**3*e**2*u**2*x + 1/12*a**3*e*u**2*I + 1/12*a**2*a1*e**3*u - 1/24*a**2*e**3*u**2*y - 1/8*a**2*e**2*u**2*v - 1/120*a*e**5*l*u + 1/24*a*e**5*u**2 - 1/240*a*e**5*u1 - 1/24*a*e**4*e1*u - 1/48*a*e**4*u**2*x - 1/12*a*e**3*u**2*I - 1/120*a1*e**5*u + 1/240*e**5*u**2*y + 1/48*e**4*u**2*v

W3[5] = -1/192*tau**6*a*e - 1/64*tau**5*a**2*u + 1/64*tau**5*e**2*u + 1/12*tau**4*a**3*e - 1/48*tau**4*a**3*x + 1/12*tau**4*a*e**3 + 5/64*tau**4*a*e*u**2 + 1/48*tau**4*e**3*y - 1/24*tau**3*a**4*u - 1/24*tau**3*a**3*a1 + 1/48*tau**3*a**3*u*y + 1/8*tau**3*a**2*e*e1 + 5/16*tau**3*a**2*e*u*x + 5/96*tau**3*a**2*u**3 - 1/8*tau**3*a*a1*e**2 + 5/16*tau**3*a*e**2*u*y + 1/24*tau**3*e**4*u + 1/24*tau**3*e**3*e1 + 1/48*tau**3*e**3*u*x - 5/96*tau**3*e**2*u**3 - 17/30*tau**2*a**5*e + 7/120*tau**2*a**5*x - 7/24*tau**2*a**4*e*y - 5/48*tau**2*a**4*v - 1/12*tau**2*a**4*x*y + 49/36*tau**2*a**3*e**3 - 7/12*tau**2*a**3*e**2*x + 1/12*tau**2*a**3*e*x**2 - 1/12*tau**2*a**3*e*y**2 - 1/6*tau**2*a**3*e*I + 1/6*tau**2*a**3*e*V + 1/24*tau**2*a**3*e1*u - 1/12*tau**2*a**3*g + 1/12*tau**2*a**3*u**2*x - 1/12*tau**2*a**3*v*y + 1/12*tau**2*a**3*x*I + 1/8*tau**2*a**2*a1*e*u + 7/12*tau**2*a**2*e**3*y + 3/8*tau**2*a**2*e**2*v - 1/8*tau**2*a**2*e**2*x*y - 1/4*tau**2*a**2*e*c + 1/8*tau**2*a**2*e*u**2*y - 1/4*tau**2*a**2*e*v*x - 1/4*tau**2*a**2*e*y*I - 1/4*tau**2*a**2*v*I - 43/120*tau**2*a*e**5 + 7/24*tau**2*a*e**4*x - 1/12*tau**2*a*e**3*x**2 + 1/12*tau**2*a*e**3*y**2 + 1/6*tau**2*a*e**3*I - 1/6*tau**2*a*e**3*V + 1/8*tau**2*a*e**2*e1*u - 1/4*tau**2*a*e**2*g - 1/8*tau**2*a*e**2*u**2*x + 1/4*tau**2*a*e**2*v*y - 1/4*tau**2*a*e**2*x*I - 5/64*tau**2*a*e*u**4 - 1/2*tau**2*a*e*K2 + 1/24*tau**2*a1*e**3*u - 7/120*tau**2*e**5*y - 5/16*tau**2*e**4*v + 1/48*tau**2*e**4*x*y - 1/12*tau**2*e**3*c - 1/12*tau**2*e**3*u**2*y + 1/12*tau**2*e**3*v*x + 1/12*tau**2*e**3*y*I + 1/4*tau**2*e**2*v*I + 1/80*tau*a**6*u + 13/40*tau*a**5*a1 - 169/240*tau*a**5*u*y + 1/240*tau*a**5*y1 - 1/6*tau*a**4*a1*y - 79/48*tau*a**4*e**2*u - 19/24*tau*a**4*e*e1 - 49/48*tau*a**4*e*u*x + 1/48*tau*a**4*e*x1 - 1/6*tau*a**4*e1*x + 1/24*tau*a**4*u**3 - 1/6*tau*a**4*u*x**2 + 1/6*tau*a**4*u*y**2 - 1/6*tau*a**4*u*I - 1/6*tau*a**4*I1 - 7/6*tau*a**3*a1*e**2 + 1/6*tau*a**3*a1*e*x + 1/24*tau*a**3*a1*u**2 + 1/6*tau*a**3*a1*I + 19/24*tau*a**3*e**2*u*y - 1/24*tau*a**3*e**2*y1 - 1/6*tau*a**3*e*e1*y - tau*a**3*e*u*v - 1/6*tau*a**3*e*u*x*y - 1/6*tau*a**3*e*v1 - 1/6*tau*a**3*e1*v - 1/48*tau*a**3*u**3*y - 1/6*tau*a**3*u*v*x - 1/6*tau*a**3*u*y*I - 1/4*tau*a**2*a1*e**2*y - 1/2*tau*a**2*a1*e*v + 7/4*tau*a**2*e**4*u + 7/6*tau*a**2*e**3*e1 + 19/24*tau*a**2*e**3*u*x - 1/24*tau*a**2*e**3*x1 - 1/4*tau*a**2*e**2*e1*x - 1/4*tau*a**2*e**2*u*x**2 + 1/4*tau*a**2*e**2*u*y**2 - 3/2*tau*a**2*e**2*u*I - 1/4*tau*a**2*e**2*I1 - 1/8*tau*a**2*e*e1*u**2 - 1/2*tau*a**2*e*e1*I - 5/16*tau*a**2*e*u**3*x + 1/2*tau*a**2*e*u*v*y - 1/2*tau*a**2*e*u*x*I - 1/64*tau*a**2*u**5 + 7/12*tau*a*a1*e**4 - 1/6*tau*a*a1*e**3*x + 1/8*tau*a*a1*e**2*u**2 - 1/2*tau*a*a1*e**2*I - 19/48*tau*a*e**4*u*y + 1/48*tau*a*e**4*y1 + 1/6*tau*a*e**3*e1*y + tau*a*e**3*u*v + 1/6*tau*a*e**3*u*x*y + 1/6*tau*a*e**3*v1 + 1/2*tau*a*e**2*e1*v - 5/16*tau*a*e**2*u**3*y + 1/2*tau*a*e**2*u*v*x + 1/2*tau*a*e**2*u*y*I + 1/24*tau*a1*e**4*y + 1/6*tau*a1*e**3*v - 7/60*tau*e**6*u - 7/60*tau*e**5*e1 - 19/240*tau*e**5*u*x + 1/240*tau*e**5*x1 + 1/24*tau*e**4*e1*x - 1/24*tau*e**4*u**3 + 1/24*tau*e**4*u*x**2 - 1/24*tau*e**4*u*y**2 + 1/4*tau*e**4*u*I + 1/24*tau*e**4*I1 - 1/24*tau*e**3*e1*u**2 + 1/6*tau*e**3*e1*I - 1/48*tau*e**3*u**3*x - 1/6*tau*e**3*u*v*y + 1/6*tau*e**3*u*x*I + 1/64*tau*e**2*u**5 + 1/240*k2*a**5*e - 1/72*k2*a**3*e**3 + 1/240*k2*a*e**5 - 5/12*a**7*e + 5/8*a**6*v - 5/12*a**5*e**3 + 1/240*a**5*e*l**2 - 3/40*a**5*e*l*u + 1/240*a**5*e*l1 - 43/80*a**5*e*u**2 - 3/80*a**5*e*u1 + 1/960*a**5*e*x**2 + 1/960*a**5*e*y**2 + 1/120*a**5*e1*l - 59/120*a**5*e1*u + 1/240*a**5*e2 + 5/12*a**5*g + 1/120*a**5*l*u*x - 11/48*a**5*u**2*x + 1/240*a**5*u*x1 + 1/240*a**5*u1*x + 1/24*a**4*a1*e*l - 19/24*a**4*a1*e*u - 1/6*a**4*a1*e1 - 1/6*a**4*a1*u*x + 1/48*a**4*a2*e + 5/8*a**4*e**2*v + 5/12*a**4*e*c - 1/24*a**4*e*l*u*y + 5/16*a**4*e*u**2*y - 1/48*a**4*e*u*y1 - 1/48*a**4*e*u1*y + 1/6*a**4*e1*u*y + 5/24*a**4*d1 - 5/24*a**4*d2 - 1/24*a**4*l*u*v + 5/16*a**4*u**2*v + 1/12*a**4*u**2*x*y + 1/6*a**4*u*v1 - 1/48*a**4*u1*v + 1/12*a**3*a1**2*e - 1/6*a**3*a1*e*u*y - 1/6*a**3*a1*u*v - 1/72*a**3*e**3*l**2 + 1/4*a**3*e**3*l*u - 1/72*a**3*e**3*l1 + 17/72*a**3*e**3*u**2 + 1/8*a**3*e**3*u1 - 1/288*a**3*e**3*x**2 - 1/288*a**3*e**3*y**2 - 1/12*a**3*e**2*e1*l + 3/4*a**3*e**2*e1*u - 1/24*a**3*e**2*e2 - 1/12*a**3*e**2*l*u*x + 5/24*a**3*e**2*u**2*x - 1/24*a**3*e**2*u*x1 - 1/24*a**3*e**2*u1*x - 1/12*a**3*e*e1**2 - 1/6*a**3*e*e1*u*x - 1/6*a**3*e*l*u*I - 1/12*a**3*e*u**4 - 1/12*a**3*e*u**2*x**2 + 1/12*a**3*e*u**2*y**2 - 2/3*a**3*e*u**2*I - 1/6*a**3*e*u**2*V - 1/6*a**3*e*u*I1 - 1/12*a**3*e*u1*I - 1/24*a**3*e1*u**3 - 1/6*a**3*e1*u*I + 1/12*a**3*g*u**2 - 1/48*a**3*u**4*x + 1/12*a**3*u**2*v*y - 1/12*a**3*u**2*x*I - 1/12*a**2*a1*e**3*l + 3/4*a**2*a1*e**3*u - 1/4*a**2*a1*e**2*e1 - 1/4*a**2*a1*e**2*u*x - 1/8*a**2*a1*e*u**3 - 1/2*a**2*a1*e*u*I - 1/24*a**2*a2*e**3 + 1/12*a**2*e**3*l*u*y - 5/24*a**2*e**3*u**2*y + 1/24*a**2*e**3*u*y1 + 1/24*a**2*e**3*u1*y + 1/4*a**2*e**2*e1*u*y + 1/4*a**2*e**2*l*u*v + 7/8*a**2*e**2*u**2*v + 1/8*a**2*e**2*u**2*x*y + 1/4*a**2*e**2*u*v1 + 1/8*a**2*e**2*u1*v + 1/2*a**2*e*e1*u*v + 1/4*a**2*e*c*u**2 + 1/4*a**2*e*u**2*v*x + 1/4*a**2*e*u**2*y*I + 1/4*a**2*u**2*v*I - 1/12*a*a1**2*e**3 + 1/6*a*a1*e**3*u*y + 1/2*a*a1*e**2*u*v + 1/240*a*e**5*l**2 - 3/40*a*e**5*l*u + 1/240*a*e**5*l1 - 29/240*a*e**5*u**2 - 3/80*a*e**5*u1 + 1/960*a*e**5*x**2 + 1/960*a*e**5*y**2 + 1/24*a*e**4*e1*l - 3/8*a*e**4*e1*u + 1/48*a*e**4*e2 + 1/24*a*e**4*l*u*x - 5/48*a*e**4*u**2*x + 1/48*a*e**4*u*x1 + 1/48*a*e**4*u1*x + 1/12*a*e**3*e1**2 + 1/6*a*e**3*e1*u*x + 1/6*a*e**3*l*u*I - 1/12*a*e**3*u**4 + 1/12*a*e**3*u**2*x**2 - 1/12*a*e**3*u**2*y**2 + 2/3*a*e**3*u**2*I + 1/6*a*e**3*u**2*V + 1/6*a*e**3*u*I1 + 1/12*a*e**3*u1*I - 1/8*a*e**2*e1*u**3 + 1/2*a*e**2*e1*u*I + 1/4*a*e**2*g*u**2 - 1/4*a*e**2*u**2*v*y + 1/4*a*e**2*u**2*x*I + 1/192*a*e*u**6 + 1/2*a*e*u**2*K2 + 1/120*a1*e**5*l - 3/40*a1*e**5*u + 1/24*a1*e**4*e1 + 1/24*a1*e**4*u*x - 1/24*a1*e**3*u**3 + 1/6*a1*e**3*u*I + 1/240*a2*e**5 - 1/120*e**5*l*u*y + 1/48*e**5*u**2*y - 1/240*e**5*u*y1 - 1/240*e**5*u1*y - 1/24*e**4*e1*u*y - 1/24*e**4*l*u*v + 5/48*e**4*u**2*v - 1/48*e**4*u**2*x*y - 1/24*e**4*u*v1 - 1/48*e**4*u1*v - 1/6*e**3*e1*u*v + 1/12*e**3*c*u**2 + 1/48*e**3*u**4*y - 1/12*e**3*u**2*v*x - 1/12*e**3*u**2*y*I - 1/4*e**2*u**2*v*I

W3[4] = -1/192*tau**6*a*e + 1/64*tau**6*a*x - 1/64*tau**6*e*y - 1/192*tau**6*v - 1/32*tau**5*a**2*u + 1/32*tau**5*a*a1 - 3/32*tau**5*a*u*y + 1/32*tau**5*e**2*u - 1/32*tau**5*e*e1 - 3/32*tau**5*e*u*x - 1/32*tau**5*u*I + 7/6*tau**4*a**3*e - 2/9*tau**4*a**3*x + 25/48*tau**4*a**2*e*y + 1/4*tau**4*a**2*v - 3/16*tau**4*a**2*x*y + 31/24*tau**4*a*e**3 - 25/48*tau**4*a*e**2*x + 15/32*tau**4*a*e*l*u - 5/64*tau**4*a*e*u**2 - 5/64*tau**4*a*e*u1 - 5/32*tau**4*a*e*x**2 - 5/32*tau**4*a*e*y**2 - 5/32*tau**4*a*e1*u - 15/64*tau**4*a*u**2*x - 1/16*tau**4*a*v*y - 1/8*tau**4*a*x*I - 5/32*tau**4*a1*e*u + 2/9*tau**4*e**3*y + 1/8*tau**4*e**2*v - 1/8*tau**4*e**2*x*y + 15/64*tau**4*e*u**2*y + 1/16*tau**4*e*v*x - 1/8*tau**4*e*y*I + 5/64*tau**4*u**2*v + 5/6*tau**3*a**4*l - 71/48*tau**3*a**4*u - 7/8*tau**3*a**3*a1 + 1/3*tau**3*a**3*l*y - 25/48*tau**3*a**3*u*y - 17/144*tau**3*a**3*y1 - 1/2*tau**3*a**2*a1*y + 1/2*tau**3*a**2*e**2*l - 7/16*tau**3*a**2*e**2*u + 13/8*tau**3*a**2*e*e1 + 25/8*tau**3*a**2*e*u*x - 1/12*tau**3*a**2*e*x1 - 3/8*tau**3*a**2*e1*x + 3/16*tau**3*a**2*l*u**2 - 1/24*tau**3*a**2*u**3 - 3/32*tau**3*a**2*u*u1 - 23/32*tau**3*a**2*u*x**2 + 9/32*tau**3*a**2*u*y**2 - 3/4*tau**3*a**2*u*I - 1/4*tau**3*a**2*I1 - 2*tau**3*a*a1*e**2 - 1/4*tau**3*a*a1*e*x - 5/16*tau**3*a*a1*u**2 - 1/4*tau**3*a*a1*I + 1/4*tau**3*a*e**2*l*y + 13/4*tau**3*a*e**2*u*y - 7/48*tau**3*a*e**2*y1 - 1/4*tau**3*a*e*e1*y + 5/16*tau**3*a*u**3*y + 1/4*tau**3*a*u*v*x + 1/8*tau**3*a*u*y*I - 5/16*tau**3*a1*e**2*y - 1/3*tau**3*e**4*l + 11/12*tau**3*e**4*u + 3/4*tau**3*e**3*e1 + 1/12*tau**3*e**3*l*x + 5/48*tau**3*e**3*u*x - 1/18*tau**3*e**3*x1 - 5/16*tau**3*e**2*e1*x - 3/16*tau**3*e**2*l*u**2 + 1/24*tau**3*e**2*u**3 + 3/32*tau**3*e**2*u*u1 - 5/32*tau**3*e**2*u*x**2 + 19/32*tau**3*e**2*u*y**2 - 1/2*tau**3*e**2*u*I - 1/8*tau**3*e**2*I1 + 5/16*tau**3*e*e1*u**2 - 1/4*tau**3*e*e1*I + 5/16*tau**3*e*u**3*x + 1/4*tau**3*e*u*v*y - 1/8*tau**3*e*u*x*I + 5/48*tau**3*u**3*I - 113/40*tau**2*a**5*e + 3/320*tau**2*a**5*x - 265/192*tau**2*a**4*e*y + 163/48*tau**2*a**4*v - 25/12*tau**2*a**4*x*y - 28/9*tau**2*a**3*e**3 - 217/96*tau**2*a**3*e**2*x - 1/3*tau**2*a**3*e*l*u - 1/2*tau**2*a**3*e*u**2 - 1/6*tau**2*a**3*e*u1 + 17/24*tau**2*a**3*e*x**2 - 17/24*tau**2*a**3*e*y**2 + 10*tau**2*a**3*e*I + 1/3*tau**2*a**3*e*J + 17/6*tau**2*a**3*e*V + 19/24*tau**2*a**3*e1*l - 47/24*tau**2*a**3*e1*u - 7/16*tau**2*a**3*e2 - 2/3*tau**2*a**3*g + 17/12*tau**2*a**3*l*u*x - 13/4*tau**2*a**3*u**2*x - 17/24*tau**2*a**3*u*x1 - 17/24*tau**2*a**3*u1*x - 5/6*tau**2*a**3*v*y - 1/12*tau**2*a**3*x**3 + 1/12*tau**2*a**3*x*y**2 - 1/3*tau**2*a**3*x*I - 1/6*tau**2*a**3*x*V - 5/8*tau**2*a**2*a1*e*l + 21/8*tau**2*a**2*a1*e*u - 3/4*tau**2*a**2*a1*e1 - 17/8*tau**2*a**2*a1*u*x + 3/16*tau**2*a**2*a2*e + 217/96*tau**2*a**2*e**3*y - 45/4*tau**2*a**2*e**2*v - tau**2*a**2*e**2*x*y - 4*tau**2*a**2*e*c + tau**2*a**2*e*l*u*y - 25/16*tau**2*a**2*e*u**2*y - 7/16*tau**2*a**2*e*u*y1 - 1/2*tau**2*a**2*e*u1*y - tau**2*a**2*e*v*x + 1/4*tau**2*a**2*e*x**2*y - 1/4*tau**2*a**2*e*y**3 - 2*tau**2*a**2*e*y*I + 1/4*tau**2*a**2*c*x - 1/4*tau**2*a**2*g*y + 1/8*tau**2*a**2*d1 - 3/8*tau**2*a**2*d2 + 9/8*tau**2*a**2*u**2*x*y + 1/4*tau**2*a**2*u*v1 + 1/4*tau**2*a**2*v*x**2 - 1/4*tau**2*a**2*v*y**2 - 11/4*tau**2*a**2*v*I + 1/2*tau**2*a**2*x*y*I - 5/8*tau**2*a*a1*e*u*y + 241/120*tau**2*a*e**5 + 265/192*tau**2*a*e**4*x - 1/3*tau**2*a*e**3*l*u - 3/8*tau**2*a*e**3*u**2 - 1/6*tau**2*a*e**3*u1 - 17/24*tau**2*a*e**3*x**2 + 17/24*tau**2*a*e**3*y**2 - 19/2*tau**2*a*e**3*I - 1/3*tau**2*a*e**3*J - 17/6*tau**2*a*e**3*V - 1/8*tau**2*a*e**2*e1*l + 15/8*tau**2*a*e**2*e1*u - 1/16*tau**2*a*e**2*e2 - 17/4*tau**2*a*e**2*g - 1/4*tau**2*a*e**2*l*u*x + 3/16*tau**2*a*e**2*u**2*x + 1/16*tau**2*a*e**2*u*x1 + 1/8*tau**2*a*e**2*u1*x + tau**2*a*e**2*v*y + 1/4*tau**2*a*e**2*x**3 - 1/4*tau**2*a*e**2*x*y**2 - 2*tau**2*a*e**2*x*I + 5/8*tau**2*a*e*e1*u*x - 5/16*tau**2*a*e*l*u**3 + 15/64*tau**2*a*e*u**4 + 15/32*tau**2*a*e*u**2*u1 + 15/16*tau**2*a*e*u**2*x**2 + 15/16*tau**2*a*e*u**2*y**2 - 5/2*tau**2*a*e*v**2 - 1/2*tau**2*a*e*v*x*y + 1/2*tau**2*a*e*x**2*I - 1/2*tau**2*a*e*y**2*I - 1/2*tau**2*a*e*K1 - 7*tau**2*a*e*K2 + 5/16*tau**2*a*e1*u**3 + 1/4*tau**2*a*e1*u*I - 1/2*tau**2*a*g*I + 15/64*tau**2*a*u**4*x + 3/8*tau**2*a*u**2*v*y + 1/2*tau**2*a*u**2*x*I - 1/2*tau**2*a*v*y*I + 1/2*tau**2*a*x*K2 + 7/24*tau**2*a1*e**3*l - 17/24*tau**2*a1*e**3*u - 5/8*tau**2*a1*e**2*e1 - 1/4*tau**2*a1*e**2*u*x + 5/16*tau**2*a1*e*u**3 - 1/4*tau**2*a1*e*u*I - 3/16*tau**2*a2*e**3 - 3/320*tau**2*e**5*y - 25/16*tau**2*e**4*v + 5/24*tau**2*e**4*x*y - 11/12*tau**2*e**3*c - 2/3*tau**2*e**3*l*u*y + 13/8*tau**2*e**3*u**2*y + 1/3*tau**2*e**3*u*y1 + 1/3*tau**2*e**3*u1*y + 5/6*tau**2*e**3*v*x - 1/12*tau**2*e**3*x**2*y + 1/12*tau**2*e**3*y**3 - 1/3*tau**2*e**3*y*I - 1/6*tau**2*e**3*y*V + 13/8*tau**2*e**2*e1*u*y + 1/4*tau**2*e**2*c*x - 1/4*tau**2*e**2*g*y + 1/4*tau**2*e**2*d1 + tau**2*e**2*u**2*x*y + 1/8*tau**2*e**2*u*v1 - 1/4*tau**2*e**2*v*x**2 + 1/4*tau**2*e**2*v*y**2 + 9/4*tau**2*e**2*v*I - 1/4*tau**2*e**2*x*y*I + 1/2*tau**2*e*c*I - 15/64*tau**2*e*u**4*y - 3/8*tau**2*e*u**2*v*x + 1/2*tau**2*e*u**2*y*I - 1/2*tau**2*e*v*x*I - 1/2*tau**2*e*y*K2 - 5/64*tau**2*u**4*v - 1/6*tau**2*v**3 - 1/2*tau**2*v*K2 - 683/120*tau*a**6*u + 71/60*tau*a**5*a1 + 1/480*tau*a**5*l*y - 513/40*tau*a**5*u*y + 167/480*tau*a**5*y1 - 47/12*tau*a**4*a1*y + 79/24*tau*a**4*e**2*u - 15/4*tau*a**4*e*e1 + 1/96*tau*a**4*e*l*x - 343/24*tau*a**4*e*u*x + 47/96*tau*a**4*e*x1 - 47/12*tau*a**4*e1*x + 1/12*tau*a**4*l*u**2 - 15/16*tau*a**4*u**3 - 13/24*tau*a**4*u*u1 - 25/6*tau*a**4*u*x**2 + 25/6*tau*a**4*u*y**2 - 245/12*tau*a**4*u*I - 8/3*tau*a**4*u*V + 1/6*tau*a**4*x*x1 - 1/6*tau*a**4*y*y1 - 7*tau*a**4*I1 - 2/3*tau*a**4*V1 - 7/12*tau*a**3*a1*e**2 + 17/12*tau*a**3*a1*e*x + 1/12*tau*a**3*a1*l*u - 73/24*tau*a**3*a1*u**2 - 11/24*tau*a**3*a1*u1 - 1/6*tau*a**3*a1*x**2 + 1/6*tau*a**3*a1*y**2 - 43/6*tau*a**3*a1*I - 4/3*tau*a**3*a1*V - 1/2*tau*a**3*a2*u - 1/48*tau*a**3*e**2*l*y + 17/6*tau*a**3*e**2*u*y - 17/48*tau*a**3*e**2*y1 - 17/12*tau*a**3*e*e1*y + 6*tau*a**3*e*u*v - 5/6*tau*a**3*e*u*x*y + 3/2*tau*a**3*e*v1 + 1/12*tau*a**3*e*x*y1 + 1/12*tau*a**3*e*x1*y + 3/2*tau*a**3*e1*v + 1/6*tau*a**3*e1*x*y + 4*tau*a**3*c*u + 5/6*tau*a**3*c1 - 1/8*tau*a**3*l*u**2*y + 91/72*tau*a**3*u**3*y + 5/24*tau*a**3*u**2*y1 + 13/48*tau*a**3*u*u1*y - 11/12*tau*a**3*u*v*x + 1/6*tau*a**3*u*x**2*y - 1/6*tau*a**3*u*y**3 + 35/12*tau*a**3*u*y*I + 1/3*tau*a**3*u*y*V + 1/12*tau*a**3*v*x1 + 1/6*tau*a**3*v1*x + 1/6*tau*a**3*y*I1 + 1/12*tau*a**3*y1*I - tau*a**2*a1**2*u - 13/8*tau*a**2*a1*e**2*y + 3/2*tau*a**2*a1*e*v + 1/2*tau*a**2*a1*e*x*y + 3/2*tau*a**2*a1*c + 7/8*tau*a**2*a1*u**2*y + 1/2*tau*a**2*a1*v*x + tau*a**2*a1*y*I + 7/12*tau*a**2*e**4*u + 5/12*tau*a**2*e**3*e1 - 1/48*tau*a**2*e**3*l*x + 17/6*tau*a**2*e**3*u*x - 17/48*tau*a**2*e**3*x1 - 13/8*tau*a**2*e**2*e1*x - 9/16*tau*a**2*e**2*u**3 - 1/4*tau*a**2*e**2*u*u1 - 3/4*tau*a**2*e**2*u*x**2 + 3/4*tau*a**2*e**2*u*y**2 + 15/4*tau*a**2*e**2*u*I + 5/2*tau*a**2*e**2*u*V + 1/4*tau*a**2*e**2*x*x1 - 1/4*tau*a**2*e**2*y*y1 + 3/2*tau*a**2*e**2*I1 + 1/2*tau*a**2*e**2*V1 - 1/4*tau*a**2*e*e1*l*u - 15/8*tau*a**2*e*e1*u**2 - 1/8*tau*a**2*e*e1*u1 + 1/2*tau*a**2*e*e1*x**2 - 1/2*tau*a**2*e*e1*y**2 + 5/2*tau*a**2*e*e1*I + tau*a**2*e*e1*V + 2*tau*a**2*e*g*u + 1/2*tau*a**2*e*g1 - 3/8*tau*a**2*e*l*u**2*x - 29/48*tau*a**2*e*u**3*x + 9/16*tau*a**2*e*u**2*x1 + 13/16*tau*a**2*e*u*u1*x - 1/4*tau*a**2*e*u*v*y + 1/2*tau*a**2*e*u*x**3 - 1/2*tau*a**2*e*u*x*y**2 - 1/4*tau*a**2*e*u*x*I - 1/4*tau*a**2*e*v*y1 - 1/2*tau*a**2*e*v1*y + 1/2*tau*a**2*e*x*I1 + 1/4*tau*a**2*e*x1*I + 1/2*tau*a**2*e1*g + 5/4*tau*a**2*e1*u**2*x - 1/2*tau*a**2*e1*v*y + tau*a**2*e1*x*I - 1/2*tau*a**2*c*u*y - 1/2*tau*a**2*g*u*x + 1/16*tau*a**2*l*u**4 + 1/32*tau*a**2*u**5 + 3/32*tau*a**2*u**3*u1 + 23/32*tau*a**2*u**3*x**2 - 9/32*tau*a**2*u**3*y**2 + 3/4*tau*a**2*u**3*I + 1/4*tau*a**2*u**2*I1 + tau*a**2*u*v**2 - 1/2*tau*a**2*u*v*x*y + tau*a**2*u*x**2*I - tau*a**2*u*y**2*I + 5*tau*a**2*u*K2 + 1/2*tau*a**2*v*v1 + tau*a**2*K21 + 11/12*tau*a*a1*e**4 - 17/12*tau*a*a1*e**3*x + 1/4*tau*a*a1*e**2*l*u + 3/4*tau*a*a1*e**2*u**2 - 1/8*tau*a*a1*e**2*u1 + 1/2*tau*a*a1*e**2*x**2 - 1/2*tau*a*a1*e**2*y**2 - tau*a*a1*e**2*I + 1/2*tau*a*a1*e**2*V + 3/2*tau*a*a1*e*u**2*x - tau*a*a1*e*v*y + tau*a*a1*e*x*I + 5/32*tau*a*a1*u**4 + 1/4*tau*a*a1*u**2*I + tau*a*a1*K2 - 1/4*tau*a*a2*e**2*u + 1/96*tau*a*e**4*l*y - 7/6*tau*a*e**4*u*y + 17/96*tau*a*e**4*y1 + 17/12*tau*a*e**3*e1*y + 5/6*tau*a*e**3*u*x*y - 1/12*tau*a*e**3*x*y1 - 1/12*tau*a*e**3*x1*y - 1/2*tau*a*e**2*e1*x*y - 3/8*tau*a*e**2*l*u**2*y - 35/48*tau*a*e**2*u**3*y + 5/8*tau*a*e**2*u**2*y1 + 15/16*tau*a*e**2*u*u1*y - 1/4*tau*a*e**2*u*v*x - 1/2*tau*a*e**2*u*x**2*y + 1/2*tau*a*e**2*u*y**3 + 7/4*tau*a*e**2*u*y*I - 1/4*tau*a*e**2*v*x1 - 1/2*tau*a*e**2*v1*x - 1/2*tau*a*e**2*y*I1 - 1/4*tau*a*e**2*y1*I + 3/2*tau*a*e*e1*u**2*y - tau*a*e*e1*v*x - tau*a*e*e1*y*I - tau*a*e*u*v*x**2 + tau*a*e*u*v*y**2 - 6*tau*a*e*u*v*I - tau*a*e*u*x*y*I - tau*a*e*v*I1 - tau*a*e*v1*I - tau*a*e1*v*I - 3/32*tau*a*u**5*y - 1/4*tau*a*u**3*v*x - 1/8*tau*a*u**3*y*I - tau*a*u*v*x*I - tau*a*u*y*K2 - 1/4*tau*a1**2*e**2*u + 17/48*tau*a1*e**4*y - 1/6*tau*a1*e**3*x*y + 19/16*tau*a1*e**2*u**2*y - 1/2*tau*a1*e**2*v*x - 1/2*tau*a1*e**2*y*I - tau*a1*e*v*I + 89/60*tau*e**6*u + 89/60*tau*e**5*e1 + 1/480*tau*e**5*l*x + 3/10*tau*e**5*u*x + 17/480*tau*e**5*x1 + 17/48*tau*e**4*e1*x - 1/12*tau*e**4*l*u**2 + 1/2*tau*e**4*u**3 + 7/24*tau*e**4*u*u1 + 5/24*tau*e**4*u*x**2 - 5/24*tau*e**4*u*y**2 - 11/2*tau*e**4*u*I - 5/4*tau*e**4*u*V - 1/24*tau*e**4*x*x1 + 1/24*tau*e**4*y*y1 - 11/12*tau*e**4*I1 - 5/24*tau*e**4*V1 - 1/12*tau*e**3*e1*l*u + 5/3*tau*e**3*e1*u**2 + 5/24*tau*e**3*e1*u1 - 1/6*tau*e**3*e1*x**2 + 1/6*tau*e**3*e1*y**2 - 11/3*tau*e**3*e1*I - 5/6*tau*e**3*e1*V + 1/4*tau*e**3*e2*u - 2*tau*e**3*g*u - 1/3*tau*e**3*g1 - 1/8*tau*e**3*l*u**2*x + 23/36*tau*e**3*u**3*x + 7/48*tau*e**3*u**2*x1 + 7/48*tau*e**3*u*u1*x - 11/12*tau*e**3*u*v*y - 1/6*tau*e**3*u*x**3 + 1/6*tau*e**3*u*x*y**2 - 17/12*tau*e**3*u*x*I - 1/3*tau*e**3*u*x*V + 1/12*tau*e**3*v*y1 + 1/6*tau*e**3*v1*y - 1/6*tau*e**3*x*I1 - 1/12*tau*e**3*x1*I + 3/4*tau*e**2*e1**2*u - tau*e**2*e1*g + 11/16*tau*e**2*e1*u**2*x + 1/2*tau*e**2*e1*v*y - 1/2*tau*e**2*e1*x*I - 1/2*tau*e**2*c*u*y - 1/2*tau*e**2*g*u*x - 1/16*tau*e**2*l*u**4 - 1/32*tau*e**2*u**5 - 3/32*tau*e**2*u**3*u1 + 5/32*tau*e**2*u**3*x**2 - 19/32*tau*e**2*u**3*y**2 + 1/2*tau*e**2*u**3*I + 1/8*tau*e**2*u**2*I1 + 1/2*tau*e**2*u*v*x*y - 1/2*tau*e**2*u*x**2*I + 1/2*tau*e**2*u*y**2*I - 3*tau*e**2*u*K2 - 1/2*tau*e**2*K21 - 5/32*tau*e*e1*u**4 + 1/4*tau*e*e1*u**2*I - tau*e*e1*K2 - 3/32*tau*e*u**5*x - 1/4*tau*e*u**3*v*y + 1/8*tau*e*u**3*x*I + tau*e*u*v*y*I - tau*e*u*x*K2 - 1/32*tau*u**5*I + 1/30*k2*a**5*e + 1/48*k2*a**4*v - 1/9*k2*a**3*e**3 + 1/12*k2*a**3*e*I - 1/8*k2*a**2*e**2*v + 1/30*k2*a*e**5 - 1/12*k2*a*e**3*I + 1/48*k2*e**4*v - 55/6*a**7*e + 55/4*a**6*v - 49/6*a**5*e**3 + 1/30*a**5*e*l**2 + 23/20*a**5*e*l*u + 1/30*a**5*e*l1 - 1121/120*a**5*e*u**2 + 23/40*a**5*e*u1 + 1/120*a**5*e*x**2 + 1/120*a**5*e*y**2 + a**5*e*I + 29/60*a**5*e1*l - 481/60*a**5*e1*u + 29/120*a**5*e2 + 55/6*a**5*g - 1/240*a**5*l**2*x + 9/20*a**5*l*u*x - 1/240*a**5*l*x1 - 1/240*a**5*l1*x - 473/120*a**5*u**2*x + 9/40*a**5*u*x1 + 9/40*a**5*u1*x - 1/960*a**5*x**3 - 1/960*a**5*x*y**2 - 1/960*a**5*x2 + 3/4*a**4*a1*e*l - 27/4*a**4*a1*e*u - 23/6*a**4*a1*e1 + 1/6*a**4*a1*l*x - 4*a**4*a1*u*x + 1/12*a**4*a1*x1 + 3/8*a**4*a2*e + 1/12*a**4*a2*x + 49/4*a**4*e**2*v + 55/6*a**4*e*c + 1/48*a**4*e*l**2*y - 7/12*a**4*e*l*u*y + 1/48*a**4*e*l*y1 + 1/48*a**4*e*l1*y + 35/8*a**4*e*u**2*y - 7/24*a**4*e*u*y1 - 7/24*a**4*e*u1*y + 1/192*a**4*e*x**2*y + 1/192*a**4*e*y**3 + 1/192*a**4*e*y2 - 1/6*a**4*e1*l*y + 4*a**4*e1*u*y - 1/12*a**4*e1*y1 - 1/12*a**4*e2*y + 55/12*a**4*d1 - 55/12*a**4*d2 + 1/48*a**4*l**2*v - 7/12*a**4*l*u*v - 1/6*a**4*l*u*x*y - 1/6*a**4*l*v1 + 1/48*a**4*l1*v + 4*a**4*u**2*v + 25/12*a**4*u**2*x*y + 4*a**4*u*v1 - 1/12*a**4*u*x*y1 - 1/12*a**4*u*x1*y - 7/24*a**4*u1*v - 1/12*a**4*u1*x*y + 1/192*a**4*v*x**2 + 1/192*a**4*v*y**2 - 3/2*a**4*v*I - 1/12*a**4*v2 + 2/3*a**3*a1**2*e - 1/12*a**3*a1**2*x + 1/6*a**3*a1*e*l*y - 2/3*a**3*a1*e*u*y + 1/12*a**3*a1*e*y1 + 1/6*a**3*a1*e1*y + 1/6*a**3*a1*l*v - 2/3*a**3*a1*u*v + 1/6*a**3*a1*u*x*y + 1/6*a**3*a1*v1 + 1/12*a**3*a2*e*y + 1/12*a**3*a2*v + a**3*e**5 - 1/9*a**3*e**3*l**2 - 13/18*a**3*e**3*l*u - 1/9*a**3*e**3*l1 + 34/9*a**3*e**3*u**2 - 13/36*a**3*e**3*u1 - 1/36*a**3*e**3*x**2 - 1/36*a**3*e**3*y**2 + a**3*e**3*I - 2/3*a**3*e**2*e1*l - 7/6*a**3*e**2*e1*u - 1/3*a**3*e**2*e2 - a**3*e**2*g + 1/24*a**3*e**2*l**2*x - 1/3*a**3*e**2*l*u*x + 1/24*a**3*e**2*l*x1 + 1/24*a**3*e**2*l1*x + 5/12*a**3*e**2*u**2*x - 1/6*a**3*e**2*u*x1 - 1/6*a**3*e**2*u1*x + 1/96*a**3*e**2*x**3 + 1/96*a**3*e**2*x*y**2 + 1/96*a**3*e**2*x2 - 2/3*a**3*e*e1**2 + 1/6*a**3*e*e1*l*x - 2/3*a**3*e*e1*u*x + 1/12*a**3*e*e1*x1 + 1/12*a**3*e*e2*x + 1/12*a**3*e*l**2*I + 1/3*a**3*e*l*u**3 + 1/6*a**3*e*l*u*x**2 - 1/6*a**3*e*l*u*y**2 + 3/2*a**3*e*l*u*I + 1/3*a**3*e*l*u*V + 1/6*a**3*e*l*I1 + 1/12*a**3*e*l1*I + 1/2*a**3*e*u**2*u1 - 1/8*a**3*e*u**2*x**2 + 1/8*a**3*e*u**2*y**2 - 37/12*a**3*e*u**2*I - 1/3*a**3*e*u**2*J - 7/6*a**3*e*u**2*V + 1/6*a**3*e*u*x*x1 - 1/6*a**3*e*u*y*y1 + 3/2*a**3*e*u*I1 + 1/3*a**3*e*u*V1 + 1/12*a**3*e*u1*x**2 - 1/12*a**3*e*u1*y**2 + 3/4*a**3*e*u1*I + 1/6*a**3*e*u1*V + 1/48*a**3*e*x**2*I + 1/48*a**3*e*y**2*I + 1/12*a**3*e*I2 + 1/12*a**3*e1**2*x + 1/8*a**3*e1*l*u**2 + 1/6*a**3*e1*l*I + 13/24*a**3*e1*u**3 + 1/8*a**3*e1*u*u1 + 1/6*a**3*e1*u*x**2 - 1/6*a**3*e1*u*y**2 + 5/2*a**3*e1*u*I + 1/3*a**3*e1*u*V + 1/6*a**3*e1*I1 + 5/48*a**3*e2*u**2 + 1/12*a**3*e2*I - 1/6*a**3*g*l*u - 1/6*a**3*g*u**2 - 1/12*a**3*g*u1 - a**3*g*I - 1/6*a**3*g1*u + 1/12*a**3*l*u**3*x - 1/6*a**3*l*u*v*y + 1/6*a**3*l*u*x*I + 13/48*a**3*u**4*x + 7/144*a**3*u**3*x1 + 1/8*a**3*u**2*u1*x + 1/12*a**3*u**2*v*y + 1/12*a**3*u**2*x**3 - 1/12*a**3*u**2*x*y**2 + 19/12*a**3*u**2*x*I + 1/6*a**3*u**2*x*V - 1/12*a**3*u*v*y1 - 1/6*a**3*u*v1*y + 1/6*a**3*u*x*I1 + 1/12*a**3*u*x1*I - 1/12*a**3*u1*v*y + 1/12*a**3*u1*x*I + 1/4*a**2*a1**2*e*y + 1/4*a**2*a1**2*v - 2/3*a**2*a1*e**3*l - 7/6*a**2*a1*e**3*u - 3/2*a**2*a1*e**2*e1 + 1/4*a**2*a1*e**2*l*x - 1/2*a**2*a1*e**2*u*x + 1/8*a**2*a1*e**2*x1 + 1/2*a**2*a1*e*e1*x + 3/8*a**2*a1*e*l*u**2 + 1/2*a**2*a1*e*l*I + 1/8*a**2*a1*e*u**3 + 3/8*a**2*a1*e*u*u1 + 1/2*a**2*a1*e*u*x**2 - 1/2*a**2*a1*e*u*y**2 + 11/2*a**2*a1*e*u*I + a**2*a1*e*u*V + 1/2*a**2*a1*e*I1 + 3/4*a**2*a1*e1*u**2 + a**2*a1*e1*I - 1/2*a**2*a1*g*u + 1/2*a**2*a1*u**3*x - 1/2*a**2*a1*u*v*y + a**2*a1*u*x*I - 1/3*a**2*a2*e**3 + 1/8*a**2*a2*e**2*x + 5/16*a**2*a2*e*u**2 + 1/4*a**2*a2*e*I - 3/2*a**2*e**4*v - a**2*e**3*c - 1/24*a**2*e**3*l**2*y + 1/3*a**2*e**3*l*u*y - 1/24*a**2*e**3*l*y1 - 1/24*a**2*e**3*l1*y - 5/12*a**2*e**3*u**2*y + 1/6*a**2*e**3*u*y1 + 1/6*a**2*e**3*u1*y - 1/96*a**2*e**3*x**2*y - 1/96*a**2*e**3*y**3 - 1/96*a**2*e**3*y2 - 1/4*a**2*e**2*e1*l*y + 1/2*a**2*e**2*e1*u*y - 1/8*a**2*e**2*e1*y1 - 1/8*a**2*e**2*e2*y - 1/2*a**2*e**2*d1 + 1/2*a**2*e**2*d2 - 1/8*a**2*e**2*l**2*v - 2*a**2*e**2*l*u*v - 1/4*a**2*e**2*l*u*x*y - 1/4*a**2*e**2*l*v1 - 1/8*a**2*e**2*l1*v + 27/8*a**2*e**2*u**2*v - 1/4*a**2*e**2*u**2*x*y - 5/2*a**2*e**2*u*v1 - 1/8*a**2*e**2*u*x*y1 - 1/8*a**2*e**2*u*x1*y - a**2*e**2*u1*v - 1/8*a**2*e**2*u1*x*y - 1/32*a**2*e**2*v*x**2 - 1/32*a**2*e**2*v*y**2 - 3/2*a**2*e**2*v*I - 1/8*a**2*e**2*v2 - 1/4*a**2*e*e1**2*y - 1/2*a**2*e*e1*l*v - 4*a**2*e*e1*u*v - 1/2*a**2*e*e1*u*x*y - 1/2*a**2*e*e1*v1 - 1/4*a**2*e*e2*v - 1/2*a**2*e*c*l*u + 3/2*a**2*e*c*u**2 - 1/4*a**2*e*c*u1 - a**2*e*c*I - 1/2*a**2*e*c1*u - 1/2*a**2*e*l*u*v*x - 1/2*a**2*e*l*u*y*I - 1/16*a**2*e*u**4*y - 1/24*a**2*e*u**3*y1 - 5/4*a**2*e*u**2*v*x - 1/4*a**2*e*u**2*x**2*y + 1/4*a**2*e*u**2*y**3 - 3/4*a**2*e*u**2*y*I - 1/4*a**2*e*u*v*x1 - 1/2*a**2*e*u*v1*x - 1/2*a**2*e*u*y*I1 - 1/4*a**2*e*u*y1*I - 1/4*a**2*e*u1*v*x - 1/4*a**2*e*u1*y*I - 1/4*a**2*e1**2*v - 1/2*a**2*e1*c*u - 3/8*a**2*e1*u**3*y - 1/2*a**2*e1*u*v*x - a**2*e1*u*y*I - 1/4*a**2*c*u**2*x + 1/4*a**2*g*u**2*y - 1/8*a**2*d1*u**2 - 1/2*a**2*d1*I + 3/8*a**2*d2*u**2 + 1/2*a**2*d2*I - 1/2*a**2*l*u*v*I - 1/4*a**2*u**4*v - 3/16*a**2*u**4*x*y - 1/4*a**2*u**3*v1 - 1/4*a**2*u**2*v*x**2 + 1/4*a**2*u**2*v*y**2 - 3/4*a**2*u**2*v*I - 1/2*a**2*u**2*x*y*I - 1/2*a**2*u*v*I1 - a**2*u*v1*I - 1/4*a**2*u1*v*I - 2/3*a*a1**2*e**3 + 1/4*a*a1**2*e**2*x + 1/2*a*a1**2*e*u**2 + 1/2*a*a1**2*e*I - 1/6*a*a1*e**3*l*y + 2/3*a*a1*e**3*u*y - 1/12*a*a1*e**3*y1 - 1/2*a*a1*e**2*e1*y - 1/2*a*a1*e**2*l*v - 4*a*a1*e**2*u*v - 1/2*a*a1*e**2*u*x*y - 1/2*a*a1*e**2*v1 - a*a1*e*e1*v - a*a1*e*c*u + 1/8*a*a1*e*u**3*y - a*a1*e*u*v*x - a*a1*e*u*y*I - a*a1*u*v*I - 1/12*a*a2*e**3*y - 1/4*a*a2*e**2*v + 1/30*a*e**5*l**2 + 19/60*a*e**5*l*u + 1/30*a*e**5*l1 - 151/120*a*e**5*u**2 + 19/120*a*e**5*u1 + 1/120*a*e**5*x**2 + 1/120*a*e**5*y**2 + 1/3*a*e**4*e1*l + 19/12*a*e**4*e1*u + 1/6*a*e**4*e2 - 1/48*a*e**4*l**2*x + 1/6*a*e**4*l*u*x - 1/48*a*e**4*l*x1 - 1/48*a*e**4*l1*x - 5/24*a*e**4*u**2*x + 1/12*a*e**4*u*x1 + 1/12*a*e**4*u1*x - 1/192*a*e**4*x**3 - 1/192*a*e**4*x*y**2 - 1/192*a*e**4*x2 + 2/3*a*e**3*e1**2 - 1/6*a*e**3*e1*l*x + 2/3*a*e**3*e1*u*x - 1/12*a*e**3*e1*x1 - 1/12*a*e**3*e2*x - 1/12*a*e**3*l**2*I + 1/3*a*e**3*l*u**3 - 1/6*a*e**3*l*u*x**2 + 1/6*a*e**3*l*u*y**2 - 3/2*a*e**3*l*u*I - 1/3*a*e**3*l*u*V - 1/6*a*e**3*l*I1 - 1/12*a*e**3*l1*I - 1/4*a*e**3*u**4 + 1/2*a*e**3*u**2*u1 + 1/8*a*e**3*u**2*x**2 - 1/8*a*e**3*u**2*y**2 + 49/12*a*e**3*u**2*I + 1/3*a*e**3*u**2*J + 7/6*a*e**3*u**2*V - 1/6*a*e**3*u*x*x1 + 1/6*a*e**3*u*y*y1 - 3/2*a*e**3*u*I1 - 1/3*a*e**3*u*V1 - 1/12*a*e**3*u1*x**2 + 1/12*a*e**3*u1*y**2 - 3/4*a*e**3*u1*I - 1/6*a*e**3*u1*V - 1/48*a*e**3*x**2*I - 1/48*a*e**3*y**2*I - 1/12*a*e**3*I2 - 1/4*a*e**2*e1**2*x + 3/8*a*e**2*e1*l*u**2 - 1/2*a*e**2*e1*l*I - 1/8*a*e**2*e1*u**3 + 3/8*a*e**2*e1*u*u1 - 1/2*a*e**2*e1*u*x**2 + 1/2*a*e**2*e1*u*y**2 - 9/2*a*e**2*e1*u*I - a*e**2*e1*u*V - 1/2*a*e**2*e1*I1 + 5/16*a*e**2*e2*u**2 - 1/4*a*e**2*e2*I - 1/2*a*e**2*g*l*u + 7/4*a*e**2*g*u**2 - 1/4*a*e**2*g*u1 - 1/2*a*e**2*g1*u + 1/2*a*e**2*l*u*v*y - 1/2*a*e**2*l*u*x*I - 1/16*a*e**2*u**4*x + 1/24*a*e**2*u**3*x1 + 5/4*a*e**2*u**2*v*y - 1/4*a*e**2*u**2*x**3 + 1/4*a*e**2*u**2*x*y**2 - 1/4*a*e**2*u**2*x*I + 1/4*a*e**2*u*v*y1 + 1/2*a*e**2*u*v1*y - 1/2*a*e**2*u*x*I1 - 1/4*a*e**2*u*x1*I + 1/4*a*e**2*u1*v*y - 1/4*a*e**2*u1*x*I + 1/2*a*e*e1**2*u**2 - 1/2*a*e*e1**2*I - a*e*e1*g*u - 1/8*a*e*e1*u**3*x + a*e*e1*u*v*y - a*e*e1*u*x*I - 1/32*a*e*l*u**5 - a*e*l*u*K2 - 5/192*a*e*u**6 - 5/64*a*e*u**4*u1 - 5/32*a*e*u**4*x**2 - 5/32*a*e*u**4*y**2 + 5/2*a*e*u**2*v**2 + 1/2*a*e*u**2*v*x*y - 1/2*a*e*u**2*x**2*I + 1/2*a*e*u**2*y**2*I + 1/2*a*e*u**2*K1 + 2*a*e*u**2*K2 - a*e*u*K21 - 1/2*a*e*u1*K2 - 1/32*a*e1*u**5 - 1/4*a*e1*u**3*I - a*e1*u*K2 + 1/2*a*g*u**2*I - 1/64*a*u**6*x - 1/16*a*u**4*v*y - 1/8*a*u**4*x*I + 1/2*a*u**2*v*y*I - 1/2*a*u**2*x*K2 - 1/12*a1**2*e**3*y - 1/4*a1**2*e**2*v + 1/15*a1*e**5*l + 19/60*a1*e**5*u + 1/3*a1*e**4*e1 - 1/24*a1*e**4*l*x + 1/6*a1*e**4*u*x - 1/48*a1*e**4*x1 - 1/6*a1*e**3*e1*x + 1/8*a1*e**3*l*u**2 - 1/6*a1*e**3*l*I + 7/24*a1*e**3*u**3 + 1/8*a1*e**3*u*u1 - 1/6*a1*e**3*u*x**2 + 1/6*a1*e**3*u*y**2 - 3/2*a1*e**3*u*I - 1/3*a1*e**3*u*V - 1/6*a1*e**3*I1 + 5/8*a1*e**2*e1*u**2 - 1/2*a1*e**2*e1*I - 1/2*a1*e**2*g*u + 1/4*a1*e**2*u**3*x + 1/2*a1*e**2*u*v*y - 1/2*a1*e**2*u*x*I - 1/32*a1*e*u**5 + 1/4*a1*e*u**3*I - a1*e*u*K2 + 1/30*a2*e**5 - 1/48*a2*e**4*x + 5/48*a2*e**3*u**2 - 1/12*a2*e**3*I + 1/240*e**5*l**2*y - 1/30*e**5*l*u*y + 1/240*e**5*l*y1 + 1/240*e**5*l1*y - 9/40*e**5*u**2*y - 1/60*e**5*u*y1 - 1/60*e**5*u1*y + 1/960*e**5*x**2*y + 1/960*e**5*y**3 + 1/960*e**5*y2 + 1/24*e**4*e1*l*y - 1/6*e**4*e1*u*y + 1/48*e**4*e1*y1 + 1/48*e**4*e2*y + 1/48*e**4*l**2*v - 1/6*e**4*l*u*v + 1/24*e**4*l*u*x*y + 1/24*e**4*l*v1 + 1/48*e**4*l1*v + 5/24*e**4*u**2*v - 1/6*e**4*u*v1 + 1/48*e**4*u*x*y1 + 1/48*e**4*u*x1*y - 1/12*e**4*u1*v + 1/48*e**4*u1*x*y + 1/192*e**4*v*x**2 + 1/192*e**4*v*y**2 + 1/48*e**4*v2 + 1/12*e**3*e1**2*y + 1/6*e**3*e1*l*v - 2/3*e**3*e1*u*v + 1/6*e**3*e1*u*x*y + 1/6*e**3*e1*v1 + 1/12*e**3*e2*v - 1/6*e**3*c*l*u + 1/12*e**3*c*u**2 - 1/12*e**3*c*u1 - 1/6*e**3*c1*u - 1/12*e**3*l*u**3*y + 1/6*e**3*l*u*v*x + 1/6*e**3*l*u*y*I - 7/48*e**3*u**4*y - 7/144*e**3*u**3*y1 - 1/8*e**3*u**2*u1*y - 1/12*e**3*u**2*v*x + 1/12*e**3*u**2*x**2*y - 1/12*e**3*u**2*y**3 + 13/12*e**3*u**2*y*I + 1/6*e**3*u**2*y*V + 1/12*e**3*u*v*x1 + 1/6*e**3*u*v1*x + 1/6*e**3*u*y*I1 + 1/12*e**3*u*y1*I + 1/12*e**3*u1*v*x + 1/12*e**3*u1*y*I + 1/4*e**2*e1**2*v - 1/2*e**2*e1*c*u - 3/8*e**2*e1*u**3*y + 1/2*e**2*e1*u*v*x + 1/2*e**2*e1*u*y*I - 1/4*e**2*c*u**2*x + 1/4*e**2*g*u**2*y - 1/4*e**2*d1*u**2 + 1/2*e**2*l*u*v*I - 1/8*e**2*u**4*v - 1/8*e**2*u**4*x*y - 1/8*e**2*u**3*v1 + 1/4*e**2*u**2*v*x**2 - 1/4*e**2*u**2*v*y**2 + 1/4*e**2*u**2*v*I + 1/4*e**2*u**2*x*y*I + 1/2*e**2*u*v*I1 + 1/2*e**2*u*v1*I + 1/4*e**2*u1*v*I + e*e1*u*v*I - 1/2*e*c*u**2*I + 1/64*e*u**6*y + 1/16*e*u**4*v*x - 1/8*e*u**4*y*I + 1/2*e*u**2*v*x*I + 1/2*e*u**2*y*K2 + 1/192*u**6*v + 1/6*u**2*v**3 + 1/2*u**2*v*K2

W3[3] = -49/192*tau**6*a*e - 5/192*tau**6*a*x + 5/192*tau**6*e*y + 1/32*tau**6*v + tau**5*a**2*l - 39/64*tau**5*a**2*u + 1/16*tau**5*a*a1 + 1/4*tau**5*a*l*y - 35/64*tau**5*a*u*y - 5/192*tau**5*a*y1 - 5/8*tau**5*e**2*l + 27/64*tau**5*e**2*u - 1/16*tau**5*e*e1 + 1/4*tau**5*e*l*x - 35/64*tau**5*e*u*x - 5/192*tau**5*e*x1 + 15/128*tau**5*u*x**2 - 15/128*tau**5*u*y**2 - 1/8*tau**5*u*I - 1/32*tau**5*u*V + 1/64*tau**4*k2*a*e + 281/48*tau**4*a**3*e - 169/192*tau**4*a**3*x + 31/6*tau**4*a**2*e*y + 75/32*tau**4*a**2*v - 27/16*tau**4*a**2*x*y + 341/48*tau**4*a*e**3 - 17/4*tau**4*a*e**2*x - 133/192*tau**4*a*e*l**2 + 37/16*tau**4*a*e*l*u + 23/192*tau**4*a*e*l1 + 3/32*tau**4*a*e*u**2 - 7/32*tau**4*a*e*u1 + 49/256*tau**4*a*e*x**2 + 49/256*tau**4*a*e*y**2 + 9/32*tau**4*a*e1*l - 15/16*tau**4*a*e1*u - 7/64*tau**4*a*e2 + 5/16*tau**4*a*g - 21/32*tau**4*a*l*u*x - 13/48*tau**4*a*u**2*x + 1/64*tau**4*a*u*x1 - 1/64*tau**4*a*u1*x - 1/3*tau**4*a*v*y + 11/32*tau**4*a*x**3 + 3/32*tau**4*a*x*y**2 - 5/6*tau**4*a*x*I - 1/8*tau**4*a*x*V + 9/32*tau**4*a1*e*l - 15/16*tau**4*a1*e*u + 5/16*tau**4*a1*u*x - 7/64*tau**4*a2*e + 83/64*tau**4*e**3*y + 35/32*tau**4*e**2*v - 17/16*tau**4*e**2*x*y + 5/16*tau**4*e*c + 21/32*tau**4*e*l*u*y + 13/48*tau**4*e*u**2*y - 1/64*tau**4*e*u*y1 + 1/64*tau**4*e*u1*y - 1/6*tau**4*e*v*x + 5/32*tau**4*e*x**2*y - 11/32*tau**4*e*y**3 - 5/6*tau**4*e*y*I - 1/8*tau**4*e*y*V - 5/16*tau**4*e1*u*y + 1/8*tau**4*c*x - 1/8*tau**4*g*y + 1/32*tau**4*d1 - 1/32*tau**4*d2 + 15/32*tau**4*l*u*v - 3/16*tau**4*u**2*v - 1/2*tau**4*u**2*x*y - 1/8*tau**4*u*v1 - 5/64*tau**4*u1*v - 7/32*tau**4*v*x**2 - 7/32*tau**4*v*y**2 + 1/32*tau**3*k2*a**2*u - 1/32*tau**3*k2*e**2*u + 67/6*tau**3*a**4*l - 113/8*tau**3*a**4*u - 89/12*tau**3*a**3*a1 + 221/32*tau**3*a**3*l*y - 2065/192*tau**3*a**3*u*y - 53/32*tau**3*a**3*y1 - 13/2*tau**3*a**2*a1*y + 17/2*tau**3*a**2*e**2*l - 47/8*tau**3*a**2*e**2*u + 31/4*tau**3*a**2*e*e1 - 19/4*tau**3*a**2*e*l*x + 1541/64*tau**3*a**2*e*u*x + 1/12*tau**3*a**2*e*x1 - 3/2*tau**3*a**2*e1*x + 5/32*tau**3*a**2*l**2*u - 23/16*tau**3*a**2*l*u**2 - 1/2*tau**3*a**2*l*u1 - 7/4*tau**3*a**2*l*x**2 - 5/4*tau**3*a**2*l*y**2 - tau**3*a**2*l*I - 1/32*tau**3*a**2*l1*u + 37/48*tau**3*a**2*u**3 + 31/32*tau**3*a**2*u*u1 - 665/384*tau**3*a**2*u*x**2 + 2503/384*tau**3*a**2*u*y**2 - 51/8*tau**3*a**2*u*I - 3/4*tau**3*a**2*u*V + 1/24*tau**3*a**2*u2 + 13/16*tau**3*a**2*x*x1 - 1/16*tau**3*a**2*y*y1 - 5/2*tau**3*a**2*I1 - 1/4*tau**3*a**2*V1 - 25/2*tau**3*a*a1*e**2 + 3/16*tau**3*a*a1*e*x - tau**3*a*a1*l*u + 1/16*tau**3*a*a1*u1 + 17/16*tau**3*a*a1*x**2 + 1/16*tau**3*a*a1*y**2 - 9/4*tau**3*a*a1*I - 1/4*tau**3*a*a1*V + 3/16*tau**3*a*a2*u - 1/2*tau**3*a*e**2*l*y + 1341/64*tau**3*a*e**2*u*y - 9/8*tau**3*a*e**2*y1 + 11/16*tau**3*a*e*e1*y - 2*tau**3*a*e*l*v + tau**3*a*e*l*x*y + 3/2*tau**3*a*e*u*v + 3/4*tau**3*a*e*u*x*y + 1/2*tau**3*a*e*v1 - 7/24*tau**3*a*e*x*y1 - 5/24*tau**3*a*e*x1*y - tau**3*a*e1*v + 3/4*tau**3*a*e1*x*y + tau**3*a*c*u + 1/4*tau**3*a*c1 + 9/8*tau**3*a*l*u**2*y + tau**3*a*l*v*x - tau**3*a*l*y*I + 13/96*tau**3*a*u**3*y - 41/96*tau**3*a*u**2*y1 - 9/16*tau**3*a*u*u1*y - 43/16*tau**3*a*u*v*x - 1/32*tau**3*a*u*x**2*y - 13/32*tau**3*a*u*y**3 + 29/8*tau**3*a*u*y*I + 1/8*tau**3*a*u*y*V - 11/48*tau**3*a*v*x1 - 1/2*tau**3*a*v1*x + 1/4*tau**3*a*y*I1 + 1/24*tau**3*a*y1*I + 3/16*tau**3*a1**2*u - 13/8*tau**3*a1*e**2*y + tau**3*a1*e*v - 1/4*tau**3*a1*e*x*y + 1/4*tau**3*a1*c - 9/16*tau**3*a1*u**2*y - 5/8*tau**3*a1*v*x - 14/3*tau**3*e**4*l + 17/2*tau**3*e**4*u + 37/6*tau**3*e**3*e1 + 85/32*tau**3*e**3*l*x - 457/192*tau**3*e**3*u*x - 79/96*tau**3*e**3*x1 - 15/4*tau**3*e**2*e1*x - 5/32*tau**3*e**2*l**2*u + 17/16*tau**3*e**2*l*u**2 + 1/4*tau**3*e**2*l*u1 + 3/8*tau**3*e**2*l*x**2 + 7/8*tau**3*e**2*l*y**2 - tau**3*e**2*l*I + 1/32*tau**3*e**2*l1*u - 35/48*tau**3*e**2*u**3 - 17/32*tau**3*e**2*u*u1 - 983/384*tau**3*e**2*u*x**2 + 745/384*tau**3*e**2*u*y**2 - 31/8*tau**3*e**2*u*I - 1/2*tau**3*e**2*u*V - 1/48*tau**3*e**2*u2 + 1/8*tau**3*e**2*x*x1 - 1/2*tau**3*e**2*y*y1 - 5/4*tau**3*e**2*I1 - 1/8*tau**3*e**2*V1 + tau**3*e*e1*l*u - 1/16*tau**3*e*e1*u1 + 7/16*tau**3*e*e1*x**2 - 17/16*tau**3*e*e1*y**2 - 9/4*tau**3*e*e1*I - 1/4*tau**3*e*e1*V - 3/16*tau**3*e*e2*u - tau**3*e*g*u - 1/4*tau**3*e*g1 + 9/8*tau**3*e*l*u**2*x + tau**3*e*l*v*y + tau**3*e*l*x*I + 13/96*tau**3*e*u**3*x - 41/96*tau**3*e*u**2*x1 - 9/16*tau**3*e*u*u1*x - 27/16*tau**3*e*u*v*y + 3/32*tau**3*e*u*x**3 - 33/32*tau**3*e*u*x*y**2 - 21/8*tau**3*e*u*x*I - 1/8*tau**3*e*u*x*V - 11/48*tau**3*e*v*y1 - 1/2*tau**3*e*v1*y + 1/4*tau**3*e*x*I1 - 1/24*tau**3*e*x1*I - 3/16*tau**3*e1**2*u - 1/4*tau**3*e1*g - 9/16*tau**3*e1*u**2*x - 5/8*tau**3*e1*v*y - 1/8*tau**3*c*u*y - 1/8*tau**3*g*u*x + 3/8*tau**3*l*u**2*I - 21/64*tau**3*u**3*x**2 + 21/64*tau**3*u**3*y**2 + 1/24*tau**3*u**3*I + 5/48*tau**3*u**3*V - 1/4*tau**3*u**2*I1 - 3/16*tau**3*u*u1*I - 3/16*tau**3*u*x**2*I - 3/16*tau**3*u*y**2*I + 1/48*tau**2*k2*a**3*x - 3/32*tau**2*k2*a*e*u**2 - 1/48*tau**2*k2*e**3*y - 1979/120*tau**2*a**5*e - 1043/960*tau**2*a**5*x - 151/64*tau**2*a**4*e*y + 525/16*tau**2*a**4*v - 2447/144*tau**2*a**4*x*y - 113/3*tau**2*a**3*e**3 - 41/32*tau**2*a**3*e**2*x - 2/3*tau**2*a**3*e*l**2 - 5/3*tau**2*a**3*e*l*u + 1/3*tau**2*a**3*e*l1 + 1/24*tau**2*a**3*e*u**2 - 7/6*tau**2*a**3*e*u1 + 359/144*tau**2*a**3*e*x**2 - 359/144*tau**2*a**3*e*y**2 + 167/2*tau**2*a**3*e*I + 16/3*tau**2*a**3*e*J + 37/2*tau**2*a**3*e*V + 71/6*tau**2*a**3*e1*l - 329/12*tau**2*a**3*e1*u - 23/4*tau**2*a**3*e2 + 1/2*tau**2*a**3*g + 5/24*tau**2*a**3*l**2*x + 1549/96*tau**2*a**3*l*u*x - 35/48*tau**2*a**3*l*x1 - 1/24*tau**2*a**3*l1*x - 2401/64*tau**2*a**3*u**2*x - 217/32*tau**2*a**3*u*x1 - 389/48*tau**2*a**3*u1*x - 167/48*tau**2*a**3*v*y - 31/96*tau**2*a**3*x**3 - 47/96*tau**2*a**3*x*y**2 - 359/48*tau**2*a**3*x*I - 1/3*tau**2*a**3*x*J - 11/6*tau**2*a**3*x*V + 65/192*tau**2*a**3*x2 - 10*tau**2*a**2*a1*e*l + 119/4*tau**2*a**2*a1*e*u - 31/4*tau**2*a**2*a1*e1 - 2*tau**2*a**2*a1*l*x - 239/16*tau**2*a**2*a1*u*x + 9/8*tau**2*a**2*a1*x1 + 4*tau**2*a**2*a2*e + tau**2*a**2*a2*x + 57/32*tau**2*a**2*e**3*y - 673/8*tau**2*a**2*e**2*v - 107/96*tau**2*a**2*e**2*x*y - 26*tau**2*a**2*e*c + 457/32*tau**2*a**2*e*l*u*y - 3/8*tau**2*a**2*e*l*y1 - 481/16*tau**2*a**2*e*u**2*y - 213/32*tau**2*a**2*e*u*y1 - 63/8*tau**2*a**2*e*u1*y + 73/16*tau**2*a**2*e*v*x + 1/2*tau**2*a**2*e*x**2*y - tau**2*a**2*e*y**3 - 73/16*tau**2*a**2*e*y*I + 3/16*tau**2*a**2*e*y2 - 11/8*tau**2*a**2*e1*l*y + 75/16*tau**2*a**2*e1*u*y + 1/8*tau**2*a**2*e1*y1 + 1/16*tau**2*a**2*e2*y + 9/4*tau**2*a**2*c*x - 7/2*tau**2*a**2*g*y + 3/4*tau**2*a**2*d1 - 15/4*tau**2*a**2*d2 - tau**2*a**2*l*u*v + 9/4*tau**2*a**2*l*u*x*y - 1/4*tau**2*a**2*l*v1 - 43/16*tau**2*a**2*u**2*v + 9*tau**2*a**2*u**2*x*y + 3/2*tau**2*a**2*u*v1 - 27/16*tau**2*a**2*u*x*y1 - 13/16*tau**2*a**2*u*x1*y - 1/2*tau**2*a**2*u1*v - 9/8*tau**2*a**2*u1*x*y + 13/8*tau**2*a**2*v*x**2 - 13/8*tau**2*a**2*v*y**2 - 17*tau**2*a**2*v*I - tau**2*a**2*v*V - 1/8*tau**2*a**2*v2 - 1/2*tau**2*a**2*x**3*y + 1/2*tau**2*a**2*x*y**3 + 13/2*tau**2*a**2*x*y*I + 1/2*tau**2*a**2*x*y*V + 2*tau**2*a*a1**2*e + tau**2*a*a1**2*x + 9/8*tau**2*a*a1*e*l*y - 65/8*tau**2*a*a1*e*u*y - 9/16*tau**2*a*a1*e*y1 + 7/8*tau**2*a*a1*e1*y + tau**2*a*a1*l*v - 9/2*tau**2*a*a1*u*v - tau**2*a*a1*u*x*y - 3/4*tau**2*a*a1*v1 - 7/16*tau**2*a*a2*e*y - 1/2*tau**2*a*a2*v + 1163/60*tau**2*a*e**5 + 121/64*tau**2*a*e**4*x - 2/3*tau**2*a*e**3*l**2 - 47/12*tau**2*a*e**3*l*u + 1/3*tau**2*a*e**3*l1 + 73/24*tau**2*a*e**3*u**2 - 19/24*tau**2*a*e**3*u1 - 359/144*tau**2*a*e**3*x**2 + 359/144*tau**2*a*e**3*y**2 - 153/2*tau**2*a*e**3*I - 16/3*tau**2*a*e**3*J - 18*tau**2*a*e**3*V - 5/4*tau**2*a*e**2*e1*l + 61/4*tau**2*a*e**2*e1*u - 5/8*tau**2*a*e**2*e2 - 26*tau**2*a*e**2*g + 19/32*tau**2*a*e**2*l*u*x + 53/16*tau**2*a*e**2*u**2*x - 25/32*tau**2*a*e**2*u*x1 - 5/16*tau**2*a*e**2*u1*x - 73/16*tau**2*a*e**2*v*y + tau**2*a*e**2*x**3 - 3/2*tau**2*a*e**2*x*y**2 - 73/16*tau**2*a*e**2*x*I + tau**2*a*e*e1**2 + 7/8*tau**2*a*e*e1*l*x + 33/8*tau**2*a*e*e1*u*x - 7/16*tau**2*a*e*e1*x1 - 9/16*tau**2*a*e*e2*x - 5/4*tau**2*a*e*c*y + 1/4*tau**2*a*e*g*x - 9/32*tau**2*a*e*l**2*u**2 - 3/2*tau**2*a*e*l*u**3 - 1/16*tau**2*a*e*l*u*u1 + 17/8*tau**2*a*e*l*u*x**2 + 1/8*tau**2*a*e*l*u*y**2 + 2*tau**2*a*e*l*u*I + tau**2*a*e*l*I1 - 3/32*tau**2*a*e*l1*u**2 - 27/64*tau**2*a*e*u**4 + 1/4*tau**2*a*e*u**2*u1 + 509/128*tau**2*a*e*u**2*x**2 + 445/128*tau**2*a*e*u**2*y**2 - 3*tau**2*a*e*u**2*I - 1/16*tau**2*a*e*u*u2 - 31/16*tau**2*a*e*u*x*x1 + 1/16*tau**2*a*e*u*y*y1 - 5/2*tau**2*a*e*u*I1 + 1/64*tau**2*a*e*u1**2 - 17/16*tau**2*a*e*u1*x**2 - 1/16*tau**2*a*e*u1*y**2 - tau**2*a*e*u1*I - 43/2*tau**2*a*e*v**2 - 2*tau**2*a*e*v*x*y - 1/2*tau**2*a*e*x**4 + 1/2*tau**2*a*e*x**2*y**2 + 17/4*tau**2*a*e*x**2*I + 1/2*tau**2*a*e*x**2*V - 1/2*tau**2*a*e*y**4 - 17/4*tau**2*a*e*y**2*I - 1/2*tau**2*a*e*y**2*V - 1/2*tau**2*a*e*I2 - 7*tau**2*a*e*K1 - 34*tau**2*a*e*K2 - 1/2*tau**2*a*e*K0 + 7/8*tau**2*a*e1**2*x + 3/16*tau**2*a*e1*l*u**2 - 5/4*tau**2*a*e1*l*I - 11/16*tau**2*a*e1*u*u1 + 11/16*tau**2*a*e1*u*x**2 - 33/16*tau**2*a*e1*u*y**2 + 25/4*tau**2*a*e1*u*I + 1/4*tau**2*a*e1*u*V + 3/4*tau**2*a*e1*I1 - 11/32*tau**2*a*e2*u**2 + 3/8*tau**2*a*e2*I + 2*tau**2*a*c*v - tau**2*a*c*x*y - 1/8*tau**2*a*g*u**2 + 1/2*tau**2*a*g*x**2 - 1/2*tau**2*a*g*y**2 - 6*tau**2*a*g*I - 1/2*tau**2*a*g*V + 1/4*tau**2*a*g1*u - 5/8*tau**2*a*d1*y + 1/8*tau**2*a*d2*y - 1/2*tau**2*a*r2 + 3/16*tau**2*a*l*u**3*x - 3/4*tau**2*a*l*u*v*y - 1/2*tau**2*a*l*u*x*I + 13/64*tau**2*a*u**4*x - 25/96*tau**2*a*u**3*x1 - 29/32*tau**2*a*u**2*u1*x + 77/16*tau**2*a*u**2*v*y - 1/8*tau**2*a*u**2*x**3 - 7/8*tau**2*a*u**2*x*y**2 + 6*tau**2*a*u**2*x*I + 1/2*tau**2*a*u**2*x*V + 7/16*tau**2*a*u*v*y1 + 1/4*tau**2*a*u*x*I1 + 1/4*tau**2*a*u*x1*I + 3/8*tau**2*a*u1*v*y + 1/4*tau**2*a*u1*x*I + 1/2*tau**2*a*v**2*x + 1/2*tau**2*a*v*x**2*y - 1/2*tau**2*a*v*y**3 - 5*tau**2*a*v*y*I - 1/2*tau**2*a*v*y*V - 1/2*tau**2*a*x**3*I + 1/2*tau**2*a*x*y**2*I + 1/2*tau**2*a*x*K1 + 4*tau**2*a*x*K2 - 7/8*tau**2*a1**2*e*y - 1/2*tau**2*a1**2*v + 55/12*tau**2*a1*e**3*l - 125/12*tau**2*a1*e**3*u - 27/4*tau**2*a1*e**2*e1 - 19/4*tau**2*a1*e**2*u*x + 1/8*tau**2*a1*e**2*x1 - 3/8*tau**2*a1*e*e1*x + 3/16*tau**2*a1*e*l*u**2 + 5/4*tau**2*a1*e*l*I - 11/16*tau**2*a1*e*u*u1 - 25/16*tau**2*a1*e*u*x**2 - 5/16*tau**2*a1*e*u*y**2 - 25/4*tau**2*a1*e*u*I - 1/4*tau**2*a1*e*u*V - 3/4*tau**2*a1*e*I1 - 5/8*tau**2*a1*e1*u**2 - 1/4*tau**2*a1*g*u - 9/16*tau**2*a1*u**3*x + 1/4*tau**2*a1*u*v*y - 1/4*tau**2*a1*u*x*I - 19/8*tau**2*a2*e**3 + 1/4*tau**2*a2*e**2*x - 11/32*tau**2*a2*e*u**2 - 3/8*tau**2*a2*e*I + 1973/960*tau**2*e**5*y - 145/48*tau**2*e**4*v + 467/576*tau**2*e**4*x*y - 7/2*tau**2*e**3*c - 5/24*tau**2*e**3*l**2*y - 649/96*tau**2*e**3*l*u*y + 17/48*tau**2*e**3*l*y1 + 1/24*tau**2*e**3*l1*y + 1169/64*tau**2*e**3*u**2*y + 83/32*tau**2*e**3*u*y1 + 19/6*tau**2*e**3*u1*y + 167/48*tau**2*e**3*v*x - 49/96*tau**2*e**3*x**2*y + 31/96*tau**2*e**3*y**3 - 359/48*tau**2*e**3*y*I - 1/3*tau**2*e**3*y*J - 11/6*tau**2*e**3*y*V - 29/192*tau**2*e**3*y2 + 7/8*tau**2*e**2*e1*l*y + 87/8*tau**2*e**2*e1*u*y - 3/4*tau**2*e**2*e1*y1 - 9/16*tau**2*e**2*e2*y + 2*tau**2*e**2*c*x - 11/4*tau**2*e**2*g*y + 2*tau**2*e**2*d1 + 2*tau**2*e**2*l*u*x*y - 1/8*tau**2*e**2*l*v1 - 51/16*tau**2*e**2*u**2*v + 19/4*tau**2*e**2*u**2*x*y + 1/4*tau**2*e**2*u*v1 - tau**2*e**2*u*x*y1 - 9/8*tau**2*e**2*u*x1*y - 1/2*tau**2*e**2*u1*v - tau**2*e**2*u1*x*y - 11/8*tau**2*e**2*v*x**2 + 11/8*tau**2*e**2*v*y**2 + 10*tau**2*e**2*v*I + 1/2*tau**2*e**2*v*V - 1/16*tau**2*e**2*v2 + 1/4*tau**2*e**2*x**3*y - 1/4*tau**2*e**2*x*y**3 - 3*tau**2*e**2*x*y*I - 1/4*tau**2*e**2*x*y*V - tau**2*e*e1**2*y + tau**2*e*e1*l*v - 9/2*tau**2*e*e1*u*v - 5/2*tau**2*e*e1*u*x*y - 3/4*tau**2*e*e1*v1 - 1/2*tau**2*e*e2*v - 1/8*tau**2*e*c*u**2 - 1/2*tau**2*e*c*x**2 + 1/2*tau**2*e*c*y**2 + 6*tau**2*e*c*I + 1/2*tau**2*e*c*V + 1/4*tau**2*e*c1*u + tau**2*e*g*v - 1/2*tau**2*e*g*x*y - 3/8*tau**2*e*d1*x - 1/8*tau**2*e*d2*x - 1/2*tau**2*e*r1 - 3/16*tau**2*e*l*u**3*y + 3/4*tau**2*e*l*u*v*x - 1/2*tau**2*e*l*u*y*I - 13/64*tau**2*e*u**4*y + 25/96*tau**2*e*u**3*y1 + 29/32*tau**2*e*u**2*u1*y - 77/16*tau**2*e*u**2*v*x - 5/8*tau**2*e*u**2*x**2*y + 9/8*tau**2*e*u**2*y**3 + 4*tau**2*e*u**2*y*I + 1/2*tau**2*e*u**2*y*V - 7/16*tau**2*e*u*v*x1 - 1/2*tau**2*e*u*v1*x - 3/4*tau**2*e*u*y*I1 + 1/4*tau**2*e*u*y1*I - 3/8*tau**2*e*u1*v*x + 1/4*tau**2*e*u1*y*I - 1/2*tau**2*e*v**2*y + 1/2*tau**2*e*v*x**3 - 1/2*tau**2*e*v*x*y**2 - 5*tau**2*e*v*x*I - 1/2*tau**2*e*v*x*V + 1/2*tau**2*e*x**2*y*I - 1/2*tau**2*e*y**3*I - 1/2*tau**2*e*y*K1 - 4*tau**2*e*y*K2 - 1/2*tau**2*e1**2*v - 1/4*tau**2*e1*c*u + 9/16*tau**2*e1*u**3*y - 1/4*tau**2*e1*u*v*x - 1/4*tau**2*e1*u*y*I + 1/2*tau**2*c*g - 1/2*tau**2*c*u**2*x + 1/2*tau**2*c*v*y - 1/2*tau**2*c*x*I + 1/2*tau**2*g*u**2*y - 1/2*tau**2*g*v*x - 1/2*tau**2*g*y*I - 1/16*tau**2*d1*u**2 - 1/4*tau**2*d1*I + 1/16*tau**2*d2*u**2 - 1/4*tau**2*d2*I - 5/16*tau**2*l*u**3*v + 9/32*tau**2*u**4*v + 1/2*tau**2*u**4*x*y + 1/4*tau**2*u**3*v1 + 15/32*tau**2*u**2*u1*v + 5/16*tau**2*u**2*v*x**2 + 5/16*tau**2*u**2*v*y**2 - 4/3*tau**2*v**3 - 1/4*tau**2*v**2*x*y + 1/2*tau**2*v*x**2*I - 1/2*tau**2*v*y**2*I - 1/2*tau**2*v*K1 - 7/2*tau**2*v*K2 + 1/24*tau*k2*a**4*u + 1/24*tau*k2*a**3*a1 - 1/24*tau*k2*a**3*u*y - 1/8*tau*k2*a**2*e*e1 - 1/4*tau*k2*a**2*e*u*x - 1/32*tau*k2*a**2*u**3 + 1/8*tau*k2*a*a1*e**2 - 1/4*tau*k2*a*e**2*u*y - 1/24*tau*k2*e**4*u - 1/24*tau*k2*e**3*e1 - 1/24*tau*k2*e**3*u*x + 1/32*tau*k2*e**2*u**3 - 3647/60*tau*a**6*u - 331/30*tau*a**5*a1 + 53/480*tau*a**5*l*y - 5231/60*tau*a**5*u*y + 2911/480*tau*a**5*y1 - 111/4*tau*a**4*a1*y + 699/8*tau*a**4*e**2*u - 19/6*tau*a**4*e*e1 + 13/96*tau*a**4*e*l*x - 341/4*tau*a**4*e*u*x + 213/32*tau*a**4*e*x1 - 331/12*tau*a**4*e1*x + 1/24*tau*a**4*l**2*u + 31/24*tau*a**4*l*u**2 + 1/3*tau*a**4*l*u1 + 1/24*tau*a**4*l*x**2 - 1/24*tau*a**4*l*y**2 + 3/8*tau*a**4*l1*u - 75/8*tau*a**4*u**3 - 233/48*tau*a**4*u*u1 - 949/32*tau*a**4*u*x**2 + 2561/96*tau*a**4*u*y**2 - 1235/6*tau*a**4*u*I - 16/3*tau*a**4*u*J - 217/6*tau*a**4*u*V + 1/4*tau*a**4*u2 + 575/144*tau*a**4*x*x1 - 575/144*tau*a**4*y*y1 - 197/3*tau*a**4*I1 - 4/3*tau*a**4*J1 - 10*tau*a**4*V1 + 425/12*tau*a**3*a1*e**2 + 21/4*tau*a**3*a1*e*x + 1/24*tau*a**3*a1*l**2 + 3/2*tau*a**3*a1*l*u + 3/8*tau*a**3*a1*l1 - 227/8*tau*a**3*a1*u**2 - 55/12*tau*a**3*a1*u1 - 5/32*tau*a**3*a1*x**2 - 127/96*tau*a**3*a1*y**2 - 91*tau*a**3*a1*I - 8/3*tau*a**3*a1*J - 53/3*tau*a**3*a1*V + 1/3*tau*a**3*a2*l - 11/3*tau*a**3*a2*u + 1/4*tau*a**3*a3 - 1/16*tau*a**3*e**2*l*y + 17/2*tau*a**3*e**2*u*y - 17/16*tau*a**3*e**2*y1 - 13/4*tau*a**3*e*e1*y + 1/6*tau*a**3*e*l*x*y + 251/2*tau*a**3*e*u*v - 79/6*tau*a**3*e*u*x*y + 74/3*tau*a**3*e*v1 + 23/72*tau*a**3*e*x*y1 + 23/72*tau*a**3*e*x1*y + 127/6*tau*a**3*e1*v - 4/3*tau*a**3*e1*x*y + 50*tau*a**3*c*u + 35/3*tau*a**3*c1 - 1/48*tau*a**3*l**2*u*y + 39/32*tau*a**3*l*u**2*y - 1/48*tau*a**3*l*u*y1 - 1/12*tau*a**3*l*u1*y + 1/24*tau*a**3*l*v*x + 1/24*tau*a**3*l*y*I - 5/48*tau*a**3*l1*u*y + 77/12*tau*a**3*u**3*y - 125/96*tau*a**3*u**2*y1 + 23/48*tau*a**3*u*u1*y - 151/12*tau*a**3*u*v*x - 433/192*tau*a**3*u*x**2*y + 431/192*tau*a**3*u*y**3 + 109/3*tau*a**3*u*y*I + 2/3*tau*a**3*u*y*J + 31/6*tau*a**3*u*y*V - 13/64*tau*a**3*u*y2 - 5/16*tau*a**3*u1*y1 - 1/8*tau*a**3*u2*y + 3/8*tau*a**3*v*x1 - 1/4*tau*a**3*v1*x - 1/12*tau*a**3*x**2*y1 - 1/6*tau*a**3*x*x1*y + 1/4*tau*a**3*y**2*y1 - 37/12*tau*a**3*y*I1 - 1/3*tau*a**3*y*V1 - 37/24*tau*a**3*y1*I - 1/6*tau*a**3*y1*V - 27/4*tau*a**2*a1**2*u + tau*a**2*a1*a2 + 17/8*tau*a**2*a1*e**2*y + 85/2*tau*a**2*a1*e*v + 20*tau*a**2*a1*c + 13/8*tau*a**2*a1*l*u*y + 2*tau*a**2*a1*u**2*y - 27/16*tau*a**2*a1*u*y1 - 3/4*tau*a**2*a1*u1*y + 7/4*tau*a**2*a1*v*x - tau*a**2*a1*x**2*y + tau*a**2*a1*y**3 + 11/2*tau*a**2*a1*y*I - 15/16*tau*a**2*a2*u*y - 3403/48*tau*a**2*e**4*u - 589/12*tau*a**2*e**3*e1 - 1/16*tau*a**2*e**3*l*x + 12*tau*a**2*e**3*u*x - 17/16*tau*a**2*e**3*x1 - 3/8*tau*a**2*e**2*e1*x + 1/8*tau*a**2*e**2*l*u**2 + 1/4*tau*a**2*e**2*l*u1 + 1/16*tau*a**2*e**2*l*x**2 - 1/16*tau*a**2*e**2*l*y**2 + 1/4*tau*a**2*e**2*l1*u - 17/2*tau*a**2*e**2*u**3 - 79/16*tau*a**2*e**2*u*u1 - 1/2*tau*a**2*e**2*u*x**2 - 5/2*tau*a**2*e**2*u*y**2 + 156*tau*a**2*e**2*u*I + 5*tau*a**2*e**2*u*J + 135/4*tau*a**2*e**2*u*V + 1/8*tau*a**2*e**2*u2 + 47/96*tau*a**2*e**2*x*x1 - 47/96*tau*a**2*e**2*y*y1 + 79/2*tau*a**2*e**2*I1 + tau*a**2*e**2*J1 + 15/2*tau*a**2*e**2*V1 - 1/8*tau*a**2*e*e1*l**2 - 1/2*tau*a**2*e*e1*l*u + 3/8*tau*a**2*e*e1*l1 - 171/8*tau*a**2*e*e1*u**2 - 19/4*tau*a**2*e*e1*u1 - 1/32*tau*a**2*e*e1*x**2 - 49/32*tau*a**2*e*e1*y**2 + 70*tau*a**2*e*e1*I + 2*tau*a**2*e*e1*J + 14*tau*a**2*e*e1*V + 1/2*tau*a**2*e*e2*l - 7/2*tau*a**2*e*e2*u + 75/2*tau*a**2*e*g*u + 10*tau*a**2*e*g1 - 5/16*tau*a**2*e*l**2*u*x - 3/2*tau*a**2*e*l*u**2*x + 11/16*tau*a**2*e*l*u*x1 + 1/2*tau*a**2*e*l*u1*x - 1/8*tau*a**2*e*l*v*y + 1/8*tau*a**2*e*l*x*I + 3/16*tau*a**2*e*l1*u*x - 223/48*tau*a**2*e*u**3*x + 1/8*tau*a**2*e*u**2*x1 - 25/8*tau*a**2*e*u*u1*x + 1/4*tau*a**2*e*u*v*y - 117/64*tau*a**2*e*u*x**3 + 107/64*tau*a**2*e*u*x*y**2 + 25*tau*a**2*e*u*x*I + 3*tau*a**2*e*u*x*V - 25/64*tau*a**2*e*u*x2 - 1/2*tau*a**2*e*u1*x1 - 1/4*tau*a**2*e*u2*x + 3/8*tau*a**2*e*v*y1 + 7/4*tau*a**2*e*v1*y - 3/4*tau*a**2*e*x**2*x1 + 1/2*tau*a**2*e*x*y*y1 - 1/4*tau*a**2*e*x*I1 + 1/4*tau*a**2*e*x1*y**2 - 1/8*tau*a**2*e*x1*I + 1/4*tau*a**2*e1**2*u + 6*tau*a**2*e1*g - 1/8*tau*a**2*e1*l*u*x + 5*tau*a**2*e1*u**2*x - 17/16*tau*a**2*e1*u*x1 - 11/8*tau*a**2*e1*u1*x + 5/4*tau*a**2*e1*v*y - tau*a**2*e1*x**3 + tau*a**2*e1*x*y**2 + 23/2*tau*a**2*e1*x*I + tau*a**2*e1*x*V - 27/16*tau*a**2*e2*u*x - 43/4*tau*a**2*c*u*y + 1/4*tau*a**2*c*y1 - 13/4*tau*a**2*g*u*x + 1/4*tau*a**2*g*x1 + tau*a**2*g1*x + 23/96*tau*a**2*l**2*u**3 - 7/16*tau*a**2*l*u**4 - 11/16*tau*a**2*l*u**2*u1 + 1/16*tau*a**2*l*u**2*x**2 - 23/16*tau*a**2*l*u**2*y**2 + 3/2*tau*a**2*l*u**2*I + 1/2*tau*a**2*l*u*I1 - 25/96*tau*a**2*l1*u**3 + 3/64*tau*a**2*u**5 + 3/32*tau*a**2*u**3*u1 + 267/128*tau*a**2*u**3*x**2 - 149/128*tau*a**2*u**3*y**2 + 23/8*tau*a**2*u**3*I + 3/4*tau*a**2*u**3*V + 1/16*tau*a**2*u**2*u2 - 17/8*tau*a**2*u**2*x*x1 + 2*tau*a**2*u**2*y*y1 - 1/2*tau*a**2*u**2*I1 + 1/4*tau*a**2*u**2*V1 - 3/64*tau*a**2*u*u1**2 - 75/32*tau*a**2*u*u1*x**2 + 21/32*tau*a**2*u*u1*y**2 - 7/4*tau*a**2*u*u1*I + 71/4*tau*a**2*u*v**2 + tau*a**2*u*v*x*y - tau*a**2*u*x**4 + tau*a**2*u*x**2*y**2 + 9*tau*a**2*u*x**2*I + tau*a**2*u*x**2*V - tau*a**2*u*y**4 - 9*tau*a**2*u*y**2*I - tau*a**2*u*y**2*V - 1/2*tau*a**2*u*I2 + 5*tau*a**2*u*K1 + 95/2*tau*a**2*u*K2 - 1/4*tau*a**2*u1*I1 + 9*tau*a**2*v*v1 + 1/4*tau*a**2*v*x*y1 + 1/4*tau*a**2*v*x1*y + tau*a**2*v1*x*y - tau*a**2*x**2*I1 - tau*a**2*x*x1*I + tau*a**2*y**2*I1 + tau*a**2*y*y1*I + tau*a**2*K11 + 10*tau*a**2*K21 + 1/4*tau*a*a1**3 - 7/8*tau*a*a1**2*u*y - 145/8*tau*a*a1*e**4 - 5/4*tau*a*a1*e**3*x + 1/8*tau*a*a1*e**2*l**2 + 5/4*tau*a*a1*e**2*l*u - 1/8*tau*a*a1*e**2*l1 + 7/8*tau*a*a1*e**2*u**2 - 5/8*tau*a*a1*e**2*u1 + 65/32*tau*a*a1*e**2*x**2 - 63/32*tau*a*a1*e**2*y**2 + 59/2*tau*a*a1*e**2*I + tau*a*a1*e**2*J + 7*tau*a*a1*e**2*V - 7/2*tau*a*a1*e*e1*u - 3/4*tau*a*a1*e*e2 + 6*tau*a*a1*e*g + 3/4*tau*a*a1*e*l*u*x + 67/16*tau*a*a1*e*u**2*x - 2*tau*a*a1*e*u*x1 - 7/4*tau*a*a1*e*u1*x + 3/2*tau*a*a1*e*v*y - tau*a*a1*e*x**3 + tau*a*a1*e*x*y**2 + 5/2*tau*a*a1*e*x*I + 3/4*tau*a*a1*e1**2 - 1/2*tau*a*a1*e1*u*x - tau*a*a1*c*y + tau*a*a1*g*x - 1/4*tau*a*a1*l*u**3 + 1/2*tau*a*a1*l*u*I + 1/16*tau*a*a1*u**4 - 7/16*tau*a*a1*u**2*u1 - 19/16*tau*a*a1*u**2*x**2 - 3/16*tau*a*a1*u**2*y**2 + 7/4*tau*a*a1*u**2*I + 1/4*tau*a*a1*u**2*V - 1/2*tau*a*a1*u*I1 + 1/4*tau*a*a1*u1*I + 5/2*tau*a*a1*v**2 + tau*a*a1*v*x*y - tau*a*a1*x**2*I + tau*a*a1*y**2*I + tau*a*a1*K1 + 9*tau*a*a1*K2 - 1/4*tau*a*a2*e**2*l - 5/4*tau*a*a2*e**2*u - 1/4*tau*a*a2*e*e1 - 11/8*tau*a*a2*e*u*x - 3/16*tau*a*a2*u**3 + 1/8*tau*a*a3*e**2 + 1/32*tau*a*e**4*l*y + 9/4*tau*a*e**4*u*y + 13/32*tau*a*e**4*y1 + 13/4*tau*a*e**3*e1*y - 1/6*tau*a*e**3*l*x*y - 89/2*tau*a*e**3*u*v + 19/6*tau*a*e**3*u*x*y - 23/3*tau*a*e**3*v1 - 23/72*tau*a*e**3*x*y1 - 23/72*tau*a*e**3*x1*y - 43/2*tau*a*e**2*e1*v - 2*tau*a*e**2*e1*x*y - 6*tau*a*e**2*c*u - tau*a*e**2*c1 - 5/16*tau*a*e**2*l**2*u*y - 7/4*tau*a*e**2*l*u**2*y + 9/16*tau*a*e**2*l*u*y1 + 3/8*tau*a*e**2*l*u1*y - 1/8*tau*a*e**2*l*v*x - 1/8*tau*a*e**2*l*y*I + 1/16*tau*a*e**2*l1*u*y - 39/16*tau*a*e**2*u**3*y + 33/16*tau*a*e**2*u**2*y1 + 2*tau*a*e**2*u*u1*y - 29/4*tau*a*e**2*u*v*x - 53/64*tau*a*e**2*u*x**2*y + 43/64*tau*a*e**2*u*y**3 - 17/2*tau*a*e**2*u*y*I - 3/2*tau*a*e**2*u*y*V - 29/64*tau*a*e**2*u*y2 - 5/8*tau*a*e**2*u1*y1 - 5/16*tau*a*e**2*u2*y + 3/8*tau*a*e**2*v*x1 + 3/4*tau*a*e**2*v1*x + 1/4*tau*a*e**2*x**2*y1 + 1/2*tau*a*e**2*x*x1*y - 3/4*tau*a*e**2*y**2*y1 - 5/4*tau*a*e**2*y*I1 - 5/8*tau*a*e**2*y1*I - 5*tau*a*e*e1*c + 3/4*tau*a*e*e1*l*u*y + 91/16*tau*a*e*e1*u**2*y - tau*a*e*e1*u*y1 - 3/4*tau*a*e*e1*u1*y + 3/2*tau*a*e*e1*v*x + tau*a*e*e1*x**2*y - tau*a*e*e1*y**3 - 5/2*tau*a*e*e1*y*I - 3/8*tau*a*e*e2*u*y - 19/2*tau*a*e*c*u*x - 9/2*tau*a*e*g*u*y - 3/2*tau*a*e*d1*u - 9/2*tau*a*e*d2*u - tau*a*e*d21 + 3/2*tau*a*e*u**3*v - 7/4*tau*a*e*u**3*x*y + 2*tau*a*e*u**2*v1 + 3/8*tau*a*e*u**2*x*y1 + 1/8*tau*a*e*u**2*x1*y + tau*a*e*u*u1*v + 1/2*tau*a*e*u*u1*x*y + tau*a*e*u*v*x**2 - tau*a*e*u*v*y**2 - 48*tau*a*e*u*v*I - 6*tau*a*e*u*v*V + 1/2*tau*a*e*u*v2 + tau*a*e*u*x**3*y - tau*a*e*u*x*y**3 - 5*tau*a*e*u*x*y*I - tau*a*e*u*x*y*V + 1/2*tau*a*e*u1*v1 + tau*a*e*v*x*x1 - tau*a*e*v*y*y1 - 6*tau*a*e*v*I1 - tau*a*e*v*V1 + tau*a*e*v1*x**2 - tau*a*e*v1*y**2 - 9*tau*a*e*v1*I - tau*a*e*v1*V + tau*a*e*x*y*I1 + 1/2*tau*a*e*x*y1*I + 1/2*tau*a*e*x1*y*I - 15/8*tau*a*e1**2*u*y - 2*tau*a*e1*c*x - 3/2*tau*a*e1*d1 + 1/2*tau*a*e1*d2 + 2*tau*a*e1*u**2*v - 5/4*tau*a*e1*u**2*x*y - 1/2*tau*a*e1*u*v1 + 1/2*tau*a*e1*u1*v + tau*a*e1*v*x**2 - tau*a*e1*v*y**2 - 9*tau*a*e1*v*I - tau*a*e1*v*V + tau*a*e1*x*y*I + 1/2*tau*a*e2*u*v - tau*a*c*u**3 - 2*tau*a*c*u*x**2 + 2*tau*a*c*u*y**2 - 8*tau*a*c*u*I - 2*tau*a*c*I1 - 1/4*tau*a*c1*u**2 - tau*a*c1*I - 6*tau*a*g*u*v - tau*a*g*u*x*y - tau*a*g*v1 - tau*a*g1*v - 7/4*tau*a*d1*u*x + 3/4*tau*a*d2*u*x + 1/8*tau*a*l*u**4*y - 3/4*tau*a*l*u**2*y*I + 19/192*tau*a*u**5*y + 17/64*tau*a*u**4*y1 + 9/16*tau*a*u**3*u1*y + 23/48*tau*a*u**3*v*x + 1/32*tau*a*u**3*x**2*y + 13/32*tau*a*u**3*y**3 - 7/6*tau*a*u**3*y*I - 1/8*tau*a*u**3*y*V + 7/16*tau*a*u**2*v*x1 - 1/4*tau*a*u**2*v1*x + 1/2*tau*a*u**2*y1*I + tau*a*u*u1*v*x + 1/8*tau*a*u*u1*y*I - 5/2*tau*a*u*v**2*y + tau*a*u*v*x**3 - tau*a*u*v*x*y**2 - 11/2*tau*a*u*v*x*I - tau*a*u*v*x*V + tau*a*u*x**2*y*I - tau*a*u*y**3*I - tau*a*u*y*K1 - 13/2*tau*a*u*y*K2 + tau*a*v*x*I1 + 1/2*tau*a*v*x1*I + tau*a*v1*x*I + tau*a*y*K21 + 1/2*tau*a*y1*K2 - 1/4*tau*a1**2*e**2*l - 9/4*tau*a1**2*e**2*u - 3/4*tau*a1**2*e*e1 - 15/8*tau*a1**2*e*u*x - 3/16*tau*a1**2*u**3 + 3/8*tau*a1*a2*e**2 + 61/48*tau*a1*e**4*y - 37/6*tau*a1*e**3*v - 2/3*tau*a1*e**3*x*y + 1/2*tau*a1*e**2*l*u*y + 55/16*tau*a1*e**2*u**2*y - 5/4*tau*a1*e**2*u*y1 - 19/16*tau*a1*e**2*u1*y + 3/4*tau*a1*e**2*v*x + 1/2*tau*a1*e**2*x**2*y - 1/2*tau*a1*e**2*y**3 - 21/4*tau*a1*e**2*y*I - 1/2*tau*a1*e**2*y*V - 3/2*tau*a1*e*e1*u*y - tau*a1*e*g*y + 1/2*tau*a1*e*d1 - 3/2*tau*a1*e*d2 - 2*tau*a1*e*u**2*v - 1/4*tau*a1*e*u**2*x*y + 1/2*tau*a1*e*u*v1 - 1/2*tau*a1*e*u1*v + tau*a1*e*v*x**2 - tau*a1*e*v*y**2 - 9*tau*a1*e*v*I - tau*a1*e*v*V + tau*a1*e*x*y*I - 1/4*tau*a1*c*u**2 - tau*a1*c*I - tau*a1*g*v + 5/16*tau*a1*u**4*y + 5/8*tau*a1*u**2*v*x - 1/4*tau*a1*u**2*y*I - 1/2*tau*a1*v**2*y + tau*a1*v*x*I - 21/16*tau*a2*e**2*u*y - 1/2*tau*a2*e*u*v + 5273/240*tau*e**6*u + 2719/120*tau*e**5*e1 + 1/160*tau*e**5*l*x + 229/60*tau*e**5*u*x - 89/480*tau*e**5*x1 - 67/48*tau*e**4*e1*x - 1/24*tau*e**4*l**2*u - 11/12*tau*e**4*l*u**2 - 1/12*tau*e**4*l*u1 - 1/96*tau*e**4*l*x**2 + 1/96*tau*e**4*l*y**2 - 1/8*tau*e**4*l1*u + 35/8*tau*e**4*u**3 + 37/24*tau*e**4*u*u1 + 21/32*tau*e**4*u*x**2 - 65/96*tau*e**4*u*y**2 - 287/4*tau*e**4*u*I - 5/2*tau*e**4*u*J - 31/2*tau*e**4*u*V - 1/8*tau*e**4*u2 - 95/576*tau*e**4*x*x1 + 95/576*tau*e**4*y*y1 - 109/8*tau*e**4*I1 - 5/12*tau*e**4*J1 - 67/24*tau*e**4*V1 - 1/24*tau*e**3*e1*l**2 - 5/4*tau*e**3*e1*l*u - 1/8*tau*e**3*e1*l1 + 115/8*tau*e**3*e1*u**2 + 35/24*tau*e**3*e1*u1 - 65/96*tau*e**3*e1*x**2 + 21/32*tau*e**3*e1*y**2 - 101/2*tau*e**3*e1*I - 5/3*tau*e**3*e1*J - 32/3*tau*e**3*e1*V - 1/12*tau*e**3*e2*l + 17/12*tau*e**3*e2*u - 1/8*tau*e**3*e3 - 51/2*tau*e**3*g*u - 14/3*tau*e**3*g1 - 1/48*tau*e**3*l**2*u*x - 1/32*tau*e**3*l*u**2*x + 5/48*tau*e**3*l*u*x1 + 1/24*tau*e**3*l*u1*x + 1/24*tau*e**3*l*v*y - 1/24*tau*e**3*l*x*I + 1/48*tau*e**3*l1*u*x + 83/24*tau*e**3*u**3*x - 35/96*tau*e**3*u**2*x1 - 19/48*tau*e**3*u*u1*x - 61/12*tau*e**3*u*v*y - 49/192*tau*e**3*u*x**3 + 47/192*tau*e**3*u*x*y**2 - 119/6*tau*e**3*u*x*I - 2/3*tau*e**3*u*x*J - 11/3*tau*e**3*u*x*V - 9/64*tau*e**3*u*x2 - 3/16*tau*e**3*u1*x1 - 1/16*tau*e**3*u2*x + 3/8*tau*e**3*v*y1 + 3/4*tau*e**3*v1*y + 1/4*tau*e**3*x**2*x1 - 1/6*tau*e**3*x*y*y1 + 19/12*tau*e**3*x*I1 + 1/3*tau*e**3*x*V1 - 1/12*tau*e**3*x1*y**2 + 19/24*tau*e**3*x1*I + 1/6*tau*e**3*x1*V - 1/4*tau*e**2*e1**2*l + 21/4*tau*e**2*e1**2*u - 5/8*tau*e**2*e1*e2 - 13*tau*e**2*e1*g + 1/2*tau*e**2*e1*l*u*x + 31/16*tau*e**2*e1*u**2*x - tau*e**2*e1*u*x1 - 11/16*tau*e**2*e1*u1*x + 9/4*tau*e**2*e1*v*y + 1/2*tau*e**2*e1*x**3 - 1/2*tau*e**2*e1*x*y**2 + 3/4*tau*e**2*e1*x*I + 1/2*tau*e**2*e1*x*V - 13/16*tau*e**2*e2*u*x - 11/4*tau*e**2*c*u*y + 1/4*tau*e**2*c*y1 + 1/2*tau*e**2*c1*y - 25/4*tau*e**2*g*u*x + 1/4*tau*e**2*g*x1 + 1/2*tau*e**2*g1*x - 7/96*tau*e**2*l**2*u**3 + 3/16*tau*e**2*l*u**4 + 7/16*tau*e**2*l*u**2*u1 + 11/16*tau*e**2*l*u**2*x**2 - 5/16*tau*e**2*l*u**2*y**2 + tau*e**2*l*u**2*I + 1/4*tau*e**2*l*u*I1 + 17/96*tau*e**2*l1*u**3 + 1/64*tau*e**2*u**5 + 3/32*tau*e**2*u**3*u1 - 27/128*tau*e**2*u**3*x**2 - 27/128*tau*e**2*u**3*y**2 + 15/8*tau*e**2*u**3*I + 1/2*tau*e**2*u**3*V - 17/16*tau*e**2*u**2*x*x1 + 29/16*tau*e**2*u**2*y*y1 - 1/2*tau*e**2*u**2*I1 + 1/8*tau*e**2*u**2*V1 + 3/64*tau*e**2*u*u1**2 - 15/32*tau*e**2*u*u1*x**2 + 57/32*tau*e**2*u*u1*y**2 - tau*e**2*u*u1*I - 31/4*tau*e**2*u*v**2 + tau*e**2*u*v*x*y + 1/2*tau*e**2*u*x**4 - 1/2*tau*e**2*u*x**2*y**2 - 7/2*tau*e**2*u*x**2*I - 1/2*tau*e**2*u*x**2*V + 1/2*tau*e**2*u*y**4 + 7/2*tau*e**2*u*y**2*I + 1/2*tau*e**2*u*y**2*V - 1/4*tau*e**2*u*I2 - 3*tau*e**2*u*K1 - 55/2*tau*e**2*u*K2 - 1/8*tau*e**2*u1*I1 - 3*tau*e**2*v*v1 - 1/4*tau*e**2*v*x*y1 - 1/4*tau*e**2*v*x1*y - 1/2*tau*e**2*v1*x*y + 1/2*tau*e**2*x**2*I1 + 1/2*tau*e**2*x*x1*I - 1/2*tau*e**2*y**2*I1 - 1/2*tau*e**2*y*y1*I - 1/2*tau*e**2*K11 - 5*tau*e**2*K21 - 1/4*tau*e*e1**3 - 7/8*tau*e*e1**2*u*x + tau*e*e1*c*y + 1/4*tau*e*e1*l*u**3 + 1/2*tau*e*e1*l*u*I - 1/16*tau*e*e1*u**4 + 7/16*tau*e*e1*u**2*u1 - 5/16*tau*e*e1*u**2*x**2 + 35/16*tau*e*e1*u**2*y**2 + 7/4*tau*e*e1*u**2*I + 1/4*tau*e*e1*u**2*V - 1/2*tau*e*e1*u*I1 + 1/4*tau*e*e1*u1*I - 5/2*tau*e*e1*v**2 - tau*e*e1*v*x*y + tau*e*e1*x**2*I - tau*e*e1*y**2*I - tau*e*e1*K1 - 9*tau*e*e1*K2 + 3/16*tau*e*e2*u**3 + 6*tau*e*c*u*v + tau*e*c*u*x*y + tau*e*c*v1 + tau*e*c1*v + tau*e*g*u**3 - tau*e*g*u*x**2 + tau*e*g*u*y**2 - 6*tau*e*g*u*I - tau*e*g*I1 + 1/4*tau*e*g1*u**2 - tau*e*g1*I + 1/4*tau*e*d1*u*y + 3/4*tau*e*d2*u*y + 1/8*tau*e*l*u**4*x + 3/4*tau*e*l*u**2*x*I + 19/192*tau*e*u**5*x + 17/64*tau*e*u**4*x1 + 9/16*tau*e*u**3*u1*x + 71/48*tau*e*u**3*v*y - 3/32*tau*e*u**3*x**3 + 33/32*tau*e*u**3*x*y**2 + 1/6*tau*e*u**3*x*I + 1/8*tau*e*u**3*x*V + 7/16*tau*e*u**2*v*y1 + 3/4*tau*e*u**2*v1*y - 1/2*tau*e*u**2*x*I1 - 1/2*tau*e*u**2*x1*I + tau*e*u*u1*v*y - 1/8*tau*e*u*u1*x*I - 5/2*tau*e*u*v**2*x - tau*e*u*v*x**2*y + tau*e*u*v*y**3 + 11/2*tau*e*u*v*y*I + tau*e*u*v*y*V + tau*e*u*x**3*I - tau*e*u*x*y**2*I - tau*e*u*x*K1 - 13/2*tau*e*u*x*K2 - tau*e*v*y*I1 - 1/2*tau*e*v*y1*I - tau*e*v1*y*I + tau*e*x*K21 + 1/2*tau*e*x1*K2 + 3/16*tau*e1**2*u**3 + tau*e1*c*v + 1/4*tau*e1*g*u**2 - tau*e1*g*I + 5/16*tau*e1*u**4*x + 5/8*tau*e1*u**2*v*y + 1/4*tau*e1*u**2*x*I - 1/2*tau*e1*v**2*x - tau*e1*v*y*I + 1/8*tau*c*u**3*y + tau*c*u*v*x + tau*c*u*y*I + 1/8*tau*g*u**3*x + tau*g*u*v*y - tau*g*u*x*I + 1/8*tau*l*u**4*I + 15/128*tau*u**5*x**2 - 15/128*tau*u**5*y**2 - 1/32*tau*u**5*V + 1/8*tau*u**4*I1 + 3/16*tau*u**3*u1*I + 3/16*tau*u**3*x**2*I + 3/16*tau*u**3*y**2*I - 1/2*tau*u*v**2*x**2 + 1/2*tau*u*v**2*y**2 - 3*tau*u*v**2*I - tau*u*v*x*y*I - 1/2*tau*v**2*I1 - tau*v*v1*I - 73/120*k2*a**5*e + 13/48*k2*a**4*v + 17/36*k2*a**3*e**3 - 1/6*k2*a**3*e*u**2 - 5/6*k2*a**3*e*I - 1/6*k2*a**3*e*V - 1/24*k2*a**3*e1*u + 1/12*k2*a**3*g - 1/48*k2*a**3*u**2*x - 1/8*k2*a**2*a1*e*u + 9/8*k2*a**2*e**2*v + 1/4*k2*a**2*e*c + 1/4*k2*a**2*v*I - 23/120*k2*a*e**5 - 1/6*k2*a*e**3*u**2 + 5/6*k2*a*e**3*I + 1/6*k2*a*e**3*V - 1/8*k2*a*e**2*e1*u + 1/4*k2*a*e**2*g + 1/64*k2*a*e*u**4 + 1/2*k2*a*e*K2 - 1/24*k2*a1*e**3*u + 1/16*k2*e**4*v + 1/12*k2*e**3*c + 1/48*k2*e**3*u**2*y - 1/4*k2*e**2*v*I - 197/3*a**7*e + 195/2*a**6*v - 355/6*a**5*e**3 - 73/120*a**5*e*l**2 + 263/15*a**5*e*l*u - 73/120*a**5*e*l1 - 1499/30*a**5*e*u**2 + 263/30*a**5*e*u1 - 73/480*a**5*e*x**2 - 73/480*a**5*e*y**2 + 22*a**5*e*I + 2*a**5*e*V + 113/15*a**5*e1*l - 1489/30*a**5*e1*u + 113/30*a**5*e2 + 209/3*a**5*g - 53/240*a**5*l**2*x + 223/30*a**5*l*u*x - 53/240*a**5*l*x1 - 53/240*a**5*l1*x - 1487/60*a**5*u**2*x + 223/60*a**5*u*x1 + 223/60*a**5*u1*x - 53/960*a**5*x**3 - 53/960*a**5*x*y**2 - 53/960*a**5*x2 + 6*a**4*a1*e*l - 215/6*a**4*a1*e*u - 79/3*a**4*a1*e1 + 23/6*a**4*a1*l*x - 79/3*a**4*a1*u*x + 23/12*a**4*a1*x1 + 3*a**4*a2*e + 23/12*a**4*a2*x + 355/4*a**4*e**2*v + 173/3*a**4*e*c + 13/48*a**4*e*l**2*y - 49/6*a**4*e*l*u*y + 13/48*a**4*e*l*y1 + 13/48*a**4*e*l1*y + 245/12*a**4*e*u**2*y - 49/12*a**4*e*u*y1 - 49/12*a**4*e*u1*y + 13/192*a**4*e*x**2*y + 13/192*a**4*e*y**3 + 13/192*a**4*e*y2 - 23/6*a**4*e1*l*y + 139/6*a**4*e1*u*y - 23/12*a**4*e1*y1 - 23/12*a**4*e2*y + 197/6*a**4*d1 - 197/6*a**4*d2 + 13/48*a**4*l**2*v + 1/12*a**4*l**2*x*y - 89/12*a**4*l*u*v - 4*a**4*l*u*x*y - 23/6*a**4*l*v1 + 1/12*a**4*l*x*y1 + 1/12*a**4*l*x1*y + 13/48*a**4*l1*v + 1/12*a**4*l1*x*y + 103/6*a**4*u**2*v + 43/4*a**4*u**2*x*y + 145/6*a**4*u*v1 - 2*a**4*u*x*y1 - 2*a**4*u*x1*y - 89/24*a**4*u1*v - 2*a**4*u1*x*y + 13/192*a**4*v*x**2 + 13/192*a**4*v*y**2 - 33*a**4*v*I - 3*a**4*v*V - 23/12*a**4*v2 + 1/48*a**4*x**3*y + 1/48*a**4*x*y**3 + 1/48*a**4*x*y2 + 5/144*a**4*x1*y1 + 1/48*a**4*x2*y - 17/6*a**3*a1**2*e + 1/4*a**3*a1**2*x + 1/2*a**3*a1*e*l*y - 6*a**3*a1*e*u*y + 1/4*a**3*a1*e*y1 - 3/2*a**3*a1*e1*y + 1/2*a**3*a1*l*v - 1/6*a**3*a1*l*x*y - 15/2*a**3*a1*u*v - 8/3*a**3*a1*u*x*y - a**3*a1*v1 - 1/12*a**3*a1*x*y1 - 1/12*a**3*a1*x1*y + 1/4*a**3*a2*e*y + 1/4*a**3*a2*v - 1/12*a**3*a2*x*y + 89/12*a**3*e**5 + 17/36*a**3*e**3*l**2 - 41/6*a**3*e**3*l*u + 17/36*a**3*e**3*l1 + 215/18*a**3*e**3*u**2 - 41/12*a**3*e**3*u1 + 17/144*a**3*e**3*x**2 + 17/144*a**3*e**3*y**2 + 14*a**3*e**3*I + a**3*e**3*V + 11/6*a**3*e**2*e1*l - 25/2*a**3*e**2*e1*u + 11/12*a**3*e**2*e2 - 9/2*a**3*e**2*g + 1/8*a**3*e**2*l**2*x - 1/2*a**3*e**2*l*u*x + 1/8*a**3*e**2*l*x1 + 1/8*a**3*e**2*l1*x - 3/4*a**3*e**2*u**2*x - 1/4*a**3*e**2*u*x1 - 1/4*a**3*e**2*u1*x + 1/32*a**3*e**2*x**3 + 1/32*a**3*e**2*x*y**2 + 1/32*a**3*e**2*x2 + 11/6*a**3*e*e1**2 + 1/2*a**3*e*e1*l*x - 4*a**3*e*e1*u*x + 1/4*a**3*e*e1*x1 + 1/4*a**3*e*e2*x - 1/2*a**3*e*l**2*u**2 - 1/12*a**3*e*l**2*x**2 + 1/12*a**3*e*l**2*y**2 - 5/6*a**3*e*l**2*I - 1/6*a**3*e*l**2*V - 1/3*a**3*e*l*u**3 - a**3*e*l*u*u1 + 1/12*a**3*e*l*u*x**2 - 1/12*a**3*e*l*u*y**2 + 14/3*a**3*e*l*u*I + 2/3*a**3*e*l*u*J + 2*a**3*e*l*u*V - 1/6*a**3*e*l*x*x1 + 1/6*a**3*e*l*y*y1 - 5/3*a**3*e*l*I1 - 1/3*a**3*e*l*V1 - 1/2*a**3*e*l1*u**2 - 1/12*a**3*e*l1*x**2 + 1/12*a**3*e*l1*y**2 - 5/6*a**3*e*l1*I - 1/6*a**3*e*l1*V - 5/16*a**3*e*u**4 - 1/2*a**3*e*u**2*u1 - 103/24*a**3*e*u**2*x**2 + 101/24*a**3*e*u**2*y**2 - 7/3*a**3*e*u**2*I - 2*a**3*e*u**2*J - 4/3*a**3*e*u**2*V - 1/3*a**3*e*u*u2 + 1/12*a**3*e*u*x*x1 - 1/12*a**3*e*u*y*y1 + 14/3*a**3*e*u*I1 + 2/3*a**3*e*u*J1 + 2*a**3*e*u*V1 - 1/4*a**3*e*u1**2 + 1/24*a**3*e*u1*x**2 - 1/24*a**3*e*u1*y**2 + 7/3*a**3*e*u1*I + 1/3*a**3*e*u1*J + a**3*e*u1*V - a**3*e*v**2 - 1/48*a**3*e*x**4 - 5/24*a**3*e*x**2*I - 1/24*a**3*e*x**2*V - 1/24*a**3*e*x*x2 - 5/144*a**3*e*x1**2 + 1/48*a**3*e*y**4 - 5/24*a**3*e*y**2*I - 1/24*a**3*e*y**2*V + 1/24*a**3*e*y*y2 + 5/144*a**3*e*y1**2 - 5/6*a**3*e*I2 - 1/6*a**3*e*V2 - 2*a**3*e*K2 - 1/4*a**3*e1**2*x - 1/8*a**3*e1*l**2*u - 7/4*a**3*e1*l*u**2 - 1/8*a**3*e1*l*u1 - 1/6*a**3*e1*l*x**2 + 1/6*a**3*e1*l*y**2 - 8/3*a**3*e1*l*I - 1/3*a**3*e1*l*V - 1/8*a**3*e1*l1*u - 25/24*a**3*e1*u**3 - 7/4*a**3*e1*u*u1 - 89/96*a**3*e1*u*x**2 + 77/32*a**3*e1*u*y**2 + 74/3*a**3*e1*u*I + 2/3*a**3*e1*u*J + 4*a**3*e1*u*V - 1/24*a**3*e1*u2 - 1/6*a**3*e1*x*x1 + 1/6*a**3*e1*y*y1 - 8/3*a**3*e1*I1 - 1/3*a**3*e1*V1 - 5/24*a**3*e2*l*u - 13/8*a**3*e2*u**2 - 5/48*a**3*e2*u1 - 1/12*a**3*e2*x**2 + 1/12*a**3*e2*y**2 - 4/3*a**3*e2*I - 1/6*a**3*e2*V - 1/12*a**3*e3*u + 12*a**3*c*v + 1/12*a**3*g*l**2 + 1/2*a**3*g*l*u + 1/12*a**3*g*l1 + 29/12*a**3*g*u**2 + 1/4*a**3*g*u1 + 1/48*a**3*g*x**2 + 1/48*a**3*g*y**2 - 22*a**3*g*I - 2*a**3*g*V + 1/6*a**3*g1*l + 2*a**3*g1*u + 1/12*a**3*g2 - 2*a**3*r2 - 1/8*a**3*l**2*u**2*x + 1/12*a**3*l**2*v*y - 1/12*a**3*l**2*x*I - 7/6*a**3*l*u**3*x - 7/48*a**3*l*u**2*x1 - 1/4*a**3*l*u*u1*x - 1/6*a**3*l*u*x**3 + 1/6*a**3*l*u*x*y**2 - 10/3*a**3*l*u*x*I - 1/3*a**3*l*u*x*V + 1/12*a**3*l*v*y1 + 1/6*a**3*l*v1*y - 1/6*a**3*l*x*I1 - 1/12*a**3*l*x1*I - 1/8*a**3*l1*u**2*x + 1/12*a**3*l1*v*y - 1/12*a**3*l1*x*I + 1/16*a**3*u**4*x - 19/24*a**3*u**3*x1 - 7/4*a**3*u**2*u1*x + 175/24*a**3*u**2*v*y - 19/32*a**3*u**2*x**3 + 167/96*a**3*u**2*x*y**2 + 20/3*a**3*u**2*x*I + 1/3*a**3*u**2*x*J + 4/3*a**3*u**2*x*V - 3/64*a**3*u**2*x2 - 7/48*a**3*u*u1*x1 - 1/12*a**3*u*u2*x + 5/2*a**3*u*v1*y - 1/4*a**3*u*x**2*x1 + 1/6*a**3*u*x*y*y1 - 10/3*a**3*u*x*I1 - 1/3*a**3*u*x*V1 + 1/12*a**3*u*x1*y**2 - 5/3*a**3*u*x1*I - 1/6*a**3*u*x1*V - 1/16*a**3*u1**2*x - 1/12*a**3*u1*x**3 + 1/12*a**3*u1*x*y**2 - 5/3*a**3*u1*x*I - 1/6*a**3*u1*x*V + 1/48*a**3*v*x**2*y + 1/48*a**3*v*y**3 + 1/48*a**3*v*y2 + 1/12*a**3*v1*y1 + 1/12*a**3*v2*y - 1/48*a**3*x**3*I - 1/48*a**3*x*y**2*I - 1/12*a**3*x*I2 - 1/12*a**3*x1*I1 - 1/48*a**3*x2*I + 1/4*a**2*a1**2*e*y + 1/4*a**2*a1**2*v - 1/2*a**2*a1**2*x*y + 11/6*a**2*a1*e**3*l - 13/2*a**2*a1*e**3*u + 41/4*a**2*a1*e**2*e1 + 1/4*a**2*a1*e**2*l*x + 9/4*a**2*a1*e**2*u*x + 1/8*a**2*a1*e**2*x1 - 1/2*a**2*a1*e*e1*x - 3/8*a**2*a1*e*l**2*u - 3/4*a**2*a1*e*l*u**2 - 3/8*a**2*a1*e*l*u1 - 1/2*a**2*a1*e*l*x**2 + 1/2*a**2*a1*e*l*y**2 - 6*a**2*a1*e*l*I - a**2*a1*e*l*V - 3/8*a**2*a1*e*l1*u + 15/8*a**2*a1*e*u**3 - 3/4*a**2*a1*e*u*u1 - 73/32*a**2*a1*e*u*x**2 + 23/32*a**2*a1*e*u*y**2 + 38*a**2*a1*e*u*I + 2*a**2*a1*e*u*J + 8*a**2*a1*e*u*V - 1/8*a**2*a1*e*u2 - 1/2*a**2*a1*e*x*x1 + 1/2*a**2*a1*e*y*y1 - 6*a**2*a1*e*I1 - a**2*a1*e*V1 - 3/2*a**2*a1*e1*l*u - 1/4*a**2*a1*e1*u**2 - 3/4*a**2*a1*e1*u1 - a**2*a1*e1*x**2 + a**2*a1*e1*y**2 + 5*a**2*a1*e1*I - 5/4*a**2*a1*e2*u + 1/2*a**2*a1*g*l + a**2*a1*g*u + a**2*a1*g1 - 3/2*a**2*a1*l*u**2*x + 1/2*a**2*a1*l*v*y - a**2*a1*l*x*I - 7/8*a**2*a1*u**2*x1 - 3/2*a**2*a1*u*u1*x + 3/2*a**2*a1*u*v*y - a**2*a1*u*x**3 + a**2*a1*u*x*y**2 + 2*a**2*a1*u*x*I + 1/4*a**2*a1*v*y1 + a**2*a1*v1*y - a**2*a1*x*I1 - 1/2*a**2*a1*x1*I + 11/12*a**2*a2*e**3 + 1/8*a**2*a2*e**2*x - 5/8*a**2*a2*e*l*u + 7/8*a**2*a2*e*u**2 - 5/16*a**2*a2*e*u1 - 1/4*a**2*a2*e*x**2 + 1/4*a**2*a2*e*y**2 - 3*a**2*a2*e*I - 1/2*a**2*a2*e*V - 3/4*a**2*a2*e1*u + 1/4*a**2*a2*g - 3/4*a**2*a2*u**2*x + 1/4*a**2*a2*v*y - 1/2*a**2*a2*x*I - 1/4*a**2*a3*e*u - 81/8*a**2*e**4*v - 29/2*a**2*e**3*c - 1/8*a**2*e**3*l**2*y + 1/2*a**2*e**3*l*u*y - 1/8*a**2*e**3*l*y1 - 1/8*a**2*e**3*l1*y - 13/4*a**2*e**3*u**2*y + 1/4*a**2*e**3*u*y1 + 1/4*a**2*e**3*u1*y - 1/32*a**2*e**3*x**2*y - 1/32*a**2*e**3*y**3 - 1/32*a**2*e**3*y2 - 1/4*a**2*e**2*e1*l*y - 11/4*a**2*e**2*e1*u*y - 1/8*a**2*e**2*e1*y1 - 1/8*a**2*e**2*e2*y - 13/4*a**2*e**2*d1 + 13/4*a**2*e**2*d2 + 9/8*a**2*e**2*l**2*v + 1/8*a**2*e**2*l**2*x*y - 19/4*a**2*e**2*l*u*v + 3/4*a**2*e**2*l*u*x*y + 11/4*a**2*e**2*l*v1 + 1/8*a**2*e**2*l*x*y1 + 1/8*a**2*e**2*l*x1*y + 9/8*a**2*e**2*l1*v + 1/8*a**2*e**2*l1*x*y + 91/4*a**2*e**2*u**2*v + 13/8*a**2*e**2*u**2*x*y - 27/4*a**2*e**2*u*v1 + 3/8*a**2*e**2*u*x*y1 + 3/8*a**2*e**2*u*x1*y - 19/8*a**2*e**2*u1*v + 3/8*a**2*e**2*u1*x*y + 9/32*a**2*e**2*v*x**2 + 9/32*a**2*e**2*v*y**2 - 21*a**2*e**2*v*I - 3/2*a**2*e**2*v*V + 11/8*a**2*e**2*v2 + 1/32*a**2*e**2*x**3*y + 1/32*a**2*e**2*x*y**3 + 1/32*a**2*e**2*x*y2 + 5/96*a**2*e**2*x1*y1 + 1/32*a**2*e**2*x2*y - 1/4*a**2*e*e1**2*y + 9/2*a**2*e*e1*l*v + 1/2*a**2*e*e1*l*x*y - 13/2*a**2*e*e1*u*v + 3*a**2*e*e1*u*x*y + 6*a**2*e*e1*v1 + 1/4*a**2*e*e1*x*y1 + 1/4*a**2*e*e1*x1*y + 9/4*a**2*e*e2*v + 1/4*a**2*e*e2*x*y + 1/4*a**2*e*c*l**2 - 5/2*a**2*e*c*l*u + 1/4*a**2*e*c*l1 - 21/4*a**2*e*c*u**2 - 5/4*a**2*e*c*u1 + 1/16*a**2*e*c*x**2 + 1/16*a**2*e*c*y**2 - 22*a**2*e*c*I - 2*a**2*e*c*V + 1/2*a**2*e*c1*l - 4*a**2*e*c1*u + 1/4*a**2*e*c2 - 3*a**2*e*g*v + 2*a**2*e*r1 + 1/4*a**2*e*l**2*v*x + 1/4*a**2*e*l**2*y*I + 1/4*a**2*e*l*u**3*y + 1/8*a**2*e*l*u**2*y1 + 3*a**2*e*l*u*v*x + 1/2*a**2*e*l*u*x**2*y - 1/2*a**2*e*l*u*y**3 + 2*a**2*e*l*u*y*I + 1/4*a**2*e*l*v*x1 + 1/2*a**2*e*l*v1*x + 1/2*a**2*e*l*y*I1 + 1/4*a**2*e*l*y1*I + 1/4*a**2*e*l1*v*x + 1/4*a**2*e*l1*y*I - 13/16*a**2*e*u**4*y + 5/48*a**2*e*u**3*y1 + 3/8*a**2*e*u**2*u1*y + 75/8*a**2*e*u**2*v*x + 9/4*a**2*e*u**2*x**2*y - 3/4*a**2*e*u**2*y**3 - 4*a**2*e*u**2*y*I - a**2*e*u**2*y*V + 1/16*a**2*e*u**2*y2 + 1/8*a**2*e*u*u1*y1 + 3/2*a**2*e*u*v*x1 + 11/2*a**2*e*u*v1*x + 1/4*a**2*e*u*x**2*y1 + 1/2*a**2*e*u*x*x1*y - 3/4*a**2*e*u*y**2*y1 + 2*a**2*e*u*y*I1 + a**2*e*u*y1*I + 3/2*a**2*e*u1*v*x + 1/4*a**2*e*u1*x**2*y - 1/4*a**2*e*u1*y**3 + a**2*e*u1*y*I + 1/16*a**2*e*v*x**3 + 1/16*a**2*e*v*x*y**2 + 1/16*a**2*e*v*x2 + 1/4*a**2*e*v1*x1 + 1/4*a**2*e*v2*x + 1/16*a**2*e*x**2*y*I + 1/16*a**2*e*y**3*I + 1/4*a**2*e*y*I2 + 1/4*a**2*e*y1*I1 + 1/16*a**2*e*y2*I + 11/4*a**2*e1**2*v + 1/2*a**2*e1**2*x*y + 1/2*a**2*e1*c*l - 8*a**2*e1*c*u + 9/8*a**2*e1*l*u**2*y + 1/2*a**2*e1*l*v*x + a**2*e1*l*y*I + 1/8*a**2*e1*u**3*y + 7/8*a**2*e1*u**2*y1 + 9/8*a**2*e1*u*u1*y + 9/2*a**2*e1*u*v*x + a**2*e1*u*x**2*y - a**2*e1*u*y**3 - 8*a**2*e1*u*y*I - a**2*e1*u*y*V + 1/4*a**2*e1*v*x1 + a**2*e1*v1*x + a**2*e1*y*I1 + 1/2*a**2*e1*y1*I + 1/4*a**2*e2*c + 19/16*a**2*e2*u**2*y + 1/4*a**2*e2*v*x + 1/2*a**2*e2*y*I + 4*a**2*c*g + 1/2*a**2*c*l*u*x - 7/2*a**2*c*u**2*x + 1/4*a**2*c*u*x1 + 1/4*a**2*c*u1*x - 1/2*a**2*g*l*u*y - 1/4*a**2*g*u**2*y - 1/4*a**2*g*u*y1 - 1/4*a**2*g*u1*y - a**2*g1*u*y + 1/4*a**2*d1*l*u - 3/2*a**2*d1*u**2 + 1/8*a**2*d1*u1 - 11*a**2*d1*I - a**2*d1*V - 3/4*a**2*d2*l*u - 3/8*a**2*d2*u1 + 11*a**2*d2*I + a**2*d2*V - a**2*d21*u + 1/2*a**2*t1 + 1/2*a**2*t2 + 1/4*a**2*l**2*v*I + a**2*l*u**3*v + 3/4*a**2*l*u**3*x*y + 3/4*a**2*l*u**2*v1 + 1/2*a**2*l*u*v*x**2 - 1/2*a**2*l*u*v*y**2 + 2*a**2*l*u*v*I + a**2*l*u*x*y*I + 1/2*a**2*l*v*I1 + a**2*l*v1*I + 1/4*a**2*l1*v*I + 11/32*a**2*u**4*v - 5/16*a**2*u**4*x*y + 1/2*a**2*u**3*v1 + 23/48*a**2*u**3*x*y1 + 25/48*a**2*u**3*x1*y + 3/2*a**2*u**2*u1*v + 9/8*a**2*u**2*u1*x*y + 9/8*a**2*u**2*v*x**2 - 9/8*a**2*u**2*v*y**2 - 13/4*a**2*u**2*v*I - a**2*u**2*v*V + 5/8*a**2*u**2*v2 + 1/2*a**2*u**2*x**3*y - 1/2*a**2*u**2*x*y**3 - 5/2*a**2*u**2*x*y*I - 1/2*a**2*u**2*x*y*V + 3/4*a**2*u*u1*v1 + 1/2*a**2*u*v*x*x1 - 1/2*a**2*u*v*y*y1 + 2*a**2*u*v*I1 + a**2*u*v1*x**2 - a**2*u*v1*y**2 - 8*a**2*u*v1*I - a**2*u*v1*V + a**2*u*x*y*I1 + 1/2*a**2*u*x*y1*I + 1/2*a**2*u*x1*y*I + 1/4*a**2*u1*v*x**2 - 1/4*a**2*u1*v*y**2 + a**2*u1*v*I + 1/2*a**2*u1*x*y*I + 3/2*a**2*v**3 + 1/16*a**2*v*x**2*I + 1/16*a**2*v*y**2*I + 1/4*a**2*v*I2 + 3*a**2*v*K2 + a**2*v1*I1 + 1/2*a**2*v2*I + 17/6*a*a1**2*e**3 + 3/4*a*a1**2*e**2*x - a*a1**2*e*l*u + 5/2*a*a1**2*e*u**2 - 1/2*a*a1**2*e*u1 - 1/2*a*a1**2*e*x**2 + 1/2*a*a1**2*e*y**2 - 5*a*a1**2*e*I - a*a1**2*e*V - 3/4*a*a1**2*e1*u + 1/2*a*a1**2*g - 3/4*a*a1**2*u**2*x + 1/2*a*a1**2*v*y - 1/2*a*a1**2*x*I - a*a1*a2*e*u - 1/2*a*a1*e**3*l*y - a*a1*e**3*u*y - 1/4*a*a1*e**3*y1 - 3/2*a*a1*e**2*e1*y + 9/2*a*a1*e**2*l*v + 1/2*a*a1*e**2*l*x*y - 29/2*a*a1*e**2*u*v + 1/2*a*a1*e**2*u*x*y + 9/2*a*a1*e**2*v1 + 1/4*a*a1*e**2*x*y1 + 1/4*a*a1*e**2*x1*y + 9*a*a1*e*e1*v + a*a1*e*e1*x*y + a*a1*e*c*l - 11*a*a1*e*c*u + a*a1*e*c1 - 3/8*a*a1*e*l*u**2*y + a*a1*e*l*v*x + a*a1*e*l*y*I - 17/8*a*a1*e*u**3*y - 1/16*a*a1*e*u**2*y1 - 3/8*a*a1*e*u*u1*y + 6*a*a1*e*u*v*x + a*a1*e*u*x**2*y - a*a1*e*u*y**3 + 2*a*a1*e*u*y*I + 1/2*a*a1*e*v*x1 + a*a1*e*v1*x + a*a1*e*y*I1 + 1/2*a*a1*e*y1*I - a*a1*e1*c + 1/8*a*a1*e1*u**2*y + a*a1*e1*v*x + a*a1*e1*y*I - a*a1*c*u*x - a*a1*g*u*y - 1/2*a*a1*d1*u - 1/2*a*a1*d2*u + a*a1*l*v*I + 1/2*a*a1*u**3*v + 1/4*a*a1*u**2*v1 + a*a1*u*v*x**2 - a*a1*u*v*y**2 + 2*a*a1*u*v*I + a*a1*u*x*y*I + a*a1*v*I1 + a*a1*v1*I - 1/4*a*a2*e**3*y + 9/4*a*a2*e**2*v + 1/4*a*a2*e**2*x*y + 1/2*a*a2*e*c - 5/16*a*a2*e*u**2*y + 1/2*a*a2*e*v*x + 1/2*a*a2*e*y*I + 1/2*a*a2*v*I + 11/12*a*e**7 - 23/120*a*e**5*l**2 + 11/5*a*e**5*l*u - 23/120*a*e**5*l1 - 73/60*a*e**5*u**2 + 11/10*a*e**5*u1 - 23/480*a*e**5*x**2 - 23/480*a*e**5*y**2 - 8*a*e**5*I - a*e**5*V - 23/12*a*e**4*e1*l + 155/12*a*e**4*e1*u - 23/24*a*e**4*e2 - 35/12*a*e**4*g - 1/16*a*e**4*l**2*x + 1/4*a*e**4*l*u*x - 1/16*a*e**4*l*x1 - 1/16*a*e**4*l1*x + 23/24*a*e**4*u**2*x + 1/8*a*e**4*u*x1 + 1/8*a*e**4*u1*x - 1/64*a*e**4*x**3 - 1/64*a*e**4*x*y**2 - 1/64*a*e**4*x2 - 23/6*a*e**3*e1**2 - 1/2*a*e**3*e1*l*x + a*e**3*e1*u*x - 1/4*a*e**3*e1*x1 - 1/4*a*e**3*e2*x - 1/2*a*e**3*l**2*u**2 + 1/12*a*e**3*l**2*x**2 - 1/12*a*e**3*l**2*y**2 + 5/6*a*e**3*l**2*I + 1/6*a*e**3*l**2*V + 2/3*a*e**3*l*u**3 - a*e**3*l*u*u1 - 1/12*a*e**3*l*u*x**2 + 1/12*a*e**3*l*u*y**2 - 20/3*a*e**3*l*u*I - 2/3*a*e**3*l*u*J - 2*a*e**3*l*u*V + 1/6*a*e**3*l*x*x1 - 1/6*a*e**3*l*y*y1 + 5/3*a*e**3*l*I1 + 1/3*a*e**3*l*V1 - 1/2*a*e**3*l1*u**2 + 1/12*a*e**3*l1*x**2 - 1/12*a*e**3*l1*y**2 + 5/6*a*e**3*l1*I + 1/6*a*e**3*l1*V - 13/16*a*e**3*u**4 + a*e**3*u**2*u1 + 29/24*a*e**3*u**2*x**2 - 31/24*a*e**3*u**2*y**2 + 31/3*a*e**3*u**2*I + 2*a*e**3*u**2*J + 7/3*a*e**3*u**2*V - 1/3*a*e**3*u*u2 - 1/12*a*e**3*u*x*x1 + 1/12*a*e**3*u*y*y1 - 20/3*a*e**3*u*I1 - 2/3*a*e**3*u*J1 - 2*a*e**3*u*V1 - 1/4*a*e**3*u1**2 - 1/24*a*e**3*u1*x**2 + 1/24*a*e**3*u1*y**2 - 10/3*a*e**3*u1*I - 1/3*a*e**3*u1*J - a*e**3*u1*V - a*e**3*v**2 + 1/48*a*e**3*x**4 + 5/24*a*e**3*x**2*I + 1/24*a*e**3*x**2*V + 1/24*a*e**3*x*x2 + 5/144*a*e**3*x1**2 - 1/48*a*e**3*y**4 + 5/24*a*e**3*y**2*I + 1/24*a*e**3*y**2*V - 1/24*a*e**3*y*y2 - 5/144*a*e**3*y1**2 + 5/6*a*e**3*I2 + 1/6*a*e**3*V2 - 2*a*e**3*K2 - 3/4*a*e**2*e1**2*x - 3/8*a*e**2*e1*l**2*u - 3/8*a*e**2*e1*l*u1 + 1/2*a*e**2*e1*l*x**2 - 1/2*a*e**2*e1*l*y**2 + 5*a*e**2*e1*l*I + a*e**2*e1*l*V - 3/8*a*e**2*e1*l1*u + 7/8*a*e**2*e1*u**3 - 9/32*a*e**2*e1*u*x**2 + 7/32*a*e**2*e1*u*y**2 - 28*a*e**2*e1*u*I - 2*a*e**2*e1*u*J - 7*a*e**2*e1*u*V - 1/8*a*e**2*e1*u2 + 1/2*a*e**2*e1*x*x1 - 1/2*a*e**2*e1*y*y1 + 5*a*e**2*e1*I1 + a*e**2*e1*V1 - 5/8*a*e**2*e2*l*u + a*e**2*e2*u**2 - 5/16*a*e**2*e2*u1 + 1/4*a*e**2*e2*x**2 - 1/4*a*e**2*e2*y**2 + 5/2*a*e**2*e2*I + 1/2*a*e**2*e2*V - 1/4*a*e**2*e3*u + 6*a*e**2*c*v + 1/4*a*e**2*g*l**2 - 3*a*e**2*g*l*u + 1/4*a*e**2*g*l1 + 3/4*a*e**2*g*u**2 - 3/2*a*e**2*g*u1 + 1/16*a*e**2*g*x**2 + 1/16*a*e**2*g*y**2 + 8*a*e**2*g*I + a*e**2*g*V + 1/2*a*e**2*g1*l - 3*a*e**2*g1*u + 1/4*a*e**2*g2 - 1/4*a*e**2*l**2*v*y + 1/4*a*e**2*l**2*x*I + 1/4*a*e**2*l*u**3*x - 1/8*a*e**2*l*u**2*x1 - 3*a*e**2*l*u*v*y + 1/2*a*e**2*l*u*x**3 - 1/2*a*e**2*l*u*x*y**2 + a*e**2*l*u*x*I - 1/4*a*e**2*l*v*y1 - 1/2*a*e**2*l*v1*y + 1/2*a*e**2*l*x*I1 + 1/4*a*e**2*l*x1*I - 1/4*a*e**2*l1*v*y + 1/4*a*e**2*l1*x*I - 7/16*a*e**2*u**4*x + 3/16*a*e**2*u**3*x1 + 3/8*a*e**2*u**2*u1*x - 31/8*a*e**2*u**2*v*y + 1/4*a*e**2*u**2*x**3 - 3/4*a*e**2*u**2*x*y**2 - 1/2*a*e**2*u**2*x*V - 1/16*a*e**2*u**2*x2 - 1/8*a*e**2*u*u1*x1 - 3/2*a*e**2*u*v*y1 - 3*a*e**2*u*v1*y + 3/4*a*e**2*u*x**2*x1 - 1/2*a*e**2*u*x*y*y1 + a*e**2*u*x*I1 - 1/4*a*e**2*u*x1*y**2 + 1/2*a*e**2*u*x1*I - 3/2*a*e**2*u1*v*y + 1/4*a*e**2*u1*x**3 - 1/4*a*e**2*u1*x*y**2 + 1/2*a*e**2*u1*x*I - 1/16*a*e**2*v*x**2*y - 1/16*a*e**2*v*y**3 - 1/16*a*e**2*v*y2 - 1/4*a*e**2*v1*y1 - 1/4*a*e**2*v2*y + 1/16*a*e**2*x**3*I + 1/16*a*e**2*x*y**2*I + 1/4*a*e**2*x*I2 + 1/4*a*e**2*x1*I1 + 1/16*a*e**2*x2*I - a*e*e1**2*l*u + 5/2*a*e*e1**2*u**2 - 1/2*a*e*e1**2*u1 + 1/2*a*e*e1**2*x**2 - 1/2*a*e*e1**2*y**2 + 5*a*e*e1**2*I + a*e*e1**2*V - a*e*e1*e2*u + a*e*e1*g*l - 9*a*e*e1*g*u + a*e*e1*g1 + 3/8*a*e*e1*l*u**2*x - a*e*e1*l*v*y + a*e*e1*l*x*I + 9/8*a*e*e1*u**3*x + 1/16*a*e*e1*u**2*x1 + 3/8*a*e*e1*u*u1*x - 6*a*e*e1*u*v*y + a*e*e1*u*x**3 - a*e*e1*u*x*y**2 + 2*a*e*e1*u*x*I - 1/2*a*e*e1*v*y1 - a*e*e1*v1*y + a*e*e1*x*I1 + 1/2*a*e*e1*x1*I + 1/2*a*e*e2*g + 5/16*a*e*e2*u**2*x - 1/2*a*e*e2*v*y + 1/2*a*e*e2*x*I + 4*a*e*c**2 + 13/4*a*e*c*u**2*y + 2*a*e*g**2 - 5/4*a*e*g*u**2*x + 5/64*a*e*l**2*u**4 + 1/2*a*e*l**2*K2 + 3/16*a*e*l*u**5 + 5/16*a*e*l*u**3*u1 + 5/8*a*e*l*u**3*x**2 + 5/8*a*e*l*u**3*y**2 - 5*a*e*l*u*v**2 - a*e*l*u*v*x*y + a*e*l*u*x**2*I - a*e*l*u*y**2*I - a*e*l*u*K1 - 3*a*e*l*u*K2 + a*e*l*K21 + 5/64*a*e*l1*u**4 + 1/2*a*e*l1*K2 + 7/48*a*e*u**6 + 15/32*a*e*u**4*u1 + 179/768*a*e*u**4*x**2 + 563/768*a*e*u**4*y**2 + 5/48*a*e*u**3*u2 + 9/16*a*e*u**3*x*x1 + 9/16*a*e*u**3*y*y1 + 15/64*a*e*u**2*u1**2 + 15/16*a*e*u**2*u1*x**2 + 15/16*a*e*u**2*u1*y**2 - 5*a*e*u**2*v**2 - 3*a*e*u**2*v*x*y + 1/2*a*e*u**2*x**4 - 1/2*a*e*u**2*x**2*y**2 - 3/4*a*e*u**2*x**2*I - 1/2*a*e*u**2*x**2*V + 1/2*a*e*u**2*y**4 + 3/4*a*e*u**2*y**2*I + 1/2*a*e*u**2*y**2*V + 2*a*e*u**2*K1 + 7/2*a*e*u**2*K2 + 1/2*a*e*u**2*K0 - 10*a*e*u*v*v1 - 1/2*a*e*u*v*x*y1 - 1/2*a*e*u*v*x1*y - a*e*u*v1*x*y + a*e*u*x**2*I1 + a*e*u*x*x1*I - a*e*u*y**2*I1 - a*e*u*y*y1*I - a*e*u*K11 - 3*a*e*u*K21 - 5/2*a*e*u1*v**2 - 1/2*a*e*u1*v*x*y + 1/2*a*e*u1*x**2*I - 1/2*a*e*u1*y**2*I - 1/2*a*e*u1*K1 - 3/2*a*e*u1*K2 + 1/8*a*e*x**2*K2 + 1/8*a*e*y**2*K2 + 1/2*a*e*K22 - 1/4*a*e1**3*u + 1/2*a*e1**2*g + 3/8*a*e1**2*u**2*x - 1/2*a*e1**2*v*y + 1/2*a*e1**2*x*I + 2*a*e1*c*u*y + 5/32*a*e1*l*u**4 + 3/4*a*e1*l*u**2*I + a*e1*l*K2 + 3/16*a*e1*u**5 + 5/16*a*e1*u**3*u1 + 15/16*a*e1*u**3*x**2 + 3/16*a*e1*u**3*y**2 + 1/4*a*e1*u**3*I - 1/4*a*e1*u**3*V + 3/4*a*e1*u**2*I1 + 3/4*a*e1*u*u1*I - 6*a*e1*u*v**2 - a*e1*u*v*x*y + a*e1*u*x**2*I - a*e1*u*y**2*I - a*e1*u*K1 - 5*a*e1*u*K2 + a*e1*K21 + 9/64*a*e2*u**4 + 5/8*a*e2*u**2*I + 1/2*a*e2*K2 + 2*a*c*d1 - 2*a*c*d2 + 2*a*c*u**2*v + a*c*u**2*x*y + 2*a*c*u*v1 - a*g*l*u*I - 3/16*a*g*u**4 - 1/2*a*g*u**2*x**2 + 1/2*a*g*u**2*y**2 + a*g*u**2*I + 1/2*a*g*u**2*V - a*g*u*I1 - 1/2*a*g*u1*I + a*g*v**2 + 2*a*g*K2 - 1/4*a*g1*u**3 - a*g1*u*I + 5/8*a*d1*u**2*y - 1/8*a*d2*u**2*y + 1/2*a*r2*u**2 + 3/32*a*l*u**5*x + 1/4*a*l*u**3*v*y + 1/2*a*l*u**3*x*I - a*l*u*v*y*I + a*l*u*x*K2 + 1/32*a*u**6*x + 11/192*a*u**5*x1 + 15/64*a*u**4*u1*x + 5/16*a*u**4*v*y + 11/32*a*u**4*x**3 + 3/32*a*u**4*x*y**2 + 1/8*a*u**4*x*I - 1/8*a*u**4*x*V + 5/48*a*u**3*v*y1 + 1/4*a*u**3*v1*y + 1/2*a*u**3*x*I1 + 7/24*a*u**3*x1*I + 3/8*a*u**2*u1*v*y + 3/4*a*u**2*u1*x*I - a*u**2*v**2*x - 1/2*a*u**2*v*x**2*y + 1/2*a*u**2*v*y**3 + 1/2*a*u**2*v*y*I + 1/2*a*u**2*v*y*V + 1/2*a*u**2*x**3*I - 1/2*a*u**2*x*y**2*I - 1/2*a*u**2*x*K1 - 1/2*a*u**2*x*K2 - a*u*v*y*I1 - 1/2*a*u*v*y1*I - a*u*v1*y*I + a*u*x*K21 + 1/2*a*u*x1*K2 - 1/2*a*u1*v*y*I + 1/2*a*u1*x*K2 - 1/4*a1**3*e*u - 1/4*a1**2*e**3*y + 9/4*a1**2*e**2*v + 1/4*a1**2*e**2*x*y + 1/2*a1**2*e*c - 3/8*a1**2*e*u**2*y + 1/2*a1**2*e*v*x + 1/2*a1**2*e*y*I + 1/2*a1**2*v*I - 23/60*a1*e**5*l + 187/60*a1*e**5*u - 35/24*a1*e**4*e1 - 1/8*a1*e**4*l*x + 17/24*a1*e**4*u*x - 1/16*a1*e**4*x1 - 1/2*a1*e**3*e1*x - 1/8*a1*e**3*l**2*u - a1*e**3*l*u**2 - 1/8*a1*e**3*l*u1 + 1/6*a1*e**3*l*x**2 - 1/6*a1*e**3*l*y**2 + 5/3*a1*e**3*l*I + 1/3*a1*e**3*l*V - 1/8*a1*e**3*l1*u - 1/24*a1*e**3*u**3 - a1*e**3*u*u1 - 3/32*a1*e**3*u*x**2 + 7/96*a1*e**3*u*y**2 - 44/3*a1*e**3*u*I - 2/3*a1*e**3*u*J - 3*a1*e**3*u*V - 1/24*a1*e**3*u2 + 1/6*a1*e**3*x*x1 - 1/6*a1*e**3*y*y1 + 5/3*a1*e**3*I1 + 1/3*a1*e**3*V1 - 5/4*a1*e**2*e1*l*u + 1/2*a1*e**2*e1*u**2 - 5/8*a1*e**2*e1*u1 + 1/2*a1*e**2*e1*x**2 - 1/2*a1*e**2*e1*y**2 + a1*e**2*e1*I + 1/2*a1*e**2*e1*V - 3/4*a1*e**2*e2*u + 1/2*a1*e**2*g*l - 5*a1*e**2*g*u + 1/2*a1*e**2*g1 - 3/4*a1*e**2*l*u**2*x - 1/2*a1*e**2*l*v*y + 1/2*a1*e**2*l*x*I - 5/8*a1*e**2*u**3*x - 9/16*a1*e**2*u**2*x1 - 3/4*a1*e**2*u*u1*x - 3*a1*e**2*u*v*y + 1/2*a1*e**2*u*x**3 - 1/2*a1*e**2*u*x*y**2 - 3*a1*e**2*u*x*I - 1/2*a1*e**2*u*x*V - 1/4*a1*e**2*v*y1 - 1/2*a1*e**2*v1*y + 1/2*a1*e**2*x*I1 + 1/4*a1*e**2*x1*I - 3/4*a1*e*e1**2*u - 5/8*a1*e*e1*u**2*x - a1*e*e1*v*y + a1*e*e1*x*I - a1*e*g*u*x + 5/32*a1*e*l*u**4 - 3/4*a1*e*l*u**2*I + a1*e*l*K2 + 3/16*a1*e*u**5 + 5/16*a1*e*u**3*u1 - 5/16*a1*e*u**3*x**2 + 15/16*a1*e*u**3*y**2 - 1/4*a1*e*u**3*I + 1/4*a1*e*u**3*V - 3/4*a1*e*u**2*I1 - 3/4*a1*e*u*u1*I - 6*a1*e*u*v**2 - a1*e*u*v*x*y + a1*e*u*x**2*I - a1*e*u*y**2*I - a1*e*u*K1 - 5*a1*e*u*K2 + a1*e*K21 - 1/2*a1*e1*v**2 + 1/4*a1*g*u**3 - a1*g*u*I + 1/2*a1*u**3*v*y - 1/2*a1*u*v**2*x - a1*u*v*y*I - 23/120*a2*e**5 - 1/16*a2*e**4*x - 5/24*a2*e**3*l*u - 1/2*a2*e**3*u**2 - 5/48*a2*e**3*u1 + 1/12*a2*e**3*x**2 - 1/12*a2*e**3*y**2 + 5/6*a2*e**3*I + 1/6*a2*e**3*V - 3/4*a2*e**2*e1*u + 1/4*a2*e**2*g - 5/8*a2*e**2*u**2*x - 1/4*a2*e**2*v*y + 1/4*a2*e**2*x*I + 9/64*a2*e*u**4 - 5/8*a2*e*u**2*I + 1/2*a2*e*K2 - 1/12*a3*e**3*u - 11/8*e**6*v - 11/12*e**5*c + 1/80*e**5*l**2*y + 29/60*e**5*l*u*y + 1/80*e**5*l*y1 + 1/80*e**5*l1*y - 71/120*e**5*u**2*y + 29/120*e**5*u*y1 + 29/120*e**5*u1*y + 1/320*e**5*x**2*y + 1/320*e**5*y**3 + 1/320*e**5*y2 + 1/8*e**4*e1*l*y + 47/24*e**4*e1*u*y + 1/16*e**4*e1*y1 + 1/16*e**4*e2*y - 11/24*e**4*d1 + 11/24*e**4*d2 + 1/16*e**4*l**2*v - 1/48*e**4*l**2*x*y - 1/4*e**4*l*u*v - 1/24*e**4*l*u*x*y + 1/8*e**4*l*v1 - 1/48*e**4*l*x*y1 - 1/48*e**4*l*x1*y + 1/16*e**4*l1*v - 1/48*e**4*l1*x*y - 53/24*e**4*u**2*v - 7/16*e**4*u**2*x*y - 17/24*e**4*u*v1 - 1/48*e**4*u*x*y1 - 1/48*e**4*u*x1*y - 1/8*e**4*u1*v - 1/48*e**4*u1*x*y + 1/64*e**4*v*x**2 + 1/64*e**4*v*y**2 + 12*e**4*v*I + 3/2*e**4*v*V + 1/16*e**4*v2 - 1/192*e**4*x**3*y - 1/192*e**4*x*y**3 - 1/192*e**4*x*y2 - 5/576*e**4*x1*y1 - 1/192*e**4*x2*y + 1/4*e**3*e1**2*y + 1/2*e**3*e1*l*v - 1/6*e**3*e1*l*x*y - 5/2*e**3*e1*u*v - 1/6*e**3*e1*u*x*y + 1/2*e**3*e1*v1 - 1/12*e**3*e1*x*y1 - 1/12*e**3*e1*x1*y + 1/4*e**3*e2*v - 1/12*e**3*e2*x*y + 1/12*e**3*c*l**2 + 1/12*e**3*c*l1 + 5/12*e**3*c*u**2 + 1/48*e**3*c*x**2 + 1/48*e**3*c*y**2 + 8*e**3*c*I + e**3*c*V + 1/6*e**3*c1*l + 1/12*e**3*c2 + 3*e**3*g*v + 1/8*e**3*l**2*u**2*y - 1/12*e**3*l**2*v*x - 1/12*e**3*l**2*y*I + 2/3*e**3*l*u**3*y + 7/48*e**3*l*u**2*y1 + 1/4*e**3*l*u*u1*y - 1/6*e**3*l*u*x**2*y + 1/6*e**3*l*u*y**3 - 7/3*e**3*l*u*y*I - 1/3*e**3*l*u*y*V - 1/12*e**3*l*v*x1 - 1/6*e**3*l*v1*x - 1/6*e**3*l*y*I1 - 1/12*e**3*l*y1*I + 1/8*e**3*l1*u**2*y - 1/12*e**3*l1*v*x - 1/12*e**3*l1*y*I + 3/16*e**3*u**4*y + 1/3*e**3*u**3*y1 + e**3*u**2*u1*y - 43/24*e**3*u**2*v*x - 23/96*e**3*u**2*x**2*y + 3/32*e**3*u**2*y**3 + 8/3*e**3*u**2*y*I + 1/3*e**3*u**2*y*J + 5/6*e**3*u**2*y*V + 3/64*e**3*u**2*y2 + 7/48*e**3*u*u1*y1 + 1/12*e**3*u*u2*y - 1/12*e**3*u*x**2*y1 - 1/6*e**3*u*x*x1*y + 1/4*e**3*u*y**2*y1 - 7/3*e**3*u*y*I1 - 1/3*e**3*u*y*V1 - 7/6*e**3*u*y1*I - 1/6*e**3*u*y1*V + 1/16*e**3*u1**2*y - 1/12*e**3*u1*x**2*y + 1/12*e**3*u1*y**3 - 7/6*e**3*u1*y*I - 1/6*e**3*u1*y*V - 1/48*e**3*v*x**3 - 1/48*e**3*v*x*y**2 - 1/48*e**3*v*x2 - 1/12*e**3*v1*x1 - 1/12*e**3*v2*x - 1/48*e**3*x**2*y*I - 1/48*e**3*y**3*I - 1/12*e**3*y*I2 - 1/12*e**3*y1*I1 - 1/48*e**3*y2*I + 3/4*e**2*e1**2*v - 1/4*e**2*e1**2*x*y + 1/2*e**2*e1*c*l - e**2*e1*c*u + 1/2*e**2*e1*c1 + 9/8*e**2*e1*l*u**2*y - 1/2*e**2*e1*l*v*x - 1/2*e**2*e1*l*y*I + 1/2*e**2*e1*u**3*y + 9/16*e**2*e1*u**2*y1 + 9/8*e**2*e1*u*u1*y - 1/2*e**2*e1*u*x**2*y + 1/2*e**2*e1*u*y**3 - 3*e**2*e1*u*y*I - 1/2*e**2*e1*u*y*V - 1/4*e**2*e1*v*x1 - 1/2*e**2*e1*v1*x - 1/2*e**2*e1*y*I1 - 1/4*e**2*e1*y1*I + 1/4*e**2*e2*c + 11/16*e**2*e2*u**2*y - 1/4*e**2*e2*v*x - 1/4*e**2*e2*y*I + 2*e**2*c*g + 1/2*e**2*c*l*u*x + 1/4*e**2*c*u**2*x + 1/4*e**2*c*u*x1 + 1/4*e**2*c*u1*x + 1/2*e**2*c1*u*x - 1/2*e**2*g*l*u*y + 3/2*e**2*g*u**2*y - 1/4*e**2*g*u*y1 - 1/4*e**2*g*u1*y - 1/2*e**2*g1*u*y + 1/2*e**2*d1*l*u + 1/4*e**2*d1*u1 + 4*e**2*d1*I + 1/2*e**2*d1*V + 1/2*e**2*d11*u + 1/2*e**2*d2*u**2 - 4*e**2*d2*I - 1/2*e**2*d2*V - 1/4*e**2*l**2*v*I + 1/2*e**2*l*u**3*v + 1/2*e**2*l*u**3*x*y + 3/8*e**2*l*u**2*v1 - 1/2*e**2*l*u*v*x**2 + 1/2*e**2*l*u*v*y**2 - e**2*l*u*v*I - 1/2*e**2*l*u*x*y*I - 1/2*e**2*l*v*I1 - 1/2*e**2*l*v1*I - 1/4*e**2*l1*v*I + 19/32*e**2*u**4*v + 5/16*e**2*u**4*x*y + 1/2*e**2*u**3*v1 + 7/24*e**2*u**3*x*y1 + 1/3*e**2*u**3*x1*y + 3/4*e**2*u**2*u1*v + 3/4*e**2*u**2*u1*x*y - 3/8*e**2*u**2*v*x**2 + 3/8*e**2*u**2*v*y**2 - 3/4*e**2*u**2*v*I + 1/2*e**2*u**2*v*V + 5/16*e**2*u**2*v2 - 1/4*e**2*u**2*x**3*y + 1/4*e**2*u**2*x*y**3 + 1/2*e**2*u**2*x*y*I + 1/4*e**2*u**2*x*y*V + 3/8*e**2*u*u1*v1 - 1/2*e**2*u*v*x*x1 + 1/2*e**2*u*v*y*y1 - e**2*u*v*I1 - 1/2*e**2*u*v1*x**2 + 1/2*e**2*u*v1*y**2 + 3*e**2*u*v1*I + 1/2*e**2*u*v1*V - 1/2*e**2*u*x*y*I1 - 1/4*e**2*u*x*y1*I - 1/4*e**2*u*x1*y*I - 1/4*e**2*u1*v*x**2 + 1/4*e**2*u1*v*y**2 - 1/2*e**2*u1*v*I - 1/4*e**2*u1*x*y*I + 3/2*e**2*v**3 - 1/16*e**2*v*x**2*I - 1/16*e**2*v*y**2*I - 1/4*e**2*v*I2 + 3*e**2*v*K2 - 1/2*e**2*v1*I1 - 1/4*e**2*v2*I + 1/2*e*e1**2*c + 3/4*e*e1**2*u**2*y - 1/2*e*e1**2*v*x - 1/2*e*e1**2*y*I + e*e1*c*u*x + 1/2*e*e1*d1*u + 1/2*e*e1*d2*u - e*e1*l*v*I + 1/2*e*e1*u**3*v + 1/2*e*e1*u**3*x*y + 1/4*e*e1*u**2*v1 - e*e1*u*v*x**2 + e*e1*u*v*y**2 - 2*e*e1*u*v*I - e*e1*u*x*y*I - e*e1*v*I1 - e*e1*v1*I - 1/2*e*e2*v*I + e*c*l*u*I - 3/16*e*c*u**4 + 1/2*e*c*u**2*x**2 - 1/2*e*c*u**2*y**2 - e*c*u**2*I - 1/2*e*c*u**2*V + e*c*u*I1 + 1/2*e*c*u1*I + e*c*v**2 + 2*e*c*K2 - 1/4*e*c1*u**3 + e*c1*u*I + e*g*d1 - e*g*d2 + e*g*u**2*v + 1/2*e*g*u**2*x*y + e*g*u*v1 + 3/8*e*d1*u**2*x + 1/8*e*d2*u**2*x + 1/2*e*r1*u**2 - 3/32*e*l*u**5*y - 1/4*e*l*u**3*v*x + 1/2*e*l*u**3*y*I - e*l*u*v*x*I - e*l*u*y*K2 - 1/32*e*u**6*y - 11/192*e*u**5*y1 - 15/64*e*u**4*u1*y + 3/16*e*u**4*v*x + 5/32*e*u**4*x**2*y - 11/32*e*u**4*y**3 + 1/8*e*u**4*y*I - 1/8*e*u**4*y*V - 5/48*e*u**3*v*x1 + 1/4*e*u**3*v1*x + 1/2*e*u**3*y*I1 + 7/24*e*u**3*y1*I - 3/8*e*u**2*u1*v*x + 3/4*e*u**2*u1*y*I + e*u**2*v**2*y - 1/2*e*u**2*v*x**3 + 1/2*e*u**2*v*x*y**2 + 1/2*e*u**2*v*x*I + 1/2*e*u**2*v*x*V - 1/2*e*u**2*x**2*y*I + 1/2*e*u**2*y**3*I + 1/2*e*u**2*y*K1 + 1/2*e*u**2*y*K2 - e*u*v*x*I1 - 1/2*e*u*v*x1*I - e*u*v1*x*I - e*u*y*K21 - 1/2*e*u*y1*K2 - 1/2*e*u1*v*x*I - 1/2*e*u1*y*K2 - 1/2*e1**2*v*I + 1/4*e1*c*u**3 + e1*c*u*I - 1/2*e1*u**3*v*x + 1/2*e1*u*v**2*y - e1*u*v*x*I - 1/2*c*g*u**2 + 1/8*c*u**4*x - 1/2*c*u**2*v*y + 1/2*c*u**2*x*I - 1/8*g*u**4*y + 1/2*g*u**2*v*x + 1/2*g*u**2*y*I + 1/32*d1*u**4 + 1/4*d1*u**2*I + 1/2*d1*v**2 + d1*K2 - 1/32*d2*u**4 + 1/4*d2*u**2*I - 1/2*d2*v**2 - d2*K2 - 1/32*l*u**5*v - 1/3*l*u*v**3 - l*u*v*K2 - 5/64*u**4*u1*v - 7/32*u**4*v*x**2 - 7/32*u**4*v*y**2 + 2/3*u**2*v**3 + 1/4*u**2*v**2*x*y - 1/2*u**2*v*x**2*I + 1/2*u**2*v*y**2*I + 1/2*u**2*v*K1 + 1/2*u**2*v*K2 - 1/2*u*v**2*v1 - u*v*K21 - 1/6*u1*v**3 - 1/2*u1*v*K2

```

## B3

```text
B3[8] = 0

B3[7] = 1/240*tau**2*a**5*e - 1/72*tau**2*a**3*e**3 + 1/240*tau**2*a*e**5 - 1/240*a**5*e*u**2 + 1/72*a**3*e**3*u**2 - 1/240*a*e**5*u**2

B3[6] = 1/12*tau**2*a**5*e - 1/240*tau**2*a**5*x + 1/48*tau**2*a**4*e*y + 1/48*tau**2*a**4*v - 5/18*tau**2*a**3*e**3 + 1/24*tau**2*a**3*e**2*x + 1/12*tau**2*a**3*e*I - 1/24*tau**2*a**2*e**3*y - 1/8*tau**2*a**2*e**2*v + 1/12*tau**2*a*e**5 - 1/48*tau**2*a*e**4*x - 1/12*tau**2*a*e**3*I + 1/240*tau**2*e**5*y + 1/48*tau**2*e**4*v + 1/120*tau*a**5*u*y + 1/24*tau*a**4*e*u*x - 1/12*tau*a**3*e**2*u*y - 1/12*tau*a**2*e**3*u*x + 1/24*tau*a*e**4*u*y + 1/120*tau*e**5*u*x + 1/120*a**5*e*l*u - 1/24*a**5*e*u**2 + 1/240*a**5*e*u1 + 1/120*a**5*e1*u + 1/240*a**5*u**2*x + 1/24*a**4*a1*e*u - 1/48*a**4*e*u**2*y - 1/48*a**4*u**2*v - 1/36*a**3*e**3*l*u + 5/36*a**3*e**3*u**2 - 1/72*a**3*e**3*u1 - 1/12*a**3*e**2*e1*u - 1/24*a**3*e**2*u**2*x - 1/12*a**3*e*u**2*I - 1/12*a**2*a1*e**3*u + 1/24*a**2*e**3*u**2*y + 1/8*a**2*e**2*u**2*v + 1/120*a*e**5*l*u - 1/24*a*e**5*u**2 + 1/240*a*e**5*u1 + 1/24*a*e**4*e1*u + 1/48*a*e**4*u**2*x + 1/12*a*e**3*u**2*I + 1/120*a1*e**5*u - 1/240*e**5*u**2*y - 1/48*e**4*u**2*v

B3[5] = 1/192*tau**6*a*e + 1/64*tau**5*a**2*u - 1/64*tau**5*e**2*u - 1/12*tau**4*a**3*e + 1/48*tau**4*a**3*x - 1/12*tau**4*a*e**3 - 5/64*tau**4*a*e*u**2 - 1/48*tau**4*e**3*y + 1/24*tau**3*a**4*u + 1/24*tau**3*a**3*a1 - 1/48*tau**3*a**3*u*y - 1/8*tau**3*a**2*e*e1 - 5/16*tau**3*a**2*e*u*x - 5/96*tau**3*a**2*u**3 + 1/8*tau**3*a*a1*e**2 - 5/16*tau**3*a*e**2*u*y - 1/24*tau**3*e**4*u - 1/24*tau**3*e**3*e1 - 1/48*tau**3*e**3*u*x + 5/96*tau**3*e**2*u**3 + 43/120*tau**2*a**5*e - 7/120*tau**2*a**5*x + 7/24*tau**2*a**4*e*y + 5/16*tau**2*a**4*v - 1/48*tau**2*a**4*x*y - 49/36*tau**2*a**3*e**3 + 7/12*tau**2*a**3*e**2*x - 1/12*tau**2*a**3*e*x**2 + 1/12*tau**2*a**3*e*y**2 + 1/6*tau**2*a**3*e*I - 1/6*tau**2*a**3*e*V - 1/24*tau**2*a**3*e1*u + 1/12*tau**2*a**3*g - 1/12*tau**2*a**3*u**2*x + 1/12*tau**2*a**3*v*y - 1/12*tau**2*a**3*x*I - 1/8*tau**2*a**2*a1*e*u - 7/12*tau**2*a**2*e**3*y - 3/8*tau**2*a**2*e**2*v + 1/8*tau**2*a**2*e**2*x*y + 1/4*tau**2*a**2*e*c - 1/8*tau**2*a**2*e*u**2*y + 1/4*tau**2*a**2*e*v*x + 1/4*tau**2*a**2*e*y*I + 1/4*tau**2*a**2*v*I + 43/120*tau**2*a*e**5 - 7/24*tau**2*a*e**4*x + 1/12*tau**2*a*e**3*x**2 - 1/12*tau**2*a*e**3*y**2 - 1/6*tau**2*a*e**3*I + 1/6*tau**2*a*e**3*V - 1/8*tau**2*a*e**2*e1*u + 1/4*tau**2*a*e**2*g + 1/8*tau**2*a*e**2*u**2*x - 1/4*tau**2*a*e**2*v*y + 1/4*tau**2*a*e**2*x*I + 5/64*tau**2*a*e*u**4 + 1/2*tau**2*a*e*K2 - 1/24*tau**2*a1*e**3*u + 7/120*tau**2*e**5*y + 5/16*tau**2*e**4*v - 1/48*tau**2*e**4*x*y + 1/12*tau**2*e**3*c + 1/12*tau**2*e**3*u**2*y - 1/12*tau**2*e**3*v*x - 1/12*tau**2*e**3*y*I - 1/4*tau**2*e**2*v*I + 19/240*tau*a**5*u*y - 1/240*tau*a**5*y1 - 1/24*tau*a**4*a1*y + 19/48*tau*a**4*e*u*x - 1/48*tau*a**4*e*x1 - 1/24*tau*a**4*e1*x - 1/24*tau*a**4*u**3 - 1/24*tau*a**4*u*x**2 + 1/24*tau*a**4*u*y**2 - 1/6*tau*a**3*a1*e*x - 1/24*tau*a**3*a1*u**2 - 19/24*tau*a**3*e**2*u*y + 1/24*tau*a**3*e**2*y1 + 1/6*tau*a**3*e*e1*y + 1/6*tau*a**3*e*u*x*y + 1/48*tau*a**3*u**3*y + 1/6*tau*a**3*u*v*x + 1/6*tau*a**3*u*y*I + 1/4*tau*a**2*a1*e**2*y - 19/24*tau*a**2*e**3*u*x + 1/24*tau*a**2*e**3*x1 + 1/4*tau*a**2*e**2*e1*x + 1/4*tau*a**2*e**2*u*x**2 - 1/4*tau*a**2*e**2*u*y**2 + 1/8*tau*a**2*e*e1*u**2 + 5/16*tau*a**2*e*u**3*x - 1/2*tau*a**2*e*u*v*y + 1/2*tau*a**2*e*u*x*I + 1/64*tau*a**2*u**5 + 1/6*tau*a*a1*e**3*x - 1/8*tau*a*a1*e**2*u**2 + 19/48*tau*a*e**4*u*y - 1/48*tau*a*e**4*y1 - 1/6*tau*a*e**3*e1*y - 1/6*tau*a*e**3*u*x*y + 5/16*tau*a*e**2*u**3*y - 1/2*tau*a*e**2*u*v*x - 1/2*tau*a*e**2*u*y*I - 1/24*tau*a1*e**4*y + 19/240*tau*e**5*u*x - 1/240*tau*e**5*x1 - 1/24*tau*e**4*e1*x + 1/24*tau*e**4*u**3 - 1/24*tau*e**4*u*x**2 + 1/24*tau*e**4*u*y**2 + 1/24*tau*e**3*e1*u**2 + 1/48*tau*e**3*u**3*x + 1/6*tau*e**3*u*v*y - 1/6*tau*e**3*u*x*I - 1/64*tau*e**2*u**5 - 1/240*k2*a**5*e + 1/72*k2*a**3*e**3 - 1/240*k2*a*e**5 - 1/240*a**5*e*l**2 + 3/40*a**5*e*l*u - 1/240*a**5*e*l1 + 29/240*a**5*e*u**2 + 3/80*a**5*e*u1 - 1/960*a**5*e*x**2 - 1/960*a**5*e*y**2 - 1/120*a**5*e1*l + 3/40*a**5*e1*u - 1/240*a**5*e2 - 1/120*a**5*l*u*x + 1/48*a**5*u**2*x - 1/240*a**5*u*x1 - 1/240*a**5*u1*x - 1/24*a**4*a1*e*l + 3/8*a**4*a1*e*u - 1/24*a**4*a1*e1 - 1/24*a**4*a1*u*x - 1/48*a**4*a2*e + 1/24*a**4*e*l*u*y - 5/48*a**4*e*u**2*y + 1/48*a**4*e*u*y1 + 1/48*a**4*e*u1*y + 1/24*a**4*e1*u*y + 1/24*a**4*l*u*v - 5/48*a**4*u**2*v + 1/48*a**4*u**2*x*y + 1/24*a**4*u*v1 + 1/48*a**4*u1*v - 1/12*a**3*a1**2*e + 1/6*a**3*a1*e*u*y + 1/6*a**3*a1*u*v + 1/72*a**3*e**3*l**2 - 1/4*a**3*e**3*l*u + 1/72*a**3*e**3*l1 - 17/72*a**3*e**3*u**2 - 1/8*a**3*e**3*u1 + 1/288*a**3*e**3*x**2 + 1/288*a**3*e**3*y**2 + 1/12*a**3*e**2*e1*l - 3/4*a**3*e**2*e1*u + 1/24*a**3*e**2*e2 + 1/12*a**3*e**2*l*u*x - 5/24*a**3*e**2*u**2*x + 1/24*a**3*e**2*u*x1 + 1/24*a**3*e**2*u1*x + 1/12*a**3*e*e1**2 + 1/6*a**3*e*e1*u*x + 1/6*a**3*e*l*u*I + 1/12*a**3*e*u**4 + 1/12*a**3*e*u**2*x**2 - 1/12*a**3*e*u**2*y**2 + 2/3*a**3*e*u**2*I + 1/6*a**3*e*u**2*V + 1/6*a**3*e*u*I1 + 1/12*a**3*e*u1*I + 1/24*a**3*e1*u**3 + 1/6*a**3*e1*u*I - 1/12*a**3*g*u**2 + 1/48*a**3*u**4*x - 1/12*a**3*u**2*v*y + 1/12*a**3*u**2*x*I + 1/12*a**2*a1*e**3*l - 3/4*a**2*a1*e**3*u + 1/4*a**2*a1*e**2*e1 + 1/4*a**2*a1*e**2*u*x + 1/8*a**2*a1*e*u**3 + 1/2*a**2*a1*e*u*I + 1/24*a**2*a2*e**3 - 1/12*a**2*e**3*l*u*y + 5/24*a**2*e**3*u**2*y - 1/24*a**2*e**3*u*y1 - 1/24*a**2*e**3*u1*y - 1/4*a**2*e**2*e1*u*y - 1/4*a**2*e**2*l*u*v - 7/8*a**2*e**2*u**2*v - 1/8*a**2*e**2*u**2*x*y - 1/4*a**2*e**2*u*v1 - 1/8*a**2*e**2*u1*v - 1/2*a**2*e*e1*u*v - 1/4*a**2*e*c*u**2 - 1/4*a**2*e*u**2*v*x - 1/4*a**2*e*u**2*y*I - 1/4*a**2*u**2*v*I + 1/12*a*a1**2*e**3 - 1/6*a*a1*e**3*u*y - 1/2*a*a1*e**2*u*v - 1/240*a*e**5*l**2 + 3/40*a*e**5*l*u - 1/240*a*e**5*l1 + 29/240*a*e**5*u**2 + 3/80*a*e**5*u1 - 1/960*a*e**5*x**2 - 1/960*a*e**5*y**2 - 1/24*a*e**4*e1*l + 3/8*a*e**4*e1*u - 1/48*a*e**4*e2 - 1/24*a*e**4*l*u*x + 5/48*a*e**4*u**2*x - 1/48*a*e**4*u*x1 - 1/48*a*e**4*u1*x - 1/12*a*e**3*e1**2 - 1/6*a*e**3*e1*u*x - 1/6*a*e**3*l*u*I + 1/12*a*e**3*u**4 - 1/12*a*e**3*u**2*x**2 + 1/12*a*e**3*u**2*y**2 - 2/3*a*e**3*u**2*I - 1/6*a*e**3*u**2*V - 1/6*a*e**3*u*I1 - 1/12*a*e**3*u1*I + 1/8*a*e**2*e1*u**3 - 1/2*a*e**2*e1*u*I - 1/4*a*e**2*g*u**2 + 1/4*a*e**2*u**2*v*y - 1/4*a*e**2*u**2*x*I - 1/192*a*e*u**6 - 1/2*a*e*u**2*K2 - 1/120*a1*e**5*l + 3/40*a1*e**5*u - 1/24*a1*e**4*e1 - 1/24*a1*e**4*u*x + 1/24*a1*e**3*u**3 - 1/6*a1*e**3*u*I - 1/240*a2*e**5 + 1/120*e**5*l*u*y - 1/48*e**5*u**2*y + 1/240*e**5*u*y1 + 1/240*e**5*u1*y + 1/24*e**4*e1*u*y + 1/24*e**4*l*u*v - 5/48*e**4*u**2*v + 1/48*e**4*u**2*x*y + 1/24*e**4*u*v1 + 1/48*e**4*u1*v + 1/6*e**3*e1*u*v - 1/12*e**3*c*u**2 - 1/48*e**3*u**4*y + 1/12*e**3*u**2*v*x + 1/12*e**3*u**2*y*I + 1/4*e**2*u**2*v*I

B3[4] = 1/192*tau**6*a*e - 1/64*tau**6*a*x + 1/64*tau**6*e*y + 1/192*tau**6*v + 1/32*tau**5*a**2*u - 1/32*tau**5*a*a1 + 3/32*tau**5*a*u*y - 1/32*tau**5*e**2*u + 1/32*tau**5*e*e1 + 3/32*tau**5*e*u*x + 1/32*tau**5*u*I - 25/24*tau**4*a**3*e + 2/9*tau**4*a**3*x - 25/48*tau**4*a**2*e*y - 3/8*tau**4*a**2*v + 1/4*tau**4*a**2*x*y - 31/24*tau**4*a*e**3 + 25/48*tau**4*a*e**2*x - 15/32*tau**4*a*e*l*u + 5/64*tau**4*a*e*u**2 + 5/64*tau**4*a*e*u1 + 5/32*tau**4*a*e*x**2 + 5/32*tau**4*a*e*y**2 + 5/32*tau**4*a*e1*u + 15/64*tau**4*a*u**2*x + 1/16*tau**4*a*v*y + 1/8*tau**4*a*x*I + 5/32*tau**4*a1*e*u - 2/9*tau**4*e**3*y - 1/8*tau**4*e**2*v + 1/8*tau**4*e**2*x*y - 15/64*tau**4*e*u**2*y - 1/16*tau**4*e*v*x + 1/8*tau**4*e*y*I - 5/64*tau**4*u**2*v + 13/24*tau**3*a**4*u + 1/6*tau**3*a**3*a1 + 1/12*tau**3*a**3*l*y + 19/48*tau**3*a**3*u*y + 1/72*tau**3*a**3*y1 + 7/16*tau**3*a**2*a1*y - 1/8*tau**3*a**2*e**2*u - 7/4*tau**3*a**2*e*e1 - 1/4*tau**3*a**2*e*l*x - 5/2*tau**3*a**2*e*u*x + 7/48*tau**3*a**2*e*x1 + 9/16*tau**3*a**2*e1*x - 3/16*tau**3*a**2*l*u**2 + 1/24*tau**3*a**2*u**3 + 3/32*tau**3*a**2*u*u1 + 27/32*tau**3*a**2*u*x**2 - 13/32*tau**3*a**2*u*y**2 + tau**3*a**2*u*I + 3/8*tau**3*a**2*I1 + 2*tau**3*a*a1*e**2 + 1/4*tau**3*a*a1*e*x + 5/16*tau**3*a*a1*u**2 + 1/4*tau**3*a*a1*I - 1/4*tau**3*a*e**2*l*y - 13/4*tau**3*a*e**2*u*y + 7/48*tau**3*a*e**2*y1 + 1/4*tau**3*a*e*e1*y - 5/16*tau**3*a*u**3*y - 1/4*tau**3*a*u*v*x - 1/8*tau**3*a*u*y*I + 5/16*tau**3*a1*e**2*y - 5/12*tau**3*e**4*u - 5/12*tau**3*e**3*e1 + 1/12*tau**3*e**3*l*x - 17/48*tau**3*e**3*u*x + 1/72*tau**3*e**3*x1 + 3/16*tau**3*e**2*e1*x + 3/16*tau**3*e**2*l*u**2 - 1/24*tau**3*e**2*u**3 - 3/32*tau**3*e**2*u*u1 + 5/32*tau**3*e**2*u*x**2 - 19/32*tau**3*e**2*u*y**2 + 1/2*tau**3*e**2*u*I + 1/8*tau**3*e**2*I1 - 5/16*tau**3*e*e1*u**2 + 1/4*tau**3*e*e1*I - 5/16*tau**3*e*u**3*x - 1/4*tau**3*e*u*v*y + 1/8*tau**3*e*u*x*I - 5/48*tau**3*u**3*I - 181/120*tau**2*a**5*e - 3/320*tau**2*a**5*x + 265/192*tau**2*a**4*e*y + 13/16*tau**2*a**4*v - 5/24*tau**2*a**4*x*y + 139/36*tau**2*a**3*e**3 + 217/96*tau**2*a**3*e**2*x + 2/3*tau**2*a**3*e*l*u - 3/8*tau**2*a**3*e*u**2 - 17/24*tau**2*a**3*e*x**2 + 17/24*tau**2*a**3*e*y**2 - 19/2*tau**2*a**3*e*I - 1/3*tau**2*a**3*e*J - 17/6*tau**2*a**3*e*V + 1/24*tau**2*a**3*e1*l + 1/24*tau**2*a**3*e1*u + 1/48*tau**2*a**3*e2 + 5/12*tau**2*a**3*g - 1/6*tau**2*a**3*l*u*x + 3/8*tau**2*a**3*u**2*x + 1/12*tau**2*a**3*u*x1 + 1/12*tau**2*a**3*u1*x + 5/6*tau**2*a**3*v*y + 1/12*tau**2*a**3*x**3 - 1/12*tau**2*a**3*x*y**2 + 1/3*tau**2*a**3*x*I + 1/6*tau**2*a**3*x*V + 1/8*tau**2*a**2*a1*e*l - 15/8*tau**2*a**2*a1*e*u + 3/8*tau**2*a**2*a1*e1 + 9/8*tau**2*a**2*a1*u*x + 1/16*tau**2*a**2*a2*e - 217/96*tau**2*a**2*e**3*y + 83/8*tau**2*a**2*e**2*v + 5/4*tau**2*a**2*e**2*x*y + 15/4*tau**2*a**2*e*c - 1/4*tau**2*a**2*e*l*u*y - 1/16*tau**2*a**2*e*u**2*y + 1/16*tau**2*a**2*e*u*y1 + 1/8*tau**2*a**2*e*u1*y + tau**2*a**2*e*v*x - 1/4*tau**2*a**2*e*x**2*y + 1/4*tau**2*a**2*e*y**3 + 2*tau**2*a**2*e*y*I - 1/2*tau**2*a**2*e1*u*y - 1/4*tau**2*a**2*c*x + 1/4*tau**2*a**2*g*y - 1/4*tau**2*a**2*d1 + 1/2*tau**2*a**2*d2 - 5/4*tau**2*a**2*u**2*x*y - 3/8*tau**2*a**2*u*v1 - 1/4*tau**2*a**2*v*x**2 + 1/4*tau**2*a**2*v*y**2 + 9/4*tau**2*a**2*v*I - 1/4*tau**2*a**2*x*y*I + 5/8*tau**2*a*a1*e*u*y - 241/120*tau**2*a*e**5 - 265/192*tau**2*a*e**4*x + 2/3*tau**2*a*e**3*l*u - 5/8*tau**2*a*e**3*u**2 + 17/24*tau**2*a*e**3*x**2 - 17/24*tau**2*a*e**3*y**2 + 19/2*tau**2*a*e**3*I + 1/3*tau**2*a*e**3*J + 17/6*tau**2*a*e**3*V + 1/8*tau**2*a*e**2*e1*l - 19/8*tau**2*a*e**2*e1*u + 1/16*tau**2*a*e**2*e2 + 17/4*tau**2*a*e**2*g + 1/4*tau**2*a*e**2*l*u*x - 3/16*tau**2*a*e**2*u**2*x - 1/16*tau**2*a*e**2*u*x1 - 1/8*tau**2*a*e**2*u1*x - tau**2*a*e**2*v*y - 1/4*tau**2*a*e**2*x**3 + 1/4*tau**2*a*e**2*x*y**2 + 2*tau**2*a*e**2*x*I - 5/8*tau**2*a*e*e1*u*x + 5/16*tau**2*a*e*l*u**3 - 15/64*tau**2*a*e*u**4 - 15/32*tau**2*a*e*u**2*u1 - 15/16*tau**2*a*e*u**2*x**2 - 15/16*tau**2*a*e*u**2*y**2 + 5/2*tau**2*a*e*v**2 + 1/2*tau**2*a*e*v*x*y - 1/2*tau**2*a*e*x**2*I + 1/2*tau**2*a*e*y**2*I + 1/2*tau**2*a*e*K1 + 7*tau**2*a*e*K2 - 5/16*tau**2*a*e1*u**3 - 1/4*tau**2*a*e1*u*I + 1/2*tau**2*a*g*I - 15/64*tau**2*a*u**4*x - 3/8*tau**2*a*u**2*v*y - 1/2*tau**2*a*u**2*x*I + 1/2*tau**2*a*v*y*I - 1/2*tau**2*a*x*K2 + 1/24*tau**2*a1*e**3*l - 11/24*tau**2*a1*e**3*u + 1/8*tau**2*a1*e**2*e1 + 1/4*tau**2*a1*e**2*u*x - 5/16*tau**2*a1*e*u**3 + 1/4*tau**2*a1*e*u*I + 1/48*tau**2*a2*e**3 + 3/320*tau**2*e**5*y + 25/16*tau**2*e**4*v - 5/24*tau**2*e**4*x*y + 11/12*tau**2*e**3*c + 1/6*tau**2*e**3*l*u*y - 1/8*tau**2*e**3*u**2*y - 1/12*tau**2*e**3*u*y1 - 1/12*tau**2*e**3*u1*y - 5/6*tau**2*e**3*v*x + 1/12*tau**2*e**3*x**2*y - 1/12*tau**2*e**3*y**3 + 1/3*tau**2*e**3*y*I + 1/6*tau**2*e**3*y*V - 7/8*tau**2*e**2*e1*u*y - 1/4*tau**2*e**2*c*x + 1/4*tau**2*e**2*g*y - 1/4*tau**2*e**2*d1 - tau**2*e**2*u**2*x*y - 1/8*tau**2*e**2*u*v1 + 1/4*tau**2*e**2*v*x**2 - 1/4*tau**2*e**2*v*y**2 - 9/4*tau**2*e**2*v*I + 1/4*tau**2*e**2*x*y*I - 1/2*tau**2*e*c*I + 15/64*tau**2*e*u**4*y + 3/8*tau**2*e*u**2*v*x - 1/2*tau**2*e*u**2*y*I + 1/2*tau**2*e*v*x*I + 1/2*tau**2*e*y*K2 + 5/64*tau**2*u**4*v + 1/6*tau**2*v**3 + 1/2*tau**2*v*K2 - 1/480*tau*a**5*l*y - 3/10*tau*a**5*u*y - 17/480*tau*a**5*y1 - 17/48*tau*a**4*a1*y - 1/96*tau*a**4*e*l*x + 7/6*tau*a**4*e*u*x - 17/96*tau*a**4*e*x1 - 17/48*tau*a**4*e1*x - 1/12*tau*a**4*l*u**2 - 1/8*tau*a**4*u**3 + 1/8*tau*a**4*u*u1 - 5/24*tau*a**4*u*x**2 + 5/24*tau*a**4*u*y**2 + 1/24*tau*a**4*x*x1 - 1/24*tau*a**4*y*y1 - 17/12*tau*a**3*a1*e*x - 1/12*tau*a**3*a1*l*u + 7/12*tau*a**3*a1*u**2 + 1/24*tau*a**3*a1*u1 + 1/6*tau*a**3*a1*x**2 - 1/6*tau*a**3*a1*y**2 + 1/12*tau*a**3*a2*u + 1/48*tau*a**3*e**2*l*y - 4/3*tau*a**3*e**2*u*y + 17/48*tau*a**3*e**2*y1 + 17/12*tau*a**3*e*e1*y + 5/6*tau*a**3*e*u*x*y - 1/12*tau*a**3*e*x*y1 - 1/12*tau*a**3*e*x1*y - 1/6*tau*a**3*e1*x*y + 1/8*tau*a**3*l*u**2*y - 41/36*tau*a**3*u**3*y - 5/48*tau*a**3*u**2*y1 - 1/16*tau*a**3*u*u1*y + 11/12*tau*a**3*u*v*x - 1/6*tau*a**3*u*x**2*y + 1/6*tau*a**3*u*y**3 - 17/12*tau*a**3*u*y*I - 1/3*tau*a**3*u*y*V - 1/12*tau*a**3*v*x1 - 1/6*tau*a**3*v1*x - 1/6*tau*a**3*y*I1 - 1/12*tau*a**3*y1*I + 1/4*tau*a**2*a1**2*u + 17/8*tau*a**2*a1*e**2*y - 1/2*tau*a**2*a1*e*x*y - 13/16*tau*a**2*a1*u**2*y - 1/2*tau*a**2*a1*v*x - 1/2*tau*a**2*a1*y*I + 1/48*tau*a**2*e**3*l*x - 4/3*tau*a**2*e**3*u*x + 17/48*tau*a**2*e**3*x1 + 17/8*tau*a**2*e**2*e1*x + 1/8*tau*a**2*e**2*u**3 + 5/4*tau*a**2*e**2*u*x**2 - 5/4*tau*a**2*e**2*u*y**2 - 1/4*tau*a**2*e**2*x*x1 + 1/4*tau*a**2*e**2*y*y1 + 1/4*tau*a**2*e*e1*l*u + 1/2*tau*a**2*e*e1*u**2 - 1/8*tau*a**2*e*e1*u1 - 1/2*tau*a**2*e*e1*x**2 + 1/2*tau*a**2*e*e1*y**2 - 1/4*tau*a**2*e*e2*u + 3/8*tau*a**2*e*l*u**2*x - 1/48*tau*a**2*e*u**3*x - 5/8*tau*a**2*e*u**2*x1 - 15/16*tau*a**2*e*u*u1*x + 1/4*tau*a**2*e*u*v*y - 1/2*tau*a**2*e*u*x**3 + 1/2*tau*a**2*e*u*x*y**2 + 7/4*tau*a**2*e*u*x*I + 1/4*tau*a**2*e*v*y1 + 1/2*tau*a**2*e*v1*y - 1/2*tau*a**2*e*x*I1 - 1/4*tau*a**2*e*x1*I - 1/4*tau*a**2*e1**2*u - 23/16*tau*a**2*e1*u**2*x + 1/2*tau*a**2*e1*v*y - 1/2*tau*a**2*e1*x*I + 1/2*tau*a**2*c*u*y + 1/2*tau*a**2*g*u*x - 1/16*tau*a**2*l*u**4 - 1/32*tau*a**2*u**5 - 3/32*tau*a**2*u**3*u1 - 27/32*tau*a**2*u**3*x**2 + 13/32*tau*a**2*u**3*y**2 - tau*a**2*u**3*I - 3/8*tau*a**2*u**2*I1 + 1/2*tau*a**2*u*v*x*y - 1/2*tau*a**2*u*x**2*I + 1/2*tau*a**2*u*y**2*I + 17/12*tau*a*a1*e**3*x - 1/4*tau*a*a1*e**2*l*u - 3/4*tau*a*a1*e**2*u**2 + 1/8*tau*a*a1*e**2*u1 - 1/2*tau*a*a1*e**2*x**2 + 1/2*tau*a*a1*e**2*y**2 - 3/2*tau*a*a1*e*u**2*x + tau*a*a1*e*v*y - tau*a*a1*e*x*I - 5/32*tau*a*a1*u**4 - 1/4*tau*a*a1*u**2*I + 1/4*tau*a*a2*e**2*u - 1/96*tau*a*e**4*l*y + 7/6*tau*a*e**4*u*y - 17/96*tau*a*e**4*y1 - 17/12*tau*a*e**3*e1*y - 5/6*tau*a*e**3*u*x*y + 1/12*tau*a*e**3*x*y1 + 1/12*tau*a*e**3*x1*y + 1/2*tau*a*e**2*e1*x*y + 3/8*tau*a*e**2*l*u**2*y + 35/48*tau*a*e**2*u**3*y - 5/8*tau*a*e**2*u**2*y1 - 15/16*tau*a*e**2*u*u1*y + 1/4*tau*a*e**2*u*v*x + 1/2*tau*a*e**2*u*x**2*y - 1/2*tau*a*e**2*u*y**3 - 7/4*tau*a*e**2*u*y*I + 1/4*tau*a*e**2*v*x1 + 1/2*tau*a*e**2*v1*x + 1/2*tau*a*e**2*y*I1 + 1/4*tau*a*e**2*y1*I - 3/2*tau*a*e*e1*u**2*y + tau*a*e*e1*v*x + tau*a*e*e1*y*I + tau*a*e*u*v*x**2 - tau*a*e*u*v*y**2 + tau*a*e*u*x*y*I + 3/32*tau*a*u**5*y + 1/4*tau*a*u**3*v*x + 1/8*tau*a*u**3*y*I + tau*a*u*v*x*I + tau*a*u*y*K2 + 1/4*tau*a1**2*e**2*u - 17/48*tau*a1*e**4*y + 1/6*tau*a1*e**3*x*y - 19/16*tau*a1*e**2*u**2*y + 1/2*tau*a1*e**2*v*x + 1/2*tau*a1*e**2*y*I - 1/480*tau*e**5*l*x - 3/10*tau*e**5*u*x - 17/480*tau*e**5*x1 - 17/48*tau*e**4*e1*x + 1/12*tau*e**4*l*u**2 - 1/8*tau*e**4*u*u1 - 5/24*tau*e**4*u*x**2 + 5/24*tau*e**4*u*y**2 + 1/24*tau*e**4*x*x1 - 1/24*tau*e**4*y*y1 + 1/12*tau*e**3*e1*l*u - 1/3*tau*e**3*e1*u**2 - 1/24*tau*e**3*e1*u1 + 1/6*tau*e**3*e1*x**2 - 1/6*tau*e**3*e1*y**2 - 1/12*tau*e**3*e2*u + 1/8*tau*e**3*l*u**2*x - 7/18*tau*e**3*u**3*x - 5/48*tau*e**3*u**2*x1 - 1/16*tau*e**3*u*u1*x + 11/12*tau*e**3*u*v*y + 1/6*tau*e**3*u*x**3 - 1/6*tau*e**3*u*x*y**2 + 17/12*tau*e**3*u*x*I + 1/3*tau*e**3*u*x*V - 1/12*tau*e**3*v*y1 - 1/6*tau*e**3*v1*y + 1/6*tau*e**3*x*I1 + 1/12*tau*e**3*x1*I - 1/4*tau*e**2*e1**2*u - 9/16*tau*e**2*e1*u**2*x - 1/2*tau*e**2*e1*v*y + 1/2*tau*e**2*e1*x*I + 1/2*tau*e**2*c*u*y + 1/2*tau*e**2*g*u*x + 1/16*tau*e**2*l*u**4 + 1/32*tau*e**2*u**5 + 3/32*tau*e**2*u**3*u1 - 5/32*tau*e**2*u**3*x**2 + 19/32*tau*e**2*u**3*y**2 - 1/2*tau*e**2*u**3*I - 1/8*tau*e**2*u**2*I1 - 1/2*tau*e**2*u*v*x*y + 1/2*tau*e**2*u*x**2*I - 1/2*tau*e**2*u*y**2*I + 5/32*tau*e*e1*u**4 - 1/4*tau*e*e1*u**2*I + 3/32*tau*e*u**5*x + 1/4*tau*e*u**3*v*y - 1/8*tau*e*u**3*x*I - tau*e*u*v*y*I + tau*e*u*x*K2 + 1/32*tau*u**5*I - 1/30*k2*a**5*e - 1/48*k2*a**4*v + 1/9*k2*a**3*e**3 - 1/12*k2*a**3*e*I + 1/8*k2*a**2*e**2*v - 1/30*k2*a*e**5 + 1/12*k2*a*e**3*I - 1/48*k2*e**4*v - 1/30*a**5*e*l**2 - 19/60*a**5*e*l*u - 1/30*a**5*e*l1 + 91/120*a**5*e*u**2 - 19/120*a**5*e*u1 - 1/120*a**5*e*x**2 - 1/120*a**5*e*y**2 - 1/15*a**5*e1*l - 19/60*a**5*e1*u - 1/30*a**5*e2 + 1/240*a**5*l**2*x - 1/30*a**5*l*u*x + 1/240*a**5*l*x1 + 1/240*a**5*l1*x - 9/40*a**5*u**2*x - 1/60*a**5*u*x1 - 1/60*a**5*u1*x + 1/960*a**5*x**3 + 1/960*a**5*x*y**2 + 1/960*a**5*x2 - 1/3*a**4*a1*e*l - 19/12*a**4*a1*e*u - 1/3*a**4*a1*e1 + 1/24*a**4*a1*l*x - 1/6*a**4*a1*u*x + 1/48*a**4*a1*x1 - 1/6*a**4*a2*e + 1/48*a**4*a2*x - 1/48*a**4*e*l**2*y + 1/6*a**4*e*l*u*y - 1/48*a**4*e*l*y1 - 1/48*a**4*e*l1*y - 5/24*a**4*e*u**2*y + 1/12*a**4*e*u*y1 + 1/12*a**4*e*u1*y - 1/192*a**4*e*x**2*y - 1/192*a**4*e*y**3 - 1/192*a**4*e*y2 - 1/24*a**4*e1*l*y + 1/6*a**4*e1*u*y - 1/48*a**4*e1*y1 - 1/48*a**4*e2*y - 1/48*a**4*l**2*v + 1/6*a**4*l*u*v - 1/24*a**4*l*u*x*y - 1/24*a**4*l*v1 - 1/48*a**4*l1*v + 13/24*a**4*u**2*v + 1/6*a**4*u*v1 - 1/48*a**4*u*x*y1 - 1/48*a**4*u*x1*y + 1/12*a**4*u1*v - 1/48*a**4*u1*x*y - 1/192*a**4*v*x**2 - 1/192*a**4*v*y**2 - 1/48*a**4*v2 - 2/3*a**3*a1**2*e + 1/12*a**3*a1**2*x - 1/6*a**3*a1*e*l*y + 2/3*a**3*a1*e*u*y - 1/12*a**3*a1*e*y1 - 1/6*a**3*a1*e1*y - 1/6*a**3*a1*l*v + 2/3*a**3*a1*u*v - 1/6*a**3*a1*u*x*y - 1/6*a**3*a1*v1 - 1/12*a**3*a2*e*y - 1/12*a**3*a2*v + 1/9*a**3*e**3*l**2 + 13/18*a**3*e**3*l*u + 1/9*a**3*e**3*l1 - 109/36*a**3*e**3*u**2 + 13/36*a**3*e**3*u1 + 1/36*a**3*e**3*x**2 + 1/36*a**3*e**3*y**2 + 2/3*a**3*e**2*e1*l + 13/6*a**3*e**2*e1*u + 1/3*a**3*e**2*e2 - 1/24*a**3*e**2*l**2*x + 1/3*a**3*e**2*l*u*x - 1/24*a**3*e**2*l*x1 - 1/24*a**3*e**2*l1*x + 1/12*a**3*e**2*u**2*x + 1/6*a**3*e**2*u*x1 + 1/6*a**3*e**2*u1*x - 1/96*a**3*e**2*x**3 - 1/96*a**3*e**2*x*y**2 - 1/96*a**3*e**2*x2 + 2/3*a**3*e*e1**2 - 1/6*a**3*e*e1*l*x + 2/3*a**3*e*e1*u*x - 1/12*a**3*e*e1*x1 - 1/12*a**3*e*e2*x - 1/12*a**3*e*l**2*I - 1/3*a**3*e*l*u**3 - 1/6*a**3*e*l*u*x**2 + 1/6*a**3*e*l*u*y**2 - 3/2*a**3*e*l*u*I - 1/3*a**3*e*l*u*V - 1/6*a**3*e*l*I1 - 1/12*a**3*e*l1*I - 1/4*a**3*e*u**4 - 1/2*a**3*e*u**2*u1 + 1/8*a**3*e*u**2*x**2 - 1/8*a**3*e*u**2*y**2 + 49/12*a**3*e*u**2*I + 1/3*a**3*e*u**2*J + 7/6*a**3*e*u**2*V - 1/6*a**3*e*u*x*x1 + 1/6*a**3*e*u*y*y1 - 3/2*a**3*e*u*I1 - 1/3*a**3*e*u*V1 - 1/12*a**3*e*u1*x**2 + 1/12*a**3*e*u1*y**2 - 3/4*a**3*e*u1*I - 1/6*a**3*e*u1*V - 1/48*a**3*e*x**2*I - 1/48*a**3*e*y**2*I - 1/12*a**3*e*I2 - 1/12*a**3*e1**2*x - 1/8*a**3*e1*l*u**2 - 1/6*a**3*e1*l*I - 19/24*a**3*e1*u**3 - 1/8*a**3*e1*u*u1 - 1/6*a**3*e1*u*x**2 + 1/6*a**3*e1*u*y**2 - 3/2*a**3*e1*u*I - 1/3*a**3*e1*u*V - 1/6*a**3*e1*I1 - 5/48*a**3*e2*u**2 - 1/12*a**3*e2*I + 1/6*a**3*g*l*u + 5/12*a**3*g*u**2 + 1/12*a**3*g*u1 + 1/6*a**3*g1*u - 1/12*a**3*l*u**3*x + 1/6*a**3*l*u*v*y - 1/6*a**3*l*u*x*I - 19/48*a**3*u**4*x - 7/144*a**3*u**3*x1 - 1/8*a**3*u**2*u1*x - 1/12*a**3*u**2*v*y - 1/12*a**3*u**2*x**3 + 1/12*a**3*u**2*x*y**2 - 13/12*a**3*u**2*x*I - 1/6*a**3*u**2*x*V + 1/12*a**3*u*v*y1 + 1/6*a**3*u*v1*y - 1/6*a**3*u*x*I1 - 1/12*a**3*u*x1*I + 1/12*a**3*u1*v*y - 1/12*a**3*u1*x*I - 1/4*a**2*a1**2*e*y - 1/4*a**2*a1**2*v + 2/3*a**2*a1*e**3*l + 13/6*a**2*a1*e**3*u + 2*a**2*a1*e**2*e1 - 1/4*a**2*a1*e**2*l*x + a**2*a1*e**2*u*x - 1/8*a**2*a1*e**2*x1 - 1/2*a**2*a1*e*e1*x - 3/8*a**2*a1*e*l*u**2 - 1/2*a**2*a1*e*l*I - 3/8*a**2*a1*e*u**3 - 3/8*a**2*a1*e*u*u1 - 1/2*a**2*a1*e*u*x**2 + 1/2*a**2*a1*e*u*y**2 - 9/2*a**2*a1*e*u*I - a**2*a1*e*u*V - 1/2*a**2*a1*e*I1 - 7/8*a**2*a1*e1*u**2 - 1/2*a**2*a1*e1*I + 1/2*a**2*a1*g*u - 5/8*a**2*a1*u**3*x + 1/2*a**2*a1*u*v*y - 1/2*a**2*a1*u*x*I + 1/3*a**2*a2*e**3 - 1/8*a**2*a2*e**2*x - 5/16*a**2*a2*e*u**2 - 1/4*a**2*a2*e*I + 1/24*a**2*e**3*l**2*y - 1/3*a**2*e**3*l*u*y + 1/24*a**2*e**3*l*y1 + 1/24*a**2*e**3*l1*y - 1/12*a**2*e**3*u**2*y - 1/6*a**2*e**3*u*y1 - 1/6*a**2*e**3*u1*y + 1/96*a**2*e**3*x**2*y + 1/96*a**2*e**3*y**3 + 1/96*a**2*e**3*y2 + 1/4*a**2*e**2*e1*l*y - a**2*e**2*e1*u*y + 1/8*a**2*e**2*e1*y1 + 1/8*a**2*e**2*e2*y + 1/8*a**2*e**2*l**2*v + 2*a**2*e**2*l*u*v + 1/4*a**2*e**2*l*u*x*y + 1/4*a**2*e**2*l*v1 + 1/8*a**2*e**2*l1*v - 7/2*a**2*e**2*u**2*v + 2*a**2*e**2*u*v1 + 1/8*a**2*e**2*u*x*y1 + 1/8*a**2*e**2*u*x1*y + a**2*e**2*u1*v + 1/8*a**2*e**2*u1*x*y + 1/32*a**2*e**2*v*x**2 + 1/32*a**2*e**2*v*y**2 + 1/8*a**2*e**2*v2 + 1/4*a**2*e*e1**2*y + 1/2*a**2*e*e1*l*v + 4*a**2*e*e1*u*v + 1/2*a**2*e*e1*u*x*y + 1/2*a**2*e*e1*v1 + 1/4*a**2*e*e2*v + 1/2*a**2*e*c*l*u - 5/4*a**2*e*c*u**2 + 1/4*a**2*e*c*u1 + 1/2*a**2*e*c1*u + 1/2*a**2*e*l*u*v*x + 1/2*a**2*e*l*u*y*I + 3/16*a**2*e*u**4*y + 1/24*a**2*e*u**3*y1 + 5/4*a**2*e*u**2*v*x + 1/4*a**2*e*u**2*x**2*y - 1/4*a**2*e*u**2*y**3 + 1/4*a**2*e*u**2*y*I + 1/4*a**2*e*u*v*x1 + 1/2*a**2*e*u*v1*x + 1/2*a**2*e*u*y*I1 + 1/4*a**2*e*u*y1*I + 1/4*a**2*e*u1*v*x + 1/4*a**2*e*u1*y*I + 1/4*a**2*e1**2*v + 1/2*a**2*e1*c*u + 1/2*a**2*e1*u**3*y + 1/2*a**2*e1*u*v*x + 1/2*a**2*e1*u*y*I + 1/4*a**2*c*u**2*x - 1/4*a**2*g*u**2*y + 1/4*a**2*d1*u**2 - 1/2*a**2*d2*u**2 + 1/2*a**2*l*u*v*I + 3/8*a**2*u**4*v + 1/4*a**2*u**4*x*y + 3/8*a**2*u**3*v1 + 1/4*a**2*u**2*v*x**2 - 1/4*a**2*u**2*v*y**2 + 1/4*a**2*u**2*v*I + 1/4*a**2*u**2*x*y*I + 1/2*a**2*u*v*I1 + 1/2*a**2*u*v1*I + 1/4*a**2*u1*v*I + 2/3*a*a1**2*e**3 - 1/4*a*a1**2*e**2*x - 1/2*a*a1**2*e*u**2 - 1/2*a*a1**2*e*I + 1/6*a*a1*e**3*l*y - 2/3*a*a1*e**3*u*y + 1/12*a*a1*e**3*y1 + 1/2*a*a1*e**2*e1*y + 1/2*a*a1*e**2*l*v + 4*a*a1*e**2*u*v + 1/2*a*a1*e**2*u*x*y + 1/2*a*a1*e**2*v1 + a*a1*e*e1*v + a*a1*e*c*u - 1/8*a*a1*e*u**3*y + a*a1*e*u*v*x + a*a1*e*u*y*I + a*a1*u*v*I + 1/12*a*a2*e**3*y + 1/4*a*a2*e**2*v - 1/30*a*e**5*l**2 - 19/60*a*e**5*l*u - 1/30*a*e**5*l1 + 151/120*a*e**5*u**2 - 19/120*a*e**5*u1 - 1/120*a*e**5*x**2 - 1/120*a*e**5*y**2 - 1/3*a*e**4*e1*l - 19/12*a*e**4*e1*u - 1/6*a*e**4*e2 + 1/48*a*e**4*l**2*x - 1/6*a*e**4*l*u*x + 1/48*a*e**4*l*x1 + 1/48*a*e**4*l1*x + 5/24*a*e**4*u**2*x - 1/12*a*e**4*u*x1 - 1/12*a*e**4*u1*x + 1/192*a*e**4*x**3 + 1/192*a*e**4*x*y**2 + 1/192*a*e**4*x2 - 2/3*a*e**3*e1**2 + 1/6*a*e**3*e1*l*x - 2/3*a*e**3*e1*u*x + 1/12*a*e**3*e1*x1 + 1/12*a*e**3*e2*x + 1/12*a*e**3*l**2*I - 1/3*a*e**3*l*u**3 + 1/6*a*e**3*l*u*x**2 - 1/6*a*e**3*l*u*y**2 + 3/2*a*e**3*l*u*I + 1/3*a*e**3*l*u*V + 1/6*a*e**3*l*I1 + 1/12*a*e**3*l1*I + 1/4*a*e**3*u**4 - 1/2*a*e**3*u**2*u1 - 1/8*a*e**3*u**2*x**2 + 1/8*a*e**3*u**2*y**2 - 49/12*a*e**3*u**2*I - 1/3*a*e**3*u**2*J - 7/6*a*e**3*u**2*V + 1/6*a*e**3*u*x*x1 - 1/6*a*e**3*u*y*y1 + 3/2*a*e**3*u*I1 + 1/3*a*e**3*u*V1 + 1/12*a*e**3*u1*x**2 - 1/12*a*e**3*u1*y**2 + 3/4*a*e**3*u1*I + 1/6*a*e**3*u1*V + 1/48*a*e**3*x**2*I + 1/48*a*e**3*y**2*I + 1/12*a*e**3*I2 + 1/4*a*e**2*e1**2*x - 3/8*a*e**2*e1*l*u**2 + 1/2*a*e**2*e1*l*I + 1/8*a*e**2*e1*u**3 - 3/8*a*e**2*e1*u*u1 + 1/2*a*e**2*e1*u*x**2 - 1/2*a*e**2*e1*u*y**2 + 9/2*a*e**2*e1*u*I + a*e**2*e1*u*V + 1/2*a*e**2*e1*I1 - 5/16*a*e**2*e2*u**2 + 1/4*a*e**2*e2*I + 1/2*a*e**2*g*l*u - 7/4*a*e**2*g*u**2 + 1/4*a*e**2*g*u1 + 1/2*a*e**2*g1*u - 1/2*a*e**2*l*u*v*y + 1/2*a*e**2*l*u*x*I + 1/16*a*e**2*u**4*x - 1/24*a*e**2*u**3*x1 - 5/4*a*e**2*u**2*v*y + 1/4*a*e**2*u**2*x**3 - 1/4*a*e**2*u**2*x*y**2 + 1/4*a*e**2*u**2*x*I - 1/4*a*e**2*u*v*y1 - 1/2*a*e**2*u*v1*y + 1/2*a*e**2*u*x*I1 + 1/4*a*e**2*u*x1*I - 1/4*a*e**2*u1*v*y + 1/4*a*e**2*u1*x*I - 1/2*a*e*e1**2*u**2 + 1/2*a*e*e1**2*I + a*e*e1*g*u + 1/8*a*e*e1*u**3*x - a*e*e1*u*v*y + a*e*e1*u*x*I + 1/32*a*e*l*u**5 + a*e*l*u*K2 + 5/192*a*e*u**6 + 5/64*a*e*u**4*u1 + 5/32*a*e*u**4*x**2 + 5/32*a*e*u**4*y**2 - 5/2*a*e*u**2*v**2 - 1/2*a*e*u**2*v*x*y + 1/2*a*e*u**2*x**2*I - 1/2*a*e*u**2*y**2*I - 1/2*a*e*u**2*K1 - 2*a*e*u**2*K2 + a*e*u*K21 + 1/2*a*e*u1*K2 + 1/32*a*e1*u**5 + 1/4*a*e1*u**3*I + a*e1*u*K2 - 1/2*a*g*u**2*I + 1/64*a*u**6*x + 1/16*a*u**4*v*y + 1/8*a*u**4*x*I - 1/2*a*u**2*v*y*I + 1/2*a*u**2*x*K2 + 1/12*a1**2*e**3*y + 1/4*a1**2*e**2*v - 1/15*a1*e**5*l - 19/60*a1*e**5*u - 1/3*a1*e**4*e1 + 1/24*a1*e**4*l*x - 1/6*a1*e**4*u*x + 1/48*a1*e**4*x1 + 1/6*a1*e**3*e1*x - 1/8*a1*e**3*l*u**2 + 1/6*a1*e**3*l*I - 7/24*a1*e**3*u**3 - 1/8*a1*e**3*u*u1 + 1/6*a1*e**3*u*x**2 - 1/6*a1*e**3*u*y**2 + 3/2*a1*e**3*u*I + 1/3*a1*e**3*u*V + 1/6*a1*e**3*I1 - 5/8*a1*e**2*e1*u**2 + 1/2*a1*e**2*e1*I + 1/2*a1*e**2*g*u - 1/4*a1*e**2*u**3*x - 1/2*a1*e**2*u*v*y + 1/2*a1*e**2*u*x*I + 1/32*a1*e*u**5 - 1/4*a1*e*u**3*I + a1*e*u*K2 - 1/30*a2*e**5 + 1/48*a2*e**4*x - 5/48*a2*e**3*u**2 + 1/12*a2*e**3*I - 1/240*e**5*l**2*y + 1/30*e**5*l*u*y - 1/240*e**5*l*y1 - 1/240*e**5*l1*y + 9/40*e**5*u**2*y + 1/60*e**5*u*y1 + 1/60*e**5*u1*y - 1/960*e**5*x**2*y - 1/960*e**5*y**3 - 1/960*e**5*y2 - 1/24*e**4*e1*l*y + 1/6*e**4*e1*u*y - 1/48*e**4*e1*y1 - 1/48*e**4*e2*y - 1/48*e**4*l**2*v + 1/6*e**4*l*u*v - 1/24*e**4*l*u*x*y - 1/24*e**4*l*v1 - 1/48*e**4*l1*v - 5/24*e**4*u**2*v + 1/6*e**4*u*v1 - 1/48*e**4*u*x*y1 - 1/48*e**4*u*x1*y + 1/12*e**4*u1*v - 1/48*e**4*u1*x*y - 1/192*e**4*v*x**2 - 1/192*e**4*v*y**2 - 1/48*e**4*v2 - 1/12*e**3*e1**2*y - 1/6*e**3*e1*l*v + 2/3*e**3*e1*u*v - 1/6*e**3*e1*u*x*y - 1/6*e**3*e1*v1 - 1/12*e**3*e2*v + 1/6*e**3*c*l*u - 1/12*e**3*c*u**2 + 1/12*e**3*c*u1 + 1/6*e**3*c1*u + 1/12*e**3*l*u**3*y - 1/6*e**3*l*u*v*x - 1/6*e**3*l*u*y*I + 7/48*e**3*u**4*y + 7/144*e**3*u**3*y1 + 1/8*e**3*u**2*u1*y + 1/12*e**3*u**2*v*x - 1/12*e**3*u**2*x**2*y + 1/12*e**3*u**2*y**3 - 13/12*e**3*u**2*y*I - 1/6*e**3*u**2*y*V - 1/12*e**3*u*v*x1 - 1/6*e**3*u*v1*x - 1/6*e**3*u*y*I1 - 1/12*e**3*u*y1*I - 1/12*e**3*u1*v*x - 1/12*e**3*u1*y*I - 1/4*e**2*e1**2*v + 1/2*e**2*e1*c*u + 3/8*e**2*e1*u**3*y - 1/2*e**2*e1*u*v*x - 1/2*e**2*e1*u*y*I + 1/4*e**2*c*u**2*x - 1/4*e**2*g*u**2*y + 1/4*e**2*d1*u**2 - 1/2*e**2*l*u*v*I + 1/8*e**2*u**4*v + 1/8*e**2*u**4*x*y + 1/8*e**2*u**3*v1 - 1/4*e**2*u**2*v*x**2 + 1/4*e**2*u**2*v*y**2 - 1/4*e**2*u**2*v*I - 1/4*e**2*u**2*x*y*I - 1/2*e**2*u*v*I1 - 1/2*e**2*u*v1*I - 1/4*e**2*u1*v*I - e*e1*u*v*I + 1/2*e*c*u**2*I - 1/64*e*u**6*y - 1/16*e*u**4*v*x + 1/8*e*u**4*y*I - 1/2*e*u**2*v*x*I - 1/2*e*u**2*y*K2 - 1/192*u**6*v - 1/6*u**2*v**3 - 1/2*u**2*v*K2

B3[3] = 43/192*tau**6*a*e + 5/192*tau**6*a*x - 5/192*tau**6*e*y - 1/64*tau**6*x*y - 7/8*tau**5*a**2*l + 21/32*tau**5*a**2*u + 3/32*tau**5*a*a1 - 3/8*tau**5*a*l*y + 37/64*tau**5*a*u*y + 11/192*tau**5*a*y1 + 3/8*tau**5*e**2*l - 5/32*tau**5*e**2*u + 5/32*tau**5*e*e1 - 1/8*tau**5*e*l*x + 21/64*tau**5*e*u*x - 1/192*tau**5*e*x1 - 1/16*tau**5*e1*x - 19/128*tau**5*u*x**2 + 19/128*tau**5*u*y**2 + 1/16*tau**5*u*I + 1/32*tau**5*u*V - 1/32*tau**5*I1 - 1/64*tau**4*k2*a*e - 11/3*tau**4*a**3*e + 83/64*tau**4*a**3*x - 33/8*tau**4*a**2*e*y - 9/2*tau**4*a**2*v + 45/16*tau**4*a**2*x*y - 43/6*tau**4*a*e**3 + 33/8*tau**4*a*e**2*x - 155/192*tau**4*a*e*l**2 - 1/16*tau**4*a*e*l*u + 25/192*tau**4*a*e*l1 - 27/32*tau**4*a*e*u**2 + 3/32*tau**4*a*e*u1 - 49/256*tau**4*a*e*x**2 - 49/256*tau**4*a*e*y**2 - 1/4*tau**4*a*e*I - 9/32*tau**4*a*e1*l + 5/4*tau**4*a*e1*u + 15/64*tau**4*a*e2 - 1/4*tau**4*a*g + 9/32*tau**4*a*l*u*x + 95/96*tau**4*a*u**2*x + 11/64*tau**4*a*u*x1 + 13/64*tau**4*a*u1*x - 7/24*tau**4*a*v*y - 11/32*tau**4*a*x**3 + 7/32*tau**4*a*x*y**2 + 5/6*tau**4*a*x*I + 1/8*tau**4*a*x*V + 7/32*tau**4*a1*e*l + 1/4*tau**4*a1*e*u - 1/32*tau**4*a1*e1 - 5/32*tau**4*a1*u*x - 1/64*tau**4*a2*e - 83/64*tau**4*e**3*y - tau**4*e**2*v + 17/16*tau**4*e**2*x*y - 1/4*tau**4*e*c - 33/32*tau**4*e*l*u*y + 49/96*tau**4*e*u**2*y + 13/64*tau**4*e*u*y1 + 11/64*tau**4*e*u1*y + 7/24*tau**4*e*v*x - 7/32*tau**4*e*x**2*y + 11/32*tau**4*e*y**3 + 5/6*tau**4*e*y*I + 1/8*tau**4*e*y*V + 17/32*tau**4*e1*u*y - 1/8*tau**4*c*x + 1/8*tau**4*g*y - 15/32*tau**4*l*u*v + 5/32*tau**4*u**2*v + 35/64*tau**4*u**2*x*y + 5/32*tau**4*u*v1 + 5/64*tau**4*u1*v + 7/32*tau**4*v*x**2 + 7/32*tau**4*v*y**2 + 1/4*tau**4*v*I - 1/8*tau**4*x*y*I - 1/32*tau**3*k2*a**2*u + 1/32*tau**3*k2*e**2*u + 113/24*tau**3*a**4*u - 13/24*tau**3*a**3*a1 - 31/96*tau**3*a**3*l*y + 1717/192*tau**3*a**3*u*y - 13/96*tau**3*a**3*y1 + 21/4*tau**3*a**2*a1*y - 7/2*tau**3*a**2*e**2*u - 71/8*tau**3*a**2*e*e1 - tau**3*a**2*e*l*x - 561/64*tau**3*a**2*e*u*x + 9/8*tau**3*a**2*e*x1 + 41/8*tau**3*a**2*e1*x - 5/32*tau**3*a**2*l**2*u + 21/16*tau**3*a**2*l*u**2 + 1/4*tau**3*a**2*l*u1 + 7/8*tau**3*a**2*l*x**2 + 3/8*tau**3*a**2*l*y**2 + 1/32*tau**3*a**2*l1*u - 67/96*tau**3*a**2*u**3 - 13/32*tau**3*a**2*u*u1 + 1993/384*tau**3*a**2*u*x**2 - 2087/384*tau**3*a**2*u*y**2 + 59/4*tau**3*a**2*u*I + 3/2*tau**3*a**2*u*V - 1/48*tau**3*a**2*u2 - 3/4*tau**3*a**2*x*x1 + 3/8*tau**3*a**2*y*y1 + 11/2*tau**3*a**2*I1 + 1/2*tau**3*a**2*V1 + 85/8*tau**3*a*a1*e**2 + 7/16*tau**3*a*a1*e*x + tau**3*a*a1*l*u + 7/16*tau**3*a*a1*u**2 + 1/16*tau**3*a*a1*u1 - 17/16*tau**3*a*a1*x**2 + 9/16*tau**3*a*a1*y**2 + 9/2*tau**3*a*a1*I + 1/2*tau**3*a*a1*V - 1/16*tau**3*a*a2*u - tau**3*a*e**2*l*y - 1185/64*tau**3*a*e**2*u*y + 3/2*tau**3*a*e**2*y1 + 7/16*tau**3*a*e*e1*y - 3*tau**3*a*e*u*v - 3/4*tau**3*a*e*v1 + 1/24*tau**3*a*e*x*y1 - 1/24*tau**3*a*e*x1*y - 3/4*tau**3*a*e1*v + 3/8*tau**3*a*e1*x*y - 2*tau**3*a*c*u - 1/2*tau**3*a*c1 - tau**3*a*l*u**2*y - 1/2*tau**3*a*l*v*x + 1/2*tau**3*a*l*y*I - 19/96*tau**3*a*u**3*y + 35/96*tau**3*a*u**2*y1 + 1/2*tau**3*a*u*u1*y + 3/16*tau**3*a*u*v*x + 49/32*tau**3*a*u*x**2*y - 7/32*tau**3*a*u*y**3 - 21/8*tau**3*a*u*y*I - 1/8*tau**3*a*u*y*V + 5/48*tau**3*a*v*x1 + 3/8*tau**3*a*v1*x + 3/8*tau**3*a*y*I1 + 1/12*tau**3*a*y1*I - 1/16*tau**3*a1**2*u + 2*tau**3*a1*e**2*y - 3/4*tau**3*a1*e*v - 3/8*tau**3*a1*e*x*y - 1/2*tau**3*a1*c + 9/16*tau**3*a1*u**2*y + 1/2*tau**3*a1*v*x - 1/8*tau**3*a1*y*I - 25/24*tau**3*e**4*u - 25/24*tau**3*e**3*e1 - 31/96*tau**3*e**3*l*x - 155/192*tau**3*e**3*u*x + 23/96*tau**3*e**3*x1 + 17/8*tau**3*e**2*e1*x + 5/32*tau**3*e**2*l**2*u - 13/16*tau**3*e**2*l*u**2 - 1/4*tau**3*e**2*l*u1 - 3/8*tau**3*e**2*l*x**2 - 7/8*tau**3*e**2*l*y**2 - 1/32*tau**3*e**2*l1*u + 67/96*tau**3*e**2*u**3 + 21/32*tau**3*e**2*u*u1 + 839/384*tau**3*e**2*u*x**2 - 745/384*tau**3*e**2*u*y**2 + 2*tau**3*e**2*u*I + 1/48*tau**3*e**2*u2 - 1/8*tau**3*e**2*x*x1 + 1/2*tau**3*e**2*y*y1 + 1/2*tau**3*e**2*I1 - tau**3*e*e1*l*u + 9/16*tau**3*e*e1*u**2 + 3/16*tau**3*e*e1*u1 - 9/16*tau**3*e*e1*x**2 + 17/16*tau**3*e*e1*y**2 + tau**3*e*e1*I + 5/16*tau**3*e*e2*u - 5/4*tau**3*e*l*u**2*x - 1/2*tau**3*e*l*v*y - 1/2*tau**3*e*l*x*I + 29/96*tau**3*e*u**3*x + 47/96*tau**3*e*u**2*x1 + 5/8*tau**3*e*u*u1*x + 3/16*tau**3*e*u*v*y - 7/32*tau**3*e*u*x**3 + 49/32*tau**3*e*u*x*y**2 + 9/8*tau**3*e*u*x*I + 1/8*tau**3*e*u*x*V + 5/48*tau**3*e*v*y1 + 3/8*tau**3*e*v1*y - 3/8*tau**3*e*x*I1 - 1/12*tau**3*e*x1*I + 5/16*tau**3*e1**2*u + 11/16*tau**3*e1*u**2*x + 1/2*tau**3*e1*v*y - 3/8*tau**3*e1*x*I + 1/8*tau**3*c*u*y + 1/8*tau**3*g*u*x - 3/8*tau**3*l*u**2*I + 25/64*tau**3*u**3*x**2 - 25/64*tau**3*u**3*y**2 + 1/12*tau**3*u**3*I - 5/48*tau**3*u**3*V + 5/16*tau**3*u**2*I1 + 3/16*tau**3*u*u1*I - 1/2*tau**3*u*v**2 - 1/16*tau**3*u*x**2*I + 7/16*tau**3*u*y**2*I - tau**3*u*K2 - 1/4*tau**3*v*v1 - 1/4*tau**3*K21 - 1/48*tau**2*k2*a**3*x + 3/32*tau**2*k2*a*e*u**2 + 1/48*tau**2*k2*e**3*y - 477/40*tau**2*a**5*e + 1973/960*tau**2*a**5*x + 137/64*tau**2*a**4*e*y - 127/16*tau**2*a**4*v - 335/576*tau**2*a**4*x*y + 551/12*tau**2*a**3*e**3 + 1/32*tau**2*a**3*e**2*x + 2/3*tau**2*a**3*e*l**2 + 7/4*tau**2*a**3*e*l*u - 1/3*tau**2*a**3*e*l1 + 5/6*tau**2*a**3*e*u**2 + 3/8*tau**2*a**3*e*u1 - 359/144*tau**2*a**3*e*x**2 + 359/144*tau**2*a**3*e*y**2 - 73*tau**2*a**3*e*I - 16/3*tau**2*a**3*e*J - 35/2*tau**2*a**3*e*V - 3/4*tau**2*a**3*e1*l + 5*tau**2*a**3*e1*u - 1/24*tau**2*a**3*e2 - 7/2*tau**2*a**3*g - 5/24*tau**2*a**3*l**2*x - 49/96*tau**2*a**3*l*u*x + 5/48*tau**2*a**3*l*x1 + 1/24*tau**2*a**3*l1*x + 185/64*tau**2*a**3*u**2*x - 9/32*tau**2*a**3*u*x1 - 11/24*tau**2*a**3*u1*x + 149/48*tau**2*a**3*v*y + 31/96*tau**2*a**3*x**3 - 49/96*tau**2*a**3*x*y**2 + 359/48*tau**2*a**3*x*I + 1/3*tau**2*a**3*x*J + 11/6*tau**2*a**3*x*V - 5/192*tau**2*a**3*x2 - 1/4*tau**2*a**2*a1*e*l - 5*tau**2*a**2*a1*e*u + 17/4*tau**2*a**2*a1*e1 + 5/8*tau**2*a**2*a1*l*x + 9/2*tau**2*a**2*a1*u*x - 1/2*tau**2*a**2*a1*x1 + 7/8*tau**2*a**2*a2*e - 11/16*tau**2*a**2*a2*x - 1/32*tau**2*a**2*e**3*y + 601/8*tau**2*a**2*e**2*v + 335/96*tau**2*a**2*e**2*x*y + 18*tau**2*a**2*e*c + 35/32*tau**2*a**2*e*l*u*y - 27/16*tau**2*a**2*e*u**2*y - 17/32*tau**2*a**2*e*u*y1 - 1/16*tau**2*a**2*e*u1*y - 43/16*tau**2*a**2*e*v*x - 3/2*tau**2*a**2*e*x**2*y + tau**2*a**2*e*y**3 + 73/16*tau**2*a**2*e*y*I + 1/4*tau**2*a**2*e1*l*y - 6*tau**2*a**2*e1*u*y + 1/4*tau**2*a**2*e1*y1 + 3/8*tau**2*a**2*e2*y - 11/4*tau**2*a**2*c*x + 7/4*tau**2*a**2*g*y - 7/2*tau**2*a**2*d1 + 11/2*tau**2*a**2*d2 + 3*tau**2*a**2*l*u*v - 5/2*tau**2*a**2*l*u*x*y + 3/8*tau**2*a**2*l*v1 - 5/2*tau**2*a**2*u**2*v - 33/8*tau**2*a**2*u**2*x*y - 17/4*tau**2*a**2*u*v1 + 3/2*tau**2*a**2*u*x*y1 + 11/8*tau**2*a**2*u*x1*y + 5/4*tau**2*a**2*u1*x*y - 11/8*tau**2*a**2*v*x**2 + 11/8*tau**2*a**2*v*y**2 + 27/4*tau**2*a**2*v*I + 3/16*tau**2*a**2*v2 + 1/4*tau**2*a**2*x**3*y - 1/4*tau**2*a**2*x*y**3 - tau**2*a**2*x*y*I + 1/2*tau**2*a*a1**2*e - tau**2*a*a1**2*x + 3/8*tau**2*a*a1*e*l*y - 3/8*tau**2*a*a1*e*u*y - 3/16*tau**2*a*a1*e*y1 + 1/2*tau**2*a*a1*e1*y - tau**2*a*a1*u*v + 33/8*tau**2*a*a1*u*x*y + 1/4*tau**2*a*a1*v1 - 5/16*tau**2*a*a2*e*y - 757/40*tau**2*a*e**5 - 137/64*tau**2*a*e**4*x + 2/3*tau**2*a*e**3*l**2 + 17/4*tau**2*a*e**3*l*u - 1/3*tau**2*a*e**3*l1 - 25/6*tau**2*a*e**3*u**2 + 5/8*tau**2*a*e**3*u1 + 359/144*tau**2*a*e**3*x**2 - 359/144*tau**2*a*e**3*y**2 + 72*tau**2*a*e**3*I + 16/3*tau**2*a*e**3*J + 35/2*tau**2*a*e**3*V + 1/4*tau**2*a*e**2*e1*l - 25/2*tau**2*a*e**2*e1*u + 9/8*tau**2*a*e**2*e2 + 25*tau**2*a*e**2*g - 19/32*tau**2*a*e**2*l*u*x - 21/16*tau**2*a*e**2*u**2*x + 25/32*tau**2*a*e**2*u*x1 + 5/16*tau**2*a*e**2*u1*x + 43/16*tau**2*a*e**2*v*y - tau**2*a*e**2*x**3 + 3/2*tau**2*a*e**2*x*y**2 + 73/16*tau**2*a*e**2*x*I + 1/2*tau**2*a*e*e1**2 - 3/8*tau**2*a*e*e1*l*x + 3/8*tau**2*a*e*e1*u*x + 3/16*tau**2*a*e*e1*x1 + 5/16*tau**2*a*e*e2*x + 25/32*tau**2*a*e*l**2*u**2 - 1/4*tau**2*a*e*l*u**3 - 15/16*tau**2*a*e*l*u*u1 - 15/8*tau**2*a*e*l*u*x**2 - 15/8*tau**2*a*e*l*u*y**2 - 5/32*tau**2*a*e*l1*u**2 + 81/64*tau**2*a*e*u**4 + 13/8*tau**2*a*e*u**2*u1 + 243/128*tau**2*a*e*u**2*x**2 + 243/128*tau**2*a*e*u**2*y**2 - 1/4*tau**2*a*e*u**2*I + 5/16*tau**2*a*e*u*u2 + 27/16*tau**2*a*e*u*x*x1 + 27/16*tau**2*a*e*u*y*y1 + 15/64*tau**2*a*e*u1**2 + 15/16*tau**2*a*e*u1*x**2 + 15/16*tau**2*a*e*u1*y**2 + 21*tau**2*a*e*v**2 + 2*tau**2*a*e*v*x*y + 1/2*tau**2*a*e*x**4 - 1/2*tau**2*a*e*x**2*y**2 - 17/4*tau**2*a*e*x**2*I - 1/2*tau**2*a*e*x**2*V + 1/2*tau**2*a*e*y**4 + 17/4*tau**2*a*e*y**2*I + 1/2*tau**2*a*e*y**2*V + 7*tau**2*a*e*K1 + 33*tau**2*a*e*K2 + 1/2*tau**2*a*e*K0 + 3/8*tau**2*a*e1**2*x - 3/16*tau**2*a*e1*l*u**2 + 1/4*tau**2*a*e1*l*I - 1/4*tau**2*a*e1*u**3 + 15/16*tau**2*a*e1*u*u1 + 39/16*tau**2*a*e1*u*x**2 + 13/16*tau**2*a*e1*u*y**2 - 11/4*tau**2*a*e1*u*I - 1/4*tau**2*a*e1*u*V + 1/4*tau**2*a*e1*I1 + 7/32*tau**2*a*e2*u**2 + 1/8*tau**2*a*e2*I - 1/2*tau**2*a*g*x**2 + 1/2*tau**2*a*g*y**2 + 13/2*tau**2*a*g*I + 1/2*tau**2*a*g*V - 1/4*tau**2*a*g1*u + 1/2*tau**2*a*d2*y + 1/2*tau**2*a*r2 + 3/16*tau**2*a*l*u**3*x - 3/4*tau**2*a*l*u*v*y - tau**2*a*l*u*x*I - 57/64*tau**2*a*u**4*x + 7/96*tau**2*a*u**3*x1 + 23/32*tau**2*a*u**2*u1*x - 5/16*tau**2*a*u**2*v*y + 15/8*tau**2*a*u**2*x**3 - 3/2*tau**2*a*u**2*x*y**2 + 1/4*tau**2*a*u**2*x*I - 1/2*tau**2*a*u**2*x*V + 5/16*tau**2*a*u*v*y1 + 1/8*tau**2*a*u*v1*y + 3/2*tau**2*a*u*x*I1 + 1/2*tau**2*a*u*x1*I + 3/8*tau**2*a*u1*v*y + 1/2*tau**2*a*u1*x*I - 1/2*tau**2*a*v**2*x - 1/2*tau**2*a*v*x**2*y + 1/2*tau**2*a*v*y**3 + 5*tau**2*a*v*y*I + 1/2*tau**2*a*v*y*V + 1/2*tau**2*a*x**3*I - 1/2*tau**2*a*x*y**2*I - 1/2*tau**2*a*x*K1 - 4*tau**2*a*x*K2 - 3/8*tau**2*a1**2*e*y - 1/4*tau**2*a1*e**3*l - 3/2*tau**2*a1*e**3*u + 5/4*tau**2*a1*e**2*e1 + 3*tau**2*a1*e**2*u*x - 1/8*tau**2*a1*e**2*x1 - 1/2*tau**2*a1*e*e1*x - 11/16*tau**2*a1*e*l*u**2 - 1/4*tau**2*a1*e*l*I + 3/4*tau**2*a1*e*u**3 + 15/16*tau**2*a1*e*u*u1 + 13/16*tau**2*a1*e*u*x**2 + 39/16*tau**2*a1*e*u*y**2 + 7/4*tau**2*a1*e*u*I + 1/4*tau**2*a1*e*u*V - 1/4*tau**2*a1*e*I1 + 11/16*tau**2*a1*e1*u**2 - 1/4*tau**2*a1*e1*I + 1/4*tau**2*a1*g*u + 7/16*tau**2*a1*u**3*x + 1/2*tau**2*a1*u*v*y + 3/4*tau**2*a1*u*x*I + 5/24*tau**2*a2*e**3 - 1/4*tau**2*a2*e**2*x + 15/32*tau**2*a2*e*u**2 - 1/8*tau**2*a2*e*I - 1973/960*tau**2*e**5*y + 41/16*tau**2*e**4*v - 335/576*tau**2*e**4*x*y + 7/2*tau**2*e**3*c + 5/24*tau**2*e**3*l**2*y + 1/96*tau**2*e**3*l*u*y - 5/48*tau**2*e**3*l*y1 - 1/24*tau**2*e**3*l1*y + 7/64*tau**2*e**3*u**2*y + 1/32*tau**2*e**3*u*y1 + 5/24*tau**2*e**3*u1*y - 149/48*tau**2*e**3*v*x + 49/96*tau**2*e**3*x**2*y - 31/96*tau**2*e**3*y**3 + 359/48*tau**2*e**3*y*I + 1/3*tau**2*e**3*y*J + 11/6*tau**2*e**3*y*V + 5/192*tau**2*e**3*y2 - 7/8*tau**2*e**2*e1*l*y - 3/2*tau**2*e**2*e1*u*y + 3/8*tau**2*e**2*e1*y1 + 9/16*tau**2*e**2*e2*y - 7/4*tau**2*e**2*c*x + 11/4*tau**2*e**2*g*y - 2*tau**2*e**2*d1 + tau**2*e**2*l*u*v - 2*tau**2*e**2*l*u*x*y + 1/8*tau**2*e**2*l*v1 - 1/2*tau**2*e**2*u**2*v - 17/8*tau**2*e**2*u**2*x*y - 3/4*tau**2*e**2*u*v1 + tau**2*e**2*u*x*y1 + 9/8*tau**2*e**2*u*x1*y + tau**2*e**2*u1*x*y + 11/8*tau**2*e**2*v*x**2 - 11/8*tau**2*e**2*v*y**2 - 21/4*tau**2*e**2*v*I + 1/16*tau**2*e**2*v2 - 1/4*tau**2*e**2*x**3*y + 1/4*tau**2*e**2*x*y**3 + tau**2*e**2*x*y*I + tau**2*e*e1**2*y + 29/8*tau**2*e*e1*u*x*y + 1/4*tau**2*e*e1*v1 + 1/2*tau**2*e*c*x**2 - 1/2*tau**2*e*c*y**2 - 11/2*tau**2*e*c*I - 1/2*tau**2*e*c*V - 1/4*tau**2*e*c1*u + 1/2*tau**2*e*d1*x + 1/2*tau**2*e*r1 + 9/16*tau**2*e*l*u**3*y + 3/4*tau**2*e*l*u*v*x - tau**2*e*l*u*y*I - 39/64*tau**2*e*u**4*y - 43/96*tau**2*e*u**3*y1 - 35/32*tau**2*e*u**2*u1*y + 5/16*tau**2*e*u**2*v*x + 3/2*tau**2*e*u**2*x**2*y - 15/8*tau**2*e*u**2*y**3 + 3/4*tau**2*e*u**2*y*I - 1/2*tau**2*e*u**2*y*V - 5/16*tau**2*e*u*v*x1 - 1/8*tau**2*e*u*v1*x + 3/2*tau**2*e*u*y*I1 + 1/2*tau**2*e*u*y1*I - 3/8*tau**2*e*u1*v*x + 1/2*tau**2*e*u1*y*I + 1/2*tau**2*e*v**2*y - 1/2*tau**2*e*v*x**3 + 1/2*tau**2*e*v*x*y**2 + 5*tau**2*e*v*x*I + 1/2*tau**2*e*v*x*V - 1/2*tau**2*e*x**2*y*I + 1/2*tau**2*e*y**3*I + 1/2*tau**2*e*y*K1 + 4*tau**2*e*y*K2 + 1/4*tau**2*e1*c*u - 13/16*tau**2*e1*u**3*y - 1/2*tau**2*e1*u*v*x + 5/4*tau**2*e1*u*y*I - 1/2*tau**2*c*g + 1/2*tau**2*c*u**2*x - 1/2*tau**2*c*v*y + 1/2*tau**2*c*x*I - 1/2*tau**2*g*u**2*y + 1/2*tau**2*g*v*x + 1/2*tau**2*g*y*I + 1/2*tau**2*d1*I + 5/16*tau**2*l*u**3*v - 5/16*tau**2*u**4*v - 35/64*tau**2*u**4*x*y - 5/16*tau**2*u**3*v1 - 15/32*tau**2*u**2*u1*v - 5/16*tau**2*u**2*v*x**2 - 5/16*tau**2*u**2*v*y**2 + 1/4*tau**2*u**2*x*y*I + 1/4*tau**2*u*v1*I + 11/6*tau**2*v**3 - 1/2*tau**2*v*x**2*I + 1/2*tau**2*v*y**2*I + 1/2*tau**2*v*K1 + 9/2*tau**2*v*K2 - 1/2*tau**2*x*y*K2 - 1/24*tau*k2*a**4*u - 1/24*tau*k2*a**3*a1 + 1/24*tau*k2*a**3*u*y + 1/8*tau*k2*a**2*e*e1 + 1/4*tau*k2*a**2*e*u*x + 1/32*tau*k2*a**2*u**3 - 1/8*tau*k2*a*a1*e**2 + 1/4*tau*k2*a*e**2*u*y + 1/24*tau*k2*e**4*u + 1/24*tau*k2*e**3*e1 + 1/24*tau*k2*e**3*u*x - 1/32*tau*k2*e**2*u**3 - 1/160*tau*a**5*l*y - 293/120*tau*a**5*u*y + 89/480*tau*a**5*y1 + 89/48*tau*a**4*a1*y - 1/32*tau*a**4*e*l*x + 5/8*tau*a**4*e*u*x - 13/32*tau*a**4*e*x1 - 13/16*tau*a**4*e1*x - 1/24*tau*a**4*l**2*u - 1/6*tau*a**4*l*u**2 + 1/12*tau*a**4*l*u1 + 1/96*tau*a**4*l*x**2 - 1/96*tau*a**4*l*y**2 + 1/24*tau*a**4*l1*u - 17/6*tau*a**4*u**3 + 1/4*tau*a**4*u*u1 - 7/32*tau*a**4*u*x**2 + 19/96*tau*a**4*u*y**2 - 1/24*tau*a**4*u2 + 95/576*tau*a**4*x*x1 - 95/576*tau*a**4*y*y1 - 13/4*tau*a**3*a1*e*x - 1/24*tau*a**3*a1*l**2 + 11/12*tau*a**3*a1*l*u + 1/24*tau*a**3*a1*l1 - 2/3*tau*a**3*a1*u**2 - 5/8*tau*a**3*a1*u1 + 21/32*tau*a**3*a1*x**2 - 65/96*tau*a**3*a1*y**2 + 1/12*tau*a**3*a2*l - 3/4*tau*a**3*a2*u - 1/24*tau*a**3*a3 + 1/16*tau*a**3*e**2*l*y + 11/4*tau*a**3*e**2*u*y + 5/16*tau*a**3*e**2*y1 + 5/4*tau*a**3*e*e1*y - 1/6*tau*a**3*e*l*x*y + 19/6*tau*a**3*e*u*x*y - 23/72*tau*a**3*e*x*y1 - 23/72*tau*a**3*e*x1*y - 2/3*tau*a**3*e1*x*y + 1/48*tau*a**3*l**2*u*y - 63/32*tau*a**3*l*u**2*y - 3/16*tau*a**3*l*u*y1 - 1/8*tau*a**3*l*u1*y - 1/24*tau*a**3*l*v*x - 1/24*tau*a**3*l*y*I - 5/48*tau*a**3*l1*u*y - 61/48*tau*a**3*u**3*y + 81/32*tau*a**3*u**2*y1 + 167/48*tau*a**3*u*u1*y + 17/6*tau*a**3*u*v*x - 47/192*tau*a**3*u*x**2*y + 49/192*tau*a**3*u*y**3 - 47/6*tau*a**3*u*y*I - 2/3*tau*a**3*u*y*J - 13/6*tau*a**3*u*y*V + 19/192*tau*a**3*u*y2 + 5/48*tau*a**3*u1*y1 + 1/48*tau*a**3*u2*y - 3/8*tau*a**3*v*x1 - 3/4*tau*a**3*v1*x + 1/12*tau*a**3*x**2*y1 + 1/6*tau*a**3*x*x1*y - 1/4*tau*a**3*y**2*y1 + 19/12*tau*a**3*y*I1 + 1/3*tau*a**3*y*V1 + 19/24*tau*a**3*y1*I + 1/6*tau*a**3*y1*V + 1/4*tau*a**2*a1**2*l - 9/4*tau*a**2*a1**2*u - 3/8*tau*a**2*a1*a2 + 15/8*tau*a**2*a1*e**2*y - 2*tau*a**2*a1*e*x*y - 5/4*tau*a**2*a1*l*u*y + 87/16*tau*a**2*a1*u**2*y + 11/8*tau*a**2*a1*u*y1 + 13/16*tau*a**2*a1*u1*y - 9/4*tau*a**2*a1*v*x + 1/2*tau*a**2*a1*x**2*y - 1/2*tau*a**2*a1*y**3 + 19/4*tau*a**2*a1*y*I + tau*a**2*a1*y*V + 21/16*tau*a**2*a2*u*y + 1/16*tau*a**2*e**3*l*x + 11/4*tau*a**2*e**3*u*x + 5/16*tau*a**2*e**3*x1 + 15/8*tau*a**2*e**2*e1*x + 1/4*tau*a**2*e**2*l*u**2 - 1/16*tau*a**2*e**2*l*x**2 + 1/16*tau*a**2*e**2*l*y**2 + 9/4*tau*a**2*e**2*u**3 - 3/8*tau*a**2*e**2*u*u1 + 5/4*tau*a**2*e**2*u*x**2 - 5/4*tau*a**2*e**2*u*y**2 - 95/96*tau*a**2*e**2*x*x1 + 95/96*tau*a**2*e**2*y*y1 + 1/8*tau*a**2*e*e1*l**2 + 3/4*tau*a**2*e*e1*l*u - 1/8*tau*a**2*e*e1*l1 + 3/2*tau*a**2*e*e1*u**2 - 3/8*tau*a**2*e*e1*u1 - 63/32*tau*a**2*e*e1*x**2 + 65/32*tau*a**2*e*e1*y**2 - 1/4*tau*a**2*e*e2*l - 3/4*tau*a**2*e*e2*u + 1/8*tau*a**2*e*e3 + 5/16*tau*a**2*e*l**2*u*x + 1/4*tau*a**2*e*l*u**2*x - 9/16*tau*a**2*e*l*u*x1 - 3/8*tau*a**2*e*l*u1*x + 1/8*tau*a**2*e*l*v*y - 1/8*tau*a**2*e*l*x*I - 1/16*tau*a**2*e*l1*u*x + 9/2*tau*a**2*e*u**3*x + 3/16*tau*a**2*e*u**2*x1 + tau*a**2*e*u*u1*x + 2*tau*a**2*e*u*v*y - 43/64*tau*a**2*e*u*x**3 + 53/64*tau*a**2*e*u*x*y**2 + 7/2*tau*a**2*e*u*x*I + 29/64*tau*a**2*e*u*x2 + 5/8*tau*a**2*e*u1*x1 + 5/16*tau*a**2*e*u2*x - 3/8*tau*a**2*e*v*y1 - 3/4*tau*a**2*e*v1*y + 3/4*tau*a**2*e*x**2*x1 - 1/2*tau*a**2*e*x*y*y1 - 5/4*tau*a**2*e*x*I1 - 1/4*tau*a**2*e*x1*y**2 - 5/8*tau*a**2*e*x1*I - 1/4*tau*a**2*e1**2*l - 3/4*tau*a**2*e1**2*u + 3/8*tau*a**2*e1*e2 - tau*a**2*e1*l*u*x + 5/16*tau*a**2*e1*u**2*x + 7/4*tau*a**2*e1*u*x1 + 23/16*tau*a**2*e1*u1*x - 3/4*tau*a**2*e1*v*y + 1/2*tau*a**2*e1*x**3 - 1/2*tau*a**2*e1*x*y**2 - 5/4*tau*a**2*e1*x*I + 29/16*tau*a**2*e2*u*x + 13/4*tau*a**2*c*u*y - 1/4*tau*a**2*c*y1 - 1/2*tau*a**2*c1*y + 5/4*tau*a**2*g*u*x - 1/4*tau*a**2*g*x1 - 1/2*tau*a**2*g1*x - 7/96*tau*a**2*l**2*u**3 + 3/16*tau*a**2*l*u**4 + 7/16*tau*a**2*l*u**2*u1 - 13/16*tau*a**2*l*u**2*x**2 + 19/16*tau*a**2*l*u**2*y**2 - 2*tau*a**2*l*u**2*I - 3/4*tau*a**2*l*u*I1 + 17/96*tau*a**2*l1*u**3 - 1/4*tau*a**2*u**5 - 1/32*tau*a**2*u**3*u1 + 37/128*tau*a**2*u**3*x**2 - 43/128*tau*a**2*u**3*y**2 - 19/4*tau*a**2*u**3*I - 3/2*tau*a**2*u**3*V + 49/16*tau*a**2*u**2*x*x1 - 37/16*tau*a**2*u**2*y*y1 + 1/4*tau*a**2*u**2*I1 - 1/2*tau*a**2*u**2*V1 + 3/64*tau*a**2*u*u1**2 + 81/32*tau*a**2*u*u1*x**2 - 39/32*tau*a**2*u*u1*y**2 + 3*tau*a**2*u*u1*I + tau*a**2*u*v*x*y + 1/2*tau*a**2*u*x**4 - 1/2*tau*a**2*u*x**2*y**2 + 1/2*tau*a**2*u*x**2*I + 1/2*tau*a**2*u*y**4 - 1/2*tau*a**2*u*y**2*I + 3/4*tau*a**2*u*I2 + 3/8*tau*a**2*u1*I1 - 1/4*tau*a**2*v*x*y1 - 1/4*tau*a**2*v*x1*y - 1/2*tau*a**2*v1*x*y + 1/2*tau*a**2*x**2*I1 + 1/2*tau*a**2*x*x1*I - 1/2*tau*a**2*y**2*I1 - 1/2*tau*a**2*y*y1*I - 1/4*tau*a*a1**3 + 19/8*tau*a*a1**2*u*y + 5/4*tau*a*a1*e**3*x - 1/8*tau*a*a1*e**2*l**2 - 5/4*tau*a*a1*e**2*l*u + 1/8*tau*a*a1*e**2*l1 - 7/4*tau*a*a1*e**2*u**2 + 5/8*tau*a*a1*e**2*u1 - 65/32*tau*a*a1*e**2*x**2 + 63/32*tau*a*a1*e**2*y**2 + tau*a*a1*e*e1*u + 1/4*tau*a*a1*e*e2 - 3/4*tau*a*a1*e*l*u*x + 35/16*tau*a*a1*e*u**2*x + 7/4*tau*a*a1*e*u*x1 + 3/2*tau*a*a1*e*u1*x - 3/2*tau*a*a1*e*v*y + tau*a*a1*e*x**3 - tau*a*a1*e*x*y**2 - 5/2*tau*a*a1*e*x*I + 1/4*tau*a*a1*e1**2 + 5*tau*a*a1*e1*u*x - tau*a*a1*c*y - tau*a*a1*g*x + 1/4*tau*a*a1*l*u**3 - 1/2*tau*a*a1*l*u*I - 21/32*tau*a*a1*u**4 + 5/16*tau*a*a1*u**2*u1 + 71/16*tau*a*a1*u**2*x**2 - 31/16*tau*a*a1*u**2*y**2 + 2*tau*a*a1*u**2*I - 1/2*tau*a*a1*u**2*V + 2*tau*a*a1*u*I1 + 1/4*tau*a*a1*u1*I - tau*a*a1*v*x*y + tau*a*a1*x**2*I - tau*a*a1*y**2*I + 1/4*tau*a*a2*e**2*l + 5/4*tau*a*a2*e**2*u - 1/4*tau*a*a2*e*e1 + 9/8*tau*a*a2*e*u*x + 1/16*tau*a*a2*u**3 + 1/2*tau*a*a2*u*I - 1/8*tau*a*a3*e**2 - 1/32*tau*a*e**4*l*y + 5/8*tau*a*e**4*u*y - 13/32*tau*a*e**4*y1 - 13/4*tau*a*e**3*e1*y + 1/6*tau*a*e**3*l*x*y - 19/6*tau*a*e**3*u*x*y + 23/72*tau*a*e**3*x*y1 + 23/72*tau*a*e**3*x1*y + 2*tau*a*e**2*e1*x*y + 5/16*tau*a*e**2*l**2*u*y + 7/4*tau*a*e**2*l*u**2*y - 9/16*tau*a*e**2*l*u*y1 - 3/8*tau*a*e**2*l*u1*y + 1/8*tau*a*e**2*l*v*x + 1/8*tau*a*e**2*l*y*I - 1/16*tau*a*e**2*l1*u*y + 27/4*tau*a*e**2*u**3*y - 27/16*tau*a*e**2*u**2*y1 - 5/4*tau*a*e**2*u*u1*y + 2*tau*a*e**2*u*v*x + 53/64*tau*a*e**2*u*x**2*y - 43/64*tau*a*e**2*u*y**3 - 7/2*tau*a*e**2*u*y*I + 29/64*tau*a*e**2*u*y2 + 5/8*tau*a*e**2*u1*y1 + 5/16*tau*a*e**2*u2*y - 3/8*tau*a*e**2*v*x1 - 3/4*tau*a*e**2*v1*x - 1/4*tau*a*e**2*x**2*y1 - 1/2*tau*a*e**2*x*x1*y + 3/4*tau*a*e**2*y**2*y1 + 5/4*tau*a*e**2*y*I1 + 5/8*tau*a*e**2*y1*I - 3/4*tau*a*e*e1*l*u*y - 13/16*tau*a*e*e1*u**2*y + 7/4*tau*a*e*e1*u*y1 + 3/2*tau*a*e*e1*u1*y - 3/2*tau*a*e*e1*v*x - tau*a*e*e1*x**2*y + tau*a*e*e1*y**3 + 5/2*tau*a*e*e1*y*I + 9/8*tau*a*e*e2*u*y + 3*tau*a*e*u**3*v + 3/4*tau*a*e*u**2*v1 - 1/8*tau*a*e*u**2*x*y1 + 1/8*tau*a*e*u**2*x1*y - tau*a*e*u*v*x**2 + tau*a*e*u*v*y**2 - tau*a*e*u*x**3*y + tau*a*e*u*x*y**3 + 5*tau*a*e*u*x*y*I + tau*a*e*u*x*y*V - tau*a*e*v*x*x1 + tau*a*e*v*y*y1 - tau*a*e*v1*x**2 + tau*a*e*v1*y**2 - tau*a*e*x*y*I1 - 1/2*tau*a*e*x*y1*I - 1/2*tau*a*e*x1*y*I + 9/8*tau*a*e1**2*u*y + 3/4*tau*a*e1*u**2*v - 13/8*tau*a*e1*u**2*x*y - tau*a*e1*v*x**2 + tau*a*e1*v*y**2 - tau*a*e1*x*y*I + 2*tau*a*c*u**3 + 1/2*tau*a*c1*u**2 + tau*a*g*u*x*y + tau*a*d2*u*x - 1/8*tau*a*l*u**4*y + 3/4*tau*a*l*u**2*y*I - 13/192*tau*a*u**5*y - 15/64*tau*a*u**4*y1 - 1/2*tau*a*u**3*u1*y - 71/48*tau*a*u**3*v*x - 49/32*tau*a*u**3*x**2*y + 7/32*tau*a*u**3*y**3 + 1/6*tau*a*u**3*y*I + 1/8*tau*a*u**3*y*V - 5/16*tau*a*u**2*v*x1 - 11/8*tau*a*u**2*v1*x - 5/8*tau*a*u**2*y*I1 - 5/8*tau*a*u**2*y1*I - 3/4*tau*a*u*u1*v*x - 3/8*tau*a*u*u1*y*I + tau*a*u*v**2*y - tau*a*u*v*x**3 + tau*a*u*v*x*y**2 + 11/2*tau*a*u*v*x*I + tau*a*u*v*x*V - tau*a*u*x**2*y*I + tau*a*u*y**3*I + tau*a*u*y*K1 + 7/2*tau*a*u*y*K2 - tau*a*v*x*I1 - 1/2*tau*a*v*x1*I - tau*a*v1*x*I - tau*a*y*K21 - 1/2*tau*a*y1*K2 + 1/4*tau*a1**2*e**2*l + 5/4*tau*a1**2*e**2*u - 1/4*tau*a1**2*e*e1 + 9/8*tau*a1**2*e*u*x + 1/16*tau*a1**2*u**3 + 1/2*tau*a1**2*u*I - 3/8*tau*a1*a2*e**2 - 13/16*tau*a1*e**4*y + 2/3*tau*a1*e**3*x*y - 1/2*tau*a1*e**2*l*u*y - 9/16*tau*a1*e**2*u**2*y + 5/4*tau*a1*e**2*u*y1 + 19/16*tau*a1*e**2*u1*y - 3/4*tau*a1*e**2*v*x - 1/2*tau*a1*e**2*x**2*y + 1/2*tau*a1*e**2*y**3 + 5/4*tau*a1*e**2*y*I + 4*tau*a1*e*e1*u*y + 3/4*tau*a1*e*u**2*v + 13/8*tau*a1*e*u**2*x*y - tau*a1*e*v*x**2 + tau*a1*e*v*y**2 - tau*a1*e*x*y*I + 1/2*tau*a1*c*u**2 - 5/16*tau*a1*u**4*y - 1/2*tau*a1*u**2*v*x + 3/8*tau*a1*u**2*y*I - tau*a1*v*x*I - tau*a1*y*K2 + 21/16*tau*a2*e**2*u*y - 1/160*tau*e**5*l*x - 293/120*tau*e**5*u*x + 89/480*tau*e**5*x1 + 89/48*tau*e**4*e1*x + 1/24*tau*e**4*l**2*u - 1/12*tau*e**4*l*u**2 - 1/12*tau*e**4*l*u1 + 1/96*tau*e**4*l*x**2 - 1/96*tau*e**4*l*y**2 - 1/24*tau*e**4*l1*u + 5/12*tau*e**4*u**3 + 1/8*tau*e**4*u*u1 - 19/96*tau*e**4*u*x**2 + 7/32*tau*e**4*u*y**2 + 1/24*tau*e**4*u2 + 95/576*tau*e**4*x*x1 - 95/576*tau*e**4*y*y1 + 1/24*tau*e**3*e1*l**2 - 5/12*tau*e**3*e1*l*u - 1/24*tau*e**3*e1*l1 + 3/4*tau*e**3*e1*u**2 + 3/8*tau*e**3*e1*u1 + 65/96*tau*e**3*e1*x**2 - 21/32*tau*e**3*e1*y**2 - 1/12*tau*e**3*e2*l + 1/4*tau*e**3*e2*u + 1/24*tau*e**3*e3 + 1/48*tau*e**3*l**2*u*x - 15/32*tau*e**3*l*u**2*x - 3/16*tau*e**3*l*u*x1 - 1/8*tau*e**3*l*u1*x - 1/24*tau*e**3*l*v*y + 1/24*tau*e**3*l*x*I - 5/48*tau*e**3*l1*u*x + 47/48*tau*e**3*u**3*x + 21/32*tau*e**3*u**2*x1 + 59/48*tau*e**3*u*u1*x + 17/6*tau*e**3*u*v*y + 49/192*tau*e**3*u*x**3 - 47/192*tau*e**3*u*x*y**2 + 47/6*tau*e**3*u*x*I + 2/3*tau*e**3*u*x*J + 13/6*tau*e**3*u*x*V + 19/192*tau*e**3*u*x2 + 5/48*tau*e**3*u1*x1 + 1/48*tau*e**3*u2*x - 3/8*tau*e**3*v*y1 - 3/4*tau*e**3*v1*y - 1/4*tau*e**3*x**2*x1 + 1/6*tau*e**3*x*y*y1 - 19/12*tau*e**3*x*I1 - 1/3*tau*e**3*x*V1 + 1/12*tau*e**3*x1*y**2 - 19/24*tau*e**3*x1*I - 1/6*tau*e**3*x1*V - 1/4*tau*e**2*e1**2*l + 3/4*tau*e**2*e1**2*u + 3/8*tau*e**2*e1*e2 - 3/4*tau*e**2*e1*l*u*x + 25/16*tau*e**2*e1*u**2*x + 7/8*tau*e**2*e1*u*x1 + 9/16*tau*e**2*e1*u1*x - 9/4*tau*e**2*e1*v*y - 1/2*tau*e**2*e1*x**3 + 1/2*tau*e**2*e1*x*y**2 - 19/4*tau*e**2*e1*x*I - tau*e**2*e1*x*V + 13/16*tau*e**2*e2*u*x + 5/4*tau*e**2*c*u*y - 1/4*tau*e**2*c*y1 - 1/2*tau*e**2*c1*y + 13/4*tau*e**2*g*u*x - 1/4*tau*e**2*g*x1 - 1/2*tau*e**2*g1*x + 7/96*tau*e**2*l**2*u**3 - 3/16*tau*e**2*l*u**4 - 7/16*tau*e**2*l*u**2*u1 - 11/16*tau*e**2*l*u**2*x**2 + 5/16*tau*e**2*l*u**2*y**2 - tau*e**2*l*u**2*I - 1/4*tau*e**2*l*u*I1 - 17/96*tau*e**2*l1*u**3 - 1/4*tau*e**2*u**5 - 7/32*tau*e**2*u**3*u1 + 139/128*tau*e**2*u**3*x**2 - 133/128*tau*e**2*u**3*y**2 + 3*tau*e**2*u**3*I + 17/16*tau*e**2*u**2*x*x1 - 29/16*tau*e**2*u**2*y*y1 + 7/4*tau*e**2*u**2*I1 - 3/64*tau*e**2*u*u1**2 + 15/32*tau*e**2*u*u1*x**2 - 57/32*tau*e**2*u*u1*y**2 + 3/2*tau*e**2*u*u1*I - tau*e**2*u*v*x*y - 1/2*tau*e**2*u*x**4 + 1/2*tau*e**2*u*x**2*y**2 - 1/2*tau*e**2*u*x**2*I - 1/2*tau*e**2*u*y**4 + 1/2*tau*e**2*u*y**2*I + 1/4*tau*e**2*u*I2 + 1/8*tau*e**2*u1*I1 + 1/4*tau*e**2*v*x*y1 + 1/4*tau*e**2*v*x1*y + 1/2*tau*e**2*v1*x*y - 1/2*tau*e**2*x**2*I1 - 1/2*tau*e**2*x*x1*I + 1/2*tau*e**2*y**2*I1 + 1/2*tau*e**2*y*y1*I + 1/4*tau*e*e1**3 + 11/8*tau*e*e1**2*u*x - tau*e*e1*c*y - tau*e*e1*g*x - 1/4*tau*e*e1*l*u**3 - 1/2*tau*e*e1*l*u*I - 19/32*tau*e*e1*u**4 - 9/16*tau*e*e1*u**2*u1 + 15/16*tau*e*e1*u**2*x**2 - 55/16*tau*e*e1*u**2*y**2 + 7/2*tau*e*e1*u**2*I + tau*e*e1*u*I1 + 1/4*tau*e*e1*u1*I + tau*e*e1*v*x*y - tau*e*e1*x**2*I + tau*e*e1*y**2*I - 5/16*tau*e*e2*u**3 + 1/2*tau*e*e2*u*I - tau*e*c*u*x*y - tau*e*d1*u*y - 1/8*tau*e*l*u**4*x - 3/4*tau*e*l*u**2*x*I - 61/192*tau*e*u**5*x - 19/64*tau*e*u**4*x1 - 5/8*tau*e*u**3*u1*x - 71/48*tau*e*u**3*v*y + 7/32*tau*e*u**3*x**3 - 49/32*tau*e*u**3*x*y**2 + 4/3*tau*e*u**3*x*I - 1/8*tau*e*u**3*x*V - 5/16*tau*e*u**2*v*y1 - 11/8*tau*e*u**2*v1*y + 5/8*tau*e*u**2*x*I1 + 5/8*tau*e*u**2*x1*I - 3/4*tau*e*u*u1*v*y + 3/8*tau*e*u*u1*x*I + tau*e*u*v**2*x + tau*e*u*v*x**2*y - tau*e*u*v*y**3 - 11/2*tau*e*u*v*y*I - tau*e*u*v*y*V - tau*e*u*x**3*I + tau*e*u*x*y**2*I + tau*e*u*x*K1 + 7/2*tau*e*u*x*K2 + tau*e*v*y*I1 + 1/2*tau*e*v*y1*I + tau*e*v1*y*I - tau*e*x*K21 - 1/2*tau*e*x1*K2 - 5/16*tau*e1**2*u**3 + 1/2*tau*e1**2*u*I - 3/8*tau*e1*u**4*x - 1/2*tau*e1*u**2*v*y + 1/8*tau*e1*u**2*x*I + tau*e1*v*y*I - tau*e1*x*K2 - 1/8*tau*c*u**3*y - tau*c*u*v*x - tau*c*u*y*I - 1/8*tau*g*u**3*x - tau*g*u*v*y + tau*g*u*x*I - 1/8*tau*l*u**4*I - 19/128*tau*u**5*x**2 + 19/128*tau*u**5*y**2 - 1/16*tau*u**5*I + 1/32*tau*u**5*V - 5/32*tau*u**4*I1 - 3/16*tau*u**3*u1*I + 1/2*tau*u**3*v**2 + 1/16*tau*u**3*x**2*I - 7/16*tau*u**3*y**2*I + tau*u**3*K2 + 1/4*tau*u**2*v*v1 + 1/4*tau*u**2*K21 + tau*u*v*x*y*I - tau*u*x**2*K2 + tau*u*y**2*K2 + 23/120*k2*a**5*e - 1/16*k2*a**4*v - 17/36*k2*a**3*e**3 + 1/6*k2*a**3*e*u**2 + 5/6*k2*a**3*e*I + 1/6*k2*a**3*e*V + 1/24*k2*a**3*e1*u - 1/12*k2*a**3*g + 1/48*k2*a**3*u**2*x + 1/8*k2*a**2*a1*e*u - 9/8*k2*a**2*e**2*v - 1/4*k2*a**2*e*c - 1/4*k2*a**2*v*I + 23/120*k2*a*e**5 + 1/6*k2*a*e**3*u**2 - 5/6*k2*a*e**3*I - 1/6*k2*a*e**3*V + 1/8*k2*a*e**2*e1*u - 1/4*k2*a*e**2*g - 1/64*k2*a*e*u**4 - 1/2*k2*a*e*K2 + 1/24*k2*a1*e**3*u - 1/16*k2*e**4*v - 1/12*k2*e**3*c - 1/48*k2*e**3*u**2*y + 1/4*k2*e**2*v*I + 23/120*a**5*e*l**2 - 6/5*a**5*e*l*u + 23/120*a**5*e*l1 + 17/15*a**5*e*u**2 - 3/5*a**5*e*u1 + 23/480*a**5*e*x**2 + 23/480*a**5*e*y**2 + 23/60*a**5*e1*l - 6/5*a**5*e1*u + 23/120*a**5*e2 + 1/80*a**5*l**2*x + 29/60*a**5*l*u*x + 1/80*a**5*l*x1 + 1/80*a**5*l1*x - 2/15*a**5*u**2*x + 29/120*a**5*u*x1 + 29/120*a**5*u1*x + 1/320*a**5*x**3 + 1/320*a**5*x*y**2 + 1/320*a**5*x2 + 23/12*a**4*a1*e*l - 6*a**4*a1*e*u + 23/12*a**4*a1*e1 + 1/8*a**4*a1*l*x + 29/12*a**4*a1*u*x + 1/16*a**4*a1*x1 + 23/24*a**4*a2*e + 1/16*a**4*a2*x - 1/16*a**4*e*l**2*y + 1/4*a**4*e*l*u*y - 1/16*a**4*e*l*y1 - 1/16*a**4*e*l1*y + 1/4*a**4*e*u**2*y + 1/8*a**4*e*u*y1 + 1/8*a**4*e*u1*y - 1/64*a**4*e*x**2*y - 1/64*a**4*e*y**3 - 1/64*a**4*e*y2 - 1/8*a**4*e1*l*y + 1/4*a**4*e1*u*y - 1/16*a**4*e1*y1 - 1/16*a**4*e2*y - 1/16*a**4*l**2*v + 1/48*a**4*l**2*x*y - 5/4*a**4*l*u*v + 1/24*a**4*l*u*x*y - 1/8*a**4*l*v1 + 1/48*a**4*l*x*y1 + 1/48*a**4*l*x1*y - 1/16*a**4*l1*v + 1/48*a**4*l1*x*y + 13/4*a**4*u**2*v + 5/24*a**4*u**2*x*y - 5/4*a**4*u*v1 + 1/48*a**4*u*x*y1 + 1/48*a**4*u*x1*y - 5/8*a**4*u1*v + 1/48*a**4*u1*x*y - 1/64*a**4*v*x**2 - 1/64*a**4*v*y**2 - 1/16*a**4*v2 + 1/192*a**4*x**3*y + 1/192*a**4*x*y**3 + 1/192*a**4*x*y2 + 5/576*a**4*x1*y1 + 1/192*a**4*x2*y + 23/6*a**3*a1**2*e + 1/4*a**3*a1**2*x - 1/2*a**3*a1*e*l*y + a**3*a1*e*u*y - 1/4*a**3*a1*e*y1 - 1/2*a**3*a1*e1*y - 1/2*a**3*a1*l*v + 1/6*a**3*a1*l*x*y - 5*a**3*a1*u*v + 1/6*a**3*a1*u*x*y - 1/2*a**3*a1*v1 + 1/12*a**3*a1*x*y1 + 1/12*a**3*a1*x1*y - 1/4*a**3*a2*e*y - 1/4*a**3*a2*v + 1/12*a**3*a2*x*y - 17/36*a**3*e**3*l**2 + 16/3*a**3*e**3*l*u - 17/36*a**3*e**3*l1 - 67/9*a**3*e**3*u**2 + 8/3*a**3*e**3*u1 - 17/144*a**3*e**3*x**2 - 17/144*a**3*e**3*y**2 - 17/6*a**3*e**2*e1*l + 16*a**3*e**2*e1*u - 17/12*a**3*e**2*e2 - 1/8*a**3*e**2*l**2*x - 1/2*a**3*e**2*l*u*x - 1/8*a**3*e**2*l*x1 - 1/8*a**3*e**2*l1*x + 1/4*a**3*e**2*u**2*x - 1/4*a**3*e**2*u*x1 - 1/4*a**3*e**2*u1*x - 1/32*a**3*e**2*x**3 - 1/32*a**3*e**2*x*y**2 - 1/32*a**3*e**2*x2 - 17/6*a**3*e*e1**2 - 1/2*a**3*e*e1*l*x - a**3*e*e1*u*x - 1/4*a**3*e*e1*x1 - 1/4*a**3*e*e2*x + 1/2*a**3*e*l**2*u**2 + 1/12*a**3*e*l**2*x**2 - 1/12*a**3*e*l**2*y**2 + 5/6*a**3*e*l**2*I + 1/6*a**3*e*l**2*V + 4/3*a**3*e*l*u**3 + a**3*e*l*u*u1 - 1/12*a**3*e*l*u*x**2 + 1/12*a**3*e*l*u*y**2 - 20/3*a**3*e*l*u*I - 2/3*a**3*e*l*u*J - 2*a**3*e*l*u*V + 1/6*a**3*e*l*x*x1 - 1/6*a**3*e*l*y*y1 + 5/3*a**3*e*l*I1 + 1/3*a**3*e*l*V1 + 1/2*a**3*e*l1*u**2 + 1/12*a**3*e*l1*x**2 - 1/12*a**3*e*l1*y**2 + 5/6*a**3*e*l1*I + 1/6*a**3*e*l1*V + 3/4*a**3*e*u**4 + 2*a**3*e*u**2*u1 + 31/24*a**3*e*u**2*x**2 - 29/24*a**3*e*u**2*y**2 + 113/6*a**3*e*u**2*I + 2*a**3*e*u**2*J + 10/3*a**3*e*u**2*V + 1/3*a**3*e*u*u2 - 1/12*a**3*e*u*x*x1 + 1/12*a**3*e*u*y*y1 - 20/3*a**3*e*u*I1 - 2/3*a**3*e*u*J1 - 2*a**3*e*u*V1 + 1/4*a**3*e*u1**2 - 1/24*a**3*e*u1*x**2 + 1/24*a**3*e*u1*y**2 - 10/3*a**3*e*u1*I - 1/3*a**3*e*u1*J - a**3*e*u1*V + 1/48*a**3*e*x**4 + 5/24*a**3*e*x**2*I + 1/24*a**3*e*x**2*V + 1/24*a**3*e*x*x2 + 5/144*a**3*e*x1**2 - 1/48*a**3*e*y**4 + 5/24*a**3*e*y**2*I + 1/24*a**3*e*y**2*V - 1/24*a**3*e*y*y2 - 5/144*a**3*e*y1**2 + 5/6*a**3*e*I2 + 1/6*a**3*e*V2 - 1/4*a**3*e1**2*x + 1/8*a**3*e1*l**2*u + 5/2*a**3*e1*l*u**2 + 1/8*a**3*e1*l*u1 + 1/6*a**3*e1*l*x**2 - 1/6*a**3*e1*l*y**2 + 5/3*a**3*e1*l*I + 1/3*a**3*e1*l*V + 1/8*a**3*e1*l1*u + 25/24*a**3*e1*u**3 + 5/2*a**3*e1*u*u1 - 7/96*a**3*e1*u*x**2 + 3/32*a**3*e1*u*y**2 - 20/3*a**3*e1*u*I - 2/3*a**3*e1*u*J - 2*a**3*e1*u*V + 1/24*a**3*e1*u2 + 1/6*a**3*e1*x*x1 - 1/6*a**3*e1*y*y1 + 5/3*a**3*e1*I1 + 1/3*a**3*e1*V1 + 5/24*a**3*e2*l*u + 7/4*a**3*e2*u**2 + 5/48*a**3*e2*u1 + 1/12*a**3*e2*x**2 - 1/12*a**3*e2*y**2 + 5/6*a**3*e2*I + 1/6*a**3*e2*V + 1/12*a**3*e3*u - 1/12*a**3*g*l**2 - a**3*g*l*u - 1/12*a**3*g*l1 + 7/12*a**3*g*u**2 - 1/2*a**3*g*u1 - 1/48*a**3*g*x**2 - 1/48*a**3*g*y**2 - 1/6*a**3*g1*l - a**3*g1*u - 1/12*a**3*g2 + 1/8*a**3*l**2*u**2*x - 1/12*a**3*l**2*v*y + 1/12*a**3*l**2*x*I + 5/3*a**3*l*u**3*x + 7/48*a**3*l*u**2*x1 + 1/4*a**3*l*u*u1*x + 1/6*a**3*l*u*x**3 - 1/6*a**3*l*u*x*y**2 + 7/3*a**3*l*u*x*I + 1/3*a**3*l*u*x*V - 1/12*a**3*l*v*y1 - 1/6*a**3*l*v1*y + 1/6*a**3*l*x*I1 + 1/12*a**3*l*x1*I + 1/8*a**3*l1*u**2*x - 1/12*a**3*l1*v*y + 1/12*a**3*l1*x*I + 3/16*a**3*u**4*x + 13/12*a**3*u**3*x1 + 5/2*a**3*u**2*u1*x - 17/12*a**3*u**2*v*y + 3/32*a**3*u**2*x**3 - 23/96*a**3*u**2*x*y**2 + 4/3*a**3*u**2*x*I - 1/3*a**3*u**2*x*J - 1/3*a**3*u**2*x*V + 3/64*a**3*u**2*x2 + 7/48*a**3*u*u1*x1 + 1/12*a**3*u*u2*x + 1/4*a**3*u*x**2*x1 - 1/6*a**3*u*x*y*y1 + 7/3*a**3*u*x*I1 + 1/3*a**3*u*x*V1 - 1/12*a**3*u*x1*y**2 + 7/6*a**3*u*x1*I + 1/6*a**3*u*x1*V + 1/16*a**3*u1**2*x + 1/12*a**3*u1*x**3 - 1/12*a**3*u1*x*y**2 + 7/6*a**3*u1*x*I + 1/6*a**3*u1*x*V - 1/48*a**3*v*x**2*y - 1/48*a**3*v*y**3 - 1/48*a**3*v*y2 - 1/12*a**3*v1*y1 - 1/12*a**3*v2*y + 1/48*a**3*x**3*I + 1/48*a**3*x*y**2*I + 1/12*a**3*x*I2 + 1/12*a**3*x1*I1 + 1/48*a**3*x2*I - 3/4*a**2*a1**2*e*y - 3/4*a**2*a1**2*v + 1/4*a**2*a1**2*x*y - 17/6*a**2*a1*e**3*l + 16*a**2*a1*e**3*u - 17/2*a**2*a1*e**2*e1 - 3/4*a**2*a1*e**2*l*x - 3/2*a**2*a1*e**2*u*x - 3/8*a**2*a1*e**2*x1 - 3/2*a**2*a1*e*e1*x + 3/8*a**2*a1*e*l**2*u + 3/2*a**2*a1*e*l*u**2 + 3/8*a**2*a1*e*l*u1 + 1/2*a**2*a1*e*l*x**2 - 1/2*a**2*a1*e*l*y**2 + 5*a**2*a1*e*l*I + a**2*a1*e*l*V + 3/8*a**2*a1*e*l1*u + 25/8*a**2*a1*e*u**3 + 3/2*a**2*a1*e*u*u1 - 7/32*a**2*a1*e*u*x**2 + 9/32*a**2*a1*e*u*y**2 - 20*a**2*a1*e*u*I - 2*a**2*a1*e*u*J - 6*a**2*a1*e*u*V + 1/8*a**2*a1*e*u2 + 1/2*a**2*a1*e*x*x1 - 1/2*a**2*a1*e*y*y1 + 5*a**2*a1*e*I1 + a**2*a1*e*V1 + 7/4*a**2*a1*e1*l*u + 9/2*a**2*a1*e1*u**2 + 7/8*a**2*a1*e1*u1 + 1/2*a**2*a1*e1*x**2 - 1/2*a**2*a1*e1*y**2 + 5*a**2*a1*e1*I + a**2*a1*e1*V + 5/4*a**2*a1*e2*u - 1/2*a**2*a1*g*l - 3*a**2*a1*g*u - 1/2*a**2*a1*g1 + 15/8*a**2*a1*l*u**2*x - 1/2*a**2*a1*l*v*y + 1/2*a**2*a1*l*x*I + 5/2*a**2*a1*u**3*x + 19/16*a**2*a1*u**2*x1 + 15/8*a**2*a1*u*u1*x + 1/2*a**2*a1*u*x**3 - 1/2*a**2*a1*u*x*y**2 + 7*a**2*a1*u*x*I + a**2*a1*u*x*V - 1/4*a**2*a1*v*y1 - 1/2*a**2*a1*v1*y + 1/2*a**2*a1*x*I1 + 1/4*a**2*a1*x1*I - 17/12*a**2*a2*e**3 - 3/8*a**2*a2*e**2*x + 5/8*a**2*a2*e*l*u + 1/4*a**2*a2*e*u**2 + 5/16*a**2*a2*e*u1 + 1/4*a**2*a2*e*x**2 - 1/4*a**2*a2*e*y**2 + 5/2*a**2*a2*e*I + 1/2*a**2*a2*e*V + 5/4*a**2*a2*e1*u - 1/4*a**2*a2*g + 21/16*a**2*a2*u**2*x - 1/4*a**2*a2*v*y + 1/4*a**2*a2*x*I + 1/4*a**2*a3*e*u + 1/8*a**2*e**3*l**2*y + 1/2*a**2*e**3*l*u*y + 1/8*a**2*e**3*l*y1 + 1/8*a**2*e**3*l1*y - 1/4*a**2*e**3*u**2*y + 1/4*a**2*e**3*u*y1 + 1/4*a**2*e**3*u1*y + 1/32*a**2*e**3*x**2*y + 1/32*a**2*e**3*y**3 + 1/32*a**2*e**3*y2 + 3/4*a**2*e**2*e1*l*y + 3/2*a**2*e**2*e1*u*y + 3/8*a**2*e**2*e1*y1 + 3/8*a**2*e**2*e2*y - 9/8*a**2*e**2*l**2*v - 1/8*a**2*e**2*l**2*x*y + 5*a**2*e**2*l*u*v - 1/4*a**2*e**2*l*u*x*y - 9/4*a**2*e**2*l*v1 - 1/8*a**2*e**2*l*x*y1 - 1/8*a**2*e**2*l*x1*y - 9/8*a**2*e**2*l1*v - 1/8*a**2*e**2*l1*x*y - 22*a**2*e**2*u**2*v - 5/4*a**2*e**2*u**2*x*y + 5*a**2*e**2*u*v1 - 1/8*a**2*e**2*u*x*y1 - 1/8*a**2*e**2*u*x1*y + 5/2*a**2*e**2*u1*v - 1/8*a**2*e**2*u1*x*y - 9/32*a**2*e**2*v*x**2 - 9/32*a**2*e**2*v*y**2 - 9/8*a**2*e**2*v2 - 1/32*a**2*e**2*x**3*y - 1/32*a**2*e**2*x*y**3 - 1/32*a**2*e**2*x*y2 - 5/96*a**2*e**2*x1*y1 - 1/32*a**2*e**2*x2*y + 3/4*a**2*e*e1**2*y - 9/2*a**2*e*e1*l*v - 1/2*a**2*e*e1*l*x*y + 10*a**2*e*e1*u*v - 1/2*a**2*e*e1*u*x*y - 9/2*a**2*e*e1*v1 - 1/4*a**2*e*e1*x*y1 - 1/4*a**2*e*e1*x1*y - 9/4*a**2*e*e2*v - 1/4*a**2*e*e2*x*y - 1/4*a**2*e*c*l**2 + 2*a**2*e*c*l*u - 1/4*a**2*e*c*l1 - 7/4*a**2*e*c*u**2 + a**2*e*c*u1 - 1/16*a**2*e*c*x**2 - 1/16*a**2*e*c*y**2 - 1/2*a**2*e*c1*l + 2*a**2*e*c1*u - 1/4*a**2*e*c2 - 1/4*a**2*e*l**2*v*x - 1/4*a**2*e*l**2*y*I - 3/4*a**2*e*l*u**3*y - 1/8*a**2*e*l*u**2*y1 - 3*a**2*e*l*u*v*x - 1/2*a**2*e*l*u*x**2*y + 1/2*a**2*e*l*u*y**3 - a**2*e*l*u*y*I - 1/4*a**2*e*l*v*x1 - 1/2*a**2*e*l*v1*x - 1/2*a**2*e*l*y*I1 - 1/4*a**2*e*l*y1*I - 1/4*a**2*e*l1*v*x - 1/4*a**2*e*l1*y*I - 11/16*a**2*e*u**4*y - 9/16*a**2*e*u**3*y1 - 9/8*a**2*e*u**2*u1*y - 23/4*a**2*e*u**2*v*x - 3/4*a**2*e*u**2*x**2*y + 1/4*a**2*e*u**2*y**3 - 4*a**2*e*u**2*y*I - 1/16*a**2*e*u**2*y2 - 1/8*a**2*e*u*u1*y1 - 3/2*a**2*e*u*v*x1 - 3*a**2*e*u*v1*x - 1/4*a**2*e*u*x**2*y1 - 1/2*a**2*e*u*x*x1*y + 3/4*a**2*e*u*y**2*y1 - a**2*e*u*y*I1 - 1/2*a**2*e*u*y1*I - 3/2*a**2*e*u1*v*x - 1/4*a**2*e*u1*x**2*y + 1/4*a**2*e*u1*y**3 - 1/2*a**2*e*u1*y*I - 1/16*a**2*e*v*x**3 - 1/16*a**2*e*v*x*y**2 - 1/16*a**2*e*v*x2 - 1/4*a**2*e*v1*x1 - 1/4*a**2*e*v2*x - 1/16*a**2*e*x**2*y*I - 1/16*a**2*e*y**3*I - 1/4*a**2*e*y*I2 - 1/4*a**2*e*y1*I1 - 1/16*a**2*e*y2*I - 9/4*a**2*e1**2*v - 1/4*a**2*e1**2*x*y - 1/2*a**2*e1*c*l + 2*a**2*e1*c*u - 1/2*a**2*e1*c1 - 3/2*a**2*e1*l*u**2*y - 1/2*a**2*e1*l*v*x - 1/2*a**2*e1*l*y*I - 11/8*a**2*e1*u**3*y - 19/16*a**2*e1*u**2*y1 - 3/2*a**2*e1*u*u1*y - 3*a**2*e1*u*v*x - 1/2*a**2*e1*u*x**2*y + 1/2*a**2*e1*u*y**3 - a**2*e1*u*y*I - 1/4*a**2*e1*v*x1 - 1/2*a**2*e1*v1*x - 1/2*a**2*e1*y*I1 - 1/4*a**2*e1*y1*I - 1/4*a**2*e2*c - 5/4*a**2*e2*u**2*y - 1/4*a**2*e2*v*x - 1/4*a**2*e2*y*I - 1/2*a**2*c*l*u*x + 1/2*a**2*c*u**2*x - 1/4*a**2*c*u*x1 - 1/4*a**2*c*u1*x - 1/2*a**2*c1*u*x + 1/2*a**2*g*l*u*y + 1/2*a**2*g*u**2*y + 1/4*a**2*g*u*y1 + 1/4*a**2*g*u1*y + 1/2*a**2*g1*u*y - 1/2*a**2*d1*l*u + a**2*d1*u**2 - 1/4*a**2*d1*u1 - 1/2*a**2*d11*u + a**2*d2*l*u - 1/2*a**2*d2*u**2 + 1/2*a**2*d2*u1 + a**2*d21*u - 1/4*a**2*l**2*v*I - 3/2*a**2*l*u**3*v - a**2*l*u**3*x*y - 9/8*a**2*l*u**2*v1 - 1/2*a**2*l*u*v*x**2 + 1/2*a**2*l*u*v*y**2 - a**2*l*u*v*I - 1/2*a**2*l*u*x*y*I - 1/2*a**2*l*v*I1 - 1/2*a**2*l*v1*I - 1/4*a**2*l1*v*I - 1/2*a**2*u**4*v - 7/16*a**2*u**4*x*y - a**2*u**3*v1 - 17/24*a**2*u**3*x*y1 - 2/3*a**2*u**3*x1*y - 9/4*a**2*u**2*u1*v - 3/2*a**2*u**2*u1*x*y - 3/8*a**2*u**2*v*x**2 + 3/8*a**2*u**2*v*y**2 - 11/2*a**2*u**2*v*I - 15/16*a**2*u**2*v2 - 1/4*a**2*u**2*x**3*y + 1/4*a**2*u**2*x*y**3 - 3/2*a**2*u**2*x*y*I - 9/8*a**2*u*u1*v1 - 1/2*a**2*u*v*x*x1 + 1/2*a**2*u*v*y*y1 - a**2*u*v*I1 - 1/2*a**2*u*v1*x**2 + 1/2*a**2*u*v1*y**2 - a**2*u*v1*I - 1/2*a**2*u*x*y*I1 - 1/4*a**2*u*x*y1*I - 1/4*a**2*u*x1*y*I - 1/4*a**2*u1*v*x**2 + 1/4*a**2*u1*v*y**2 - 1/2*a**2*u1*v*I - 1/4*a**2*u1*x*y*I - 1/16*a**2*v*x**2*I - 1/16*a**2*v*y**2*I - 1/4*a**2*v*I2 - 1/2*a**2*v1*I1 - 1/4*a**2*v2*I - 17/6*a*a1**2*e**3 - 3/4*a*a1**2*e**2*x + a*a1**2*e*l*u + 1/2*a*a1**2*e*u**2 + 1/2*a*a1**2*e*u1 + 1/2*a*a1**2*e*x**2 - 1/2*a*a1**2*e*y**2 + 5*a*a1**2*e*I + a*a1**2*e*V + 9/4*a*a1**2*e1*u - 1/2*a*a1**2*g + 9/4*a*a1**2*u**2*x - 1/2*a*a1**2*v*y + 1/2*a*a1**2*x*I + a*a1*a2*e*u + 1/2*a*a1*e**3*l*y + a*a1*e**3*u*y + 1/4*a*a1*e**3*y1 + 3/2*a*a1*e**2*e1*y - 9/2*a*a1*e**2*l*v - 1/2*a*a1*e**2*l*x*y + 10*a*a1*e**2*u*v - 1/2*a*a1*e**2*u*x*y - 9/2*a*a1*e**2*v1 - 1/4*a*a1*e**2*x*y1 - 1/4*a*a1*e**2*x1*y - 9*a*a1*e*e1*v - a*a1*e*e1*x*y - a*a1*e*c*l + 4*a*a1*e*c*u - a*a1*e*c1 + 3/8*a*a1*e*l*u**2*y - a*a1*e*l*v*x - a*a1*e*l*y*I - 5/8*a*a1*e*u**3*y + 1/16*a*a1*e*u**2*y1 + 3/8*a*a1*e*u*u1*y - 6*a*a1*e*u*v*x - a*a1*e*u*x**2*y + a*a1*e*u*y**3 - 2*a*a1*e*u*y*I - 1/2*a*a1*e*v*x1 - a*a1*e*v1*x - a*a1*e*y*I1 - 1/2*a*a1*e*y1*I - a*a1*e1*c - 9/4*a*a1*e1*u**2*y - a*a1*e1*v*x - a*a1*e1*y*I - a*a1*c*u*x + a*a1*g*u*y - a*a1*d1*u + 2*a*a1*d2*u - a*a1*l*v*I - 2*a*a1*u**3*v - 11/8*a*a1*u**3*x*y - 7/4*a*a1*u**2*v1 - a*a1*u*v*x**2 + a*a1*u*v*y**2 - 2*a*a1*u*v*I - a*a1*u*x*y*I - a*a1*v*I1 - a*a1*v1*I + 1/4*a*a2*e**3*y - 9/4*a*a2*e**2*v - 1/4*a*a2*e**2*x*y - 1/2*a*a2*e*c + 5/16*a*a2*e*u**2*y - 1/2*a*a2*e*v*x - 1/2*a*a2*e*y*I - 1/2*a*a2*v*I + 23/120*a*e**5*l**2 - 11/5*a*e**5*l*u + 23/120*a*e**5*l1 + 47/15*a*e**5*u**2 - 11/10*a*e**5*u1 + 23/480*a*e**5*x**2 + 23/480*a*e**5*y**2 + 23/12*a*e**4*e1*l - 11*a*e**4*e1*u + 23/24*a*e**4*e2 + 1/16*a*e**4*l**2*x - 1/4*a*e**4*l*u*x + 1/16*a*e**4*l*x1 + 1/16*a*e**4*l1*x - 1/4*a*e**4*u**2*x - 1/8*a*e**4*u*x1 - 1/8*a*e**4*u1*x + 1/64*a*e**4*x**3 + 1/64*a*e**4*x*y**2 + 1/64*a*e**4*x2 + 23/6*a*e**3*e1**2 + 1/2*a*e**3*e1*l*x - a*e**3*e1*u*x + 1/4*a*e**3*e1*x1 + 1/4*a*e**3*e2*x + 1/2*a*e**3*l**2*u**2 - 1/12*a*e**3*l**2*x**2 + 1/12*a*e**3*l**2*y**2 - 5/6*a*e**3*l**2*I - 1/6*a*e**3*l**2*V - 2/3*a*e**3*l*u**3 + a*e**3*l*u*u1 + 1/12*a*e**3*l*u*x**2 - 1/12*a*e**3*l*u*y**2 + 20/3*a*e**3*l*u*I + 2/3*a*e**3*l*u*J + 2*a*e**3*l*u*V - 1/6*a*e**3*l*x*x1 + 1/6*a*e**3*l*y*y1 - 5/3*a*e**3*l*I1 - 1/3*a*e**3*l*V1 + 1/2*a*e**3*l1*u**2 - 1/12*a*e**3*l1*x**2 + 1/12*a*e**3*l1*y**2 - 5/6*a*e**3*l1*I - 1/6*a*e**3*l1*V + 7/4*a*e**3*u**4 - a*e**3*u**2*u1 - 29/24*a*e**3*u**2*x**2 + 31/24*a*e**3*u**2*y**2 - 107/6*a*e**3*u**2*I - 2*a*e**3*u**2*J - 10/3*a*e**3*u**2*V + 1/3*a*e**3*u*u2 + 1/12*a*e**3*u*x*x1 - 1/12*a*e**3*u*y*y1 + 20/3*a*e**3*u*I1 + 2/3*a*e**3*u*J1 + 2*a*e**3*u*V1 + 1/4*a*e**3*u1**2 + 1/24*a*e**3*u1*x**2 - 1/24*a*e**3*u1*y**2 + 10/3*a*e**3*u1*I + 1/3*a*e**3*u1*J + a*e**3*u1*V - 1/48*a*e**3*x**4 - 5/24*a*e**3*x**2*I - 1/24*a*e**3*x**2*V - 1/24*a*e**3*x*x2 - 5/144*a*e**3*x1**2 + 1/48*a*e**3*y**4 - 5/24*a*e**3*y**2*I - 1/24*a*e**3*y**2*V + 1/24*a*e**3*y*y2 + 5/144*a*e**3*y1**2 - 5/6*a*e**3*I2 - 1/6*a*e**3*V2 + 3/4*a*e**2*e1**2*x + 3/8*a*e**2*e1*l**2*u + 3/8*a*e**2*e1*l*u1 - 1/2*a*e**2*e1*l*x**2 + 1/2*a*e**2*e1*l*y**2 - 5*a*e**2*e1*l*I - a*e**2*e1*l*V + 3/8*a*e**2*e1*l1*u + 9/8*a*e**2*e1*u**3 + 9/32*a*e**2*e1*u*x**2 - 7/32*a*e**2*e1*u*y**2 + 20*a*e**2*e1*u*I + 2*a*e**2*e1*u*J + 6*a*e**2*e1*u*V + 1/8*a*e**2*e1*u2 - 1/2*a*e**2*e1*x*x1 + 1/2*a*e**2*e1*y*y1 - 5*a*e**2*e1*I1 - a*e**2*e1*V1 + 5/8*a*e**2*e2*l*u - a*e**2*e2*u**2 + 5/16*a*e**2*e2*u1 - 1/4*a*e**2*e2*x**2 + 1/4*a*e**2*e2*y**2 - 5/2*a*e**2*e2*I - 1/2*a*e**2*e2*V + 1/4*a*e**2*e3*u - 1/4*a*e**2*g*l**2 + 3*a*e**2*g*l*u - 1/4*a*e**2*g*l1 - 15/4*a*e**2*g*u**2 + 3/2*a*e**2*g*u1 - 1/16*a*e**2*g*x**2 - 1/16*a*e**2*g*y**2 - 1/2*a*e**2*g1*l + 3*a*e**2*g1*u - 1/4*a*e**2*g2 + 1/4*a*e**2*l**2*v*y - 1/4*a*e**2*l**2*x*I - 1/4*a*e**2*l*u**3*x + 1/8*a*e**2*l*u**2*x1 + 3*a*e**2*l*u*v*y - 1/2*a*e**2*l*u*x**3 + 1/2*a*e**2*l*u*x*y**2 - a*e**2*l*u*x*I + 1/4*a*e**2*l*v*y1 + 1/2*a*e**2*l*v1*y - 1/2*a*e**2*l*x*I1 - 1/4*a*e**2*l*x1*I + 1/4*a*e**2*l1*v*y - 1/4*a*e**2*l1*x*I + 19/16*a*e**2*u**4*x - 3/16*a*e**2*u**3*x1 - 3/8*a*e**2*u**2*u1*x + 23/4*a*e**2*u**2*v*y - 1/4*a*e**2*u**2*x**3 + 3/4*a*e**2*u**2*x*y**2 - 4*a*e**2*u**2*x*I + 1/16*a*e**2*u**2*x2 + 1/8*a*e**2*u*u1*x1 + 3/2*a*e**2*u*v*y1 + 3*a*e**2*u*v1*y - 3/4*a*e**2*u*x**2*x1 + 1/2*a*e**2*u*x*y*y1 - a*e**2*u*x*I1 + 1/4*a*e**2*u*x1*y**2 - 1/2*a*e**2*u*x1*I + 3/2*a*e**2*u1*v*y - 1/4*a*e**2*u1*x**3 + 1/4*a*e**2*u1*x*y**2 - 1/2*a*e**2*u1*x*I + 1/16*a*e**2*v*x**2*y + 1/16*a*e**2*v*y**3 + 1/16*a*e**2*v*y2 + 1/4*a*e**2*v1*y1 + 1/4*a*e**2*v2*y - 1/16*a*e**2*x**3*I - 1/16*a*e**2*x*y**2*I - 1/4*a*e**2*x*I2 - 1/4*a*e**2*x1*I1 - 1/16*a*e**2*x2*I + a*e*e1**2*l*u - 3/2*a*e*e1**2*u**2 + 1/2*a*e*e1**2*u1 - 1/2*a*e*e1**2*x**2 + 1/2*a*e*e1**2*y**2 - 5*a*e*e1**2*I - a*e*e1**2*V + a*e*e1*e2*u - a*e*e1*g*l + 6*a*e*e1*g*u - a*e*e1*g1 - 3/8*a*e*e1*l*u**2*x + a*e*e1*l*v*y - a*e*e1*l*x*I - 3/8*a*e*e1*u**3*x - 1/16*a*e*e1*u**2*x1 - 3/8*a*e*e1*u*u1*x + 6*a*e*e1*u*v*y - a*e*e1*u*x**3 + a*e*e1*u*x*y**2 - 2*a*e*e1*u*x*I + 1/2*a*e*e1*v*y1 + a*e*e1*v1*y - a*e*e1*x*I1 - 1/2*a*e*e1*x1*I - 1/2*a*e*e2*g - 5/16*a*e*e2*u**2*x + 1/2*a*e*e2*v*y - 1/2*a*e*e2*x*I - 5/64*a*e*l**2*u**4 - 1/2*a*e*l**2*K2 - 3/16*a*e*l*u**5 - 5/16*a*e*l*u**3*u1 - 5/8*a*e*l*u**3*x**2 - 5/8*a*e*l*u**3*y**2 + 5*a*e*l*u*v**2 + a*e*l*u*v*x*y - a*e*l*u*x**2*I + a*e*l*u*y**2*I + a*e*l*u*K1 + 3*a*e*l*u*K2 - a*e*l*K21 - 5/64*a*e*l1*u**4 - 1/2*a*e*l1*K2 - 5/24*a*e*u**6 - 15/32*a*e*u**4*u1 - 83/768*a*e*u**4*x**2 - 83/768*a*e*u**4*y**2 + 1/2*a*e*u**4*I - 5/48*a*e*u**3*u2 - 9/16*a*e*u**3*x*x1 - 9/16*a*e*u**3*y*y1 - 15/64*a*e*u**2*u1**2 - 15/16*a*e*u**2*u1*x**2 - 15/16*a*e*u**2*u1*y**2 + 4*a*e*u**2*v**2 + 3*a*e*u**2*v*x*y - 1/2*a*e*u**2*x**4 + 1/2*a*e*u**2*x**2*y**2 + 3/4*a*e*u**2*x**2*I + 1/2*a*e*u**2*x**2*V - 1/2*a*e*u**2*y**4 - 3/4*a*e*u**2*y**2*I - 1/2*a*e*u**2*y**2*V - 2*a*e*u**2*K1 - 11/2*a*e*u**2*K2 - 1/2*a*e*u**2*K0 + 10*a*e*u*v*v1 + 1/2*a*e*u*v*x*y1 + 1/2*a*e*u*v*x1*y + a*e*u*v1*x*y - a*e*u*x**2*I1 - a*e*u*x*x1*I + a*e*u*y**2*I1 + a*e*u*y*y1*I + a*e*u*K11 + 3*a*e*u*K21 + 5/2*a*e*u1*v**2 + 1/2*a*e*u1*v*x*y - 1/2*a*e*u1*x**2*I + 1/2*a*e*u1*y**2*I + 1/2*a*e*u1*K1 + 3/2*a*e*u1*K2 - 1/8*a*e*x**2*K2 - 1/8*a*e*y**2*K2 - 1/2*a*e*K22 + 1/4*a*e1**3*u - 1/2*a*e1**2*g - 3/8*a*e1**2*u**2*x + 1/2*a*e1**2*v*y - 1/2*a*e1**2*x*I - 5/32*a*e1*l*u**4 - 3/4*a*e1*l*u**2*I - a*e1*l*K2 - 1/4*a*e1*u**5 - 5/16*a*e1*u**3*u1 - 15/16*a*e1*u**3*x**2 + 7/16*a*e1*u**3*y**2 + 1/4*a*e1*u**3*I + 1/4*a*e1*u**3*V - 3/4*a*e1*u**2*I1 - 3/4*a*e1*u*u1*I + 5*a*e1*u*v**2 + a*e1*u*v*x*y - a*e1*u*x**2*I + a*e1*u*y**2*I + a*e1*u*K1 + 3*a*e1*u*K2 - a*e1*K21 - 9/64*a*e2*u**4 - 5/8*a*e2*u**2*I - 1/2*a*e2*K2 + a*g*l*u*I + 1/4*a*g*u**4 + 1/2*a*g*u**2*x**2 - 1/2*a*g*u**2*y**2 - 3/2*a*g*u**2*I - 1/2*a*g*u**2*V + a*g*u*I1 + 1/2*a*g*u1*I + 1/4*a*g1*u**3 + a*g1*u*I - 1/2*a*d2*u**2*y - 1/2*a*r2*u**2 - 3/32*a*l*u**5*x - 1/4*a*l*u**3*v*y - 1/2*a*l*u**3*x*I + a*l*u*v*y*I - a*l*u*x*K2 - 1/16*a*u**6*x - 11/192*a*u**5*x1 - 15/64*a*u**4*u1*x + 5/16*a*u**4*v*y - 11/32*a*u**4*x**3 + 7/32*a*u**4*x*y**2 + 1/8*a*u**4*x*I + 1/8*a*u**4*x*V - 5/48*a*u**3*v*y1 + 3/8*a*u**3*v1*y - 1/2*a*u**3*x*I1 - 7/24*a*u**3*x1*I - 3/8*a*u**2*u1*v*y - 3/4*a*u**2*u1*x*I + 1/2*a*u**2*v**2*x + 1/2*a*u**2*v*x**2*y - 1/2*a*u**2*v*y**3 - 1/2*a*u**2*v*y*I - 1/2*a*u**2*v*y*V - 1/2*a*u**2*x**3*I + 1/2*a*u**2*x*y**2*I + 1/2*a*u**2*x*K1 - 1/2*a*u**2*x*K2 + a*u*v*y*I1 + 1/2*a*u*v*y1*I + a*u*v1*y*I - a*u*x*K21 - 1/2*a*u*x1*K2 + 1/2*a*u1*v*y*I - 1/2*a*u1*x*K2 + 1/4*a1**3*e*u + 1/4*a1**2*e**3*y - 9/4*a1**2*e**2*v - 1/4*a1**2*e**2*x*y - 1/2*a1**2*e*c + 3/8*a1**2*e*u**2*y - 1/2*a1**2*e*v*x - 1/2*a1**2*e*y*I - 1/2*a1**2*v*I + 23/60*a1*e**5*l - 11/5*a1*e**5*u + 23/12*a1*e**4*e1 + 1/8*a1*e**4*l*x - 1/4*a1*e**4*u*x + 1/16*a1*e**4*x1 + 1/2*a1*e**3*e1*x + 1/8*a1*e**3*l**2*u + a1*e**3*l*u**2 + 1/8*a1*e**3*l*u1 - 1/6*a1*e**3*l*x**2 + 1/6*a1*e**3*l*y**2 - 5/3*a1*e**3*l*I - 1/3*a1*e**3*l*V + 1/8*a1*e**3*l1*u + 25/24*a1*e**3*u**3 + a1*e**3*u*u1 + 3/32*a1*e**3*u*x**2 - 7/96*a1*e**3*u*y**2 + 20/3*a1*e**3*u*I + 2/3*a1*e**3*u*J + 2*a1*e**3*u*V + 1/24*a1*e**3*u2 - 1/6*a1*e**3*x*x1 + 1/6*a1*e**3*y*y1 - 5/3*a1*e**3*I1 - 1/3*a1*e**3*V1 + 5/4*a1*e**2*e1*l*u + a1*e**2*e1*u**2 + 5/8*a1*e**2*e1*u1 - 1/2*a1*e**2*e1*x**2 + 1/2*a1*e**2*e1*y**2 - 5*a1*e**2*e1*I - a1*e**2*e1*V + 3/4*a1*e**2*e2*u - 1/2*a1*e**2*g*l + 3*a1*e**2*g*u - 1/2*a1*e**2*g1 + 3/4*a1*e**2*l*u**2*x + 1/2*a1*e**2*l*v*y - 1/2*a1*e**2*l*x*I + 11/8*a1*e**2*u**3*x + 9/16*a1*e**2*u**2*x1 + 3/4*a1*e**2*u*u1*x + 3*a1*e**2*u*v*y - 1/2*a1*e**2*u*x**3 + 1/2*a1*e**2*u*x*y**2 - a1*e**2*u*x*I + 1/4*a1*e**2*v*y1 + 1/2*a1*e**2*v1*y - 1/2*a1*e**2*x*I1 - 1/4*a1*e**2*x1*I + 5/4*a1*e*e1**2*u - a1*e*e1*g + 5/4*a1*e*e1*u**2*x + a1*e*e1*v*y - a1*e*e1*x*I - 5/32*a1*e*l*u**4 + 3/4*a1*e*l*u**2*I - a1*e*l*K2 - 1/4*a1*e*u**5 - 5/16*a1*e*u**3*u1 + 7/16*a1*e*u**3*x**2 - 15/16*a1*e*u**3*y**2 + 3/4*a1*e*u**3*I - 1/4*a1*e*u**3*V + 3/4*a1*e*u**2*I1 + 3/4*a1*e*u*u1*I + 5*a1*e*u*v**2 + a1*e*u*v*x*y - a1*e*u*x**2*I + a1*e*u*y**2*I + a1*e*u*K1 + 3*a1*e*u*K2 - a1*e*K21 - 1/32*a1*e1*u**4 + 1/4*a1*e1*u**2*I - a1*e1*K2 - 1/4*a1*g*u**3 + a1*g*u*I - 1/32*a1*u**5*x - 1/2*a1*u**3*v*y + 1/4*a1*u**3*x*I + a1*u*v*y*I - a1*u*x*K2 + 23/120*a2*e**5 + 1/16*a2*e**4*x + 5/24*a2*e**3*l*u + 1/2*a2*e**3*u**2 + 5/48*a2*e**3*u1 - 1/12*a2*e**3*x**2 + 1/12*a2*e**3*y**2 - 5/6*a2*e**3*I - 1/6*a2*e**3*V + 3/4*a2*e**2*e1*u - 1/4*a2*e**2*g + 5/8*a2*e**2*u**2*x + 1/4*a2*e**2*v*y - 1/4*a2*e**2*x*I - 9/64*a2*e*u**4 + 5/8*a2*e*u**2*I - 1/2*a2*e*K2 + 1/12*a3*e**3*u - 1/80*e**5*l**2*y - 29/60*e**5*l*u*y - 1/80*e**5*l*y1 - 1/80*e**5*l1*y + 2/15*e**5*u**2*y - 29/120*e**5*u*y1 - 29/120*e**5*u1*y - 1/320*e**5*x**2*y - 1/320*e**5*y**3 - 1/320*e**5*y2 - 1/8*e**4*e1*l*y - 29/12*e**4*e1*u*y - 1/16*e**4*e1*y1 - 1/16*e**4*e2*y - 1/16*e**4*l**2*v + 1/48*e**4*l**2*x*y + 1/4*e**4*l*u*v + 1/24*e**4*l*u*x*y - 1/8*e**4*l*v1 + 1/48*e**4*l*x*y1 + 1/48*e**4*l*x1*y - 1/16*e**4*l1*v + 1/48*e**4*l1*x*y + 1/4*e**4*u**2*v + 5/24*e**4*u**2*x*y + 1/4*e**4*u*v1 + 1/48*e**4*u*x*y1 + 1/48*e**4*u*x1*y + 1/8*e**4*u1*v + 1/48*e**4*u1*x*y - 1/64*e**4*v*x**2 - 1/64*e**4*v*y**2 - 1/16*e**4*v2 + 1/192*e**4*x**3*y + 1/192*e**4*x*y**3 + 1/192*e**4*x*y2 + 5/576*e**4*x1*y1 + 1/192*e**4*x2*y - 1/4*e**3*e1**2*y - 1/2*e**3*e1*l*v + 1/6*e**3*e1*l*x*y + e**3*e1*u*v + 1/6*e**3*e1*u*x*y - 1/2*e**3*e1*v1 + 1/12*e**3*e1*x*y1 + 1/12*e**3*e1*x1*y - 1/4*e**3*e2*v + 1/12*e**3*e2*x*y - 1/12*e**3*c*l**2 - 1/12*e**3*c*l1 - 17/12*e**3*c*u**2 - 1/48*e**3*c*x**2 - 1/48*e**3*c*y**2 - 1/6*e**3*c1*l - 1/12*e**3*c2 - 1/8*e**3*l**2*u**2*y + 1/12*e**3*l**2*v*x + 1/12*e**3*l**2*y*I - 2/3*e**3*l*u**3*y - 7/48*e**3*l*u**2*y1 - 1/4*e**3*l*u*u1*y + 1/6*e**3*l*u*x**2*y - 1/6*e**3*l*u*y**3 + 7/3*e**3*l*u*y*I + 1/3*e**3*l*u*y*V + 1/12*e**3*l*v*x1 + 1/6*e**3*l*v1*x + 1/6*e**3*l*y*I1 + 1/12*e**3*l*y1*I - 1/8*e**3*l1*u**2*y + 1/12*e**3*l1*v*x + 1/12*e**3*l1*y*I - 11/16*e**3*u**4*y - 1/3*e**3*u**3*y1 - e**3*u**2*u1*y + 17/12*e**3*u**2*v*x + 23/96*e**3*u**2*x**2*y - 3/32*e**3*u**2*y**3 + 4/3*e**3*u**2*y*I - 1/3*e**3*u**2*y*J - 1/3*e**3*u**2*y*V - 3/64*e**3*u**2*y2 - 7/48*e**3*u*u1*y1 - 1/12*e**3*u*u2*y + 1/12*e**3*u*x**2*y1 + 1/6*e**3*u*x*x1*y - 1/4*e**3*u*y**2*y1 + 7/3*e**3*u*y*I1 + 1/3*e**3*u*y*V1 + 7/6*e**3*u*y1*I + 1/6*e**3*u*y1*V - 1/16*e**3*u1**2*y + 1/12*e**3*u1*x**2*y - 1/12*e**3*u1*y**3 + 7/6*e**3*u1*y*I + 1/6*e**3*u1*y*V + 1/48*e**3*v*x**3 + 1/48*e**3*v*x*y**2 + 1/48*e**3*v*x2 + 1/12*e**3*v1*x1 + 1/12*e**3*v2*x + 1/48*e**3*x**2*y*I + 1/48*e**3*y**3*I + 1/12*e**3*y*I2 + 1/12*e**3*y1*I1 + 1/48*e**3*y2*I - 3/4*e**2*e1**2*v + 1/4*e**2*e1**2*x*y - 1/2*e**2*e1*c*l - 1/2*e**2*e1*c1 - 9/8*e**2*e1*l*u**2*y + 1/2*e**2*e1*l*v*x + 1/2*e**2*e1*l*y*I - 3/2*e**2*e1*u**3*y - 9/16*e**2*e1*u**2*y1 - 9/8*e**2*e1*u*u1*y + 1/2*e**2*e1*u*x**2*y - 1/2*e**2*e1*u*y**3 + 7*e**2*e1*u*y*I + e**2*e1*u*y*V + 1/4*e**2*e1*v*x1 + 1/2*e**2*e1*v1*x + 1/2*e**2*e1*y*I1 + 1/4*e**2*e1*y1*I - 1/4*e**2*e2*c - 11/16*e**2*e2*u**2*y + 1/4*e**2*e2*v*x + 1/4*e**2*e2*y*I - 1/2*e**2*c*l*u*x - 1/2*e**2*c*u**2*x - 1/4*e**2*c*u*x1 - 1/4*e**2*c*u1*x - 1/2*e**2*c1*u*x + 1/2*e**2*g*l*u*y - 1/2*e**2*g*u**2*y + 1/4*e**2*g*u*y1 + 1/4*e**2*g*u1*y + 1/2*e**2*g1*u*y - 1/2*e**2*d1*l*u - 1/2*e**2*d1*u**2 - 1/4*e**2*d1*u1 - 1/2*e**2*d11*u + 1/4*e**2*l**2*v*I - 1/2*e**2*l*u**3*v - 1/2*e**2*l*u**3*x*y - 3/8*e**2*l*u**2*v1 + 1/2*e**2*l*u*v*x**2 - 1/2*e**2*l*u*v*y**2 + e**2*l*u*v*I + 1/2*e**2*l*u*x*y*I + 1/2*e**2*l*v*I1 + 1/2*e**2*l*v1*I + 1/4*e**2*l1*v*I - e**2*u**4*v - 11/16*e**2*u**4*x*y - e**2*u**3*v1 - 7/24*e**2*u**3*x*y1 - 1/3*e**2*u**3*x1*y - 3/4*e**2*u**2*u1*v - 3/4*e**2*u**2*u1*x*y + 3/8*e**2*u**2*v*x**2 - 3/8*e**2*u**2*v*y**2 + 4*e**2*u**2*v*I - 5/16*e**2*u**2*v2 + 1/4*e**2*u**2*x**3*y - 1/4*e**2*u**2*x*y**3 + 3/2*e**2*u**2*x*y*I - 3/8*e**2*u*u1*v1 + 1/2*e**2*u*v*x*x1 - 1/2*e**2*u*v*y*y1 + e**2*u*v*I1 + 1/2*e**2*u*v1*x**2 - 1/2*e**2*u*v1*y**2 + e**2*u*v1*I + 1/2*e**2*u*x*y*I1 + 1/4*e**2*u*x*y1*I + 1/4*e**2*u*x1*y*I + 1/4*e**2*u1*v*x**2 - 1/4*e**2*u1*v*y**2 + 1/2*e**2*u1*v*I + 1/4*e**2*u1*x*y*I + 1/16*e**2*v*x**2*I + 1/16*e**2*v*y**2*I + 1/4*e**2*v*I2 + 1/2*e**2*v1*I1 + 1/4*e**2*v2*I - 1/2*e*e1**2*c - 5/4*e*e1**2*u**2*y + 1/2*e*e1**2*v*x + 1/2*e*e1**2*y*I - e*e1*c*u*x + e*e1*g*u*y - e*e1*d1*u + e*e1*l*v*I - e*e1*u**3*v - 7/8*e*e1*u**3*x*y - 3/4*e*e1*u**2*v1 + e*e1*u*v*x**2 - e*e1*u*v*y**2 + 2*e*e1*u*v*I + e*e1*u*x*y*I + e*e1*v*I1 + e*e1*v1*I + 1/2*e*e2*v*I - e*c*l*u*I + 1/4*e*c*u**4 - 1/2*e*c*u**2*x**2 + 1/2*e*c*u**2*y**2 + 1/2*e*c*u**2*I + 1/2*e*c*u**2*V - e*c*u*I1 - 1/2*e*c*u1*I + 1/4*e*c1*u**3 - e*c1*u*I - 1/2*e*d1*u**2*x - 1/2*e*r1*u**2 + 3/32*e*l*u**5*y + 1/4*e*l*u**3*v*x - 1/2*e*l*u**3*y*I + e*l*u*v*x*I + e*l*u*y*K2 + 1/16*e*u**6*y + 11/192*e*u**5*y1 + 15/64*e*u**4*u1*y - 5/16*e*u**4*v*x - 7/32*e*u**4*x**2*y + 11/32*e*u**4*y**3 - 3/8*e*u**4*y*I + 1/8*e*u**4*y*V + 5/48*e*u**3*v*x1 - 3/8*e*u**3*v1*x - 1/2*e*u**3*y*I1 - 7/24*e*u**3*y1*I + 3/8*e*u**2*u1*v*x - 3/4*e*u**2*u1*y*I - 1/2*e*u**2*v**2*y + 1/2*e*u**2*v*x**3 - 1/2*e*u**2*v*x*y**2 - 1/2*e*u**2*v*x*I - 1/2*e*u**2*v*x*V + 1/2*e*u**2*x**2*y*I - 1/2*e*u**2*y**3*I - 1/2*e*u**2*y*K1 + 1/2*e*u**2*y*K2 + e*u*v*x*I1 + 1/2*e*u*v*x1*I + e*u*v1*x*I + e*u*y*K21 + 1/2*e*u*y1*K2 + 1/2*e*u1*v*x*I + 1/2*e*u1*y*K2 + 1/2*e1**2*v*I - 1/4*e1*c*u**3 - e1*c*u*I + 1/32*e1*u**5*y + 1/2*e1*u**3*v*x - 1/4*e1*u**3*y*I + e1*u*v*x*I + e1*u*y*K2 + 1/2*c*g*u**2 - 1/8*c*u**4*x + 1/2*c*u**2*v*y - 1/2*c*u**2*x*I + 1/8*g*u**4*y - 1/2*g*u**2*v*x - 1/2*g*u**2*y*I - 1/2*d1*u**2*I + 1/32*l*u**5*v + 1/3*l*u*v**3 + l*u*v*K2 + 1/32*u**6*v + 1/64*u**6*x*y + 1/32*u**5*v1 + 5/64*u**4*u1*v + 7/32*u**4*v*x**2 + 7/32*u**4*v*y**2 - 1/4*u**4*v*I - 1/8*u**4*x*y*I - 1/4*u**3*v1*I - 1/6*u**2*v**3 + 1/2*u**2*v*x**2*I - 1/2*u**2*v*y**2*I - 1/2*u**2*v*K1 + 1/2*u**2*v*K2 + 1/2*u**2*x*y*K2 + u*v**2*v1 + u*v*K21 + u*v1*K2 + 1/6*u1*v**3 + 1/2*u1*v*K2

```

## E3

```text
E3[8] = 0

E3[7] = 0

E3[6] = 1/120*tau*a**6*u + 1/120*tau*a**5*a1 - 1/8*tau*a**4*e**2*u - 1/24*tau*a**4*e*e1 - 1/12*tau*a**3*a1*e**2 + 1/8*tau*a**2*e**4*u + 1/12*tau*a**2*e**3*e1 + 1/24*tau*a*a1*e**4 - 1/120*tau*e**6*u - 1/120*tau*e**5*e1

E3[5] = -5/24*tau**2*a**5*e + 5/24*tau**2*a**4*v - 5/48*tau**2*a**4*x*y + 1/80*tau*a**6*u + 13/40*tau*a**5*a1 - 5/8*tau*a**5*u*y - 5/24*tau*a**4*a1*y - 79/48*tau*a**4*e**2*u - 19/24*tau*a**4*e*e1 - 5/8*tau*a**4*e*u*x - 5/24*tau*a**4*e1*x - 5/24*tau*a**4*u*x**2 + 5/24*tau*a**4*u*y**2 - 1/6*tau*a**4*u*I - 1/6*tau*a**4*I1 - 7/6*tau*a**3*a1*e**2 + 1/6*tau*a**3*a1*I - tau*a**3*e*u*v - 1/6*tau*a**3*e*v1 - 1/6*tau*a**3*e1*v - 1/2*tau*a**2*a1*e*v + 7/4*tau*a**2*e**4*u + 7/6*tau*a**2*e**3*e1 - 3/2*tau*a**2*e**2*u*I - 1/4*tau*a**2*e**2*I1 - 1/2*tau*a**2*e*e1*I + 7/12*tau*a*a1*e**4 - 1/2*tau*a*a1*e**2*I + tau*a*e**3*u*v + 1/6*tau*a*e**3*v1 + 1/2*tau*a*e**2*e1*v + 1/6*tau*a1*e**3*v - 7/60*tau*e**6*u - 7/60*tau*e**5*e1 + 1/4*tau*e**4*u*I + 1/24*tau*e**4*I1 + 1/6*tau*e**3*e1*I - 5/12*a**7*e + 5/8*a**6*v - 5/12*a**5*e**3 - 5/12*a**5*e*u**2 - 5/12*a**5*e1*u + 5/12*a**5*g - 5/24*a**5*u**2*x - 5/12*a**4*a1*e*u - 5/24*a**4*a1*e1 - 5/24*a**4*a1*u*x + 5/8*a**4*e**2*v + 5/12*a**4*e*c + 5/24*a**4*e*u**2*y + 5/24*a**4*e1*u*y + 5/24*a**4*d1 - 5/24*a**4*d2 + 5/24*a**4*u**2*v + 5/48*a**4*u**2*x*y + 5/24*a**4*u*v1

E3[4] = 1/8*tau**4*a**3*e - 1/8*tau**4*a**2*v + 1/16*tau**4*a**2*x*y + 5/6*tau**3*a**4*l - 15/16*tau**3*a**4*u - 17/24*tau**3*a**3*a1 + 5/12*tau**3*a**3*l*y - 1/8*tau**3*a**3*u*y - 5/48*tau**3*a**3*y1 - 1/16*tau**3*a**2*a1*y + 1/2*tau**3*a**2*e**2*l - 9/16*tau**3*a**2*e**2*u - 1/8*tau**3*a**2*e*e1 - 1/4*tau**3*a**2*e*l*x + 5/8*tau**3*a**2*e*u*x + 1/16*tau**3*a**2*e*x1 + 3/16*tau**3*a**2*e1*x + 1/8*tau**3*a**2*u*x**2 - 1/8*tau**3*a**2*u*y**2 + 1/4*tau**3*a**2*u*I + 1/8*tau**3*a**2*I1 - 1/3*tau**3*e**4*l + 1/2*tau**3*e**4*u + 1/3*tau**3*e**3*e1 + 1/6*tau**3*e**3*l*x - 1/4*tau**3*e**3*u*x - 1/24*tau**3*e**3*x1 - 1/8*tau**3*e**2*e1*x - 13/3*tau**2*a**5*e + 101/24*tau**2*a**4*v - 55/24*tau**2*a**4*x*y + 3/4*tau**2*a**3*e**3 + 1/3*tau**2*a**3*e*l*u - 7/8*tau**2*a**3*e*u**2 - 1/6*tau**2*a**3*e*u1 + 1/2*tau**2*a**3*e*I + 5/6*tau**2*a**3*e1*l - 23/12*tau**2*a**3*e1*u - 5/12*tau**2*a**3*e2 - 1/4*tau**2*a**3*g + 5/4*tau**2*a**3*l*u*x - 23/8*tau**2*a**3*u**2*x - 5/8*tau**2*a**3*u*x1 - 5/8*tau**2*a**3*u1*x - 1/2*tau**2*a**2*a1*e*l + 3/4*tau**2*a**2*a1*e*u - 3/8*tau**2*a**2*a1*e1 - tau**2*a**2*a1*u*x + 1/4*tau**2*a**2*a2*e - 7/8*tau**2*a**2*e**2*v + 1/4*tau**2*a**2*e**2*x*y - 1/4*tau**2*a**2*e*c + 3/4*tau**2*a**2*e*l*u*y - 13/8*tau**2*a**2*e*u**2*y - 3/8*tau**2*a**2*e*u*y1 - 3/8*tau**2*a**2*e*u1*y - 1/2*tau**2*a**2*e1*u*y - 1/8*tau**2*a**2*d1 + 1/8*tau**2*a**2*d2 - 1/8*tau**2*a**2*u**2*x*y - 1/8*tau**2*a**2*u*v1 - 1/2*tau**2*a**2*v*I + 1/4*tau**2*a**2*x*y*I + 1/3*tau**2*a*e**3*l*u - tau**2*a*e**3*u**2 - 1/6*tau**2*a*e**3*u1 - 1/2*tau**2*a*e**2*e1*u + 1/3*tau**2*a1*e**3*l - 7/6*tau**2*a1*e**3*u - 1/2*tau**2*a1*e**2*e1 - 1/6*tau**2*a2*e**3 - 1/2*tau**2*e**3*l*u*y + 3/2*tau**2*e**3*u**2*y + 1/4*tau**2*e**3*u*y1 + 1/4*tau**2*e**3*u1*y + 3/4*tau**2*e**2*e1*u*y - 683/120*tau*a**6*u + 71/60*tau*a**5*a1 - 105/8*tau*a**5*u*y + 5/16*tau*a**5*y1 - 205/48*tau*a**4*a1*y + 79/24*tau*a**4*e**2*u - 15/4*tau*a**4*e*e1 - 105/8*tau*a**4*e*u*x + 5/16*tau*a**4*e*x1 - 205/48*tau*a**4*e1*x - 17/16*tau*a**4*u**3 - 5/12*tau*a**4*u*u1 - 35/8*tau*a**4*u*x**2 + 35/8*tau*a**4*u*y**2 - 245/12*tau*a**4*u*I - 8/3*tau*a**4*u*V + 5/24*tau*a**4*x*x1 - 5/24*tau*a**4*y*y1 - 7*tau*a**4*I1 - 2/3*tau*a**4*V1 - 7/12*tau*a**3*a1*e**2 - 59/24*tau*a**3*a1*u**2 - 5/12*tau*a**3*a1*u1 - 43/6*tau*a**3*a1*I - 4/3*tau*a**3*a1*V - 5/12*tau*a**3*a2*u + 3/2*tau*a**3*e**2*u*y + 6*tau*a**3*e*u*v + 3/2*tau*a**3*e*v1 + 3/2*tau*a**3*e1*v + 4*tau*a**3*c*u + 5/6*tau*a**3*c1 + 1/8*tau*a**3*u**3*y + 5/48*tau*a**3*u**2*y1 + 5/24*tau*a**3*u*u1*y + 3/2*tau*a**3*u*y*I - 3/4*tau*a**2*a1**2*u + 1/2*tau*a**2*a1*e**2*y + 3/2*tau*a**2*a1*e*v + 3/2*tau*a**2*a1*c + 1/16*tau*a**2*a1*u**2*y + 1/2*tau*a**2*a1*y*I + 7/12*tau*a**2*e**4*u + 5/12*tau*a**2*e**3*e1 + 3/2*tau*a**2*e**3*u*x + 1/2*tau*a**2*e**2*e1*x - 7/16*tau*a**2*e**2*u**3 - 1/4*tau*a**2*e**2*u*u1 + 1/2*tau*a**2*e**2*u*x**2 - 1/2*tau*a**2*e**2*u*y**2 + 15/4*tau*a**2*e**2*u*I + 5/2*tau*a**2*e**2*u*V + 3/2*tau*a**2*e**2*I1 + 1/2*tau*a**2*e**2*V1 - 11/8*tau*a**2*e*e1*u**2 - 1/4*tau*a**2*e*e1*u1 + 5/2*tau*a**2*e*e1*I + tau*a**2*e*e1*V - 1/4*tau*a**2*e*e2*u + 2*tau*a**2*e*g*u + 1/2*tau*a**2*e*g1 - 5/8*tau*a**2*e*u**3*x - 1/16*tau*a**2*e*u**2*x1 - 1/8*tau*a**2*e*u*u1*x + 3/2*tau*a**2*e*u*x*I - 1/4*tau*a**2*e1**2*u + 1/2*tau*a**2*e1*g - 3/16*tau*a**2*e1*u**2*x + 1/2*tau*a**2*e1*x*I - 1/8*tau*a**2*u**3*x**2 + 1/8*tau*a**2*u**3*y**2 - 1/4*tau*a**2*u**3*I - 1/8*tau*a**2*u**2*I1 + tau*a**2*u*v**2 + 1/2*tau*a**2*u*x**2*I - 1/2*tau*a**2*u*y**2*I + 5*tau*a**2*u*K2 + 1/2*tau*a**2*v*v1 + tau*a**2*K21 + 11/12*tau*a*a1*e**4 - tau*a*a1*e**2*I + 1/2*tau*a*a1*e**2*V + tau*a*a1*K2 - 6*tau*a*e*u*v*I - tau*a*e*v*I1 - tau*a*e*v1*I - tau*a*e1*v*I - tau*a1*e*v*I + 89/60*tau*e**6*u + 89/60*tau*e**5*e1 + 1/2*tau*e**4*u**3 + 1/6*tau*e**4*u*u1 - 11/2*tau*e**4*u*I - 5/4*tau*e**4*u*V - 11/12*tau*e**4*I1 - 5/24*tau*e**4*V1 + 4/3*tau*e**3*e1*u**2 + 1/6*tau*e**3*e1*u1 - 11/3*tau*e**3*e1*I - 5/6*tau*e**3*e1*V + 1/6*tau*e**3*e2*u - 2*tau*e**3*g*u - 1/3*tau*e**3*g1 + 1/4*tau*e**3*u**3*x + 1/24*tau*e**3*u**2*x1 + 1/12*tau*e**3*u*u1*x + 1/2*tau*e**2*e1**2*u - tau*e**2*e1*g + 1/8*tau*e**2*e1*u**2*x - 3*tau*e**2*u*K2 - 1/2*tau*e**2*K21 - tau*e*e1*K2 - 55/6*a**7*e + 55/4*a**6*v - 49/6*a**5*e**3 + 5/6*a**5*e*l*u - 103/12*a**5*e*u**2 + 5/12*a**5*e*u1 + a**5*e*I + 5/12*a**5*e1*l - 25/3*a**5*e1*u + 5/24*a**5*e2 + 55/6*a**5*g + 5/12*a**5*l*u*x - 25/6*a**5*u**2*x + 5/24*a**5*u*x1 + 5/24*a**5*u1*x + 5/12*a**4*a1*e*l - 25/3*a**4*a1*e*u - 25/6*a**4*a1*e1 + 5/24*a**4*a1*l*x - 25/6*a**4*a1*u*x + 5/48*a**4*a1*x1 + 5/24*a**4*a2*e + 5/48*a**4*a2*x + 49/4*a**4*e**2*v + 55/6*a**4*e*c - 5/12*a**4*e*l*u*y + 25/6*a**4*e*u**2*y - 5/24*a**4*e*u*y1 - 5/24*a**4*e*u1*y - 5/24*a**4*e1*l*y + 25/6*a**4*e1*u*y - 5/48*a**4*e1*y1 - 5/48*a**4*e2*y + 55/12*a**4*d1 - 55/12*a**4*d2 - 5/12*a**4*l*u*v - 5/24*a**4*l*u*x*y - 5/24*a**4*l*v1 + 109/24*a**4*u**2*v + 25/12*a**4*u**2*x*y + 25/6*a**4*u*v1 - 5/48*a**4*u*x*y1 - 5/48*a**4*u*x1*y - 5/24*a**4*u1*v - 5/48*a**4*u1*x*y - 3/2*a**4*v*I - 5/48*a**4*v2 + a**3*e**5 + 3/4*a**3*e**3*u**2 + a**3*e**3*I + a**3*e**2*e1*u - a**3*e**2*g + 1/2*a**3*e**2*u**2*x - 1/4*a**3*e*u**4 + a**3*e*u**2*I - 1/4*a**3*e1*u**3 + a**3*e1*u*I + 1/4*a**3*g*u**2 - a**3*g*I - 1/8*a**3*u**4*x + 1/2*a**3*u**2*x*I + a**2*a1*e**3*u + 1/2*a**2*a1*e**2*e1 + 1/2*a**2*a1*e**2*u*x - 1/4*a**2*a1*e*u**3 + a**2*a1*e*u*I - 1/8*a**2*a1*e1*u**2 + 1/2*a**2*a1*e1*I - 1/8*a**2*a1*u**3*x + 1/2*a**2*a1*u*x*I - 3/2*a**2*e**4*v - a**2*e**3*c - 1/2*a**2*e**3*u**2*y - 1/2*a**2*e**2*e1*u*y - 1/2*a**2*e**2*d1 + 1/2*a**2*e**2*d2 - 1/8*a**2*e**2*u**2*v - 1/4*a**2*e**2*u**2*x*y - 1/2*a**2*e**2*u*v1 - 3/2*a**2*e**2*v*I + 1/4*a**2*e*c*u**2 - a**2*e*c*I + 1/8*a**2*e*u**4*y - 1/2*a**2*e*u**2*y*I + 1/8*a**2*e1*u**3*y - 1/2*a**2*e1*u*y*I + 1/8*a**2*d1*u**2 - 1/2*a**2*d1*I - 1/8*a**2*d2*u**2 + 1/2*a**2*d2*I + 1/8*a**2*u**4*v + 1/16*a**2*u**4*x*y + 1/8*a**2*u**3*v1 - 1/2*a**2*u**2*v*I - 1/4*a**2*u**2*x*y*I - 1/2*a**2*u*v1*I

E3[3] = -1/32*tau**6*a*e + 1/32*tau**6*v - 1/64*tau**6*x*y + 1/8*tau**5*a**2*l + 3/64*tau**5*a**2*u + 5/32*tau**5*a*a1 - 1/8*tau**5*a*l*y + 1/32*tau**5*a*u*y + 1/32*tau**5*a*y1 - 1/4*tau**5*e**2*l + 17/64*tau**5*e**2*u + 3/32*tau**5*e*e1 + 1/8*tau**5*e*l*x - 7/32*tau**5*e*u*x - 1/32*tau**5*e*x1 - 1/16*tau**5*e1*x - 1/32*tau**5*u*x**2 + 1/32*tau**5*u*y**2 - 1/16*tau**5*u*I - 1/32*tau**5*I1 + 35/16*tau**4*a**3*e + 5/12*tau**4*a**3*x + 25/24*tau**4*a**2*e*y - 69/32*tau**4*a**2*v + 9/8*tau**4*a**2*x*y - 1/16*tau**4*a*e**3 - 1/8*tau**4*a*e**2*x - 3/2*tau**4*a*e*l**2 + 9/4*tau**4*a*e*l*u + 1/4*tau**4*a*e*l1 - 3/4*tau**4*a*e*u**2 - 1/8*tau**4*a*e*u1 - 1/4*tau**4*a*e*I + 5/16*tau**4*a*e1*u + 1/8*tau**4*a*e2 + 1/16*tau**4*a*g - 3/8*tau**4*a*l*u*x + 23/32*tau**4*a*u**2*x + 3/16*tau**4*a*u*x1 + 3/16*tau**4*a*u1*x - 5/8*tau**4*a*v*y + 5/16*tau**4*a*x*y**2 + 1/2*tau**4*a1*e*l - 11/16*tau**4*a1*e*u - 1/32*tau**4*a1*e1 + 5/32*tau**4*a1*u*x - 1/8*tau**4*a2*e + 3/32*tau**4*e**2*v + 1/16*tau**4*e*c - 3/8*tau**4*e*l*u*y + 25/32*tau**4*e*u**2*y + 3/16*tau**4*e*u*y1 + 3/16*tau**4*e*u1*y + 1/8*tau**4*e*v*x - 1/16*tau**4*e*x**2*y + 7/32*tau**4*e1*u*y + 1/32*tau**4*d1 - 1/32*tau**4*d2 - 1/32*tau**4*u**2*v + 3/64*tau**4*u**2*x*y + 1/32*tau**4*u*v1 + 1/4*tau**4*v*I - 1/8*tau**4*x*y*I + 67/6*tau**3*a**4*l - 113/12*tau**3*a**4*u - 191/24*tau**3*a**3*a1 + 79/12*tau**3*a**3*l*y - 29/16*tau**3*a**3*u*y - 43/24*tau**3*a**3*y1 - 5/4*tau**3*a**2*a1*y + 17/2*tau**3*a**2*e**2*l - 75/8*tau**3*a**2*e**2*u - 9/8*tau**3*a**2*e*e1 - 23/4*tau**3*a**2*e*l*x + 245/16*tau**3*a**2*e*u*x + 29/24*tau**3*a**2*e*x1 + 29/8*tau**3*a**2*e1*x - 1/8*tau**3*a**2*l*u**2 - 1/4*tau**3*a**2*l*u1 - 7/8*tau**3*a**2*l*x**2 - 7/8*tau**3*a**2*l*y**2 - tau**3*a**2*l*I + 7/96*tau**3*a**2*u**3 + 9/16*tau**3*a**2*u*u1 + 83/24*tau**3*a**2*u*x**2 + 13/12*tau**3*a**2*u*y**2 + 67/8*tau**3*a**2*u*I + 3/4*tau**3*a**2*u*V + 1/48*tau**3*a**2*u2 + 1/16*tau**3*a**2*x*x1 + 5/16*tau**3*a**2*y*y1 + 3*tau**3*a**2*I1 + 1/4*tau**3*a**2*V1 - 15/8*tau**3*a*a1*e**2 + 5/8*tau**3*a*a1*e*x + 7/16*tau**3*a*a1*u**2 + 1/8*tau**3*a*a1*u1 + 5/8*tau**3*a*a1*y**2 + 9/4*tau**3*a*a1*I + 1/4*tau**3*a*a1*V + 1/8*tau**3*a*a2*u - 3/2*tau**3*a*e**2*l*y + 39/16*tau**3*a*e**2*u*y + 3/8*tau**3*a*e**2*y1 + 9/8*tau**3*a*e*e1*y - 2*tau**3*a*e*l*v + tau**3*a*e*l*x*y - 3/2*tau**3*a*e*u*v + 3/4*tau**3*a*e*u*x*y - 1/4*tau**3*a*e*v1 - 1/4*tau**3*a*e*x*y1 - 1/4*tau**3*a*e*x1*y - 7/4*tau**3*a*e1*v + 9/8*tau**3*a*e1*x*y - tau**3*a*c*u - 1/4*tau**3*a*c1 + 1/8*tau**3*a*l*u**2*y + 1/2*tau**3*a*l*v*x - 1/2*tau**3*a*l*y*I - 1/16*tau**3*a*u**3*y - 1/16*tau**3*a*u**2*y1 - 1/16*tau**3*a*u*u1*y - 5/2*tau**3*a*u*v*x + 3/2*tau**3*a*u*x**2*y - 5/8*tau**3*a*u*y**3 + tau**3*a*u*y*I - 1/8*tau**3*a*v*x1 - 1/8*tau**3*a*v1*x + 5/8*tau**3*a*y*I1 + 1/8*tau**3*a*y1*I + 1/8*tau**3*a1**2*u + 3/8*tau**3*a1*e**2*y + 1/4*tau**3*a1*e*v - 5/8*tau**3*a1*e*x*y - 1/4*tau**3*a1*c - 1/8*tau**3*a1*v*x - 1/8*tau**3*a1*y*I - 14/3*tau**3*e**4*l + 179/24*tau**3*e**4*u + 41/8*tau**3*e**3*e1 + 7/3*tau**3*e**3*l*x - 51/16*tau**3*e**3*u*x - 7/12*tau**3*e**3*x1 - 13/8*tau**3*e**2*e1*x + 1/4*tau**3*e**2*l*u**2 - tau**3*e**2*l*I - 1/32*tau**3*e**2*u**3 + 1/8*tau**3*e**2*u*u1 - 3/8*tau**3*e**2*u*x**2 - 15/8*tau**3*e**2*u*I - 1/2*tau**3*e**2*u*V - 3/4*tau**3*e**2*I1 - 1/8*tau**3*e**2*V1 + 9/16*tau**3*e*e1*u**2 + 1/8*tau**3*e*e1*u1 - 1/8*tau**3*e*e1*x**2 - 5/4*tau**3*e*e1*I - 1/4*tau**3*e*e1*V + 1/8*tau**3*e*e2*u - tau**3*e*g*u - 1/4*tau**3*e*g1 - 1/8*tau**3*e*l*u**2*x + 1/2*tau**3*e*l*v*y + 1/2*tau**3*e*l*x*I + 7/16*tau**3*e*u**3*x + 1/16*tau**3*e*u**2*x1 + 1/16*tau**3*e*u*u1*x - 3/2*tau**3*e*u*v*y - 1/8*tau**3*e*u*x**3 + 1/2*tau**3*e*u*x*y**2 - 3/2*tau**3*e*u*x*I - 1/8*tau**3*e*v*y1 - 1/8*tau**3*e*v1*y - 1/8*tau**3*e*x*I1 - 1/8*tau**3*e*x1*I + 1/8*tau**3*e1**2*u - 1/4*tau**3*e1*g + 1/8*tau**3*e1*u**2*x - 1/8*tau**3*e1*v*y - 3/8*tau**3*e1*x*I + 1/16*tau**3*u**3*x**2 - 1/16*tau**3*u**3*y**2 + 1/8*tau**3*u**3*I + 1/16*tau**3*u**2*I1 - 1/2*tau**3*u*v**2 - 1/4*tau**3*u*x**2*I + 1/4*tau**3*u*y**2*I - tau**3*u*K2 - 1/4*tau**3*v*v1 - 1/4*tau**3*K21 - 341/12*tau**2*a**5*e + 31/32*tau**2*a**5*x - 7/32*tau**2*a**4*e*y + 199/8*tau**2*a**4*v - 10123/576*tau**2*a**4*x*y + 33/4*tau**2*a**3*e**3 - 5/4*tau**2*a**3*e**2*x + 1/12*tau**2*a**3*e*l*u + 7/8*tau**2*a**3*e*u**2 - 19/24*tau**2*a**3*e*u1 + 21/2*tau**2*a**3*e*I + tau**2*a**3*e*V + 133/12*tau**2*a**3*e1*l - 269/12*tau**2*a**3*e1*u - 139/24*tau**2*a**3*e2 - 3*tau**2*a**3*g + 125/8*tau**2*a**3*l*u*x - 5/8*tau**2*a**3*l*x1 - 277/8*tau**2*a**3*u**2*x - 113/16*tau**2*a**3*u*x1 - 137/16*tau**2*a**3*u1*x - 3/8*tau**2*a**3*v*y - tau**2*a**3*x*y**2 + 5/16*tau**2*a**3*x2 - 41/4*tau**2*a**2*a1*e*l + 99/4*tau**2*a**2*a1*e*u - 7/2*tau**2*a**2*a1*e1 - 11/8*tau**2*a**2*a1*l*x - 167/16*tau**2*a**2*a1*u*x + 5/8*tau**2*a**2*a1*x1 + 39/8*tau**2*a**2*a2*e + 5/16*tau**2*a**2*a2*x + 7/4*tau**2*a**2*e**3*y - 9*tau**2*a**2*e**2*v + 19/8*tau**2*a**2*e**2*x*y - 8*tau**2*a**2*e*c + 123/8*tau**2*a**2*e*l*u*y - 3/8*tau**2*a**2*e*l*y1 - 127/4*tau**2*a**2*e*u**2*y - 115/16*tau**2*a**2*e*u*y1 - 127/16*tau**2*a**2*e*u1*y + 15/8*tau**2*a**2*e*v*x - tau**2*a**2*e*x**2*y + 3/16*tau**2*a**2*e*y2 - 9/8*tau**2*a**2*e1*l*y - 21/16*tau**2*a**2*e1*u*y + 3/8*tau**2*a**2*e1*y1 + 7/16*tau**2*a**2*e2*y - 1/2*tau**2*a**2*c*x - 7/4*tau**2*a**2*g*y - 11/4*tau**2*a**2*d1 + 7/4*tau**2*a**2*d2 + 2*tau**2*a**2*l*u*v - 1/4*tau**2*a**2*l*u*x*y + 1/8*tau**2*a**2*l*v1 - 83/16*tau**2*a**2*u**2*v + 39/8*tau**2*a**2*u**2*x*y - 11/4*tau**2*a**2*u*v1 - 3/16*tau**2*a**2*u*x*y1 + 9/16*tau**2*a**2*u*x1*y - 1/2*tau**2*a**2*u1*v + 1/8*tau**2*a**2*u1*x*y + 1/4*tau**2*a**2*v*x**2 - 1/4*tau**2*a**2*v*y**2 - 41/4*tau**2*a**2*v*I - tau**2*a**2*v*V + 1/16*tau**2*a**2*v2 - 1/4*tau**2*a**2*x**3*y + 1/4*tau**2*a**2*x*y**3 + 11/2*tau**2*a**2*x*y*I + 1/2*tau**2*a**2*x*y*V + 5/2*tau**2*a*a1**2*e + 3/2*tau**2*a*a1*e*l*y - 17/2*tau**2*a*a1*e*u*y - 3/4*tau**2*a*a1*e*y1 + 11/8*tau**2*a*a1*e1*y + tau**2*a*a1*l*v - 11/2*tau**2*a*a1*u*v + 25/8*tau**2*a*a1*u*x*y - 1/2*tau**2*a*a1*v1 - 3/4*tau**2*a*a2*e*y - 1/2*tau**2*a*a2*v + 11/24*tau**2*a*e**5 - 1/4*tau**2*a*e**4*x + 1/3*tau**2*a*e**3*l*u - 9/8*tau**2*a*e**3*u**2 - 1/6*tau**2*a*e**3*u1 - 9/2*tau**2*a*e**3*I - 1/2*tau**2*a*e**3*V - tau**2*a*e**2*e1*l + 11/4*tau**2*a*e**2*e1*u + 1/2*tau**2*a*e**2*e2 - tau**2*a*e**2*g + 2*tau**2*a*e**2*u**2*x - 15/8*tau**2*a*e**2*v*y + 3/2*tau**2*a*e*e1**2 + 1/2*tau**2*a*e*e1*l*x + 9/2*tau**2*a*e*e1*u*x - 1/4*tau**2*a*e*e1*x1 - 1/4*tau**2*a*e*e2*x - 5/4*tau**2*a*e*c*y + 1/4*tau**2*a*e*g*x + 1/2*tau**2*a*e*l**2*u**2 - 7/4*tau**2*a*e*l*u**3 - tau**2*a*e*l*u*u1 + 1/4*tau**2*a*e*l*u*x**2 - 7/4*tau**2*a*e*l*u*y**2 + 2*tau**2*a*e*l*u*I + tau**2*a*e*l*I1 - 1/4*tau**2*a*e*l1*u**2 + 27/32*tau**2*a*e*u**4 + 15/8*tau**2*a*e*u**2*u1 + 47/8*tau**2*a*e*u**2*x**2 + 43/8*tau**2*a*e*u**2*y**2 - 13/4*tau**2*a*e*u**2*I + 1/4*tau**2*a*e*u*u2 - 1/4*tau**2*a*e*u*x*x1 + 7/4*tau**2*a*e*u*y*y1 - 5/2*tau**2*a*e*u*I1 + 1/4*tau**2*a*e*u1**2 - 1/8*tau**2*a*e*u1*x**2 + 7/8*tau**2*a*e*u1*y**2 - tau**2*a*e*u1*I - 1/2*tau**2*a*e*v**2 - 1/2*tau**2*a*e*I2 - tau**2*a*e*K2 + 5/4*tau**2*a*e1**2*x - tau**2*a*e1*l*I - 1/4*tau**2*a*e1*u**3 + 1/4*tau**2*a*e1*u*u1 + 25/8*tau**2*a*e1*u*x**2 - 5/4*tau**2*a*e1*u*y**2 + 7/2*tau**2*a*e1*u*I + tau**2*a*e1*I1 - 1/8*tau**2*a*e2*u**2 + 1/2*tau**2*a*e2*I + 2*tau**2*a*c*v - tau**2*a*c*x*y - 1/8*tau**2*a*g*u**2 + 1/2*tau**2*a*g*I - 5/8*tau**2*a*d1*y + 5/8*tau**2*a*d2*y + 3/8*tau**2*a*l*u**3*x - 3/2*tau**2*a*l*u*v*y - 3/2*tau**2*a*l*u*x*I - 11/16*tau**2*a*u**4*x - 3/16*tau**2*a*u**3*x1 - 3/16*tau**2*a*u**2*u1*x + 9/2*tau**2*a*u**2*v*y + 7/4*tau**2*a*u**2*x**3 - 19/8*tau**2*a*u**2*x*y**2 + 25/4*tau**2*a*u**2*x*I + 3/4*tau**2*a*u*v*y1 + 1/8*tau**2*a*u*v1*y + 7/4*tau**2*a*u*x*I1 + 3/4*tau**2*a*u*x1*I + 3/4*tau**2*a*u1*v*y + 3/4*tau**2*a*u1*x*I - 5/4*tau**2*a1**2*e*y - 1/2*tau**2*a1**2*v + 13/3*tau**2*a1*e**3*l - 143/12*tau**2*a1*e**3*u - 11/2*tau**2*a1*e**2*e1 - 7/4*tau**2*a1*e**2*u*x - 7/8*tau**2*a1*e*e1*x - 1/2*tau**2*a1*e*l*u**2 + tau**2*a1*e*l*I + 3/4*tau**2*a1*e*u**3 + 1/4*tau**2*a1*e*u*u1 - 3/4*tau**2*a1*e*u*x**2 + 17/8*tau**2*a1*e*u*y**2 - 9/2*tau**2*a1*e*u*I - tau**2*a1*e*I1 + 1/16*tau**2*a1*e1*u**2 - 1/4*tau**2*a1*e1*I - 1/8*tau**2*a1*u**3*x + 3/4*tau**2*a1*u*v*y + 1/2*tau**2*a1*u*x*I - 13/6*tau**2*a2*e**3 + 1/8*tau**2*a2*e*u**2 - 1/2*tau**2*a2*e*I - 11/24*tau**2*e**4*v + 11/48*tau**2*e**4*x*y - 27/4*tau**2*e**3*l*u*y + 1/4*tau**2*e**3*l*y1 + 147/8*tau**2*e**3*u**2*y + 21/8*tau**2*e**3*u*y1 + 27/8*tau**2*e**3*u1*y + 3/8*tau**2*e**3*v*x - 1/8*tau**2*e**3*y2 + 75/8*tau**2*e**2*e1*u*y - 3/8*tau**2*e**2*e1*y1 + 1/4*tau**2*e**2*c*x + tau**2*e**2*l*u*v - 59/16*tau**2*e**2*u**2*v + 21/8*tau**2*e**2*u**2*x*y - 1/2*tau**2*e**2*u*v1 - 1/2*tau**2*e**2*u1*v + 19/4*tau**2*e**2*v*I + 1/2*tau**2*e**2*v*V - 2*tau**2*e**2*x*y*I - 1/4*tau**2*e**2*x*y*V + tau**2*e*e1*l*v - 9/2*tau**2*e*e1*u*v + 9/8*tau**2*e*e1*u*x*y - 1/2*tau**2*e*e1*v1 - 1/2*tau**2*e*e2*v - 1/8*tau**2*e*c*u**2 + 1/2*tau**2*e*c*I + tau**2*e*g*v - 1/2*tau**2*e*g*x*y + 1/8*tau**2*e*d1*x - 1/8*tau**2*e*d2*x + 3/8*tau**2*e*l*u**3*y + 3/2*tau**2*e*l*u*v*x - 3/2*tau**2*e*l*u*y*I - 13/16*tau**2*e*u**4*y - 3/16*tau**2*e*u**3*y1 - 3/16*tau**2*e*u**2*u1*y - 9/2*tau**2*e*u**2*v*x + 7/8*tau**2*e*u**2*x**2*y - 3/4*tau**2*e*u**2*y**3 + 19/4*tau**2*e*u**2*y*I - 3/4*tau**2*e*u*v*x1 - 5/8*tau**2*e*u*v1*x + 3/4*tau**2*e*u*y*I1 + 3/4*tau**2*e*u*y1*I - 3/4*tau**2*e*u1*v*x + 3/4*tau**2*e*u1*y*I - 1/2*tau**2*e1**2*v - 1/4*tau**2*e1*u**3*y - 3/4*tau**2*e1*u*v*x + tau**2*e1*u*y*I - 1/16*tau**2*d1*u**2 + 1/4*tau**2*d1*I + 1/16*tau**2*d2*u**2 - 1/4*tau**2*d2*I - 1/32*tau**2*u**4*v - 3/64*tau**2*u**4*x*y - 1/16*tau**2*u**3*v1 + 1/4*tau**2*u**2*x*y*I + 1/4*tau**2*u*v1*I + 1/2*tau**2*v**3 - 1/4*tau**2*v**2*x*y + tau**2*v*K2 - 1/2*tau**2*x*y*K2 - 3647/60*tau*a**6*u - 331/30*tau*a**5*a1 + 5/48*tau*a**5*l*y - 717/8*tau*a**5*u*y + 25/4*tau*a**5*y1 - 1243/48*tau*a**4*a1*y + 699/8*tau*a**4*e**2*u - 19/6*tau*a**4*e*e1 + 5/48*tau*a**4*e*l*x - 677/8*tau*a**4*e*u*x + 25/4*tau*a**4*e*x1 - 1363/48*tau*a**4*e1*x + 9/8*tau*a**4*l*u**2 + 5/12*tau*a**4*l*u1 + 5/96*tau*a**4*l*x**2 - 5/96*tau*a**4*l*y**2 + 5/12*tau*a**4*l1*u - 293/24*tau*a**4*u**3 - 221/48*tau*a**4*u*u1 - 239/8*tau*a**4*u*x**2 + 215/8*tau*a**4*u*y**2 - 1235/6*tau*a**4*u*I - 16/3*tau*a**4*u*J - 217/6*tau*a**4*u*V + 5/24*tau*a**4*u2 + 2395/576*tau*a**4*x*x1 - 2395/576*tau*a**4*y*y1 - 197/3*tau*a**4*I1 - 4/3*tau*a**4*J1 - 10*tau*a**4*V1 + 425/12*tau*a**3*a1*e**2 + 2*tau*a**3*a1*e*x + 29/12*tau*a**3*a1*l*u + 5/12*tau*a**3*a1*l1 - 697/24*tau*a**3*a1*u**2 - 125/24*tau*a**3*a1*u1 + 1/2*tau*a**3*a1*x**2 - 2*tau*a**3*a1*y**2 - 91*tau*a**3*a1*I - 8/3*tau*a**3*a1*J - 53/3*tau*a**3*a1*V + 5/12*tau*a**3*a2*l - 53/12*tau*a**3*a2*u + 5/24*tau*a**3*a3 + 45/4*tau*a**3*e**2*u*y - 3/4*tau*a**3*e**2*y1 - 2*tau*a**3*e*e1*y + 251/2*tau*a**3*e*u*v - 10*tau*a**3*e*u*x*y + 74/3*tau*a**3*e*v1 + 127/6*tau*a**3*e1*v - 2*tau*a**3*e1*x*y + 50*tau*a**3*c*u + 35/3*tau*a**3*c1 - 3/4*tau*a**3*l*u**2*y - 5/24*tau*a**3*l*u*y1 - 5/24*tau*a**3*l*u1*y - 5/24*tau*a**3*l1*u*y + 247/48*tau*a**3*u**3*y + 59/48*tau*a**3*u**2*y1 + 95/24*tau*a**3*u*u1*y - 39/4*tau*a**3*u*v*x - 5/2*tau*a**3*u*x**2*y + 5/2*tau*a**3*u*y**3 + 57/2*tau*a**3*u*y*I + 3*tau*a**3*u*y*V - 5/48*tau*a**3*u*y2 - 5/24*tau*a**3*u1*y1 - 5/48*tau*a**3*u2*y - tau*a**3*v1*x - 3/2*tau*a**3*y*I1 - 3/4*tau*a**3*y1*I + 1/4*tau*a**2*a1**2*l - 9*tau*a**2*a1**2*u + 5/8*tau*a**2*a1*a2 + 4*tau*a**2*a1*e**2*y + 85/2*tau*a**2*a1*e*v - 2*tau*a**2*a1*e*x*y + 20*tau*a**2*a1*c + 3/8*tau*a**2*a1*l*u*y + 119/16*tau*a**2*a1*u**2*y - 5/16*tau*a**2*a1*u*y1 + 1/16*tau*a**2*a1*u1*y - 1/2*tau*a**2*a1*v*x - 1/2*tau*a**2*a1*x**2*y + 1/2*tau*a**2*a1*y**3 + 41/4*tau*a**2*a1*y*I + tau*a**2*a1*y*V + 3/8*tau*a**2*a2*u*y - 3403/48*tau*a**2*e**4*u - 589/12*tau*a**2*e**3*e1 + 59/4*tau*a**2*e**3*u*x - 3/4*tau*a**2*e**3*x1 + 3/2*tau*a**2*e**2*e1*x + 3/8*tau*a**2*e**2*l*u**2 + 1/4*tau*a**2*e**2*l*u1 + 1/4*tau*a**2*e**2*l1*u - 25/4*tau*a**2*e**2*u**3 - 85/16*tau*a**2*e**2*u*u1 + 3/4*tau*a**2*e**2*u*x**2 - 15/4*tau*a**2*e**2*u*y**2 + 156*tau*a**2*e**2*u*I + 5*tau*a**2*e**2*u*J + 135/4*tau*a**2*e**2*u*V + 1/8*tau*a**2*e**2*u2 - 1/2*tau*a**2*e**2*x*x1 + 1/2*tau*a**2*e**2*y*y1 + 79/2*tau*a**2*e**2*I1 + tau*a**2*e**2*J1 + 15/2*tau*a**2*e**2*V1 + 1/4*tau*a**2*e*e1*l*u + 1/4*tau*a**2*e*e1*l1 - 159/8*tau*a**2*e*e1*u**2 - 41/8*tau*a**2*e*e1*u1 - 2*tau*a**2*e*e1*x**2 + 1/2*tau*a**2*e*e1*y**2 + 70*tau*a**2*e*e1*I + 2*tau*a**2*e*e1*J + 14*tau*a**2*e*e1*V + 1/4*tau*a**2*e*e2*l - 17/4*tau*a**2*e*e2*u + 1/8*tau*a**2*e*e3 + 75/2*tau*a**2*e*g*u + 10*tau*a**2*e*g1 - 5/4*tau*a**2*e*l*u**2*x + 1/8*tau*a**2*e*l*u*x1 + 1/8*tau*a**2*e*l*u1*x + 1/8*tau*a**2*e*l1*u*x - 7/48*tau*a**2*e*u**3*x + 5/16*tau*a**2*e*u**2*x1 - 17/8*tau*a**2*e*u*u1*x + 9/4*tau*a**2*e*u*v*y - 5/2*tau*a**2*e*u*x**3 + 5/2*tau*a**2*e*u*x*y**2 + 57/2*tau*a**2*e*u*x*I + 3*tau*a**2*e*u*x*V + 1/16*tau*a**2*e*u*x2 + 1/8*tau*a**2*e*u1*x1 + 1/16*tau*a**2*e*u2*x + tau*a**2*e*v1*y - 3/2*tau*a**2*e*x*I1 - 3/4*tau*a**2*e*x1*I - 1/4*tau*a**2*e1**2*l - 1/2*tau*a**2*e1**2*u + 3/8*tau*a**2*e1*e2 + 6*tau*a**2*e1*g - 9/8*tau*a**2*e1*l*u*x + 85/16*tau*a**2*e1*u**2*x + 11/16*tau*a**2*e1*u*x1 + 1/16*tau*a**2*e1*u1*x + 1/2*tau*a**2*e1*v*y - 1/2*tau*a**2*e1*x**3 + 1/2*tau*a**2*e1*x*y**2 + 41/4*tau*a**2*e1*x*I + tau*a**2*e1*x*V + 1/8*tau*a**2*e2*u*x - 15/2*tau*a**2*c*u*y - 1/2*tau*a**2*c1*y - 2*tau*a**2*g*u*x + 1/2*tau*a**2*g1*x + 1/6*tau*a**2*l**2*u**3 - 1/4*tau*a**2*l*u**4 - 1/4*tau*a**2*l*u**2*u1 - 3/4*tau*a**2*l*u**2*x**2 - 1/4*tau*a**2*l*u**2*y**2 - 1/2*tau*a**2*l*u**2*I - 1/4*tau*a**2*l*u*I1 - 1/12*tau*a**2*l1*u**3 - 13/64*tau*a**2*u**5 + 1/16*tau*a**2*u**3*u1 + 19/8*tau*a**2*u**3*x**2 - 3/2*tau*a**2*u**3*y**2 - 15/8*tau*a**2*u**3*I - 3/4*tau*a**2*u**3*V + 1/16*tau*a**2*u**2*u2 + 15/16*tau*a**2*u**2*x*x1 - 5/16*tau*a**2*u**2*y*y1 - 1/4*tau*a**2*u**2*I1 - 1/4*tau*a**2*u**2*V1 + 3/16*tau*a**2*u*u1*x**2 - 9/16*tau*a**2*u*u1*y**2 + 5/4*tau*a**2*u*u1*I + 71/4*tau*a**2*u*v**2 + 2*tau*a**2*u*v*x*y - 1/2*tau*a**2*u*x**4 + 1/2*tau*a**2*u*x**2*y**2 + 19/2*tau*a**2*u*x**2*I + tau*a**2*u*x**2*V - 1/2*tau*a**2*u*y**4 - 19/2*tau*a**2*u*y**2*I - tau*a**2*u*y**2*V + 1/4*tau*a**2*u*I2 + 5*tau*a**2*u*K1 + 95/2*tau*a**2*u*K2 + 1/8*tau*a**2*u1*I1 + 9*tau*a**2*v*v1 + 1/2*tau*a**2*v1*x*y - 1/2*tau*a**2*x**2*I1 - 1/2*tau*a**2*x*x1*I + 1/2*tau*a**2*y**2*I1 + 1/2*tau*a**2*y*y1*I + tau*a**2*K11 + 10*tau*a**2*K21 + 3/2*tau*a*a1**2*u*y - 145/8*tau*a*a1*e**4 - 7/8*tau*a*a1*e**2*u**2 + 59/2*tau*a*a1*e**2*I + tau*a*a1*e**2*J + 7*tau*a*a1*e**2*V - 5/2*tau*a*a1*e*e1*u - 1/2*tau*a*a1*e*e2 + 6*tau*a*a1*e*g + 51/8*tau*a*a1*e*u**2*x - 1/4*tau*a*a1*e*u*x1 - 1/4*tau*a*a1*e*u1*x + tau*a*a1*e1**2 + 9/2*tau*a*a1*e1*u*x - 2*tau*a*a1*c*y - 19/32*tau*a*a1*u**4 - 1/8*tau*a*a1*u**2*u1 + 13/4*tau*a*a1*u**2*x**2 - 17/8*tau*a*a1*u**2*y**2 + 15/4*tau*a*a1*u**2*I - 1/4*tau*a*a1*u**2*V + 3/2*tau*a*a1*u*I1 + 1/2*tau*a*a1*u1*I + 5/2*tau*a*a1*v**2 + tau*a*a1*K1 + 9*tau*a*a1*K2 - 1/2*tau*a*a2*e*e1 - 1/4*tau*a*a2*e*u*x - 1/8*tau*a*a2*u**3 + 1/2*tau*a*a2*u*I + 23/8*tau*a*e**4*u*y - 89/2*tau*a*e**3*u*v - 23/3*tau*a*e**3*v1 - 43/2*tau*a*e**2*e1*v - 6*tau*a*e**2*c*u - tau*a*e**2*c1 + 69/16*tau*a*e**2*u**3*y + 3/8*tau*a*e**2*u**2*y1 + 3/4*tau*a*e**2*u*u1*y - 21/4*tau*a*e**2*u*v*x - 12*tau*a*e**2*u*y*I - 3/2*tau*a*e**2*u*y*V - 5*tau*a*e*e1*c + 39/8*tau*a*e*e1*u**2*y + 3/4*tau*a*e*e1*u*y1 + 3/4*tau*a*e*e1*u1*y + 3/4*tau*a*e*e2*u*y - 19/2*tau*a*e*c*u*x - 9/2*tau*a*e*g*u*y - 3/2*tau*a*e*d1*u - 9/2*tau*a*e*d2*u - tau*a*e*d21 + 9/2*tau*a*e*u**3*v - 7/4*tau*a*e*u**3*x*y + 11/4*tau*a*e*u**2*v1 + 1/4*tau*a*e*u**2*x*y1 + 1/4*tau*a*e*u**2*x1*y + tau*a*e*u*u1*v + 1/2*tau*a*e*u*u1*x*y - 48*tau*a*e*u*v*I - 6*tau*a*e*u*v*V + 1/2*tau*a*e*u*v2 + 1/2*tau*a*e*u1*v1 - 6*tau*a*e*v*I1 - tau*a*e*v*V1 - 9*tau*a*e*v1*I - tau*a*e*v1*V - 3/4*tau*a*e1**2*u*y - 2*tau*a*e1*c*x - 3/2*tau*a*e1*d1 + 1/2*tau*a*e1*d2 + 11/4*tau*a*e1*u**2*v - 23/8*tau*a*e1*u**2*x*y - 1/2*tau*a*e1*u*v1 + 1/2*tau*a*e1*u1*v - 9*tau*a*e1*v*I - tau*a*e1*v*V + 1/2*tau*a*e2*u*v + tau*a*c*u**3 - 2*tau*a*c*u*x**2 + 2*tau*a*c*u*y**2 - 8*tau*a*c*u*I - 2*tau*a*c*I1 + 1/4*tau*a*c1*u**2 - tau*a*c1*I - 6*tau*a*g*u*v - tau*a*g*v1 - tau*a*g1*v - 7/4*tau*a*d1*u*x + 7/4*tau*a*d2*u*x + 1/32*tau*a*u**5*y + 1/32*tau*a*u**4*y1 + 1/16*tau*a*u**3*u1*y - tau*a*u**3*v*x - 3/2*tau*a*u**3*x**2*y + 5/8*tau*a*u**3*y**3 - tau*a*u**3*y*I + 1/8*tau*a*u**2*v*x1 - 13/8*tau*a*u**2*v1*x - 5/8*tau*a*u**2*y*I1 - 1/8*tau*a*u**2*y1*I + 1/4*tau*a*u*u1*v*x - 1/4*tau*a*u*u1*y*I - 3/2*tau*a*u*v**2*y - 3*tau*a*u*y*K2 - tau*a1**2*e**2*u - tau*a1**2*e*e1 - 3/4*tau*a1**2*e*u*x - 1/8*tau*a1**2*u**3 + 1/2*tau*a1**2*u*I + 11/24*tau*a1*e**4*y - 37/6*tau*a1*e**3*v + 23/8*tau*a1*e**2*u**2*y - 4*tau*a1*e**2*y*I - 1/2*tau*a1*e**2*y*V + 5/2*tau*a1*e*e1*u*y - tau*a1*e*g*y + 1/2*tau*a1*e*d1 - 3/2*tau*a1*e*d2 - 5/4*tau*a1*e*u**2*v + 11/8*tau*a1*e*u**2*x*y + 1/2*tau*a1*e*u*v1 - 1/2*tau*a1*e*u1*v - 9*tau*a1*e*v*I - tau*a1*e*v*V + 1/4*tau*a1*c*u**2 - tau*a1*c*I - tau*a1*g*v + 1/8*tau*a1*u**2*v*x + 1/8*tau*a1*u**2*y*I - 1/2*tau*a1*v**2*y - tau*a1*y*K2 - 1/2*tau*a2*e*u*v + 5273/240*tau*e**6*u + 2719/120*tau*e**5*e1 + 11/8*tau*e**5*u*x + 11/24*tau*e**4*e1*x - tau*e**4*l*u**2 - 1/6*tau*e**4*l*u1 - 1/6*tau*e**4*l1*u + 115/24*tau*e**4*u**3 + 5/3*tau*e**4*u*u1 + 11/24*tau*e**4*u*x**2 - 11/24*tau*e**4*u*y**2 - 287/4*tau*e**4*u*I - 5/2*tau*e**4*u*J - 31/2*tau*e**4*u*V - 1/12*tau*e**4*u2 - 109/8*tau*e**4*I1 - 5/12*tau*e**4*J1 - 67/24*tau*e**4*V1 - 5/3*tau*e**3*e1*l*u - 1/6*tau*e**3*e1*l1 + 121/8*tau*e**3*e1*u**2 + 11/6*tau*e**3*e1*u1 - 101/2*tau*e**3*e1*I - 5/3*tau*e**3*e1*J - 32/3*tau*e**3*e1*V - 1/6*tau*e**3*e2*l + 5/3*tau*e**3*e2*u - 1/12*tau*e**3*e3 - 51/2*tau*e**3*g*u - 14/3*tau*e**3*g1 - 1/2*tau*e**3*l*u**2*x - 1/12*tau*e**3*l*u*x1 - 1/12*tau*e**3*l*u1*x - 1/12*tau*e**3*l1*u*x + 71/16*tau*e**3*u**3*x + 7/24*tau*e**3*u**2*x1 + 5/6*tau*e**3*u*u1*x - 9/4*tau*e**3*u*v*y - 12*tau*e**3*u*x*I - 3/2*tau*e**3*u*x*V - 1/24*tau*e**3*u*x2 - 1/12*tau*e**3*u1*x1 - 1/24*tau*e**3*u2*x - 1/2*tau*e**2*e1**2*l + 6*tau*e**2*e1**2*u - 1/4*tau*e**2*e1*e2 - 13*tau*e**2*e1*g - 1/4*tau*e**2*e1*l*u*x + 7/2*tau*e**2*e1*u**2*x - 1/8*tau*e**2*e1*u*x1 - 1/8*tau*e**2*e1*u1*x - 4*tau*e**2*e1*x*I - 1/2*tau*e**2*e1*x*V - 3/2*tau*e**2*c*u*y - 3*tau*e**2*g*u*x - 15/64*tau*e**2*u**5 - 1/8*tau*e**2*u**3*u1 + 7/8*tau*e**2*u**3*x**2 - 5/4*tau*e**2*u**3*y**2 + 39/8*tau*e**2*u**3*I + 1/2*tau*e**2*u**3*V + 5/4*tau*e**2*u**2*I1 + 1/8*tau*e**2*u**2*V1 + 1/2*tau*e**2*u*u1*I - 31/4*tau*e**2*u*v**2 - 4*tau*e**2*u*x**2*I - 1/2*tau*e**2*u*x**2*V + 4*tau*e**2*u*y**2*I + 1/2*tau*e**2*u*y**2*V - 3*tau*e**2*u*K1 - 55/2*tau*e**2*u*K2 - 3*tau*e**2*v*v1 - 1/2*tau*e**2*K11 - 5*tau*e**2*K21 + 1/2*tau*e*e1**2*u*x - tau*e*e1*g*x - 21/32*tau*e*e1*u**4 - 1/8*tau*e*e1*u**2*u1 + 5/8*tau*e*e1*u**2*x**2 - 5/4*tau*e*e1*u**2*y**2 + 21/4*tau*e*e1*u**2*I + 1/4*tau*e*e1*u**2*V + 1/2*tau*e*e1*u*I1 + 1/2*tau*e*e1*u1*I - 5/2*tau*e*e1*v**2 - tau*e*e1*K1 - 9*tau*e*e1*K2 - 1/8*tau*e*e2*u**3 + 1/2*tau*e*e2*u*I + 6*tau*e*c*u*v + tau*e*c*v1 + tau*e*c1*v + tau*e*g*u**3 - tau*e*g*u*x**2 + tau*e*g*u*y**2 - 6*tau*e*g*u*I - tau*e*g*I1 + 1/4*tau*e*g1*u**2 - tau*e*g1*I - 3/4*tau*e*d1*u*y + 3/4*tau*e*d2*u*y - 7/32*tau*e*u**5*x - 1/32*tau*e*u**4*x1 - 1/16*tau*e*u**3*u1*x + 1/8*tau*e*u**3*x**3 - 1/2*tau*e*u**3*x*y**2 + 3/2*tau*e*u**3*x*I + 1/8*tau*e*u**2*v*y1 - 5/8*tau*e*u**2*v1*y + 1/8*tau*e*u**2*x*I1 + 1/8*tau*e*u**2*x1*I + 1/4*tau*e*u*u1*v*y + 1/4*tau*e*u*u1*x*I - 3/2*tau*e*u*v**2*x - 3*tau*e*u*x*K2 - 1/8*tau*e1**2*u**3 + 1/2*tau*e1**2*u*I + tau*e1*c*v + 1/4*tau*e1*g*u**2 - tau*e1*g*I - 1/16*tau*e1*u**4*x + 1/8*tau*e1*u**2*v*y + 3/8*tau*e1*u**2*x*I - 1/2*tau*e1*v**2*x - tau*e1*x*K2 - 1/32*tau*u**5*x**2 + 1/32*tau*u**5*y**2 - 1/16*tau*u**5*I - 1/32*tau*u**4*I1 + 1/2*tau*u**3*v**2 + 1/4*tau*u**3*x**2*I - 1/4*tau*u**3*y**2*I + tau*u**3*K2 + 1/4*tau*u**2*v*v1 + 1/4*tau*u**2*K21 - 1/2*tau*u*v**2*x**2 + 1/2*tau*u*v**2*y**2 - 3*tau*u*v**2*I - tau*u*x**2*K2 + tau*u*y**2*K2 - 1/2*tau*v**2*I1 - tau*v*v1*I - 5/12*k2*a**5*e + 5/24*k2*a**4*v - 197/3*a**7*e + 195/2*a**6*v - 355/6*a**5*e**3 - 5/12*a**5*e*l**2 + 49/3*a**5*e*l*u - 5/12*a**5*e*l1 - 293/6*a**5*e*u**2 + 49/6*a**5*e*u1 - 5/48*a**5*e*x**2 - 5/48*a**5*e*y**2 + 22*a**5*e*I + 2*a**5*e*V + 95/12*a**5*e1*l - 305/6*a**5*e1*u + 95/24*a**5*e2 + 209/3*a**5*g - 5/24*a**5*l**2*x + 95/12*a**5*l*u*x - 5/24*a**5*l*x1 - 5/24*a**5*l1*x - 299/12*a**5*u**2*x + 95/24*a**5*u*x1 + 95/24*a**5*u1*x - 5/96*a**5*x**3 - 5/96*a**5*x*y**2 - 5/96*a**5*x2 + 95/12*a**4*a1*e*l - 251/6*a**4*a1*e*u - 293/12*a**4*a1*e1 + 95/24*a**4*a1*l*x - 287/12*a**4*a1*u*x + 95/48*a**4*a1*x1 + 95/24*a**4*a2*e + 95/48*a**4*a2*x + 355/4*a**4*e**2*v + 173/3*a**4*e*c + 5/24*a**4*e*l**2*y - 95/12*a**4*e*l*u*y + 5/24*a**4*e*l*y1 + 5/24*a**4*e*l1*y + 62/3*a**4*e*u**2*y - 95/24*a**4*e*u*y1 - 95/24*a**4*e*u1*y + 5/96*a**4*e*x**2*y + 5/96*a**4*e*y**3 + 5/96*a**4*e*y2 - 95/24*a**4*e1*l*y + 281/12*a**4*e1*u*y - 95/48*a**4*e1*y1 - 95/48*a**4*e2*y + 197/6*a**4*d1 - 197/6*a**4*d2 + 5/24*a**4*l**2*v + 5/48*a**4*l**2*x*y - 26/3*a**4*l*u*v - 95/24*a**4*l*u*x*y - 95/24*a**4*l*v1 + 5/48*a**4*l*x*y1 + 5/48*a**4*l*x1*y + 5/24*a**4*l1*v + 5/48*a**4*l1*x*y + 245/12*a**4*u**2*v + 263/24*a**4*u**2*x*y + 275/12*a**4*u*v1 - 95/48*a**4*u*x*y1 - 95/48*a**4*u*x1*y - 13/3*a**4*u1*v - 95/48*a**4*u1*x*y + 5/96*a**4*v*x**2 + 5/96*a**4*v*y**2 - 33*a**4*v*I - 3*a**4*v*V - 95/48*a**4*v2 + 5/192*a**4*x**3*y + 5/192*a**4*x*y**3 + 5/192*a**4*x*y2 + 25/576*a**4*x1*y1 + 5/192*a**4*x2*y + a**3*a1**2*e + 1/2*a**3*a1**2*x - 5*a**3*a1*e*u*y - 2*a**3*a1*e1*y - 25/2*a**3*a1*u*v - 5/2*a**3*a1*u*x*y - 3/2*a**3*a1*v1 + 89/12*a**3*e**5 - 3/2*a**3*e**3*l*u + 9/2*a**3*e**3*u**2 - 3/4*a**3*e**3*u1 + 14*a**3*e**3*I + a**3*e**3*V - a**3*e**2*e1*l + 7/2*a**3*e**2*e1*u - 1/2*a**3*e**2*e2 - 9/2*a**3*e**2*g - a**3*e**2*l*u*x - 1/2*a**3*e**2*u**2*x - 1/2*a**3*e**2*u*x1 - 1/2*a**3*e**2*u1*x - a**3*e*e1**2 - 5*a**3*e*e1*u*x + a**3*e*l*u**3 - 2*a**3*e*l*u*I + 7/16*a**3*e*u**4 + 3/2*a**3*e*u**2*u1 - 3*a**3*e*u**2*x**2 + 3*a**3*e*u**2*y**2 + 33/2*a**3*e*u**2*I + 2*a**3*e*u**2*V - 2*a**3*e*u*I1 - a**3*e*u1*I - a**3*e*v**2 - 2*a**3*e*K2 - 1/2*a**3*e1**2*x + 3/4*a**3*e1*l*u**2 - a**3*e1*l*I + 3/4*a**3*e1*u*u1 - a**3*e1*u*x**2 + 5/2*a**3*e1*u*y**2 + 18*a**3*e1*u*I + 2*a**3*e1*u*V - a**3*e1*I1 + 1/8*a**3*e2*u**2 - 1/2*a**3*e2*I + 12*a**3*c*v - 1/2*a**3*g*l*u + 3*a**3*g*u**2 - 1/4*a**3*g*u1 - 22*a**3*g*I - 2*a**3*g*V + a**3*g1*u - 2*a**3*r2 + 1/2*a**3*l*u**3*x - a**3*l*u*x*I + 1/4*a**3*u**4*x + 7/24*a**3*u**3*x1 + 3/4*a**3*u**2*u1*x + 47/8*a**3*u**2*v*y - 1/2*a**3*u**2*x**3 + 3/2*a**3*u**2*x*y**2 + 8*a**3*u**2*x*I + a**3*u**2*x*V + 5/2*a**3*u*v1*y - a**3*u*x*I1 - 1/2*a**3*u*x1*I - 1/2*a**3*u1*x*I - 1/2*a**2*a1**2*e*y - 1/2*a**2*a1**2*v - 1/4*a**2*a1**2*x*y - a**2*a1*e**3*l + 19/2*a**2*a1*e**3*u + 7/4*a**2*a1*e**2*e1 - 1/2*a**2*a1*e**2*l*x + 3/4*a**2*a1*e**2*u*x - 1/4*a**2*a1*e**2*x1 - 2*a**2*a1*e*e1*x + 3/4*a**2*a1*e*l*u**2 - a**2*a1*e*l*I + 5*a**2*a1*e*u**3 + 3/4*a**2*a1*e*u*u1 - 5/2*a**2*a1*e*u*x**2 + a**2*a1*e*u*y**2 + 18*a**2*a1*e*u*I + 2*a**2*a1*e*u*V - a**2*a1*e*I1 + 1/4*a**2*a1*e1*l*u + 17/4*a**2*a1*e1*u**2 + 1/8*a**2*a1*e1*u1 - 1/2*a**2*a1*e1*x**2 + 1/2*a**2*a1*e1*y**2 + 10*a**2*a1*e1*I + a**2*a1*e1*V - 2*a**2*a1*g*u + 1/2*a**2*a1*g1 + 3/8*a**2*a1*l*u**2*x - 1/2*a**2*a1*l*x*I + 5/2*a**2*a1*u**3*x + 5/16*a**2*a1*u**2*x1 + 3/8*a**2*a1*u*u1*x + 3/2*a**2*a1*u*v*y - 1/2*a**2*a1*u*x**3 + 1/2*a**2*a1*u*x*y**2 + 9*a**2*a1*u*x*I + a**2*a1*u*x*V + 1/2*a**2*a1*v1*y - 1/2*a**2*a1*x*I1 - 1/4*a**2*a1*x1*I - 1/2*a**2*a2*e**3 - 1/4*a**2*a2*e**2*x + 9/8*a**2*a2*e*u**2 - 1/2*a**2*a2*e*I + 1/2*a**2*a2*e1*u + 9/16*a**2*a2*u**2*x - 1/4*a**2*a2*x*I - 81/8*a**2*e**4*v - 29/2*a**2*e**3*c + a**2*e**3*l*u*y - 7/2*a**2*e**3*u**2*y + 1/2*a**2*e**3*u*y1 + 1/2*a**2*e**3*u1*y + 1/2*a**2*e**2*e1*l*y - 5/4*a**2*e**2*e1*u*y + 1/4*a**2*e**2*e1*y1 + 1/4*a**2*e**2*e2*y - 13/4*a**2*e**2*d1 + 13/4*a**2*e**2*d2 + 1/4*a**2*e**2*l*u*v + 1/2*a**2*e**2*l*u*x*y + 1/2*a**2*e**2*l*v1 + 3/4*a**2*e**2*u**2*v + 3/8*a**2*e**2*u**2*x*y - 7/4*a**2*e**2*u*v1 + 1/4*a**2*e**2*u*x*y1 + 1/4*a**2*e**2*u*x1*y + 1/8*a**2*e**2*u1*v + 1/4*a**2*e**2*u1*x*y - 21*a**2*e**2*v*I - 3/2*a**2*e**2*v*V + 1/4*a**2*e**2*v2 + 1/2*a**2*e*e1**2*y + 7/2*a**2*e*e1*u*v + 5/2*a**2*e*e1*u*x*y + 3/2*a**2*e*e1*v1 - 1/2*a**2*e*c*l*u - 7*a**2*e*c*u**2 - 1/4*a**2*e*c*u1 - 22*a**2*e*c*I - 2*a**2*e*c*V - 2*a**2*e*c1*u - 3*a**2*e*g*v + 2*a**2*e*r1 - 1/2*a**2*e*l*u**3*y + a**2*e*l*u*y*I - 3/2*a**2*e*u**4*y - 11/24*a**2*e*u**3*y1 - 3/4*a**2*e*u**2*u1*y + 29/8*a**2*e*u**2*v*x + 3/2*a**2*e*u**2*x**2*y - 1/2*a**2*e*u**2*y**3 - 8*a**2*e*u**2*y*I - a**2*e*u**2*y*V + 5/2*a**2*e*u*v1*x + a**2*e*u*y*I1 + 1/2*a**2*e*u*y1*I + 1/2*a**2*e*u1*y*I + 1/2*a**2*e1**2*v + 1/4*a**2*e1**2*x*y - 6*a**2*e1*c*u - 1/2*a**2*e1*c1 - 3/8*a**2*e1*l*u**2*y + 1/2*a**2*e1*l*y*I - 5/4*a**2*e1*u**3*y - 5/16*a**2*e1*u**2*y1 - 3/8*a**2*e1*u*u1*y + 3/2*a**2*e1*u*v*x + 1/2*a**2*e1*u*x**2*y - 1/2*a**2*e1*u*y**3 - 9*a**2*e1*u*y*I - a**2*e1*u*y*V + 1/2*a**2*e1*v1*x + 1/2*a**2*e1*y*I1 + 1/4*a**2*e1*y1*I - 1/16*a**2*e2*u**2*y + 1/4*a**2*e2*y*I + 4*a**2*c*g - 3*a**2*c*u**2*x - 1/2*a**2*c1*u*x + 1/4*a**2*g*u**2*y - 1/2*a**2*g1*u*y - 1/4*a**2*d1*l*u - 1/2*a**2*d1*u**2 - 1/8*a**2*d1*u1 - 11*a**2*d1*I - a**2*d1*V - 1/2*a**2*d11*u + 1/4*a**2*d2*l*u - 1/2*a**2*d2*u**2 + 1/8*a**2*d2*u1 + 11*a**2*d2*I + a**2*d2*V + 1/2*a**2*t1 + 1/2*a**2*t2 - 1/2*a**2*l*u**3*v - 1/4*a**2*l*u**3*x*y - 3/8*a**2*l*u**2*v1 + a**2*l*u*v*I + 1/2*a**2*l*u*x*y*I + 1/2*a**2*l*v1*I - 5/32*a**2*u**4*v - 3/4*a**2*u**4*x*y - 1/2*a**2*u**3*v1 - 11/48*a**2*u**3*x*y1 - 7/48*a**2*u**3*x1*y - 3/4*a**2*u**2*u1*v - 3/8*a**2*u**2*u1*x*y + 3/4*a**2*u**2*v*x**2 - 3/4*a**2*u**2*v*y**2 - 35/4*a**2*u**2*v*I - a**2*u**2*v*V - 5/16*a**2*u**2*v2 + 1/4*a**2*u**2*x**3*y - 1/4*a**2*u**2*x*y**3 - 4*a**2*u**2*x*y*I - 1/2*a**2*u**2*x*y*V - 3/8*a**2*u*u1*v1 + a**2*u*v*I1 + 1/2*a**2*u*v1*x**2 - 1/2*a**2*u*v1*y**2 - 9*a**2*u*v1*I - a**2*u*v1*V + 1/2*a**2*u*x*y*I1 + 1/4*a**2*u*x*y1*I + 1/4*a**2*u*x1*y*I + 1/2*a**2*u1*v*I + 1/4*a**2*u1*x*y*I + 3/2*a**2*v**3 + 3*a**2*v*K2 + 1/2*a**2*v1*I1 + 1/4*a**2*v2*I + 3*a*a1**2*e*u**2 + 3/2*a*a1**2*e1*u + 3/2*a*a1**2*u**2*x - 9/2*a*a1*e**2*u*v - 7*a*a1*e*c*u - 11/4*a*a1*e*u**3*y - 2*a*a1*e1*c - 17/8*a*a1*e1*u**2*y - 2*a*a1*c*u*x - 3/2*a*a1*d1*u + 3/2*a*a1*d2*u - 3/2*a*a1*u**3*v - 11/8*a*a1*u**3*x*y - 3/2*a*a1*u**2*v1 + 11/12*a*e**7 + 23/12*a*e**5*u**2 - 8*a*e**5*I - a*e**5*V + 23/12*a*e**4*e1*u - 35/12*a*e**4*g + 17/24*a*e**4*u**2*x + 15/16*a*e**3*u**4 - 15/2*a*e**3*u**2*I - a*e**3*u**2*V - a*e**3*v**2 - 2*a*e**3*K2 + 2*a*e**2*e1*u**3 - 8*a*e**2*e1*u*I - a*e**2*e1*u*V + 6*a*e**2*c*v - 3*a*e**2*g*u**2 + 8*a*e**2*g*I + a*e**2*g*V + 3/4*a*e**2*u**4*x + 15/8*a*e**2*u**2*v*y - 4*a*e**2*u**2*x*I - 1/2*a*e**2*u**2*x*V + a*e*e1**2*u**2 - 3*a*e*e1*g*u + 3/4*a*e*e1*u**3*x + 4*a*e*c**2 + 13/4*a*e*c*u**2*y + 2*a*e*g**2 - 5/4*a*e*g*u**2*x - 1/16*a*e*u**6 + 1/8*a*e*u**4*x**2 + 5/8*a*e*u**4*y**2 + 1/2*a*e*u**4*I - a*e*u**2*v**2 - 2*a*e*u**2*K2 + 2*a*e1*c*u*y - 1/16*a*e1*u**5 + 5/8*a*e1*u**3*y**2 + 1/2*a*e1*u**3*I - a*e1*u*v**2 - 2*a*e1*u*K2 + 2*a*c*d1 - 2*a*c*d2 + 2*a*c*u**2*v + a*c*u**2*x*y + 2*a*c*u*v1 + 1/16*a*g*u**4 - 1/2*a*g*u**2*I + a*g*v**2 + 2*a*g*K2 + 5/8*a*d1*u**2*y - 5/8*a*d2*u**2*y - 1/32*a*u**6*x + 5/8*a*u**4*v*y + 5/16*a*u**4*x*y**2 + 1/4*a*u**4*x*I + 5/8*a*u**3*v1*y - 1/2*a*u**2*v**2*x - a*u**2*x*K2 + 11/12*a1*e**5*u + 11/24*a1*e**4*e1 + 11/24*a1*e**4*u*x + a1*e**3*u**3 - 8*a1*e**3*u*I - a1*e**3*u*V + 3/2*a1*e**2*e1*u**2 - 4*a1*e**2*e1*I - 1/2*a1*e**2*e1*V - 2*a1*e**2*g*u + 3/4*a1*e**2*u**3*x - 4*a1*e**2*u*x*I - 1/2*a1*e**2*u*x*V + 1/2*a1*e*e1**2*u - a1*e*e1*g + 5/8*a1*e*e1*u**2*x - a1*e*g*u*x - 1/16*a1*e*u**5 + 1/8*a1*e*u**3*x**2 + 1/2*a1*e*u**3*I - a1*e*u*v**2 - 2*a1*e*u*K2 - 1/32*a1*e1*u**4 + 1/4*a1*e1*u**2*I - 1/2*a1*e1*v**2 - a1*e1*K2 - 1/32*a1*u**5*x + 1/4*a1*u**3*x*I - 1/2*a1*u*v**2*x - a1*u*x*K2 - 11/8*e**6*v - 11/12*e**5*c - 11/24*e**5*u**2*y - 11/24*e**4*e1*u*y - 11/24*e**4*d1 + 11/24*e**4*d2 - 47/24*e**4*u**2*v - 11/48*e**4*u**2*x*y - 11/24*e**4*u*v1 + 12*e**4*v*I + 3/2*e**4*v*V - 3/2*e**3*e1*u*v - e**3*c*u**2 + 8*e**3*c*I + e**3*c*V + 3*e**3*g*v - 1/2*e**3*u**4*y - 3/8*e**3*u**2*v*x + 4*e**3*u**2*y*I + 1/2*e**3*u**2*y*V - e**2*e1*c*u - e**2*e1*u**3*y + 4*e**2*e1*u*y*I + 1/2*e**2*e1*u*y*V + 2*e**2*c*g - 1/4*e**2*c*u**2*x + e**2*g*u**2*y - 1/2*e**2*d1*u**2 + 4*e**2*d1*I + 1/2*e**2*d1*V + 1/2*e**2*d2*u**2 - 4*e**2*d2*I - 1/2*e**2*d2*V - 13/32*e**2*u**4*v - 3/8*e**2*u**4*x*y - 1/2*e**2*u**3*v1 + 13/4*e**2*u**2*v*I + 1/2*e**2*u**2*v*V + 2*e**2*u**2*x*y*I + 1/4*e**2*u**2*x*y*V + 4*e**2*u*v1*I + 1/2*e**2*u*v1*V + 3/2*e**2*v**3 + 3*e**2*v*K2 - 1/2*e*e1**2*u**2*y + e*e1*g*u*y - 1/2*e*e1*d1*u + 1/2*e*e1*d2*u - 1/2*e*e1*u**3*v - 3/8*e*e1*u**3*x*y - 1/2*e*e1*u**2*v1 + 1/16*e*c*u**4 - 1/2*e*c*u**2*I + e*c*v**2 + 2*e*c*K2 + e*g*d1 - e*g*d2 + e*g*u**2*v + 1/2*e*g*u**2*x*y + e*g*u*v1 - 1/8*e*d1*u**2*x + 1/8*e*d2*u**2*x + 1/32*e*u**6*y - 1/8*e*u**4*v*x - 1/16*e*u**4*x**2*y - 1/4*e*u**4*y*I - 1/8*e*u**3*v1*x + 1/2*e*u**2*v**2*y + e*u**2*y*K2 + 1/32*e1*u**5*y - 1/4*e1*u**3*y*I + 1/2*e1*u*v**2*y + e1*u*y*K2 + 1/32*d1*u**4 - 1/4*d1*u**2*I + 1/2*d1*v**2 + d1*K2 - 1/32*d2*u**4 + 1/4*d2*u**2*I - 1/2*d2*v**2 - d2*K2 + 1/32*u**6*v + 1/64*u**6*x*y + 1/32*u**5*v1 - 1/4*u**4*v*I - 1/8*u**4*x*y*I - 1/4*u**3*v1*I + 1/2*u**2*v**3 + 1/4*u**2*v**2*x*y + u**2*v*K2 + 1/2*u**2*x*y*K2 + 1/2*u*v**2*v1 + u*v1*K2

```


# Appendix D. Full auxiliary-polynomial certificate

# Complete auxiliary polynomials

AUTHOR_UNVERIFIED. These complete candidate expressions were checked against the independently generated coefficients and the full geometric source substitutions. They are subtrahends in exact residual identities, not generation inputs.

```text
FI = -(532*a**4*tau*u + 532*a**3*a1*tau + 24*a**3*e*l*u + 48*a**3*e*u**2 + 12*a**3*e*u1 + 12*a**3*e1*l + 36*a**3*e1*u + 6*a**3*e2 + 12*a**3*l*u*x + 36*a**3*tau*u*y + 9*a**3*tau*y1 + 24*a**3*u**2*x + 6*a**3*u*x1 + 6*a**3*u1*x + 12*a**2*a1*e*l + 60*a**2*a1*e*u + 24*a**2*a1*e1 + 6*a**2*a1*l*x + 27*a**2*a1*tau*y + 30*a**2*a1*u*x + 3*a**2*a1*x1 + 6*a**2*a2*e + 3*a**2*a2*x - 552*a**2*e**2*tau*u - 276*a**2*e*e1*tau - 12*a**2*e*l*u*y + 36*a**2*e*tau*u*x + 9*a**2*e*tau*x1 - 24*a**2*e*u**2*y - 6*a**2*e*u*y1 - 6*a**2*e*u1*y - 6*a**2*e1*l*y + 9*a**2*e1*tau*x - 18*a**2*e1*u*y - 3*a**2*e1*y1 - 3*a**2*e2*y - 12*a**2*l*u*v - 6*a**2*l*u*x*y - 6*a**2*l*v1 + 12*a**2*tau*u*x**2 - 12*a**2*tau*u*y**2 + 6*a**2*tau*x*x1 - 6*a**2*tau*y*y1 - 24*a**2*u**2*v - 12*a**2*u**2*x*y - 18*a**2*u*v1 - 3*a**2*u*x*y1 - 3*a**2*u*x1*y - 6*a**2*u1*v - 3*a**2*u1*x*y - 3*a**2*v2 + 12*a*a1**2*e + 6*a*a1**2*x - 276*a*a1*e**2*tau + 18*a*a1*e*tau*x - 12*a*a1*e*u*y - 6*a*a1*e1*y + 6*a*a1*tau*x**2 - 6*a*a1*tau*y**2 - 12*a*a1*u*v - 6*a*a1*u*x*y - 6*a*a1*v1 - 24*a*e**3*l*u - 48*a*e**3*u**2 - 12*a*e**3*u1 - 12*a*e**2*e1*l - 60*a*e**2*e1*u - 6*a*e**2*e2 - 12*a*e**2*l*u*x - 36*a*e**2*tau*u*y - 9*a*e**2*tau*y1 - 24*a*e**2*u**2*x - 6*a*e**2*u*x1 - 6*a*e**2*u1*x - 12*a*e*e1**2 - 18*a*e*e1*tau*y - 12*a*e*e1*u*x + 288*a*e*tau*u*v + 72*a*e*tau*v1 + 72*a*e1*tau*v - 12*a1*e**3*l - 36*a1*e**3*u - 24*a1*e**2*e1 - 6*a1*e**2*l*x - 9*a1*e**2*tau*y - 18*a1*e**2*u*x - 3*a1*e**2*x1 - 6*a1*e*e1*x + 72*a1*e*tau*v - 6*a2*e**3 - 3*a2*e**2*x + 532*e**4*tau*u + 532*e**3*e1*tau + 12*e**3*l*u*y - 36*e**3*tau*u*x - 9*e**3*tau*x1 + 24*e**3*u**2*y + 6*e**3*u*y1 + 6*e**3*u1*y + 6*e**2*e1*l*y - 27*e**2*e1*tau*x + 30*e**2*e1*u*y + 3*e**2*e1*y1 + 3*e**2*e2*y + 12*e**2*l*u*v + 6*e**2*l*u*x*y + 6*e**2*l*v1 - 12*e**2*tau*u*x**2 + 12*e**2*tau*u*y**2 - 6*e**2*tau*x*x1 + 6*e**2*tau*y*y1 + 24*e**2*u**2*v + 12*e**2*u**2*x*y + 18*e**2*u*v1 + 3*e**2*u*x*y1 + 3*e**2*u*x1*y + 6*e**2*u1*v + 3*e**2*u1*x*y + 3*e**2*v2 + 6*e*e1**2*y - 6*e*e1*tau*x**2 + 6*e*e1*tau*y**2 + 12*e*e1*u*v + 6*e*e1*u*x*y + 6*e*e1*v1)/12

FC = (5320*a**7*e*tau + 480*a**6*e**2*u + 240*a**6*e*e1 + 360*a**6*e*tau*y + 240*a**6*e*u*x - 3078*a**6*tau**2*u - 7980*a**6*tau*v + 240*a**5*a1*e**2 + 120*a**5*a1*e*x - 7068*a**5*a1*tau**2 - 200*a**5*e**3*tau + 360*a**5*e**2*tau*x - 240*a**5*e**2*u*y - 120*a**5*e*e1*y - 2200*a**5*e*l*tau*u + 2660*a**5*e*tau**3 - 1160*a**5*e*tau*u**2 - 1100*a**5*e*tau*u1 + 120*a**5*e*tau*x**2 - 120*a**5*e*tau*y**2 - 960*a**5*e*u*v - 120*a**5*e*u*x*y - 120*a**5*e*v1 - 1100*a**5*e1*l*tau + 980*a**5*e1*tau*u - 360*a**5*e1*v - 550*a**5*e2*tau - 5320*a**5*g*tau - 1100*a**5*l*tau*u*x + 3120*a**5*tau**2*u*y - 825*a**5*tau**2*y1 - 580*a**5*tau*u**2*x - 550*a**5*tau*u*x1 - 550*a**5*tau*u1*x - 540*a**5*tau*v*y - 360*a**5*u*v*x - 1100*a**4*a1*e*l*tau - 3660*a**4*a1*e*tau*u - 360*a**4*a1*e*v - 760*a**4*a1*e1*tau - 550*a**4*a1*l*tau*x - 1645*a**4*a1*tau**2*y - 1830*a**4*a1*tau*u*x - 275*a**4*a1*tau*x1 - 180*a**4*a1*v*x - 550*a**4*a2*e*tau - 275*a**4*a2*tau*x - 5320*a**4*c*e*tau - 2660*a**4*d1*tau + 2660*a**4*d2*tau + 5570*a**4*e**2*tau**2*u + 3180*a**4*e**2*tau*v + 480*a**4*e**2*u**3 + 5460*a**4*e*e1*tau**2 + 720*a**4*e*e1*u**2 - 480*a**4*e*g*u + 1100*a**4*e*l*tau*u*y + 180*a**4*e*tau**3*y + 3240*a**4*e*tau**2*u*x - 825*a**4*e*tau**2*x1 + 1660*a**4*e*tau*u**2*y + 550*a**4*e*tau*u*y1 + 550*a**4*e*tau*u1*y - 540*a**4*e*tau*v*x + 480*a**4*e*u**3*x + 360*a**4*e*u*v*y + 240*a**4*e1**2*u - 240*a**4*e1*g + 550*a**4*e1*l*tau*y + 1835*a**4*e1*tau**2*x + 230*a**4*e1*tau*u*y + 275*a**4*e1*tau*y1 + 360*a**4*e1*u**2*x + 180*a**4*e1*v*y + 275*a**4*e2*tau*y - 360*a**4*g*tau*y - 240*a**4*g*u*x + 880*a**4*l*tau**4 + 240*a**4*l*tau**2*u**2 + 40*a**4*l*tau**2*u1 + 1100*a**4*l*tau*u*v + 550*a**4*l*tau*u*x*y + 550*a**4*l*tau*v1 + 40*a**4*l1*tau**2*u - 1320*a**4*tau**4*u - 2660*a**4*tau**3*v + 1330*a**4*tau**3*x*y - 1200*a**4*tau**2*u**3 - 280*a**4*tau**2*u*u1 + 1040*a**4*tau**2*u*x**2 - 500*a**4*tau**2*u*y**2 + 20*a**4*tau**2*u2 - 550*a**4*tau**2*x*x1 + 550*a**4*tau**2*y*y1 + 580*a**4*tau*u**2*v + 830*a**4*tau*u**2*x*y - 490*a**4*tau*u*v1 + 275*a**4*tau*u*x*y1 + 275*a**4*tau*u*x1*y + 550*a**4*tau*u1*v + 275*a**4*tau*u1*x*y - 180*a**4*tau*v*x**2 + 180*a**4*tau*v*y**2 + 275*a**4*tau*v2 + 120*a**4*u**3*x**2 + 360*a**4*u*v**2 + 180*a**4*u*v*x*y + 180*a**4*v*v1 - 2320*a**3*a1**2*e*tau - 1160*a**3*a1**2*tau*x + 8240*a**3*a1*e**2*tau**2 + 720*a**3*a1*e**2*u**2 + 720*a**3*a1*e*e1*u - 240*a**3*a1*e*g - 3420*a**3*a1*e*tau**2*x + 3280*a**3*a1*e*tau*u*y + 720*a**3*a1*e*u**2*x + 120*a**3*a1*e1**2 + 1460*a**3*a1*e1*tau*y + 360*a**3*a1*e1*u*x - 120*a**3*a1*g*x + 400*a**3*a1*l*tau**2*u + 40*a**3*a1*l1*tau**2 - 880*a**3*a1*tau**4 - 3200*a**3*a1*tau**2*u**2 - 320*a**3*a1*tau**2*u1 - 1160*a**3*a1*tau**2*x**2 + 1340*a**3*a1*tau**2*y**2 + 2320*a**3*a1*tau*u*v + 1640*a**3*a1*tau*u*x*y + 1160*a**3*a1*tau*v1 + 180*a**3*a1*u**2*x**2 + 40*a**3*a2*l*tau**2 - 280*a**3*a2*tau**2*u + 20*a**3*a3*tau**2 - 480*a**3*c*e**2*u - 240*a**3*c*e*e1 - 360*a**3*c*e*tau*y - 240*a**3*c*e*u*x + 5280*a**3*c*tau**2*u + 880*a**3*c1*tau**2 - 240*a**3*d1*e*u - 120*a**3*d1*e1 - 180*a**3*d1*tau*y - 120*a**3*d1*u*x + 240*a**3*d2*e*u + 120*a**3*d2*e1 + 180*a**3*d2*tau*y + 120*a**3*d2*u*x - 200*a**3*e**5*tau + 2640*a**3*e**3*l*tau*u - 2760*a**3*e**3*tau**3 + 2160*a**3*e**3*tau*u**2 + 1320*a**3*e**3*tau*u1 + 1320*a**3*e**2*e1*l*tau + 2520*a**3*e**2*e1*tau*u + 660*a**3*e**2*e2*tau + 5520*a**3*e**2*g*tau + 1320*a**3*e**2*l*tau*u*x + 180*a**3*e**2*tau**3*x - 2640*a**3*e**2*tau**2*u*y + 990*a**3*e**2*tau**2*y1 + 2160*a**3*e**2*tau*u**2*x + 660*a**3*e**2*tau*u*x1 + 660*a**3*e**2*tau*u1*x - 480*a**3*e**2*u**3*y + 1440*a**3*e*e1**2*tau + 2100*a**3*e*e1*tau**2*y + 2400*a**3*e*e1*tau*u*x - 720*a**3*e*e1*u**2*y - 360*a**3*e*g*tau*x + 240*a**3*e*g*u*y + 200*a**3*e*l*tau**3*u - 600*a**3*e*tau**3*u**2 - 100*a**3*e*tau**3*u1 + 60*a**3*e*tau**3*x**2 - 60*a**3*e*tau**3*y**2 + 9240*a**3*e*tau**2*u*v + 1140*a**3*e*tau**2*u*x*y + 1420*a**3*e*tau**2*v1 + 900*a**3*e*tau*u**2*x**2 - 900*a**3*e*tau*u**2*y**2 - 4320*a**3*e*tau*v**2 - 480*a**3*e*u**3*v - 480*a**3*e*u**3*x*y - 360*a**3*e*u**2*v1 + 120*a**3*e1**2*tau*x - 240*a**3*e1**2*u*y + 120*a**3*e1*g*y + 800*a**3*e1*l*tau**3 - 2500*a**3*e1*tau**3*u + 1360*a**3*e1*tau**2*v + 240*a**3*e1*tau**2*x*y + 360*a**3*e1*tau*u*x**2 - 600*a**3*e1*tau*u*y**2 - 360*a**3*e1*u**2*v - 360*a**3*e1*u**2*x*y - 240*a**3*e1*u*v1 - 400*a**3*e2*tau**3 - 120*a**3*g*tau*x**2 + 120*a**3*g*tau*y**2 + 240*a**3*g*u*v + 120*a**3*g*u*x*y + 120*a**3*g*v1 + 440*a**3*l*tau**4*y + 1260*a**3*l*tau**3*u*x - 60*a**3*l*tau**3*x1 - 120*a**3*l*tau**2*u**2*y - 20*a**3*l*tau**2*u*y1 - 20*a**3*l*tau**2*u1*y - 20*a**3*l1*tau**2*u*y - 660*a**3*tau**4*u*y - 110*a**3*tau**4*y1 - 3780*a**3*tau**3*u**2*x - 450*a**3*tau**3*u*x1 - 630*a**3*tau**3*u1*x - 180*a**3*tau**3*v*y + 90*a**3*tau**3*x*y**2 + 30*a**3*tau**3*x2 + 600*a**3*tau**2*u**3*y + 40*a**3*tau**2*u**2*y1 + 140*a**3*tau**2*u*u1*y - 120*a**3*tau**2*u*v*x + 420*a**3*tau**2*u*x**2*y - 360*a**3*tau**2*u*y**3 - 10*a**3*tau**2*u*y2 - 20*a**3*tau**2*u1*y1 - 10*a**3*tau**2*u2*y - 540*a**3*tau*u**2*v*y + 180*a**3*tau*u**2*x**3 - 450*a**3*tau*u**2*x*y**2 - 360*a**3*tau*u*v1*y - 240*a**3*u**3*v*x - 120*a**3*u**3*x**2*y - 180*a**3*u**2*v1*x + 240*a**2*a1**2*e**2*u + 120*a**2*a1**2*e*e1 + 120*a**2*a1**2*e*tau*y + 240*a**2*a1**2*e*u*x + 60*a**2*a1**2*e1*x + 120*a**2*a1**2*l*tau**2 - 1200*a**2*a1**2*tau**2*u + 60*a**2*a1**2*tau*x*y + 60*a**2*a1**2*u*x**2 + 60*a**2*a1*a2*tau**2 - 240*a**2*a1*c*e**2 - 120*a**2*a1*c*e*x + 2640*a**2*a1*c*tau**2 - 120*a**2*a1*d1*e - 60*a**2*a1*d1*x + 120*a**2*a1*d2*e + 60*a**2*a1*d2*x + 1320*a**2*a1*e**3*l*tau + 2520*a**2*a1*e**3*tau*u + 1440*a**2*a1*e**2*e1*tau + 660*a**2*a1*e**2*l*tau*x + 390*a**2*a1*e**2*tau**2*y + 1980*a**2*a1*e**2*tau*u*x + 330*a**2*a1*e**2*tau*x1 - 360*a**2*a1*e**2*u**2*y + 1020*a**2*a1*e*e1*tau*x - 360*a**2*a1*e*e1*u*y - 240*a**2*a1*e*l*tau**3 + 420*a**2*a1*e*tau**3*u + 2880*a**2*a1*e*tau**2*v + 240*a**2*a1*e*tau**2*x*y + 600*a**2*a1*e*tau*u*x**2 - 360*a**2*a1*e*tau*u*y**2 - 360*a**2*a1*e*u**2*v - 360*a**2*a1*e*u**2*x*y - 240*a**2*a1*e*u*v1 - 60*a**2*a1*e1**2*y - 1080*a**2*a1*e1*tau**3 + 120*a**2*a1*e1*tau*x**2 - 120*a**2*a1*e1*tau*y**2 - 120*a**2*a1*e1*u*v - 180*a**2*a1*e1*u*x*y - 60*a**2*a1*e1*v1 - 60*a**2*a1*l*tau**2*u*y - 330*a**2*a1*tau**4*y - 1890*a**2*a1*tau**3*u*x + 90*a**2*a1*tau**3*x1 + 300*a**2*a1*tau**2*u**2*y - 30*a**2*a1*tau**2*u*y1 - 30*a**2*a1*tau**2*u1*y - 60*a**2*a1*tau**2*v*x + 90*a**2*a1*tau**2*x**2*y - 60*a**2*a1*tau**2*y**3 - 120*a**2*a1*tau*u*v*y + 120*a**2*a1*tau*u*x**3 - 180*a**2*a1*tau*u*x*y**2 - 60*a**2*a1*tau*v1*y - 180*a**2*a1*u**2*v*x - 90*a**2*a1*u**2*x**2*y - 120*a**2*a1*u*v1*x + 660*a**2*a2*e**3*tau + 330*a**2*a2*e**2*tau*x + 120*a**2*a2*e*tau**3 + 5520*a**2*c*e**3*tau - 360*a**2*c*e**2*tau*x + 240*a**2*c*e**2*u*y + 120*a**2*c*e*e1*y - 120*a**2*c*e*tau*x**2 + 120*a**2*c*e*tau*y**2 + 240*a**2*c*e*u*v + 120*a**2*c*e*u*x*y + 120*a**2*c*e*v1 + 2760*a**2*d1*e**2*tau - 180*a**2*d1*e*tau*x + 120*a**2*d1*e*u*y + 60*a**2*d1*e1*y - 60*a**2*d1*tau*x**2 + 60*a**2*d1*tau*y**2 + 120*a**2*d1*u*v + 60*a**2*d1*u*x*y + 60*a**2*d1*v1 - 2760*a**2*d2*e**2*tau + 180*a**2*d2*e*tau*x - 120*a**2*d2*e*u*y - 60*a**2*d2*e1*y + 60*a**2*d2*tau*x**2 - 60*a**2*d2*tau*y**2 - 120*a**2*d2*u*v - 60*a**2*d2*u*x*y - 60*a**2*d2*v1 - 480*a**2*e**6*u - 240*a**2*e**5*e1 - 360*a**2*e**5*tau*y - 240*a**2*e**5*u*x - 5570*a**2*e**4*tau**2*u + 3180*a**2*e**4*tau*v - 480*a**2*e**4*u**3 - 8240*a**2*e**3*e1*tau**2 - 720*a**2*e**3*e1*u**2 + 480*a**2*e**3*g*u - 1320*a**2*e**3*l*tau*u*y - 180*a**2*e**3*tau**3*y - 2640*a**2*e**3*tau**2*u*x + 990*a**2*e**3*tau**2*x1 - 2160*a**2*e**3*tau*u**2*y - 660*a**2*e**3*tau*u*y1 - 660*a**2*e**3*tau*u1*y - 480*a**2*e**3*u**3*x - 240*a**2*e**2*e1**2*u + 240*a**2*e**2*e1*g - 660*a**2*e**2*e1*l*tau*y + 390*a**2*e**2*e1*tau**2*x - 1980*a**2*e**2*e1*tau*u*y - 330*a**2*e**2*e1*tau*y1 - 360*a**2*e**2*e1*u**2*x - 330*a**2*e**2*e2*tau*y + 360*a**2*e**2*g*tau*y + 240*a**2*e**2*g*u*x - 2280*a**2*e**2*l*tau*u*v - 660*a**2*e**2*l*tau*u*x*y - 660*a**2*e**2*l*tau*v1 + 4200*a**2*e**2*tau**3*v - 1380*a**2*e**2*tau**3*x*y - 300*a**2*e**2*tau**2*u*x**2 + 300*a**2*e**2*tau**2*u*y**2 + 660*a**2*e**2*tau**2*x*x1 - 660*a**2*e**2*tau**2*y*y1 - 1080*a**2*e**2*tau*u**2*v - 1620*a**2*e**2*tau*u**2*x*y - 300*a**2*e**2*tau*u*v1 - 330*a**2*e**2*tau*u*x*y1 - 330*a**2*e**2*tau*u*x1*y - 1140*a**2*e**2*tau*u1*v - 330*a**2*e**2*tau*u1*x*y - 330*a**2*e**2*tau*v2 - 120*a**2*e**2*u**3*x**2 + 120*a**2*e**2*u**3*y**2 - 720*a**2*e*e1**2*tau*y - 480*a**2*e*e1*l*tau*v - 720*a**2*e*e1*tau**2*u**2 - 120*a**2*e*e1*tau**2*u1 + 900*a**2*e*e1*tau**2*x**2 - 720*a**2*e*e1*tau**2*y**2 - 960*a**2*e*e1*tau*u*v - 1200*a**2*e*e1*tau*u*x*y - 960*a**2*e*e1*tau*v1 + 180*a**2*e*e1*u**2*y**2 - 120*a**2*e*e2*tau**2*u - 240*a**2*e*e2*tau*v + 1440*a**2*e*g*tau**2*u - 2880*a**2*e*g*tau*v + 240*a**2*e*g1*tau**2 - 240*a**2*e*l*tau**4*x + 360*a**2*e*l*tau**3*u*y - 480*a**2*e*l*tau*u*v*x + 360*a**2*e*tau**4*u*x + 60*a**2*e*tau**4*x1 - 1080*a**2*e*tau**3*u**2*y - 180*a**2*e*tau**3*u*y1 - 180*a**2*e*tau**3*u1*y - 180*a**2*e*tau**3*v*x + 90*a**2*e*tau**3*x**2*y + 2280*a**2*e*tau**2*u*v*y + 360*a**2*e*tau**2*u*x**3 - 420*a**2*e*tau**2*u*x*y**2 - 360*a**2*e*tau**2*v*y1 - 360*a**2*e*tau**2*v1*y - 540*a**2*e*tau*u**2*v*x - 450*a**2*e*tau*u**2*x**2*y + 180*a**2*e*tau*u**2*y**3 - 240*a**2*e*tau*u*v*x1 - 600*a**2*e*tau*u*v1*x - 240*a**2*e*tau*u1*v*x + 240*a**2*e*u**3*v*y + 120*a**2*e*u**3*x*y**2 + 180*a**2*e*u**2*v1*y - 120*a**2*e1**2*tau**2*u - 240*a**2*e1**2*tau*v - 60*a**2*e1**2*tau*x*y + 60*a**2*e1**2*u*y**2 + 240*a**2*e1*g*tau**2 + 60*a**2*e1*tau**4*x - 180*a**2*e1*tau**3*u*y - 300*a**2*e1*tau**2*v*y + 60*a**2*e1*tau**2*x**3 - 90*a**2*e1*tau**2*x*y**2 - 360*a**2*e1*tau*u*v*x - 180*a**2*e1*tau*u*x**2*y + 120*a**2*e1*tau*u*y**3 - 60*a**2*e1*tau*v1*x + 180*a**2*e1*u**2*v*y + 90*a**2*e1*u**2*x*y**2 + 120*a**2*e1*u*v1*y + 240*a**2*l*tau**3*u*v - 720*a**2*tau**3*u**2*v - 120*a**2*tau**3*u*v1 - 120*a**2*tau**3*u1*v - 60*a**2*tau**3*v*x**2 + 60*a**2*tau**3*v*y**2 + 30*a**2*tau**3*x**3*y - 30*a**2*tau**3*x*y**3 + 1560*a**2*tau**2*u*v**2 + 60*a**2*tau**2*u*x**4 - 150*a**2*tau**2*u*x**2*y**2 + 60*a**2*tau**2*u*y**4 + 540*a**2*tau**2*v*v1 - 30*a**2*tau**2*v1*x*y - 180*a**2*tau*u**2*v*x**2 + 180*a**2*tau*u**2*v*y**2 - 90*a**2*tau*u**2*x**3*y + 90*a**2*tau*u**2*x*y**3 - 120*a**2*tau*u*v1*x**2 + 120*a**2*tau*u*v1*y**2 + 120*a**2*u**3*v**2 + 120*a**2*u**3*v*x*y + 30*a**2*u**3*x**2*y**2 + 180*a**2*u**2*v*v1 + 90*a**2*u**2*v1*x*y + 60*a**2*u*v1**2 + 1440*a*a1**2*e**3*tau + 720*a*a1**2*e**2*tau*x + 240*a*a1**2*e*tau**3 - 240*a*a1*e**6 - 120*a*a1*e**5*x - 5460*a*a1*e**4*tau**2 - 720*a*a1*e**4*u**2 - 720*a*a1*e**3*e1*u + 240*a*a1*e**3*g + 2100*a*a1*e**3*tau**2*x - 2400*a*a1*e**3*tau*u*y - 720*a*a1*e**3*u**2*x - 120*a*a1*e**2*e1**2 - 1020*a*a1*e**2*e1*tau*y - 360*a*a1*e**2*e1*u*x + 120*a*a1*e**2*g*x - 480*a*a1*e**2*l*tau*v + 720*a*a1*e**2*tau**2*u**2 + 120*a*a1*e**2*tau**2*u1 + 720*a*a1*e**2*tau**2*x**2 - 900*a*a1*e**2*tau**2*y**2 - 960*a*a1*e**2*tau*u*v - 1200*a*a1*e**2*tau*u*x*y - 960*a*a1*e**2*tau*v1 - 180*a*a1*e**2*u**2*x**2 + 480*a*a1*e*e1*tau*v + 480*a*a1*e*g*tau**2 + 120*a*a1*e*l*tau**3*y - 240*a*a1*e*l*tau*v*x + 120*a*a1*e*tau**4*x - 720*a*a1*e*tau**3*u*y - 60*a*a1*e*tau**3*y1 + 360*a*a1*e*tau**2*u**2*x + 60*a*a1*e*tau**2*u*x1 + 60*a*a1*e*tau**2*u1*x + 720*a*a1*e*tau**2*v*y + 240*a*a1*e*tau*u*v*x - 120*a*a1*e*tau*v*x1 - 120*a*a1*e*tau*v1*x - 60*a*a1*e1*tau**3*y + 60*a*a1*e1*tau**2*u*x - 120*a*a1*e1*tau*v*x + 240*a*a1*l*tau**3*v - 960*a*a1*tau**3*u*v - 120*a*a1*tau**3*v1 + 480*a*a1*tau**2*v**2 + 120*a*a2*e**2*tau**2*u - 240*a*a2*e**2*tau*v - 60*a*a2*e*tau**3*y + 60*a*a2*e*tau**2*u*x - 120*a*a2*e*tau*v*x - 120*a*a2*tau**3*v + 480*a*c*e**4*u + 240*a*c*e**3*e1 + 360*a*c*e**3*tau*y + 240*a*c*e**3*u*x - 1440*a*c*e**2*tau**2*u - 2880*a*c*e**2*tau*v - 480*a*c*e*e1*tau**2 - 240*a*c1*e**2*tau**2 + 240*a*d1*e**3*u + 120*a*d1*e**2*e1 + 180*a*d1*e**2*tau*y + 120*a*d1*e**2*u*x - 720*a*d1*e*tau**2*u - 1440*a*d1*e*tau*v - 120*a*d1*e1*tau**2 - 120*a*d11*e*tau**2 - 240*a*d2*e**3*u - 120*a*d2*e**2*e1 - 180*a*d2*e**2*tau*y - 120*a*d2*e**2*u*x - 720*a*d2*e*tau**2*u + 1440*a*d2*e*tau*v - 120*a*d2*e1*tau**2 - 120*a*d21*e*tau**2 + 5320*a*e**7*tau - 360*a*e**6*tau*x + 240*a*e**6*u*y + 120*a*e**5*e1*y - 2200*a*e**5*l*tau*u + 2660*a*e**5*tau**3 - 1160*a*e**5*tau*u**2 - 1100*a*e**5*tau*u1 - 120*a*e**5*tau*x**2 + 120*a*e**5*tau*y**2 + 960*a*e**5*u*v + 120*a*e**5*u*x*y + 120*a*e**5*v1 - 1100*a*e**4*e1*l*tau - 3660*a*e**4*e1*tau*u + 360*a*e**4*e1*v - 550*a*e**4*e2*tau - 5320*a*e**4*g*tau - 1100*a*e**4*l*tau*u*x - 180*a*e**4*tau**3*x + 3240*a*e**4*tau**2*u*y - 825*a*e**4*tau**2*y1 - 1660*a*e**4*tau*u**2*x - 550*a*e**4*tau*u*x1 - 550*a*e**4*tau*u1*x + 540*a*e**4*tau*v*y + 480*a*e**4*u**3*y + 360*a*e**4*u*v*x - 2320*a*e**3*e1**2*tau - 3420*a*e**3*e1*tau**2*y - 3280*a*e**3*e1*tau*u*x + 720*a*e**3*e1*u**2*y + 360*a*e**3*g*tau*x - 240*a*e**3*g*u*y + 200*a*e**3*l*tau**3*u - 600*a*e**3*tau**3*u**2 - 100*a*e**3*tau**3*u1 - 60*a*e**3*tau**3*x**2 + 60*a*e**3*tau**3*y**2 - 9240*a*e**3*tau**2*u*v - 1140*a*e**3*tau**2*u*x*y - 1420*a*e**3*tau**2*v1 - 900*a*e**3*tau*u**2*x**2 + 900*a*e**3*tau*u**2*y**2 - 4320*a*e**3*tau*v**2 + 480*a*e**3*u**3*v + 480*a*e**3*u**3*x*y + 360*a*e**3*u**2*v1 - 120*a*e**2*e1**2*tau*x + 240*a*e**2*e1**2*u*y - 120*a*e**2*e1*g*y - 240*a*e**2*e1*l*tau**3 + 420*a*e**2*e1*tau**3*u - 2880*a*e**2*e1*tau**2*v - 240*a*e**2*e1*tau**2*x*y - 360*a*e**2*e1*tau*u*x**2 + 600*a*e**2*e1*tau*u*y**2 + 360*a*e**2*e1*u**2*v + 360*a*e**2*e1*u**2*x*y + 240*a*e**2*e1*u*v1 + 120*a*e**2*e2*tau**3 + 120*a*e**2*g*tau*x**2 - 120*a*e**2*g*tau*y**2 - 240*a*e**2*g*u*v - 120*a*e**2*g*u*x*y - 120*a*e**2*g*v1 - 240*a*e**2*l*tau**4*y - 360*a*e**2*l*tau**3*u*x + 480*a*e**2*l*tau*u*v*y + 360*a*e**2*tau**4*u*y + 60*a*e**2*tau**4*y1 + 1080*a*e**2*tau**3*u**2*x + 180*a*e**2*tau**3*u*x1 + 180*a*e**2*tau**3*u1*x + 180*a*e**2*tau**3*v*y - 90*a*e**2*tau**3*x*y**2 + 2280*a*e**2*tau**2*u*v*x - 420*a*e**2*tau**2*u*x**2*y + 360*a*e**2*tau**2*u*y**3 - 360*a*e**2*tau**2*v*x1 - 360*a*e**2*tau**2*v1*x + 540*a*e**2*tau*u**2*v*y - 180*a*e**2*tau*u**2*x**3 + 450*a*e**2*tau*u**2*x*y**2 + 240*a*e**2*tau*u*v*y1 + 600*a*e**2*tau*u*v1*y + 240*a*e**2*tau*u1*v*y + 240*a*e**2*u**3*v*x + 120*a*e**2*u**3*x**2*y + 180*a*e**2*u**2*v1*x + 240*a*e*e1**2*tau**3 - 120*a*e*e1*l*tau**3*x + 240*a*e*e1*l*tau*v*y + 120*a*e*e1*tau**4*y + 720*a*e*e1*tau**3*u*x + 60*a*e*e1*tau**3*x1 + 360*a*e*e1*tau**2*u**2*y + 60*a*e*e1*tau**2*u*y1 + 60*a*e*e1*tau**2*u1*y + 720*a*e*e1*tau**2*v*x - 240*a*e*e1*tau*u*v*y + 120*a*e*e1*tau*v*y1 + 120*a*e*e1*tau*v1*y + 60*a*e*e2*tau**3*x + 60*a*e*e2*tau**2*u*y + 120*a*e*e2*tau*v*y - 360*a*e*l**2*tau**5 + 120*a*e*l**2*tau**3*u**2 + 540*a*e*l*tau**5*u - 420*a*e*l*tau**3*u**3 - 240*a*e*l*tau**3*u*u1 - 180*a*e*l*tau**3*u*x**2 - 180*a*e*l*tau**3*u*y**2 + 480*a*e*l*tau*u*v**2 + 240*a*e*l*tau*u*v*x*y + 240*a*e*l*tau*v*v1 + 60*a*e*l1*tau**5 - 60*a*e*l1*tau**3*u**2 - 180*a*e*tau**5*u**2 - 30*a*e*tau**5*u1 + 180*a*e*tau**3*u**4 + 450*a*e*tau**3*u**2*u1 + 540*a*e*tau**3*u**2*x**2 + 540*a*e*tau**3*u**2*y**2 + 60*a*e*tau**3*u*u2 + 180*a*e*tau**3*u*x*x1 + 180*a*e*tau**3*u*y*y1 + 60*a*e*tau**3*u1**2 + 90*a*e*tau**3*u1*x**2 + 90*a*e*tau**3*u1*y**2 - 1440*a*e*tau**3*v**2 + 720*a*e*tau**3*v*x*y + 720*a*e*tau**2*u*v*x**2 - 720*a*e*tau**2*u*v*y**2 - 240*a*e*tau**2*v*x*x1 + 240*a*e*tau**2*v*y*y1 - 120*a*e*tau**2*v1*x**2 + 120*a*e*tau**2*v1*y**2 - 240*a*e*tau*u*v*v1 + 120*a*e*tau*u*v*x*y1 + 120*a*e*tau*u*v*x1*y + 120*a*e*tau*u*v1*x*y + 240*a*e*tau*u1*v**2 + 120*a*e*tau*u1*v*x*y + 120*a*e*tau*v*v2 + 120*a*e*tau*v1**2 + 60*a*e1**2*tau**3*x + 60*a*e1**2*tau**2*u*y + 120*a*e1**2*tau*v*y + 60*a*e1*l*tau**5 - 60*a*e1*l*tau**3*u**2 - 30*a*e1*tau**5*u + 30*a*e1*tau**3*u**3 + 60*a*e1*tau**3*u*u1 + 90*a*e1*tau**3*u*x**2 + 90*a*e1*tau**3*u*y**2 + 720*a*e1*tau**2*u**2*v + 120*a*e1*tau**2*u*v1 + 120*a*e1*tau**2*u1*v - 120*a*e1*tau**2*v*x**2 + 120*a*e1*tau**2*v*y**2 + 240*a*e1*tau*u*v**2 + 120*a*e1*tau*u*v*x*y + 120*a*e1*tau*v*v1 + 120*a*e2*tau**2*u*v - 1440*a*g*tau**2*u*v - 240*a*g*tau**2*v1 - 240*a*g1*tau**2*v + 120*a*l*tau**4*v*x - 360*a*l*tau**3*u*v*y - 180*a*tau**4*u*v*x - 30*a*tau**4*v*x1 - 30*a*tau**4*v1*x + 1080*a*tau**3*u**2*v*y + 180*a*tau**3*u*v*y1 + 180*a*tau**3*u*v1*y + 180*a*tau**3*u1*v*y + 180*a*tau**2*u**3*v*x + 30*a*tau**2*u**2*v*x1 + 30*a*tau**2*u**2*v1*x + 60*a*tau**2*u*u1*v*x - 240*a1**2*e**4*u - 120*a1**2*e**3*e1 - 120*a1**2*e**3*tau*y - 240*a1**2*e**3*u*x - 60*a1**2*e**2*e1*x + 120*a1**2*e**2*tau**2*u - 240*a1**2*e**2*tau*v - 60*a1**2*e**2*tau*x*y - 60*a1**2*e**2*u*x**2 - 60*a1**2*e*tau**3*y + 60*a1**2*e*tau**2*u*x - 120*a1**2*e*tau*v*x - 120*a1**2*tau**3*v + 240*a1*c*e**4 + 120*a1*c*e**3*x - 240*a1*c*e**2*tau**2 + 120*a1*d1*e**3 + 60*a1*d1*e**2*x - 120*a1*d1*e*tau**2 - 120*a1*d2*e**3 - 60*a1*d2*e**2*x - 120*a1*d2*e*tau**2 - 1100*a1*e**5*l*tau + 980*a1*e**5*tau*u + 360*a1*e**5*v - 760*a1*e**4*e1*tau - 550*a1*e**4*l*tau*x + 1835*a1*e**4*tau**2*y - 230*a1*e**4*tau*u*x - 275*a1*e**4*tau*x1 + 360*a1*e**4*u**2*y + 180*a1*e**4*v*x - 1460*a1*e**3*e1*tau*x + 360*a1*e**3*e1*u*y + 800*a1*e**3*l*tau**3 - 2500*a1*e**3*tau**3*u - 1360*a1*e**3*tau**2*v - 240*a1*e**3*tau**2*x*y - 600*a1*e**3*tau*u*x**2 + 360*a1*e**3*tau*u*y**2 + 360*a1*e**3*u**2*v + 360*a1*e**3*u**2*x*y + 240*a1*e**3*u*v1 + 60*a1*e**2*e1**2*y - 1080*a1*e**2*e1*tau**3 - 120*a1*e**2*e1*tau*x**2 + 120*a1*e**2*e1*tau*y**2 + 120*a1*e**2*e1*u*v + 180*a1*e**2*e1*u*x*y + 60*a1*e**2*e1*v1 + 60*a1*e**2*tau**4*y + 180*a1*e**2*tau**3*u*x - 300*a1*e**2*tau**2*v*x - 90*a1*e**2*tau**2*x**2*y + 60*a1*e**2*tau**2*y**3 + 360*a1*e**2*tau*u*v*y - 120*a1*e**2*tau*u*x**3 + 180*a1*e**2*tau*u*x*y**2 + 60*a1*e**2*tau*v1*y + 180*a1*e**2*u**2*v*x + 90*a1*e**2*u**2*x**2*y + 120*a1*e**2*u*v1*x + 60*a1*e*e1*tau**3*x + 60*a1*e*e1*tau**2*u*y + 120*a1*e*e1*tau*v*y + 60*a1*e*l*tau**5 - 60*a1*e*l*tau**3*u**2 - 30*a1*e*tau**5*u + 30*a1*e*tau**3*u**3 + 60*a1*e*tau**3*u*u1 + 90*a1*e*tau**3*u*x**2 + 90*a1*e*tau**3*u*y**2 - 720*a1*e*tau**2*u**2*v - 120*a1*e*tau**2*u*v1 - 120*a1*e*tau**2*u1*v - 120*a1*e*tau**2*v*x**2 + 120*a1*e*tau**2*v*y**2 + 240*a1*e*tau*u*v**2 + 120*a1*e*tau*u*v*x*y + 120*a1*e*tau*v*v1 - 240*a1*g*tau**2*v - 30*a1*tau**4*v*x + 180*a1*tau**3*u*v*y + 30*a1*tau**2*u**2*v*x - 550*a2*e**5*tau - 275*a2*e**4*tau*x - 400*a2*e**3*tau**3 - 120*a2*e*tau**2*u*v - 5320*c*e**5*tau + 360*c*e**4*tau*x - 240*c*e**4*u*y - 120*c*e**3*e1*y + 120*c*e**3*tau*x**2 - 120*c*e**3*tau*y**2 - 240*c*e**3*u*v - 120*c*e**3*u*x*y - 120*c*e**3*v1 + 1440*c*e*tau**2*u*v + 240*c*e*tau**2*v1 + 240*c*e1*tau**2*v + 240*c1*e*tau**2*v - 2660*d1*e**4*tau + 180*d1*e**3*tau*x - 120*d1*e**3*u*y - 60*d1*e**2*e1*y + 60*d1*e**2*tau*x**2 - 60*d1*e**2*tau*y**2 - 120*d1*e**2*u*v - 60*d1*e**2*u*x*y - 60*d1*e**2*v1 + 2660*d2*e**4*tau - 180*d2*e**3*tau*x + 120*d2*e**3*u*y + 60*d2*e**2*e1*y - 60*d2*e**2*tau*x**2 + 60*d2*e**2*tau*y**2 + 120*d2*e**2*u*v + 60*d2*e**2*u*x*y + 60*d2*e**2*v1 + 3078*e**6*tau**2*u - 7980*e**6*tau*v + 7068*e**5*e1*tau**2 + 1100*e**5*l*tau*u*y + 3120*e**5*tau**2*u*x - 825*e**5*tau**2*x1 + 580*e**5*tau*u**2*y + 550*e**5*tau*u*y1 + 550*e**5*tau*u1*y + 540*e**5*tau*v*x - 360*e**5*u*v*y + 550*e**4*e1*l*tau*y - 1645*e**4*e1*tau**2*x + 1830*e**4*e1*tau*u*y + 275*e**4*e1*tau*y1 - 180*e**4*e1*v*y + 275*e**4*e2*tau*y - 880*e**4*l*tau**4 - 240*e**4*l*tau**2*u**2 - 40*e**4*l*tau**2*u1 + 1100*e**4*l*tau*u*v + 550*e**4*l*tau*u*x*y + 550*e**4*l*tau*v1 - 40*e**4*l1*tau**2*u + 1320*e**4*tau**4*u - 2660*e**4*tau**3*v + 1330*e**4*tau**3*x*y + 1200*e**4*tau**2*u**3 + 280*e**4*tau**2*u*u1 + 500*e**4*tau**2*u*x**2 - 1040*e**4*tau**2*u*y**2 - 20*e**4*tau**2*u2 - 550*e**4*tau**2*x*x1 + 550*e**4*tau**2*y*y1 + 580*e**4*tau*u**2*v + 830*e**4*tau*u**2*x*y - 490*e**4*tau*u*v1 + 275*e**4*tau*u*x*y1 + 275*e**4*tau*u*x1*y + 550*e**4*tau*u1*v + 275*e**4*tau*u1*x*y + 180*e**4*tau*v*x**2 - 180*e**4*tau*v*y**2 + 275*e**4*tau*v2 - 120*e**4*u**3*y**2 - 360*e**4*u*v**2 - 180*e**4*u*v*x*y - 180*e**4*v*v1 + 1160*e**3*e1**2*tau*y - 400*e**3*e1*l*tau**2*u - 40*e**3*e1*l1*tau**2 + 880*e**3*e1*tau**4 + 3200*e**3*e1*tau**2*u**2 + 320*e**3*e1*tau**2*u1 - 1340*e**3*e1*tau**2*x**2 + 1160*e**3*e1*tau**2*y**2 + 2320*e**3*e1*tau*u*v + 1640*e**3*e1*tau*u*x*y + 1160*e**3*e1*tau*v1 - 180*e**3*e1*u**2*y**2 - 40*e**3*e2*l*tau**2 + 280*e**3*e2*tau**2*u - 20*e**3*e3*tau**2 - 5280*e**3*g*tau**2*u - 880*e**3*g1*tau**2 + 440*e**3*l*tau**4*x - 1260*e**3*l*tau**3*u*y + 60*e**3*l*tau**3*y1 - 120*e**3*l*tau**2*u**2*x - 20*e**3*l*tau**2*u*x1 - 20*e**3*l*tau**2*u1*x - 20*e**3*l1*tau**2*u*x - 660*e**3*tau**4*u*x - 110*e**3*tau**4*x1 + 3780*e**3*tau**3*u**2*y + 450*e**3*tau**3*u*y1 + 630*e**3*tau**3*u1*y + 180*e**3*tau**3*v*x - 90*e**3*tau**3*x**2*y - 30*e**3*tau**3*y2 + 600*e**3*tau**2*u**3*x + 40*e**3*tau**2*u**2*x1 + 140*e**3*tau**2*u*u1*x - 120*e**3*tau**2*u*v*y - 360*e**3*tau**2*u*x**3 + 420*e**3*tau**2*u*x*y**2 - 10*e**3*tau**2*u*x2 - 20*e**3*tau**2*u1*x1 - 10*e**3*tau**2*u2*x + 540*e**3*tau*u**2*v*x + 450*e**3*tau*u**2*x**2*y - 180*e**3*tau*u**2*y**3 + 360*e**3*tau*u*v1*x - 240*e**3*u**3*v*y - 120*e**3*u**3*x*y**2 - 180*e**3*u**2*v1*y - 120*e**2*e1**2*l*tau**2 + 1200*e**2*e1**2*tau**2*u + 60*e**2*e1**2*tau*x*y - 60*e**2*e1**2*u*y**2 - 60*e**2*e1*e2*tau**2 - 2640*e**2*e1*g*tau**2 - 60*e**2*e1*l*tau**2*u*x - 330*e**2*e1*tau**4*x + 1890*e**2*e1*tau**3*u*y - 90*e**2*e1*tau**3*y1 + 300*e**2*e1*tau**2*u**2*x - 30*e**2*e1*tau**2*u*x1 - 30*e**2*e1*tau**2*u1*x - 60*e**2*e1*tau**2*v*y - 60*e**2*e1*tau**2*x**3 + 90*e**2*e1*tau**2*x*y**2 + 120*e**2*e1*tau*u*v*x + 180*e**2*e1*tau*u*x**2*y - 120*e**2*e1*tau*u*y**3 + 60*e**2*e1*tau*v1*x - 180*e**2*e1*u**2*v*y - 90*e**2*e1*u**2*x*y**2 - 120*e**2*e1*u*v1*y + 240*e**2*l*tau**3*u*v - 720*e**2*tau**3*u**2*v - 120*e**2*tau**3*u*v1 - 120*e**2*tau**3*u1*v + 60*e**2*tau**3*v*x**2 - 60*e**2*tau**3*v*y**2 - 30*e**2*tau**3*x**3*y + 30*e**2*tau**3*x*y**3 - 1560*e**2*tau**2*u*v**2 - 60*e**2*tau**2*u*x**4 + 150*e**2*tau**2*u*x**2*y**2 - 60*e**2*tau**2*u*y**4 - 540*e**2*tau**2*v*v1 + 30*e**2*tau**2*v1*x*y + 180*e**2*tau*u**2*v*x**2 - 180*e**2*tau*u**2*v*y**2 + 90*e**2*tau*u**2*x**3*y - 90*e**2*tau*u**2*x*y**3 + 120*e**2*tau*u*v1*x**2 - 120*e**2*tau*u*v1*y**2 - 120*e**2*u**3*v**2 - 120*e**2*u**3*v*x*y - 30*e**2*u**3*x**2*y**2 - 180*e**2*u**2*v*v1 - 90*e**2*u**2*v1*x*y - 60*e**2*u*v1**2 + 240*e*e1*l*tau**3*v - 960*e*e1*tau**3*u*v - 120*e*e1*tau**3*v1 - 480*e*e1*tau**2*v**2 - 120*e*e2*tau**3*v + 120*e*l*tau**4*v*y + 360*e*l*tau**3*u*v*x - 180*e*tau**4*u*v*y - 30*e*tau**4*v*y1 - 30*e*tau**4*v1*y - 1080*e*tau**3*u**2*v*x - 180*e*tau**3*u*v*x1 - 180*e*tau**3*u*v1*x - 180*e*tau**3*u1*v*x + 180*e*tau**2*u**3*v*y + 30*e*tau**2*u**2*v*y1 + 30*e*tau**2*u**2*v1*y + 60*e*tau**2*u*u1*v*y - 120*e1**2*tau**3*v - 30*e1*tau**4*v*y - 180*e1*tau**3*u*v*x + 30*e1*tau**2*u**2*v*y)/(240*tau)
```


# Appendix E. Exact residual expressions

The two nonzero original raw-table differences are retained below. Their corrected versions and every combined/source residual are exactly zero. These are rational-polynomial expressions, not sampled residual norms.

```json
{
  "R_gen2_6": "0",
  "R_genW2_6": "0",
  "R_genB2_6": "0",
  "R_sum2_6": "0",
  "R_gen2_5": "0",
  "R_genW2_5": "0",
  "R_genB2_5": "0",
  "R_sum2_5": "0",
  "R_gen2_4": "0",
  "R_genW2_4": "0",
  "R_genB2_4": "0",
  "R_sum2_4": "0",
  "R_gen2_3": "0",
  "R_genW2_3": "0",
  "R_genB2_3": "0",
  "R_sum2_3": "0",
  "R_gen2_2": "0",
  "R_genW2_2": "0",
  "R_genB2_2": "0",
  "R_sum2_2": "0",
  "R_gen2_1": "0",
  "R_genW2_1": "0",
  "R_genB2_1": "0",
  "R_sum2_1": "0",
  "R_gen3_8": "0",
  "R_genW3_8": "0",
  "R_genB3_8": "0",
  "R_sum3_8": "0",
  "R_gen3_7": "0",
  "R_genW3_7": "0",
  "R_genB3_7": "0",
  "R_sum3_7": "0",
  "R_gen3_6": "0",
  "R_genW3_6": "0",
  "R_genB3_6": "0",
  "R_sum3_6": "0",
  "R_gen3_5": "0",
  "R_genW3_5": "0",
  "R_genB3_5": "0",
  "R_sum3_5": "0",
  "R_gen3_4": "0",
  "R_genW3_4": "0",
  "R_genB3_4": "0",
  "R_sum3_4": "0",
  "R_gen3_3": "0",
  "R_genW3_3": "-1/2*tau**2*a*e*K0 + 1/2*a*e*u**2*K0",
  "R_genB3_3": "1/2*tau**2*a*e*K0 - 1/2*a*e*u**2*K0",
  "R_sum3_3": "0",
  "g4_primitive": "0",
  "g3_primitive": "0",
  "e6_primitive": "0",
  "e5_primitive": "0",
  "manuscript_T0_exact": "0",
  "R_K_groups": "0",
  "R_G": "0",
  "R_FI": "0",
  "R_FC": "0",
  "FULL_e3_minus_A3Phi": "0",
  "lower_state_K0_e3": "0",
  "lower_state_K0_e4": "0",
  "lower_state_K0_e5": "0",
  "lower_state_K0_e6": "0",
  "lower_state_K0_e7": "0",
  "lower_state_K0_e8": "0",
  "lower_state_Km1_e3": "0",
  "lower_state_Km1_e4": "0",
  "lower_state_Km1_e5": "0",
  "lower_state_Km1_e6": "0",
  "lower_state_Km1_e7": "0",
  "lower_state_Km1_e8": "0",
  "R_genW3_3_CORRECTED": "0",
  "R_genB3_3_CORRECTED": "0"
}
```


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts, and review the proof using text-only reasoning before writing the verdict JSON.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g SKILL.md .agents ../expert_guidance ../fact_graph/facts' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
exec
/bin/bash -lc 'cat ../fact_graph/facts/49bf9327e2f93d1d.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 49bf9327e2f93d1d
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete second periodic obstruction on the double-degenerate orthogonal loop

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are
\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,
\qquad Z=\int_0^L\frac w\tau B\,ds,
\qquad K_{\rm new}=4\int_0^L\frac w\tau R\,ds.
\]
They depend on the specified geometry, frame, origin and \(k\), and contain
no unknown physical field.


Assume in addition
\[
K_{\rm new}=0,\qquad J_5+Z=0.                                      \tag{D0}
\]
Together with the stated \(\psi(L)=0\) and nowhere-zero \(\tau\), these
are the double-degenerate hypotheses. Retain the actual wall coefficients
\(f_{i,r}=[t^r]f_i(s,t)\) for \(2\le r\le7\), with their factorials
included. Thus \(f_{1,2}=a,f_{1,3}=b,f_{1,4}=c,f_{1,5}=d_1\) and
\(f_{2,2}=e,f_{2,3}=f,f_{2,4}=g,f_{2,5}=d_2\). The sixth and seventh
coefficients are arbitrary actual smooth periodic functions.

For every nonnegative integer \(j\), define
\(H_j=\operatorname{Im}(X+iY)^j\),
\(C_j=\operatorname{Re}(X+iY)^j\), and
\(r_\perp^2=X^2+Y^2\); thus \(H_0=0\), \(C_0=1\).

The following finite scalar prescription defines the new obstruction
before stating its properties. Every derivative in it acts on the
complete coefficient to its right.

For every integer \(j\), define \(h_j\); define the following scalar
operator and coefficient for positive even \(j\):
\[
h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},\qquad
\mathcal L_j z=\frac{j(j+2)}{j+1}
 [\tau z'+(\tau'/2+(j+1)\delta)z],\quad
c_{j,1}=\frac{j(j+2)}{j+1}\tau .
\]
Only positive even \(j\) are used in the transport equations. Negative
parameter values used in the proof refer solely to rational coefficient
identities, not physical origins.

Define the geometric function and the periodic primitives
\[
\begin{split}
V_{\rm aux}&=\frac{(ae)'}{\tau}+\frac{a'x-e'y}{2\tau}
 +\frac{b'-f'}{4\tau}
 +\frac{\delta}{\tau^2}
       [2ae+ax-ey+(b-f)/2-xy/2]\\
 &\quad+\frac32(ay+ex)+\frac12(x^2-y^2),\\
\Lambda&=\frac w2(a^2-e^2),\qquad V=wV_{\rm aux},\\
I_0(s)&=\int_0^s\frac w\tau(d_1-d_2+B)\,dt,\qquad
I_R(s)=\int_0^s\frac w\tau R\,dt,\\
\Delta\Lambda&=\Lambda(s)-\Lambda(0),\qquad
\Delta V=V(s)-V(0).
\end{split}                                                       \tag{1}
\]
The integrands in (1) are evaluated at the integration variable \(t\).
For an even integer \(n\ge2\), a real constant \(C\), and
\(\ell_n=\ell_0-(n+1)\delta/\tau\), set
\[
Z_n(C)=w^{-1}\left[
 C-\frac{n(n+3)}{n+2}I_0
 -\frac{n^2(n+3)}{n+2}\Delta\Lambda
 -\frac{2n}{(n+1)(n+2)}I_R
 -\frac{n}{n+2}\Delta V\right].                                  \tag{2}
\]
In particular \(h_n Z_n(C)\) is retained as a full forced function,
including all of its derivatives.

We next define five real coefficient arrays. An array at relative degree
\(j\) is written \(\mathcal V_j=\{(c_{j,q},s_{j,q})\}_q\). It represents on the unit
normal circle
\[
 \sum_q[c_{j,q}\cos((n+q)\theta)+s_{j,q}\sin((n+q)\theta)] .
\]
Its homogeneous extension has degree \(n+j\).
Let \(\mathcal V_0\) have only \(q=0\), with pair \((0,1)\).
For \(j=1\) the only offset is \(q=1\); for \(j\ge2\) the allowed offsets
are \(2-j,4-j,\ldots,j\). Missing entries are zero. Coincident signed
frequencies are added, and zero sine modes are zero.

For a pair at offset \(q\), define
\[
T_q(c,s)=(c'+\ell_n c-\tau(n+q)s,\quad
          s'+\ell_n s+\tau(n+q)c).
\]
The operator \(T\) applies this to each pair. For functions \(u,v\), the
map \(M(u,v)\) sends a pair \((c,s)\) at \(q\) to the two contributions
\[
 q+1:\ \tfrac12(uc-vs,\ vc+us),\qquad
 q-1:\ \tfrac12(uc+vs,\ -vc+us).
\]
Let \(M_r=M(x,y)\), \(M_b=M(\xi_1,\xi_2)\), and
\(M_e=M(\eta_1,\eta_2)\). For \(a=0,\ldots,4\), put
\[
\begin{split}
\widehat Q_a={}&(a+1)M_r^aT^2
 +a(a+1)M_r^{a-1}M_bT+\tfrac{a+1}{4}K_cM_r^a\\
 &+\tfrac{a(a+1)}4 M_r^{a-1}M_e
 +\tfrac{5a(a-1)(a+1)}{24}M_r^{a-2}M_b^2
 +k^2{\bf1}_{a=0}\operatorname{Id}. 
\end{split}                                                       \tag{3}
\]
Terms with zero numerical prefactors are omitted before taking powers,
so no negative power is used.

Here are explicit finite wall sums. For integers \(0\le j<k\le6\) and
\(1\le h\le k-j\), set
\[
\begin{split}
D_{j,q,h}(n)&=\sum_{v=0}^h(-1)^{h-v}
 \binom{n+(j+q)/2}{v}\binom{(j-q)/2}{h-v},\\
A_{i,m,h}&=\sum_{\substack{a_1+\cdots+a_h=m\\a_\ell\ge1}}
                    \prod_{\ell=1}^h f_{i,a_\ell+1},\\
U_{1,k}&=\sum_{j=0}^{k-1}\sum_q\sum_{h=1}^{k-j}
 A_{1,k-j,h}D_{j,q,h}
 [\cos(h\pi/2)c_{j,q}+\sin(h\pi/2)s_{j,q}],\\
U_{2,k}&=\sum_{j=0}^{k-1}\sum_q\sum_{h=1}^{k-j}
 A_{2,k-j,h}D_{j,q,h}
 [\cos((q+h)\pi/2)c_{j,q}+\sin((q+h)\pi/2)s_{j,q}].
\end{split}                                                       \tag{4}
\]
An empty composition sum is zero. Generalized binomial notation in (4)
means the finite falling-factorial polynomial divided by the factorial;
all the actual section exponents at \(n\ge2\) are nonnegative integers.

For \(j=1,\ldots,5\), construct successively
\[
 G_j=-\sum_{a=0}^{j-2}\widehat Q_a\mathcal V_{j-2-a},\qquad
 (p^c_{j,q},p^s_{j,q})=
       \frac{(G^c_{j,q},G^s_{j,q})}{(j-q)(2n+j+q)}
 \quad(q=2-j,\ldots,j-2),                                      \tag{5}
\]
where the offsets in the last range increase by two. For \(j=1\) the
source and the particular list are empty. Take
\[
\begin{split}
(c_{j,q},s_{j,q})&=(p^c_{j,q},p^s_{j,q})\quad(q<j),\\
c_{j,j}&=-U_{1,j}-\sum_{q<j}p^c_{j,q},\\
s_{j,j}&=-\sin(j\pi/2)
  [U_{2,j}+\sum_{q<j}\sin(q\pi/2)p^s_{j,q}]\quad(j\text{ odd}),\\
s_{2,2}&=Z_n(C),\qquad s_{4,4}=0 .
\end{split}                                                       \tag{6}
\]
Thus all arrays in (5)--(6) are explicitly specified finite scalar
operations. In particular \(\mathcal V_5\) is included. Write
\(W_{n+j}\) for \(h_n\) times the homogeneous polynomial represented by
\(\mathcal V_j\).

Finally form
\[
\begin{split}
G_6&=-\sum_{a=0}^4\widehat Q_a\mathcal V_{4-a},\\
E_n(C)&=U_{1,6}+U_{2,6}
 +\frac{G^c_{6,-4}}{10(n+1)}
 +\frac{G^c_{6,0}}{6(n+3)}
 +\frac{G^c_{6,4}}{2(n+5)},\\
\Theta_n(C)&=\frac{n+5}{n+4}\int_0^L\frac{w^2}{\tau}E_n(C)\,ds,\\
J_7&=\int_0^L\frac{w^2}{\tau}(f_{1,7}+f_{2,7})\,ds,\\
B_n^{(2)}&=\int_0^L\frac{w^2}{\tau}\,
       \frac{E_n(0)|_{f_{1,7}=f_{2,7}=0}}{n}\,ds.
\end{split}                                                       \tag{7}
\]
The restriction in the last line is extraction of the lower-wall part
of the explicit coefficient expression; the original walls themselves
are not changed.

To give finite geometric exclusion tests, let
\(\mathfrak d(n)=(n+1)(n+3)(n+5)\), \(n_l=2+2l\) for \(0\le l\le8\),
and define
\[
 q_j=[t^j]\sum_{l=0}^8
   \mathfrak d(n_l)B_{n_l}^{(2)}
   \prod_{\substack{0\le m\le8\\m\ne l}}\frac{t-2m}{2(l-m)}
 \quad(0\le j\le8).                                             \tag{8}
\]
Define \(p_j\) by
\[
 \sum_{j=0}^8p_jt^j
   =J_7(t^3+15t^2+71t+105)+\sum_{j=0}^8q_jt^j.                 \tag{9}
\]
The condition \(H_{2,\mathrm{mon}}\) holds if either all \(p_j\),
\(j\ge1\), are nonnegative with at least one positive, all are nonpositive
with at least one negative, or all vanish and \(p_0\ne0\).

For a second condition let \(Q(t)=\sum q_jt^j\). If \(Q\ne0\), put
\[
 M=\max\{j:q_j\ne0\},\quad \epsilon_Q=\operatorname{sign}(q_M),
 \quad S_Q=\sum_{j<M}|q_j|,\quad
 R_Q=1+\frac{S_Q}{|q_M|},\quad
 C_Q=\sum_{j=0}^M|q_j|R_Q^j.
\]
If \(Q=0\), put \(\epsilon_Q=1,R_Q=1,C_Q=0\).
The condition \(H_{2,\mathrm{dom}}\) is
\[
                 \epsilon_QJ_7>C_Q/105.                         \tag{10}
\]
These conditions consist of finitely many specified derivatives,
integrals, arithmetic operations, and comparisons of the given
geometric data. No decision algorithm for arbitrary black-box smooth
functions is asserted.

**Theorem.** The following conclusions hold.

1. The construction (1)--(7) uses the complete original finite jet
   equations through the degree \(n+6\) compatibility, for every positive
   even \(n\), including \(n=2\). Its raw residual, before adding the
   degree-\(n+4\) free harmonic, is \((n+6)h_nE_n(C)\).
   Adding \(y(s)H_{n+4}\) and its complete degree-\(n+5\) response gives
   exactly
   \[
       \mathcal L_{n+4}y+(n+6)h_nE_n(C)=0.                       \tag{11}
   \]
   Equation (11) has a smooth periodic solution if and only if
   \(\Theta_n(C)=0\); when it has one, its arbitrary homogeneous constant
   is retained.

2. If \(O_j^{(1)}\) denotes the accepted first obstruction, normalized
   explicitly by
   \[
   O_j^{(1)}=\frac{j(j+3)}{j+2}
      \left[J_5+Z+\frac{K_{\rm new}}{2(j+1)(j+3)}\right],
   \]
   the full propagated constant response satisfies
   \[
       \Theta_n(C+\eta)-\Theta_n(C)=\eta O_{n+2}^{(1)}=0.
                                                                    \tag{12}
   \]
   All legal smooth periodic particular-representative changes give the
   same period. The exact evaluation is
   \[
       \boxed{\frac{\Theta_n}{n(n+5)/(n+4)}=J_7+B_n^{(2)}}.       \tag{13}
   \]
   In particular the seventh-wall term is a sum. The part of
   \(B_n^{(2)}\) involving sixth-wall coefficients is exactly
   \[
       4\int_0^L\frac{w^2}{\tau}(e f_{1,6}-a f_{2,6})\,ds .
                                                                    \tag{14}
   \]
   All remaining terms are given by the finite prescription (1)--(7);
   no unspecified residual is part of the definition.

3. The expression in (13) is the restriction to positive even integers
   of a single real rational function of \(n\), with
   \[
      \mathfrak d(n)[J_7+B_n^{(2)}]
              \text{ a polynomial of degree at most }8.        \tag{15}
   \]
   This is a proven upper bound, not a claimed exact generic degree.
   Formula (8) therefore gives exactly the coefficients of
   \(\mathfrak d(2+t)B_{2+t}^{(2)}\). There are no missing low-order or
   residue-class exceptions. A change of marked origin on the same
   oriented curve from \(0\) to \(b\) multiplies \(J_7\),
   \(B_n^{(2)}\), and all \(p_j,q_j\) by the common positive factor
   \(e^{-4\psi(b)}\); both conditions in (9)--(10) are consequently
   independent of this choice.

4. Every nonzero real projection of a hypothetical actual common field
   with \(F_1=F_2\) has a finite positive even origin \(n\) and must
   satisfy \(J_7+B_n^{(2)}=0\). The two actual real phases supply two
   distinct such origins after real constant elimination.
   \(H_{2,\mathrm{mon}}\) permits at most one positive even zero, and
   \(H_{2,\mathrm{dom}}\) permits none. Consequently
   \[
      \boxed{\text{(D0) and }(H_{2,\mathrm{mon}}\text{ or }
           H_{2,\mathrm{dom}})\quad\Longrightarrow\quad
             F_1\not\equiv F_2.}                               \tag{16}
   \]
   This is a new conditional exclusion of the stated original pair,
   with the fixed coefficient-one incident plane, original complete
   walls, and actual complete sources.

5. The dominance condition is compatible with arbitrary fixed lower
   data satisfying (D0) at the coefficient level: the seventh-wall sum
   alone can change \(J_7\) to either sign and arbitrary finite size.
   More precisely, relative to any already existing pair of smooth
   geometries satisfying all the stated geometric (D0) hypotheses, the
   first wall can be modified in an arbitrarily small collar by a
   \(C^1\)-small smooth perturbation which preserves the curve, the
   frame, all wall jets through six and their \(s\)-derivatives, and all
   the stated topological and exposure hypotheses, while prescribing
   \(J_7\) sufficiently far in the sign required by (10).
   This is a relative geometric compatibility statement. It asserts
   neither existence of a starting admissible (D0) geometry nor
   realization of an equal-data physical pair, and is not used to
   replace the given walls in (16).

All boundary expansions here are finite one-sided jets. No analytic wall,
convergent formal tower, genericity, density, or unconditional nonempty
family is asserted. Twist zeros, other angles, unrestricted (D0), and
general N/X/CB/SC uniqueness remain outside this theorem.

## proof
# Proof of the complete second obstruction and scoped exclusion

## 1. Accepted input and the exact finite-jet equation

The sole direct predecessor is fact 5c672a0e2a039ba2. Its full statement
and proof are used at their stated scopes: the complete conjugated
finite-jet equation, the first obstruction for every positive even
origin, its full inhomogeneous periodic equation, and the actual
two-real-origin entrance for the original coefficient-one plane.
Its predecessors e134fee5ad2d6fa8 and 2c98210dc59fde04 are not used outside
the scopes already included in that fact. No external theorem, computed
sample, unverified note, or independent helper result is a premise of
this proof.

Let rho=xX+yY, h=1-rho, Jrot=-Y partial_X+X partial_Y,
D=partial_s-tau Jrot, and beta=D rho=xi1 X+xi2 Y. In a sufficiently
small tube h>0. The accepted exact equation for W=h^(1/2)U is

 [Delta_perp+D(h^(-2)D)+k^2+Kc/(4h^2)
             +(D beta)/(2h^3)+5 beta^2/(4h^4)]W=0.             (P1)

Its wall substitutions are the original zero wall substitutions,
because h^(1/2) is a positive real unit. This multiplication also
preserves the leading section and the real physical span. We use it as
an exact change of finite jets; there is no assertion of PDE continuation
through material or convergence of a normal series.

Expand only the raising terms needed for the present row. The coefficient
of transverse degree a in the operator other than Delta_perp is

 Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
      +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)(D beta)/4
      +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).          (P2)

For example h^(-2) has coefficient (a+1)rho^a;
2 beta h^(-3)D has coefficient a(a+1)rho^(a-1)beta D;
the last coefficient is (5/4)binom(a+1,3).
A zero numerical coefficient is omitted before a negative power would
be read. Thus Q0 through Q4 in (P2) are the complete operators required,
including every potential and derivative term. The finite equations are

 Delta_perp W_(n+j)=-sum_(a=0)^(j-2) Q_a W_(n+j-2-a),
                         j=1,...,6,                         (P3)

with an empty sum for j=1 and W_n=h_n H_n.
In particular W_(n+5) is absent from the final PDE source but present
in both final wall substitutions.

## 2. The forced primitive and the first four solved rows

Write M=n+1 and ell=ell0-M delta/tau. The accepted first-row calculation
gives the canonical second section

 W_(n+2)=h_n{r_perp^2(p H_n+q C_n)+B_n C_(n+2)}
                         +z_n H_(n+2),
 p=-(ell'+ell^2-n^2 tau^2+k^2+Kc/4)/(4M),
 q=n(2tau ell+tau')/(4M)=-n delta/2,
 B_n=n[(f-b)/2+M ae].                                    (P4)

The first odd section is -n h_n[a C_(n+1)+e H_(n+1)].
The complete odd response to the last term in (P4) is
-(n+2)z_n[a C_(n+3)+e H_(n+3)]. Neither this function nor its
descendants will be removed.

For clarity the accepted full local first forcing is

 F_n=(d1-d2)+B+n Lcal+Sder/(n+3)
                         +2R/[(n+1)(n+3)],
 Lcal=delta(a^2-e^2)+tau(aa'-ee'),
 Sder=tau Vaux'+2delta Vaux.                             (P5)

Fact 5c672a0e2a039ba2 proves (P5) from the entire first finite row,
with the normalizations in its statement; it is not inferred from the
value of its periodic integral. It also proves

 (w/tau)Lcal=[w(a^2-e^2)/2]',
 (w/tau)Sder=(w Vaux)',
 L_(n+2) z_n=-n(n+4)h_n F_n,                             (P6)

where L_j here denotes the scalar operator mathcal L_j in the statement.
The complete solution of this forced equation is

 z_n=h_(n+2)[C-kappa_n integral_0^s (w/tau)F_n],
 kappa_n=n(n+3)/(n+2).                                  (P7)

Use (P5)--(P6) to perform only the two exact-derivative integrations.
This gives

 integral_0^s (w/tau)F_n
   =I0+n DeltaLambda+DeltaV/(n+3)
                              +2IR/[(n+1)(n+3)].        (P8)

Since h_(n+2)/h_n=w^(-1), (P7)--(P8) give exactly (2).
The periods of I0 and IR are respectively J5+Z and Knew/4. On (D0)
they vanish, and the other two differences in (P8) are periodic
functions by their explicit endpoint definitions. All constants C
therefore remain available, and every coefficient in (2) is smooth and
periodic. This proves the required periodicity without replacing z_n
by a homogeneous solution.

## 3. Verification of the real harmonic prescription

In the array calculations and denominator tables, V_j denotes the
array mathcal V_j in the statement. The scalar potential in (P4)
has been written out as k^2+Kc/4 to distinguish it from the array V0.

For a homogeneous function of degree d=n+j with angular frequency
m=n+q, the transverse Laplacian on the unit circle multiplies its
angular coefficient by

 d^2-m^2=(j-q)(2n+j+q).                                (P9)

For n>=2 and q=2-j,4-j,...,j-2 these factors are positive.
The smallest variable factor is 2(n+1). The homogeneous extension is
a polynomial: equivalently its complex angular factor has exponents

 A=n+(j+q)/2,   B=(j-q)/2

in (X+iY)^A(X-iY)^B, both nonnegative integers. This observation
only defines the real cosine and sine basis; all coefficient
operations in the statement are real. It includes signed frequencies
at n=2 and zero sine modes, without treating duplicate tags as
independent polynomials.

On the unit circle D acts on a real pair as
(c'-tau m s,s'+tau m c). Dividing W by h_n adds ell to each derivative,
which is exactly T_q. The four elementary products of cos(theta) and
sin(theta) with cos(m theta) and sin(m theta) give the two shifts in
M(u,v). Applying them to rho, beta, and D beta gives (3) directly
from (P2), in the displayed order. In particular T^2 differentiates
ell, tau, the wall functions, and every primitive as required.

At the first ray v1=(1,0), with wall direction w1=(0,1), the
degree-(n+j) complex angular factor at v1+u w1 is

 (1+iu)^(n+(j+q)/2)(1-iu)^((j-q)/2).

Its coefficient of u^h is i^h D_(j,q,h), by the binomial theorem.
At the second ray v2=(0,1), with the actual graph direction
w2=(-1,0), the same expression is multiplied by
sigma_n i^q, where sigma_n=(-1)^(n/2).
Replacing u by f_i(s,t)/t, and extracting total degree n+k, gives
precisely the finite composition coefficient A_(i,k-j,h).
Thus the exact lower wall shifts satisfy

 S_(1,k)=h_n U_(1,k),    S_(2,k)=sigma_n h_n U_(2,k).     (P10)

All terms with j<k occur in (4). This also proves there is a single
rational formula across the two even residue classes.

Dividing the source coefficient in (P3) by (P9) proves (5).
The first ray value of the particular is sum p^c. The cosine
harmonic has first ray value one, so (6) fixes its coefficient.
For odd j the second ray value of the sine harmonic, divided by
sigma_n, is sin(j pi/2)=1 or -1. The cosine modes vanish on this
ray. This gives the odd line of (6), uniquely.

At j=2, the construction just checked agrees with (P4); its only free
harmonic is z_n H_(n+2). At j=3, odd uniqueness gives the accepted
complete third section including its z_n response.
At j=4, the compatibility of the two ray values is exactly the complete
first obstruction equation in (P6), which (2) solves.
The choice s_(4,4)=0 fixes one periodic particular section. At j=5,
odd uniqueness again imposes both full wall values. Therefore the
prescription solves every required lower PDE and both wall substitutions
through n+5. It does not assume existence of an infinite formal field.

## 4. The whole degree n+6 projection and seventh- and sixth-wall terms

Let r=n+6. If Q is homogeneous of degree r, integration by parts on
[0,pi/2] gives

 P_r(Delta_perp Q)=r[Q(v1)-sigma_r Q(v2)],
 P_r F=integral_0^(pi/2) sin(r theta)F(cos theta,sin theta)dtheta,
 sigma_r=cos(r pi/2)=-sigma_n.                          (P11)

Indeed on the unit circle Delta_perp Q=Q_(theta theta)+r^2 Q,
the endpoint sine values vanish, and the endpoint cosines give (P11).
Thus the necessary and sufficient compatibility of a polynomial
solution of the final PDE with ray values -S1,-S2 is
P_r(source)+r(S1-sigma_r S2)=0. Sufficiency also follows from (P9):
the source has only frequencies of magnitude at most r-2; its
particular polynomial is fixed by those divisions, a cosine harmonic
fixes the first ray, and (P11) fixes the second. A sine harmonic
remains free.

In G6 the offsets are -4,-2,0,2,4. All sine projections vanish.
For a cosine frequency m=n+q, product-to-sum integration gives

 P_r cos(m theta)
  =[1-cos((r+m)pi/2)]/[2(r+m)]
   +[1-cos((r-m)pi/2)]/[2(r-m)].                       (P12)

The nonzero offsets are exactly -4,0,4, with respective values

 r/[10(n+1)],   r/[6(n+3)],   r/[2(n+5)].              (P13)

The zero-frequency value and n=2's negative frequency are already
included in this formula. Equations (P10)--(P13) show that the complete
raw residual is r h_n E_n(C), exactly as defined in (7).
In particular it includes U_(1,6) and U_(2,6), hence W_(n+5).

The seventh coefficients cannot have entered an earlier section or a
PDE operator. Their only occurrence is the first displacement of
W_n. Direct differentiation gives

 partial_Y H_n(1,0)=n,
 (-partial_X)H_n(0,1)=n sigma_n.

Because sigma_r=-sigma_n, their whole residual is
n(n+6)h_n(f17+f27). Thus E_n contains exactly
n(f17+f27); extracting those coefficients gives (13) and its sum sign.

For completeness the sixth coefficients also have a closed contribution.
They enter W_(n+5) only through W_n's first wall shifts, producing

 -n h_n[f16 C_(n+5)+f26 H_(n+5)].

Their two final derivatives contribute
n(n+5)h_n(e f16-a f26) to the combined lower wall shift.
The only other final occurrences are the first shifts of
W_(n+1)=-n h_n[a C_(n+1)+e H_(n+1)], which contribute
-n(n+1)h_n(e f16-a f26).
The difference in the combined lower wall shift is
4n h_n(e f16-a f26). The raw angular residual multiplies that
shift by n+6, so its contribution is
4n(n+6)h_n(e f16-a f26). No sixth coefficient occurs in the final
PDE source through W_(n+4). Dividing this raw contribution by
n(n+6)h_n and integrating with w^2/tau proves (14).

## 5. New harmonic transport, constants, and representative invariance

Put j=n+4 and add y H_j to the degree-j section. Its full next response
is -j y[a C_(j+1)+e H_(j+1)]. This is harmonic, and its two coefficients
are forced by the quadratic-wall displacements of yH_j.
The final source contribution is -Q0(yH_j).
Its cosine coefficient is j(2tau y'+tau'y), whose angular projection
is multiplied by (j+2)/[2(j+1)].
The combined two wall shifts contribute j delta y, multiplied by j+2
in the raw residual; the quadratic products cancel.
Their sum is exactly

 L_j y=j(j+2)/(j+1)[tau y'+(tau'/2+(j+1)delta)y].        (P14)

This proves (11), including the full n+5 response. Since L_j h_j=0,
the entire solution of this row is

 y=h_j[C4-integral_0^s (n+6)h_n E_n(C)/(c_(j,1)h_j)] . (P15)

Every homogeneous constant C4 is retained.
The integrand has period integral Theta_n(C), because
h_n/h_(n+4)=w^2 and c_(n+4,1)=(n+4)(n+6)tau/(n+5).
Consequently (P15) is periodic exactly when Theta_n(C)=0.
The preceding polynomial sufficiency argument then constructs the
degree n+6 section, still with its own arbitrary sine harmonic.

We now compute the response to C before selecting C=0 for the period.
Set m=n+2 and replace C by C+eta in the full five sections.
The complete difference chain is:

 degree m:       eta h_m H_m;
 degree m+1:    -eta m h_m[a C_(m+1)+e H_(m+1)];
 degree m+2:     eta times the accepted canonical second section
                 for origin m, with its additional H_(m+2)
                 coefficient zero;
 degree m+3:     eta times the accepted complete canonical third
                 section for that origin.

To check the third line, its only PDE source is -Q0(eta h_m H_m).
The inverse factor in (5) is 4(m+1), exactly the accepted second
particular factor. Both ray values are its complete origin-m lower
shifts, and the additional sine harmonic is zero in both prescriptions.
Thus the polynomials coincide. For the fourth line the sources are
-Q0 of the entire degree m+1 difference and -Q1 of the degree m
difference, and both wall values include that just-matched degree m+2
section. Odd uniqueness proves equality with the entire third
section, not only its leading harmonic.
This verifies all propagated states through n+5.

It follows, in this fixed real harmonic prescription, that the raw
residual difference is exactly eta times the accepted raw first
residual R_m^(1). With a different smooth periodic particular
prescription, the degree m+2 comparison can instead differ by
chi(s)H_(m+2). Its degree m+3 comparison then differs by
-(m+2)chi[a C_(m+3)+e H_(m+3)], and (P14) adds
L_(m+2)chi to the raw residual. The normalization is the same
c_(m+2,1)h_(m+2) as in the accepted definition of O_m^(1).
The derivative contribution has period

 integral_0^L L_(m+2)chi/(c_(m+2,1)h_(m+2))
       =integral_0^L (chi/h_(m+2))'=0.                 (P16)

Thus the exact change is eta O_m^(1), with no extra degree factor.
On (D0) the accepted formula gives O_m^(1)=0 for every positive
even m, proving (12).

A legal representative change at degree n+2 is paid by subtracting
the same periodic function from its free coefficient. This keeps
the full degree n+2 section unchanged; the complete degree n+3
section is then unchanged by odd uniqueness. Any remaining
degree n+4 difference is a periodic sine harmonic, whose full
n+5 response and zero-period transport are given by (P14)--(P16).
An independent change of the integration constant is exactly the
chain just computed. This covers all legal periodic representatives.
It justifies selecting C=0 in (7) while keeping the entire particular
function (2). It says nothing about any n+8 row.

## 6. Rational degree dependence and the two removable even factors

In this section n is an algebraic parameter in the explicitly printed
coefficient formulas. The functions I0,IR,DeltaLambda,DeltaV and all
geometric data are independent of n. Formula (2) has denominator
dividing (n+1)(n+2). T is affine in n, all M maps are independent of n,
and each wall coefficient D_(j,q,h) is polynomial of degree at most h.
Derivatives in s do not add n denominators.

Write A_r=n+r. The complete frequency-resolved denominator audit is

 row    particular offsets        particular denominator bounds     harmonic bound
 V2     0                         A1                                A1 A2
 V3     -1,1                      A1, A2                            A1 A2
 V4     -2,0,2                    A1, A1 A2, A1 A2 A3               A1 A2 A3
 V5     -3,-1,1,3                 A1, A1 A2, A1 A2 A3,
                                  A1 A2 A4                          A1 A2 A3 A4.       (P17)

Each entry can be checked before any cancellation between unrelated
coefficients. For V4 offset -2 only Q2V0 can reach it; its division
introduces A1. At offset 0, Q0V2 can use only V2 offset 0, and the
other sources are regular or have A1; its division introduces A2.
At offset 2, the full V2 harmonic can occur, with A1 A2, and the
division introduces A3. For V5 the sources at offsets -3,-1,1,3
have respectively bounds 1,A1,A1 A2,A1 A2; their new divisions
introduce A1,A2,A3,A4. In the last two entries a common A1 A2
bound includes all relevant lower sources. The harmonic bounds
follow by the linear wall sums from already constructed sections.
For V2 its cosine harmonic is actually polynomial, but the sine
harmonic has the stated A1 A2 bound.

Before the final angular divisions, the selected G6 offsets
-4,0,4 have denominator bounds 1,A1 A2,A1 A2 A3.
After (P13) their bounds are A1,A1 A2 A3,A1 A2 A3 A5.
The wall terms have bound A1 A2 A3 A4. Thus the product A1...A5
clears E_n, without any repeated factor.

We can remove A4 pointwise by using the full fifth-section derivatives.
Let g^c_q,g^s_q be the coefficients of G5. Direct substitution of
the harmonic coefficients in (6) gives

 D1=partial_(w1)W_(n+5)(v1)/h_n
    =-(n+5)U_(2,5)-g^s_(-3)/(2A1)+g^s_(-1)/6
                              -g^s_1/(2A3)+g^s_3/2,
 D2=partial_(w2)W_(n+5)(v2)/(sigma_n h_n)
    =(n+5)U_(1,5)+g^c_(-3)/(2A1)+g^c_(-1)/6
                              +g^c_1/(2A3)+g^c_3/2.     (P18)

Here is the complete sign and division check. Put d=n+5,m=n+q.
The first derivative multiplies each particular sine coefficient
by m-d sin(q pi/2); the second multiplies each particular cosine
coefficient by d-m sin(q pi/2). Divide by (d-m)(d+m).
For q=-3,-1,1,3 the values of sin(q pi/2) are 1,-1,1,-1.
The resulting first factors are -1/(2A1),1/6,-1/(2A3),1/2;
the second factors are 1/(2A1),1/6,1/(2A3),1/2.
The remaining harmonic terms are the two U terms printed in (P18).
This checks the actual direction w2=-partial_X as well.

In U_(1,6)+U_(2,6), the entire j=5 contribution is a D1+e D2.
The other terms use only V0 through V4. By (P17)--(P18) all of
them have denominator dividing A1 A2 A3. The final bulk adds A5,
so

 d_star(n)=A1 A2 A3 A5 clears E_n pointwise.            (P19)

For growth, V0 is O(1), V1 is O(n), and (2) is O(n^2).
Inductively a source Q_a V_l increases growth by at most two powers,
a particular inverse reduces it by one, and a wall shift from l
to j multiplies by a polynomial of degree at most j-l.
Thus V_j=O(n^j) for j<=5. The final wall sum is O(n^6),
and the final projected source divided by n+6 is O(n^5).
Consequently E_n=O(n^6).

The apparent factor 1/n in (7) is removable. At the algebraic
parameter n=0 the complete physical polynomial sections vanish:
H0=0, Z0(0)=0, all particular inverse factors are nonzero,
odd two-ray solutions are unique, and the even free sine coefficients
have been set to zero. Coincident signed frequencies must first be
combined, which is legitimate because their inverse multipliers agree.
This proves E_0(0)=0 for every s. The same argument includes the
seventh coefficients. Therefore d_star E_n(0)/n is a polynomial
of degree at most nine. Integrating its finitely many coefficients
against w^2/tau preserves this assertion.

The remaining even factor A2 disappears after the periodic integral.
This is a Laurent-residue argument about finite rational formulas,
not a claim of a negative physical origin or a ray identity for
arbitrary real n. Take the coefficient residues at n=-2, and then
combine their signed harmonics at that even integer. Every possible
pole is simple by (P17). Multiplication by h_n is analytic in n
and periodic in s.

The relative degree-0 and degree-1 sections have no pole.
In V2 only Z_n can have a pole at -2; its sine frequency n+2
specializes to zero, so the entire degree-zero residue polynomial
vanishes. The other V2 sector has denominator A1 and is regular.

In V3 the potentially singular particular at q=1 has degree one
and frequency -1. Its q=3 cosine correction subtracts its cosine
coefficient, and its q=3 sine correction adds its sine coefficient.
Thus its residues cancel using cos(-theta)=cos(theta) and
sin(-theta)=-sin(theta). The full Z_n response has the prefactor
n+2, so is regular. The complete degree-one residue is zero.

In V4 the q=-2 sector is regular. The potentially singular q=0
sector has degree two and frequency -2. The q=2 sine residue has
frequency zero and is physically zero. No q=2 cosine pole survives:
the only possible source is Q0 on Z_n H_(n+2), whose cosine
coefficient contains the factor n+2. Explicitly T^2 applied to a
pure sine coefficient s has cosine coefficient
-(n+2)[2tau s'+(tau'+2ell_n tau)s]. This cancels its simple pole.
The q=4 harmonic can have frequency two. Hence the whole V4
residue, after multiplication by h_(-2), is a homogeneous degree-two
polynomial. Its Laplacian and its two ray values vanish, because
the full lower residues vanish. It must be chi(s)H2 for a smooth
periodic chi.

The V5 residue is also a genuine degree-three polynomial. Its
q=-3 sector, the only frequency whose absolute value could exceed
three, is regular at -2. All remaining signed frequencies have
absolute value at most three. Its PDE source has zero residue
because the full V3 and V2 residues vanish. Its two boundary
values come solely from the quadratic shifts of chi H2.
Odd uniqueness therefore gives exactly
-2chi[a C3+e H3].

The complete final raw residue is consequently L2 chi, by (P14).
This residue has a homogeneous degree-two PDE source, so the
specialized angular projection is legitimate. In particular the
otherwise excessive source offsets q=-4,-2 have no pole at -2;
only the polynomial residue is projected. The coefficients in (P13)
at this even integer agree with its actual Green integral.
Regular parameter changes of ray factors cannot create a pole,
since all coefficient poles are simple.

The normalizing denominator at -2 is c_(2,1)h2, which is nonzero,
and its periodic integral of the residue is
integral (chi/h2)'=0. The scalar relating Theta_n to the normalized
integral E_n/n is n(n+5)/(n+4), whose value at -2 is -3, also
nonzero. Thus the integrated rational function in (13) has zero
residue at -2. Cancelling A2 in its denominator proves (15):
the resulting degree is at most eight over
mathfrak d(n)=A1 A3 A5. The seventh term is constant in n and
does not affect any of these removability arguments.

This proof establishes polynomiality and the degree bound before any
evaluation at finitely many n. The nine values in (8) recover that
already-proved polynomial by the explicit Lagrange formula; they do not
supply an inference from finite samples to all degrees.

## 7. Change of marked origin

Keep the oriented curve and its actual frame fixed and choose a new
marked origin b. Then psi_b(s)=psi(s)-psi(b) and

 w_b=e^(-2psi(b))w,
 h_j^b=alpha_j h_j,
 alpha_j=sqrt(|tau(b)|/|tau(0)|) exp((j+1)psi(b)).       (P20)

Each alpha_j is a positive constant in s. Formula (P7), with lower
limit b and the new normalization, gives

 z_n^b(0;s)=alpha_n z_n^0(0;s)
     +alpha_n kappa_n h_(n+2)(s)
                         integral_0^b(w/tau)F_n.       (P21)

The second term is a full constant column, whose period is zero
on (D0) by Section 5. All its descendants must be included for
that conclusion. The remaining leading column scales by alpha_n,
while its new period denominator scales by alpha_(n+4).
Thus Theta_n^b=e^(-4psi(b))Theta_n^0.
J7 has that same factor directly from its weight, hence so does B2.
Every coefficient in (8)--(9) has the same positive scaling.
The sign and radius in (10) are invariant, C_Q scales by that factor,
and J7 does as well. Both finite conditions are independent of the
marked origin. The zero conditions in (D0) are also preserved.

## 8. The finite coefficient tests and the actual original pair

Let P(t)=mathfrak d(2+t)[J7+B_(2+t)^(2)].
By Section 6 this is exactly the polynomial (9). Under either
nonconstant alternative of H2_mon it is strictly monotone on
t>=0: each nonconstant power is increasing, and at least one
coefficient has the common strict sign. Under its constant alternative
it has no zero. Since mathfrak d(n)>0 for n>=2, there is at most
one positive even zero of the normalized period.

For H2_dom, write Q(t)=sum q_jt^j. For 0<=t<=R_Q,
|Q(t)|<=C_Q and mathfrak d(2+t)>=mathfrak d(2)=105. Hence

 epsilon_Q P(t)>=105 epsilon_Q J7-C_Q>0.             (P22)

For nonconstant Q and t>=R_Q>=1,

 epsilon_Q Q(t)>=|q_M|t^M-S_Q t^(M-1)>0,             (P23)

because |q_M|R_Q=|q_M|+S_Q.
For nonzero constant Q its signed value is positive; for Q=0 it is
zero. In every case the signed J7 term is positive by (10).
Thus P has no zero for t>=0. This proves the dominance claim by
finite inequalities on explicitly specified coefficients.

Now suppose the two actual complete complex far fields agree.
Fact 5c672a0e2a039ba2 supplies a common one-sided jet on the exposed
curve for the original fields, and gives a finite even origin
for every nonzero real projection. Its leading section is
alpha h_n H_n for a nonzero real constant alpha. Divide this
projection by alpha solely for calculating its normalized necessary
row. Its actual coefficients obey the complete equations in
Sections 1--5, including some constant C and its actual periodic
degree n+4 amplitude. Equation (P15) forces Theta_n=0, hence
J7+B_n^(2)=0.

The real span of Re U1 and Im U1 has dimension two by the accepted
unit-plane-at-infinity entrance. If two independent real elements
have the same leading degree n, their leading coefficients are
alpha1 h_n and alpha2 h_n with real constants. Subtracting
(alpha2/alpha1) times the first from the second leaves a nonzero
actual real projection with a strictly larger finite first degree.
Thus two distinct positive even origins always occur.
They contradict either finite condition just proved. This establishes
(16) for the given original pair, without modifying its walls,
sources, wave, or measurement. The dominance test already excludes
one nonzero projection, but the same accepted two-origin consumer
also applies to it.

## 9. Compatibility of the new condition with fixed lower geometry

The lower expression B2 uses no seventh coefficient by Sections 3--4.
The old (D0) data use only wall orders through five. For a nonnegative
smooth periodic function chi not identically zero, set

 c_chi=integral_0^L (w^2/tau)chi .

Because tau has one constant sign on the connected circle, c_chi
is nonzero. Changing f17 by lambda chi changes only
J7 by lambda c_chi, with every q_j fixed. Thus at the level of
coefficient data (10) can be achieved for either required sign by
a sufficiently large finite lambda. It is not forced to fail by (D0).

Here is a relative geometric implementation, with no starting geometry
asserted to exist. Suppose a pair of complete smooth walls satisfying
the geometric hypotheses and (D0) is given. Use its existing embedded
tube, and choose smooth compactly supported cutoff functions b,b0,
both equal to one near zero. For a fixed finite lambda, let
epsilon>0 be sufficiently small and define in that tube

 (s,X,Y) maps to
 (s,X,Y+lambda chi(s)X^7 b(X/epsilon)
                          b0((Y-f1(s,X))/epsilon)).               (P24)

Its Y derivative is 1+O(|lambda|epsilon^6), uniformly on the compact
s circle. For small epsilon it is strictly positive; on each Y line
it is the identity outside a compact interval and is therefore
bijective. The full map keeps s and X fixed, has a smooth inverse
from its nonzero Y derivative, and equals the identity near the
tube boundary. Extending it by the identity defines a global smooth
diffeomorphism of physical space through the tube chart.

Apply this diffeomorphism only to the first obstacle; leave the second
wall fixed. On the first graph, b0(0)=1, so its new graph is exactly

 f1_lambda(s,t)=f1(s,t)+lambda chi(s)t^7 b(t/epsilon).       (P25)

All its transverse jets through six, with every s derivative, are
unchanged at t=0. The seventh coefficient changes by lambda chi.
In particular the intersection curve, both normals on it, their
adapted frame and x,y,tau are unchanged exactly, as are (D0) and
every coefficient q_j. The displacement is O(|lambda|epsilon^7)
and its first derivatives are O(|lambda|epsilon^6) plus bounded
s-derivative terms of order epsilon^7. Thus it is arbitrarily
C1-small for that prescribed finite seventh jet.

A global diffeomorphism preserves nonempty bounded material, its
path connectedness, connected complete embedded boundary, one-sided
smoothness, and connected own exterior for the first obstacle.
The second retains its original properties. Exposure to the unbounded
common fluid can be checked without assuming it is preserved by an
arbitrary pair perturbation. Cover the compact curve by finitely many
transverse chart neighborhoods. In each choose a fluid point on a
sufficiently short positive diagonal X=Y>0, and choose a path from
that point through the old unbounded common exterior to a fixed
exterior point. The finitely many compact path pieces avoid the
walls and the curve, so have positive distance from them.
Take the support of (P24) thinner than that distance.
Those paths and their endpoints are untouched.

For the changed local charts, f1_lambda=O(t^2), f2=O(t^2), and their
slopes remain uniformly small. The connected local common-fluid
quadrant therefore contains the short positive diagonal and connects
to its untouched anchor. One can also see the fluid inequalities
directly on X=Y=t>0: Y-f1_lambda(s,X)>0 and
X+f2(s,Y)>0 for small t, uniformly in s. Consequently the local
quadrant still joins the unbounded common exterior, and every curve
point remains on its boundary. The transverse orthogonality and
nowhere-zero twist along the curve persist exactly.

Choosing lambda to meet (10), followed by a sufficiently small
epsilon, proves the relative compatibility statement.
It does not produce a starting closed-loop (D0) geometry, claim that
a given original pair satisfies the inequality, construct an
equal-data field, or change the original pair in the exclusion
argument of Section 8. No genericity, density, or general uniqueness
conclusion follows from this relative freedom.

All steps use finite one-sided coefficients and accepted physical
entrance results. The full second period, its invariances, its
all-even finite formula, and the conditional new original-pair
exclusion are thereby established at the stated scope.

## intuition
The full finite real harmonic jet response gives a second periodic scalar whose free-constant dependence descends to the already-zero first obstruction. Exact frequency tracking and periodic transport residues leave a finite rational sequence; explicit finite polynomial tests exclude the two distinct actual unit-plane origins.

exec
/bin/bash -lc 'cat ../fact_graph/facts/ca96da6a801f83a9.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ca96da6a801f83a9
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [49bf9327e2f93d1d, edce6d1507222d53]
glossary_introduces: {}
external_refs: []
---

## statement
# Full second-period collapse and the remaining P-zero coefficient

Stage11 A05 corrected whole object. Execution backend: PHAROS.
Native status: AUTHOR_UNVERIFIED until an actual accepting fact_submit return.
This statement and WHOLE_PROOF.md are one proposed whole object. Its mathematical
inputs are accepted facts 49bf9327e2f93d1d and, for the separate source-current
test, edce6d1507222d53. The earlier B03 reflection draft is motivation only.

Fix k>0 and d in S^2 before choosing two original CB obstacles D_i: nonempty
bounded smooth one-sided embedded obstacles with path-connected material,
connected complete boundary Gamma_i and connected own exterior G_i.
Let p(x)=exp(ik d dot x) and U_i=p+s_i be their actual sound-soft
fields, locally H^1 up to their own walls, satisfying (Delta+k^2)U_i=0
throughout G_i and U_i=0 on the complete Gamma_i, with outgoing s_i.
Use the complete complex FF4 convention
s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)), omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains
a smooth embedded closed orthogonal intersection curve gamma(s), of length L>0,
oriented by T=nu_1 cross nu_2. The material-to-fluid normals determine
e1=nu_2,e2=nu_1 and

 T'=x e1+y e2, e1'=-x T+tau e2, e2'=-y T-tau e1.

All coefficients are real smooth and L-periodic; tau is nowhere zero.
In the original tube gamma(s)+X e1+Y e2 write the actual walls as

 (X,Y)=(t,f1(s,t)), (-f2(s,t),t),   f_i=O(t^2).

Write a=f1,2, b=f1,3, c=f1,4, d1=f1,5 and
e=f2,2, f=f2,3, g=f2,4, d2=f2,5, where f_i,r=[t^r]f_i.
Every higher original wall coefficient is retained.

Use the COMPLETE second-period prescription of fact 49bf9327e2f93d1d,
with exactly its real tube gauge, full finite operators, both full wall
substitutions, complete forced function Z_n, and constant-response law.
Its symbols are fixed here by that accepted definition, rather than by
a proposed new expression. In particular

 delta=b+f, u=delta/tau, v=(f-b)/2,
 psi(s)=integral_0^s u, w=exp(2psi),
 h_j=sqrt(|tau(0)|/|tau|)exp(-(j+1)psi) for every integer j,
 ell0=-tau'/(2tau), rho2=w^2/tau,
 F(n)=integral_0^L rho2 E_n(0)/n.

E_n is the COMPLETE raw residual divided by (n+6)h_n, after solving
every lower row through n+5, with the full degree n+2 forced state and
the zero representative at degree n+4. Its definition is not only a
top-wall or bulk term. F(n) denotes its accepted rational extension;
negative arguments are algebraic tests, never physical origins.

Assume the entire D0 layer of the cited fact:

 psi(L)=0, K_new=0, J5+Z=0.

Here and throughout, primes mean s derivatives. The following explicit
functions also fix the entire D0 hypothesis and the coefficient in (E):
 
 Kc=x^2+y^2, l=ell0, Vstar=k^2+Kc/4-tau^2+l'+l^2,
 xi1=x'-tau y, xi2=y'+tau x,
 eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
 Saux=x xi2+y xi1, Eaux=x xi1-y xi2, T2=x eta2+y eta1,
 Jcal z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
 Gminus=xy(l'+l^2-tau^2)+Saux l+tau Eaux+Kc xy/4
                                      +T2/4+5xi1xi2/12,
 R=(v/2-ae)Vstar+[-a Jcal x+e Jcal y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,
 B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
    +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
    -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
    +u^2[-2ae-ax+ey+v+xy/2]
    +u[-2(ae)'-a'x+e'y+v']+v tau^2,
 Vaux=[(ae)'+(a'x-e'y)/2-v'/2
             +u(2ae+ax-ey-v-xy/2)]/tau
                      +3(ay+ex)/2+(x^2-y^2)/2,
 J5=integral_0^L(w/tau)(d1-d2), Z=integral_0^L(w/tau)B,
 K_new=4 integral_0^L(w/tau)R.

These agree with fact 49bf9327e2f93d1d. Define the periodic primitives

 I0(s)=integral_0^s (w/tau)(d1-d2+B),
 IR(s)=integral_0^s (w/tau)R, I=I0/w, J=IR/w.

Put H=a^4-6a^2e^2+e^4. Every derivative and primitive in these definitions
acts on the actual correlated geometric functions.

Proposed conclusion:

1. The complete rational function has the exact form

       F(n)=C0+Cminus/((n+1)(n+5)),                       (A)

   where
   Cminus=(315/8)[F(2)-F(4)],
   C0=[15F(4)-7F(2)]/8.
   It obeys F(n)=F(-n-6). No lower-state correction survives the complete
   periodic Green pairing on D0. Both constants scale by exp(-4psi(b0))
   when the marked origin is moved to b0.

2. For coefficient extraction choose the complete earlier homogeneous
   constant
   C(n)=-n^2(n+3)/(n+2) Lambda(0)-n/(n+2) V_old(0),
   where Lambda=w(a^2-e^2)/2 and V_old=w Vaux.
   Let e_j=[n^j]_(n=infinity) E_n(C(n)). This notation means the
   Laurent coefficient at parameter infinity; for j>=0 it is the
   coefficient of the polynomial part, never a Taylor coefficient at zero.
   The full high coefficients, before integration, are

       e6=e5=0,
       rho2 e4=-(w^2 H)'/24,
       rho2 e3=[-w^2 I(a^2-e^2/2)+I0 w a^2/2
                       -5w^2 H/24+w^2 a e v]'.          (B)

   The proof includes a finite coefficient certificate. These are
   periodic derivatives under D0, not nonnegative densities inferred
   from vanishing unsigned integrals.

3. PROOF.md gives a four-row finite residue prescription, using the full
   operators and all original coefficients through order five, for a
   function Rminus(s)=Res_(n=-1) E_n(C(n);s), with the same gauge as in part 2. Its complete scalar is

       Cminus=-4 integral_0^L rho2 Rminus.              (C)

   The exact fifth-wall contribution is

       -integral rho2 [Vstar(d1+d2)+8J(d1-d2)].         (D)

   All remaining terms are explicitly prescribed by the residue rows;
   none is an unspecified error. Equivalently, let H0 be the coefficient
   independent of J,J',J'',J''' in that same full residue expression and

       Hc=-5a^2+2e^2-Vaux-Vstar/16+tau^2/2
                                  -ell0 u/2-u^2-u'/4.

   Then the full expression modulo periodic derivatives is

       Cminus=-4 integral rho2 [H0-(Hc+2I)R].           (E)

   This contains a signed primitive pairing and a signed actual
   fifth-wall sum; no universal sign or P-zero rigidity is claimed.

4. If F_1=F_2 for the original unit-plane pair, its two actual real phases
   have two distinct positive even origins by the accepted entrance.
   Formula (A) then forces C0=Cminus=0. Consequently

       D0 and P not identically zero  ==> F_1 != F_2,  (F)

   where P(n)=(n+1)(n+3)(n+5)F(n) is the accepted second polynomial.
   Indeed P(n)=(n+3)[C0(n+1)(n+5)+Cminus].
   This closes the nonzero-P branch at AUTHOR_UNVERIFIED scope.
   It does not eliminate P identically zero.

5. The complete source companion, under the hypothetical equal-data pair,
   has the following exact normalization. Put
   q_i=partial_(nu_i)U_i on Gamma_i, delta_i=d dot nu_i,
   d_Ti=d-delta_i nu_i, and let F=F_1=F_2. Define
   Fgap=k/(16pi^2) integral_S2[1-(d dot omega)^2]|F|^2>0.
   Then on each COMPLETE own wall,

    integral_Gamma_i delta_i Im(conjugate(q_i)
                                d_Ti dot grad_Gamma_i q_i)=-k^2 Fgap.

   After a constant unit complex rotation of the same actual fields,
   write their first real and imaginary leading coefficients as alpha h_n
   and beta h_m, respectively, with n<m positive even, alpha>0, beta real
   nonzero. Put N=n+m, Delta=m-n, sigma_j=(-1)^(j/2), and
   D_T=d dot T, D_1=d dot e1, D_2=d dot e2. For each original signed
   collar |t|<epsilon define C_i(epsilon) as its contribution to the
   preceding wall integral. Define R_i(epsilon) as the contribution
   of its ENTIRE complementary own wall. As epsilon decreases to zero,

    C_1(epsilon)=2 alpha beta nm Delta epsilon^(N-1)/(N-1)
                       integral_0^L h_n h_m L_1 ds+O(epsilon^N),
    C_2(epsilon)=2 alpha beta nm Delta sigma_n sigma_m epsilon^(N-1)/(N-1)
                       integral_0^L h_n h_m L_2 ds+O(epsilon^N),

   where
    L_1=-(N+3)e D_1D_2+2a(D_2^2-D_1^2)-tau D_TD_1-u D_TD_2,
    L_2= (N+3)a D_1D_2+2e(D_2^2-D_1^2)+tau D_TD_2-u D_TD_1.

   Exactly R_i(epsilon)=-k^2 Fgap-C_i(epsilon), and
   R_1(epsilon)-R_2(epsilon)=C_2(epsilon)-C_1(epsilon).
   Thus each entire complementary-wall current tends to -k^2 Fgap<0.
   This supplies no contradiction on P identically zero.

No claim is made that the signed terms in (D)--(E) can be independently
assigned in an actual pair. No wall is modified, no physical counterpair
is constructed, no hidden-fluid field is identified across obstacles,
and no resonant component or source term is removed. All other X
geometries, general N, and general CB/SC remain OPEN.

## proof
# A05 complete corrected review proof

Execution backend: PHAROS. Native status: AUTHOR_UNVERIFIED pending acceptance.
This entire proof is one object with STATEMENT.md. It includes every carrying
appendix and the complete source companion. The earlier A04 source bytes are
preserved unchanged; CHANGELOG.md and exact unified diffs record the revision.
All source hashes below identify the standalone A05 file bytes.


<!-- BEGIN COMPLETE SOURCE: PROOF.md; SHA256 b432433bb08a02cb500b074778c924375aa9002cb4c1d4589e25812c549128ed -->

# Corrected proof: complete periodic reflection, cancellations, and source test

PHAROS. AUTHOR_UNVERIFIED pending native acceptance. This is one whole
argument. Its exact payload requires the separate main release before submission.
The carrying input is fact 49bf9327e2f93d1d at its entire D0 scope.
The source test additionally cites fact edce6d1507222d53 at its general
one-obstacle source/current scope, without importing its special circle
geometry. No external theorem is used.

## 1. Exact geometric notation and the full finite column

Use the original geometry in STATEMENT.md. Set

 Kc=x^2+y^2, V0=k^2+Kc/4, l=-tau'/(2tau), u=delta/tau,
 xi1=x'-tau y, xi2=y'+tau x,
 eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
 S=x xi2+y xi1, Eaux=x xi1-y xi2, T2=x eta2+y eta1,
 Vstar=V0-tau^2+l'+l^2.

The accepted first-forcing functions, written in this notation, are

 Jcal z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
 Gminus=xy(l'+l^2-tau^2)+Sl+tau Eaux+Kc xy/4
                                      +T2/4+5xi1xi2/12,
 R=(v/2-ae)Vstar+[-a Jcal x+e Jcal y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,

 B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
    +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
    -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
    +u^2[-2ae-ax+ey+v+xy/2]
    +u[-2(ae)'-a'x+e'y+v']+v tau^2,

 Vaux=[(ae)'+(a'x-e'y)/2-v'/2
             +u(2ae+ax-ey-v-xy/2)]/tau
                      +3(ay+ex)/2+(x^2-y^2)/2.

Put Q0scalar=d1-d2+B, I0'=w Q0scalar/tau, IR'=w R/tau,
with I0(0)=IR(0)=0. D0 says both primitives are periodic.
I=I0/w and J=IR/w obey I'=Q0scalar/tau-2uI and
J'=R/tau-2uJ. None is a free independently prescribed function.

For the exact real gauge W=h^(1/2)U, where
h=1-xX-yY, rho=xX+yY, D=partial_s-tau Jrot,
Jrot=-Y partial_X+X partial_Y, beta=D rho, the accepted operator is

 L=Delta_perp+D(h^(-2)D)+k^2+Kc/(4h^2)
                           +(D beta)/(2h^3)+5beta^2/(4h^4).       (1)

The entire raising-degree-a part is

 Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
     +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)D beta/4
     +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).               (2)

Zero-prefactor terms are omitted before any negative power.
Every derivative acts on its complete argument.

For reference, the finite coefficient construction uses real pairs
(c,s) at signed frequency n+q. Write T_n for

 T_n(c,s)=(c'+[l-(n+1)u]c-tau(n+q)s,
          s'+[l-(n+1)u]s+tau(n+q)c).

Multiplication by a linear form u0 X+v0 Y sends this pair to

 q+1: ((u0 c-v0 s)/2,(v0 c+u0 s)/2),
 q-1: ((u0 c+v0 s)/2,(-v0 c+u0 s)/2).

Denote that multiplication by M(u0,v0). In (2) replace rho,beta,D beta,D
by M(x,y),M(xi1,xi2),M(eta1,eta2),T_n, in the printed order, to obtain
Qhat_a(n). This definition includes the full k^2 potential, curvature
and mixed derivative terms.

Let V_0 have only offset zero, pair (0,1). At degree n+j, the source is
G_j=-sum_(a=0)^(j-2)Qhat_a(n)V_(j-2-a). Divide its pairs at
q=2-j,4-j,...,j-2 by (j-q)(2n+j+q). The resulting pairs p_(j,q)
are the harmonic-free particular. The complete lower-wall sums are

 U_1,k=sum_(j<k,q,1<=h<=k-j) A_(1,k-j,h) D_(j,q,h)(n)
                             [cos(hpi/2)c_(j,q)+sin(hpi/2)s_(j,q)],
 U_2,k=sum_(j<k,q,1<=h<=k-j) A_(2,k-j,h) D_(j,q,h)(n)
                 [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)],

 A_(i,m,h)=sum_(a1+...+ah=m, a_l>=1) product_l f_(i,a_l+1),
 D_(j,q,h)(n)=sum_(v=0)^h(-1)^(h-v)
           binom(n+(j+q)/2,v) binom((j-q)/2,h-v).                 (3)

Binomial coefficients mean falling-factorial polynomials. Set
c_(j,j)=-U_1,j-sum_(q<j)p^c_(j,q). For odd j set

 s_(j,j)=-sin(jpi/2)[U_2,j+sum_(q<j)sin(qpi/2)p^s_(j,q)].

The even sine coefficients are the COMPLETE forced Z_n(C) at j=2
and the zero representative at j=4. Thus the last odd section j=5
is rebuilt with every forced term. The final scalar is

 E_n=U_1,6+U_2,6+G^c_(6,-4)/[10(n+1)]
                    +G^c_(6,0)/[6(n+3)]+G^c_(6,4)/[2(n+5)].     (4)

Equations (1)--(4) are the complete accepted prescription, not an
angular truncation of some larger row.

## 2. Formal signed columns and the full Green identity

First choose any positive even n and put m=-n-6. Construct both finite
columns through relative degree five using (1)--(4), initially with
C=0. At m none of m+1,...,m+5 vanishes. A mode of degree m+j and
frequency m+q means R^(m+j)cos((m+q)theta) or its sine on R>0.
It is a finite Laurent expression in the transverse coordinates.
Negative degrees are mathematical test functions only.

The Laplacian multiplier is still (j-q)(2m+j+q). Taylor substitution
of a negative integer complex power uses the same finite
falling-factorial coefficients in (3). All normalized lower PDE and
wall identities are rational coefficient identities in n, and hold
at every positive even n by fact 49bf. Clearing their denominators
extends these identities to m. Hence both columns solve EVERY lower
equation needed here, including the forced relative degree-four
compatibility. The entire Z_m is periodic because I0,IR,w are periodic.
The signed column has not been replaced by a homogeneous one.

Call the two columns A and B. Their leading terms are
h_n R^n sin(n theta) and h_m R^m sin(m theta). Put r_n=n+6=-m,
r_m=m+6=-n and sigma_j=(-1)^(j/2). Then
sigma_m=-sigma_n, sigma_(r_n)=sigma_m, sigma_(r_m)=sigma_n.
Let G_n,G_m denote the full NEXT bulk sources and S_n,i,S_m,i
the first unused wall coefficients. More precisely,

 L A=-G_n+terms of degree >=n+5,
 L B=-G_m+terms of degree >=m+5,

where G_n has degree n+4, and the wall residuals start at n+6 and
m+6 respectively. Their raw compatibilities are

 R_n=Pi_(r_n)G_n+r_n(S_n,1-sigma_m S_n,2)=r_n h_n E_n,
 R_m=Pi_(r_m)G_m+r_m(S_m,1-sigma_n S_m,2)=r_m h_m E_m,             (5)

where Pi_j means integration against sin(jtheta) on [0,pi/2].
The projection formula follows by angular integration by parts even
for the signed Laurent functions. The actual wall graph parameter
and polar radius differ by a factor 1+O(R^2); the first unused
wall coefficient is therefore unchanged.

In the coordinates (s,X,Y), set v=(1,tau Y,-tau X), so D=v dot grad
and div v=0. The REAL multiplication potential in (1) cancels in

 B L A-A L B=div J,
 J=B grad_perp A-A grad_perp B
                       +v h^(-2)(B D A-A D B).                  (6)

The transverse gradient has zero s component. Formula (6) is an exact
product-rule identity for the full tubular operator.

Integrate over the ACTUAL moving angular sector between the two walls
and the WHOLE periodic s circle, then take the coefficient of R^(-1)
in the radial integrand. This can be justified by applying the product
rule on a small annular sector and comparing its finite Laurent
expansion. There is no logarithmic term in any coefficient involved.
A radial total derivative has zero R residue. The complete s derivative
integrates to zero by periodicity, including the two forced primitives.
Differentiating the moving angular endpoints supplies exactly the
lateral conormal terms of the actual walls.

On the first wall the outward-fluid leading normal derivatives of A,B
are -n h_n R^(n-1),-m h_m R^(m-1). On the second they are
n sigma_n h_n R^(n-1),m sigma_m h_m R^(m-1).
The residue of the lateral flux is consequently

 m h_m(S_n,1-sigma_m S_n,2)
                 -n h_n(S_m,1-sigma_n S_m,2).                   (7)

No other lateral term contributes to this coefficient. Every wall value
of lower degree is zero. Corrections to the transverse normal or measure
raise degree. In the D conormal term, v dot normal is O(R), whereas a
leading transverse derivative lowers degree by one; that contribution
is at least two degrees higher. Corrections to wall tangential motion
also raise degree because f_i=O(R^2).

The first volume residuals paired with the opposite leading terms are
the only terms of degree -1 after multiplication by the polar measure R.
Since sin(mtheta)=-sin(r_n theta) and
sin(ntheta)=-sin(r_m theta), their angular coefficient is

 h_m Pi_(r_n)G_n-h_n Pi_(r_m)G_m.                              (8)

Moving the endpoints by O(R) changes only higher powers here.
Equating (7) and (8) and using r_n=-m,r_m=-n gives

 integral_0^L [h_m R_n-h_n R_m]ds=0.                           (9)

The exact normalization is

 h_n h_m=|tau(0)|/|tau| exp(4psi)=tau(0)rho2.

Inserting (5) into (9) gives
nm tau(0)[F(m)-F(n)]=0. The factor is nonzero. Thus F(n)=F(-n-6)
at all positive even n. Both sides are the accepted rational expressions;
clearing denominators gives a polynomial with infinitely many roots,
which is the zero polynomial. This proves the proposed rational reflection.

All lower-state terms, both wall orientations, and the full bulk operator
have appeared explicitly. There is no discarded correction on D0.
An arbitrary smooth periodic last representative adds the normalized
integral of a full transport derivative, which is zero by fact 49bf's
constant/representative law. An earlier integration constant contributes
the complete shifted first column and its accepted zero first period.
These facts permit arbitrary legal representatives in the pairing.

## 3. Highest COMPLETE coefficients and their exact derivative primitives

The accepted response to C is zero after the full period. We may therefore
choose the following rational, n-dependent constant for calculation:

 C=-n^2(n+3)/(n+2)Lambda(0)-n/(n+2)V_old(0),

where Lambda=w(a^2-e^2)/2 and V_old=w Vaux. This is an allowed homogeneous
constant for each physical n and an algebraic choice in the rational
extension. Write A2=(a^2-e^2)/2. The entire forced coefficient becomes

 Z_n=-n(n+3)/(n+2)I-n^2(n+3)/(n+2)A2
                       -2n/((n+1)(n+2))J-n/(n+2)Vaux.          (10)

In particular, through the powers required for the high coefficient,

 Z_n=-A2 n^2-(A2+I)n+(2A2-I-Vaux)
                        +(-4A2+2I-2J+2Vaux)n^(-1)+O(n^(-2)).
                                                                    (11)

This expansion keeps the primitive J even though it cancels from the
final high coefficients.

Every expression [n^j] in this proof and its coefficient certificate
denotes [n^j]_(n=infinity), the Laurent coefficient of the indicated
rational function at parameter infinity. For nonnegative j this is the
coefficient of its polynomial part, not a Taylor coefficient at n=0.
The separate Res_(n=-1) operation in Section 5 means the coefficient of
(n+1)^(-1) in the local Laurent expansion at that finite parameter pole.

Here is a finite algebraic way to check the expansion without inferring
anything from sampled n. For the relative section j retain powers
n^p with p>=j-3. Use

 [(j-q)(2n+j+q)]^(-1)
 =sum_(r>=0) (-1)^r(j+q)^r /
                       [(j-q)2^(r+1)n^(r+1)]                 (12)

through exactly the needed power, the finite polynomial (3), and the
differentiation rule tau'=-2l tau. Only (11) is needed from Z_n.
Every discarded term in a wall shift of degree 6 has degree at most 2
in n. A particular inverse increases n degree by at most one from its
input, while its relative degree increases by at least two. Thus a term
discarded in any earlier row also cannot reach [n^3]E_n through a later
bulk or wall step. This proves that the truncation is EXACT for e6,e5,e4,e3.

COEFFICIENT_CERTIFICATE.txt prints the separate complete wall and bulk
coefficients produced by these finite rules. In that certificate
a1,a2,... denote s derivatives (not the obstacle indices);
k2=k^2, l=ell0, I=I0/w, V=Vaux. It is a finite algebraic certificate,
not numerical evidence or an appeal to a computation being rerun.
For its two top rows the table is particularly short:

 power 6: wall=0, bulk=0;
 power 5: wall=-ae(a^2-e^2)(u^2-tau^2)/12,
          bulk= ae(a^2-e^2)(u^2-tau^2)/12.

At power four the terms containing I, all curvature terms, v, l,
u' and mixed derivatives cancel between the two printed columns.
Their sum is exactly

 e4=-tau[u(a^4-6a^2e^2+e^4)
                  +a^3a'-3aa'e^2-3a^2ee'+e^3e']/6
    =-tau(H'+4uH)/24.                                      (13)

For clarity the remaining power-three sum has the following fully
expanded numerator; a prime notation replaces the derivative suffixes
of the certificate:

 -12e3=
 36I a^2 tau u+12I aa'tau-24I e^2 tau u-12I ee'tau
       +12I'a^2tau-6I'e^2tau
 +12a^5e+13a^4tau u-18a^4v+4a^3a'tau+12a^3e^3
       +6a^3e tau^2+12a^3e u^2+12a^3e'u-12a^3g
 +18a^3tau u y+6a^3u^2x+12a^2a'eu+6a^2a'e'
       +6a^2a'tau y+6a^2a'u x-12a^2ce-6a^2d1+6a^2d2
 -63a^2e^2tau u-18a^2e^2v-24a^2ee'tau
       +18a^2e tau u x-6a^2e u^2y+6a^2e'tau x-6a^2e'u y
 -6a^2tau^2v+3a^2tau^2xy+6a^2tau u x^2-6a^2tau u y^2
       -6a^2u^2v-3a^2u^2xy-6a^2u v'
 -30aa'e^2tau-48ae tau u v-12ae tau v'
       -12ae'tau v-12a'e tau v+10e^4tau u+10e^3e'tau.        (14)

Substituting the displayed COMPLETE B in Section 1 reorganizes (14) as

 e3=-tau[(I(a^2-e^2/2))'+4uI(a^2-e^2/2)]
       +tau I(aa'+u a^2)+(a^2/2)Q0scalar
       +5e4+tau[(aev)'+4u aev].                            (15)

This is an equality before integrating. For example its d1,d2 terms
are a^2(d1-d2)/2; its c,g terms are a^2(ag+ec); the u^2 and u-derivative
groups are respectively the complete u^2 and u groups in a^2B/2.
The residual pure a,e groups are precisely 5e4 and the derivative of aev.
Equation (14), together with the full definition of B, checks every group.

Since w'=2uw and I0'=w Q0scalar/tau,

 w^2 I(aa'+u a^2)+w^2 a^2 Q0scalar/(2tau)
                         =(I0 w a^2/2)'.

Multiplying (13),(15) by rho2 yields exactly the derivative formulas
in STATEMENT.md. The second primitive can also be shortened to

             rho2 e3=[w^2(aev-A2 I-5H/24)]'.                (16)

Every function in (16) is periodic on D0. Therefore these terms have
ZERO complete periodic integral, with no sign assertion.

## 4. Exact rational form and its actual two-origin consumer

Fact 49bf gives a denominator dividing (n+1)(n+3)(n+5) and numerator
degree at most eight. Set z=n+3. Reflection says that F is even in z.
The denominator is z(z^2-4), an odd polynomial in z; its numerator is
therefore odd. It has the form z times a polynomial in z^2 of degree
at most three. Division gives

 F=A4 z^4+A2hat z^2+A0hat+Aminus/(z^2-4).                  (17)

The power-five cancellation of E_n proves that the n^4 coefficient
of F is zero, so A4=0. The complete power-three integral of E_n is
zero by (16), so the n^2 coefficient of F is zero, and A2hat=0.
The power-four derivative in (13) is consistent with, and independently
checks, the absence of an odd cubic term. Thus (17) is exactly (A).
Evaluating it at n=2,4 gives the constants in STATEMENT.md.

For n>=2, (n+1)(n+5) is strictly increasing and positive.
If Cminus is nonzero, (A) is strictly monotone there. If Cminus is
zero and C0 is nonzero it never vanishes. Hence every nonzero F has
at most one positive even zero.

More precisely, for any distinct n,m>=2,

 (F(n)-F(m))/(n-m)
   =-Cminus(n+m+6)/[(n+1)(n+5)(m+1)(m+5)].

This is an exact signed divided difference of the complete period.

The actual entrance of fact 49bf supplies two independent real phases,
each of finite positive even order. Their leading coefficients at a
fixed order are real constant multiples of the same h_n; eliminating
one leading coefficient yields two distinct origins. Both must be
zeros of the COMPLETE second period. They therefore force C0=Cminus=0.
This proves (F) within this author argument; it is not only a numerical
polynomial-degree observation.

All marked-origin scalings follow from the accepted exact constant-column
response and the common factor exp(-4psi(b0)) in F. In particular the
new two scalar zero conditions are independent of that choice.

## 5. The COMPLETE remaining pole coefficient

This section evaluates the coefficient that could still carry a P-zero
rigidity. It does not append a higher period.

Define Qhat_a^- by setting n=-1 in the complete coefficient operators
of Section 1. Thus T^- at offset q has l as its logarithmic derivative
and signed frequency q-1. This is parameter-residue algebra only;
n=-1 is NOT interpreted as a physical or signed even origin.
Keep the offset tags distinct throughout this parameter residue. At the
odd parameter -1 the normalized even-origin wall formulas are not actual
ray traces, so coincident positive/negative trigonometric functions must
not be used to impose an extra physical wall equation. Only the rational
coefficient prescription is continued at this pole.

Let Vlead have only offset zero, pair (0,1), and let A_0=A_1=0.
For j=2,3,4,5 define

 G_j^res=-sum_(a=0)^(j-2)Qhat_a^- A_(j-2-a),
 Edge_j=-Qhat_(j-2)^- Vlead.

For q=2-j,4-j,...,j-2 prescribe particular residue pairs

 p_(j,2-j)^res=(Edge_j)_(2-j)/[2(j-(2-j))],
 p_(j,q)^res=(G_j^res)_q/[(j-q)(j+q-2)]  for q>2-j.       (18)

At the first offset G_j^res is zero: every incoming residue begins at
relative degree two and has offset at least 4-j after the raising
operator. The only regular source that can reach 2-j is the origin
Vlead. Therefore (18) is the residue of its simple n+1 divisor.
There is no divided zero or omitted pole.

Define U_i,k^res by the complete finite wall sums (3), with the A_j
in place of V_j and D_(j,q,h)(-1) in place of D_(j,q,h)(n).
Append the cosine and odd sine harmonics by the SAME wall formulas
of Section 1. The even sine residues are

                 (A_2)^s_2=2J,   (A_4)^s_4=0.           (19)

For example the first particular is (A_2)^s_0=-Vstar/4 and
(A_2)^c_0=0. The latter zero uses 2tau l+tau'=0.
Equations (18)--(19) include all derivatives of J and all forced
odd responses; no pole state is made homogeneous.

Set

 G_6^res=-sum_(a=0)^4Qhat_a^- A_(4-a), Edge_6=-Qhat_4^- Vlead,

 Rminus=U_1,6^res+U_2,6^res
       +(Edge_6)^c_(-4)/10+(G_6^res)^c_0/12+(G_6^res)^c_4/8.   (20)

This is the entire Res_(n=-1)E_n. The rational denominator audit in
fact 49bf ensures all poles are simple. Formula (18) also proves this
directly at the pole in question. All quantities in (20) are finite
arithmetic operations and s derivatives on the original coefficients.

The residue of F at -1 is -integral rho2 Rminus, since 1/n=-1 there.
The residue of 1/((n+1)(n+5)) is 1/4. This proves (C).

Only residue sections starting at relative degree two can enter the
wall sums. Consequently sixth and seventh wall coefficients do not
enter (20). The fifth coefficients can enter only by the first wall
shift of A_2. Its two sine tags give

 Rminus|_fifth=Vstar(d1+d2)/4+2J(d1-d2).                 (21)

Indeed D_(2,0,1)(-1)=-1 and its sine residue is -Vstar/4;
D_(2,2,1)(-1)=1 and its sine residue is 2J. The latter tag has the
opposite second-wall sine sign. No earlier residue contains a fifth
coefficient. This proves the full contribution (D) without setting
any physical wall coefficient independently.

For a compact integration-by-parts version, expand the FINITE (20) as

 Rminus=H0+A0J+A1J'+A2J''+A3J''',

where H0,A0,...,A3 are obtained by ordinary coefficient extraction.
This extraction is from the formula, not a change to the original J.
The full expanded expression is printed in FULL_POLE_EXPANSION.txt.
For checking the highest derivative terms,

 A3=tau/16,
 A2=-ae/2-ax/4+ey/4-ltau/8+tau u/8+v/4+xy/8,

 A1=6a^2tau-3e^2tau+(ae)'-l ae
    -alx/2-ax'/4+a'x/2+9a tau y/4
    +ely/2+ey'/4-e'y/2+9e tau x/4
    +tau(k^2+l^2-l'-9tau^2)/16-ltau u/4+tau u'/4
    +(lv-v')/2+lxy/4+(xy)'/8+tau(49x^2-47y^2)/64.

Let Dstar z=-z'-(4u+2l)z; this is the exact adjoint of s
differentiation under rho2 ds. Substitution of (18)--(20) gives

 A0+Dstar A1+Dstar^2 A2+Dstar^3 A3
       =2Q0scalar+R/2+tau(Hc'+2uHc),                     (22)

 Hc=-5a^2+2e^2-Vaux-Vstar/16+tau^2/2-lu/2-u^2-u'/4.

The full polynomial in the appendix and the definitions of B,R,Vaux
make (22) a finite displayed differential identity. Its terms
in a'',e'',v'' cancel against -tau(Vaux'+2uVaux); its remaining
curve-only difference is

 -tau/32 [4k^2u+4l^2u+4ll'+72l tau^2+32lu^2+16lu'
   +20l'u+2l''-36tau^2u+64u^3+80uu'
                          +uKc+8u''+xx'+yy'],

which equals tau(D+2u)[-Vstar/16+tau^2/2-lu/2-u^2-u'/4].
This displays the final cancellation explicitly.

Now integrate (22) against rho2 J. Periodicity and the actual primitive
identities give

 integral rho2 J R=integral IR IR'=0,
 integral rho2 J Q0scalar=integral IR I0'
                                      =-integral rho2 I R,
 integral rho2 J tau(Hc'+2uHc)=-integral rho2 Hc R.

Combining these with (20) proves the complete formula (E).

## 6. What P identically zero actually requires, and the sign test

The exact remaining conditions are C0=Cminus=0. Write S5=d1+d2.
The second one has the explicit form

 0=-integral rho2 Vstar S5
       -4 integral rho2 [H00-Hc R]+8 integral I0 IR',       (23)

where H00=H0-Vstar S5/4 is defined by the full residue prescription
(18)--(20). There is no unspecified residual in this definition.

Equation (23) is NOT a signed-square identity. Its first term contains
the actual fifth-wall sum multiplied by

 Vstar=k^2+(x^2+y^2)/4-tau^2+l'+l^2.

The last term is the signed primitive pairing of the two earlier full
forcing states. Neither its sign nor that of the first term is prescribed
by D0. The middle term retains every curved, mixed, gauge and lower-wall
contribution through (18)--(20). A claim that any of these actual
functions can be chosen independently would be unjustified, and is not
used here. Likewise no pointwise vanishing follows from (23).

The specific attempted rigidity was: use a highest complete coefficient
of P=0 as a nonzero signed integral. The coefficients above the two
remaining scalars are periodic derivatives identically, even before
assuming P=0. They cannot give that rigidity. The remaining full scalar
exhibits the signed terms (23); no argument here makes it positive or
converts its vanishing into a geometric classification.

This is a concrete failure of that proposed SIGN DERIVATION, not a
counterexample to rigidity of an actual equal-data geometry. The
restricted logical test is inconclusive about the truth of a deeper
rigidity theorem. No physical counterpair or independently assigned
correlated wall data have been constructed.

## 7. Distinct original-source test and precise unpaid arrow

The full new local source calculation is SOURCE_CURRENT_TEST.md.
It combines the accepted strict whole-wall identity of
edce6d1507222d53 with the actual two-phase orders n<m, computes the
complete leading normal-source phase current on each original signed
collar, and keeps the whole remaining-wall integral. Its leading
geometric weights include tau, u, both quadratic wall curvatures and
the three components of the FIXED incident direction in the actual
frame. They have no proved sign.

For both original walls the exact remaining current tends, as the
collar shrinks, to -k^2 Fgap<0. Thus the collar calculation does not
contradict the original source. In particular the local cancellations
in Sections 2--6 do not justify deleting or assigning a nonnegative
sign to the rest of either original wall.

The useful advance is the entire nonzero-P exclusion (F), at author
scope. The P-zero assignment's final rigidity/source arrow is still
unpaid: derive a constraint on the ACTUAL correlated terms in (23),
or on the COMPLETE remaining-wall phase currents, that rules out the
two original physical phases. A symmetry identity, a polynomial degree
claim, or another unsigned necessary integral alone does not do this.

<!-- END COMPLETE SOURCE: PROOF.md -->

<!-- BEGIN COMPLETE SOURCE: COEFFICIENT_CERTIFICATE.txt; SHA256 b2c81230bca75bb7f8e4880df9c7abb8528a6d2b1bdaa2096e28ec1fde08043b -->

# Exact finite expansion certificate, AUTHOR_UNVERIFIED

# W_p=[n^p]_(n=infinity)(U1,6+U2,6), B_p=[n^p]_(n=infinity)(complete projected bulk)
# All coefficients are Laurent coefficients at parameter infinity, never Taylor coefficients at zero.

W6 = 0

B6 = 0

W5 = -a*e*(a - e)*(a + e)*(-tau + u)*(tau + u)/12

B5 = a*e*(a - e)*(a + e)*(-tau + u)*(tau + u)/12

W4 = (6*I*a*e*tau**2 - 6*I*a*e*u**2 - 2*a**4*tau*u - 2*a**3*a1*tau + 2*a**3*e*l*u + 9*a**3*e*tau**2 - 3*a**3*e*u**2 + a**3*e*u1 + 2*a**3*e1*u - a**3*tau**2*x + 2*a**3*tau*u*y + a**3*u**2*x + 6*a**2*a1*e*u + 12*a**2*e**2*tau*u + 6*a**2*e*e1*tau + 3*a**2*e*tau**2*y + 6*a**2*e*tau*u*x - 3*a**2*e*u**2*y + 3*a**2*tau**2*v - 3*a**2*u**2*v + 6*a*a1*e**2*tau - 2*a*e**3*l*u - 9*a*e**3*tau**2 + 3*a*e**3*u**2 - a*e**3*u1 - 6*a*e**2*e1*u + 3*a*e**2*tau**2*x - 6*a*e**2*tau*u*y - 3*a*e**2*u**2*x - 2*a1*e**3*u - 2*e**4*tau*u - 2*e**3*e1*tau - e**3*tau**2*y - 2*e**3*tau*u*x + e**3*u**2*y - 3*e**2*tau**2*v + 3*e**2*u**2*v)/12

B4 = -(6*I*a*e*tau**2 - 6*I*a*e*u**2 + 2*a**3*e*l*u + 9*a**3*e*tau**2 - 3*a**3*e*u**2 + a**3*e*u1 + 2*a**3*e1*u - a**3*tau**2*x + 2*a**3*tau*u*y + a**3*u**2*x + 6*a**2*a1*e*u + 3*a**2*e*tau**2*y + 6*a**2*e*tau*u*x - 3*a**2*e*u**2*y + 3*a**2*tau**2*v - 3*a**2*u**2*v - 2*a*e**3*l*u - 9*a*e**3*tau**2 + 3*a*e**3*u**2 - a*e**3*u1 - 6*a*e**2*e1*u + 3*a*e**2*tau**2*x - 6*a*e**2*tau*u*y - 3*a*e**2*u**2*x - 2*a1*e**3*u - e**3*tau**2*y - 2*e**3*tau*u*x + e**3*u**2*y - 3*e**2*tau**2*v + 3*e**2*u**2*v)/12

W3 = (-288*I*a**2*tau*u - 96*I*a*a1*tau + 96*I*a*e*l*u + 432*I*a*e*tau**2 - 144*I*a*e*u**2 + 48*I*a*e*u1 + 96*I*a*e1*u - 48*I*a*tau**2*x + 96*I*a*tau*u*y + 48*I*a*u**2*x + 96*I*a1*e*u + 192*I*e**2*tau*u + 96*I*e*e1*tau + 48*I*e*tau**2*y + 96*I*e*tau*u*x - 48*I*e*u**2*y + 48*I*tau**2*v - 48*I*u**2*v - 96*I1*a**2*tau + 96*I1*a*e*u + 48*I1*e**2*tau + 48*V*a*e*tau**2 - 48*V*a*e*u**2 - 96*a**5*e - 104*a**4*tau*u + 144*a**4*v - 32*a**3*a1*tau - 96*a**3*e**3 - 8*a**3*e*k2 - 8*a**3*e*l**2 + 32*a**3*e*l*u - 8*a**3*e*l1 + 192*a**3*e*tau**2 - 168*a**3*e*u**2 + 16*a**3*e*u1 - 2*a**3*e*x**2 - 2*a**3*e*y**2 - 16*a**3*e1*l - 64*a**3*e1*u - 8*a**3*e2 + 96*a**3*g - 16*a**3*l*u*x - 40*a**3*tau**2*x - 104*a**3*tau*u*y - 8*a**3*tau*y1 - 48*a**3*u**2*x - 8*a**3*u*x1 - 8*a**3*u1*x - 48*a**2*a1*e*l - 96*a**2*a1*e1 - 96*a**2*a1*tau*y - 96*a**2*a1*u*x - 24*a**2*a2*e + 96*a**2*c*e + 48*a**2*d1 - 48*a**2*d2 + 504*a**2*e**2*tau*u + 144*a**2*e**2*v + 192*a**2*e*e1*tau + 48*a**2*e*l*u*y + 120*a**2*e*tau**2*y - 24*a**2*e*tau*u*x - 24*a**2*e*tau*x1 + 48*a**2*e*u**2*y + 24*a**2*e*u*y1 + 24*a**2*e*u1*y - 96*a**2*e1*tau*x + 96*a**2*e1*u*y + 48*a**2*l*u*v + 24*a**2*tau**3*u + 192*a**2*tau**2*v - 48*a**2*tau**2*x*y - 24*a**2*tau*u**3 - 96*a**2*tau*u*x**2 + 96*a**2*tau*u*y**2 + 48*a**2*u**2*v + 48*a**2*u**2*x*y + 96*a**2*u*v1 + 24*a**2*u1*v - 48*a*a1**2*e + 240*a*a1*e**2*tau - 96*a*a1*e*tau*x + 96*a*a1*e*u*y + 24*a*a1*tau**3 - 24*a*a1*tau*u**2 + 96*a*a1*u*v + 8*a*e**3*k2 + 8*a*e**3*l**2 - 32*a*e**3*l*u + 8*a*e**3*l1 - 240*a*e**3*tau**2 + 72*a*e**3*u**2 - 16*a*e**3*u1 + 2*a*e**3*x**2 + 2*a*e**3*y**2 + 48*a*e**2*e1*l - 96*a*e**2*e1*u + 24*a*e**2*e2 + 48*a*e**2*l*u*x + 120*a*e**2*tau**2*x - 120*a*e**2*tau*u*y + 24*a*e**2*tau*y1 + 24*a*e**2*u*x1 + 24*a*e**2*u1*x + 48*a*e*e1**2 + 96*a*e*e1*tau*y + 96*a*e*e1*u*x - 48*a*e*tau**2*x**2 + 48*a*e*tau**2*y**2 + 384*a*e*tau*u*v + 96*a*e*tau*u*x*y + 96*a*e*tau*v1 + 48*a*e*u**2*x**2 - 48*a*e*u**2*y**2 - 24*a*e1*tau**2*u + 96*a*e1*tau*v + 24*a*e1*u**3 + 48*a*g*tau**2 - 48*a*g*u**2 + 12*a*tau**4*x - 12*a*tau**3*u*y - 48*a*tau**2*u**2*x + 48*a*tau**2*v*y + 12*a*tau*u**3*y + 96*a*tau*u*v*x + 12*a*u**4*x - 48*a*u**2*v*y + 16*a1*e**3*l - 32*a1*e**3*u + 48*a1*e**2*e1 + 48*a1*e**2*tau*y + 48*a1*e**2*u*x + 24*a1*e*tau**2*u + 96*a1*e*tau*v - 24*a1*e*u**3 + 8*a2*e**3 - 48*c*e*tau**2 + 48*c*e*u**2 - 80*e**4*tau*u - 80*e**3*e1*tau - 16*e**3*l*u*y - 40*e**3*tau**2*y - 40*e**3*tau*u*x + 8*e**3*tau*x1 - 8*e**3*u*y1 - 8*e**3*u1*y + 48*e**2*e1*tau*x - 48*e**2*e1*u*y - 48*e**2*l*u*v + 24*e**2*tau**3*u - 144*e**2*tau**2*v + 24*e**2*tau**2*x*y - 24*e**2*tau*u**3 + 48*e**2*tau*u*x**2 - 48*e**2*tau*u*y**2 - 24*e**2*u**2*x*y - 48*e**2*u*v1 - 24*e**2*u1*v + 24*e*e1*tau**3 - 24*e*e1*tau*u**2 - 96*e*e1*u*v + 12*e*tau**4*y + 12*e*tau**3*u*x - 48*e*tau**2*u**2*y + 48*e*tau**2*v*x - 12*e*tau*u**3*x - 96*e*tau*u*v*y + 12*e*u**4*y - 48*e*u**2*v*x + 3*tau**5*u - 10*tau**3*u**3 + 3*tau*u**5)/96

B3 = -(96*I*a*e*l*u + 432*I*a*e*tau**2 - 144*I*a*e*u**2 + 48*I*a*e*u1 + 96*I*a*e1*u - 48*I*a*tau**2*x + 96*I*a*tau*u*y + 48*I*a*u**2*x + 96*I*a1*e*u + 48*I*e*tau**2*y + 96*I*e*tau*u*x - 48*I*e*u**2*y + 48*I*tau**2*v - 48*I*u**2*v + 96*I1*a*e*u + 48*V*a*e*tau**2 - 48*V*a*e*u**2 - 8*a**3*e*k2 - 8*a**3*e*l**2 + 32*a**3*e*l*u - 8*a**3*e*l1 + 240*a**3*e*tau**2 - 72*a**3*e*u**2 + 16*a**3*e*u1 - 2*a**3*e*x**2 - 2*a**3*e*y**2 - 16*a**3*e1*l + 32*a**3*e1*u - 8*a**3*e2 - 16*a**3*l*u*x - 40*a**3*tau**2*x + 40*a**3*tau*u*y - 8*a**3*tau*y1 - 8*a**3*u*x1 - 8*a**3*u1*x - 48*a**2*a1*e*l + 96*a**2*a1*e*u - 48*a**2*a1*e1 - 48*a**2*a1*tau*y - 48*a**2*a1*u*x - 24*a**2*a2*e + 48*a**2*e*l*u*y + 120*a**2*e*tau**2*y + 120*a**2*e*tau*u*x - 24*a**2*e*tau*x1 + 24*a**2*e*u*y1 + 24*a**2*e*u1*y - 48*a**2*e1*tau*x + 48*a**2*e1*u*y + 48*a**2*l*u*v + 24*a**2*tau**3*u + 144*a**2*tau**2*v - 24*a**2*tau**2*x*y - 24*a**2*tau*u**3 - 48*a**2*tau*u*x**2 + 48*a**2*tau*u*y**2 + 24*a**2*u**2*x*y + 48*a**2*u*v1 + 24*a**2*u1*v - 48*a*a1**2*e - 96*a*a1*e*tau*x + 96*a*a1*e*u*y + 24*a*a1*tau**3 - 24*a*a1*tau*u**2 + 96*a*a1*u*v + 8*a*e**3*k2 + 8*a*e**3*l**2 - 32*a*e**3*l*u + 8*a*e**3*l1 - 240*a*e**3*tau**2 + 72*a*e**3*u**2 - 16*a*e**3*u1 + 2*a*e**3*x**2 + 2*a*e**3*y**2 + 48*a*e**2*e1*l - 96*a*e**2*e1*u + 24*a*e**2*e2 + 48*a*e**2*l*u*x + 120*a*e**2*tau**2*x - 120*a*e**2*tau*u*y + 24*a*e**2*tau*y1 + 24*a*e**2*u*x1 + 24*a*e**2*u1*x + 48*a*e*e1**2 + 96*a*e*e1*tau*y + 96*a*e*e1*u*x - 48*a*e*tau**2*x**2 + 48*a*e*tau**2*y**2 + 96*a*e*tau*u*x*y + 48*a*e*u**2*x**2 - 48*a*e*u**2*y**2 - 24*a*e1*tau**2*u + 24*a*e1*u**3 + 48*a*g*tau**2 - 48*a*g*u**2 + 12*a*tau**4*x - 12*a*tau**3*u*y - 48*a*tau**2*u**2*x + 48*a*tau**2*v*y + 12*a*tau*u**3*y + 96*a*tau*u*v*x + 12*a*u**4*x - 48*a*u**2*v*y + 16*a1*e**3*l - 32*a1*e**3*u + 48*a1*e**2*e1 + 48*a1*e**2*tau*y + 48*a1*e**2*u*x + 24*a1*e*tau**2*u - 24*a1*e*u**3 + 8*a2*e**3 - 48*c*e*tau**2 + 48*c*e*u**2 - 16*e**3*l*u*y - 40*e**3*tau**2*y - 40*e**3*tau*u*x + 8*e**3*tau*x1 - 8*e**3*u*y1 - 8*e**3*u1*y + 48*e**2*e1*tau*x - 48*e**2*e1*u*y - 48*e**2*l*u*v + 24*e**2*tau**3*u - 144*e**2*tau**2*v + 24*e**2*tau**2*x*y - 24*e**2*tau*u**3 + 48*e**2*tau*u*x**2 - 48*e**2*tau*u*y**2 - 24*e**2*u**2*x*y - 48*e**2*u*v1 - 24*e**2*u1*v + 24*e*e1*tau**3 - 24*e*e1*tau*u**2 - 96*e*e1*u*v + 12*e*tau**4*y + 12*e*tau**3*u*x - 48*e*tau**2*u**2*y + 48*e*tau**2*v*x - 12*e*tau*u**3*x - 96*e*tau*u*v*y + 12*e*u**4*y - 48*e*u**2*v*x + 3*tau**5*u - 10*tau**3*u**3 + 3*tau*u**5)/96

<!-- END COMPLETE SOURCE: COEFFICIENT_CERTIFICATE.txt -->

<!-- BEGIN COMPLETE SOURCE: FULL_POLE_EXPANSION.txt; SHA256 410079523bcde30b5ca47c2f9f47819741da684eb3a05598391eb07c1ea413cf -->

Res_(n=-1) E_n =
J*(-4*a**3*e + 13*a**2*tau*u + 6*a**2*v + 4*a*a1*tau - 4*a*e**3 - a*e*k2/2 - a*e*l**2/2 - a*e*l1/2 - 3*a*e*tau**2/2 - a*e*x**2/8 - a*e*y**2/8 + a*e1*l + a*e2/2 + 4*a*g - a*l**2*x/4 + a*l*tau*y/8 - a*l*x1/4 - a*l1*x/4 + 9*a*tau**2*x/16 + 9*a*tau*y1/8 - a*x**3/16 - a*x*y**2/16 - a*x2/16 + a1*e*l - a1*e1 + a1*l*x/2 - 5*a1*tau*y/4 + a1*x1/4 + a2*e/2 + a2*x/4 + 4*c*e + 2*d1 - 2*d2 - 7*e**2*tau*u + 6*e**2*v - 4*e*e1*tau + e*l**2*y/4 + e*l*tau*x/8 + e*l*y1/4 + e*l1*y/4 - 9*e*tau**2*y/16 + 9*e*tau*x1/8 + e*x**2*y/16 + e*y**3/16 + e*y2/16 - e1*l*y/2 - 5*e1*tau*x/4 - e1*y1/4 - e2*y/4 + k2*tau*u/8 + k2*v/4 + l**2*tau*u/8 + l**2*v/4 + l**2*x*y/8 - l*tau*u1/4 + l*tau*x**2/16 - l*tau*y**2/16 - l*v1/2 + l*x*y1/8 + l*x1*y/8 - l1*tau*u/8 + l1*v/4 + l1*x*y/8 - 9*tau**3*u/8 + 7*tau**2*v/4 - 143*tau**2*x*y/96 + tau*u*x**2/32 + tau*u*y**2/32 + tau*u2/8 + 71*tau*x*x1/96 - 71*tau*y*y1/96 + v*x**2/16 + v*y**2/16 - v2/4 + x**3*y/32 + x*y**3/32 + x*y2/32 + 5*x1*y1/96 + x2*y/32) + J1*(6*a**2*tau - a*e*l + a*e1 - a*l*x/2 + 9*a*tau*y/4 - a*x1/4 + a1*e + a1*x/2 - 3*e**2*tau + e*l*y/2 + 9*e*tau*x/4 + e*y1/4 - e1*y/2 + k2*tau/16 + l**2*tau/16 - l*tau*u/4 + l*v/2 + l*x*y/4 - l1*tau/16 - 9*tau**3/16 + tau*u1/4 + 49*tau*x**2/64 - 47*tau*y**2/64 - v1/2 + x*y1/8 + x1*y/8) + J2*(-a*e/2 - a*x/4 + e*y/4 - l*tau/8 + tau*u/8 + v/4 + x*y/8) + J3*tau/16 + 5*a**3*e*k2/2 + 5*a**3*e*l**2/2 + 5*a**3*e*l1/2 - 5*a**3*e*tau**2/2 + 5*a**3*e*x**2/8 + 5*a**3*e*y**2/8 + 3*a**3*l**2*x/2 - 3*a**3*l*tau*y/4 + 3*a**3*l*x1/2 + 3*a**3*l1*x/2 - 27*a**3*tau**2*x/8 - 9*a**3*tau*y1/4 + 3*a**3*x**3/8 + 3*a**3*x*y**2/8 + 3*a**3*x2/8 + 13*a**2*k2*tau*u/8 + 3*a**2*k2*v/4 + 13*a**2*l**2*tau*u/8 + 3*a**2*l**2*v/4 + 3*a**2*l*l1*tau/2 + 3*a**2*l*tau**3 + 13*a**2*l1*tau*u/8 + 3*a**2*l1*v/4 + 3*a**2*l2*tau/4 - 13*a**2*tau**3*u/8 - 3*a**2*tau**2*v/4 + 13*a**2*tau*u*x**2/32 + 13*a**2*tau*u*y**2/32 + 3*a**2*tau*x*x1/8 + 3*a**2*tau*y*y1/8 + 3*a**2*v*x**2/16 + 3*a**2*v*y**2/16 + a*a1*k2*tau/2 + a*a1*l**2*tau/2 + a*a1*l1*tau/2 - a*a1*tau**3/2 + a*a1*tau*x**2/8 + a*a1*tau*y**2/8 + a*e**3*k2/2 + a*e**3*l**2/2 + a*e**3*l1/2 - a*e**3*tau**2/2 + a*e**3*x**2/8 + a*e**3*y**2/8 + 3*a*e**2*l**2*x/2 - 3*a*e**2*l*tau*y/4 + 3*a*e**2*l*x1/2 + 3*a*e**2*l1*x/2 - 27*a*e**2*tau**2*x/8 - 9*a*e**2*tau*y1/4 + 3*a*e**2*x**3/8 + 3*a*e**2*x*y**2/8 + 3*a*e**2*x2/8 + a*e*k2**2/16 + a*e*k2*l**2/8 + a*e*k2*l1/8 - 5*a*e*k2*tau**2/8 + a*e*k2*x**2/32 + a*e*k2*y**2/32 + a*e*l**4/16 + 3*a*e*l**2*l1/8 - 9*a*e*l**2*tau**2/8 + 49*a*e*l**2*x**2/32 - 47*a*e*l**2*y**2/32 + a*e*l*l2/4 - 3*a*e*l*tau*x*y + 49*a*e*l*x*x1/16 - 47*a*e*l*y*y1/16 + 3*a*e*l1**2/16 - 3*a*e*l1*tau**2/8 + 49*a*e*l1*x**2/32 - 47*a*e*l1*y**2/32 + a*e*l3/16 + 9*a*e*tau**4/16 - 193*a*e*tau**2*x**2/32 + 183*a*e*tau**2*y**2/32 - 23*a*e*tau*x*y1/4 - 23*a*e*tau*x1*y/4 + 97*a*e*x**4/256 + a*e*x**2*y**2/128 + 25*a*e*x*x2/32 + 21*a*e*x1**2/32 - 95*a*e*y**4/256 - 23*a*e*y*y2/32 - 19*a*e*y1**2/32 - a*e1*k2*l/8 - a*e1*l**3/8 - 3*a*e1*l*l1/8 - 3*a*e1*l*tau**2/8 - a*e1*l*x**2/32 - a*e1*l*y**2/32 - a*e1*l2/8 - a*e1*x*x1/16 - a*e1*y*y1/16 - a*e2*k2/16 - a*e2*l**2/16 - a*e2*l1/16 + a*e2*tau**2/16 - a*e2*x**2/64 - a*e2*y**2/64 - 3*a*g*k2/2 - 3*a*g*l**2/2 - 3*a*g*l1/2 + 3*a*g*tau**2/2 - 3*a*g*x**2/8 - 3*a*g*y**2/8 + a*k2*l**2*x/32 - a*k2*l*tau*y/64 + a*k2*l*x1/32 + a*k2*l1*x/32 - 41*a*k2*tau**2*x/128 - 13*a*k2*tau*y1/64 + a*k2*x**3/128 + a*k2*x*y**2/128 + a*k2*x2/128 + a*l**4*x/32 - a*l**3*tau*y/64 + 7*a*l**3*x1/96 + 3*a*l**2*l1*x/16 - 109*a*l**2*tau**2*x/128 - a*l**2*tau*u*y - 33*a*l**2*tau*y1/64 - 2*a*l**2*v*y + 17*a*l**2*x**3/64 - 47*a*l**2*x*y**2/64 + 9*a*l**2*x2/128 - 85*a*l*l1*tau*y/64 + 7*a*l*l1*x1/32 + a*l*l2*x/8 - 267*a*l*tau**3*y/64 - a*l*tau**2*u*x/2 + 3*a*l*tau**2*x1/4 - a*l*tau*u*y1 - a*l*tau*v*x - 289*a*l*tau*x**2*y/256 + 95*a*l*tau*y**3/256 - 9*a*l*tau*y2/32 - 2*a*l*v*y1 + 307*a*l*x**2*x1/384 - 47*a*l*x*y*y1/32 - 281*a*l*x1*y**2/384 + a*l*x3/32 + 3*a*l1**2*x/32 - 85*a*l1*tau**2*x/128 - a*l1*tau*u*y - 53*a*l1*tau*y1/64 - 2*a*l1*v*y + 17*a*l1*x**3/64 - 47*a*l1*x*y**2/64 + 9*a*l1*x2/128 - 11*a*l2*tau*y/16 + 7*a*l2*x1/96 + a*l3*x/32 + 149*a*tau**4*x/128 + 9*a*tau**3*u*y/4 + 97*a*tau**3*y1/64 - 3*a*tau**2*u*x1/2 + 9*a*tau**2*v*y/2 - 861*a*tau**2*x**3/512 + 2211*a*tau**2*x*y**2/512 - 83*a*tau**2*x2/128 - a*tau*u*x**2*y/4 - a*tau*u*y**3/4 - a*tau*u*y2/4 - 3*a*tau*v*x1 - 1447*a*tau*x**2*y1/768 - 737*a*tau*x*x1*y/192 + 327*a*tau*y**2*y1/256 - 11*a*tau*y3/96 - a*v*x**2*y/2 - a*v*y**3/2 - a*v*y2/2 + 33*a*x**5/512 - 31*a*x**3*y**2/256 + 323*a*x**2*x2/1536 + 17*a*x*x1**2/48 - 95*a*x*y**4/512 - 23*a*x*y*y2/64 - 19*a*x*y1**2/64 - 115*a*x1*y*y1/192 - 277*a*x2*y**2/1536 + a*x4/192 + 3*a1*e*k2*l/8 + 3*a1*e*l**3/8 + 9*a1*e*l*l1/8 + 9*a1*e*l*tau**2/8 + 3*a1*e*l*x**2/32 + 3*a1*e*l*y**2/32 + 3*a1*e*l2/8 + 3*a1*e*x*x1/16 + 3*a1*e*y*y1/16 + a1*e1*k2/8 + a1*e1*l**2/8 + a1*e1*l1/8 - a1*e1*tau**2/8 + a1*e1*x**2/32 + a1*e1*y**2/32 + a1*k2*l*x/16 - 5*a1*k2*tau*y/32 + a1*k2*x1/32 + 3*a1*l**3*x/16 - 3*a1*l**2*tau*y/32 + 9*a1*l**2*x1/32 + 9*a1*l*l1*x/16 + 33*a1*l*tau**2*x/32 + a1*l*tau*y1/8 + 3*a1*l*x**3/64 + 3*a1*l*x*y**2/64 + 5*a1*l*x2/32 - 7*a1*l1*tau*y/32 + 9*a1*l1*x1/32 + 3*a1*l2*x/16 + 5*a1*tau**3*y/32 - 5*a1*tau**2*x1/16 - 5*a1*tau*x**2*y/128 - 5*a1*tau*y**3/128 - 3*a1*tau*y2/16 + 17*a1*x**2*x1/128 + 3*a1*x*y*y1/32 + 5*a1*x1*y**2/128 + a1*x3/32 + 3*a2*e*k2/16 + 3*a2*e*l**2/16 + 3*a2*e*l1/16 - 3*a2*e*tau**2/16 + 3*a2*e*x**2/64 + 3*a2*e*y**2/64 + a2*k2*x/32 + 3*a2*l**2*x/32 - a2*l*tau*y/32 + a2*l*x1/16 + 3*a2*l1*x/32 - 11*a2*tau**2*x/64 - 3*a2*tau*y1/32 + 3*a2*x**3/128 + 3*a2*x*y**2/128 + a2*x2/64 + 3*c*e*k2/2 + 3*c*e*l**2/2 + 3*c*e*l1/2 - 3*c*e*tau**2/2 + 3*c*e*x**2/8 + 3*c*e*y**2/8 + c*l**2*x/2 - c*l*tau*y/4 + c*l*x1/2 + c*l1*x/2 - 9*c*tau**2*x/8 - 3*c*tau*y1/4 + c*x**3/8 + c*x*y**2/8 + c*x2/8 + d1*k2/4 + d1*l**2/4 + d1*l1/4 - d1*tau**2/4 + d1*x**2/16 + d1*y**2/16 + d2*k2/4 + d2*l**2/4 + d2*l1/4 - d2*tau**2/4 + d2*x**2/16 + d2*y**2/16 + 13*e**2*k2*tau*u/8 - 9*e**2*k2*v/4 + 13*e**2*l**2*tau*u/8 - 9*e**2*l**2*v/4 - 3*e**2*l**2*x*y/4 + 3*e**2*l*l1*tau/2 + 3*e**2*l*tau**3 - 3*e**2*l*tau*x**2/8 + 3*e**2*l*tau*y**2/8 - 3*e**2*l*x*y1/4 - 3*e**2*l*x1*y/4 + 13*e**2*l1*tau*u/8 - 9*e**2*l1*v/4 - 3*e**2*l1*x*y/4 + 3*e**2*l2*tau/4 - 13*e**2*tau**3*u/8 + 9*e**2*tau**2*v/4 + 47*e**2*tau**2*x*y/16 + 13*e**2*tau*u*x**2/32 + 13*e**2*tau*u*y**2/32 - 17*e**2*tau*x*x1/16 + 29*e**2*tau*y*y1/16 - 9*e**2*v*x**2/16 - 9*e**2*v*y**2/16 - 3*e**2*x**3*y/16 - 3*e**2*x*y**3/16 - 3*e**2*x*y2/16 - 5*e**2*x1*y1/16 - 3*e**2*x2*y/16 + e*e1*k2*tau/2 + e*e1*l**2*tau/2 + e*e1*l1*tau/2 - e*e1*tau**3/2 + e*e1*tau*x**2/8 + e*e1*tau*y**2/8 - e*k2*l**2*y/32 - e*k2*l*tau*x/64 - e*k2*l*y1/32 - e*k2*l1*y/32 - 23*e*k2*tau**2*y/128 + 7*e*k2*tau*x1/64 - e*k2*x**2*y/128 - e*k2*y**3/128 - e*k2*y2/128 - e*l**4*y/32 - e*l**3*tau*x/64 - 11*e*l**3*y1/96 - 3*e*l**2*l1*y/16 + 125*e*l**2*tau**2*y/128 + e*l**2*tau*u*x + 31*e*l**2*tau*x1/64 - 2*e*l**2*v*x - 49*e*l**2*x**2*y/64 + 15*e*l**2*y**3/64 - 17*e*l**2*y2/128 + 91*e*l*l1*tau*x/64 - 11*e*l*l1*y1/32 - e*l*l2*y/8 + 285*e*l*tau**3*x/64 - e*l*tau**2*u*y/2 + 15*e*l*tau**2*y1/32 + e*l*tau*u*x1 + e*l*tau*v*y - 97*e*l*tau*x**3/256 + 287*e*l*tau*x*y**2/256 + 7*e*l*tau*x2/16 - 2*e*l*v*x1 - 299*e*l*x**2*y1/384 - 49*e*l*x*x1*y/32 + 265*e*l*y**2*y1/384 - e*l*y3/16 - 3*e*l1**2*y/32 - 67*e*l1*tau**2*y/128 + e*l1*tau*u*x + 55*e*l1*tau*x1/64 - 2*e*l1*v*x - 49*e*l1*x**2*y/64 + 15*e*l1*y**3/64 - 17*e*l1*y2/128 + 21*e*l2*tau*x/32 - 11*e*l2*y1/96 - e*l3*y/32 - 13*e*tau**4*y/128 - 9*e*tau**3*u*x/4 - 43*e*tau**3*x1/64 - 3*e*tau**2*u*y1/2 + 9*e*tau**2*v*x/2 + 2301*e*tau**2*x**2*y/512 - 771*e*tau**2*y**3/512 - 47*e*tau**2*y2/128 + e*tau*u*x**3/4 + e*tau*u*x*y**2/4 + e*tau*u*x2/4 + 3*e*tau*v*y1 - 333*e*tau*x**2*x1/256 + 737*e*tau*x*y*y1/192 + 1429*e*tau*x1*y**2/768 + e*tau*x3/48 - e*v*x**3/2 - e*v*x*y**2/2 - e*v*x2/2 - 97*e*x**4*y/512 - 33*e*x**2*y**3/256 - 307*e*x**2*y2/1536 - 127*e*x*x1*y1/192 - 25*e*x*x2*y/64 - 21*e*x1**2*y/64 + 31*e*y**5/512 + 245*e*y**2*y2/1536 + 25*e*y*y1**2/96 - e*y4/96 + e1*k2*l*y/16 + 5*e1*k2*tau*x/32 + e1*k2*y1/32 + e1*l**3*y/16 + 5*e1*l**2*tau*x/32 + e1*l**2*y1/32 + 3*e1*l*l1*y/16 + 3*e1*l*tau**2*y/16 + e1*l*x**2*y/64 + e1*l*y**3/64 + 5*e1*l1*tau*x/32 + e1*l1*y1/32 + e1*l2*y/16 - 5*e1*tau**3*x/32 - e1*tau**2*y1/32 + 5*e1*tau*x**3/128 + 5*e1*tau*x*y**2/128 + e1*x**2*y1/128 + e1*x*x1*y/32 + 5*e1*y**2*y1/128 + e2*k2*y/32 + e2*l**2*y/32 + e2*l1*y/32 - e2*tau**2*y/32 + e2*x**2*y/128 + e2*y**3/128 + g*l**2*y/2 + g*l*tau*x/4 + g*l*y1/2 + g*l1*y/2 - 9*g*tau**2*y/8 + 3*g*tau*x1/4 + g*x**2*y/8 + g*y**3/8 + g*y2/8 - k2**2*tau*u/64 - k2**2*v/32 - k2*l**2*tau*u/32 - k2*l**2*v/16 - k2*l**2*x*y/64 - k2*l*l1*tau/64 - k2*l*tau**3/32 - k2*l*tau*u1/32 - k2*l*tau*x**2/128 + k2*l*tau*y**2/128 - k2*l*v1/16 - k2*l*x*y1/64 - k2*l*x1*y/64 - k2*l1*tau*u/16 - k2*l1*v/16 - k2*l1*x*y/64 - k2*l2*tau/128 - 3*k2*tau**3*u/32 + 5*k2*tau**2*v/16 + 47*k2*tau**2*x*y/768 - k2*tau*u*x**2/128 - k2*tau*u*y**2/128 + k2*tau*u2/64 + 11*k2*tau*x*x1/384 + 17*k2*tau*y*y1/192 - k2*v*x**2/64 - k2*v*y**2/64 - k2*v2/32 - k2*x**3*y/256 - k2*x*y**3/256 - k2*x*y2/256 - 5*k2*x1*y1/768 - k2*x2*y/256 - l**4*tau*u/64 - l**4*v/32 - l**4*x*y/64 - l**3*l1*tau/64 + 5*l**3*tau**3/96 - l**3*tau*u1/32 - l**3*tau*x**2/128 + l**3*tau*y**2/128 - l**3*v1/16 - 11*l**3*x*y1/192 - 7*l**3*x1*y/192 - l**2*l1*tau*u/4 - 3*l**2*l1*v/16 - 3*l**2*l1*x*y/32 - 5*l**2*l2*tau/128 - 7*l**2*tau**3*u/32 + 9*l**2*tau**2*v/16 + 177*l**2*tau**2*x*y/256 - l**2*tau*u*x**2/128 - l**2*tau*u*y**2/128 + l**2*tau*u2/64 + 29*l**2*tau*x*x1/128 + 43*l**2*tau*y*y1/192 - 25*l**2*v*x**2/64 + 23*l**2*v*y**2/64 - l**2*v2/32 - 17*l**2*x**3*y/128 + 15*l**2*x*y**3/128 - 17*l**2*x*y2/256 - 77*l**2*x1*y1/768 - 9*l**2*x2*y/256 - 5*l*l1**2*tau/64 - 9*l*l1*tau**3/64 + l*l1*tau*u1/32 + 287*l*l1*tau*x**2/768 + 251*l*l1*tau*y**2/768 - 3*l*l1*v1/16 - 11*l*l1*x*y1/64 - 7*l*l1*x1*y/64 - l*l2*tau*u/8 - l*l2*v/8 - l*l2*x*y/16 - l*l3*tau/48 - 7*l*tau**5/32 + 5*l*tau**3*u1/32 + 85*l*tau**3*x**2/64 + 19*l*tau**3*y**2/16 - 3*l*tau**2*v1/16 + 7*l*tau**2*x*y1/64 - 9*l*tau**2*x1*y/16 - 3*l*tau*u*x*x1/64 - 3*l*tau*u*y*y1/64 - l*tau*u1*x**2/128 - l*tau*u1*y**2/128 + 3*l*tau*v*x*y/4 - 33*l*tau*x**4/512 + 3*l*tau*x**2*y**2/8 + 61*l*tau*x*x2/384 + 37*l*tau*x1**2/384 - 31*l*tau*y**4/512 + 9*l*tau*y*y2/128 + l*tau*y1**2/128 - 25*l*v*x*x1/32 + 23*l*v*y*y1/32 - l*v1*x**2/64 - l*v1*y**2/64 - 107*l*x**3*y1/768 - 307*l*x**2*x1*y/768 + 265*l*x*y**2*y1/768 - l*x*y3/32 + 89*l*x1*y**3/768 - 7*l*x1*y2/96 - l*x2*y1/16 - l*x3*y/64 - 5*l1**2*tau*u/64 - 3*l1**2*v/32 - 3*l1**2*x*y/64 - 5*l1*l2*tau/128 - l1*tau**3*u/8 + 3*l1*tau**2*v/16 - 11*l1*tau**2*x*y/256 - l1*tau*u*x**2/64 - l1*tau*u*y**2/64 + l1*tau*u2/64 + 31*l1*tau*x*x1/96 + 125*l1*tau*y*y1/384 - 25*l1*v*x**2/64 + 23*l1*v*y**2/64 - l1*v2/32 - 17*l1*x**3*y/128 + 15*l1*x*y**3/128 - 17*l1*x*y2/256 - 77*l1*x1*y1/768 - 9*l1*x2*y/256 - 25*l2*tau**3/384 + l2*tau*u1/32 + 245*l2*tau*x**2/1536 + 269*l2*tau*y**2/1536 - l2*v1/16 - 11*l2*x*y1/192 - 7*l2*x1*y/192 - l3*tau*u/64 - l3*v/32 - l3*x*y/64 - l4*tau/384 + 7*tau**5*u/64 - 9*tau**4*v/32 - 141*tau**4*x*y/256 - 3*tau**3*u*x**2/128 - 3*tau**3*u*y**2/128 - tau**3*u2/64 - 5*tau**3*x*x1/64 - 79*tau**3*y*y1/128 + 99*tau**2*v*x**2/64 - 89*tau**2*v*y**2/64 + tau**2*v2/32 + 3419*tau**2*x**3*y/3072 - 3109*tau**2*x*y**3/3072 - 31*tau**2*x*y2/768 + 139*tau**2*x1*y1/768 + 179*tau**2*x2*y/768 - tau*u*x**4/1024 - tau*u*x**2*y**2/512 - tau*u*x*x2/128 - tau*u*x1**2/128 - tau*u*y**4/1024 - tau*u*y*y2/128 - tau*u*y1**2/128 + tau*u1*x*x1/64 + tau*u1*y*y1/64 + tau*u2*x**2/256 + tau*u2*y**2/256 + 23*tau*v*x*y1/16 + 23*tau*v*x1*y/16 - 325*tau*x**3*x1/1536 + 905*tau*x**2*y*y1/768 + 1787*tau*x*x1*y**2/1536 - 3*tau*x*x3/256 - 23*tau*x1*x2/256 - 151*tau*y**3*y1/768 + 37*tau*y*y3/768 + 23*tau*y1*y2/256 - 49*v*x**4/512 - v*x**2*y**2/256 - 13*v*x*x2/64 - 11*v*x1**2/64 + 47*v*y**4/512 + 11*v*y*y2/64 + 9*v*y1**2/64 - v1*x*x1/32 - v1*y*y1/32 - v2*x**2/128 - v2*y**2/128 - 33*x**5*y/1024 - x**3*y**3/512 - 115*x**3*y2/3072 - 565*x**2*x1*y1/3072 - 323*x**2*x2*y/3072 - 17*x*x1**2*y/96 + 31*x*y**5/1024 + 245*x*y**2*y2/3072 + 25*x*y*y1**2/192 - x*y4/192 + 137*x1*y**2*y1/1024 - x1*y3/64 + 85*x2*y**3/3072 - x2*y2/48 - 5*x3*y1/384 - x4*y/384

<!-- END COMPLETE SOURCE: FULL_POLE_EXPANSION.txt -->

<!-- BEGIN COMPLETE SOURCE: SOURCE_CURRENT_TEST.md; SHA256 1c756de5951fcb86b595adb886a90c65cc33603d7c6758cb47c7cc4d41d8369b -->

# A distinct test on the original two-phase wall sources

PHAROS. AUTHOR_UNVERIFIED. This is a separate fallback calculation after
the complete P-zero coefficient failed to expose a sign. It uses the
accepted original-source identity in fact edce6d1507222d53, parts 1--3;
it does not rederive an angular-only closure model. No native submission.

Fix the actual equal-data pair and all of the orthogonal-loop hypotheses
of fact 49bf9327e2f93d1d, including the unchanged coefficient-one plane.
Let q_i=partial_(nu_i) U_i be its complete own-wall sources. Write

 D_T=d dot T, D_1=d dot e1, D_2=d dot e2,
 delta_i=d dot nu_i, d_Ti=d-delta_i nu_i,
 Fgap=k/(16pi^2) integral_S2 [1-(d dot omega)^2]|F(omega)|^2>0.

A05 correction: the definition of Fgap above is preserved exactly from
A04. Accepted edce6d1507222d53, statement part 3 and proof (5.5), gives
Fwd-E_D/k=k Fgap=-(1/k) integral_Gamma delta j_d.
Multiplication by -k gives the coefficient -k^2 Fgap below. A04 printed
-k Fgap at this point and in its remainder formula and limit; those
three occurrences are corrected here, without redefining Fgap.

The accepted identity, with every part of each original wall retained, is

 integral_Gamma_i delta_i Im(conjugate(q_i) d_Ti dot grad_Gamma_i q_i)
        =-k^2 Fgap<0.                                           (S1)

A unit complex rotation, used only to describe the same actual field,
makes its first nonzero transverse coefficient real. Its two real
projections then have distinct finite positive even origins n<m. Put
N=n+m and Delta=m-n. Their leading coefficients are alpha h_n and
beta h_m, with alpha>0 and beta a nonzero REAL number fixed by that
actual field. The physical phase current in (S1) is unchanged by this
unit rotation. No arbitrary real shear or new illumination is used.

All additional real coefficients below origin m remain in the real
projection. They cannot contribute to the two lowest powers of the
phase current: the imaginary projection starts at m.

The accepted complete first odd section, together with the real tube
gauge, gives the following own-normal derivatives for a real origin j:

 q_1[j]=j h_j t^(j-1){1+[x/2-(j+1)e]t}+O(t^(j+1)),
 q_2[j]=-j sigma_j h_j t^(j-1){1+[y/2+(j+1)a]t}+O(t^(j+1)),
 sigma_j=(-1)^(j/2).                                    (S2)

Here t is the actual signed graph parameter, separately on each wall.
To check the normals, the physical gradients of its defining functions
are

 grad(Y-f1)=e2-2at e1-tau t T+O(t^2),
 grad(X+f2)=e1+2et e2+tau t T+O(t^2).

Their lengths are 1+O(t^2). On a zero wall the derivative of the gauge
itself multiplies zero. Its remaining factors are 1+xt/2+O(t^2) and
1+yt/2+O(t^2). Substitution in
W_(j+1)=-j h_j(a C_(j+1)+e H_(j+1)) proves (S2), including the minus
sign on the second wall. This keeps all terms at the claimed order.

For real functions A_n t^(n-1)(1+b_n t) and
A_m t^(m-1)(1+b_m t), the imaginary current of their real/imaginary
combination has t derivative coefficient

 A_n A_m{Delta t^(N-3)
       +[Delta(b_n+b_m)+(b_m-b_n)]t^(N-2)}.

Its s derivative coefficient at the first possible order is
-Delta u A_n A_m t^(N-2), because
(log h_m-log h_n)'=-Delta u, u=delta/tau.

The induced wall metrics give

 wall1: d_T1 dot grad = (D_1+2at D_2)partial_t
                    +[D_T+O(t)]partial_s+O(t^2)partial_t,
        delta_1=D_2-2at D_1-tau t D_T+O(t^2),
        dS_1=(1-xt+O(t^2))ds dt;
 wall2: d_T2 dot grad = (D_2-2et D_1)partial_t
                    +[D_T+O(t)]partial_s+O(t^2)partial_t,
        delta_2=D_1+2et D_2+tau t D_T+O(t^2),
        dS_2=(1-yt+O(t^2))ds dt.

Thus for the complete symmetric collars |t|<epsilon, their contributions
C_i(epsilon) to the left side of (S1) are

 C_1(epsilon)=2 alpha beta n m Delta/(N-1) epsilon^(N-1)
             integral_0^L h_n h_m L_1 ds+O(epsilon^N),
 C_2(epsilon)=2 alpha beta n m Delta/(N-1) epsilon^(N-1)
             sigma_n sigma_m integral_0^L h_n h_m L_2 ds
             +O(epsilon^N),                              (S3)

where the COMPLETE leading weights are

 L_1=-(N+3)e D_1D_2+2a(D_2^2-D_1^2)
                       -tau D_TD_1-u D_TD_2,
 L_2= (N+3)a D_1D_2+2e(D_2^2-D_1^2)
                       +tau D_TD_2-u D_TD_1.             (S4)

Indeed the preceding odd power t^(N-3) integrates to zero on the actual
signed collar, and integral_-epsilon^epsilon t^(N-2)dt equals
2epsilon^(N-1)/(N-1). The h_n h_m factor is positive; the weights in
(S4) and the actual signed phase coefficient beta have no proved sign.
The source correlations are present in alpha,beta,n,m and h_n,h_m;
none of these has been independently selected.

Let R_i(epsilon) be the integral over the REST OF THE ENTIRE own wall,
including every component of that complement and all source zeros. The
original-source relation becomes exactly

 R_i(epsilon)=-k^2 Fgap-C_i(epsilon),
 R_1(epsilon)-R_2(epsilon)=C_2(epsilon)-C_1(epsilon).      (S5)

In particular R_i(epsilon) tends to the strictly negative number
-k^2 Fgap. This is a complete test of this proposed source transfer:
local P-zero data do not supply a nonnegative remainder, and its actual
remainder is negative for all sufficiently small collars. No hidden
fluid field, resonant response, boundary patch or incident term has
been deleted. No contradiction follows from (S1)--(S5).

This identifies the remaining concrete bridge: obtain an additional
relation on the COMPLETE remote own-wall phase currents, from the two
original wall/source correlations, that is incompatible with (S5).
The new local expansion is not such a relation, and repeating the
accepted strict global identity alone cannot supply it.

<!-- END COMPLETE SOURCE: SOURCE_CURRENT_TEST.md -->

<!-- BEGIN COMPLETE SOURCE: SOURCE_AND_HYPOTHESIS_ACCOUNTING.md; SHA256 9301e6c60e323f66ee4f1179c4d350ad61065358c45bf0a07ded6e1824fcf2e3 -->

# A05 source and hypothesis accounting

This accounting is part of the complete proof object. Native predecessors:
49bf9327e2f93d1d and edce6d1507222d53, and no others.

The first predecessor is used for its COMPLETE second-period prescription,
local forced Z_n including every s derivative, D0 periodicity, full response
to both earlier constants and periodic representatives, rationality with
denominator (n+1)(n+3)(n+5), and the actual two-distinct-origin entrance.
Its full native statement and proof were read in this round. The finite
coefficient and pole calculations in this object start from that exact
prescription; neither coefficient truncation nor an integrated cancellation
is substituted into a different pointwise equation.

The second predecessor is used solely at its general ONE-OBSTACLE scope:
smoothness of the actual own-exterior field and complete source density;
the FF4 force/translation-current identities in statement parts 1--3 and
proof Sections 0--5, in particular (4.12), (5.2), and (5.5).
These carrying portions were read from the native full proof this round.
Its special circular third-angle two-wall assumptions and conclusions are
not imported. The identity is applied separately to D_1 and D_2.

The original fixed k>0, fixed d in S^2, and unit plane are retained.
Each material is nonempty, bounded and path connected; its full boundary
is connected, compact, embedded, one-sided and C-infinity; its own exterior
is connected. The additional local hypotheses are the smooth embedded
closed EXPOSED orthogonal intersection curve, the specified oriented frame,
nowhere-zero tau, and the ENTIRE D0 condition psi(L)=0, K_new=0, J5+Z=0.
All actual wall coefficients remain; f_(i,6), f_(i,7) remain in the full
second-period recursion even though they cannot enter its residue at -1.

Equality of physical fields is used only in E, the unbounded common exterior,
and in the common finite one-sided jets on this exposed loop. Own-wall
currents are evaluated on each complete Gamma_i using its own U_i and q_i.
Neither an entire-field extension through material nor equality on a hidden
fluid component is assumed. All resonant responses and every free constant
of the complete finite transport remain.

The negative EVEN column m=-n-6 is a finite Laurent mathematical test
on a punctured sector. The ODD parameter -1 is only a coefficient pole,
where offset tags must remain distinct. Neither is an extra physical
origin. Coefficients [n^j] are Laurent coefficients at parameter infinity.
Every high-coefficient identity is an identity in the complete finite
rational prescription; integration uses full D0 periodicity.

The conclusion F(n)=C0+Cminus/((n+1)(n+5)) is used in this one whole
argument to exclude the entire P-nonzero branch via the actual two origins.
Its scope is not general X, N, CB, or SC. The P-zero signed primitive
pairing and fifth-wall sum are retained without treating either as freely
prescribed physical data. The companion full remaining-wall current is
-k^2 Fgap-C_i(epsilon), with the original definition of Fgap unchanged.

No external theorem is introduced or invoked directly in this object:
all analytic entrance, source, regularity and continuation facts used are
included at the stated scopes in the two native predecessors. Their own
provenance is inherited, not silently replaced by an unaccepted historical
packet. C044, B03, main16/main17 and checker sub42 are not proof premises.
The last three are exposed advice only; neither their opinions nor a
symbolic computation is a substitute for native verification.

The algebraic certificate contains every separate high wall/bulk coefficient.
The full pole expression contains every term of Rminus. The finite written
recursions and displayed identities, not rerunning software, are the proof.
A04's computational scripts and outputs remain unchanged historical
transcription checks. No new mathematical computation was needed to make
the source-normalization or coefficient-notation corrections.

<!-- END COMPLETE SOURCE: SOURCE_AND_HYPOTHESIS_ACCOUNTING.md -->

exec
/bin/bash -lc 'cat ../fact_graph/facts/aa913544e84338bb.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: aa913544e84338bb
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [49bf9327e2f93d1d, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Full third transport and finite classification of the periodic formal kernel

Stage11 author A, controlled round02. Execution backend: PHAROS.
AUTHOR_UNVERIFIED; prepared as one whole review object. The only accepted
mathematical predecessors are 49bf9327e2f93d1d and 5c672a0e2a039ba2.

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_1,D_2 in R^3. Each material is path connected, each complete boundary
Gamma_i is connected, compact, embedded, one-sided and C-infinity, and
each own exterior G_i=R^3 minus closure(D_i) is connected. Let
p(x)=exp(ik d dot x) with coefficient one. The actual fields U_i=p+s_i
satisfy (Delta+k^2)U_i=0 in G_i, zero trace on the whole Gamma_i, and
s_i outgoing. Their complete complex far fields use

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)), omega in S^2.

Let E be the unbounded component of G_1 intersect G_2. Suppose
Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve gamma. Its material-to-own-fluid normals nu_1,nu_2
are orthogonal on this curve. Fix a marked origin and the arclength
s in R/(L Z), L>0, oriented by T=gamma'=nu_1 cross nu_2. Put
e_1=nu_2, e_2=nu_1 and define real smooth periodic functions x,y,tau by

    T'=x e_1+y e_2,
    e_1'=-x T+tau e_2,   e_2'=-y T-tau e_1.

Assume tau is nowhere zero. In the tube
Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), the original walls are

    Gamma_1: (X,Y)=(t,f_1(s,t)),
    Gamma_2: (X,Y)=(-f_2(s,t),t),

where f_i(s,0)=partial_t f_i(s,0)=0 and f_i are real smooth periodic
functions. All their coefficients f_(i,a)=[t^a]f_i, a>=2, are retained,
with factorial denominators included. Put

    a=f_(1,2), e=f_(2,2), delta=f_(1,3)+f_(2,3),
    psi(s)=integral_0^s delta/tau,   psi(L)=0,   w=exp(2 psi),
    h_j=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi),
    c_j=j(j+2)tau/(j+1),
    L_j u=c_j (u'-(h_j'/h_j)u)
          =j(j+2)/(j+1)[tau u'+(tau'/2+(j+1)delta)u],

where j in the last three expressions is a positive even integer.
Every h_j is positive, smooth, periodic and h_j(0)=1.
Primes denote s derivatives. Define for every integer l>=0

    H_l=Im(X+iY)^l, C_l=Re(X+iY)^l,
    rho=xX+yY, K_c=x^2+y^2,
    J_rot=-Y partial_X+X partial_Y, D=partial_s-tau J_rot,
    beta=D rho, D beta=D(beta).

The real positive conjugation W=(1-rho)^(1/2)U gives the exact finite-jet
operator

    Lcal=Delta_perp+D((1-rho)^(-2)D)+k^2
         +K_c/[4(1-rho)^2]+(D beta)/[2(1-rho)^3]
         +5 beta^2/[4(1-rho)^4].                         (S1)

All operator products act on the entire expression to their right.
The part raising transverse degree by a nonnegative integer q is

    Q_q=(q+1)rho^q D^2+q(q+1)rho^(q-1)beta D
        +(q+1)K_c rho^q/4+q(q+1)rho^(q-1)(D beta)/4
        +5q(q-1)(q+1)rho^(q-2)beta^2/24+k^2 1_(q=0).     (S2)

Zero-prefactor terms are omitted before powers are taken. A formal
tower means W=sum_(l>=0)W_l, each W_l a real homogeneous polynomial
of degree l in X,Y with smooth periodic coefficients in s. Let J be
the real vector space of towers satisfying Lcal W=0 and both original
wall substitutions W(s,t,f_1(s,t))=W(s,-f_2(s,t),t)=0 coefficient by
coefficient. No convergence or physical realizability belongs to this
definition. Let Delta_perp=partial_X^2+partial_Y^2.

The following prescriptions define every scalar in the theorem. They
are also usable on the marked interval [0,L] without imposing endpoint
matching. Set zeta=X+iY and zetabar=X-iY, and define the real
harmonic-free inverse on a homogeneous polynomial by

    I(sum F_ab zeta^a zetabar^b)
       =sum F_ab zeta^(a+1)zetabar^(b+1)/[4(a+1)(b+1)].    (S3)

Here a,b are nonnegative integer exponents and complex-conjugate
coefficients are paired for real polynomials. Define ray vectors
v_1=(1,0), v_2=(0,1), w_1=(0,1), w_2=(-1,0). Given lower sections,
the degree-l source, lower-wall shifts and provisional polynomial are

    F_l=-sum_(q=0)^(l-2) Q_q W_(l-2-q),
    S_(i,l)=[t^l]sum_(v<l) W_v(s,t v_i+f_i(s,t)w_i),
    W_l^0=I(F_l)+[-S_(1,l)-I(F_l)(v_1)]C_l.              (S4)

An empty source sum is zero. At odd l add the unique H_l coefficient
making the second ray value -S_(2,l). At even l define sigma_l=(-1)^(l/2)
and the raw compatibility

    R_l=integral_0^(pi/2)sin(l theta)F_l(s,cos theta,sin theta)dtheta
                      +l[S_(1,l)-sigma_l S_(2,l)].       (S5)

It is necessary and sufficient for the two prescribed ray values; the
additional H_l coefficient remains free. In (S4), v in the sum is a
degree index, not either ray vector.

For a positive even origin n, set W_l=0 for l<n and W_n=h_n H_n.
Apply (S4) successively to all degrees needed in the following passes,
with the listed even harmonic coefficients and unique odd coefficients.
Every rebuild uses the full source and both full lower-wall sums.

* Pass 1: the degree n+2 additional H_(n+2) coefficient is zero.
  Construct through n+3 and set

      E_n^(1)=R_(n+4)/[(n+4)h_n],
      O_n^(1)=(n+3)/(n+2) integral_0^L (w/tau)E_n^(1).

  Assume the double-degenerate condition

      O_j^(1)=0 for every positive even j.                (D0)

  With tau!=0 and psi(L)=0 already stipulated, this is exactly the
  accepted D0 of fact 49bf9327e2f93d1d: by 5c672a0e2a039ba2,
  O_j^(1)/[j(j+3)/(j+2)] equals J_5+Z+K_new/[2(j+1)(j+3)],
  so vanishing at even j=2 and 4 already implies the displayed condition.
  The symbols J_5,Z,K_new occur here only to identify that predecessor's
  notation; (S1)--(S5) and (D0) are the independent definition used here.
  For C in R retain the entire function

      z_n(C)=h_(n+2)[C-(n+3)/(n+2)
                          integral_0^s(w/tau)E_n^(1)].     (S6)

* Pass 2: prescribe the degree n+2 harmonic as z_n(C) and the degree
  n+4 harmonic as zero. Rebuild through n+5 and set

      E_n^(2)(C)=R_(n+6)/[(n+6)h_n],
      O_n^(2)(C)=(n+5)/(n+4)integral_0^L(w^2/tau)E_n^(2)(C).

  On D0 this period is independent of C by the cited accepted fact.
  Write D_n=O_n^(2)(0). The same fact proves the existence of a unique
  real polynomial P of degree at most eight satisfying

      D_n=n(n+5)/(n+4) * P(n)/[(n+1)(n+3)(n+5)]           (S7)

  at every positive even n. This fixes P without choosing a root-finding
  procedure. Define the entire interval function, for C,C4 in R,

      y_n(C,C4)=h_(n+4)[C4-(n+5)/(n+4)
                        integral_0^s(w^2/tau)E_n^(2)(C)]. (S8)

* Pass 3: prescribe the degree n+2 harmonic as z_n(C), the degree n+4
  harmonic as y_n(C,C4), and the degree n+6 harmonic as zero. Rebuild
  every section through n+7. Define

      E_n^(3)(C,C4)=R_(n+8)/[(n+8)h_n],
      O_n^(3)(C,C4)=(n+7)/(n+6)
                        integral_0^L(w^3/tau)E_n^(3)(C,C4),
      K_n=O_n^(3)(0,0).                                  (S9)

These definitions give finite formulas even when an interval primitive
is nonperiodic. At P(n)=0 all three passes have smooth periodic lower
coefficients. To exhibit the third row explicitly, on the unit circle
write G_8=F_(n+8)/h_n with cosine coefficients G^c_(8,q) at frequency
n+q and let U_(1,8)=S_(1,n+8)/h_n,
U_(2,8)=S_(2,n+8)/(sigma_n h_n). Then its full raw formulas are

    F_(n+8)=-Q_0 W_(n+6)-Q_1 W_(n+5)-Q_2 W_(n+4)
            -Q_3 W_(n+3)-Q_4 W_(n+2)-Q_5 W_(n+1)-Q_6 W_n,
    E_n^(3)=U_(1,8)-U_(2,8)
          +G^c_(8,-6)/[14(n+1)]+G^c_(8,-2)/[10(n+3)]
          +G^c_(8,2)/[6(n+5)]+G^c_(8,6)/[2(n+7)].        (S10)

Coincident signed modes are added as polynomials, and a zero sine mode
is zero. All full polynomials at those degrees occur; (S10) is not an
angular truncation. The binomial wall sums and each Q_0,...,Q_6 are
given explicitly in the proof as well as by (S2)--(S4).

For the all-degree construction start W0=W1=0. At each even degree l>=2,
temporarily add an unknown B_l(s)H_l to W_l^0, determine its entire next
odd response, and form R_(l+2). Let R_(l+2)^0 denote that residual with
B_l=0. Define, with a real scalar b_l,

    Pi_l=integral_0^L R_(l+2)^0/(c_l h_l),
    B_l=h_l[b_l-integral_0^s R_(l+2)^0/(c_l h_l)].         (S11)

Rebuild W_l and W_(l+1) with this B_l before advancing. This defines a
formal interval tower from any full real scalar sequence (b_2,b_4,...).
No interval column is called periodic until its period equations hold.
For even i<j let A_(j,i) be Pi_(j+4) in the interval column with b_i=1
and all other constants zero. Only finitely many sections through
terminal degree j+6 enter this number.

If P is not identically zero, let its complete positive even root set be
A_P={n_1<...<n_r}, with 0<=r<=8. Construct a real r by r matrix M as
follows. Process even j from 2 through n_r. Maintain all lower sections
and all pending constants, and apply the scalar equations

    D_j b_j+sum_(i<j; i even) A_(j,i)b_i=0.              (S12)

At a non-root replace b_j in every descendant by
-D_j^(-1)sum_(i<j)A_(j,i)b_i. At a root j=n_a keep b_j=lambda_a,
and retain the remaining equation on earlier lambda's as row a of M.
Retain zero rows. For r=0 define M as the empty matrix on R^0.
This is a finite construction conditional on the specified exact root
set; it makes no claim of an effective finite procedure deciding zeros
of arbitrary black-box smooth functions.

**Theorem (one whole candidate).** Under the preceding hypotheses:

1. The raw third residual is (n+8)h_n E_n^(3). Adding
   v_n H_(n+6), together with its entire degree n+7 response
   -(n+6)v_n[a C_(n+7)+e H_(n+7)], gives precisely

       L_(n+6)v_n+(n+8)h_n E_n^(3)(C,C4)=0,
       v_n=h_(n+6)[C6-(n+7)/(n+6)
                        integral_0^s(w^3/tau)E_n^(3)],    (S13)

   with C6 any real scalar. At P(n)=0 this function is smooth periodic
   exactly when O_n^(3)(C,C4)=0. For every eta in R the complete
   propagated differences obey

       y_n(C+eta,C4)-y_n(C,C4)=eta z_(n+2)(0),
       O_n^(3)(C+eta,C4)-O_n^(3)(C,C4)=eta D_(n+2),
       O_n^(3)(C,C4+eta)-O_n^(3)(C,C4)=eta O_(n+4)^(1)=0. (S14)

   These are identities for the marked-interval prescriptions; their
   periodic uses require the stated completed lower periods. In
   particular, when P(n)=P(n+2)=0 the full third obstruction K_n is
   independent of both old constants. Put

       J9=integral_0^L(w^3/tau)(f_(1,9)-f_(2,9)),
       B_n^(3)=integral_0^L(w^3/tau)
          [E_n^(3)(0,0)|_(f_(1,9)=f_(2,9)=0)]/n.

   The restriction means coefficient extraction in the formula, not
   a change of the original obstacles. Then

       K_n=n(n+7)/(n+6)[J9+B_n^(3)],

   and the complete eighth-wall part of B_n^(3) is
   6 integral_0^L(w^3/tau)[e f_(1,8)+a f_(2,8)]. Every other term is
   included in (S2)--(S10); no remainder is suppressed.

2. In the entire interval construction the residual dependence on B_l
   is L_l B_l, so (S11) solves it pointwise. Pi2=Pi4=0 on D0, and
   for every even j>=2 its next delayed period is exactly (S12):

       Pi_(j+4)=D_j b_j+sum_(i<j; i even)A_(j,i)b_i.      (S15)

   There is no b_(j+2) or b_(j+4) term. This identity holds on the
   interval parameter space, including columns not individually
   periodic. It retains all forced intervening sections and their
   s derivatives. Its non-root substitution divides only by a nonzero
   D_j, never by a resonant diagonal.

3. For P not identically zero, M is strictly lower triangular and the
   map taking a formal periodic tower to (b_(n_1),...,b_(n_r)) is a
   real linear isomorphism

                        J  ->  ker M.                   (S16)

   Hence dim_R J=r-rank M. The empty-root case gives J={0}.
   M uses only the finite operations (S2)--(S12) through terminal
   degree n_r+6, when r>0. Every vector of ker M has a unique formal
   extension through all later degrees: each later D_j is nonzero
   and determines its pending b_j without a new condition on the
   root parameters. After the row at degree j+6, coefficients through
   j+1 are stabilized. All derivatives at 0,L match because each
   completed lower forcing is itself smooth periodic. This is a
   statement about formal towers; it supplies no convergence estimate.

4. Suppose n<m are the only roots in [n,m], and lower constants vanish.
   For intermediate even j set

       t_n=1, t_j=-D_j^(-1)sum_(n<=i<j)A_(j,i)t_i,
       Gamma_(n,m)=sum_(n<=i<m)A_(m,i)t_i.                (S17)

   Equivalently, with j_0=n,

       Gamma_(n,m)=A_(m,n)
        +sum_(ell=1)^((m-n)/2-1)(-1)^ell
          sum_(n<j_1<...<j_ell<m; all even)
          A_(m,j_ell) product_(v=1)^ell A_(j_v,j_(v-1))
                         /product_(v=1)^ell D_(j_v).     (S18)

   For adjacent roots Gamma_(n,n+2)=K_n. This is the complete
   reduced coupling, including the forced non-root columns. If the
   entire root set is {n,m}, M has just this one possibly nonzero
   entry. If it vanishes, dim_R J=2 and no later non-root period
   reduces that formal dimension.

5. For the original pair, far-field equality implies that the actual
   real phase space span_R{Re U_1,Im U_1} maps injectively into J and
   has real dimension two. Thus, when P is not identically zero,

       r-rank M<=1  =>  F_1 is not identical to F_2.       (S19)

   In particular (S19) excludes a pair whose complete root set is
   {n,m} and whose Gamma_(n,m) is nonzero, including the adjacent
   test K_n!=0. The rank condition is an additional exact geometric
   test. It is not asserted to follow from equal data, D0, or P!=0.

If P is identically zero, assertions 1--2 still hold, with D_j=0 at
every even j. There is no last root and assertions 3--5 about the
finite matrix do not apply. No rank, geometric nonvanishing, analytic
boundary, factorial derivative bound, hidden-fluid equality, extension
of the physical PDE through material, or general CB uniqueness is
asserted. All physical fields and complete sources belong to the
original own exteriors and the prescribed single unit plane.

## proof
# Complete third row and delayed elimination of origin constants

Stage11 author A, round02. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** No part of the new result below has a new fact_id.
The only accepted mathematical inputs are facts 49bf9327e2f93d1d and
5c672a0e2a039ba2, at their printed scopes. This is one whole candidate,
not a collection of asserted intermediate facts. Its standalone statement is
STATEMENT.md in this same directory. No external result or computation is a
premise. Sections 6--7 below include the full interval construction and the
explicit delayed stabilization proof; the preceding round is not a premise.

Classification: NEW_IDENTITY and NECESSARY_CONSTRAINT; a
SCOPED_PAIR_EXCLUSION follows under the explicit nonzero test below.
No unconditional general CB theorem is claimed.

## 1. Geometry, notation, and the accepted entrance

Let D1,D2 be nonempty bounded open subsets of R^3, with path-connected
material, connected complete compact embedded one-sided smooth boundaries
Gamma_j, and connected own exteriors G_j=R^3 minus closure(D_j).
Fix k>0 and a unit vector d before choosing either obstacle.
Let U_j=p+s_j be the actual sound-soft fields for the same
coefficient-one plane p(x)=exp(ik d dot x): they solve
(Delta+k^2)U_j=0 in G_j, vanish on the entire Gamma_j, and s_j
are outgoing. Their far fields use
s_j(R omega)=exp(ikR)F_j(omega)/(4pi R)+O(R^(-2)).
Let E be the unbounded component of G1 intersect G2.
Assume Gamma1 intersect Gamma2 intersect boundary(E) contains a smooth
embedded closed curve gamma with orthogonal material-to-fluid normals
nu1,nu2. Orient its arclength by T=gamma'=nu1 cross nu2 and set
e1=nu2, e2=nu1.
Use its arclength s modulo L, frame (T,e1,e2), real curvature functions
x(s),y(s), and nowhere-zero real twist tau(s):

  T'=x e1+y e2, e1'=-x T+tau e2, e2'=-y T-tau e1.

The original walls in the tube gamma(s)+X e1+Y e2 are

  wall 1: (X,Y)=(t,f1(s,t)),
  wall 2: (X,Y)=(-f2(s,t),t).

Write f_(i,r)=[t^r]f_i, with factorials included. Here r>=2,
a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3), and delta=b+f.
Every coefficient used below is an actual smooth periodic wall
coefficient. The third row uses all orders through nine.

Put psi(s)=integral_0^s delta/tau, assume psi(L)=0, and define

  w=exp(2 psi),
  h_j=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi),
  ell_j=h_j'/h_j,
  c_j=j(j+2)tau/(j+1),
  L_j u=c_j [u'-(h_j'/h_j)u]
       =j(j+2)/(j+1)[tau u'+(tau'/2+(j+1)delta)u].

Only positive even j occur in these transports. Thus h_j(0)=1,
h_j is positive periodic, and h_j/h_(j+2r)=w^r.
For a transverse degree j define H_j=Im(X+iY)^j and
C_j=Re(X+iY)^j; H_0=0.

Assume the accepted D0 layer of 49bf9327e2f93d1d. In this derivation
it can be defined without additional scalar notation by

  O_j^(1)=0 for every positive even j,                         (1)

where O_j^(1) is defined from the full first row in Section 3 below.
Together with the already stated nowhere-zero tau and psi(L)=0,
(1) is equivalent to the two scalar D0 equalities in that fact:
the formula in 5c672a0e2a039ba2 has a constant term plus a fixed
scalar divided by 2(j+1)(j+3), and two distinct positive even values
already force both scalars to vanish. We use its displayed
normalization, not only a zero set. Fact 49bf9327e2f93d1d supplies
the second period O_j^(2) and a real polynomial P, degree at most eight,
with

  O_j^(2)=j(j+5)/(j+4) * P(j)/[(j+1)(j+3)(j+5)].             (2)

In particular O_j^(2)=0 iff P(j)=0. P is assumed nonzero for the
elimination conclusion. Its identically-zero case is separated below.

The new algebra uses only finite jets of the conjugated field
W=(1-xX-yY)^(1/2)U. This real unit preserves both wall zeros.
Actual common-field jets enter this formal system only on the exposed
common-fluid sector, as in the accepted facts. No PDE is continued
through material, and no equality in hidden fluid is used.

## 2. Complete finite operators and both wall sums

Set rho=xX+yY, Kc=x^2+y^2, Jrot=-Y partial_X+X partial_Y,
D=partial_s-tau Jrot, beta=D rho, and Dbeta=D beta. The exact accepted
conjugated operator is

  Delta_perp + D((1-rho)^(-2)D) + k^2
      + Kc/[4(1-rho)^2] + Dbeta/[2(1-rho)^3]
      + 5 beta^2/[4(1-rho)^4].

Its transverse raising-degree a part, for every integer a>=0, is

  Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
      +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)Dbeta/4
      +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).        (3)

Terms with zero prefactors are omitted before powers are read.
Every derivative acts on the entire expression to its right.
In particular the two newly needed terms are

  Q5=6rho^5 D^2+30rho^4 beta D+(3/2)Kc rho^5
       +(15/2)rho^4 Dbeta+25rho^3 beta^2,
  Q6=7rho^6 D^2+42rho^5 beta D+(7/4)Kc rho^6
       +(21/2)rho^5 Dbeta+(175/4)rho^4 beta^2.

Together with (3) for a=0,...,4 these are all Q0--Q6.
Expansion of (1-rho)^(-2), (1-rho)^(-3), and (1-rho)^(-4)
proves (3) at all a; it is not extrapolated from numerical samples.

Fix a positive even origin n. A normalized degree n+j section is
represented on the unit transverse circle by the real array V_j:

  sum_q [c_(j,q) cos((n+q)theta)+s_(j,q) sin((n+q)theta)].

The actual section is h_n times its homogeneous extension of degree n+j.
For j=0 only q=0 occurs and V0=(0,1). For j=1 only q=1 occurs.
For j>=2 the offsets are 2-j,4-j,...,j. Missing entries are zero.
Coincident signed modes are added as polynomials; a zero sine is zero.
Define

  T_q(c,s)=(c'+ell_n c-tau(n+q)s,
            s'+ell_n s+tau(n+q)c).

Multiplication by uX+vY is the map M(u,v) taking (c,s) at q to

  q+1: ((u c-v s)/2,(v c+u s)/2),
  q-1: ((u c+v s)/2,(-v c+u s)/2).

Let xi1=x'-tau y, xi2=y'+tau x,
eta1=xi1'-tau xi2, eta2=xi2'+tau xi1.
The array operator Qhat_a is exactly (3) with
rho replaced by M(x,y), beta by M(xi1,xi2), Dbeta by M(eta1,eta2),
and D by T. The order in (3) is retained. In particular T^2 acts
on all old primitive functions, their coefficients, ell_n and tau.

Here are finite formulas for the two complete lower-wall shifts.
For j<k, 1<=h<=k-j, put

  D_(j,q,h)(n)=sum_(v=0)^h (-1)^(h-v)
       binom(n+(j+q)/2,v) binom((j-q)/2,h-v),
  A_(i,m,h)=sum_(a1+...+ah=m; each a_l>=1)
                          product_l f_(i,a_l+1).

Binomial coefficients have their falling-factorial meaning. Empty
composition sums are zero. Then

  U_(1,k)=sum_(j=0)^(k-1) sum_q sum_(h=1)^(k-j)
       A_(1,k-j,h) D_(j,q,h)
       [cos(h pi/2)c_(j,q)+sin(h pi/2)s_(j,q)],
  U_(2,k)=sum_(j=0)^(k-1) sum_q sum_(h=1)^(k-j)
       A_(2,k-j,h) D_(j,q,h)
       [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)].        (4)

The actual lower shifts are h_n U_(1,k) and sigma_n h_n U_(2,k),
where sigma_n=(-1)^(n/2). Formula (4), for every k<=8, includes
both walls through nine and every degree j<k.

At a stage with specified free even sine amplitudes, construct arrays
successively by

  G_j=-sum_(a=0)^(j-2) Qhat_a V_(j-2-a),
  (p^c_(j,q),p^s_(j,q))=(G^c_(j,q),G^s_(j,q))
                                  /[(j-q)(2n+j+q)]       (q<j),
  c_(j,j)=-U_(1,j)-sum_(q<j) p^c_(j,q),
  s_(j,j)=-sin(j pi/2)
                 [U_(2,j)+sum_(q<j)sin(q pi/2)p^s_(j,q)]  (j odd).   (5)

For j=1 the source and particular lists are empty. Even s_(j,j)
are prescribed in the next section. The allowed particular offsets
are 2-j,...,j-2. All denominators in (5) are positive for n>=2.
These are not angular truncations: these are the complete polynomials
at the specified transverse degree.

For verification, a mode at relative degree j and offset q has complex
exponents A=n+(j+q)/2, B=(j-q)/2. Its Laplacian inverse multiplier is
4AB=(j-q)(2n+j+q). At wall 1 its factor is
(1+iu)^A(1-iu)^B; at wall 2 the factor has the extra multiplier
sigma_n i^q. Expanding in u=f_i/t proves (4).
The two ray values prove (5). Both exponents are nonnegative, including
the coincident/negative-frequency tags when n=2.

## 3. The three passes, with the complete old forced functions

The following three finite passes define every lower term before the
new period is stated. Rebuilding a section always means recomputing
both its source and all lower-wall shifts by (3)--(5).

Pass 1: construct V0,...,V3 with s_(2,2)=0, and set

  G4=-Qhat0 V2-Qhat1 V1-Qhat2 V0,
  E_n^(1)=U_(1,4)-U_(2,4)
           +G_(4,-2)^c/[6(n+1)]+G_(4,2)^c/[2(n+3)],
  O_n^(1)=(n+3)/(n+2) integral_0^L (w/tau) E_n^(1).       (6)

The whole forced degree n+2 coefficient is

  z_n(C)=h_(n+2)[C-(n+3)/(n+2)
                         integral_0^s (w/tau)E_n^(1)].     (7)

Accepted 5c gives E_n^(1)=n F_n, where its complete local F_n
is the one in its proof, not a primitive reconstructed from its period.
Thus (7) is exactly the accepted z_n=h_n Z_n(C) of 49bf, including
the I0, IR, DeltaLambda and DeltaV terms. Formula (6) is also an
independent finite prescription for all those lower/source terms.
On D0 (7) is periodic for every real constant C.

Pass 2: rebuild V0,...,V5 with

  s_(2,2)=z_n(C)/h_n, s_(4,4)=0,

and set

  G6=-Qhat0 V4-Qhat1 V3-Qhat2 V2-Qhat3 V1-Qhat4 V0,
  E_n^(2)(C)=U_(1,6)+U_(2,6)
       +G_(6,-4)^c/[10(n+1)]+G_(6,0)^c/[6(n+3)]
       +G_(6,4)^c/[2(n+5)],
  O_n^(2)(C)=(n+5)/(n+4) integral_0^L (w^2/tau)E_n^(2)(C). (8)

These are exactly E_n(C) and Theta_n(C) of accepted 49bf.
On D0 the period is independent of C. Assume henceforth P(n)=0,
so it is zero. The complete next forced function is

  y_n(C,C4)=h_(n+4)[C4-(n+5)/(n+4)
                        integral_0^s (w^2/tau)E_n^(2)(C)]. (9)

It is smooth periodic for all constants C,C4.

Pass 3: rebuild V0,...,V7 with

  s_(2,2)=z_n(C)/h_n, s_(4,4)=y_n(C,C4)/h_n, s_(6,6)=0. (10)

In particular the entire V5 is recomputed after (9), and V6,V7
contain every forced descendant of both z_n and y_n. Their derivatives
are not replaced by homogeneous transports. The final source and scalar
are

  G8=-Qhat0 V6-Qhat1 V5-Qhat2 V4-Qhat3 V3
                        -Qhat4 V2-Qhat5 V1-Qhat6 V0,
  E_n^(3)(C,C4)=U_(1,8)-U_(2,8)
       +G_(8,-6)^c/[14(n+1)]+G_(8,-2)^c/[10(n+3)]
       +G_(8,2)^c/[6(n+5)]+G_(8,6)^c/[2(n+7)].           (11)

All symbols on the right of (11) are determined by finite scalar
operations in (3)--(10), derivatives and the explicit primitives
(7),(9). There is no unspecified remainder or unresolved function.
Define

  O_n^(3)(C,C4)=(n+7)/(n+6)
                        integral_0^L (w^3/tau)E_n^(3)(C,C4). (12)

## 4. Exact residual, transport, and both constant responses

For even r and any homogeneous polynomial Q of degree r,
integration by parts on the quadrant gives

  integral_0^(pi/2) sin(r theta)Delta_perp Q
                  =r[Q(1,0)-sigma_r Q(0,1)].

The cosine projection for m of the same parity, |m|<=r-2, is
2r/(r^2-m^2) when r-m is 2 modulo 4, and zero when r-m is
0 modulo 4. All sine projections are zero. For r=n+8 this selects
q=-6,-2,2,6, with exactly the four coefficients in (11) after
division by r. Since sigma_(n+8)=sigma_n, the wall sign is a
difference. This proves that the complete raw residual is

  R_n^(3)=(n+8)h_n E_n^(3).                              (13)

This compatibility is sufficient for the two polynomial ray values
as well: the inverse in (5) fixes the particular, the cosine harmonic
fixes the first ray, and the displayed identity fixes the second.
There remains a free sine harmonic.

Add v_n(s)H_(n+6) to the degree n+6 section. Its whole degree n+7
response is

  -(n+6)v_n[a C_(n+7)+e H_(n+7)].

The only new final PDE source is -Q0(v_n H_(n+6)).
For general even j the cosine coefficient of -Q0(v H_j) is
j(2tau v'+tau'v). Its projection at degree j+2 multiplies by
(j+2)/[2(j+1)]. The combined two wall shifts contribute
j(j+2)delta v; the terms quadratic in a,e cancel between the walls.
Their sum is L_j v, with exactly the coefficient c_j of Section 1.
Thus the complete third transport, including the odd response, is

  L_(n+6)v_n+(n+8)h_n E_n^(3)=0.                         (14)

Its full solution is

  v_n=h_(n+6)[C6-(n+7)/(n+6)
                       integral_0^s (w^3/tau)E_n^(3)].

It is periodic iff (12) vanishes; C6 remains arbitrary at this row.
The factor in (12) follows from division of (13) by
c_(n+6)h_(n+6). It is not chosen to fit a proposed variation.

Now change C to C+eta, keeping C4 fixed. Set m=n+2.
The difference begins with eta h_m H_m and its complete odd response
-eta m h_m[a C_(m+1)+e H_(m+1)]. Before restoring y_n, the
degree m+2 sine coordinate is zero. The common transverse inverse
and the first ray fix its particular and cosine harmonic, and odd
uniqueness fixes degree m+3. Therefore the entire Pass-2 difference
is the first-row chain for origin m. Pointwise,

  Delta_C E_n^(2)=eta w^(-1) E_m^(1).                    (15)

This is a raw-residual identity, not just the already accepted zero
period. Substitution into (9), with zero difference of initial C4,
gives

  Delta_C y_n
    =-eta h_(m+2)(m+3)/(m+2) integral_0^s(w/tau)E_m^(1)
    =eta z_m(0).                                        (16)

Consequently the Pass-3 differences in degrees m,...,m+5 are,
respectively, eta times the complete second-row sections for origin m:
its leading section, first odd response, second section INCLUDING
z_m(0), third section INCLUDING its response, fourth section with
free sine coordinate zero, and its full fifth section.
This follows successively from the identical sources, the same
harmonic-free inverse, both ray values, and the stated even coordinate.
No old function has been deleted. In particular

  Delta_C E_n^(3)=eta w^(-1)E_(n+2)^(2)(0).              (17)

For a change C4 to C4+eta, the difference starts at m=n+4
as eta h_m H_m. Degrees m+1,m+2,m+3 are precisely its
complete first-row chain, since the degree n+6 free sine is zero.
The same reasoning gives

  Delta_C4 E_n^(3)=eta w^(-2)E_(n+4)^(1).                (18)

Multiplying (17),(18) by the weight in (12) proves the exact laws

  O_n^(3)(C+eta,C4)-O_n^(3)(C,C4)=eta O_(n+2)^(2),
  O_n^(3)(C,C4+eta)-O_n^(3)(C,C4)=eta O_(n+4)^(1)=0.   (19)

For the first line, (n+7)/(n+6)=(m+5)/(m+4) at m=n+2;
for the second it equals (m+3)/(m+2) at m=n+4.
Equivalently both shifted raw residuals have the same denominator
c_(n+6)h_(n+6). There is no missing normalization ratio.

A different legal periodic particular changes the representation by
a periodic sine harmonic together with its entire odd response.
At the last free degree its raw change is L_(n+6)chi, whose
normalized period is integral(chi/h_(n+6))'=0. At the two earlier
degrees it changes the constants or their forced representatives,
which are covered by (15)--(19). On the adjacent-root layer these
periods are unchanged. The canonical formulas above avoid any
representative ambiguity when computing the test.

## 5. The actual adjacent-root test and its limitation

Suppose P(n)=P(n+2)=0. On D0, (19) proves that

  K_n := O_n^(3)(0,0)                                   (20)

is independent of both old constants. Every actual real projection
whose first degree is n must satisfy K_n=0, because its actual
periodic degree n+6 coefficient solves (14).
All its lower sections are described by (7),(9) for some C,C4,
after dividing by its nonzero real leading scalar. This division
normalizes a necessary calculation, not the physical incident wave.

Thus the fully specified finite condition K_n!=0 deletes origin n.
If the entire positive even root set of P is exactly {n,n+2},
an original equal-data pair is impossible: the accepted actual-field
entrance requires two distinct finite real origins, and (2) forces both
to be in this set. Eliminating n leaves at most one.
With additional roots (20) only deletes this particular lower origin;
it does not by itself exclude the pair.

The first unpaid arrow for an unconditional result is

  D0 and the two root equations  --->  K_n!=0.

No argument here pays that arrow.

For a transparent geometric form define

  J9=integral_0^L(w^3/tau)(f_(1,9)-f_(2,9)),
  B_n^(3)=integral_0^L(w^3/tau)
       [E_n^(3)(0,0)|_(f_(1,9)=f_(2,9)=0)]/n.

The restriction means extraction of lower-jet terms from (11), not
altering the given obstacles. The exact formula is

  K_n = n(n+7)/(n+6) [J9+B_n^(3)].                       (21)

Only the first displacement of h_n H_n contains a ninth coefficient;
the derivatives at both normalized rays equal n. The final wall
difference in (11) therefore gives n(f_(1,9)-f_(2,9)).
Everything else, including both full old primitives, is in B_n^(3).

The complete eighth-wall part of B_n^(3) is

  6 integral_0^L(w^3/tau)
                    [e f_(1,8)+a f_(2,8)].              (22)

Indeed those coefficients enter degree n+7 as
n h_n[-f_(1,8)C_(n+7)+f_(2,8)H_(n+7)].
Its final quadratic shifts give
n(n+7)[e f_(1,8)+a f_(2,8)] after division by h_n.
The first shifts of the complete degree n+1 section give
-n(n+1)[e f_(1,8)+a f_(2,8)].
All other candidate eighth-wall contributions vanish because the
second derivative of H_n at each ray is zero. Neither the final
bulk source nor either old primitive contains an eighth coefficient.
Subtracting the two displayed contributions gives (22).

Equations (3)--(12), not the top coefficient by itself, define
the finite test. We make no assertion that (21) is nonzero for the
given pair, or that a geometric perturbation preserves equal data.

If P(n)=0 but P(n+2)!=0, (19) instead says exactly

  O_n^(3)(C,C4)=K_n+C O_(n+2)^(2).

Here the third row fixes the older constant
C=-K_n/O_(n+2)^(2), for every C4. It does not delete origin n.

## 6. Exact recursion between nonadjacent origins

This section describes the all-degree algebra that the complete third
row reveals. It constructs the required constraints; finite dimension
alone is not used to assert a matrix or its computability.

Use the unnormalized complex variables zeta=X+iY, zetabar=X-iY.
For a homogeneous source F=sum F_ab zeta^a zetabar^b, define

  I(F)=sum F_ab zeta^(a+1)zetabar^(b+1)/[4(a+1)(b+1)].   (23)

This is a real, harmonic-free right inverse of Delta_perp when F is
real. It is identical to (5) on the actual polynomials, including
coincident tags. Start with W0=W1=0.
Given lower sections, at degree d define

  F_d=-sum_(a=0)^(d-2) Q_a W_(d-2-a),
  S_(i,d)=[t^d]sum_(l<d)W_l(t v_i+f_i(t)w_i),
  W_d^0=I(F_d)+[-S_(1,d)-I(F_d)(v1)]C_d,

where v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0).
At odd d add the unique H_d coefficient making the second ray
equal -S_(2,d). At even d the compatibility is

  R_d=integral_0^(pi/2)sin(d theta)F_d
                             +d(S_(1,d)-sigma_d S_(2,d))=0. (24)

It is necessary and sufficient, and a free function B_d(s)H_d
remains. To determine that function, construct the full next odd
section as a function of B_d and form (24) at degree d+2.
Let R_(d+2)^0 denote that raw residual with B_d=0.
The proof of (14), valid at every even d, gives exactly

  L_d B_d+R_(d+2)^0=0,
  Pi_d=integral_0^L R_(d+2)^0/(c_d h_d),
  B_d=h_d[b_d-integral_0^s R_(d+2)^0/(c_d h_d)].          (25)

The constant b_d is retained. The entire function in (25), with all
its derivatives and both complete odd-wall responses, is propagated.
When all lower sections are periodic, its forcing is periodic, and
(25) is smooth periodic precisely when Pi_d=0.
For d=2 its forcing vanishes; for d=4 its period vanishes by D0.

Here is the precise scheduling of this construction. With W0=W1=0, at an
even degree d suppose all sections through d-1 have been constructed. Form
W_d^0 by (23) and the first-ray correction. Its second-ray condition was
the equation solved for B_(d-2) in the preceding even step (at d=2 both
ray values are zero). Temporarily append B_d H_d, solve the next odd
degree uniquely, and form the degree d+2 raw residual. Its dependence on
B_d is exactly L_d B_d. Define B_d by (25), using a new real scalar b_d,
and rebuild both W_d and W_(d+1) with this entire B_d. This finishes the
even step. The degree d+2 polynomial need not yet be built: its compatibility
has just been paid pointwise by the equation for B_d. This schedule defines
one and only one interval tower for each full sequence (b_2,b_4,...).
Each W_l depends only on b_i with i<=l and i even, and if l is odd the
bound improves to i<=l-1. Only finitely many constants enter each section.
All equations are linear in those constants. At d=2 the forcing is zero,
so B2=h2 b2. The degree 2 and 3 polynomials are valid also at this lowest
index; no transport with index zero and no division by zero is involved.

For an entirely specified matrix implementation, perform these primitives
on the marked interval [0,L] before imposing their scalar period equations.
This gives linear functions of all the currently present constants even
off the eventual constraint subspace. All pointwise PDE and wall equations
hold there, but periodicity is not claimed off that subspace. Retain each
root equation as a row rather than using it to choose noncanonical
extensions of later functionals. Once all preceding period equations
hold, all lower functions and their derivatives are periodic. The
forcing in the next (25) is then periodic, so Pi_d=0 gives not only
matching endpoint values but a smooth periodic solution, by its
first-order equation. This supplies the induction justifying the
interval implementation.

For even j>=2, the row Pi_(j+4), whose terminal degree is j+6,
has the following delayed triangular form on the parameter space
satisfying all preceding periods:

  Pi_(j+4)=O_j^(2)b_j+Lambda_j(b_2,b_4,...,b_(j-2)).     (26)

Here Lambda_j is the explicitly computed real linear functional
obtained by (23)--(25); it uses only finitely many Q_a, original wall
jets, derivatives, primitives and integrals. Equation (26) is not
being used to define a rank or assume independence.
With the interval implementation this is also an identity before
imposing the previous scalar constraints; periodicity is invoked only
when interpreting its vanishing as a periodic solvability condition.

Proof of (26): all equations and wall substitutions are linear in
the field coefficients. The period can involve constants only
through b_(j+2), because the degree j+4 free function is precisely
the unknown in (25). Changing b_(j+2) starts the origin j+2
first-row chain, with zero value of the next free sine coordinate.
Its normalized period change is O_(j+2)^(1)=0.
Changing b_j starts the origin j second-row chain. Its complete
degree j+2 forced response is z_j(0), as in (16);
the current degree j+4 free sine is omitted in the raw forcing.
Thus its exact normalized period change is O_j^(2).
Changing a b_i with i<j can have longer forced descendants, all
of which remain in Lambda_j. There are no other constants.
This proves (26), including its diagonal normalization.

Now process j=2,4,6,..., in order, maintaining a linear family
of lower states and the last unresolved constants. At every step (the two
startup periods Pi2 and Pi4 are already zero):

* If P(j)!=0, substitute
  b_j=-Lambda_j/O_j^(2) in ALL previously constructed sections
  and primitives. This imposes this period without imposing a
  new restriction on older parameters.
* If P(j)=0, retain b_j as an origin parameter, and impose the
  genuine compatibility Lambda_j=0 on the older parameters.
* Having imposed the period, use the complete periodic primitive
  (25) for degree j+4, retaining its new homogeneous constant.

At the end of the step indexed by j, b_j has been assigned either its
unique non-root expression in earlier parameters or its retained root
parameter. The other constants still pending in the constructed rows
are b_(j+2) and b_(j+4). They are not assigned zero. Period Pi_(j+4)
does not depend on them: its b_(j+2) coefficient is the first period,
zero on D0, and it is independent of its own b_(j+4). They will be dealt
with at the later steps with indices j+2 and j+4. The current assignment
to b_j is substituted into all of its already constructed descendants.

Substitution never deletes a forced inverse or a resonant constant.
It also does not disturb an earlier constraint: a constant starting
at j has no earlier raw contribution except its homogeneous leading
transport and the zero first period on D0. This is the exact
elimination recursion requested for arbitrary gaps.

For two consecutive surviving roots n<m, with no root between,
start with a unit origin n and carry every non-root elimination
at j=n+2,...,m-2. At the root j=m, the computed functional
Lambda_m on this reduced chain is a scalar Gamma_(n,m) times
its leading coefficient, plus terms from any still earlier roots.
When n is the first root there are no such earlier terms.
For m=n+2 no intermediate elimination occurs and

  Gamma_(n,n+2)=K_n.                                    (27)

For nonadjacent roots the replacements at all intermediate j are
essential: setting the intervening constants to zero changes
Gamma_(n,m) and is not allowed.

There is also a finite scalar path formula for that elimination.
For each even i, construct on [0,L] the column with b_i=1 and every
other constant zero, by (23)--(25), without imposing periodicity.
This is permitted only as a computational column; it is not declared
an actual or periodic solution. Let A_(j,i) for i<j be its value
of Pi_(j+4), and let D_j=O_j^(2). All these numbers are specified
by the finite rules (23)--(25) through degree j+6.
Equivalently A_(j,i) is minus the endpoint change of B_(j+4)/h_(j+4)
in that column. Linearity makes (26) equal

  D_j b_j+sum_(i<j)A_(j,i)b_i=0.                        (28)

Assume n<m are the only roots in [n,m], and all earlier parameters
are zero. For every intermediate even j define

  t_n=1,
  t_j=-D_j^(-1)sum_(n<=i<j)A_(j,i)t_i,
  Gamma_(n,m)=sum_(n<=i<m)A_(m,i)t_i.                    (29)

All intermediate D_j are nonzero; no resonant denominator is inverted.
Substitution in (29), or induction on m-n, gives the explicit expression

  Gamma_(n,m)=A_(m,n)
    +sum_(ell=1)^((m-n)/2-1) (-1)^ell
       sum_(n<j1<...<jell<m; all indices even)
       A_(m,jell) product_(v=1)^ell A_(j_v,j_(v-1))
                          /product_(v=1)^ell D_(j_v),   (30)

where j_0=n.

For ell=1 the numerator is A_(m,j1)A_(j1,n).
Each substitution contributes one factor -1/D_j, and the order
of intermediate indices is strictly increasing, which proves (30)
and its finite endpoint. For example,

  Gamma_(n,n+4)=A_(n+4,n)
     -A_(n+4,n+2)K_n/O_(n+2)^(2).

The coefficient A_(n+4,n+2) here is computed by the full interval
third-row chain for origin n+2. It need NOT be a periodic admissible
origin because P(n+2)!=0; using it as a homogeneous periodic mode
would be wrong. Its complete nonperiodic forced column is exactly
what cancels against the other column after the preceding constraint
has been imposed. This is why dropping intermediate forced functions
cannot reproduce the correct nonadjacent compatibility.

## 7. What the recursion does and does not settle

Suppose P is nonzero and its positive even roots are
n1<...<nr, with r>=1. If there are no such roots, (26) inductively
forces every b_j to vanish, so J is zero. For r>=1,
recursion (23)--(26) gives finitely many homogeneous
linear constraints on the retained constants lambda_a=b_(n_a).
At a root only earlier root parameters can occur; the first row is
zero. Let M be the resulting r by r strictly lower triangular
coefficient matrix in this canonical normalization, with zero rows
retained. It is computed by performing the displayed recursion only
through the last root's terminal degree nr+6. This is a constructive
claim from the raw equations, not from a dimension bound.

For completeness define J to be the real vector space of all
coefficient towers W=sum_(d>=0)W_d, where W_d is a real homogeneous
polynomial of degree d in X,Y with smooth L-periodic coefficients,
and the complete operator equation of Section 2 and both complete
original wall substitutions hold coefficient by coefficient.
Convergence and physical realizability are not part of this definition.
The recursion identifies this entire REAL FORMAL tower space with
ker M. We give both directions and the delayed stabilization in detail.

First, any tower in J has W0=W1=0: the degree zero wall value is W0,
and a linear harmonic polynomial with zero values on both coordinate
axes is zero. At every later degree its polynomial has the same
harmonic-free particular (23) and the same first-ray cosine coefficient.
At an odd degree its sine coefficient is forced. At an even degree its
sine coefficient B_d solves (25), so b_d=B_d(0), because h_d(0)=1 and
the primitive is based at zero. Induction over the even degree identifies
its entire interval tower with the construction. Its periodicity gives
every Pi_d=0, and hence every equation (28). Solving the non-root equations
shows that its vector (b_(n1),...,b_(nr)) lies in ker M and determines all
remaining constants.

Conversely fix one real vector lambda in ker M. Process the constants in
increasing even order. At a root n_a put b_(n_a)=lambda_a. At every non-root
j put b_j=-sum_(i<j)A_(j,i)b_i/D_j. At roots the corresponding sum is zero
by the defining row of M, including every intervening non-root substitution.
After the last root there are no zero D_j, so this recursion defines one
full infinite scalar sequence without a new condition on lambda. For the
empty-root case the same recursion starts at b2=0 and gives b_j=0 for
every j; it defines exactly the zero tower.

Apply the interval construction to this scalar sequence. The first period
Pi2 is zero. Pi4=b2 O_2^(1)=0 by D0. For every even d>=6, write j=d-4.
Equation (28), which was just enforced, gives Pi_d=0. We now prove smooth
periodicity of every coefficient rather than assuming it from endpoint
values alone. Suppose the sections through degree d-1 are smooth periodic.
The degree-d particular and the degree-(d+1) section with B_d=0 are finite
derivatives and polynomial operations on these lower sections and the
periodic geometric coefficients, so they and R_(d+2)^0 are smooth periodic.
The function g_d=R_(d+2)^0/(c_d h_d) is therefore smooth periodic. Its
primitive has period zero exactly when Pi_d=0. In that case its values
at 0 and L match; all derivatives of order at least one match because
they are derivatives of g_d. Multiplying by the smooth periodic h_d
proves that B_d and all its derivatives match. Rebuilding W_d and its
complete odd response then proves smooth periodicity through d+1. This
induction starts with the explicitly periodic B2=b2 h2. It proves that
the constructed tower lies in J and satisfies both entire wall series
and the entire PDE coefficient by coefficient.

The same construction can be carried out using finite lists without
implicitly fixing a future constant. At the step indexed by j, terminal
degree j+6, the constant b_j is determined before any coefficient involving
it is declared stabilized. The two most recent constants b_(j+2),b_(j+4)
remain pending. A section of degree at most j+1 uses no later constant;
after all assignments through j it is therefore stabilized. Future
substitutions change only sections of degree at least j+2. For any desired
cutoff N, processing all even j<=N fixes every constant that enters the
sections of degree at most N, with the last required terminal degree at
most N+6. If lambda is a fixed point of ker M, later root restrictions
are already satisfied and do not alter its coordinates. The stabilized
lists for successive cutoffs agree on their common degrees. Their
coefficientwise inverse limit is exactly the interval tower just proved
periodic. No bound as N tends to infinity and no analytic convergence
is used. If all root parameters vanish the scalar recursion and then
the polynomial recursion give zero at every degree, proving injectivity.

Thus this candidate gives dim_R J=r-rank M, where J denotes the
space of formal towers satisfying the exact full equations.
It does NOT prove rank M>=r-1. Its finite data need not be low order:
the last root may be large, and the recurrence then uses all wall
jets and Q_a needed up to degree nr+6. No finite angular truncation
or effective decision procedure for arbitrary black-box smooth
functions is claimed.

In particular, if the only roots are n<m, the single possibly
nonzero matrix entry is Gamma_(n,m). Nonzero Gamma removes n
and leaves at most one formal origin, excluding the actual two-phase
image. If Gamma=0, the full formal space has dimension two.
In that case continuing to append higher necessary jet rows cannot
reduce it: every later row pays for its own non-root constant.
An exclusion would require information about actual-field
realizability, convergence, global source, or another independent
geometric/physical constraint.

When P is identically zero, division in the non-root branch is
never available and there is no last root. The finite stopping and
kernel conclusion of this section do not apply. The third-row
formulas and constant laws remain valid on D0, but they do not
supply a finite rank bound for this separate branch.

The original-pair implication furnished by this candidate is exactly

  actual equal-data pair
    -> accepted two independent real common-field jets
    -> both lie in the full formal kernel just constructed
    -> contradiction IF the computed kernel has dimension <=1.

The last inequality is a geometric test, not an automatic consequence
of two-wall scattering or of P being nonzero. General CB, N, other
angles, twist-zero configurations and the unrestricted D0 branch
remain open.

exec
/bin/bash -lc 'cat ../fact_graph/facts/e134fee5ad2d6fa8.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/2c98210dc59fde04.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

The orthonormal frame satisfies
\[
 t'=\kappa_1\nu_1+\kappa_2\nu_2,\quad
 \nu_1'=-\kappa_1t+\tau\nu_2,\quad
 \nu_2'=-\kappa_2t-\tau\nu_1.
\]
Put \(h=1-\kappa_1x-\kappa_2y\), \(r^2=x^2+y^2\), and
\(A=x\partial_y-y\partial_x\). Then
\(X_s=ht+\tau(x\nu_2-y\nu_1)\), \(X_x=\nu_1\),
\(X_y=\nu_2\), and the volume density is \(h\). Directly using
\(h^{-1}\partial_i(hg^{ij}\partial_j)\) gives
\[
 \Delta=\Delta_{x,y}-\frac{\kappa_1\partial_x+\kappa_2\partial_y}{h}
       +\frac1h(\partial_s-\tau A)\frac1h(\partial_s-\tau A).
\tag{4}
\]
For example, the inverse metric has
\(g^{ss}=h^{-2}\), \(g^{sx}=\tau y h^{-2}\),
\(g^{sy}=-\tau xh^{-2}\); its normal block is the identity plus the
corresponding rank-one block. This verifies both the sign and placement of
the two factors in (4).

For \(j\geq0\), write
\(H_j=\operatorname{Im}(x+iy)^j\) and
\(C_j=\operatorname{Re}(x+iy)^j\).
The lowest equation is \(\Delta_{x,y}P_m=0\). Its two boundary values on
the coordinate axes vanish. A homogeneous harmonic polynomial is a linear
combination of \(C_m,H_m\); the value at \(y=0\) kills \(C_m\), and the
value at \(x=0\) requires \(m\) even. Degrees zero and one cannot survive.
Thus \(m\geq2\) is even and \(P_m=aH_m\), with a smooth periodic complex
coefficient \(a\) not identically zero. This conclusion holds even at zeros
of \(a\).

At normal degree \(m-1\), (4) gives
\[
 \Delta_{x,y}P_{m+1}
 =am(\kappa_1H_{m-1}+\kappa_2C_{m-1}).
\]
Since \(\Delta(r^2H_{m-1})=4mH_{m-1}\), and likewise for \(C_{m-1}\),
the two wall substitutions determine the harmonic correction uniquely:
\[
 \begin{split}
 P_{m+1}=a\big[&\tfrac14r^2(\kappa_1H_{m-1}+\kappa_2C_{m-1})\\
 &-(m\alpha_2/2+\kappa_2/4)C_{m+1}
 +(m\alpha_1/2+\kappa_1/4)H_{m+1}\big].
 \end{split}
\tag{5}
\]
To check the values, set \(\epsilon=(-1)^{m/2}\). Substitution in the first
wall requires \(P_{m+1}(0,1)=am\epsilon\alpha_1/2\); the second requires
\(P_{m+1}(1,0)=-am\alpha_2/2\). Equation (5) has exactly those values.
Because \(m+1\) is odd, these two values fix both harmonic coefficients.

## 3. The first resonant compatibility equation

The equation at degree \(m\) is
\[
 \begin{split}
 \Delta_{x,y}P_{m+2}={}&
 (\kappa_1\partial_x+\kappa_2\partial_y)P_{m+1}
 +(\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\\
 &-(\partial_s-\tau A)^2P_m-k^2P_m.
 \end{split}
\tag{6}
\]
Terms containing \(h-1\) in the longitudinal part have degree at least
\(m+1\), hence do not enter (6). The longitudinal contribution is
\[
 -(a''-m^2\tau^2a+k^2a)H_m
       +m(2\tau a'+\tau'a)C_m.
\tag{7}
\]
The right side of (6) is a linear combination of
\(H_m,C_m,r^2H_{m-2},r^2C_{m-2}\). Its \(C_m\) coefficient is
\[
 c_m=\frac{am(m+1)}2(\alpha_1\kappa_2-\alpha_2\kappa_1)
       +m(2\tau a'+\tau'a).
\tag{8}
\]
Here are the cancellations in (8). The \(r^2\) term in (5) contributes zero
to \(C_m\), because
\(\partial_y(r^2H_{m-1})=-C_m+mr^2C_{m-2}\) and
\(\partial_x(r^2C_{m-1})=C_m+mr^2C_{m-2}\). The harmonic terms in (5)
give the first term of (8). The two cross terms in
\((\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\)
cancel in \(C_m\), using
\(xC_{m-1}=(C_m+r^2C_{m-2})/2\) and
\(yH_{m-1}=(-C_m+r^2C_{m-2})/2\).

Write \(b_x=P_{m+2}(1,0)\), \(b_y=P_{m+2}(0,1)\). The degree
\(m+2\) wall substitutions give
\[
 \begin{split}
 b_x&=-am\beta_2/6-am\alpha_2[\kappa_1+(m+1)\alpha_1]/4,\\
 b_y&=am\epsilon\beta_1/6
       +am\epsilon\alpha_1[\kappa_2+(m+1)\alpha_2]/4.
 \end{split}
\tag{9}
\]
For instance, differentiation of (5) gives
\(\partial_yP_{m+1}(1,0)=am[\kappa_1+(m+1)\alpha_1]/2\) and
\(\partial_xP_{m+1}(0,1)=-am\epsilon[\kappa_2+(m+1)\alpha_2]/2\).
The second normal derivative of \(H_m\) on the relevant axis is zero,
so no quadratic graph-substitution term has been omitted at this degree.
Consequently
\[
 b_x+\epsilon b_y
 =am\left[\frac{\beta_1-\beta_2}{6}
             +\frac{\alpha_1\kappa_2-\alpha_2\kappa_1}{4}\right].
\tag{10}
\]

Set \(n=m+2\), and restrict (6) to the unit normal circle. If \(P(\theta)\)
is that restriction of \(P_{m+2}\), its angular equation is
\(P''+n^2P=F(\theta)\). Multiplication by \(\sin(n\theta)\) and integration
over \([0,\pi/2]\) yields
\[
 \int_0^{\pi/2}\sin(n\theta)F(\theta)\,d\theta
       =n(b_x+\epsilon b_y).
\]
The integrals against \(\sin(m\theta)\), \(\sin((m-2)\theta)\), and
\(\cos((m-2)\theta)\) vanish. The latter statement also holds for \(m=2\).
The one remaining integral is
\[
 \int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)\,d\theta
       =\frac{m+2}{2(m+1)}.
\]
Thus \(b_x+\epsilon b_y=c_m/[2(m+1)]\). Comparing (8) and (10) cancels
the curvature term and gives (3). This is a necessary condition for each
actual smooth jet, not a sufficient criterion for realizing prescribed jets.

## 4. Closed-loop, torsion-zero, and phase consequences

When \(\tau\ne0\), equation (3) is an ordinary scalar equation with smooth
real coefficients. Its complete solution is
\[
 a(s)=a(0)\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}
       \exp\left(\frac{m+1}{6}\int_0^s
                     \frac{\beta_1-\beta_2}{\tau}\,dt\right).
\tag{11}
\]
The choice of initial point can be made where \(a\ne0\). This formula
then proves nonvanishing everywhere, hence constant transverse order, without
assuming it in advance. Periodicity gives (2), since the exponent in (11) is
real. The positive real multiplier gives constant complex phase.

Choose a constant phase \(\vartheta\) so that
\(e^{-i\vartheta}a(s)>0\) for every \(s\). The common jets of
\(\operatorname{Im}(e^{-i\vartheta}U_j)\) vanish through degree \(m\).
This real solution cannot vanish on an open subset of its connected own
exterior: unique continuation would make it zero everywhere, whereas at
\(x=rd\) it equals \(\sin(kr-\vartheta)+O(1/r)\). The same statement holds
for every nontrivial real combination of the two components. Section 5
therefore gives a finite normal order \(n>m\). Repeating Sections 2--3 for
this real solution makes \(n\) even and its leading amplitude a real nonzero
solution of (3), with \(n\) in place of \(m\). Equation (11) again makes
that order constant on the loop. No extra physical illumination was used;
these are components of the one given field.

The original complete normal sources also record the condition. In the wall
coordinates (1), their first nonzero coefficients are
\[
 q_1(s,y)=-m(-1)^{m/2}a(s)y^{m-1}+O(y^m),\qquad
 q_2(s,x)=ma(s)x^{m-1}+O(x^m).
\tag{12}
\]
The unit normal differs from the relevant frame normal by \(O(|x|+|y|)\),
which only changes higher terms. Thus (3) is a restriction on the actual
source coefficients, including their complex phase.

The derivation of (3) itself did not divide by \(\tau\). It also applies on
any open interval of the curve: choose the least normal Taylor degree which
is not identically zero on that interval, and repeat Sections 2--3 verbatim.
This justifies the next two cases without assuming a constant order near a
zero of \(\tau\).

Suppose \(\tau(s_0)=0\) and \(\tau'(s_0)\ne0\). Choose a sufficiently small
interval around \(s_0\) with no other twist zero, and choose its least
nonzero normal degree \(m\). Write \(t=s-s_0\) and
\(\delta=\beta_1-\beta_2\). On the two punctured halves, equation (3) is
\[
 a'=\left[\frac{\lambda}{t}+c(t)\right]a,
 \qquad
 \lambda=\frac{(m+1)\delta(s_0)}{6\tau'(s_0)}-\frac12,
\tag{14}
\]
where \(c\) is smooth across zero. To see this smoothness, write
\(\tau=tb(t)\) with smooth nonzero \(b\); subtract the residue \(\lambda\)
from the smooth numerator before dividing by \(t\).
The solutions on the punctured halves are
\(a(t)=C_\pm |t|^\lambda e^{\int_0^t c(r)dr}\).
At least one \(C_\pm\) is nonzero. Smoothness at zero then requires
\(\lambda=\ell\) to be a nonnegative integer: negative exponents are
unbounded and nonintegral nonnegative exponents fail smoothness at a finite
derivative. The \(\ell\)-th derivative also forces the constants on both
sides to match with the sign of \(t^\ell\); in particular no nonzero smooth
solution can be flat on one half and nonzero on the other. Solving (14) for
\(\delta(s_0)/(3\tau'(s_0))\) gives (13).

If \(\tau\equiv0\) on an open arc and \(\delta\ne0\) at one point, shrink
to an interval on which \(\delta\ne0\). Its least nonzero coefficient
would satisfy \((m+1)\delta a=0\), which is impossible. Thus \(\delta=0\)
on that arc. Existence of a least nonzero normal degree on every interval
again follows from Section 5.

## 5. Finite boundary order needed by the application

This section reproduces the substance of R007/R033's finite-order argument,
as an internal proof obligation rather than a citation to an unverified fact.
It proves: a nonzero real Helmholtz solution, smooth to and zero on a smooth
one-sided boundary, has some nonzero finite jet at every boundary point.

First let \(v\) be harmonic in \(\Omega=\{z_n>f(z')\}\), smooth to and zero
on the graph, near the origin, with \(f(0)=Df(0)=0\),
\(\|D^2f\|\le M\). Suppose \(v\) is nonzero in every interior open set.
For a fixed interior center \(y\), radius \(s\), \(Z=z-y\), and
\(w=s^2-|Z|^2\), integrate over \(\Omega\cap B_s(y)\) and set
\[
 H_y=\int v^2w,\quad I_y=\int|\nabla v|^2w^2,\quad
 J_y=\int(Z\cdot\nabla v)^2w.
\]
Integration of \(\operatorname{div}(v\nabla v\,w^2)\) gives
\(I_y=4\int v(Z\cdot\nabla v)w\). Integration of
\(\operatorname{div}(Zv^2w)\), followed by differentiating \(H_y\), gives
\[
 H_y'=(n+2)H_y/s+I_y/(2s).
\]
The Rellich identity
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\), integrated with \(w^2\), gives
\[
 sI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_s(y)}
             (Z\cdot\nu)|\nabla v|^2w^2.
\]
Here \(\nu\) is the outward fluid normal. Its sign is essential: the
unweighted Rellich vector has normal value
\(-(Z\cdot\nu)|\nabla v|^2\) at the zero boundary. Cauchy--Schwarz gives
\(I_y^2\le16H_yJ_y\), so \(N_y=I_y/H_y\) obeys \(N_y'\ge0\) wherever
\(Z\cdot\nu\ge0\). Thus \(\log H_y\) is convex as a function of
\(\log s\) in that range. The weighted integrals justify the calculations
first for regular radii and then in integrated form by absolute continuity.

Choose \(A>M+1\), \(a=Ar^2\), \(y=ae_n\). For small \(r\), every graph
point \(z\in B_r(0)\) satisfies
\[
 (z-y)\cdot\nu
 =\frac{z'\cdot Df(z')-f(z')+a}{\sqrt{1+|Df(z')|^2}}\ge0,
\]
because \(|z'\cdot Df-f|\le M|z'|^2/2\). Hence the convexity applies for
\(s\le r-a\). Let
\(G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2)\).
The pointwise weight comparison
\((s^2-|z-y|^2)_+\le((s+a)^2-|z|^2)_+\), and its reverse-center version,
give, with \(s_1=r/4-a\), \(s_2=r/2+a\), \(s_3=r-a\),
\[
 H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Log convexity yields
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\qquad
 L(e)=\frac{\log[(1/2+e)/(1/4-e)]}{\log[(1-e)/(1/2+e)]}
       \le1+Ce
\]
for sufficiently small \(e\ge0\). On dyadic radii \(r_j=2^{-j}r_0\),
the successive log ratios are bounded by their initial value times
\(\prod_j(1+CAr_j)<\infty\). Consequently \(G(r)\ge cr^\lambda\) for
some finite \(\lambda\) and all small \(r\). An infinite jet zero would
give \(G(r)\le C_Nr^{2N+n+2}\) for every \(N\), a contradiction.

For a real Helmholtz solution \(u(x)\), the local function
\(v(x,t)=e^{kt}u(x)\) is harmonic in four dimensions on the product of the
same graph domain with a \(t\)-interval. The graph is independent of \(t\)
and has the same Hessian bound. The argument just given applies and proves
finite order for \(u\). Interior nonvanishing follows from analytic unique
continuation. For each real projection of an actual \(U_j\), it follows
also from the nonzero oscillatory plane at infinity, as in Section 4.

Finally, if every normal Taylor section \(P_r(s,\cdot)\) were identically
zero, all its tangential derivatives would be zero too. The tube coordinate
map would then make the full jet zero at each point of \(C\), contrary to
this lemma. This pays for the initial choice of \(m\).

## 6. Transfer interpretation and limitations

An arbitrary zero Dirichlet trace is not admissible Cauchy data. A precise
local data space is the space of actual smooth one-sided Helmholtz germs
with zero wall trace, or its injective image under the full Cauchy trace on
an open wall patch. Injectivity follows by zero-Cauchy extension, elliptic
regularity, and unique continuation. Continuation from one patch to another
is only a partial map on germs which really extend through a specified
connected true-fluid domain. Existence is not provided for arbitrary data.

For a cover of the exposed loop, patch restrictions of a pre-existing
physical field satisfy every overlap and closed-loop consistency condition
by construction. That assertion alone adds no new restriction. There is no
claimed continuation through material, no bounded operator on all Sobolev
Cauchy data, and no finite-dimensional monodromy of all germs.

Equation (3) has a different status: it is derived from the next resonant
degree of the full admissible jets and supplies the independently testable
condition (2). It is valid for every possible even leading degree, not a
cutoff calculation. It is only a necessary projection of the complete
Cauchy problem. It does not make (2) sufficient, reconstruct a field from
\(a\), or determine subsequent Taylor coefficients.

Every hidden fluid component remains part of each original forward field.
No continuation into a hidden component, no finite hidden-cell geometry,
no spectrum truncation, and no positivity of a Helmholtz energy is used.
Other exposed loops and all other wall patches remain unchanged. The
constant-phase conclusion concerns a leading coefficient, not the total
field. Indeed the independent imaginary projection has a larger finite
order and cannot be discarded.

The plane wave is used only to supply the lawful same-data equality and
nontriviality of every real phase projection. Its precise direction and
unit amplitude do not create a new separation estimate in this proof. The
first OPEN arrow after this candidate is a restriction excluding the actual
complete field when the displayed geometric conditions hold, or covering
nonorthogonal loops and the remaining degenerate zeros of \(\tau\). Neither
CB topology nor (3) presently supplies that arrow.

## 7. Why the geometric conditions are not angle identities

The two graph functions in (1) are independent smooth surface data. In the
fixed tube, a small ambient diffeomorphism changing only the first obstacle
can replace \(f(s,y)\) by \(f(s,y)+\varepsilon b(s)y^3\) near the curve,
with a smooth cutoff away from it. The defining vector field in tube
coordinates points in the \(x\) direction and vanishes to third normal
order on the curve. Therefore the curve, both wall normals along it, the
orthogonal angle, \(\tau\), and the lower graph coefficients are unchanged,
whereas \(\beta_1\) changes by \(6\varepsilon b\).

This is a geometric variation of an assumed legal comparison geometry, not
a construction of a matched pair. A sufficiently small compactly supported
ambient diffeomorphism preserves the first obstacle's smoothness, material
connectivity, and connected own exterior. The second obstacle is left intact.
Transversality preserves the local crossing curve. Exposure persists after
shrinking the tube and the variation: a fixed point in the common-fluid
quadrant has a compact path to a far point, with positive clearance from the
original walls except in the chosen small starting chart; that chart still
contains the corresponding perturbed quadrant. Compactness covers the loop
by finitely many such charts. This retains the original class of comparison
geometries, but makes no assertion about equality of their data.

If \(\tau\) is nowhere zero, choose \(b=\tau\). The integral in (2) changes
by exactly \(6\varepsilon L\). Thus it is not a consequence of a fixed
rational angle, a closed loop, or unchanged normal framing alone. At a
simple zero, choosing \(b(s_0)\ne0\) varies the ratio in (13) continuously
without changing that zero or its derivative. This also separates (13) from
the old rational-angle test. This argument is conditional on a legal
geometry in the printed subclass; it is not a global nonemptiness claim
for every possible normal framing.

## Dependencies and source audit

- Verified fact predecessors: none currently available; none fabricated.
- The finite-order proof in Section 5 is supplied in full from the mechanism
  in R007/R033. Before submission, either keep it internal for review or
  replace it by a real accepted fact_id with exactly the same scope.
- Basic smooth boundary regularity, constant-coefficient interior analytic
  continuation, and the all-mode Rellich argument are used in their printed
  scopes. No exterior field is asserted analytic across a smooth wall.
- Literature mechanism read: A. Fernandez-Bertolin, K. Grochenig, P. Jaming,
  *From Heisenberg uniqueness pairs to properties of the Helmholtz and
  Laplace equations*, arXiv:1711.05520v2 (2019), Theorem 4.1 and its proof.
  Its statement excludes irrational-angle zeros for a solution on a full
  ambient neighborhood. It is not invoked as a theorem here; the present
  calculation treats the rational orthogonal case with actual one-sided
  jets. Current v2 was checked on the arXiv record. Targeted theorem search
  for this torsion equation returned no relevant hit; novelty is UNKNOWN.

No computation, verifier invocation, independent review, external contact,
or publication was performed for this draft.


# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

## intuition
The first resonance after an even transverse leading order produces a real scalar transport equation along an orthogonal exposed curve. Its periodicity and regular-singular compatibility give geometric exclusions while retaining the actual one-sided complex field. This is a scoped candidate, not general CB uniqueness.

 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

In a smooth fluid normal collar the Euclidean metric is
dt^2+g_t, with
 g_t(v,w)=g((Id+tS)v,(Id+tS)w).
Writing H_t=partial_t log(sqrt(det g_t)), the real collar equation is
 U_tt+H_t U_t+Delta_(g_t)U+k^2 U=0.                      (3.1)
At t=0 its value is zero and U_t=q.

Fix y and theta and suppose every tangential derivative at y of
Im(exp(-i theta)q) is zero. Every tangential derivative of w_theta
itself at t=0 is already zero, from the entire Dirichlet trace.
We prove by induction on normal order that
partial_y^alpha partial_t^j w_theta(y,0)=0 for every multiindex alpha.
Orders j=0,1 are the two data just stated. For j>=2, differentiate
(3.1) j-2 times in t and arbitrarily in y. The coefficient of
partial_t^j is one. Every other term is a smooth real coefficient
times a derivative with normal order at most j-1, possibly with
more tangential derivatives. The induction hypothesis makes all
such terms zero. Thus the full one-sided jet is zero. This contradicts
Section 2. Smooth coordinate changes preserve flatness.

If all complex tangential q derivatives at y spanned a real space
of dimension at most one, there would be a real theta annihilating
their imaginary parts after multiplication by exp(-i theta).
This is precisely the excluded case. The span is therefore C,
and two finite derivatives have a nonzero real two-by-two determinant,
equivalently the imaginary determinant in part 1 of the statement.

For the uniform order, write q_R=Re q, q_I=Im q, and define the
symmetric real two-by-two matrix
 G_N(y)_(ab)=sum_(j=0)^N
       <nabla_Gamma^j q_a,nabla_Gamma^j q_b>,
       a,b in {R,I}.
Covariant and coordinate derivatives up through a finite order are
related by triangular real transformations with the identity at the
top order. Thus they generate the same span. At every y some finite
N makes G_N(y) positive definite by the just proved rank result.
This remains true on a neighborhood by continuity. A finite cover
of compact Gamma and monotonicity G_(N+1)>=G_N as quadratic forms
give a single N for which G_N is positive definite everywhere.
Its least eigenvalue has a positive minimum c.
The unit coefficient vector (-sin theta,cos theta) has quadratic
form exactly
sum_(j=0)^N|nabla_Gamma^j Im(exp(-i theta)q)|^2.
This proves the claimed phase-uniform bound on the complete wall.

## 4. First nonzero source current, including critical zeros

Take smooth coordinates z on the wall at a point. Section 3 ensures
that q has a first nonzero finite homogeneous Taylor polynomial P_m.
Multiplying finite Taylor expansions shows that the first possible
current coefficient is Im(conjugate(P_m)dP_m), of degree 2m-1.
If it is nonzero, no higher q term can contribute at that degree.

If it is zero, write P_m=A+iB with real homogeneous polynomials.
If A is identically zero, rotate by a constant phase first. On a
connected ball where A!=0, A dB-B dA=0 says d(B/A)=0.
The ratio is a real constant c there; the polynomial B-cA vanishes
on an open set and hence is the zero polynomial (successive
one-variable polynomial identities prove this). Therefore P_m has
one constant complex phase globally. Rotate to make it real A_m.
Section 3 still excludes vanishing of all imaginary derivatives,
so the rotated imaginary part has a first nonzero homogeneous
polynomial B_n at a finite n>m.

Write the rotated q=a+ib. Its current is a db-b da. The first
homogeneous coefficient is
 A_m dB_n-B_n dA_m,
because a starts at m and b at n; every unused term has strictly
higher coefficient degree. Euler's identities for homogeneous
polynomials give its contraction with E_z as (n-m)A_m B_n.
Both factors are nonzero polynomials and n-m>0, so this product
is nonzero. Thus the current has a nonzero finite jet at this point.
This covers m=0, for which the first possible expression
Im(conjugate(P_0)dP_0) is zero, and all critical zeros m>=1.
All order comparisons are finite smooth Taylor comparisons.

At each point some finite tensor derivative of kappa is nonzero.
For a sufficiently large finite M its squared derivative sum is
positive on a neighborhood. The finite-cover argument on compact
Gamma, followed by a positive minimum, gives c_K and one M for the
whole wall. No convergence or geometry-uniform order has entered.

## 5. The actual one-sided fluid current

The metric formula in Section 3 gives
 H_t=tr[S(Id+tS)^(-1)], H_0=H,
 partial_t H_t|_0=-tr(S^2).
At t=0 all tangential derivatives of U vanish. Evaluate (3.1) and
its first t derivative there:
 U_t=q, U_tt=-Hq,
 U_ttt=(H^2+|S|^2-k^2)q-Delta_Gamma q.                   (5.1)
In differentiating Delta_(g_t)U, the derivative of its coefficients
acts on a zero tangential jet; the remaining term is Delta_Gamma q.
Taylor's theorem gives the stated cubic field expansion with
smooth tangential remainders.

For J=Im(conjugate(U)grad U), the Helmholtz equation and real k give
 div J=Im(grad(conjugate(U))·grad U-k^2|U|^2)=0.
The pulled-back tangential one-form is
Im(conjugate(U)d_y U)=t^2 kappa+O(t^3).
Conversion to physical tangential vectors uses g_t and Id+tS,
both agreeing with their t=0 values to order t, so the leading
vector term is t^2 K.

For the normal component write U=tq+t^2 a+t^3 b+O(t^4), where
a=-Hq/2 and b is one sixth of the last expression in (5.1).
The coefficient at t^2 of Im(conjugate(U)U_t) is
Im(conjugate(q)a)=0. Its coefficient at t^3 is
2Im(conjugate(q)b)=-(1/3)Im(conjugate(q)Delta_Gamma q).
The product rule gives
div_Gamma K=Im(conjugate(q)Delta_Gamma q),
since the contraction of conjugate(grad_Gamma q) with grad_Gamma q
is real. This proves the displayed normal component and its sign.
In particular its first normal divergence cancels the first tangential
divergence, as required by div J=0.
For every mixed tangential jet of kappa, the corresponding mixed jet
of the coefficient of t^2 in the actual pulled-back current equals it.
Nonflatness therefore has a genuine fluid-side coefficient.
No sign of div_Gamma K or nonzero integrated flux is claimed.

## 6. Whole-wall sublevel estimates

We prove the elementary real one-dimensional estimate used here.
Let f be C^r on a bounded interval, r>=1, and |f^(r)|>=a>0 everywhere
on it. If the set S_e={x:|f(x)|<=e} has length ell>0, select
r+1 ordered points x_0,...,x_r in its closure with consecutive
spacings at least ell/(2r). One way is to use the distribution
function of Lebesgue measure restricted to S_e and choose successive
measure quantiles; coordinate distance is at least the intervening
measure. If an endpoint is not attained in the open interval,
approximate from within it, leaving the factor 2 in the spacing.
At each chosen point |f|<=e by continuity. The order-r divided
difference is
 sum_(j=0)^r f(x_j)/product_(l!=j)(x_j-x_l),
and its modulus is at most (r+1)e(2r/ell)^r.
Repeated Rolle's theorem applied to f minus its degree-r interpolation
polynomial identifies this divided difference with f^(r)(xi)/r!
for a point between the selected endpoints. Its modulus is at least
a/r!. It follows that
 length S_e <= C_r(e/a)^(1/r).                            (6.1)
Limit approximations handle unattained quantiles; sets of length zero
already obey the estimate.

Let f_theta(y)=Im(exp(-i theta)q(y)). At every point of the compact
product Gamma times R/(2pi Z), Section 3 gives a nonzero finite
coordinate derivative of f_theta. If its order r>=1, the symmetric
order-r derivative tensor is nonzero. Its homogeneous directional
polynomial cannot be identically zero; therefore some fixed coordinate
direction v has partial_v^r f_theta!=0 there. On a sufficiently small
rectangular coordinate patch, with one axis in direction v, and
sufficiently small phase interval, its absolute value has a positive
lower bound. If order zero suffices, |f_theta| itself has a positive
lower bound on such a product patch.

Choose finitely many smaller rectangles and phase intervals covering
the compact product, with the derivative lower bounds valid on each
whole rectangle. For fixed theta use all patches whose phase
interval contains theta. They cover Gamma at this theta. Apply (6.1)
on each line slice in the chosen direction, integrate in the other
coordinate, and use bounded smooth surface Jacobians. The largest
positive derivative order across these finitely many patches, or
one if none is positive, is an integer N_0>=1. Choose epsilon_0<=1
below every order-zero lower bound. Those patches then contain no
sublevel points. For r<=N_0 and 0<epsilon<=1,
epsilon^(1/r)<=epsilon^(1/N_0).
Summing the finite slice bounds proves the first area estimate,
uniformly in theta for this one fixed q.

For kappa, at each point Section 4 gives a nonzero finite coordinate
derivative of at least one of its real coordinate components.
Apply the same directional argument to that scalar component.
On a fixed chart |kappa|<=epsilon implies that component's absolute
value is at most C_patch epsilon by metric comparability.
A finite cover of Gamma gives an integer M_0>=1 and the second
area estimate. Enlarge C and decrease epsilon_0 to handle both.
The total wall area is finite. Letting epsilon decrease to zero
and using continuity from above of finite measure proves the
positive-area fixed-phase exclusion and area-zero current zero set.
An intersection curve has surface area zero, so the next section's
identically zero current on that curve is consistent with this result.

## 7. General exposed curves and the full coefficient tower

By Section 1 the two fields agree on E. At a transverse exposed
point choose the two smooth wall defining functions as two coordinates,
with their positive values denoting their own fluid sides; a third
coordinate runs along their intersection. A sufficiently small
coordinate box has connected common-fluid positive quadrant. Since
the point is in boundary E, the quadrant meets E and hence lies in E.
All Cartesian derivatives of the fields agree there. Smoothness to
each own wall makes their boundary derivative limits agree at the
curve. The zero wall trace implies
grad U_j=q_j nu_j on C_curve. Equality of these vectors and the
nonparallel real normals force both q_j and the common gradient to
be zero. This argument applies to every curve point and asserts
no equality on bounded common-fluid components.

The curve has a periodic unit tangent. In each oriented wall its
cross product with the wall normal is a nonvanishing conormal.
A smooth tubular wall coordinate along that vector supplies signed
r and periodic s on a sufficiently small collar of the compact curve.
Any specified smooth such coordinates may be used. Since q_j(s,0)=0,
its finite Taylor coefficients are a_l, l>=1. Multiplying finite
Taylor polynomials for conjugate(q_j)partial_r q_j gives coefficients
j Im(conjugate(a_i)a_j). The terms with i=j are zero; pairing the
(i,j) and (j,i) terms leaves (j-i)D_ij. The s component has coefficient
E_ij at degree i+j. The product rule gives
 D_ij'=Im(conjugate(a_i')a_j)+Im(conjugate(a_i)a_j')
       =-E_ji+E_ij.
Writing q_j=u+iv also gives
d kappa=d(u dv-v du)=2du wedge dv.
These statements hold to every finite order with Taylor remainders.
No convergence of the displayed infinite notation is used and no
inverse metric occurs in these covector identities.

The full current jet at every point of this curve is nonzero by
Section 4 applied to the original wall. The value itself vanishes
because q_j=0. If after one constant phase rotation the real and
imaginary sources begin at a<b with coefficients A,B, substitute
those two finite expansions into u dv-v du. The first transverse
term is (b-a)AB r^(a+b-1); the first longitudinal term is
(AB'-BA')r^(a+b). Higher real coefficients cannot change these terms
because the imaginary part has no degree below b. This proves the
two-phase coefficient formulas with their complete order conventions.

## 8. Forced transport and the conditional periodic consumer

For a regular scalar differential equation in the statement, solving
only for its highest derivative gives Y'=BY+f. Reality of B and
the product rule applied to conjugate(Y)Y^T yield
 W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
The same product rule for conjugate(Y_i)Y_j^T proves the mixed-system
identity, including both forcing terms and unequal matrix sizes.
When f=0, differentiating Phi(s,s0)^(-1)Y(s) shows it is constant.
The real fundamental matrix is invertible, because its inverse solves
the inverse linear equation with identity initial value. Therefore
W(s)=Phi W(s0)Phi^T and rank, including zero versus nonzero, propagates
on that regular connected interval. Periodic coefficients and actual
periodic Y give the stated monodromy constraint on W. This constraint
is necessary, not a converse reconstruction of Y. Directly differentiating
w=Im(conjugate(A)A') in the second-order case gives
w'=Im(conjugate(A)A''); insertion of the equation proves its forced
formula. If F=0, integration gives the loop condition
[exp(-integral_0^L c_1/c_2)-1]w(0)=0.
For an equation of order one its homogeneous complex solutions have
constant phase, but the mixed-system identity can still carry a
nonzero determinant between different onset degrees. All divisions
in this paragraph require the stipulated nonzero top coefficient.

For the physical filtration, V has dimension two by Section 1.
The source on the selected curve is zero for every element of V,
so V_1=V. The map w -> a_n[w] on V_n has kernel exactly V_(n+1).
It consequently induces an injective real map
 V_n/V_(n+1) -> C-infinity(R/(LZ);R).                     (8.1)
If w lies in every V_n, every transverse derivative of its source
vanishes as a function along the whole curve. Every further s
derivative also vanishes. Thus the complete tangential jet of
partial_nu_1 w is zero at every curve point. The collar induction
in Section 3 makes its full field jet zero there. If w were nonzero,
it would be a nonzero multiple of a w_theta and violate Section 2.
Hence the intersection of the descending V_n is {0}.

A decreasing sequence of subspaces of a two-dimensional space can
have only two strict dimension drops. After its last drop it is
constant; since its intersection is zero, it eventually is zero.
Dimension differences therefore telescope to
sum_(n>=1)dim(V_n/V_(n+1))=dim V=2.
Under the statement's additional hypothesis L_n a_n[w]=0, (8.1)
has image in ker_per L_n. Degrees outside A contribute zero by
hypothesis. Summing the dimension inequalities proves the consumer,
also if one of the kernel dimensions or their sum is infinite.
No L_n, bound on that sum, or general-geometry monodromy conclusion
has been assumed without being stated as an extra hypothesis.
In applying a derived coefficient recurrence, it must apply
homogeneously to the first nonzero coefficient of each actual
real phase in the indicated filtration. The equations of subsequent
coefficients may be forced, and the product-rule identities above
retain that forcing.

## 9. The existing orthogonal loop, with both physical phases retained

All hypotheses of e134fee5ad2d6fa8(B) now hold: the original same-plane
pair, exposed smooth closed orthogonal loop, exact stated tube and
wall graphs, and nowhere-zero real tau. That predecessor's statement
gives a constant phase rotation, distinct even field orders m<n,
and everywhere nonzero real amplitudes a_m,a_n for the physical
real and imaginary components. It gives the full logarithmic
transport
 a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)
for each l=m,n, with beta_1,beta_2 the third wall derivatives,
including their factorial convention. It also gives the two
complete leading normal-source signs:
wall 2 multiplies a_l by l, and wall 1 multiplies it by
-l(-1)^(l/2).

Thus on either fixed wall the real source begins at a=m-1 with
coefficient A, and the imaginary source begins at b=n-1 with
coefficient B, exactly as defined in the statement. Their real
multipliers are constants in s. Adding and subtracting the two
logarithmic equations yields
 (AB)'=[-tau'/tau+(m+n+2)delta/(6tau)]AB,
 AB'-BA'=(n-m)delta AB/(6tau).
The functions A and B are nowhere zero, hence so is D_mix=AB.
Solving this scalar real equation gives its displayed formula with
|tau(0)|/|tau(s)|; the absolute value is legitimate because continuous
tau is nowhere zero and therefore has constant sign. Inserting these
identities into Section 7 proves both current coefficients.

At r=0 the derivative of order m-1 of the rotated q_j is
(m-1)! A, a real number. The imaginary part of its derivative
of order n-1 is (n-1)! B. Any real coefficient at that latter
degree contributes only a real product. Hence their imaginary
determinant is (m-1)!(n-1)!AB, nonzero everywhere.
Both the current and this determinant are invariant under the
constant phase rotation. Since the exponential in D_mix is real
and D_mix is nonzero and periodic, periodicity says exactly
integral_0^L delta/tau=0; this condition already belongs to the
predecessor. The computation furnishes no new exclusion if that
condition holds. It demonstrates the retained later phase of the
actual original source rather than a realization of arbitrary
solutions of the scalar equations.

## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

The proved chain starts from the original unit plane and connected
own fluid domain, obtains finite boundary order for every constant
real phase, obtains rank two of the whole tangential source jet
at every wall point, identifies its first nonzero current determinant,
and carries that coefficient into the actual fluid collar.
Compactness strengthens this to field-dependent finite orders and
area estimates on the complete original wall. The two-wall statements
retain all mixed curve coefficients and all transport forcing.
In the already accepted orthogonal subclass the explicit nonzero
later-phase determinant survives the leading constant-phase amplitude.

To turn this necessary source theorem into an exclusion one would
still have to derive, from the complete actual pair and its full
global source equations, a contradiction to this full rank/current
condition, for example flatness of the entire current at an original
wall point, or the stipulated periodic-kernel bound at most one.
Vanishing of the current on the curve is automatic and supplies no
such contradiction. The local diagnostic rules out a purely local
smooth-jet argument forcing rank one in arbitrary geometry; it does
not rule out an argument using the original complete outgoing field.
No unverified closed-restriction propagation principle or analytic
extension through material is used. No source budget, boundary-control
kernel phase locking, or general N/X/CB/SC uniqueness follows.

## intuition
Every fixed real phase of the original unit-plane field has finite boundary order. Its complete normal-source jet therefore has real rank two at every original wall point. The first mixed homogeneous determinant makes the full phase-current jet nonflat, with actual fluid coefficients and whole-wall sublevel consequences; all curve forcing and later physical phases are retained.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT independent ten-hour activation20261014T075449Z

Explicit human authorization supersedes only old timing/activation. Unique T0=2026-10-14T07:54:49.309805UTC, ALLSTOP17:54:49.309805UTC; same main/currentGoal, no reset. Old20261013T170103Z sealed. LIVE_STAGE and stages/20261014T075449Z/control/MAIN_INSTRUCTIONS.md plus complete fixed TASK/MATH_TARGETS govern.37 accepted unchanged. Current complete route/coverage record is this new stage delivery; three new authors stage11r2a/b/n only. Six actual actors INCLUDINGrootops, checker OR verifier sixth, one submit. GeneralN/X/CB/SCOPEN. No paid fallback, model/account switch, outer automation or nextstage. New stage conservative5% quota reserve applies. N seat first6h;30min controls and2h comparisons adjust methods, not early-stop gates.

---
Older dated entries below are historical.

# CURRENT Stage11 sole twelve-hour authorization —2026-10-13

LIVE_STAGE.json and stages/20261013T170103Z/control/STAGE11_MAIN_INSTRUCTIONS.md plus sole TASK/MATH_TARGETS commitbbbeeaa447a7e291404a203bec96ceb1c7b72dd1 govern. T0=2026-10-13T17:01:03.796838Z; ALLSTOP=2026-10-14T05:01:03.796838Z, all preparation/review counts. Same real current Goal/thread/counters; do not create/reset/complete/block it. Six actual actors INCLUDINGreservedrootops1; main+three native authors normally5, sixthcheckerORverifier, one submission. No built-in helpers, account/model/API/credits/reset changes, old queue or outer automation.

Continuously pursue GENERALCB via A full surviving-origin coupling, B actual uncovered X geometry, N original whole two-wall source. N keeps a seat first6h. Local theorem/no bridge/natural author finish is not whole-stage stop. Thirty-minute controls and two-hour formula comparisons adjust methods; they are not early-freeze gates. Native accepted facts retain exact scopes, C044 is historical until properly gated if used, and main personally derives. Ops owns publication/watchdog. Full current route decisions and source limits: stages/20261013T170103Z/delivery/ROUTES.md. All older CURRENT/deadline/quota-only/stop labels below are historical only.

---
Preserved dated expert guidance follows.

# CURRENT Stage08 override and control — 2026-10-13 05:09UTC

The human canceled the30-minute cutoff: “取消30分钟截止，持续到当前订阅额度耗尽”. Same Stage08T0; NO wallclock/replacement deadline. Stop at current desktop subscription exhaustion/nativehardlimit/userstop only; no paidcredit/API/reset/accountswitch/automatic nextstage. Target16 useful Pharos actors independent of transientops, up to24 INCLUDING verifier/waitingauthors, one fact_submit. Current native helpers ONLY pharos sub, main owns meaningful refill after real terminal/math checks at most5min apart. Outer automation PAUSED; ops owns publication and nonmodel quota watch. Old clocks/caps/early-freeze rules below are historical.

30 actual accepted facts; latest2c98210dc59fde04 fully main-bound. Max2/35 terminal released, max37 andmax2/36 whole distinct preparation ZERO calls. N/X/CB/SC OPEN. Current native Goal UUID differs due documented ops incident; same objective/thread/T0, but counters reset, never counted as whole-stage usage. Current full checkpoint2610130507 and ROUTES govern mathematical position. No new project/main/Goal.

---
Dated guidance history follows.

# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.


Stage07 current20:46UTC (supersedes only older live status):26 accepted facts; cebbd3205314890e complete conditional resonant/conormal transfer independently bound and full finalS/P read. Whole B33 actualcall20:44:26 pending, soleturn; A33 global geometric/current continuation zero calls. MAIN17 full radial weightedsource finitepartReF(d) AUTHOR/UNVERIFIED. Mature control and official checkpoint2610122046 saved. Original21:33 no-newlong/21:45reserve/21:48ALLSTOP; no nextstage.

Stage07 current21:03UTC: B33 accepted4cd51a75ed22d09d,27facts, full main/native/source/log bindingPASS; natural205247 read, sole call released. A33 complete global geometric source body/source ledger read, still unverified and finishing natural report. MAIN18 cylindrical stream-function comparison unverified, finite source cost not A2. Original clocks unchanged.

Stage07 actual21:18 control complete:27facts unchanged; A33 natural210459 final body frozen. Existing max34 sole targeted whole nonauthor/native check (call only if complete by21:20); no helper/automatic max2 round34. Main18--20a fixed-interaction comparison keeps exact finite source cost and full relative-source cancellation. General N/X/CB/SC OPEN. Final macro/checkpoint before21:45; immutable ALLSTOP21:48:25.925401; no nextstage.

Stage07 final mathematical state 2026-10-12T21:28:15.968578+00:00:28 accepted, new whole geometric-source f8b1ea68664329c2 fully main-bound;27prior bytes unchanged. B34 terminal slot released, no further call/round. Main18--20a fixed-interaction source cancellation UNVERIFIED. General N/X/CB/SC OPEN. Final whole checkpoint and original21:45reserve/21:48ALLSTOP, no nextstage.

Stage08 AUTHORIZED 2026-10-13T03:12:20.440789+00:00: sole2864f821 TASK in stages/20261013T030350Z/materials/task_packet replaces oldstage timing/caps. OriginalGoal active; T0 03:03:50.871359UTC, ALLSTOP03:33:50.871359, no reset/nextstage. Main deployed12native A--F distinctauthorhelpers+2targetedcheckers03:11:15, plusmain/rootops=16target,cap24. No helper submits/children. Main mathematical synthesis;12minconcentrate,22review,27checkpoint.28acceptedbaseline unchanged, generalN/X/CB/SC OPEN.

 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc "rg -n '"'^## |''^# |''^'"\\*\\*|Green|reflection|H_c|H_0|P-zero|primitive|g_3|g3' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
10:## statement
11:# Full second-period collapse and the remaining P-zero coefficient
17:test, edce6d1507222d53. The earlier B03 reflection draft is motivation only.
89:These agree with fact 49bf9327e2f93d1d. Define the periodic primitives
94:Put H=a^4-6a^2e^2+e^4. Every derivative and primitive in these definitions
107:   periodic Green pairing on D0. Both constants scale by exp(-4psi(b0))
149:   This contains a signed primitive pairing and a signed actual
150:   fifth-wall sum; no universal sign or P-zero rigidity is claimed.
202:## proof
203:# A05 complete corrected review proof
214:# Corrected proof: complete periodic reflection, cancellations, and source test
223:## 1. Exact geometric notation and the full finite column
252:with I0(0)=IR(0)=0. D0 says both primitives are periodic.
317:## 2. Formal signed columns and the full Green identity
374:integrates to zero by periodicity, including the two forced primitives.
413:which is the zero polynomial. This proves the proposed rational reflection.
423:## 3. Highest COMPLETE coefficients and their exact derivative primitives
443:This expansion keeps the primitive J even though it cancels from the
524:in STATEMENT.md. The second primitive can also be shortened to
531:## 4. Exact rational form and its actual two-origin consumer
572:## 5. The COMPLETE remaining pole coefficient
574:This section evaluates the coefficient that could still carry a P-zero
682:Now integrate (22) against rho2 J. Periodicity and the actual primitive
692:## 6. What P identically zero actually requires, and the sign test
708:The last term is the signed primitive pairing of the two earlier full
728:## 7. Distinct original-source test and precise unpaid arrow
746:scope. The P-zero assignment's final rigidity/source arrow is still
756:# Exact finite expansion certificate, AUTHOR_UNVERIFIED
758:# W_p=[n^p]_(n=infinity)(U1,6+U2,6), B_p=[n^p]_(n=infinity)(complete projected bulk)
759:# All coefficients are Laurent coefficients at parameter infinity, never Taylor coefficients at zero.
788:# A distinct test on the original two-phase wall sources
791:the complete P-zero coefficient failed to expose a sign. It uses the
901:local P-zero data do not supply a nonnegative remainder, and its actual
916:# A05 source and hypothesis accounting
963:Its scope is not general X, N, CB, or SC. The P-zero signed primitive

exec
/bin/bash -lc "rg -n '"'^## |''^# |''^'"\\*\\*|constant response|Green|reflection' ../fact_graph/facts/aa913544e84338bb.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
10:## statement
11:# Full third transport and finite classification of the periodic formal kernel
214:**Theorem (one whole candidate).** Under the preceding hypotheses:
317:## proof
318:# Complete third row and delayed elimination of origin constants
321:**AUTHOR_UNVERIFIED.** No part of the new result below has a new fact_id.
333:## 1. Geometry, notation, and the accepted entrance
404:## 2. Complete finite operators and both wall sums
505:## 3. The three passes, with the complete old forced functions
574:## 4. Exact residual, transport, and both constant responses
675:## 5. The actual adjacent-root test and its limitation
745:## 6. Exact recursion between nonadjacent origins
934:## 7. What the recursion does and does not settle

exec
/bin/bash -lc "rg -n '"'^## |''^# |''^'"\\*\\*' ../fact_graph/facts/e134fee5ad2d6fa8.md ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/2c98210dc59fde04.md:10:## statement
../fact_graph/facts/2c98210dc59fde04.md:11:# Complete actual-wall source rank and phase current
../fact_graph/facts/2c98210dc59fde04.md:217:## proof
../fact_graph/facts/2c98210dc59fde04.md:218:# Proof
../fact_graph/facts/2c98210dc59fde04.md:220:## 1. Dependencies, actual domains, and interior continuation
../fact_graph/facts/2c98210dc59fde04.md:293:## 2. Complete finite-boundary-order proof
../fact_graph/facts/2c98210dc59fde04.md:404:## 3. The complete original source jet and compactness
../fact_graph/facts/2c98210dc59fde04.md:451:## 4. First nonzero source current, including critical zeros
../fact_graph/facts/2c98210dc59fde04.md:488:## 5. The actual one-sided fluid current
../fact_graph/facts/2c98210dc59fde04.md:526:## 6. Whole-wall sublevel estimates
../fact_graph/facts/2c98210dc59fde04.md:587:## 7. General exposed curves and the full coefficient tower
../fact_graph/facts/2c98210dc59fde04.md:631:## 8. Forced transport and the conditional periodic consumer
../fact_graph/facts/2c98210dc59fde04.md:685:## 9. The existing orthogonal loop, with both physical phases retained
../fact_graph/facts/2c98210dc59fde04.md:728:## 10. Complete local smooth-wall diagnostic
../fact_graph/facts/2c98210dc59fde04.md:851:## 11. Scope and the remaining consumer
../fact_graph/facts/2c98210dc59fde04.md:877:## intuition
../fact_graph/facts/e134fee5ad2d6fa8.md:10:## statement
../fact_graph/facts/e134fee5ad2d6fa8.md:92:## proof
../fact_graph/facts/e134fee5ad2d6fa8.md:93:# Orthogonal exposed-loop transport: candidate v2
../fact_graph/facts/e134fee5ad2d6fa8.md:99:## Exact scope and proposed result
../fact_graph/facts/e134fee5ad2d6fa8.md:129:**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
../fact_graph/facts/e134fee5ad2d6fa8.md:183:## 1. Lawful jets, without a reflected physical field
../fact_graph/facts/e134fee5ad2d6fa8.md:212:## 2. Exact tube Laplacian and the leading two terms
../fact_graph/facts/e134fee5ad2d6fa8.md:267:## 3. The first resonant compatibility equation
../fact_graph/facts/e134fee5ad2d6fa8.md:345:## 4. Closed-loop, torsion-zero, and phase consequences
../fact_graph/facts/e134fee5ad2d6fa8.md:419:## 5. Finite boundary order needed by the application
../fact_graph/facts/e134fee5ad2d6fa8.md:498:## 6. Transfer interpretation and limitations
../fact_graph/facts/e134fee5ad2d6fa8.md:537:## 7. Why the geometric conditions are not angle identities
../fact_graph/facts/e134fee5ad2d6fa8.md:569:## Dependencies and source audit
../fact_graph/facts/e134fee5ad2d6fa8.md:591:# Standard PDE inputs consulted for the X candidates
../fact_graph/facts/e134fee5ad2d6fa8.md:600:**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
../fact_graph/facts/e134fee5ad2d6fa8.md:617:**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
../fact_graph/facts/e134fee5ad2d6fa8.md:631:**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
../fact_graph/facts/e134fee5ad2d6fa8.md:660:## intuition

exec
/bin/bash -lc "rg -n -i -A 12 -B 2 'do not cite' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
exec
/bin/bash -lc "sed -n '1,201p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ca96da6a801f83a9
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [49bf9327e2f93d1d, edce6d1507222d53]
glossary_introduces: {}
external_refs: []
---

## statement
# Full second-period collapse and the remaining P-zero coefficient

Stage11 A05 corrected whole object. Execution backend: PHAROS.
Native status: AUTHOR_UNVERIFIED until an actual accepting fact_submit return.
This statement and WHOLE_PROOF.md are one proposed whole object. Its mathematical
inputs are accepted facts 49bf9327e2f93d1d and, for the separate source-current
test, edce6d1507222d53. The earlier B03 reflection draft is motivation only.

Fix k>0 and d in S^2 before choosing two original CB obstacles D_i: nonempty
bounded smooth one-sided embedded obstacles with path-connected material,
connected complete boundary Gamma_i and connected own exterior G_i.
Let p(x)=exp(ik d dot x) and U_i=p+s_i be their actual sound-soft
fields, locally H^1 up to their own walls, satisfying (Delta+k^2)U_i=0
throughout G_i and U_i=0 on the complete Gamma_i, with outgoing s_i.
Use the complete complex FF4 convention
s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)), omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains
a smooth embedded closed orthogonal intersection curve gamma(s), of length L>0,
oriented by T=nu_1 cross nu_2. The material-to-fluid normals determine
e1=nu_2,e2=nu_1 and

 T'=x e1+y e2, e1'=-x T+tau e2, e2'=-y T-tau e1.

All coefficients are real smooth and L-periodic; tau is nowhere zero.
In the original tube gamma(s)+X e1+Y e2 write the actual walls as

 (X,Y)=(t,f1(s,t)), (-f2(s,t),t),   f_i=O(t^2).

Write a=f1,2, b=f1,3, c=f1,4, d1=f1,5 and
e=f2,2, f=f2,3, g=f2,4, d2=f2,5, where f_i,r=[t^r]f_i.
Every higher original wall coefficient is retained.

Use the COMPLETE second-period prescription of fact 49bf9327e2f93d1d,
with exactly its real tube gauge, full finite operators, both full wall
substitutions, complete forced function Z_n, and constant-response law.
Its symbols are fixed here by that accepted definition, rather than by
a proposed new expression. In particular

 delta=b+f, u=delta/tau, v=(f-b)/2,
 psi(s)=integral_0^s u, w=exp(2psi),
 h_j=sqrt(|tau(0)|/|tau|)exp(-(j+1)psi) for every integer j,
 ell0=-tau'/(2tau), rho2=w^2/tau,
 F(n)=integral_0^L rho2 E_n(0)/n.

E_n is the COMPLETE raw residual divided by (n+6)h_n, after solving
every lower row through n+5, with the full degree n+2 forced state and
the zero representative at degree n+4. Its definition is not only a
top-wall or bulk term. F(n) denotes its accepted rational extension;
negative arguments are algebraic tests, never physical origins.

Assume the entire D0 layer of the cited fact:

 psi(L)=0, K_new=0, J5+Z=0.

Here and throughout, primes mean s derivatives. The following explicit
functions also fix the entire D0 hypothesis and the coefficient in (E):
 
 Kc=x^2+y^2, l=ell0, Vstar=k^2+Kc/4-tau^2+l'+l^2,
 xi1=x'-tau y, xi2=y'+tau x,
 eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
 Saux=x xi2+y xi1, Eaux=x xi1-y xi2, T2=x eta2+y eta1,
 Jcal z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
 Gminus=xy(l'+l^2-tau^2)+Saux l+tau Eaux+Kc xy/4
                                      +T2/4+5xi1xi2/12,
 R=(v/2-ae)Vstar+[-a Jcal x+e Jcal y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,
 B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
    +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
    -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
    +u^2[-2ae-ax+ey+v+xy/2]
    +u[-2(ae)'-a'x+e'y+v']+v tau^2,
 Vaux=[(ae)'+(a'x-e'y)/2-v'/2
             +u(2ae+ax-ey-v-xy/2)]/tau
                      +3(ay+ex)/2+(x^2-y^2)/2,
 J5=integral_0^L(w/tau)(d1-d2), Z=integral_0^L(w/tau)B,
 K_new=4 integral_0^L(w/tau)R.

These agree with fact 49bf9327e2f93d1d. Define the periodic primitives

 I0(s)=integral_0^s (w/tau)(d1-d2+B),
 IR(s)=integral_0^s (w/tau)R, I=I0/w, J=IR/w.

Put H=a^4-6a^2e^2+e^4. Every derivative and primitive in these definitions
acts on the actual correlated geometric functions.

Proposed conclusion:

1. The complete rational function has the exact form

       F(n)=C0+Cminus/((n+1)(n+5)),                       (A)

   where
   Cminus=(315/8)[F(2)-F(4)],
   C0=[15F(4)-7F(2)]/8.
   It obeys F(n)=F(-n-6). No lower-state correction survives the complete
   periodic Green pairing on D0. Both constants scale by exp(-4psi(b0))
   when the marked origin is moved to b0.

2. For coefficient extraction choose the complete earlier homogeneous
   constant
   C(n)=-n^2(n+3)/(n+2) Lambda(0)-n/(n+2) V_old(0),
   where Lambda=w(a^2-e^2)/2 and V_old=w Vaux.
   Let e_j=[n^j]_(n=infinity) E_n(C(n)). This notation means the
   Laurent coefficient at parameter infinity; for j>=0 it is the
   coefficient of the polynomial part, never a Taylor coefficient at zero.
   The full high coefficients, before integration, are

       e6=e5=0,
       rho2 e4=-(w^2 H)'/24,
       rho2 e3=[-w^2 I(a^2-e^2/2)+I0 w a^2/2
                       -5w^2 H/24+w^2 a e v]'.          (B)

   The proof includes a finite coefficient certificate. These are
   periodic derivatives under D0, not nonnegative densities inferred
   from vanishing unsigned integrals.

3. PROOF.md gives a four-row finite residue prescription, using the full
   operators and all original coefficients through order five, for a
   function Rminus(s)=Res_(n=-1) E_n(C(n);s), with the same gauge as in part 2. Its complete scalar is

       Cminus=-4 integral_0^L rho2 Rminus.              (C)

   The exact fifth-wall contribution is

       -integral rho2 [Vstar(d1+d2)+8J(d1-d2)].         (D)

   All remaining terms are explicitly prescribed by the residue rows;
   none is an unspecified error. Equivalently, let H0 be the coefficient
   independent of J,J',J'',J''' in that same full residue expression and

       Hc=-5a^2+2e^2-Vaux-Vstar/16+tau^2/2
                                  -ell0 u/2-u^2-u'/4.

   Then the full expression modulo periodic derivatives is

       Cminus=-4 integral rho2 [H0-(Hc+2I)R].           (E)

   This contains a signed primitive pairing and a signed actual
   fifth-wall sum; no universal sign or P-zero rigidity is claimed.

4. If F_1=F_2 for the original unit-plane pair, its two actual real phases
   have two distinct positive even origins by the accepted entrance.
   Formula (A) then forces C0=Cminus=0. Consequently

       D0 and P not identically zero  ==> F_1 != F_2,  (F)

   where P(n)=(n+1)(n+3)(n+5)F(n) is the accepted second polynomial.
   Indeed P(n)=(n+3)[C0(n+1)(n+5)+Cminus].
   This closes the nonzero-P branch at AUTHOR_UNVERIFIED scope.
   It does not eliminate P identically zero.

5. The complete source companion, under the hypothetical equal-data pair,
   has the following exact normalization. Put
   q_i=partial_(nu_i)U_i on Gamma_i, delta_i=d dot nu_i,
   d_Ti=d-delta_i nu_i, and let F=F_1=F_2. Define
   Fgap=k/(16pi^2) integral_S2[1-(d dot omega)^2]|F|^2>0.
   Then on each COMPLETE own wall,

    integral_Gamma_i delta_i Im(conjugate(q_i)
                                d_Ti dot grad_Gamma_i q_i)=-k^2 Fgap.

   After a constant unit complex rotation of the same actual fields,
   write their first real and imaginary leading coefficients as alpha h_n
   and beta h_m, respectively, with n<m positive even, alpha>0, beta real
   nonzero. Put N=n+m, Delta=m-n, sigma_j=(-1)^(j/2), and
   D_T=d dot T, D_1=d dot e1, D_2=d dot e2. For each original signed
   collar |t|<epsilon define C_i(epsilon) as its contribution to the
   preceding wall integral. Define R_i(epsilon) as the contribution
   of its ENTIRE complementary own wall. As epsilon decreases to zero,

    C_1(epsilon)=2 alpha beta nm Delta epsilon^(N-1)/(N-1)
                       integral_0^L h_n h_m L_1 ds+O(epsilon^N),
    C_2(epsilon)=2 alpha beta nm Delta sigma_n sigma_m epsilon^(N-1)/(N-1)
                       integral_0^L h_n h_m L_2 ds+O(epsilon^N),

   where
    L_1=-(N+3)e D_1D_2+2a(D_2^2-D_1^2)-tau D_TD_1-u D_TD_2,
    L_2= (N+3)a D_1D_2+2e(D_2^2-D_1^2)+tau D_TD_2-u D_TD_1.

   Exactly R_i(epsilon)=-k^2 Fgap-C_i(epsilon), and
   R_1(epsilon)-R_2(epsilon)=C_2(epsilon)-C_1(epsilon).
   Thus each entire complementary-wall current tends to -k^2 Fgap<0.
   This supplies no contradiction on P identically zero.

No claim is made that the signed terms in (D)--(E) can be independently
assigned in an actual pair. No wall is modified, no physical counterpair
is constructed, no hidden-fluid field is identified across obstacles,
and no resonant component or source term is removed. All other X
geometries, general N, and general CB/SC remain OPEN.


exec
/bin/bash -lc "sed -n '1,316p' ../fact_graph/facts/aa913544e84338bb.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: aa913544e84338bb
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [49bf9327e2f93d1d, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Full third transport and finite classification of the periodic formal kernel

Stage11 author A, controlled round02. Execution backend: PHAROS.
AUTHOR_UNVERIFIED; prepared as one whole review object. The only accepted
mathematical predecessors are 49bf9327e2f93d1d and 5c672a0e2a039ba2.

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_1,D_2 in R^3. Each material is path connected, each complete boundary
Gamma_i is connected, compact, embedded, one-sided and C-infinity, and
each own exterior G_i=R^3 minus closure(D_i) is connected. Let
p(x)=exp(ik d dot x) with coefficient one. The actual fields U_i=p+s_i
satisfy (Delta+k^2)U_i=0 in G_i, zero trace on the whole Gamma_i, and
s_i outgoing. Their complete complex far fields use

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)), omega in S^2.

Let E be the unbounded component of G_1 intersect G_2. Suppose
Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve gamma. Its material-to-own-fluid normals nu_1,nu_2
are orthogonal on this curve. Fix a marked origin and the arclength
s in R/(L Z), L>0, oriented by T=gamma'=nu_1 cross nu_2. Put
e_1=nu_2, e_2=nu_1 and define real smooth periodic functions x,y,tau by

    T'=x e_1+y e_2,
    e_1'=-x T+tau e_2,   e_2'=-y T-tau e_1.

Assume tau is nowhere zero. In the tube
Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), the original walls are

    Gamma_1: (X,Y)=(t,f_1(s,t)),
    Gamma_2: (X,Y)=(-f_2(s,t),t),

where f_i(s,0)=partial_t f_i(s,0)=0 and f_i are real smooth periodic
functions. All their coefficients f_(i,a)=[t^a]f_i, a>=2, are retained,
with factorial denominators included. Put

    a=f_(1,2), e=f_(2,2), delta=f_(1,3)+f_(2,3),
    psi(s)=integral_0^s delta/tau,   psi(L)=0,   w=exp(2 psi),
    h_j=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi),
    c_j=j(j+2)tau/(j+1),
    L_j u=c_j (u'-(h_j'/h_j)u)
          =j(j+2)/(j+1)[tau u'+(tau'/2+(j+1)delta)u],

where j in the last three expressions is a positive even integer.
Every h_j is positive, smooth, periodic and h_j(0)=1.
Primes denote s derivatives. Define for every integer l>=0

    H_l=Im(X+iY)^l, C_l=Re(X+iY)^l,
    rho=xX+yY, K_c=x^2+y^2,
    J_rot=-Y partial_X+X partial_Y, D=partial_s-tau J_rot,
    beta=D rho, D beta=D(beta).

The real positive conjugation W=(1-rho)^(1/2)U gives the exact finite-jet
operator

    Lcal=Delta_perp+D((1-rho)^(-2)D)+k^2
         +K_c/[4(1-rho)^2]+(D beta)/[2(1-rho)^3]
         +5 beta^2/[4(1-rho)^4].                         (S1)

All operator products act on the entire expression to their right.
The part raising transverse degree by a nonnegative integer q is

    Q_q=(q+1)rho^q D^2+q(q+1)rho^(q-1)beta D
        +(q+1)K_c rho^q/4+q(q+1)rho^(q-1)(D beta)/4
        +5q(q-1)(q+1)rho^(q-2)beta^2/24+k^2 1_(q=0).     (S2)

Zero-prefactor terms are omitted before powers are taken. A formal
tower means W=sum_(l>=0)W_l, each W_l a real homogeneous polynomial
of degree l in X,Y with smooth periodic coefficients in s. Let J be
the real vector space of towers satisfying Lcal W=0 and both original
wall substitutions W(s,t,f_1(s,t))=W(s,-f_2(s,t),t)=0 coefficient by
coefficient. No convergence or physical realizability belongs to this
definition. Let Delta_perp=partial_X^2+partial_Y^2.

The following prescriptions define every scalar in the theorem. They
are also usable on the marked interval [0,L] without imposing endpoint
matching. Set zeta=X+iY and zetabar=X-iY, and define the real
harmonic-free inverse on a homogeneous polynomial by

    I(sum F_ab zeta^a zetabar^b)
       =sum F_ab zeta^(a+1)zetabar^(b+1)/[4(a+1)(b+1)].    (S3)

Here a,b are nonnegative integer exponents and complex-conjugate
coefficients are paired for real polynomials. Define ray vectors
v_1=(1,0), v_2=(0,1), w_1=(0,1), w_2=(-1,0). Given lower sections,
the degree-l source, lower-wall shifts and provisional polynomial are

    F_l=-sum_(q=0)^(l-2) Q_q W_(l-2-q),
    S_(i,l)=[t^l]sum_(v<l) W_v(s,t v_i+f_i(s,t)w_i),
    W_l^0=I(F_l)+[-S_(1,l)-I(F_l)(v_1)]C_l.              (S4)

An empty source sum is zero. At odd l add the unique H_l coefficient
making the second ray value -S_(2,l). At even l define sigma_l=(-1)^(l/2)
and the raw compatibility

    R_l=integral_0^(pi/2)sin(l theta)F_l(s,cos theta,sin theta)dtheta
                      +l[S_(1,l)-sigma_l S_(2,l)].       (S5)

It is necessary and sufficient for the two prescribed ray values; the
additional H_l coefficient remains free. In (S4), v in the sum is a
degree index, not either ray vector.

For a positive even origin n, set W_l=0 for l<n and W_n=h_n H_n.
Apply (S4) successively to all degrees needed in the following passes,
with the listed even harmonic coefficients and unique odd coefficients.
Every rebuild uses the full source and both full lower-wall sums.

* Pass 1: the degree n+2 additional H_(n+2) coefficient is zero.
  Construct through n+3 and set

      E_n^(1)=R_(n+4)/[(n+4)h_n],
      O_n^(1)=(n+3)/(n+2) integral_0^L (w/tau)E_n^(1).

  Assume the double-degenerate condition

      O_j^(1)=0 for every positive even j.                (D0)

  With tau!=0 and psi(L)=0 already stipulated, this is exactly the
  accepted D0 of fact 49bf9327e2f93d1d: by 5c672a0e2a039ba2,
  O_j^(1)/[j(j+3)/(j+2)] equals J_5+Z+K_new/[2(j+1)(j+3)],
  so vanishing at even j=2 and 4 already implies the displayed condition.
  The symbols J_5,Z,K_new occur here only to identify that predecessor's
  notation; (S1)--(S5) and (D0) are the independent definition used here.
  For C in R retain the entire function

      z_n(C)=h_(n+2)[C-(n+3)/(n+2)
                          integral_0^s(w/tau)E_n^(1)].     (S6)

* Pass 2: prescribe the degree n+2 harmonic as z_n(C) and the degree
  n+4 harmonic as zero. Rebuild through n+5 and set

      E_n^(2)(C)=R_(n+6)/[(n+6)h_n],
      O_n^(2)(C)=(n+5)/(n+4)integral_0^L(w^2/tau)E_n^(2)(C).

  On D0 this period is independent of C by the cited accepted fact.
  Write D_n=O_n^(2)(0). The same fact proves the existence of a unique
  real polynomial P of degree at most eight satisfying

      D_n=n(n+5)/(n+4) * P(n)/[(n+1)(n+3)(n+5)]           (S7)

  at every positive even n. This fixes P without choosing a root-finding
  procedure. Define the entire interval function, for C,C4 in R,

      y_n(C,C4)=h_(n+4)[C4-(n+5)/(n+4)
                        integral_0^s(w^2/tau)E_n^(2)(C)]. (S8)

* Pass 3: prescribe the degree n+2 harmonic as z_n(C), the degree n+4
  harmonic as y_n(C,C4), and the degree n+6 harmonic as zero. Rebuild
  every section through n+7. Define

      E_n^(3)(C,C4)=R_(n+8)/[(n+8)h_n],
      O_n^(3)(C,C4)=(n+7)/(n+6)
                        integral_0^L(w^3/tau)E_n^(3)(C,C4),
      K_n=O_n^(3)(0,0).                                  (S9)

These definitions give finite formulas even when an interval primitive
is nonperiodic. At P(n)=0 all three passes have smooth periodic lower
coefficients. To exhibit the third row explicitly, on the unit circle
write G_8=F_(n+8)/h_n with cosine coefficients G^c_(8,q) at frequency
n+q and let U_(1,8)=S_(1,n+8)/h_n,
U_(2,8)=S_(2,n+8)/(sigma_n h_n). Then its full raw formulas are

    F_(n+8)=-Q_0 W_(n+6)-Q_1 W_(n+5)-Q_2 W_(n+4)
            -Q_3 W_(n+3)-Q_4 W_(n+2)-Q_5 W_(n+1)-Q_6 W_n,
    E_n^(3)=U_(1,8)-U_(2,8)
          +G^c_(8,-6)/[14(n+1)]+G^c_(8,-2)/[10(n+3)]
          +G^c_(8,2)/[6(n+5)]+G^c_(8,6)/[2(n+7)].        (S10)

Coincident signed modes are added as polynomials, and a zero sine mode
is zero. All full polynomials at those degrees occur; (S10) is not an
angular truncation. The binomial wall sums and each Q_0,...,Q_6 are
given explicitly in the proof as well as by (S2)--(S4).

For the all-degree construction start W0=W1=0. At each even degree l>=2,
temporarily add an unknown B_l(s)H_l to W_l^0, determine its entire next
odd response, and form R_(l+2). Let R_(l+2)^0 denote that residual with
B_l=0. Define, with a real scalar b_l,

    Pi_l=integral_0^L R_(l+2)^0/(c_l h_l),
    B_l=h_l[b_l-integral_0^s R_(l+2)^0/(c_l h_l)].         (S11)

Rebuild W_l and W_(l+1) with this B_l before advancing. This defines a
formal interval tower from any full real scalar sequence (b_2,b_4,...).
No interval column is called periodic until its period equations hold.
For even i<j let A_(j,i) be Pi_(j+4) in the interval column with b_i=1
and all other constants zero. Only finitely many sections through
terminal degree j+6 enter this number.

If P is not identically zero, let its complete positive even root set be
A_P={n_1<...<n_r}, with 0<=r<=8. Construct a real r by r matrix M as
follows. Process even j from 2 through n_r. Maintain all lower sections
and all pending constants, and apply the scalar equations

    D_j b_j+sum_(i<j; i even) A_(j,i)b_i=0.              (S12)

At a non-root replace b_j in every descendant by
-D_j^(-1)sum_(i<j)A_(j,i)b_i. At a root j=n_a keep b_j=lambda_a,
and retain the remaining equation on earlier lambda's as row a of M.
Retain zero rows. For r=0 define M as the empty matrix on R^0.
This is a finite construction conditional on the specified exact root
set; it makes no claim of an effective finite procedure deciding zeros
of arbitrary black-box smooth functions.

**Theorem (one whole candidate).** Under the preceding hypotheses:

1. The raw third residual is (n+8)h_n E_n^(3). Adding
   v_n H_(n+6), together with its entire degree n+7 response
   -(n+6)v_n[a C_(n+7)+e H_(n+7)], gives precisely

       L_(n+6)v_n+(n+8)h_n E_n^(3)(C,C4)=0,
       v_n=h_(n+6)[C6-(n+7)/(n+6)
                        integral_0^s(w^3/tau)E_n^(3)],    (S13)

   with C6 any real scalar. At P(n)=0 this function is smooth periodic
   exactly when O_n^(3)(C,C4)=0. For every eta in R the complete
   propagated differences obey

       y_n(C+eta,C4)-y_n(C,C4)=eta z_(n+2)(0),
       O_n^(3)(C+eta,C4)-O_n^(3)(C,C4)=eta D_(n+2),
       O_n^(3)(C,C4+eta)-O_n^(3)(C,C4)=eta O_(n+4)^(1)=0. (S14)

   These are identities for the marked-interval prescriptions; their
   periodic uses require the stated completed lower periods. In
   particular, when P(n)=P(n+2)=0 the full third obstruction K_n is
   independent of both old constants. Put

       J9=integral_0^L(w^3/tau)(f_(1,9)-f_(2,9)),
       B_n^(3)=integral_0^L(w^3/tau)
          [E_n^(3)(0,0)|_(f_(1,9)=f_(2,9)=0)]/n.

   The restriction means coefficient extraction in the formula, not
   a change of the original obstacles. Then

       K_n=n(n+7)/(n+6)[J9+B_n^(3)],

   and the complete eighth-wall part of B_n^(3) is
   6 integral_0^L(w^3/tau)[e f_(1,8)+a f_(2,8)]. Every other term is
   included in (S2)--(S10); no remainder is suppressed.

2. In the entire interval construction the residual dependence on B_l
   is L_l B_l, so (S11) solves it pointwise. Pi2=Pi4=0 on D0, and
   for every even j>=2 its next delayed period is exactly (S12):

       Pi_(j+4)=D_j b_j+sum_(i<j; i even)A_(j,i)b_i.      (S15)

   There is no b_(j+2) or b_(j+4) term. This identity holds on the
   interval parameter space, including columns not individually
   periodic. It retains all forced intervening sections and their
   s derivatives. Its non-root substitution divides only by a nonzero
   D_j, never by a resonant diagonal.

3. For P not identically zero, M is strictly lower triangular and the
   map taking a formal periodic tower to (b_(n_1),...,b_(n_r)) is a
   real linear isomorphism

                        J  ->  ker M.                   (S16)

   Hence dim_R J=r-rank M. The empty-root case gives J={0}.
   M uses only the finite operations (S2)--(S12) through terminal
   degree n_r+6, when r>0. Every vector of ker M has a unique formal
   extension through all later degrees: each later D_j is nonzero
   and determines its pending b_j without a new condition on the
   root parameters. After the row at degree j+6, coefficients through
   j+1 are stabilized. All derivatives at 0,L match because each
   completed lower forcing is itself smooth periodic. This is a
   statement about formal towers; it supplies no convergence estimate.

4. Suppose n<m are the only roots in [n,m], and lower constants vanish.
   For intermediate even j set

       t_n=1, t_j=-D_j^(-1)sum_(n<=i<j)A_(j,i)t_i,
       Gamma_(n,m)=sum_(n<=i<m)A_(m,i)t_i.                (S17)

   Equivalently, with j_0=n,

       Gamma_(n,m)=A_(m,n)
        +sum_(ell=1)^((m-n)/2-1)(-1)^ell
          sum_(n<j_1<...<j_ell<m; all even)
          A_(m,j_ell) product_(v=1)^ell A_(j_v,j_(v-1))
                         /product_(v=1)^ell D_(j_v).     (S18)

   For adjacent roots Gamma_(n,n+2)=K_n. This is the complete
   reduced coupling, including the forced non-root columns. If the
   entire root set is {n,m}, M has just this one possibly nonzero
   entry. If it vanishes, dim_R J=2 and no later non-root period
   reduces that formal dimension.

5. For the original pair, far-field equality implies that the actual
   real phase space span_R{Re U_1,Im U_1} maps injectively into J and
   has real dimension two. Thus, when P is not identically zero,

       r-rank M<=1  =>  F_1 is not identical to F_2.       (S19)

   In particular (S19) excludes a pair whose complete root set is
   {n,m} and whose Gamma_(n,m) is nonzero, including the adjacent
   test K_n!=0. The rank condition is an additional exact geometric
   test. It is not asserted to follow from equal data, D0, or P!=0.

If P is identically zero, assertions 1--2 still hold, with D_j=0 at
every even j. There is no last root and assertions 3--5 about the
finite matrix do not apply. No rank, geometric nonvanishing, analytic
boundary, factorial derivative bound, hidden-fluid equality, extension
of the physical PDE through material, or general CB uniqueness is
asserted. All physical fields and complete sources belong to the
original own exteriors and the prescribed single unit plane.


context compacted
codex
The first three cited facts support the recurrence, the lower-period collapse, and the responses to the two earlier constants. I’m now checking the actual-phase entrance and the new reflection and primitive arguments that drive the third-period conclusion.
exec
/bin/bash -lc "sed -n '1,110p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded

exec
/bin/bash -lc "sed -n '1,220p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

exec
/bin/bash -lc "sed -n '317,425p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Formal signed columns and the full Green identity

First choose any positive even n and put m=-n-6. Construct both finite
columns through relative degree five using (1)--(4), initially with
C=0. At m none of m+1,...,m+5 vanishes. A mode of degree m+j and
frequency m+q means R^(m+j)cos((m+q)theta) or its sine on R>0.
It is a finite Laurent expression in the transverse coordinates.
Negative degrees are mathematical test functions only.

The Laplacian multiplier is still (j-q)(2m+j+q). Taylor substitution
of a negative integer complex power uses the same finite
falling-factorial coefficients in (3). All normalized lower PDE and
wall identities are rational coefficient identities in n, and hold
at every positive even n by fact 49bf. Clearing their denominators
extends these identities to m. Hence both columns solve EVERY lower
equation needed here, including the forced relative degree-four
compatibility. The entire Z_m is periodic because I0,IR,w are periodic.
The signed column has not been replaced by a homogeneous one.

Call the two columns A and B. Their leading terms are
h_n R^n sin(n theta) and h_m R^m sin(m theta). Put r_n=n+6=-m,
r_m=m+6=-n and sigma_j=(-1)^(j/2). Then
sigma_m=-sigma_n, sigma_(r_n)=sigma_m, sigma_(r_m)=sigma_n.
Let G_n,G_m denote the full NEXT bulk sources and S_n,i,S_m,i
the first unused wall coefficients. More precisely,

 L A=-G_n+terms of degree >=n+5,
 L B=-G_m+terms of degree >=m+5,

where G_n has degree n+4, and the wall residuals start at n+6 and
m+6 respectively. Their raw compatibilities are

 R_n=Pi_(r_n)G_n+r_n(S_n,1-sigma_m S_n,2)=r_n h_n E_n,
 R_m=Pi_(r_m)G_m+r_m(S_m,1-sigma_n S_m,2)=r_m h_m E_m,             (5)

where Pi_j means integration against sin(jtheta) on [0,pi/2].
The projection formula follows by angular integration by parts even
for the signed Laurent functions. The actual wall graph parameter
and polar radius differ by a factor 1+O(R^2); the first unused
wall coefficient is therefore unchanged.

In the coordinates (s,X,Y), set v=(1,tau Y,-tau X), so D=v dot grad
and div v=0. The REAL multiplication potential in (1) cancels in

 B L A-A L B=div J,
 J=B grad_perp A-A grad_perp B
                       +v h^(-2)(B D A-A D B).                  (6)

The transverse gradient has zero s component. Formula (6) is an exact
product-rule identity for the full tubular operator.

Integrate over the ACTUAL moving angular sector between the two walls
and the WHOLE periodic s circle, then take the coefficient of R^(-1)
in the radial integrand. This can be justified by applying the product
rule on a small annular sector and comparing its finite Laurent
expansion. There is no logarithmic term in any coefficient involved.
A radial total derivative has zero R residue. The complete s derivative
integrates to zero by periodicity, including the two forced primitives.
Differentiating the moving angular endpoints supplies exactly the
lateral conormal terms of the actual walls.

On the first wall the outward-fluid leading normal derivatives of A,B
are -n h_n R^(n-1),-m h_m R^(m-1). On the second they are
n sigma_n h_n R^(n-1),m sigma_m h_m R^(m-1).
The residue of the lateral flux is consequently

 m h_m(S_n,1-sigma_m S_n,2)
                 -n h_n(S_m,1-sigma_n S_m,2).                   (7)

No other lateral term contributes to this coefficient. Every wall value
of lower degree is zero. Corrections to the transverse normal or measure
raise degree. In the D conormal term, v dot normal is O(R), whereas a
leading transverse derivative lowers degree by one; that contribution
is at least two degrees higher. Corrections to wall tangential motion
also raise degree because f_i=O(R^2).

The first volume residuals paired with the opposite leading terms are
the only terms of degree -1 after multiplication by the polar measure R.
Since sin(mtheta)=-sin(r_n theta) and
sin(ntheta)=-sin(r_m theta), their angular coefficient is

 h_m Pi_(r_n)G_n-h_n Pi_(r_m)G_m.                              (8)

Moving the endpoints by O(R) changes only higher powers here.
Equating (7) and (8) and using r_n=-m,r_m=-n gives

 integral_0^L [h_m R_n-h_n R_m]ds=0.                           (9)

The exact normalization is

 h_n h_m=|tau(0)|/|tau| exp(4psi)=tau(0)rho2.

Inserting (5) into (9) gives
nm tau(0)[F(m)-F(n)]=0. The factor is nonzero. Thus F(n)=F(-n-6)
at all positive even n. Both sides are the accepted rational expressions;
clearing denominators gives a polynomial with infinitely many roots,
which is the zero polynomial. This proves the proposed rational reflection.

All lower-state terms, both wall orientations, and the full bulk operator
have appeared explicitly. There is no discarded correction on D0.
An arbitrary smooth periodic last representative adds the normalized
integral of a full transport derivative, which is zero by fact 49bf's
constant/representative law. An earlier integration constant contributes
the complete shifted first column and its accepted zero first period.
These facts permit arbitrary legal representatives in the pairing.

## 3. Highest COMPLETE coefficients and their exact derivative primitives

The accepted response to C is zero after the full period. We may therefore

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "sed -n '423,535p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 3. Highest COMPLETE coefficients and their exact derivative primitives

The accepted response to C is zero after the full period. We may therefore
choose the following rational, n-dependent constant for calculation:

 C=-n^2(n+3)/(n+2)Lambda(0)-n/(n+2)V_old(0),

where Lambda=w(a^2-e^2)/2 and V_old=w Vaux. This is an allowed homogeneous
constant for each physical n and an algebraic choice in the rational
extension. Write A2=(a^2-e^2)/2. The entire forced coefficient becomes

 Z_n=-n(n+3)/(n+2)I-n^2(n+3)/(n+2)A2
                       -2n/((n+1)(n+2))J-n/(n+2)Vaux.          (10)

In particular, through the powers required for the high coefficient,

 Z_n=-A2 n^2-(A2+I)n+(2A2-I-Vaux)
                        +(-4A2+2I-2J+2Vaux)n^(-1)+O(n^(-2)).
                                                                    (11)

This expansion keeps the primitive J even though it cancels from the
final high coefficients.

Every expression [n^j] in this proof and its coefficient certificate
denotes [n^j]_(n=infinity), the Laurent coefficient of the indicated
rational function at parameter infinity. For nonnegative j this is the
coefficient of its polynomial part, not a Taylor coefficient at n=0.
The separate Res_(n=-1) operation in Section 5 means the coefficient of
(n+1)^(-1) in the local Laurent expansion at that finite parameter pole.

Here is a finite algebraic way to check the expansion without inferring
anything from sampled n. For the relative section j retain powers
n^p with p>=j-3. Use

 [(j-q)(2n+j+q)]^(-1)
 =sum_(r>=0) (-1)^r(j+q)^r /
                       [(j-q)2^(r+1)n^(r+1)]                 (12)

through exactly the needed power, the finite polynomial (3), and the
differentiation rule tau'=-2l tau. Only (11) is needed from Z_n.
Every discarded term in a wall shift of degree 6 has degree at most 2
in n. A particular inverse increases n degree by at most one from its
input, while its relative degree increases by at least two. Thus a term
discarded in any earlier row also cannot reach [n^3]E_n through a later
bulk or wall step. This proves that the truncation is EXACT for e6,e5,e4,e3.

COEFFICIENT_CERTIFICATE.txt prints the separate complete wall and bulk
coefficients produced by these finite rules. In that certificate
a1,a2,... denote s derivatives (not the obstacle indices);
k2=k^2, l=ell0, I=I0/w, V=Vaux. It is a finite algebraic certificate,
not numerical evidence or an appeal to a computation being rerun.
For its two top rows the table is particularly short:

 power 6: wall=0, bulk=0;
 power 5: wall=-ae(a^2-e^2)(u^2-tau^2)/12,
          bulk= ae(a^2-e^2)(u^2-tau^2)/12.

At power four the terms containing I, all curvature terms, v, l,
u' and mixed derivatives cancel between the two printed columns.
Their sum is exactly

 e4=-tau[u(a^4-6a^2e^2+e^4)
                  +a^3a'-3aa'e^2-3a^2ee'+e^3e']/6
    =-tau(H'+4uH)/24.                                      (13)

For clarity the remaining power-three sum has the following fully
expanded numerator; a prime notation replaces the derivative suffixes
of the certificate:

 -12e3=
 36I a^2 tau u+12I aa'tau-24I e^2 tau u-12I ee'tau
       +12I'a^2tau-6I'e^2tau
 +12a^5e+13a^4tau u-18a^4v+4a^3a'tau+12a^3e^3
       +6a^3e tau^2+12a^3e u^2+12a^3e'u-12a^3g
 +18a^3tau u y+6a^3u^2x+12a^2a'eu+6a^2a'e'
       +6a^2a'tau y+6a^2a'u x-12a^2ce-6a^2d1+6a^2d2
 -63a^2e^2tau u-18a^2e^2v-24a^2ee'tau
       +18a^2e tau u x-6a^2e u^2y+6a^2e'tau x-6a^2e'u y
 -6a^2tau^2v+3a^2tau^2xy+6a^2tau u x^2-6a^2tau u y^2
       -6a^2u^2v-3a^2u^2xy-6a^2u v'
 -30aa'e^2tau-48ae tau u v-12ae tau v'
       -12ae'tau v-12a'e tau v+10e^4tau u+10e^3e'tau.        (14)

Substituting the displayed COMPLETE B in Section 1 reorganizes (14) as

 e3=-tau[(I(a^2-e^2/2))'+4uI(a^2-e^2/2)]
       +tau I(aa'+u a^2)+(a^2/2)Q0scalar
       +5e4+tau[(aev)'+4u aev].                            (15)

This is an equality before integrating. For example its d1,d2 terms
are a^2(d1-d2)/2; its c,g terms are a^2(ag+ec); the u^2 and u-derivative
groups are respectively the complete u^2 and u groups in a^2B/2.
The residual pure a,e groups are precisely 5e4 and the derivative of aev.
Equation (14), together with the full definition of B, checks every group.

Since w'=2uw and I0'=w Q0scalar/tau,

 w^2 I(aa'+u a^2)+w^2 a^2 Q0scalar/(2tau)
                         =(I0 w a^2/2)'.

Multiplying (13),(15) by rho2 yields exactly the derivative formulas
in STATEMENT.md. The second primitive can also be shortened to

             rho2 e3=[w^2(aev-A2 I-5H/24)]'.                (16)

Every function in (16) is periodic on D0. Therefore these terms have
ZERO complete periodic integral, with no sign assertion.

## 4. Exact rational form and its actual two-origin consumer

Fact 49bf gives a denominator dividing (n+1)(n+3)(n+5) and numerator
degree at most eight. Set z=n+3. Reflection says that F is even in z.
The denominator is z(z^2-4), an odd polynomial in z; its numerator is

exec
/bin/bash -lc "rg -n 'FI|FC|T0|H6|133|K0|n\\+8|third' ../fact_graph/facts/aa913544e84338bb.md ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/49bf9327e2f93d1d.md:548:complete third section including its z_n response.
../fact_graph/facts/49bf9327e2f93d1d.md:654: degree m+3:     eta times the accepted complete canonical third
../fact_graph/facts/49bf9327e2f93d1d.md:657:To check the third line, its only PDE source is -Q0(eta h_m H_m).
../fact_graph/facts/49bf9327e2f93d1d.md:664:section. Odd uniqueness proves equality with the entire third
../fact_graph/facts/49bf9327e2f93d1d.md:694:function (2). It says nothing about any n+8 row.
../fact_graph/facts/aa913544e84338bb.md:11:# Full third transport and finite classification of the periodic formal kernel
../fact_graph/facts/aa913544e84338bb.md:14:AUTHOR_UNVERIFIED; prepared as one whole review object. The only accepted
../fact_graph/facts/aa913544e84338bb.md:161:      E_n^(3)(C,C4)=R_(n+8)/[(n+8)h_n],
../fact_graph/facts/aa913544e84338bb.md:168:coefficients. To exhibit the third row explicitly, on the unit circle
../fact_graph/facts/aa913544e84338bb.md:169:write G_8=F_(n+8)/h_n with cosine coefficients G^c_(8,q) at frequency
../fact_graph/facts/aa913544e84338bb.md:170:n+q and let U_(1,8)=S_(1,n+8)/h_n,
../fact_graph/facts/aa913544e84338bb.md:171:U_(2,8)=S_(2,n+8)/(sigma_n h_n). Then its full raw formulas are
../fact_graph/facts/aa913544e84338bb.md:173:    F_(n+8)=-Q_0 W_(n+6)-Q_1 W_(n+5)-Q_2 W_(n+4)
../fact_graph/facts/aa913544e84338bb.md:216:1. The raw third residual is (n+8)h_n E_n^(3). Adding
../fact_graph/facts/aa913544e84338bb.md:220:       L_(n+6)v_n+(n+8)h_n E_n^(3)(C,C4)=0,
../fact_graph/facts/aa913544e84338bb.md:234:   particular, when P(n)=P(n+2)=0 the full third obstruction K_n is
../fact_graph/facts/aa913544e84338bb.md:318:# Complete third row and delayed elimination of origin constants
../fact_graph/facts/aa913544e84338bb.md:321:**AUTHOR_UNVERIFIED.** No part of the new result below has a new fact_id.
../fact_graph/facts/aa913544e84338bb.md:362:coefficient. The third row uses all orders through nine.
../fact_graph/facts/aa913544e84338bb.md:584:0 modulo 4. All sine projections are zero. For r=n+8 this selects
../fact_graph/facts/aa913544e84338bb.md:586:division by r. Since sigma_(n+8)=sigma_n, the wall sign is a
../fact_graph/facts/aa913544e84338bb.md:589:  R_n^(3)=(n+8)h_n E_n^(3).                              (13)
../fact_graph/facts/aa913544e84338bb.md:607:Thus the complete third transport, including the odd response, is
../fact_graph/facts/aa913544e84338bb.md:609:  L_(n+6)v_n+(n+8)h_n E_n^(3)=0.                         (14)
../fact_graph/facts/aa913544e84338bb.md:641:z_m(0), third section INCLUDING its response, fourth section with
../fact_graph/facts/aa913544e84338bb.md:742:Here the third row fixes the older constant
../fact_graph/facts/aa913544e84338bb.md:747:This section describes the all-degree algebra that the complete third
../fact_graph/facts/aa913544e84338bb.md:927:third-row chain for origin n+2. It need NOT be a periodic admissible
../fact_graph/facts/aa913544e84338bb.md:1033:kernel conclusion of this section do not apply. The third-row

exec
/bin/bash -lc 'rg --files runs/20261014T141341Z_88d853339ae1' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
runs/20261014T141341Z_88d853339ae1/log.md

codex
The two entrance facts apply after translating the frame convention, and the two-root algebra gives the stated \(49/33\) bound. The denominator audit also accounts for the possible poles. I’m checking the coefficient identities that are needed to turn that rational form into \(\Delta=0\).
exec
/bin/bash -lc "sed -n '572,693p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 5. The COMPLETE remaining pole coefficient

This section evaluates the coefficient that could still carry a P-zero
rigidity. It does not append a higher period.

Define Qhat_a^- by setting n=-1 in the complete coefficient operators
of Section 1. Thus T^- at offset q has l as its logarithmic derivative
and signed frequency q-1. This is parameter-residue algebra only;
n=-1 is NOT interpreted as a physical or signed even origin.
Keep the offset tags distinct throughout this parameter residue. At the
odd parameter -1 the normalized even-origin wall formulas are not actual
ray traces, so coincident positive/negative trigonometric functions must
not be used to impose an extra physical wall equation. Only the rational
coefficient prescription is continued at this pole.

Let Vlead have only offset zero, pair (0,1), and let A_0=A_1=0.
For j=2,3,4,5 define

 G_j^res=-sum_(a=0)^(j-2)Qhat_a^- A_(j-2-a),
 Edge_j=-Qhat_(j-2)^- Vlead.

For q=2-j,4-j,...,j-2 prescribe particular residue pairs

 p_(j,2-j)^res=(Edge_j)_(2-j)/[2(j-(2-j))],
 p_(j,q)^res=(G_j^res)_q/[(j-q)(j+q-2)]  for q>2-j.       (18)

At the first offset G_j^res is zero: every incoming residue begins at
relative degree two and has offset at least 4-j after the raising
operator. The only regular source that can reach 2-j is the origin
Vlead. Therefore (18) is the residue of its simple n+1 divisor.
There is no divided zero or omitted pole.

Define U_i,k^res by the complete finite wall sums (3), with the A_j
in place of V_j and D_(j,q,h)(-1) in place of D_(j,q,h)(n).
Append the cosine and odd sine harmonics by the SAME wall formulas
of Section 1. The even sine residues are

                 (A_2)^s_2=2J,   (A_4)^s_4=0.           (19)

For example the first particular is (A_2)^s_0=-Vstar/4 and
(A_2)^c_0=0. The latter zero uses 2tau l+tau'=0.
Equations (18)--(19) include all derivatives of J and all forced
odd responses; no pole state is made homogeneous.

Set

 G_6^res=-sum_(a=0)^4Qhat_a^- A_(4-a), Edge_6=-Qhat_4^- Vlead,

 Rminus=U_1,6^res+U_2,6^res
       +(Edge_6)^c_(-4)/10+(G_6^res)^c_0/12+(G_6^res)^c_4/8.   (20)

This is the entire Res_(n=-1)E_n. The rational denominator audit in
fact 49bf ensures all poles are simple. Formula (18) also proves this
directly at the pole in question. All quantities in (20) are finite
arithmetic operations and s derivatives on the original coefficients.

The residue of F at -1 is -integral rho2 Rminus, since 1/n=-1 there.
The residue of 1/((n+1)(n+5)) is 1/4. This proves (C).

Only residue sections starting at relative degree two can enter the
wall sums. Consequently sixth and seventh wall coefficients do not
enter (20). The fifth coefficients can enter only by the first wall
shift of A_2. Its two sine tags give

 Rminus|_fifth=Vstar(d1+d2)/4+2J(d1-d2).                 (21)

Indeed D_(2,0,1)(-1)=-1 and its sine residue is -Vstar/4;
D_(2,2,1)(-1)=1 and its sine residue is 2J. The latter tag has the
opposite second-wall sine sign. No earlier residue contains a fifth
coefficient. This proves the full contribution (D) without setting
any physical wall coefficient independently.

For a compact integration-by-parts version, expand the FINITE (20) as

 Rminus=H0+A0J+A1J'+A2J''+A3J''',

where H0,A0,...,A3 are obtained by ordinary coefficient extraction.
This extraction is from the formula, not a change to the original J.
The full expanded expression is printed in FULL_POLE_EXPANSION.txt.
For checking the highest derivative terms,

 A3=tau/16,
 A2=-ae/2-ax/4+ey/4-ltau/8+tau u/8+v/4+xy/8,

 A1=6a^2tau-3e^2tau+(ae)'-l ae
    -alx/2-ax'/4+a'x/2+9a tau y/4
    +ely/2+ey'/4-e'y/2+9e tau x/4
    +tau(k^2+l^2-l'-9tau^2)/16-ltau u/4+tau u'/4
    +(lv-v')/2+lxy/4+(xy)'/8+tau(49x^2-47y^2)/64.

Let Dstar z=-z'-(4u+2l)z; this is the exact adjoint of s
differentiation under rho2 ds. Substitution of (18)--(20) gives

 A0+Dstar A1+Dstar^2 A2+Dstar^3 A3
       =2Q0scalar+R/2+tau(Hc'+2uHc),                     (22)

 Hc=-5a^2+2e^2-Vaux-Vstar/16+tau^2/2-lu/2-u^2-u'/4.

The full polynomial in the appendix and the definitions of B,R,Vaux
make (22) a finite displayed differential identity. Its terms
in a'',e'',v'' cancel against -tau(Vaux'+2uVaux); its remaining
curve-only difference is

 -tau/32 [4k^2u+4l^2u+4ll'+72l tau^2+32lu^2+16lu'
   +20l'u+2l''-36tau^2u+64u^3+80uu'
                          +uKc+8u''+xx'+yy'],

which equals tau(D+2u)[-Vstar/16+tau^2/2-lu/2-u^2-u'/4].
This displays the final cancellation explicitly.

Now integrate (22) against rho2 J. Periodicity and the actual primitive
identities give

 integral rho2 J R=integral IR IR'=0,
 integral rho2 J Q0scalar=integral IR I0'
                                      =-integral rho2 I R,
 integral rho2 J tau(Hc'+2uHc)=-integral rho2 Hc R.

Combining these with (20) proves the complete formula (E).

## 6. What P identically zero actually requires, and the sign test


exec
/bin/bash -lc "sed -n '625,676p' ../fact_graph/facts/aa913544e84338bb.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
uniqueness fixes degree m+3. Therefore the entire Pass-2 difference
is the first-row chain for origin m. Pointwise,

  Delta_C E_n^(2)=eta w^(-1) E_m^(1).                    (15)

This is a raw-residual identity, not just the already accepted zero
period. Substitution into (9), with zero difference of initial C4,
gives

  Delta_C y_n
    =-eta h_(m+2)(m+3)/(m+2) integral_0^s(w/tau)E_m^(1)
    =eta z_m(0).                                        (16)

Consequently the Pass-3 differences in degrees m,...,m+5 are,
respectively, eta times the complete second-row sections for origin m:
its leading section, first odd response, second section INCLUDING
z_m(0), third section INCLUDING its response, fourth section with
free sine coordinate zero, and its full fifth section.
This follows successively from the identical sources, the same
harmonic-free inverse, both ray values, and the stated even coordinate.
No old function has been deleted. In particular

  Delta_C E_n^(3)=eta w^(-1)E_(n+2)^(2)(0).              (17)

For a change C4 to C4+eta, the difference starts at m=n+4
as eta h_m H_m. Degrees m+1,m+2,m+3 are precisely its
complete first-row chain, since the degree n+6 free sine is zero.
The same reasoning gives

  Delta_C4 E_n^(3)=eta w^(-2)E_(n+4)^(1).                (18)

Multiplying (17),(18) by the weight in (12) proves the exact laws

  O_n^(3)(C+eta,C4)-O_n^(3)(C,C4)=eta O_(n+2)^(2),
  O_n^(3)(C,C4+eta)-O_n^(3)(C,C4)=eta O_(n+4)^(1)=0.   (19)

For the first line, (n+7)/(n+6)=(m+5)/(m+4) at m=n+2;
for the second it equals (m+3)/(m+2) at m=n+4.
Equivalently both shifted raw residuals have the same denominator
c_(n+6)h_(n+6). There is no missing normalization ratio.

A different legal periodic particular changes the representation by
a periodic sine harmonic together with its entire odd response.
At the last free degree its raw change is L_(n+6)chi, whose
normalized period is integral(chi/h_(n+6))'=0. At the two earlier
degrees it changes the constants or their forced representatives,
which are covered by (15)--(19). On the adjacent-root layer these
periods are unchanged. The canonical formulas above avoid any
representative ambiguity when computing the test.

## 5. The actual adjacent-root test and its limitation


exec
/bin/bash -lc "rg -n -i 'do not cite|prohibit|forbidden' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "rg -n 'truncated|## W3|## B3|W3\\[3\\]|R_genW3_3|## statement|## Statement|Run_id' runs/20261014T141341Z_88d853339ae1/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
 succeeded in 0ms:
16:Run_id: 20261014T141341Z_88d853339ae1. Statement: # Complete third-period remainder and original two-origin source restriction
1151:## W3
1164:W3[3] = -49/192*tau**6*a*e - 5/192*tau**6*a*x + 5/192*tau**6*e*y + 1/32*tau**6*v + tau**5*a**2*l - 39/64*tau**5*a**2*u + 1/16*tau**5*a*a1 + 1/4*tau**5*a*l*y - 35/64*tau**5*a*u*y - 5/192*tau**5*a*y1 - 5/8*tau**5*e**2*l + 27/64*tau**5*e**2*u - 1/16*tau**5*e*e1 + 1/4*tau**5*e*l*x - 35/64*tau**5*e*u*x - 5/192*tau**5*e*x1 + 15/128*tau**5*u*x**2 - 15/128*tau**5*u*y**2 - 1/8*tau**5*u*I - 1/32*tau**5*u*V + 1/64*tau**4*k2*a*e + 281/48*tau**4*a**3*e - 169/192*tau**4*a**3*x + 31/6*tau**4*a**2*e*y + 75/32*tau**4*a**2*v - 27/16*tau**4*a**2*x*y + 341/48*tau**4*a*e**3 - 17/4*tau**4*a*e**2*x - 133/192*tau**4*a*e*l**2 + 37/16*tau**4*a*e*l*u + 23/192*tau**4*a*e*l1 + 3/32*tau**4*a*e*u**2 - 7/32*tau**4*a*e*u1 + 49/256*tau**4*a*e*x**2 + 49/256*tau**4*a*e*y**2 + 9/32*tau**4*a*e1*l - 15/16*tau**4*a*e1*u - 7/64*tau**4*a*e2 + 5/16*tau**4*a*g - 21/32*tau**4*a*l*u*x - 13/48*tau**4*a*u**2*x + 1/64*tau**4*a*u*x1 - 1/64*tau**4*a*u1*x - 1/3*tau**4*a*v*y + 11/32*tau**4*a*x**3 + 3/32*tau**4*a*x*y**2 - 5/6*tau**4*a*x*I - 1/8*tau**4*a*x*V + 9/32*tau**4*a1*e*l - 15/16*tau**4*a1*e*u + 5/16*tau**4*a1*u*x - 7/64*tau**4*a2*e + 83/64*tau**4*e**3*y + 35/32*tau**4*e**2*v - 17/16*tau**4*e**2*x*y + 5/16*tau**4*e*c + 21/32*tau**4*e*l*u*y + 13/48*tau**4*e*u**2*y - 1/64*tau**4*e*u*y1 + 1/64*tau**4*e*u1*y - 1/6*tau**4*e*v*x + 5/32*tau**4*e*x**2*y - 11/32*tau**4*e*y**3 - 5/6*tau**4*e*y*I - 1/8*tau**4*e*y*V - 5/16*tau**4*e1*u*y + 1/8*tau**4*c*x - 1/8*tau**4*g*y + 1/32*tau**4*d1 - 1/32*tau**4*d2 + 15/32*tau**4*l*u*v - 3/16*tau**4*u**2*v - 1/2*tau**4*u**2*x*y - 1/8*tau**4*u*v1 - 5/64*tau**4*u1*v - 7/32*tau**4*v*x**2 - 7/32*tau**4*v*y**2 + 1/32*tau**3*k2*a**2*u - 1/32*tau**3*k2*e**2*u + 67/6*tau**3*a**4*l - 113/8*tau**3*a**4*u - 89/12*tau**3*a**3*a1 + 221/32*tau**3*a**3*l*y - 2065/192*tau**3*a**3*u*y - 53/32*tau**3*a**3*y1 - 13/2*tau**3*a**2*a1*y + 17/2*tau**3*a**2*e**2*l - 47/8*tau**3*a**2*e**2*u + 31/4*tau**3*a**2*e*e1 - 19/4*tau**3*a**2*e*l*x + 1541/64*tau**3*a**2*e*u*x + 1/12*tau**3*a**2*e*x1 - 3/2*tau**3*a**2*e1*x + 5/32*tau**3*a**2*l**2*u - 23/16*tau**3*a**2*l*u**2 - 1/2*tau**3*a**2*l*u1 - 7/4*tau**3*a**2*l*x**2 - 5/4*tau**3*a**2*l*y**2 - tau**3*a**2*l*I - 1/32*tau**3*a**2*l1*u + 37/48*tau**3*a**2*u**3 + 31/32*tau**3*a**2*u*u1 - 665/384*tau**3*a**2*u*x**2 + 2503/384*tau**3*a**2*u*y**2 - 51/8*tau**3*a**2*u*I - 3/4*tau**3*a**2*u*V + 1/24*tau**3*a**2*u2 + 13/16*tau**3*a**2*x*x1 - 1/16*tau**3*a**2*y*y1 - 5/2*tau**3*a**2*I1 - 1/4*tau**3*a**2*V1 - 25/2*tau**3*a*a1*e**2 + 3/16*tau**3*a*a1*e*x - tau**3*a*a1*l*u + 1/16*tau**3*a*a1*u1 + 17/16*tau**3*a*a1*x**2 + 1/16*tau**3*a*a1*y**2 - 9/4*tau**3*a*a1*I - 1/4*tau**3*a*a1*V + 3/16*tau**3*a*a2*u - 1/2*tau**3*a*e**2*l*y + 1341/64*tau**3*a*e**2*u*y - 9/8*tau**3*a*e**2*y1 + 11/16*tau**3*a*e*e1*y - 2*tau**3*a*e*l*v + tau**3*a*e*l*x*y + 3/2*tau**3*a*e*u*v + 3/4*tau**3*a*e*u*x*y + 1/2*tau**3*a*e*v1 - 7/24*tau**3*a*e*x*y1 - 5/24*tau**3*a*e*x1*y - tau**3*a*e1*v + 3/4*tau**3*a*e1*x*y + tau**3*a*c*u + 1/4*tau**3*a*c1 + 9/8*tau**3*a*l*u**2*y + tau**3*a*l*v*x - tau**3*a*l*y*I + 13/96*tau**3*a*u**3*y - 41/96*tau**3*a*u**2*y1 - 9/16*tau**3*a*u*u1*y - 43/16*tau**3*a*u*v*x - 1/32*tau**3*a*u*x**2*y - 13/32*tau**3*a*u*y**3 + 29/8*tau**3*a*u*y*I + 1/8*tau**3*a*u*y*V - 11/48*tau**3*a*v*x1 - 1/2*tau**3*a*v1*x + 1/4*tau**3*a*y*I1 + 1/24*tau**3*a*y1*I + 3/16*tau**3*a1**2*u - 13/8*tau**3*a1*e**2*y + tau**3*a1*e*v - 1/4*tau**3*a1*e*x*y + 1/4*tau**3*a1*c - 9/16*tau**3*a1*u**2*y - 5/8*tau**3*a1*v*x - 14/3*tau**3*e**4*l + 17/2*tau**3*e**4*u + 37/6*tau**3*e**3*e1 + 85/32*tau**3*e**3*l*x - 457/192*tau**3*e**3*u*x - 79/96*tau**3*e**3*x1 - 15/4*tau**3*e**2*e1*x - 5/32*tau**3*e**2*l**2*u + 17/16*tau**3*e**2*l*u**2 + 1/4*tau**3*e**2*l*u1 + 3/8*tau**3*e**2*l*x**2 + 7/8*tau**3*e**2*l*y**2 - tau**3*e**2*l*I + 1/32*tau**3*e**2*l1*u - 35/48*tau**3*e**2*u**3 - 17/32*tau**3*e**2*u*u1 - 983/384*tau**3*e**2*u*x**2 + 745/384*tau**3*e**2*u*y**2 - 31/8*tau**3*e**2*u*I - 1/2*tau**3*e**2*u*V - 1/48*tau**3*e**2*u2 + 1/8*tau**3*e**2*x*x1 - 1/2*tau**3*e**2*y*y1 - 5/4*tau**3*e**2*I1 - 1/8*tau**3*e**2*V1 + tau**3*e*e1*l*u - 1/16*tau**3*e*e1*u1 + 7/16*tau**3*e*e1*x**2 - 17/16*tau**3*e*e1*y**2 - 9/4*tau**3*e*e1*I - 1/4*tau**3*e*e1*V - 3/16*tau**3*e*e2*u - tau**3*e*g*u - 1/4*tau**3*e*g1 + 9/8*tau**3*e*l*u**2*x + tau**3*e*l*v*y + tau**3*e*l*x*I + 13/96*tau**3*e*u**3*x - 41/96*tau**3*e*u**2*x1 - 9/16*tau**3*e*u*u1*x - 27/16*tau**3*e*u*v*y + 3/32*tau**3*e*u*x**3 - 33/32*tau**3*e*u*x*y**2 - 21/8*tau**3*e*u*x*I - 1/8*tau**3*e*u*x*V - 11/48*tau**3*e*v*y1 - 1/2*tau**3*e*v1*y + 1/4*tau**3*e*x*I1 - 1/24*tau**3*e*x1*I - 3/16*tau**3*e1**2*u - 1/4*tau**3*e1*g - 9/16*tau**3*e1*u**2*x - 5/8*tau**3*e1*v*y - 1/8*tau**3*c*u*y - 1/8*tau**3*g*u*x + 3/8*tau**3*l*u**2*I - 21/64*tau**3*u**3*x**2 + 21/64*tau**3*u**3*y**2 + 1/24*tau**3*u**3*I + 5/48*tau**3*u**3*V - 1/4*tau**3*u**2*I1 - 3/16*tau**3*u*u1*I - 3/16*tau**3*u*x**2*I - 3/16*tau**3*u*y**2*I + 1/48*tau**2*k2*a**3*x - 3/32*tau**2*k2*a*e*u**2 - 1/48*tau**2*k2*e**3*y - 1979/120*tau**2*a**5*e - 1043/960*tau**2*a**5*x - 151/64*tau**2*a**4*e*y + 525/16*tau**2*a**4*v - 2447/144*tau**2*a**4*x*y - 113/3*tau**2*a**3*e**3 - 41/32*tau**2*a**3*e**2*x - 2/3*tau**2*a**3*e*l**2 - 5/3*tau**2*a**3*e*l*u + 1/3*tau**2*a**3*e*l1 + 1/24*tau**2*a**3*e*u**2 - 7/6*tau**2*a**3*e*u1 + 359/144*tau**2*a**3*e*x**2 - 359/144*tau**2*a**3*e*y**2 + 167/2*tau**2*a**3*e*I + 16/3*tau**2*a**3*e*J + 37/2*tau**2*a**3*e*V + 71/6*tau**2*a**3*e1*l - 329/12*tau**2*a**3*e1*u - 23/4*tau**2*a**3*e2 + 1/2*tau**2*a**3*g + 5/24*tau**2*a**3*l**2*x + 1549/96*tau**2*a**3*l*u*x - 35/48*tau**2*a**3*l*x1 - 1/24*tau**2*a**3*l1*x - 2401/64*tau**2*a**3*u**2*x - 217/32*tau**2*a**3*u*x1 - 389/48*tau**2*a**3*u1*x - 167/48*tau**2*a**3*v*y - 31/96*tau**2*a**3*x**3 - 47/96*tau**2*a**3*x*y**2 - 359/48*tau**2*a**3*x*I - 1/3*tau**2*a**3*x*J - 11/6*tau**2*a**3*x*V + 65/192*tau**2*a**3*x2 - 10*tau**2*a**2*a1*e*l + 119/4*tau**2*a**2*a1*e*u - 31/4*tau**2*a**2*a1*e1 - 2*tau**2*a**2*a1*l*x - 239/16*tau**2*a**2*a1*u*x + 9/8*tau**2*a**2*a1*x1 + 4*tau**2*a**2*a2*e + tau**2*a**2*a2*x + 57/32*tau**2*a**2*e**3*y - 673/8*tau**2*a**2*e**2*v - 107/96*tau**2*a**2*e**2*x*y - 26*tau**2*a**2*e*c + 457/32*tau**2*a**2*e*l*u*y - 3/8*tau**2*a**2*e*l*y1 - 481/16*tau**2*a**2*e*u**2*y - 213/32*tau**2*a**2*e*u*y1 - 63/8*tau**2*a**2*e*u1*y + 73/16*tau**2*a**2*e*v*x + 1/2*tau**2*a**2*e*x**2*y - tau**2*a**2*e*y**3 - 73/16*tau**2*a**2*e*y*I + 3/16*tau**2*a**2*e*y2 - 11/8*tau**2*a**2*e1*l*y + 75/16*tau**2*a**2*e1*u*y + 1/8*tau**2*a**2*e1*y1 + 1/16*tau**2*a**2*e2*y + 9/4*tau**2*a**2*c*x - 7/2*tau**2*a**2*g*y + 3/4*tau**2*a**2*d1 - 15/4*tau**2*a**2*d2 - tau**2*a**2*l*u*v + 9/4*tau**2*a**2*l*u*x*y - 1/4*tau**2*a**2*l*v1 - 43/16*tau**2*a**2*u**2*v + 9*tau**2*a**2*u**2*x*y + 3/2*tau**2*a**2*u*v1 - 27/16*tau**2*a**2*u*x*y1 - 13/16*tau**2*a**2*u*x1*y - 1/2*tau**2*a**2*u1*v - 9/8*tau**2*a**2*u1*x*y + 13/8*tau**2*a**2*v*x**2 - 13/8*tau**2*a**2*v*y**2 - 17*tau**2*a**2*v*I - tau**2*a**2*v*V - 1/8*tau**2*a**2*v2 - 1/2*tau**2*a**2*x**3*y + 1/2*tau**2*a**2*x*y**3 + 13/2*tau**2*a**2*x*y*I + 1/2*tau**2*a**2*x*y*V + 2*tau**2*a*a1**2*e + tau**2*a*a1**2*x + 9/8*tau**2*a*a1*e*l*y - 65/8*tau**2*a*a1*e*u*y - 9/16*tau**2*a*a1*e*y1 + 7/8*tau**2*a*a1*e1*y + tau**2*a*a1*l*v - 9/2*tau**2*a*a1*u*v - tau**2*a*a1*u*x*y - 3/4*tau**2*a*a1*v1 - 7/16*tau**2*a*a2*e*y - 1/2*tau**2*a*a2*v + 1163/60*tau**2*a*e**5 + 121/64*tau**2*a*e**4*x - 2/3*tau**2*a*e**3*l**2 - 47/12*tau**2*a*e**3*l*u + 1/3*tau**2*a*e**3*l1 + 73/24*tau**2*a*e**3*u**2 - 19/24*tau**2*a*e**3*u1 - 359/144*tau**2*a*e**3*x**2 + 359/144*tau**2*a*e**3*y**2 - 153/2*tau**2*a*e**3*I - 16/3*tau**2*a*e**3*J - 18*tau**2*a*e**3*V - 5/4*tau**2*a*e**2*e1*l + 61/4*tau**2*a*e**2*e1*u - 5/8*tau**2*a*e**2*e2 - 26*tau**2*a*e**2*g + 19/32*tau**2*a*e**2*l*u*x + 53/16*tau**2*a*e**2*u**2*x - 25/32*tau**2*a*e**2*u*x1 - 5/16*tau**2*a*e**2*u1*x - 73/16*tau**2*a*e**2*v*y + tau**2*a*e**2*x**3 - 3/2*tau**2*a*e**2*x*y**2 - 73/16*tau**2*a*e**2*x*I + tau**2*a*e*e1**2 + 7/8*tau**2*a*e*e1*l*x + 33/8*tau**2*a*e*e1*u*x - 7/16*tau**2*a*e*e1*x1 - 9/16*tau**2*a*e*e2*x - 5/4*tau**2*a*e*c*y + 1/4*tau**2*a*e*g*x - 9/32*tau**2*a*e*l**2*u**2 - 3/2*tau**2*a*e*l*u**3 - 1/16*tau**2*a*e*l*u*u1 + 17/8*tau**2*a*e*l*u*x**2 + 1/8*tau**2*a*e*l*u*y**2 + 2*tau**2*a*e*l*u*I + tau**2*a*e*l*I1 - 3/32*tau**2*a*e*l1*u**2 - 27/64*tau**2*a*e*u**4 + 1/4*tau**2*a*e*u**2*u1 + 509/128*tau**2*a*e*u**2*x**2 + 445/128*tau**2*a*e*u**2*y**2 - 3*tau**2*a*e*u**2*I - 1/16*tau**2*a*e*u*u2 - 31/16*tau**2*a*e*u*x*x1 + 1/16*tau**2*a*e*u*y*y1 - 5/2*tau**2*a*e*u*I1 + 1/64*tau**2*a*e*u1**2 - 17/16*tau**2*a*e*u1*x**2 - 1/16*tau**2*a*e*u1*y**2 - tau**2*a*e*u1*I - 43/2*tau**2*a*e*v**2 - 2*tau**2*a*e*v*x*y - 1/2*tau**2*a*e*x**4 + 1/2*tau**2*a*e*x**2*y**2 + 17/4*tau**2*a*e*x**2*I + 1/2*tau**2*a*e*x**2*V - 1/2*tau**2*a*e*y**4 - 17/4*tau**2*a*e*y**2*I - 1/2*tau**2*a*e*y**2*V - 1/2*tau**2*a*e*I2 - 7*tau**2*a*e*K1 - 34*tau**2*a*e*K2 - 1/2*tau**2*a*e*K0 + 7/8*tau**2*a*e1**2*x + 3/16*tau**2*a*e1*l*u**2 - 5/4*tau**2*a*e1*l*I - 11/16*tau**2*a*e1*u*u1 + 11/16*tau**2*a*e1*u*x**2 - 33/16*tau**2*a*e1*u*y**2 + 25/4*tau**2*a*e1*u*I + 1/4*tau**2*a*e1*u*V + 3/4*tau**2*a*e1*I1 - 11/32*tau**2*a*e2*u**2 + 3/8*tau**2*a*e2*I + 2*tau**2*a*c*v - tau**2*a*c*x*y - 1/8*tau**2*a*g*u**2 + 1/2*tau**2*a*g*x**2 - 1/2*tau**2*a*g*y**2 - 6*tau**2*a*g*I - 1/2*tau**2*a*g*V + 1/4*tau**2*a*g1*u - 5/8*tau**2*a*d1*y + 1/8*tau**2*a*d2*y - 1/2*tau**2*a*r2 + 3/16*tau**2*a*l*u**3*x - 3/4*tau**2*a*l*u*v*y - 1/2*tau**2*a*l*u*x*I + 13/64*tau**2*a*u**4*x - 25/96*tau**2*a*u**3*x1 - 29/32*tau**2*a*u**2*u1*x + 77/16*tau**2*a*u**2*v*y - 1/8*tau**2*a*u**2*x**3 - 7/8*tau**2*a*u**2*x*y**2 + 6*tau**2*a*u**2*x*I + 1/2*tau**2*a*u**2*x*V + 7/16*tau**2*a*u*v*y1 + 1/4*tau**2*a*u*x*I1 + 1/4*tau**2*a*u*x1*I + 3/8*tau**2*a*u1*v*y + 1/4*tau**2*a*u1*x*I + 1/2*tau**2*a*v**2*x + 1/2*tau**2*a*v*x**2*y - 1/2*tau**2*a*v*y**3 - 5*tau**2*a*v*y*I - 1/2*tau**2*a*v*y*V - 1/2*tau**2*a*x**3*I + 1/2*tau**2*a*x*y**2*I + 1/2*tau**2*a*x*K1 + 4*tau**2*a*x*K2 - 7/8*tau**2*a1**2*e*y - 1/2*tau**2*a1**2*v + 55/12*tau**2*a1*e**3*l - 125/12*tau**2*a1*e**3*u - 27/4*tau**2*a1*e**2*e1 - 19/4*tau**2*a1*e**2*u*x + 1/8*tau**2*a1*e**2*x1 - 3/8*tau**2*a1*e*e1*x + 3/16*tau**2*a1*e*l*u**2 + 5/4*tau**2*a1*e*l*I - 11/16*tau**2*a1*e*u*u1 - 25/16*tau**2*a1*e*u*x**2 - 5/16*tau**2*a1*e*u*y**2 - 25/4*tau**2*a1*e*u*I - 1/4*tau**2*a1*e*u*V - 3/4*tau**2*a1*e*I1 - 5/8*tau**2*a1*e1*u**2 - 1/4*tau**2*a1*g*u - 9/16*tau**2*a1*u**3*x + 1/4*tau**2*a1*u*v*y - 1/4*tau**2*a1*u*x*I - 19/8*tau**2*a2*e**3 + 1/4*tau**2*a2*e**2*x - 11/32*tau**2*a2*e*u**2 - 3/8*tau**2*a2*e*I + 1973/960*tau**2*e**5*y - 145/48*tau**2*e**4*v + 467/576*tau**2*e**4*x*y - 7/2*tau**2*e**3*c - 5/24*tau**2*e**3*l**2*y - 649/96*tau**2*e**3*l*u*y + 17/48*tau**2*e**3*l*y1 + 1/24*tau**2*e**3*l1*y + 1169/64*tau**2*e**3*u**2*y + 83/32*tau**2*e**3*u*y1 + 19/6*tau**2*e**3*u1*y + 167/48*tau**2*e**3*v*x - 49/96*tau**2*e**3*x**2*y + 31/96*tau**2*e**3*y**3 - 359/48*tau**2*e**3*y*I - 1/3*tau**2*e**3*y*J - 11/6*tau**2*e**3*y*V - 29/192*tau**2*e**3*y2 + 7/8*tau**2*e**2*e1*l*y + 87/8*tau**2*e**2*e1*u*y - 3/4*tau**2*e**2*e1*y1 - 9/16*tau**2*e**2*e2*y + 2*tau**2*e**2*c*x - 11/4*tau**2*e**2*g*y + 2*tau**2*e**2*d1 + 2*tau**2*e**2*l*u*x*y - 1/8*tau**2*e**2*l*v1 - 51/16*tau**2*e**2*u**2*v + 19/4*tau**2*e**2*u**2*x*y + 1/4*tau**2*e**2*u*v1 - tau**2*e**2*u*x*y1 - 9/8*tau**2*e**2*u*x1*y - 1/2*tau**2*e**2*u1*v - tau**2*e**2*u1*x*y - 11/8*tau**2*e**2*v*x**2 + 11/8*tau**2*e**2*v*y**2 + 10*tau**2*e**2*v*I + 1/2*tau**2*e**2*v*V - 1/16*tau**2*e**2*v2 + 1/4*tau**2*e**2*x**3*y - 1/4*tau**2*e**2*x*y**3 - 3*tau**2*e**2*x*y*I - 1/4*tau**2*e**2*x*y*V - tau**2*e*e1**2*y + tau**2*e*e1*l*v - 9/2*tau**2*e*e1*u*v - 5/2*tau**2*e*e1*u*x*y - 3/4*tau**2*e*e1*v1 - 1/2*tau**2*e*e2*v - 1/8*tau**2*e*c*u**2 - 1/2*tau**2*e*c*x**2 + 1/2*tau**2*e*c*y**2 + 6*tau**2*e*c*I + 1/2*tau**2*e*c*V + 1/4*tau**2*e*c1*u + tau**2*e*g*v - 1/2*tau**2*e*g*x*y - 3/8*tau**2*e*d1*x - 1/8*tau**2*e*d2*x - 1/2*tau**2*e*r1 - 3/16*tau**2*e*l*u**3*y + 3/4*tau**2*e*l*u*v*x - 1/2*tau**2*e*l*u*y*I - 13/64*tau**2*e*u**4*y + 25/96*tau**2*e*u**3*y1 + 29/32*tau**2*e*u**2*u1*y - 77/16*tau**2*e*u**2*v*x - 5/8*tau**2*e*u**2*x**2*y + 9/8*tau**2*e*u**2*y**3 + 4*tau**2*e*u**2*y*I + 1/2*tau**2*e*u**2*y*V - 7/16*tau**2*e*u*v*x1 - 1/2*tau**2*e*u*v1*x - 3/4*tau**2*e*u*y*I1 + 1/4*tau**2*e*u*y1*I - 3/8*tau**2*e*u1*v*x + 1/4*tau**2*e*u1*y*I - 1/2*tau**2*e*v**2*y + 1/2*tau**2*e*v*x**3 - 1/2*tau**2*e*v*x*y**2 - 5*tau**2*e*v*x*I - 1/2*tau**2*e*v*x*V + 1/2*tau**2*e*x**2*y*I - 1/2*tau**2*e*y**3*I - 1/2*tau**2*e*y*K1 - 4*tau**2*e*y*K2 - 1/2*tau**2*e1**2*v - 1/4*tau**2*e1*c*u + 9/16*tau**2*e1*u**3*y - 1/4*tau**2*e1*u*v*x - 1/4*tau**2*e1*u*y*I + 1/2*tau**2*c*g - 1/2*tau**2*c*u**2*x + 1/2*tau**2*c*v*y - 1/2*tau**2*c*x*I + 1/2*tau**2*g*u**2*y - 1/2*tau**2*g*v*x - 1/2*tau**2*g*y*I - 1/16*tau**2*d1*u**2 - 1/4*tau**2*d1*I + 1/16*tau**2*d2*u**2 - 1/4*tau**2*d2*I - 5/16*tau**2*l*u**3*v + 9/32*tau**2*u**4*v + 1/2*tau**2*u**4*x*y + 1/4*tau**2*u**3*v1 + 15/32*tau**2*u**2*u1*v + 5/16*tau**2*u**2*v*x**2 + 5/16*tau**2*u**2*v*y**2 - 4/3*tau**2*v**3 - 1/4*tau**2*v**2*x*y + 1/2*tau**2*v*x**2*I - 1/2*tau**2*v*y**2*I - 1/2*tau**2*v*K1 - 7/2*tau**2*v*K2 + 1/24*tau*k2*a**4*u + 1/24*tau*k2*a**3*a1 - 1/24*tau*k2*a**3*u*y - 1/8*tau*k2*a**2*e*e1 - 1/4*tau*k2*a**2*e*u*x - 1/32*tau*k2*a**2*u**3 + 1/8*tau*k2*a*a1*e**2 - 1/4*tau*k2*a*e**2*u*y - 1/24*tau*k2*e**4*u - 1/24*tau*k2*e**3*e1 - 1/24*tau*k2*e**3*u*x + 1/32*tau*k2*e**2*u**3 - 3647/60*tau*a**6*u - 331/30*tau*a**5*a1 + 53/480*tau*a**5*l*y - 5231/60*tau*a**5*u*y + 2911/480*tau*a**5*y1 - 111/4*tau*a**4*a1*y + 699/8*tau*a**4*e**2*u - 19/6*tau*a**4*e*e1 + 13/96*tau*a**4*e*l*x - 341/4*tau*a**4*e*u*x + 213/32*tau*a**4*e*x1 - 331/12*tau*a**4*e1*x + 1/24*tau*a**4*l**2*u + 31/24*tau*a**4*l*u**2 + 1/3*tau*a**4*l*u1 + 1/24*tau*a**4*l*x**2 - 1/24*tau*a**4*l*y**2 + 3/8*tau*a**4*l1*u - 75/8*tau*a**4*u**3 - 233/48*tau*a**4*u*u1 - 949/32*tau*a**4*u*x**2 + 2561/96*tau*a**4*u*y**2 - 1235/6*tau*a**4*u*I - 16/3*tau*a**4*u*J - 217/6*tau*a**4*u*V + 1/4*tau*a**4*u2 + 575/144*tau*a**4*x*x1 - 575/144*tau*a**4*y*y1 - 197/3*tau*a**4*I1 - 4/3*tau*a**4*J1 - 10*tau*a**4*V1 + 425/12*tau*a**3*a1*e**2 + 21/4*tau*a**3*a1*e*x + 1/24*tau*a**3*a1*l**2 + 3/2*tau*a**3*a1*l*u + 3/8*tau*a**3*a1*l1 - 227/8*tau*a**3*a1*u**2 - 55/12*tau*a**3*a1*u1 - 5/32*tau*a**3*a1*x**2 - 127/96*tau*a**3*a1*y**2 - 91*tau*a**3*a1*I - 8/3*tau*a**3*a1*J - 53/3*tau*a**3*a1*V + 1/3*tau*a**3*a2*l - 11/3*tau*a**3*a2*u + 1/4*tau*a**3*a3 - 1/16*tau*a**3*e**2*l*y + 17/2*tau*a**3*e**2*u*y - 17/16*tau*a**3*e**2*y1 - 13/4*tau*a**3*e*e1*y + 1/6*tau*a**3*e*l*x*y + 251/2*tau*a**3*e*u*v - 79/6*tau*a**3*e*u*x*y + 74/3*tau*a**3*e*v1 + 23/72*tau*a**3*e*x*y1 + 23/72*tau*a**3*e*x1*y + 127/6*tau*a**3*e1*v - 4/3*tau*a**3*e1*x*y + 50*tau*a**3*c*u + 35/3*tau*a**3*c1 - 1/48*tau*a**3*l**2*u*y + 39/32*tau*a**3*l*u**2*y - 1/48*tau*a**3*l*u*y1 - 1/12*tau*a**3*l*u1*y + 1/24*tau*a**3*l*v*x + 1/24*tau*a**3*l*y*I - 5/48*tau*a**3*l1*u*y + 77/12*tau*a**3*u**3*y - 125/96*tau*a**3*u**2*y1 + 23/48*tau*a**3*u*u1*y - 151/12*tau*a**3*u*v*x - 433/192*tau*a**3*u*x**2*y + 431/192*tau*a**3*u*y**3 + 109/3*tau*a**3*u*y*I + 2/3*tau*a**3*u*y*J + 31/6*tau*a**3*u*y*V - 13/64*tau*a**3*u*y2 - 5/16*tau*a**3*u1*y1 - 1/8*tau*a**3*u2*y + 3/8*tau*a**3*v*x1 - 1/4*tau*a**3*v1*x - 1/12*tau*a**3*x**2*y1 - 1/6*tau*a**3*x*x1*y + 1/4*tau*a**3*y**2*y1 - 37/12*tau*a**3*y*I1 - 1/3*tau*a**3*y*V1 - 37/24*tau*a**3*y1*I - 1/6*tau*a**3*y1*V - 27/4*tau*a**2*a1**2*u + tau*a**2*a1*a2 + 17/8*tau*a**2*a1*e**2*y + 85/2*tau*a**2*a1*e*v + 20*tau*a**2*a1*c + 13/8*tau*a**2*a1*l*u*y + 2*tau*a**2*a1*u**2*y - 27/16*tau*a**2*a1*u*y1 - 3/4*tau*a**2*a1*u1*y + 7/4*tau*a**2*a1*v*x - tau*a**2*a1*x**2*y + tau*a**2*a1*y**3 + 11/2*tau*a**2*a1*y*I - 15/16*tau*a**2*a2*u*y - 3403/48*tau*a**2*e**4*u - 589/12*tau*a**2*e**3*e1 - 1/16*tau*a**2*e**3*l*x + 12*tau*a**2*e**3*u*x - 17/16*tau*a**2*e**3*x1 - 3/8*tau*a**2*e**2*e1*x + 1/8*tau*a**2*e**2*l*u**2 + 1/4*tau*a**2*e**2*l*u1 + 1/16*tau*a**2*e**2*l*x**2 - 1/16*tau*a**2*e**2*l*y**2 + 1/4*tau*a**2*e**2*l1*u - 17/2*tau*a**2*e**2*u**3 - 79/16*tau*a**2*e**2*u*u1 - 1/2*tau*a**2*e**2*u*x**2 - 5/2*tau*a**2*e**2*u*y**2 + 156*tau*a**2*e**2*u*I + 5*tau*a**2*e**2*u*J + 135/4*tau*a**2*e**2*u*V + 1/8*tau*a**2*e**2*u2 + 47/96*tau*a**2*e**2*x*x1 - 47/96*tau*a**2*e**2*y*y1 + 79/2*tau*a**2*e**2*I1 + tau*a**2*e**2*J1 + 15/2*tau*a**2*e**2*V1 - 1/8*tau*a**2*e*e1*l**2 - 1/2*tau*a**2*e*e1*l*u + 3/8*tau*a**2*e*e1*l1 - 171/8*tau*a**2*e*e1*u**2 - 19/4*tau*a**2*e*e1*u1 - 1/32*tau*a**2*e*e1*x**2 - 49/32*tau*a**2*e*e1*y**2 + 70*tau*a**2*e*e1*I + 2*tau*a**2*e*e1*J + 14*tau*a**2*e*e1*V + 1/2*tau*a**2*e*e2*l - 7/2*tau*a**2*e*e2*u + 75/2*tau*a**2*e*g*u + 10*tau*a**2*e*g1 - 5/16*tau*a**2*e*l**2*u*x - 3/2*tau*a**2*e*l*u**2*x + 11/16*tau*a**2*e*l*u*x1 + 1/2*tau*a**2*e*l*u1*x - 1/8*tau*a**2*e*l*v*y + 1/8*tau*a**2*e*l*x*I + 3/16*tau*a**2*e*l1*u*x - 223/48*tau*a**2*e*u**3*x + 1/8*tau*a**2*e*u**2*x1 - 25/8*tau*a**2*e*u*u1*x + 1/4*tau*a**2*e*u*v*y - 117/64*tau*a**2*e*u*x**3 + 107/64*tau*a**2*e*u*x*y**2 + 25*tau*a**2*e*u*x*I + 3*tau*a**2*e*u*x*V - 25/64*tau*a**2*e*u*x2 - 1/2*tau*a**2*e*u1*x1 - 1/4*tau*a**2*e*u2*x + 3/8*tau*a**2*e*v*y1 + 7/4*tau*a**2*e*v1*y - 3/4*tau*a**2*e*x**2*x1 + 1/2*tau*a**2*e*x*y*y1 - 1/4*tau*a**2*e*x*I1 + 1/4*tau*a**2*e*x1*y**2 - 1/8*tau*a**2*e*x1*I + 1/4*tau*a**2*e1**2*u + 6*tau*a**2*e1*g - 1/8*tau*a**2*e1*l*u*x + 5*tau*a**2*e1*u**2*x - 17/16*tau*a**2*e1*u*x1 - 11/8*tau*a**2*e1*u1*x + 5/4*tau*a**2*e1*v*y - tau*a**2*e1*x**3 + tau*a**2*e1*x*y**2 + 23/2*tau*a**2*e1*x*I + tau*a**2*e1*x*V - 27/16*tau*a**2*e2*u*x - 43/4*tau*a**2*c*u*y + 1/4*tau*a**2*c*y1 - 13/4*tau*a**2*g*u*x + 1/4*tau*a**2*g*x1 + tau*a**2*g1*x + 23/96*tau*a**2*l**2*u**3 - 7/16*tau*a**2*l*u**4 - 11/16*tau*a**2*l*u**2*u1 + 1/16*tau*a**2*l*u**2*x**2 - 23/16*tau*a**2*l*u**2*y**2 + 3/2*tau*a**2*l*u**2*I + 1/2*tau*a**2*l*u*I1 - 25/96*tau*a**2*l1*u**3 + 3/64*tau*a**2*u**5 + 3/32*tau*a**2*u**3*u1 + 267/128*tau*a**2*u**3*x**2 - 149/128*tau*a**2*u**3*y**2 + 23/8*tau*a**2*u**3*I + 3/4*tau*a**2*u**3*V + 1/16*tau*a**2*u**2*u2 - 17/8*tau*a**2*u**2*x*x1 + 2*tau*a**2*u**2*y*y1 - 1/2*tau*a**2*u**2*I1 + 1/4*tau*a**2*u**2*V1 - 3/64*tau*a**2*u*u1**2 - 75/32*tau*a**2*u*u1*x**2 + 21/32*tau*a**2*u*u1*y**2 - 7/4*tau*a**2*u*u1*I + 71/4*tau*a**2*u*v**2 + tau*a**2*u*v*x*y - tau*a**2*u*x**4 + tau*a**2*u*x**2*y**2 + 9*tau*a**2*u*x**2*I + tau*a**2*u*x**2*V - tau*a**2*u*y**4 - 9*tau*a**2*u*y**2*I - tau*a**2*u*y**2*V - 1/2*tau*a**2*u*I2 + 5*tau*a**2*u*K1 + 95/2*tau*a**2*u*K2 - 1/4*tau*a**2*u1*I1 + 9*tau*a**2*v*v1 + 1/4*tau*a**2*v*x*y1 + 1/4*tau*a**2*v*x1*y + tau*a**2*v1*x*y - tau*a**2*x**2*I1 - tau*a**2*x*x1*I + tau*a**2*y**2*I1 + tau*a**2*y*y1*I + tau*a**2*K11 + 10*tau*a**2*K21 + 1/4*tau*a*a1**3 - 7/8*tau*a*a1**2*u*y - 145/8*tau*a*a1*e**4 - 5/4*tau*a*a1*e**3*x + 1/8*tau*a*a1*e**2*l**2 + 5/4*tau*a*a1*e**2*l*u - 1/8*tau*a*a1*e**2*l1 + 7/8*tau*a*a1*e**2*u**2 - 5/8*tau*a*a1*e**2*u1 + 65/32*tau*a*a1*e**2*x**2 - 63/32*tau*a*a1*e**2*y**2 + 59/2*tau*a*a1*e**2*I + tau*a*a1*e**2*J + 7*tau*a*a1*e**2*V - 7/2*tau*a*a1*e*e1*u - 3/4*tau*a*a1*e*e2 + 6*tau*a*a1*e*g + 3/4*tau*a*a1*e*l*u*x + 67/16*tau*a*a1*e*u**2*x - 2*tau*a*a1*e*u*x1 - 7/4*tau*a*a1*e*u1*x + 3/2*tau*a*a1*e*v*y - tau*a*a1*e*x**3 + tau*a*a1*e*x*y**2 + 5/2*tau*a*a1*e*x*I + 3/4*tau*a*a1*e1**2 - 1/2*tau*a*a1*e1*u*x - tau*a*a1*c*y + tau*a*a1*g*x - 1/4*tau*a*a1*l*u**3 + 1/2*tau*a*a1*l*u*I + 1/16*tau*a*a1*u**4 - 7/16*tau*a*a1*u**2*u1 - 19/16*tau*a*a1*u**2*x**2 - 3/16*tau*a*a1*u**2*y**2 + 7/4*tau*a*a1*u**2*I + 1/4*tau*a*a1*u**2*V - 1/2*tau*a*a1*u*I1 + 1/4*tau*a*a1*u1*I + 5/2*tau*a*a1*v**2 + tau*a*a1*v*x*y - tau*a*a1*x**2*I + tau*a*a1*y**2*I + tau*a*a1*K1 + 9*tau*a*a1*K2 - 1/4*tau*a*a2*e**2*l - 5/4*tau*a*a2*e**2*u - 1/4*tau*a*a2*e*e1 - 11/8*tau*a*a2*e*u*x - 3/16*tau*a*a2*u**3 + 1/8*tau*a*a3*e**2 + 1/32*tau*a*e**4*l*y + 9/4*tau*a*e**4*u*y + 13/32*tau*a*e**4*y1 + 13/4*tau*a*e**3*e1*y - 1/6*tau*a*e**3*l*x*y - 89/2*tau*a*e**3*u*v + 19/6*tau*a*e**3*u*x*y - 23/3*tau*a*e**3*v1 - 23/72*tau*a*e**3*x*y1 - 23/72*tau*a*e**3*x1*y - 43/2*tau*a*e**2*e1*v - 2*tau*a*e**2*e1*x*y - 6*tau*a*e**2*c*u - tau*a*e**2*c1 - 5/16*tau*a*e**2*l**2*u*y - 7/4*tau*a*e**2*l*u**2*y + 9/16*tau*a*e**2*l*u*y1 + 3/8*tau*a*e**2*l*u1*y - 1/8*tau*a*e**2*l*v*x - 1/8*tau*a*e**2*l*y*I + 1/16*tau*a*e**2*l1*u*y - 39/16*tau*a*e**2*u**3*y + 33/16*tau*a*e**2*u**2*y1 + 2*tau*a*e**2*u*u1*y - 29/4*tau*a*e**2*u*v*x - 53/64*tau*a*e**2*u*x**2*y + 43/64*tau*a*e**2*u*y**3 - 17/2*tau*a*e**2*u*y*I - 3/2*tau*a*e**2*u*y*V - 29/64*tau*a*e**2*u*y2 - 5/8*tau*a*e**2*u1*y1 - 5/16*tau*a*e**2*u2*y + 3/8*tau*a*e**2*v*x1 + 3/4*tau*a*e**2*v1*x + 1/4*tau*a*e**2*x**2*y1 + 1/2*tau*a*e**2*x*x1*y - 3/4*tau*a*e**2*y**2*y1 - 5/4*tau*a*e**2*y*I1 - 5/8*tau*a*e**2*y1*I - 5*tau*a*e*e1*c + 3/4*tau*a*e*e1*l*u*y + 91/16*tau*a*e*e1*u**2*y - tau*a*e*e1*u*y1 - 3/4*tau*a*e*e1*u1*y + 3/2*tau*a*e*e1*v*x + tau*a*e*e1*x**2*y - tau*a*e*e1*y**3 - 5/2*tau*a*e*e1*y*I - 3/8*tau*a*e*e2*u*y - 19/2*tau*a*e*c*u*x - 9/2*tau*a*e*g*u*y - 3/2*tau*a*e*d1*u - 9/2*tau*a*e*d2*u - tau*a*e*d21 + 3/2*tau*a*e*u**3*v - 7/4*tau*a*e*u**3*x*y + 2*tau*a*e*u**2*v1 + 3/8*tau*a*e*u**2*x*y1 + 1/8*tau*a*e*u**2*x1*y + tau*a*e*u*u1*v + 1/2*tau*a*e*u*u1*x*y + tau*a*e*u*v*x**2 - tau*a*e*u*v*y**2 - 48*tau*a*e*u*v*I - 6*tau*a*e*u*v*V + 1/2*tau*a*e*u*v2 + tau*a*e*u*x**3*y - tau*a*e*u*x*y**3 - 5*tau*a*e*u*x*y*I - tau*a*e*u*x*y*V + 1/2*tau*a*e*u1*v1 + tau*a*e*v*x*x1 - tau*a*e*v*y*y1 - 6*tau*a*e*v*I1 - tau*a*e*v*V1 + tau*a*e*v1*x**2 - tau*a*e*v1*y**2 - 9*tau*a*e*v1*I - tau*a*e*v1*V + tau*a*e*x*y*I1 + 1/2*tau*a*e*x*y1*I + 1/2*tau*a*e*x1*y*I - 15/8*tau*a*e1**2*u*y - 2*tau*a*e1*c*x - 3/2*tau*a*e1*d1 + 1/2*tau*a*e1*d2 + 2*tau*a*e1*u**2*v - 5/4*tau*a*e1*u**2*x*y - 1/2*tau*a*e1*u*v1 + 1/2*tau*a*e1*u1*v + tau*a*e1*v*x**2 - tau*a*e1*v*y**2 - 9*tau*a*e1*v*I - tau*a*e1*v*V + tau*a*e1*x*y*I + 1/2*tau*a*e2*u*v - tau*a*c*u**3 - 2*tau*a*c*u*x**2 + 2*tau*a*c*u*y**2 - 8*tau*a*c*u*I - 2*tau*a*c*I1 - 1/4*tau*a*c1*u**2 - tau*a*c1*I - 6*tau*a*g*u*v - tau*a*g*u*x*y - tau*a*g*v1 - tau*a*g1*v - 7/4*tau*a*d1*u*x + 3/4*tau*a*d2*u*x + 1/8*tau*a*l*u**4*y - 3/4*tau*a*l*u**2*y*I + 19/192*tau*a*u**5*y + 17/64*tau*a*u**4*y1 + 9/16*tau*a*u**3*u1*y + 23/48*tau*a*u**3*v*x + 1/32*tau*a*u**3*x**2*y + 13/32*tau*a*u**3*y**3 - 7/6*tau*a*u**3*y*I - 1/8*tau*a*u**3*y*V + 7/16*tau*a*u**2*v*x1 - 1/4*tau*a*u**2*v1*x + 1/2*tau*a*u**2*y1*I + tau*a*u*u1*v*x + 1/8*tau*a*u*u1*y*I - 5/2*tau*a*u*v**2*y + tau*a*u*v*x**3 - tau*a*u*v*x*y**2 - 11/2*tau*a*u*v*x*I - tau*a*u*v*x*V + tau*a*u*x**2*y*I - tau*a*u*y**3*I - tau*a*u*y*K1 - 13/2*tau*a*u*y*K2 + tau*a*v*x*I1 + 1/2*tau*a*v*x1*I + tau*a*v1*x*I + tau*a*y*K21 + 1/2*tau*a*y1*K2 - 1/4*tau*a1**2*e**2*l - 9/4*tau*a1**2*e**2*u - 3/4*tau*a1**2*e*e1 - 15/8*tau*a1**2*e*u*x - 3/16*tau*a1**2*u**3 + 3/8*tau*a1*a2*e**2 + 61/48*tau*a1*e**4*y - 37/6*tau*a1*e**3*v - 2/3*tau*a1*e**3*x*y + 1/2*tau*a1*e**2*l*u*y + 55/16*tau*a1*e**2*u**2*y - 5/4*tau*a1*e**2*u*y1 - 19/16*tau*a1*e**2*u1*y + 3/4*tau*a1*e**2*v*x + 1/2*tau*a1*e**2*x**2*y - 1/2*tau*a1*e**2*y**3 - 21/4*tau*a1*e**2*y*I - 1/2*tau*a1*e**2*y*V - 3/2*tau*a1*e*e1*u*y - tau*a1*e*g*y + 1/2*tau*a1*e*d1 - 3/2*tau*a1*e*d2 - 2*tau*a1*e*u**2*v - 1/4*tau*a1*e*u**2*x*y + 1/2*tau*a1*e*u*v1 - 1/2*tau*a1*e*u1*v + tau*a1*e*v*x**2 - tau*a1*e*v*y**2 - 9*tau*a1*e*v*I - tau*a1*e*v*V + tau*a1*e*x*y*I - 1/4*tau*a1*c*u**2 - tau*a1*c*I - tau*a1*g*v + 5/16*tau*a1*u**4*y + 5/8*tau*a1*u**2*v*x - 1/4*tau*a1*u**2*y*I - 1/2*tau*a1*v**2*y + tau*a1*v*x*I - 21/16*tau*a2*e**2*u*y - 1/2*tau*a2*e*u*v + 5273/240*tau*e**6*u + 2719/120*tau*e**5*e1 + 1/160*tau*e**5*l*x + 229/60*tau*e**5*u*x - 89/480*tau*e**5*x1 - 67/48*tau*e**4*e1*x - 1/24*tau*e**4*l**2*u - 11/12*tau*e**4*l*u**2 - 1/12*tau*e**4*l*u1 - 1/96*tau*e**4*l*x**2 + 1/96*tau*e**4*l*y**2 - 1/8*tau*e**4*l1*u + 35/8*tau*e**4*u**3 + 37/24*tau*e**4*u*u1 + 21/32*tau*e**4*u*x**2 - 65/96*tau*e**4*u*y**2 - 287/4*tau*e**4*u*I - 5/2*tau*e**4*u*J - 31/2*tau*e**4*u*V - 1/8*tau*e**4*u2 - 95/576*tau*e**4*x*x1 + 95/576*tau*e**4*y*y1 - 109/8*tau*e**4*I1 - 5/12*tau*e**4*J1 - 67/24*tau*e**4*V1 - 1/24*tau*e**3*e1*l**2 - 5/4*tau*e**3*e1*l*u - 1/8*tau*e**3*e1*l1 + 115/8*tau*e**3*e1*u**2 + 35/24*tau*e**3*e1*u1 - 65/96*tau*e**3*e1*x**2 + 21/32*tau*e**3*e1*y**2 - 101/2*tau*e**3*e1*I - 5/3*tau*e**3*e1*J - 32/3*tau*e**3*e1*V - 1/12*tau*e**3*e2*l + 17/12*tau*e**3*e2*u - 1/8*tau*e**3*e3 - 51/2*tau*e**3*g*u - 14/3*tau*e**3*g1 - 1/48*tau*e**3*l**2*u*x - 1/32*tau*e**3*l*u**2*x + 5/48*tau*e**3*l*u*x1 + 1/24*tau*e**3*l*u1*x + 1/24*tau*e**3*l*v*y - 1/24*tau*e**3*l*x*I + 1/48*tau*e**3*l1*u*x + 83/24*tau*e**3*u**3*x - 35/96*tau*e**3*u**2*x1 - 19/48*tau*e**3*u*u1*x - 61/12*tau*e**3*u*v*y - 49/192*tau*e**3*u*x**3 + 47/192*tau*e**3*u*x*y**2 - 119/6*tau*e**3*u*x*I - 2/3*tau*e**3*u*x*J - 11/3*tau*e**3*u*x*V - 9/64*tau*e**3*u*x2 - 3/16*tau*e**3*u1*x1 - 1/16*tau*e**3*u2*x + 3/8*tau*e**3*v*y1 + 3/4*tau*e**3*v1*y + 1/4*tau*e**3*x**2*x1 - 1/6*tau*e**3*x*y*y1 + 19/12*tau*e**3*x*I1 + 1/3*tau*e**3*x*V1 - 1/12*tau*e**3*x1*y**2 + 19/24*tau*e**3*x1*I + 1/6*tau*e**3*x1*V - 1/4*tau*e**2*e1**2*l + 21/4*tau*e**2*e1**2*u - 5/8*tau*e**2*e1*e2 - 13*tau*e**2*e1*g + 1/2*tau*e**2*e1*l*u*x + 31/16*tau*e**2*e1*u**2*x - tau*e**2*e1*u*x1 - 11/16*tau*e**2*e1*u1*x + 9/4*tau*e**2*e1*v*y + 1/2*tau*e**2*e1*x**3 - 1/2*tau*e**2*e1*x*y**2 + 3/4*tau*e**2*e1*x*I + 1/2*tau*e**2*e1*x*V - 13/16*tau*e**2*e2*u*x - 11/4*tau*e**2*c*u*y + 1/4*tau*e**2*c*y1 + 1/2*tau*e**2*c1*y - 25/4*tau*e**2*g*u*x + 1/4*tau*e**2*g*x1 + 1/2*tau*e**2*g1*x - 7/96*tau*e**2*l**2*u**3 + 3/16*tau*e**2*l*u**4 + 7/16*tau*e**2*l*u**2*u1 + 11/16*tau*e**2*l*u**2*x**2 - 5/16*tau*e**2*l*u**2*y**2 + tau*e**2*l*u**2*I + 1/4*tau*e**2*l*u*I1 + 17/96*tau*e**2*l1*u**3 + 1/64*tau*e**2*u**5 + 3/32*tau*e**2*u**3*u1 - 27/128*tau*e**2*u**3*x**2 - 27/128*tau*e**2*u**3*y**2 + 15/8*tau*e**2*u**3*I + 1/2*tau*e**2*u**3*V - 17/16*tau*e**2*u**2*x*x1 + 29/16*tau*e**2*u**2*y*y1 - 1/2*tau*e**2*u**2*I1 + 1/8*tau*e**2*u**2*V1 + 3/64*tau*e**2*u*u1**2 - 15/32*tau*e**2*u*u1*x**2 + 57/32*tau*e**2*u*u1*y**2 - tau*e**2*u*u1*I - 31/4*tau*e**2*u*v**2 + tau*e**2*u*v*x*y + 1/2*tau*e**2*u*x**4 - 1/2*tau*e**2*u*x**2*y**2 - 7/2*tau*e**2*u*x**2*I - 1/2*tau*e**2*u*x**2*V + 1/2*tau*e**2*u*y**4 + 7/2*tau*e**2*u*y**2*I + 1/2*tau*e**2*u*y**2*V - 1/4*tau*e**2*u*I2 - 3*tau*e**2*u*K1 - 55/2*tau*e**2*u*K2 - 1/8*tau*e**2*u1*I1 - 3*tau*e**2*v*v1 - 1/4*tau*e**2*v*x*y1 - 1/4*tau*e**2*v*x1*y - 1/2*tau*e**2*v1*x*y + 1/2*tau*e**2*x**2*I1 + 1/2*tau*e**2*x*x1*I - 1/2*tau*e**2*y**2*I1 - 1/2*tau*e**2*y*y1*I - 1/2*tau*e**2*K11 - 5*tau*e**2*K21 - 1/4*tau*e*e1**3 - 7/8*tau*e*e1**2*u*x + tau*e*e1*c*y + 1/4*tau*e*e1*l*u**3 + 1/2*tau*e*e1*l*u*I - 1/16*tau*e*e1*u**4 + 7/16*tau*e*e1*u**2*u1 - 5/16*tau*e*e1*u**2*x**2 + 35/16*tau*e*e1*u**2*y**2 + 7/4*tau*e*e1*u**2*I + 1/4*tau*e*e1*u**2*V - 1/2*tau*e*e1*u*I1 + 1/4*tau*e*e1*u1*I - 5/2*tau*e*e1*v**2 - tau*e*e1*v*x*y + tau*e*e1*x**2*I - tau*e*e1*y**2*I - tau*e*e1*K1 - 9*tau*e*e1*K2 + 3/16*tau*e*e2*u**3 + 6*tau*e*c*u*v + tau*e*c*u*x*y + tau*e*c*v1 + tau*e*c1*v + tau*e*g*u**3 - tau*e*g*u*x**2 + tau*e*g*u*y**2 - 6*tau*e*g*u*I - tau*e*g*I1 + 1/4*tau*e*g1*u**2 - tau*e*g1*I + 1/4*tau*e*d1*u*y + 3/4*tau*e*d2*u*y + 1/8*tau*e*l*u**4*x + 3/4*tau*e*l*u**2*x*I + 19/192*tau*e*u**5*x + 17/64*tau*e*u**4*x1 + 9/16*tau*e*u**3*u1*x + 71/48*tau*e*u**3*v*y - 3/32*tau*e*u**3*x**3 + 33/32*tau*e*u**3*x*y**2 + 1/6*tau*e*u**3*x*I + 1/8*tau*e*u**3*x*V + 7/16*tau*e*u**2*v*y1 + 3/4*tau*e*u**2*v1*y - 1/2*tau*e*u**2*x*I1 - 1/2*tau*e*u**2*x1*I + tau*e*u*u1*v*y - 1/8*tau*e*u*u1*x*I - 5/2*tau*e*u*v**2*x - tau*e*u*v*x**2*y + tau*e*u*v*y**3 + 11/2*tau*e*u*v*y*I + tau*e*u*v*y*V + tau*e*u*x**3*I - tau*e*u*x*y**2*I - tau*e*u*x*K1 - 13/2*tau*e*u*x*K2 - tau*e*v*y*I1 - 1/2*tau*e*v*y1*I - tau*e*v1*y*I + tau*e*x*K21 + 1/2*tau*e*x1*K2 + 3/16*tau*e1**2*u**3 + tau*e1*c*v + 1/4*tau*e1*g*u**2 - tau*e1*g*I + 5/16*tau*e1*u**4*x + 5/8*tau*e1*u**2*v*y + 1/4*tau*e1*u**2*x*I - 1/2*tau*e1*v**2*x - tau*e1*v*y*I + 1/8*tau*c*u**3*y + tau*c*u*v*x + tau*c*u*y*I + 1/8*tau*g*u**3*x + tau*g*u*v*y - tau*g*u*x*I + 1/8*tau*l*u**4*I + 15/128*tau*u**5*x**2 - 15/128*tau*u**5*y**2 - 1/32*tau*u**5*V + 1/8*tau*u**4*I1 + 3/16*tau*u**3*u1*I + 3/16*tau*u**3*x**2*I + 3/16*tau*u**3*y**2*I - 1/2*tau*u*v**2*x**2 + 1/2*tau*u*v**2*y**2 - 3*tau*u*v**2*I - tau*u*v*x*y*I - 1/2*tau*v**2*I1 - tau*v*v1*I - 73/120*k2*a**5*e + 13/48*k2*a**4*v + 17/36*k2*a**3*e**3 - 1/6*k2*a**3*e*u**2 - 5/6*k2*a**3*e*I - 1/6*k2*a**3*e*V - 1/24*k2*a**3*e1*u + 1/12*k2*a**3*g - 1/48*k2*a**3*u**2*x - 1/8*k2*a**2*a1*e*u + 9/8*k2*a**2*e**2*v + 1/4*k2*a**2*e*c + 1/4*k2*a**2*v*I - 23/120*k2*a*e**5 - 1/6*k2*a*e**3*u**2 + 5/6*k2*a*e**3*I + 1/6*k2*a*e**3*V - 1/8*k2*a*e**2*e1*u + 1/4*k2*a*e**2*g + 1/64*k2*a*e*u**4 + 1/2*k2*a*e*K2 - 1/24*k2*a1*e**3*u + 1/16*k2*e**4*v + 1/12*k2*e**3*c + 1/48*k2*e**3*u**2*y - 1/4*k2*e**2*v*I - 197/3*a**7*e + 195/2*a**6*v - 355/6*a**5*e**3 - 73/120*a**5*e*l**2 + 263/15*a**5*e*l*u - 73/120*a**5*e*l1 - 1499/30*a**5*e*u**2 + 263/30*a**5*e*u1 - 73/480*a**5*e*x**2 - 73/480*a**5*e*y**2 + 22*a**5*e*I + 2*a**5*e*V + 113/15*a**5*e1*l - 1489/30*a**5*e1*u + 113/30*a**5*e2 + 209/3*a**5*g - 53/240*a**5*l**2*x + 223/30*a**5*l*u*x - 53/240*a**5*l*x1 - 53/240*a**5*l1*x - 1487/60*a**5*u**2*x + 223/60*a**5*u*x1 + 223/60*a**5*u1*x - 53/960*a**5*x**3 - 53/960*a**5*x*y**2 - 53/960*a**5*x2 + 6*a**4*a1*e*l - 215/6*a**4*a1*e*u - 79/3*a**4*a1*e1 + 23/6*a**4*a1*l*x - 79/3*a**4*a1*u*x + 23/12*a**4*a1*x1 + 3*a**4*a2*e + 23/12*a**4*a2*x + 355/4*a**4*e**2*v + 173/3*a**4*e*c + 13/48*a**4*e*l**2*y - 49/6*a**4*e*l*u*y + 13/48*a**4*e*l*y1 + 13/48*a**4*e*l1*y + 245/12*a**4*e*u**2*y - 49/12*a**4*e*u*y1 - 49/12*a**4*e*u1*y + 13/192*a**4*e*x**2*y + 13/192*a**4*e*y**3 + 13/192*a**4*e*y2 - 23/6*a**4*e1*l*y + 139/6*a**4*e1*u*y - 23/12*a**4*e1*y1 - 23/12*a**4*e2*y + 197/6*a**4*d1 - 197/6*a**4*d2 + 13/48*a**4*l**2*v + 1/12*a**4*l**2*x*y - 89/12*a**4*l*u*v - 4*a**4*l*u*x*y - 23/6*a**4*l*v1 + 1/12*a**4*l*x*y1 + 1/12*a**4*l*x1*y + 13/48*a**4*l1*v + 1/12*a**4*l1*x*y + 103/6*a**4*u**2*v + 43/4*a**4*u**2*x*y + 145/6*a**4*u*v1 - 2*a**4*u*x*y1 - 2*a**4*u*x1*y - 89/24*a**4*u1*v - 2*a**4*u1*x*y + 13/192*a**4*v*x**2 + 13/192*a**4*v*y**2 - 33*a**4*v*I - 3*a**4*v*V - 23/12*a**4*v2 + 1/48*a**4*x**3*y + 1/48*a**4*x*y**3 + 1/48*a**4*x*y2 + 5/144*a**4*x1*y1 + 1/48*a**4*x2*y - 17/6*a**3*a1**2*e + 1/4*a**3*a1**2*x + 1/2*a**3*a1*e*l*y - 6*a**3*a1*e*u*y + 1/4*a**3*a1*e*y1 - 3/2*a**3*a1*e1*y + 1/2*a**3*a1*l*v - 1/6*a**3*a1*l*x*y - 15/2*a**3*a1*u*v - 8/3*a**3*a1*u*x*y - a**3*a1*v1 - 1/12*a**3*a1*x*y1 - 1/12*a**3*a1*x1*y + 1/4*a**3*a2*e*y + 1/4*a**3*a2*v - 1/12*a**3*a2*x*y + 89/12*a**3*e**5 + 17/36*a**3*e**3*l**2 - 41/6*a**3*e**3*l*u + 17/36*a**3*e**3*l1 + 215/18*a**3*e**3*u**2 - 41/12*a**3*e**3*u1 + 17/144*a**3*e**3*x**2 + 17/144*a**3*e**3*y**2 + 14*a**3*e**3*I + a**3*e**3*V + 11/6*a**3*e**2*e1*l - 25/2*a**3*e**2*e1*u + 11/12*a**3*e**2*e2 - 9/2*a**3*e**2*g + 1/8*a**3*e**2*l**2*x - 1/2*a**3*e**2*l*u*x + 1/8*a**3*e**2*l*x1 + 1/8*a**3*e**2*l1*x - 3/4*a**3*e**2*u**2*x - 1/4*a**3*e**2*u*x1 - 1/4*a**3*e**2*u1*x + 1/32*a**3*e**2*x**3 + 1/32*a**3*e**2*x*y**2 + 1/32*a**3*e**2*x2 + 11/6*a**3*e*e1**2 + 1/2*a**3*e*e1*l*x - 4*a**3*e*e1*u*x + 1/4*a**3*e*e1*x1 + 1/4*a**3*e*e2*x - 1/2*a**3*e*l**2*u**2 - 1/12*a**3*e*l**2*x**2 + 1/12*a**3*e*l**2*y**2 - 5/6*a**3*e*l**2*I - 1/6*a**3*e*l**2*V - 1/3*a**3*e*l*u**3 - a**3*e*l*u*u1 + 1/12*a**3*e*l*u*x**2 - 1/12*a**3*e*l*u*y**2 + 14/3*a**3*e*l*u*I + 2/3*a**3*e*l*u*J + 2*a**3*e*l*u*V - 1/6*a**3*e*l*x*x1 + 1/6*a**3*e*l*y*y1 - 5/3*a**3*e*l*I1 - 1/3*a**3*e*l*V1 - 1/2*a**3*e*l1*u**2 - 1/12*a**3*e*l1*x**2 + 1/12*a**3*e*l1*y**2 - 5/6*a**3*e*l1*I - 1/6*a**3*e*l1*V - 5/16*a**3*e*u**4 - 1/2*a**3*e*u**2*u1 - 103/24*a**3*e*u**2*x**2 + 101/24*a**3*e*u**2*y**2 - 7/3*a**3*e*u**2*I - 2*a**3*e*u**2*J - 4/3*a**3*e*u**2*V - 1/3*a**3*e*u*u2 + 1/12*a**3*e*u*x*x1 - 1/12*a**3*e*u*y*y1 + 14/3*a**3*e*u*I1 + 2/3*a**3*e*u*J1 + 2*a**3*e*u*V1 - 1/4*a**3*e*u1**2 + 1/24*a**3*e*u1*x**2 - 1/24*a**3*e*u1*y**2 + 7/3*a**3*e*u1*I + 1/3*a**3*e*u1*J + a**3*e*u1*V - a**3*e*v**2 - 1/48*a**3*e*x**4 - 5/24*a**3*e*x**2*I - 1/24*a**3*e*x**2*V - 1/24*a**3*e*x*x2 - 5/144*a**3*e*x1**2 + 1/48*a**3*e*y**4 - 5/24*a**3*e*y**2*I - 1/24*a**3*e*y**2*V + 1/24*a**3*e*y*y2 + 5/144*a**3*e*y1**2 - 5/6*a**3*e*I2 - 1/6*a**3*e*V2 - 2*a**3*e*K2 - 1/4*a**3*e1**2*x - 1/8*a**3*e1*l**2*u - 7/4*a**3*e1*l*u**2 - 1/8*a**3*e1*l*u1 - 1/6*a**3*e1*l*x**2 + 1/6*a**3*e1*l*y**2 - 8/3*a**3*e1*l*I - 1/3*a**3*e1*l*V - 1/8*a**3*e1*l1*u - 25/24*a**3*e1*u**3 - 7/4*a**3*e1*u*u1 - 89/96*a**3*e1*u*x**2 + 77/32*a**3*e1*u*y**2 + 74/3*a**3*e1*u*I + 2/3*a**3*e1*u*J + 4*a**3*e1*u*V - 1/24*a**3*e1*u2 - 1/6*a**3*e1*x*x1 + 1/6*a**3*e1*y*y1 - 8/3*a**3*e1*I1 - 1/3*a**3*e1*V1 - 5/24*a**3*e2*l*u - 13/8*a**3*e2*u**2 - 5/48*a**3*e2*u1 - 1/12*a**3*e2*x**2 + 1/12*a**3*e2*y**2 - 4/3*a**3*e2*I - 1/6*a**3*e2*V - 1/12*a**3*e3*u + 12*a**3*c*v + 1/12*a**3*g*l**2 + 1/2*a**3*g*l*u + 1/12*a**3*g*l1 + 29/12*a**3*g*u**2 + 1/4*a**3*g*u1 + 1/48*a**3*g*x**2 + 1/48*a**3*g*y**2 - 22*a**3*g*I - 2*a**3*g*V + 1/6*a**3*g1*l + 2*a**3*g1*u + 1/12*a**3*g2 - 2*a**3*r2 - 1/8*a**3*l**2*u**2*x + 1/12*a**3*l**2*v*y - 1/12*a**3*l**2*x*I - 7/6*a**3*l*u**3*x - 7/48*a**3*l*u**2*x1 - 1/4*a**3*l*u*u1*x - 1/6*a**3*l*u*x**3 + 1/6*a**3*l*u*x*y**2 - 10/3*a**3*l*u*x*I - 1/3*a**3*l*u*x*V + 1/12*a**3*l*v*y1 + 1/6*a**3*l*v1*y - 1/6*a**3*l*x*I1 - 1/12*a**3*l*x1*I - 1/8*a**3*l1*u**2*x + 1/12*a**3*l1*v*y - 1/12*a**3*l1*x*I + 1/16*a**3*u**4*x - 19/24*a**3*u**3*x1 - 7/4*a**3*u**2*u1*x + 175/24*a**3*u**2*v*y - 19/32*a**3*u**2*x**3 + 167/96*a**3*u**2*x*y**2 + 20/3*a**3*u**2*x*I + 1/3*a**3*u**2*x*J + 4/3*a**3*u**2*x*V - 3/64*a**3*u**2*x2 - 7/48*a**3*u*u1*x1 - 1/12*a**3*u*u2*x + 5/2*a**3*u*v1*y - 1/4*a**3*u*x**2*x1 + 1/6*a**3*u*x*y*y1 - 10/3*a**3*u*x*I1 - 1/3*a**3*u*x*V1 + 1/12*a**3*u*x1*y**2 - 5/3*a**3*u*x1*I - 1/6*a**3*u*x1*V - 1/16*a**3*u1**2*x - 1/12*a**3*u1*x**3 + 1/12*a**3*u1*x*y**2 - 5/3*a**3*u1*x*I - 1/6*a**3*u1*x*V + 1/48*a**3*v*x**2*y + 1/48*a**3*v*y**3 + 1/48*a**3*v*y2 + 1/12*a**3*v1*y1 + 1/12*a**3*v2*y - 1/48*a**3*x**3*I - 1/48*a**3*x*y**2*I - 1/12*a**3*x*I2 - 1/12*a**3*x1*I1 - 1/48*a**3*x2*I + 1/4*a**2*a1**2*e*y + 1/4*a**2*a1**2*v - 1/2*a**2*a1**2*x*y + 11/6*a**2*a1*e**3*l - 13/2*a**2*a1*e**3*u + 41/4*a**2*a1*e**2*e1 + 1/4*a**2*a1*e**2*l*x + 9/4*a**2*a1*e**2*u*x + 1/8*a**2*a1*e**2*x1 - 1/2*a**2*a1*e*e1*x - 3/8*a**2*a1*e*l**2*u - 3/4*a**2*a1*e*l*u**2 - 3/8*a**2*a1*e*l*u1 - 1/2*a**2*a1*e*l*x**2 + 1/2*a**2*a1*e*l*y**2 - 6*a**2*a1*e*l*I - a**2*a1*e*l*V - 3/8*a**2*a1*e*l1*u + 15/8*a**2*a1*e*u**3 - 3/4*a**2*a1*e*u*u1 - 73/32*a**2*a1*e*u*x**2 + 23/32*a**2*a1*e*u*y**2 + 38*a**2*a1*e*u*I + 2*a**2*a1*e*u*J + 8*a**2*a1*e*u*V - 1/8*a**2*a1*e*u2 - 1/2*a**2*a1*e*x*x1 + 1/2*a**2*a1*e*y*y1 - 6*a**2*a1*e*I1 - a**2*a1*e*V1 - 3/2*a**2*a1*e1*l*u - 1/4*a**2*a1*e1*u**2 - 3/4*a**2*a1*e1*u1 - a**2*a1*e1*x**2 + a**2*a1*e1*y**2 + 5*a**2*a1*e1*I - 5/4*a**2*a1*e2*u + 1/2*a**2*a1*g*l + a**2*a1*g*u + a**2*a1*g1 - 3/2*a**2*a1*l*u**2*x + 1/2*a**2*a1*l*v*y - a**2*a1*l*x*I - 7/8*a**2*a1*u**2*x1 - 3/2*a**2*a1*u*u1*x + 3/2*a**2*a1*u*v*y - a**2*a1*u*x**3 + a**2*a1*u*x*y**2 + 2*a**2*a1*u*x*I + 1/4*a**2*a1*v*y1 + a**2*a1*v1*y - a**2*a1*x*I1 - 1/2*a**2*a1*x1*I + 11/12*a**2*a2*e**3 + 1/8*a**2*a2*e**2*x - 5/8*a**2*a2*e*l*u + 7/8*a**2*a2*e*u**2 - 5/16*a**2*a2*e*u1 - 1/4*a**2*a2*e*x**2 + 1/4*a**2*a2*e*y**2 - 3*a**2*a2*e*I - 1/2*a**2*a2*e*V - 3/4*a**2*a2*e1*u + 1/4*a**2*a2*g - 3/4*a**2*a2*u**2*x + 1/4*a**2*a2*v*y - 1/2*a**2*a2*x*I - 1/4*a**2*a3*e*u - 81/8*a**2*e**4*v - 29/2*a**2*e**3*c - 1/8*a**2*e**3*l**2*y + 1/2*a**2*e**3*l*u*y - 1/8*a**2*e**3*l*y1 - 1/8*a**2*e**3*l1*y - 13/4*a**2*e**3*u**2*y + 1/4*a**2*e**3*u*y1 + 1/4*a**2*e**3*u1*y - 1/32*a**2*e**3*x**2*y - 1/32*a**2*e**3*y**3 - 1/32*a**2*e**3*y2 - 1/4*a**2*e**2*e1*l*y - 11/4*a**2*e**2*e1*u*y - 1/8*a**2*e**2*e1*y1 - 1/8*a**2*e**2*e2*y - 13/4*a**2*e**2*d1 + 13/4*a**2*e**2*d2 + 9/8*a**2*e**2*l**2*v + 1/8*a**2*e**2*l**2*x*y - 19/4*a**2*e**2*l*u*v + 3/4*a**2*e**2*l*u*x*y + 11/4*a**2*e**2*l*v1 + 1/8*a**2*e**2*l*x*y1 + 1/8*a**2*e**2*l*x1*y + 9/8*a**2*e**2*l1*v + 1/8*a**2*e**2*l1*x*y + 91/4*a**2*e**2*u**2*v + 13/8*a**2*e**2*u**2*x*y - 27/4*a**2*e**2*u*v1 + 3/8*a**2*e**2*u*x*y1 + 3/8*a**2*e**2*u*x1*y - 19/8*a**2*e**2*u1*v + 3/8*a**2*e**2*u1*x*y + 9/32*a**2*e**2*v*x**2 + 9/32*a**2*e**2*v*y**2 - 21*a**2*e**2*v*I - 3/2*a**2*e**2*v*V + 11/8*a**2*e**2*v2 + 1/32*a**2*e**2*x**3*y + 1/32*a**2*e**2*x*y**3 + 1/32*a**2*e**2*x*y2 + 5/96*a**2*e**2*x1*y1 + 1/32*a**2*e**2*x2*y - 1/4*a**2*e*e1**2*y + 9/2*a**2*e*e1*l*v + 1/2*a**2*e*e1*l*x*y - 13/2*a**2*e*e1*u*v + 3*a**2*e*e1*u*x*y + 6*a**2*e*e1*v1 + 1/4*a**2*e*e1*x*y1 + 1/4*a**2*e*e1*x1*y + 9/4*a**2*e*e2*v + 1/4*a**2*e*e2*x*y + 1/4*a**2*e*c*l**2 - 5/2*a**2*e*c*l*u + 1/4*a**2*e*c*l1 - 21/4*a**2*e*c*u**2 - 5/4*a**2*e*c*u1 + 1/16*a**2*e*c*x**2 + 1/16*a**2*e*c*y**2 - 22*a**2*e*c*I - 2*a**2*e*c*V + 1/2*a**2*e*c1*l - 4*a**2*e*c1*u + 1/4*a**2*e*c2 - 3*a**2*e*g*v + 2*a**2*e*r1 + 1/4*a**2*e*l**2*v*x + 1/4*a**2*e*l**2*y*I + 1/4*a**2*e*l*u**3*y + 1/8*a**2*e*l*u**2*y1 + 3*a**2*e*l*u*v*x + 1/2*a**2*e*l*u*x**2*y - 1/2*a**2*e*l*u*y**3 + 2*a**2*e*l*u*y*I + 1/4*a**2*e*l*v*x1 + 1/2*a**2*e*l*v1*x + 1/2*a**2*e*l*y*I1 + 1/4*a**2*e*l*y1*I + 1/4*a**2*e*l1*v*x + 1/4*a**2*e*l1*y*I - 13/16*a**2*e*u**4*y + 5/48*a**2*e*u**3*y1 + 3/8*a**2*e*u**2*u1*y + 75/8*a**2*e*u**2*v*x + 9/4*a**2*e*u**2*x**2*y - 3/4*a**2*e*u**2*y**3 - 4*a**2*e*u**2*y*I - a**2*e*u**2*y*V + 1/16*a**2*e*u**2*y2 + 1/8*a**2*e*u*u1*y1 + 3/2*a**2*e*u*v*x1 + 11/2*a**2*e*u*v1*x + 1/4*a**2*e*u*x**2*y1 + 1/2*a**2*e*u*x*x1*y - 3/4*a**2*e*u*y**2*y1 + 2*a**2*e*u*y*I1 + a**2*e*u*y1*I + 3/2*a**2*e*u1*v*x + 1/4*a**2*e*u1*x**2*y - 1/4*a**2*e*u1*y**3 + a**2*e*u1*y*I + 1/16*a**2*e*v*x**3 + 1/16*a**2*e*v*x*y**2 + 1/16*a**2*e*v*x2 + 1/4*a**2*e*v1*x1 + 1/4*a**2*e*v2*x + 1/16*a**2*e*x**2*y*I + 1/16*a**2*e*y**3*I + 1/4*a**2*e*y*I2 + 1/4*a**2*e*y1*I1 + 1/16*a**2*e*y2*I + 11/4*a**2*e1**2*v + 1/2*a**2*e1**2*x*y + 1/2*a**2*e1*c*l - 8*a**2*e1*c*u + 9/8*a**2*e1*l*u**2*y + 1/2*a**2*e1*l*v*x + a**2*e1*l*y*I + 1/8*a**2*e1*u**3*y + 7/8*a**2*e1*u**2*y1 + 9/8*a**2*e1*u*u1*y + 9/2*a**2*e1*u*v*x + a**2*e1*u*x**2*y - a**2*e1*u*y**3 - 8*a**2*e1*u*y*I - a**2*e1*u*y*V + 1/4*a**2*e1*v*x1 + a**2*e1*v1*x + a**2*e1*y*I1 + 1/2*a**2*e1*y1*I + 1/4*a**2*e2*c + 19/16*a**2*e2*u**2*y + 1/4*a**2*e2*v*x + 1/2*a**2*e2*y*I + 4*a**2*c*g + 1/2*a**2*c*l*u*x - 7/2*a**2*c*u**2*x + 1/4*a**2*c*u*x1 + 1/4*a**2*c*u1*x - 1/2*a**2*g*l*u*y - 1/4*a**2*g*u**2*y - 1/4*a**2*g*u*y1 - 1/4*a**2*g*u1*y - a**2*g1*u*y + 1/4*a**2*d1*l*u - 3/2*a**2*d1*u**2 + 1/8*a**2*d1*u1 - 11*a**2*d1*I - a**2*d1*V - 3/4*a**2*d2*l*u - 3/8*a**2*d2*u1 + 11*a**2*d2*I + a**2*d2*V - a**2*d21*u + 1/2*a**2*t1 + 1/2*a**2*t2 + 1/4*a**2*l**2*v*I + a**2*l*u**3*v + 3/4*a**2*l*u**3*x*y + 3/4*a**2*l*u**2*v1 + 1/2*a**2*l*u*v*x**2 - 1/2*a**2*l*u*v*y**2 + 2*a**2*l*u*v*I + a**2*l*u*x*y*I + 1/2*a**2*l*v*I1 + a**2*l*v1*I + 1/4*a**2*l1*v*I + 11/32*a**2*u**4*v - 5/16*a**2*u**4*x*y + 1/2*a**2*u**3*v1 + 23/48*a**2*u**3*x*y1 + 25/48*a**2*u**3*x1*y + 3/2*a**2*u**2*u1*v + 9/8*a**2*u**2*u1*x*y + 9/8*a**2*u**2*v*x**2 - 9/8*a**2*u**2*v*y**2 - 13/4*a**2*u**2*v*I - a**2*u**2*v*V + 5/8*a**2*u**2*v2 + 1/2*a**2*u**2*x**3*y - 1/2*a**2*u**2*x*y**3 - 5/2*a**2*u**2*x*y*I - 1/2*a**2*u**2*x*y*V + 3/4*a**2*u*u1*v1 + 1/2*a**2*u*v*x*x1 - 1/2*a**2*u*v*y*y1 + 2*a**2*u*v*I1 + a**2*u*v1*x**2 - a**2*u*v1*y**2 - 8*a**2*u*v1*I - a**2*u*v1*V + a**2*u*x*y*I1 + 1/2*a**2*u*x*y1*I + 1/2*a**2*u*x1*y*I + 1/4*a**2*u1*v*x**2 - 1/4*a**2*u1*v*y**2 + a**2*u1*v*I + 1/2*a**2*u1*x*y*I + 3/2*a**2*v**3 + 1/16*a**2*v*x**2*I + 1/16*a**2*v*y**2*I + 1/4*a**2*v*I2 + 3*a**2*v*K2 + a**2*v1*I1 + 1/2*a**2*v2*I + 17/6*a*a1**2*e**3 + 3/4*a*a1**2*e**2*x - a*a1**2*e*l*u + 5/2*a*a1**2*e*u**2 - 1/2*a*a1**2*e*u1 - 1/2*a*a1**2*e*x**2 + 1/2*a*a1**2*e*y**2 - 5*a*a1**2*e*I - a*a1**2*e*V - 3/4*a*a1**2*e1*u + 1/2*a*a1**2*g - 3/4*a*a1**2*u**2*x + 1/2*a*a1**2*v*y - 1/2*a*a1**2*x*I - a*a1*a2*e*u - 1/2*a*a1*e**3*l*y - a*a1*e**3*u*y - 1/4*a*a1*e**3*y1 - 3/2*a*a1*e**2*e1*y + 9/2*a*a1*e**2*l*v + 1/2*a*a1*e**2*l*x*y - 29/2*a*a1*e**2*u*v + 1/2*a*a1*e**2*u*x*y + 9/2*a*a1*e**2*v1 + 1/4*a*a1*e**2*x*y1 + 1/4*a*a1*e**2*x1*y + 9*a*a1*e*e1*v + a*a1*e*e1*x*y + a*a1*e*c*l - 11*a*a1*e*c*u + a*a1*e*c1 - 3/8*a*a1*e*l*u**2*y + a*a1*e*l*v*x + a*a1*e*l*y*I - 17/8*a*a1*e*u**3*y - 1/16*a*a1*e*u**2*y1 - 3/8*a*a1*e*u*u1*y + 6*a*a1*e*u*v*x + a*a1*e*u*x**2*y - a*a1*e*u*y**3 + 2*a*a1*e*u*y*I + 1/2*a*a1*e*v*x1 + a*a1*e*v1*x + a*a1*e*y*I1 + 1/2*a*a1*e*y1*I - a*a1*e1*c + 1/8*a*a1*e1*u**2*y + a*a1*e1*v*x + a*a1*e1*y*I - a*a1*c*u*x - a*a1*g*u*y - 1/2*a*a1*d1*u - 1/2*a*a1*d2*u + a*a1*l*v*I + 1/2*a*a1*u**3*v + 1/4*a*a1*u**2*v1 + a*a1*u*v*x**2 - a*a1*u*v*y**2 + 2*a*a1*u*v*I + a*a1*u*x*y*I + a*a1*v*I1 + a*a1*v1*I - 1/4*a*a2*e**3*y + 9/4*a*a2*e**2*v + 1/4*a*a2*e**2*x*y + 1/2*a*a2*e*c - 5/16*a*a2*e*u**2*y + 1/2*a*a2*e*v*x + 1/2*a*a2*e*y*I + 1/2*a*a2*v*I + 11/12*a*e**7 - 23/120*a*e**5*l**2 + 11/5*a*e**5*l*u - 23/120*a*e**5*l1 - 73/60*a*e**5*u**2 + 11/10*a*e**5*u1 - 23/480*a*e**5*x**2 - 23/480*a*e**5*y**2 - 8*a*e**5*I - a*e**5*V - 23/12*a*e**4*e1*l + 155/12*a*e**4*e1*u - 23/24*a*e**4*e2 - 35/12*a*e**4*g - 1/16*a*e**4*l**2*x + 1/4*a*e**4*l*u*x - 1/16*a*e**4*l*x1 - 1/16*a*e**4*l1*x + 23/24*a*e**4*u**2*x + 1/8*a*e**4*u*x1 + 1/8*a*e**4*u1*x - 1/64*a*e**4*x**3 - 1/64*a*e**4*x*y**2 - 1/64*a*e**4*x2 - 23/6*a*e**3*e1**2 - 1/2*a*e**3*e1*l*x + a*e**3*e1*u*x - 1/4*a*e**3*e1*x1 - 1/4*a*e**3*e2*x - 1/2*a*e**3*l**2*u**2 + 1/12*a*e**3*l**2*x**2 - 1/12*a*e**3*l**2*y**2 + 5/6*a*e**3*l**2*I + 1/6*a*e**3*l**2*V + 2/3*a*e**3*l*u**3 - a*e**3*l*u*u1 - 1/12*a*e**3*l*u*x**2 + 1/12*a*e**3*l*u*y**2 - 20/3*a*e**3*l*u*I - 2/3*a*e**3*l*u*J - 2*a*e**3*l*u*V + 1/6*a*e**3*l*x*x1 - 1/6*a*e**3*l*y*y1 + 5/3*a*e**3*l*I1 + 1/3*a*e**3*l*V1 - 1/2*a*e**3*l1*u**2 + 1/12*a*e**3*l1*x**2 - 1/12*a*e**3*l1*y**2 + 5/6*a*e**3*l1*I + 1/6*a*e**3*l1*V - 13/16*a*e**3*u**4 + a*e**3*u**2*u1 + 29/24*a*e**3*u**2*x**2 - 31/24*a*e**3*u**2*y**2 + 31/3*a*e**3*u**2*I + 2*a*e**3*u**2*J + 7/3*a*e**3*u**2*V - 1/3*a*e**3*u*u2 - 1/12*a*e**3*u*x*x1 + 1/12*a*e**3*u*y*y1 - 20/3*a*e**3*u*I1 - 2/3*a*e**3*u*J1 - 2*a*e**3*u*V1 - 1/4*a*e**3*u1**2 - 1/24*a*e**3*u1*x**2 + 1/24*a*e**3*u1*y**2 - 10/3*a*e**3*u1*I - 1/3*a*e**3*u1*J - a*e**3*u1*V - a*e**3*v**2 + 1/48*a*e**3*x**4 + 5/24*a*e**3*x**2*I + 1/24*a*e**3*x**2*V + 1/24*a*e**3*x*x2 + 5/144*a*e**3*x1**2 - 1/48*a*e**3*y**4 + 5/24*a*e**3*y**2*I + 1/24*a*e**3*y**2*V - 1/24*a*e**3*y*y2 - 5/144*a*e**3*y1**2 + 5/6*a*e**3*I2 + 1/6*a*e**3*V2 - 2*a*e**3*K2 - 3/4*a*e**2*e1**2*x - 3/8*a*e**2*e1*l**2*u - 3/8*a*e**2*e1*l*u1 + 1/2*a*e**2*e1*l*x**2 - 1/2*a*e**2*e1*l*y**2 + 5*a*e**2*e1*l*I + a*e**2*e1*l*V - 3/8*a*e**2*e1*l1*u + 7/8*a*e**2*e1*u**3 - 9/32*a*e**2*e1*u*x**2 + 7/32*a*e**2*e1*u*y**2 - 28*a*e**2*e1*u*I - 2*a*e**2*e1*u*J - 7*a*e**2*e1*u*V - 1/8*a*e**2*e1*u2 + 1/2*a*e**2*e1*x*x1 - 1/2*a*e**2*e1*y*y1 + 5*a*e**2*e1*I1 + a*e**2*e1*V1 - 5/8*a*e**2*e2*l*u + a*e**2*e2*u**2 - 5/16*a*e**2*e2*u1 + 1/4*a*e**2*e2*x**2 - 1/4*a*e**2*e2*y**2 + 5/2*a*e**2*e2*I + 1/2*a*e**2*e2*V - 1/4*a*e**2*e3*u + 6*a*e**2*c*v + 1/4*a*e**2*g*l**2 - 3*a*e**2*g*l*u + 1/4*a*e**2*g*l1 + 3/4*a*e**2*g*u**2 - 3/2*a*e**2*g*u1 + 1/16*a*e**2*g*x**2 + 1/16*a*e**2*g*y**2 + 8*a*e**2*g*I + a*e**2*g*V + 1/2*a*e**2*g1*l - 3*a*e**2*g1*u + 1/4*a*e**2*g2 - 1/4*a*e**2*l**2*v*y + 1/4*a*e**2*l**2*x*I + 1/4*a*e**2*l*u**3*x - 1/8*a*e**2*l*u**2*x1 - 3*a*e**2*l*u*v*y + 1/2*a*e**2*l*u*x**3 - 1/2*a*e**2*l*u*x*y**2 + a*e**2*l*u*x*I - 1/4*a*e**2*l*v*y1 - 1/2*a*e**2*l*v1*y + 1/2*a*e**2*l*x*I1 + 1/4*a*e**2*l*x1*I - 1/4*a*e**2*l1*v*y + 1/4*a*e**2*l1*x*I - 7/16*a*e**2*u**4*x + 3/16*a*e**2*u**3*x1 + 3/8*a*e**2*u**2*u1*x - 31/8*a*e**2*u**2*v*y + 1/4*a*e**2*u**2*x**3 - 3/4*a*e**2*u**2*x*y**2 - 1/2*a*e**2*u**2*x*V - 1/16*a*e**2*u**2*x2 - 1/8*a*e**2*u*u1*x1 - 3/2*a*e**2*u*v*y1 - 3*a*e**2*u*v1*y + 3/4*a*e**2*u*x**2*x1 - 1/2*a*e**2*u*x*y*y1 + a*e**2*u*x*I1 - 1/4*a*e**2*u*x1*y**2 + 1/2*a*e**2*u*x1*I - 3/2*a*e**2*u1*v*y + 1/4*a*e**2*u1*x**3 - 1/4*a*e**2*u1*x*y**2 + 1/2*a*e**2*u1*x*I - 1/16*a*e**2*v*x**2*y - 1/16*a*e**2*v*y**3 - 1/16*a*e**2*v*y2 - 1/4*a*e**2*v1*y1 - 1/4*a*e**2*v2*y + 1/16*a*e**2*x**3*I + 1/16*a*e**2*x*y**2*I + 1/4*a*e**2*x*I2 + 1/4*a*e**2*x1*I1 + 1/16*a*e**2*x2*I - a*e*e1**2*l*u + 5/2*a*e*e1**2*u**2 - 1/2*a*e*e1**2*u1 + 1/2*a*e*e1**2*x**2 - 1/2*a*e*e1**2*y**2 + 5*a*e*e1**2*I + a*e*e1**2*V - a*e*e1*e2*u + a*e*e1*g*l - 9*a*e*e1*g*u + a*e*e1*g1 + 3/8*a*e*e1*l*u**2*x - a*e*e1*l*v*y + a*e*e1*l*x*I + 9/8*a*e*e1*u**3*x + 1/16*a*e*e1*u**2*x1 + 3/8*a*e*e1*u*u1*x - 6*a*e*e1*u*v*y + a*e*e1*u*x**3 - a*e*e1*u*x*y**2 + 2*a*e*e1*u*x*I - 1/2*a*e*e1*v*y1 - a*e*e1*v1*y + a*e*e1*x*I1 + 1/2*a*e*e1*x1*I + 1/2*a*e*e2*g + 5/16*a*e*e2*u**2*x - 1/2*a*e*e2*v*y + 1/2*a*e*e2*x*I + 4*a*e*c**2 + 13/4*a*e*c*u**2*y + 2*a*e*g**2 - 5/4*a*e*g*u**2*x + 5/64*a*e*l**2*u**4 + 1/2*a*e*l**2*K2 + 3/16*a*e*l*u**5 + 5/16*a*e*l*u**3*u1 + 5/8*a*e*l*u**3*x**2 + 5/8*a*e*l*u**3*y**2 - 5*a*e*l*u*v**2 - a*e*l*u*v*x*y + a*e*l*u*x**2*I - a*e*l*u*y**2*I - a*e*l*u*K1 - 3*a*e*l*u*K2 + a*e*l*K21 + 5/64*a*e*l1*u**4 + 1/2*a*e*l1*K2 + 7/48*a*e*u**6 + 15/32*a*e*u**4*u1 + 179/768*a*e*u**4*x**2 + 563/768*a*e*u**4*y**2 + 5/48*a*e*u**3*u2 + 9/16*a*e*u**3*x*x1 + 9/16*a*e*u**3*y*y1 + 15/64*a*e*u**2*u1**2 + 15/16*a*e*u**2*u1*x**2 + 15/16*a*e*u**2*u1*y**2 - 5*a*e*u**2*v**2 - 3*a*e*u**2*v*x*y + 1/2*a*e*u**2*x**4 - 1/2*a*e*u**2*x**2*y**2 - 3/4*a*e*u**2*x**2*I - 1/2*a*e*u**2*x**2*V + 1/2*a*e*u**2*y**4 + 3/4*a*e*u**2*y**2*I + 1/2*a*e*u**2*y**2*V + 2*a*e*u**2*K1 + 7/2*a*e*u**2*K2 + 1/2*a*e*u**2*K0 - 10*a*e*u*v*v1 - 1/2*a*e*u*v*x*y1 - 1/2*a*e*u*v*x1*y - a*e*u*v1*x*y + a*e*u*x**2*I1 + a*e*u*x*x1*I - a*e*u*y**2*I1 - a*e*u*y*y1*I - a*e*u*K11 - 3*a*e*u*K21 - 5/2*a*e*u1*v**2 - 1/2*a*e*u1*v*x*y + 1/2*a*e*u1*x**2*I - 1/2*a*e*u1*y**2*I - 1/2*a*e*u1*K1 - 3/2*a*e*u1*K2 + 1/8*a*e*x**2*K2 + 1/8*a*e*y**2*K2 + 1/2*a*e*K22 - 1/4*a*e1**3*u + 1/2*a*e1**2*g + 3/8*a*e1**2*u**2*x - 1/2*a*e1**2*v*y + 1/2*a*e1**2*x*I + 2*a*e1*c*u*y + 5/32*a*e1*l*u**4 + 3/4*a*e1*l*u**2*I + a*e1*l*K2 + 3/16*a*e1*u**5 + 5/16*a*e1*u**3*u1 + 15/16*a*e1*u**3*x**2 + 3/16*a*e1*u**3*y**2 + 1/4*a*e1*u**3*I - 1/4*a*e1*u**3*V + 3/4*a*e1*u**2*I1 + 3/4*a*e1*u*u1*I - 6*a*e1*u*v**2 - a*e1*u*v*x*y + a*e1*u*x**2*I - a*e1*u*y**2*I - a*e1*u*K1 - 5*a*e1*u*K2 + a*e1*K21 + 9/64*a*e2*u**4 + 5/8*a*e2*u**2*I + 1/2*a*e2*K2 + 2*a*c*d1 - 2*a*c*d2 + 2*a*c*u**2*v + a*c*u**2*x*y + 2*a*c*u*v1 - a*g*l*u*I - 3/16*a*g*u**4 - 1/2*a*g*u**2*x**2 + 1/2*a*g*u**2*y**2 + a*g*u**2*I + 1/2*a*g*u**2*V - a*g*u*I1 - 1/2*a*g*u1*I + a*g*v**2 + 2*a*g*K2 - 1/4*a*g1*u**3 - a*g1*u*I + 5/8*a*d1*u**2*y - 1/8*a*d2*u**2*y + 1/2*a*r2*u**2 + 3/32*a*l*u**5*x + 1/4*a*l*u**3*v*y + 1/2*a*l*u**3*x*I - a*l*u*v*y*I + a*l*u*x*K2 + 1/32*a*u**6*x + 11/192*a*u**5*x1 + 15/64*a*u**4*u1*x + 5/16*a*u**4*v*y + 11/32*a*u**4*x**3 + 3/32*a*u**4*x*y**2 + 1/8*a*u**4*x*I - 1/8*a*u**4*x*V + 5/48*a*u**3*v*y1 + 1/4*a*u**3*v1*y + 1/2*a*u**3*x*I1 + 7/24*a*u**3*x1*I + 3/8*a*u**2*u1*v*y + 3/4*a*u**2*u1*x*I - a*u**2*v**2*x - 1/2*a*u**2*v*x**2*y + 1/2*a*u**2*v*y**3 + 1/2*a*u**2*v*y*I + 1/2*a*u**2*v*y*V + 1/2*a*u**2*x**3*I - 1/2*a*u**2*x*y**2*I - 1/2*a*u**2*x*K1 - 1/2*a*u**2*x*K2 - a*u*v*y*I1 - 1/2*a*u*v*y1*I - a*u*v1*y*I + a*u*x*K21 + 1/2*a*u*x1*K2 - 1/2*a*u1*v*y*I + 1/2*a*u1*x*K2 - 1/4*a1**3*e*u - 1/4*a1**2*e**3*y + 9/4*a1**2*e**2*v + 1/4*a1**2*e**2*x*y + 1/2*a1**2*e*c - 3/8*a1**2*e*u**2*y + 1/2*a1**2*e*v*x + 1/2*a1**2*e*y*I + 1/2*a1**2*v*I - 23/60*a1*e**5*l + 187/60*a1*e**5*u - 35/24*a1*e**4*e1 - 1/8*a1*e**4*l*x + 17/24*a1*e**4*u*x - 1/16*a1*e**4*x1 - 1/2*a1*e**3*e1*x - 1/8*a1*e**3*l**2*u - a1*e**3*l*u**2 - 1/8*a1*e**3*l*u1 + 1/6*a1*e**3*l*x**2 - 1/6*a1*e**3*l*y**2 + 5/3*a1*e**3*l*I + 1/3*a1*e**3*l*V - 1/8*a1*e**3*l1*u - 1/24*a1*e**3*u**3 - a1*e**3*u*u1 - 3/32*a1*e**3*u*x**2 + 7/96*a1*e**3*u*y**2 - 44/3*a1*e**3*u*I - 2/3*a1*e**3*u*J - 3*a1*e**3*u*V - 1/24*a1*e**3*u2 + 1/6*a1*e**3*x*x1 - 1/6*a1*e**3*y*y1 + 5/3*a1*e**3*I1 + 1/3*a1*e**3*V1 - 5/4*a1*e**2*e1*l*u + 1/2*a1*e**2*e1*u**2 - 5/8*a1*e**2*e1*u1 + 1/2*a1*e**2*e1*x**2 - 1/2*a1*e**2*e1*y**2 + a1*e**2*e1*I + 1/2*a1*e**2*e1*V - 3/4*a1*e**2*e2*u + 1/2*a1*e**2*g*l - 5*a1*e**2*g*u + 1/2*a1*e**2*g1 - 3/4*a1*e**2*l*u**2*x - 1/2*a1*e**2*l*v*y + 1/2*a1*e**2*l*x*I - 5/8*a1*e**2*u**3*x - 9/16*a1*e**2*u**2*x1 - 3/4*a1*e**2*u*u1*x - 3*a1*e**2*u*v*y + 1/2*a1*e**2*u*x**3 - 1/2*a1*e**2*u*x*y**2 - 3*a1*e**2*u*x*I - 1/2*a1*e**2*u*x*V - 1/4*a1*e**2*v*y1 - 1/2*a1*e**2*v1*y + 1/2*a1*e**2*x*I1 + 1/4*a1*e**2*x1*I - 3/4*a1*e*e1**2*u - 5/8*a1*e*e1*u**2*x - a1*e*e1*v*y + a1*e*e1*x*I - a1*e*g*u*x + 5/32*a1*e*l*u**4 - 3/4*a1*e*l*u**2*I + a1*e*l*K2 + 3/16*a1*e*u**5 + 5/16*a1*e*u**3*u1 - 5/16*a1*e*u**3*x**2 + 15/16*a1*e*u**3*y**2 - 1/4*a1*e*u**3*I + 1/4*a1*e*u**3*V - 3/4*a1*e*u**2*I1 - 3/4*a1*e*u*u1*I - 6*a1*e*u*v**2 - a1*e*u*v*x*y + a1*e*u*x**2*I - a1*e*u*y**2*I - a1*e*u*K1 - 5*a1*e*u*K2 + a1*e*K21 - 1/2*a1*e1*v**2 + 1/4*a1*g*u**3 - a1*g*u*I + 1/2*a1*u**3*v*y - 1/2*a1*u*v**2*x - a1*u*v*y*I - 23/120*a2*e**5 - 1/16*a2*e**4*x - 5/24*a2*e**3*l*u - 1/2*a2*e**3*u**2 - 5/48*a2*e**3*u1 + 1/12*a2*e**3*x**2 - 1/12*a2*e**3*y**2 + 5/6*a2*e**3*I + 1/6*a2*e**3*V - 3/4*a2*e**2*e1*u + 1/4*a2*e**2*g - 5/8*a2*e**2*u**2*x - 1/4*a2*e**2*v*y + 1/4*a2*e**2*x*I + 9/64*a2*e*u**4 - 5/8*a2*e*u**2*I + 1/2*a2*e*K2 - 1/12*a3*e**3*u - 11/8*e**6*v - 11/12*e**5*c + 1/80*e**5*l**2*y + 29/60*e**5*l*u*y + 1/80*e**5*l*y1 + 1/80*e**5*l1*y - 71/120*e**5*u**2*y + 29/120*e**5*u*y1 + 29/120*e**5*u1*y + 1/320*e**5*x**2*y + 1/320*e**5*y**3 + 1/320*e**5*y2 + 1/8*e**4*e1*l*y + 47/24*e**4*e1*u*y + 1/16*e**4*e1*y1 + 1/16*e**4*e2*y - 11/24*e**4*d1 + 11/24*e**4*d2 + 1/16*e**4*l**2*v - 1/48*e**4*l**2*x*y - 1/4*e**4*l*u*v - 1/24*e**4*l*u*x*y + 1/8*e**4*l*v1 - 1/48*e**4*l*x*y1 - 1/48*e**4*l*x1*y + 1/16*e**4*l1*v - 1/48*e**4*l1*x*y - 53/24*e**4*u**2*v - 7/16*e**4*u**2*x*y - 17/24*e**4*u*v1 - 1/48*e**4*u*x*y1 - 1/48*e**4*u*x1*y - 1/8*e**4*u1*v - 1/48*e**4*u1*x*y + 1/64*e**4*v*x**2 + 1/64*e**4*v*y**2 + 12*e**4*v*I + 3/2*e**4*v*V + 1/16*e**4*v2 - 1/192*e**4*x**3*y - 1/192*e**4*x*y**3 - 1/192*e**4*x*y2 - 5/576*e**4*x1*y1 - 1/192*e**4*x2*y + 1/4*e**3*e1**2*y + 1/2*e**3*e1*l*v - 1/6*e**3*e1*l*x*y - 5/2*e**3*e1*u*v - 1/6*e**3*e1*u*x*y + 1/2*e**3*e1*v1 - 1/12*e**3*e1*x*y1 - 1/12*e**3*e1*x1*y + 1/4*e**3*e2*v - 1/12*e**3*e2*x*y + 1/12*e**3*c*l**2 + 1/12*e**3*c*l1 + 5/12*e**3*c*u**2 + 1/48*e**3*c*x**2 + 1/48*e**3*c*y**2 + 8*e**3*c*I + e**3*c*V + 1/6*e**3*c1*l + 1/12*e**3*c2 + 3*e**3*g*v + 1/8*e**3*l**2*u**2*y - 1/12*e**3*l**2*v*x - 1/12*e**3*l**2*y*I + 2/3*e**3*l*u**3*y + 7/48*e**3*l*u**2*y1 + 1/4*e**3*l*u*u1*y - 1/6*e**3*l*u*x**2*y + 1/6*e**3*l*u*y**3 - 7/3*e**3*l*u*y*I - 1/3*e**3*l*u*y*V - 1/12*e**3*l*v*x1 - 1/6*e**3*l*v1*x - 1/6*e**3*l*y*I1 - 1/12*e**3*l*y1*I + 1/8*e**3*l1*u**2*y - 1/12*e**3*l1*v*x - 1/12*e**3*l1*y*I + 3/16*e**3*u**4*y + 1/3*e**3*u**3*y1 + e**3*u**2*u1*y - 43/24*e**3*u**2*v*x - 23/96*e**3*u**2*x**2*y + 3/32*e**3*u**2*y**3 + 8/3*e**3*u**2*y*I + 1/3*e**3*u**2*y*J + 5/6*e**3*u**2*y*V + 3/64*e**3*u**2*y2 + 7/48*e**3*u*u1*y1 + 1/12*e**3*u*u2*y - 1/12*e**3*u*x**2*y1 - 1/6*e**3*u*x*x1*y + 1/4*e**3*u*y**2*y1 - 7/3*e**3*u*y*I1 - 1/3*e**3*u*y*V1 - 7/6*e**3*u*y1*I - 1/6*e**3*u*y1*V + 1/16*e**3*u1**2*y - 1/12*e**3*u1*x**2*y + 1/12*e**3*u1*y**3 - 7/6*e**3*u1*y*I - 1/6*e**3*u1*y*V - 1/48*e**3*v*x**3 - 1/48*e**3*v*x*y**2 - 1/48*e**3*v*x2 - 1/12*e**3*v1*x1 - 1/12*e**3*v2*x - 1/48*e**3*x**2*y*I - 1/48*e**3*y**3*I - 1/12*e**3*y*I2 - 1/12*e**3*y1*I1 - 1/48*e**3*y2*I + 3/4*e**2*e1**2*v - 1/4*e**2*e1**2*x*y + 1/2*e**2*e1*c*l - e**2*e1*c*u + 1/2*e**2*e1*c1 + 9/8*e**2*e1*l*u**2*y - 1/2*e**2*e1*l*v*x - 1/2*e**2*e1*l*y*I + 1/2*e**2*e1*u**3*y + 9/16*e**2*e1*u**2*y1 + 9/8*e**2*e1*u*u1*y - 1/2*e**2*e1*u*x**2*y + 1/2*e**2*e1*u*y**3 - 3*e**2*e1*u*y*I - 1/2*e**2*e1*u*y*V - 1/4*e**2*e1*v*x1 - 1/2*e**2*e1*v1*x - 1/2*e**2*e1*y*I1 - 1/4*e**2*e1*y1*I + 1/4*e**2*e2*c + 11/16*e**2*e2*u**2*y - 1/4*e**2*e2*v*x - 1/4*e**2*e2*y*I + 2*e**2*c*g + 1/2*e**2*c*l*u*x + 1/4*e**2*c*u**2*x + 1/4*e**2*c*u*x1 + 1/4*e**2*c*u1*x + 1/2*e**2*c1*u*x - 1/2*e**2*g*l*u*y + 3/2*e**2*g*u**2*y - 1/4*e**2*g*u*y1 - 1/4*e**2*g*u1*y - 1/2*e**2*g1*u*y + 1/2*e**2*d1*l*u + 1/4*e**2*d1*u1 + 4*e**2*d1*I + 1/2*e**2*d1*V + 1/2*e**2*d11*u + 1/2*e**2*d2*u**2 - 4*e**2*d2*I - 1/2*e**2*d2*V - 1/4*e**2*l**2*v*I + 1/2*e**2*l*u**3*v + 1/2*e**2*l*u**3*x*y + 3/8*e**2*l*u**2*v1 - 1/2*e**2*l*u*v*x**2 + 1/2*e**2*l*u*v*y**2 - e**2*l*u*v*I - 1/2*e**2*l*u*x*y*I - 1/2*e**2*l*v*I1 - 1/2*e**2*l*v1*I - 1/4*e**2*l1*v*I + 19/32*e**2*u**4*v + 5/16*e**2*u**4*x*y + 1/2*e**2*u**3*v1 + 7/24*e**2*u**3*x*y1 + 1/3*e**2*u**3*x1*y + 3/4*e**2*u**2*u1*v + 3/4*e**2*u**2*u1*x*y - 3/8*e**2*u**2*v*x**2 + 3/8*e**2*u**2*v*y**2 - 3/4*e**2*u**2*v*I + 1/2*e**2*u**2*v*V + 5/16*e**2*u**2*v2 - 1/4*e**2*u**2*x**3*y + 1/4*e**2*u**2*x*y**3 + 1/2*e**2*u**2*x*y*I + 1/4*e**2*u**2*x*y*V + 3/8*e**2*u*u1*v1 - 1/2*e**2*u*v*x*x1 + 1/2*e**2*u*v*y*y1 - e**2*u*v*I1 - 1/2*e**2*u*v1*x**2 + 1/2*e**2*u*v1*y**2 + 3*e**2*u*v1*I + 1/2*e**2*u*v1*V - 1/2*e**2*u*x*y*I1 - 1/4*e**2*u*x*y1*I - 1/4*e**2*u*x1*y*I - 1/4*e**2*u1*v*x**2 + 1/4*e**2*u1*v*y**2 - 1/2*e**2*u1*v*I - 1/4*e**2*u1*x*y*I + 3/2*e**2*v**3 - 1/16*e**2*v*x**2*I - 1/16*e**2*v*y**2*I - 1/4*e**2*v*I2 + 3*e**2*v*K2 - 1/2*e**2*v1*I1 - 1/4*e**2*v2*I + 1/2*e*e1**2*c + 3/4*e*e1**2*u**2*y - 1/2*e*e1**2*v*x - 1/2*e*e1**2*y*I + e*e1*c*u*x + 1/2*e*e1*d1*u + 1/2*e*e1*d2*u - e*e1*l*v*I + 1/2*e*e1*u**3*v + 1/2*e*e1*u**3*x*y + 1/4*e*e1*u**2*v1 - e*e1*u*v*x**2 + e*e1*u*v*y**2 - 2*e*e1*u*v*I - e*e1*u*x*y*I - e*e1*v*I1 - e*e1*v1*I - 1/2*e*e2*v*I + e*c*l*u*I - 3/16*e*c*u**4 + 1/2*e*c*u**2*x**2 - 1/2*e*c*u**2*y**2 - e*c*u**2*I - 1/2*e*c*u**2*V + e*c*u*I1 + 1/2*e*c*u1*I + e*c*v**2 + 2*e*c*K2 - 1/4*e*c1*u**3 + e*c1*u*I + e*g*d1 - e*g*d2 + e*g*u**2*v + 1/2*e*g*u**2*x*y + e*g*u*v1 + 3/8*e*d1*u**2*x + 1/8*e*d2*u**2*x + 1/2*e*r1*u**2 - 3/32*e*l*u**5*y - 1/4*e*l*u**3*v*x + 1/2*e*l*u**3*y*I - e*l*u*v*x*I - e*l*u*y*K2 - 1/32*e*u**6*y - 11/192*e*u**5*y1 - 15/64*e*u**4*u1*y + 3/16*e*u**4*v*x + 5/32*e*u**4*x**2*y - 11/32*e*u**4*y**3 + 1/8*e*u**4*y*I - 1/8*e*u**4*y*V - 5/48*e*u**3*v*x1 + 1/4*e*u**3*v1*x + 1/2*e*u**3*y*I1 + 7/24*e*u**3*y1*I - 3/8*e*u**2*u1*v*x + 3/4*e*u**2*u1*y*I + e*u**2*v**2*y - 1/2*e*u**2*v*x**3 + 1/2*e*u**2*v*x*y**2 + 1/2*e*u**2*v*x*I + 1/2*e*u**2*v*x*V - 1/2*e*u**2*x**2*y*I + 1/2*e*u**2*y**3*I + 1/2*e*u**2*y*K1 + 1/2*e*u**2*y*K2 - e*u*v*x*I1 - 1/2*e*u*v*x1*I - e*u*v1*x*I - e*u*y*K21 - 1/2*e*u*y1*K2 - 1/2*e*u1*v*x*I - 1/2*e*u1*y*K2 - 1/2*e1**2*v*I + 1/4*e1*c*u**3 + e1*c*u*I - 1/2*e1*u**3*v*x + 1/2*e1*u*v**2*y - e1*u*v*x*I - 1/2*c*g*u**2 + 1/8*c*u**4*x - 1/2*c*u**2*v*y + 1/2*c*u**2*x*I - 1/8*g*u**4*y + 1/2*g*u**2*v*x + 1/2*g*u**2*y*I + 1/32*d1*u**4 + 1/4*d1*u**2*I + 1/2*d1*v**2 + d1*K2 - 1/32*d2*u**4 + 1/4*d2*u**2*I - 1/2*d2*v**2 - d2*K2 - 1/32*l*u**5*v - 1/3*l*u*v**3 - l*u*v*K2 - 5/64*u**4*u1*v - 7/32*u**4*v*x**2 - 7/32*u**4*v*y**2 + 2/3*u**2*v**3 + 1/4*u**2*v**2*x*y - 1/2*u**2*v*x**2*I + 1/2*u**2*v*y**2*I + 1/2*u**2*v*K1 + 1/2*u**2*v*K2 - 1/2*u*v**2*v1 - u*v*K21 - 1/6*u1*v**3 - 1/2*u1*v*K2
1168:## B3
1267:  "R_genW3_3": "-1/2*tau**2*a*e*K0 + 1/2*a*e*u**2*K0",
1292:  "R_genW3_3_CORRECTED": "0",
1388:## statement
2399:## statement
3386:## statement
4439:## statement
5102:## statement
6225:- `Run_id: <run_id>` — the service's handle for this verification
6286:1. Read `Run_id`, `Statement`, `Proof`.
6479:10:## statement
6518:10:## statement
6535:../fact_graph/facts/2c98210dc59fde04.md:10:## statement
6551:../fact_graph/facts/e134fee5ad2d6fa8.md:10:## statement
6585:## statement
6790:## statement
7113:## statement
7227:## statement

exec
/bin/bash -lc "sed -n '1,95p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 49bf9327e2f93d1d
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete second periodic obstruction on the double-degenerate orthogonal loop

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are

exec
/bin/bash -lc "sed -n '1,110p' ../fact_graph/facts/aa913544e84338bb.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: aa913544e84338bb
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [49bf9327e2f93d1d, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Full third transport and finite classification of the periodic formal kernel

Stage11 author A, controlled round02. Execution backend: PHAROS.
AUTHOR_UNVERIFIED; prepared as one whole review object. The only accepted
mathematical predecessors are 49bf9327e2f93d1d and 5c672a0e2a039ba2.

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_1,D_2 in R^3. Each material is path connected, each complete boundary
Gamma_i is connected, compact, embedded, one-sided and C-infinity, and
each own exterior G_i=R^3 minus closure(D_i) is connected. Let
p(x)=exp(ik d dot x) with coefficient one. The actual fields U_i=p+s_i
satisfy (Delta+k^2)U_i=0 in G_i, zero trace on the whole Gamma_i, and
s_i outgoing. Their complete complex far fields use

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)), omega in S^2.

Let E be the unbounded component of G_1 intersect G_2. Suppose
Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve gamma. Its material-to-own-fluid normals nu_1,nu_2
are orthogonal on this curve. Fix a marked origin and the arclength
s in R/(L Z), L>0, oriented by T=gamma'=nu_1 cross nu_2. Put
e_1=nu_2, e_2=nu_1 and define real smooth periodic functions x,y,tau by

    T'=x e_1+y e_2,
    e_1'=-x T+tau e_2,   e_2'=-y T-tau e_1.

Assume tau is nowhere zero. In the tube
Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), the original walls are

    Gamma_1: (X,Y)=(t,f_1(s,t)),
    Gamma_2: (X,Y)=(-f_2(s,t),t),

where f_i(s,0)=partial_t f_i(s,0)=0 and f_i are real smooth periodic
functions. All their coefficients f_(i,a)=[t^a]f_i, a>=2, are retained,
with factorial denominators included. Put

    a=f_(1,2), e=f_(2,2), delta=f_(1,3)+f_(2,3),
    psi(s)=integral_0^s delta/tau,   psi(L)=0,   w=exp(2 psi),
    h_j=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi),
    c_j=j(j+2)tau/(j+1),
    L_j u=c_j (u'-(h_j'/h_j)u)
          =j(j+2)/(j+1)[tau u'+(tau'/2+(j+1)delta)u],

where j in the last three expressions is a positive even integer.
Every h_j is positive, smooth, periodic and h_j(0)=1.
Primes denote s derivatives. Define for every integer l>=0

    H_l=Im(X+iY)^l, C_l=Re(X+iY)^l,
    rho=xX+yY, K_c=x^2+y^2,
    J_rot=-Y partial_X+X partial_Y, D=partial_s-tau J_rot,
    beta=D rho, D beta=D(beta).

The real positive conjugation W=(1-rho)^(1/2)U gives the exact finite-jet
operator

    Lcal=Delta_perp+D((1-rho)^(-2)D)+k^2
         +K_c/[4(1-rho)^2]+(D beta)/[2(1-rho)^3]
         +5 beta^2/[4(1-rho)^4].                         (S1)

All operator products act on the entire expression to their right.
The part raising transverse degree by a nonnegative integer q is

    Q_q=(q+1)rho^q D^2+q(q+1)rho^(q-1)beta D
        +(q+1)K_c rho^q/4+q(q+1)rho^(q-1)(D beta)/4
        +5q(q-1)(q+1)rho^(q-2)beta^2/24+k^2 1_(q=0).     (S2)

Zero-prefactor terms are omitted before powers are taken. A formal
tower means W=sum_(l>=0)W_l, each W_l a real homogeneous polynomial
of degree l in X,Y with smooth periodic coefficients in s. Let J be
the real vector space of towers satisfying Lcal W=0 and both original
wall substitutions W(s,t,f_1(s,t))=W(s,-f_2(s,t),t)=0 coefficient by
coefficient. No convergence or physical realizability belongs to this
definition. Let Delta_perp=partial_X^2+partial_Y^2.

The following prescriptions define every scalar in the theorem. They
are also usable on the marked interval [0,L] without imposing endpoint
matching. Set zeta=X+iY and zetabar=X-iY, and define the real
harmonic-free inverse on a homogeneous polynomial by

    I(sum F_ab zeta^a zetabar^b)
       =sum F_ab zeta^(a+1)zetabar^(b+1)/[4(a+1)(b+1)].    (S3)

Here a,b are nonnegative integer exponents and complex-conjugate
coefficients are paired for real polynomials. Define ray vectors
v_1=(1,0), v_2=(0,1), w_1=(0,1), w_2=(-1,0). Given lower sections,
the degree-l source, lower-wall shifts and provisional polynomial are

    F_l=-sum_(q=0)^(l-2) Q_q W_(l-2-q),
    S_(i,l)=[t^l]sum_(v<l) W_v(s,t v_i+f_i(s,t)w_i),
    W_l^0=I(F_l)+[-S_(1,l)-I(F_l)(v_1)]C_l.              (S4)

An empty source sum is zero. At odd l add the unique H_l coefficient
making the second ray value -S_(2,l). At even l define sigma_l=(-1)^(l/2)
and the raw compatibility

    R_l=integral_0^(pi/2)sin(l theta)F_l(s,cos theta,sin theta)dtheta
                      +l[S_(1,l)-sigma_l S_(2,l)].       (S5)

It is necessary and sufficient for the two prescribed ray values; the
additional H_l coefficient remains free. In (S4), v in the sum is a

exec
/bin/bash -lc "sed -n '1,90p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ca96da6a801f83a9
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [49bf9327e2f93d1d, edce6d1507222d53]
glossary_introduces: {}
external_refs: []
---

## statement
# Full second-period collapse and the remaining P-zero coefficient

Stage11 A05 corrected whole object. Execution backend: PHAROS.
Native status: AUTHOR_UNVERIFIED until an actual accepting fact_submit return.
This statement and WHOLE_PROOF.md are one proposed whole object. Its mathematical
inputs are accepted facts 49bf9327e2f93d1d and, for the separate source-current
test, edce6d1507222d53. The earlier B03 reflection draft is motivation only.

Fix k>0 and d in S^2 before choosing two original CB obstacles D_i: nonempty
bounded smooth one-sided embedded obstacles with path-connected material,
connected complete boundary Gamma_i and connected own exterior G_i.
Let p(x)=exp(ik d dot x) and U_i=p+s_i be their actual sound-soft
fields, locally H^1 up to their own walls, satisfying (Delta+k^2)U_i=0
throughout G_i and U_i=0 on the complete Gamma_i, with outgoing s_i.
Use the complete complex FF4 convention
s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)), omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains
a smooth embedded closed orthogonal intersection curve gamma(s), of length L>0,
oriented by T=nu_1 cross nu_2. The material-to-fluid normals determine
e1=nu_2,e2=nu_1 and

 T'=x e1+y e2, e1'=-x T+tau e2, e2'=-y T-tau e1.

All coefficients are real smooth and L-periodic; tau is nowhere zero.
In the original tube gamma(s)+X e1+Y e2 write the actual walls as

 (X,Y)=(t,f1(s,t)), (-f2(s,t),t),   f_i=O(t^2).

Write a=f1,2, b=f1,3, c=f1,4, d1=f1,5 and
e=f2,2, f=f2,3, g=f2,4, d2=f2,5, where f_i,r=[t^r]f_i.
Every higher original wall coefficient is retained.

Use the COMPLETE second-period prescription of fact 49bf9327e2f93d1d,
with exactly its real tube gauge, full finite operators, both full wall
substitutions, complete forced function Z_n, and constant-response law.
Its symbols are fixed here by that accepted definition, rather than by
a proposed new expression. In particular

 delta=b+f, u=delta/tau, v=(f-b)/2,
 psi(s)=integral_0^s u, w=exp(2psi),
 h_j=sqrt(|tau(0)|/|tau|)exp(-(j+1)psi) for every integer j,
 ell0=-tau'/(2tau), rho2=w^2/tau,
 F(n)=integral_0^L rho2 E_n(0)/n.

E_n is the COMPLETE raw residual divided by (n+6)h_n, after solving
every lower row through n+5, with the full degree n+2 forced state and
the zero representative at degree n+4. Its definition is not only a
top-wall or bulk term. F(n) denotes its accepted rational extension;
negative arguments are algebraic tests, never physical origins.

Assume the entire D0 layer of the cited fact:

 psi(L)=0, K_new=0, J5+Z=0.

Here and throughout, primes mean s derivatives. The following explicit
functions also fix the entire D0 hypothesis and the coefficient in (E):
 
 Kc=x^2+y^2, l=ell0, Vstar=k^2+Kc/4-tau^2+l'+l^2,
 xi1=x'-tau y, xi2=y'+tau x,
 eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
 Saux=x xi2+y xi1, Eaux=x xi1-y xi2, T2=x eta2+y eta1,
 Jcal z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
 Gminus=xy(l'+l^2-tau^2)+Saux l+tau Eaux+Kc xy/4
                                      +T2/4+5xi1xi2/12,
 R=(v/2-ae)Vstar+[-a Jcal x+e Jcal y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4,
 B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
    +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
    -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
    +u^2[-2ae-ax+ey+v+xy/2]
    +u[-2(ae)'-a'x+e'y+v']+v tau^2,
 Vaux=[(ae)'+(a'x-e'y)/2-v'/2
             +u(2ae+ax-ey-v-xy/2)]/tau
                      +3(ay+ex)/2+(x^2-y^2)/2,
 J5=integral_0^L(w/tau)(d1-d2), Z=integral_0^L(w/tau)B,
 K_new=4 integral_0^L(w/tau)R.

These agree with fact 49bf9327e2f93d1d. Define the periodic primitives


exec
/bin/bash -lc "rg -n 'r1|r2|t1|t2|K21|K11|d11|k2|jet notation|derivative suffix' runs/20261014T141341Z_88d853339ae1/log.md --max-columns 250" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
2:[Omitted long matching line]
6:workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
512:The new generator stage11r2a_a06_generate.py implements precisely
1109:[Omitted long matching line]
1111:[Omitted long matching line]
1113:[Omitted long matching line]
1126:[Omitted long matching line]
1128:[Omitted long matching line]
1130:[Omitted long matching line]
1147:[Omitted long matching line]
1160:[Omitted long matching line]
1162:[Omitted long matching line]
1164:[Omitted long matching line]
1177:[Omitted long matching line]
1179:[Omitted long matching line]
1181:[Omitted long matching line]
1196:[Omitted long matching line]
1198:[Omitted long matching line]
1212:[Omitted long matching line]
1298:Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json.
1302:/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
1369:/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
1371:/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
1374:/bin/bash -lc 'rg --files -g AGENTS.md -g SKILL.md .agents ../expert_guidance ../fact_graph/facts' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
1377:/bin/bash -lc 'cat ../fact_graph/facts/49bf9327e2f93d1d.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
1381:problem_id: cb-uniqueness-20261010t153933z
2388:/bin/bash -lc 'cat ../fact_graph/facts/ca96da6a801f83a9.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
2392:problem_id: cb-uniqueness-20261010t153933z
2861:k2=k^2, l=ell0, I=I0/w, V=Vaux. It is a finite algebraic certificate,
2878:expanded numerator; a prime notation replaces the derivative suffixes
3162:[Omitted long matching line]
3164:[Omitted long matching line]
3171:[Omitted long matching line]
3375:/bin/bash -lc 'cat ../fact_graph/facts/aa913544e84338bb.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
3379:problem_id: cb-uniqueness-20261010t153933z
3889:  G4=-Qhat0 V2-Qhat1 V1-Qhat2 V0,
3912:  G6=-Qhat0 V4-Qhat1 V3-Qhat2 V2-Qhat3 V1-Qhat4 V0,
3936:  G8=-Qhat0 V6-Qhat1 V5-Qhat2 V4-Qhat3 V3
4426:/bin/bash -lc 'cat ../fact_graph/facts/e134fee5ad2d6fa8.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
4428:/bin/bash -lc 'cat ../fact_graph/facts/2c98210dc59fde04.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
4432:problem_id: cb-uniqueness-20261010t153933z
5095:problem_id: cb-uniqueness-20261010t153933z
5973:/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
5975:/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
5979:[Omitted long matching line]
5995:[Omitted long matching line]
5997:[Omitted long matching line]
6005:At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
6039:Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.
6041:[Omitted long matching line]
6054:[Omitted long matching line]
6078:[Omitted long matching line]
6085:no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
6098:Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
6099:X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
6131:## Current19:18UTC control update (supersedes earlier live statuses above)
6134:[Omitted long matching line]
6136:[Omitted long matching line]
6145:[Omitted long matching line]
6162:[Omitted long matching line]
6181:[Omitted long matching line]
6183:[Omitted long matching line]
6190:[Omitted long matching line]
6192:[Omitted long matching line]
6195:[Omitted long matching line]
6200:[Omitted long matching line]
6202:[Omitted long matching line]
6477:/bin/bash -lc "rg -n '"'^## |''^# |''^'"\\*\\*|Green|reflection|H_c|H_0|P-zero|primitive|g_3|g3' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
6516:/bin/bash -lc "rg -n '"'^## |''^# |''^'"\\*\\*|constant response|Green|reflection' ../fact_graph/facts/aa913544e84338bb.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
6533:/bin/bash -lc "rg -n '"'^## |''^# |''^'"\\*\\*' ../fact_graph/facts/e134fee5ad2d6fa8.md ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
6571:/bin/bash -lc "rg -n -i -A 12 -B 2 'do not cite' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
6574:/bin/bash -lc "sed -n '1,201p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
6578:problem_id: cb-uniqueness-20261010t153933z
6779:/bin/bash -lc "sed -n '1,316p' ../fact_graph/facts/aa913544e84338bb.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
6783:problem_id: cb-uniqueness-20261010t153933z
7102:/bin/bash -lc "sed -n '1,110p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7106:problem_id: cb-uniqueness-20261010t153933z
7216:/bin/bash -lc "sed -n '1,220p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7220:problem_id: cb-uniqueness-20261010t153933z
7440:/bin/bash -lc "sed -n '317,425p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7553:/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7618:/bin/bash -lc "sed -n '423,535p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7669:k2=k^2, l=ell0, I=I0/w, V=Vaux. It is a finite algebraic certificate,
7686:expanded numerator; a prime notation replaces the derivative suffixes
7735:/bin/bash -lc "rg -n 'FI|FC|T0|H6|133|K0|n\\+8|third' ../fact_graph/facts/aa913544e84338bb.md ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7768:/bin/bash -lc 'rg --files runs/20261014T141341Z_88d853339ae1' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7775:/bin/bash -lc "sed -n '572,693p' ../fact_graph/facts/ca96da6a801f83a9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7901:/bin/bash -lc "sed -n '625,676p' ../fact_graph/facts/aa913544e84338bb.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7957:/bin/bash -lc "rg -n -i 'do not cite|prohibit|forbidden' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7959:/bin/bash -lc "rg -n 'truncated|## W3|## B3|W3\\[3\\]|R_genW3_3|## statement|## Statement|Run_id' runs/20261014T141341Z_88d853339ae1/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
7964:[Omitted long matching line]

exec
/bin/bash -lc "sed -n '1198p' runs/20261014T141341Z_88d853339ae1/log.md | rg -o '[+-] ["'^+-]*K[012][''^+-]*'"'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
- tau**3*u*K2 
- 1/4*tau**3*K21 
- tau**2*a*e*K2 
+ tau**2*v*K2 
- 1/2*tau**2*x*y*K2 
+ 5*tau*a**2*u*K1 
+ 95/2*tau*a**2*u*K2 
+ tau*a**2*K11 
+ 10*tau*a**2*K21 
+ tau*a*a1*K1 
+ 9*tau*a*a1*K2 
- 3*tau*a*u*y*K2 
- tau*a1*y*K2 
- 3*tau*e**2*u*K1 
- 55/2*tau*e**2*u*K2 
- 1/2*tau*e**2*K11 
- 5*tau*e**2*K21 
- tau*e*e1*K1 
- 9*tau*e*e1*K2 
- 3*tau*e*u*x*K2 
- tau*e1*x*K2 
+ tau*u**3*K2 
+ 1/4*tau*u**2*K21 
- tau*u*x**2*K2 
+ tau*u*y**2*K2 
- 2*a**3*e*K2 
+ 3*a**2*v*K2 
- 2*a*e**3*K2 
- 2*a*e*u**2*K2 
- 2*a*e1*u*K2 
+ 2*a*g*K2 
- a*u**2*x*K2 
- 2*a1*e*u*K2 
- a1*e1*K2 
- a1*u*x*K2 
+ 3*e**2*v*K2 
+ 2*e*c*K2 
+ e*u**2*y*K2 
+ e1*u*y*K2 
+ d1*K2 
- d2*K2 
+ u**2*v*K2 
+ 1/2*u**2*x*y*K2 
+ u*v1*K2

exec
/bin/bash -lc "sed -n '1100,1216p' runs/20261014T141341Z_88d853339ae1/log.md | rg -n -v '"'^.*'"\\[[0-9]+\\] =|"'^FI =|''^FC ='"'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
1:## W2
2:
3:```text
5:
7:
9:
11:
13:
15:
16:```
17:
18:## B2
19:
20:```text
22:
24:
26:
28:
30:
32:
33:```
34:
35:## E2
36:
37:```text
39:
41:
43:
45:
47:
49:
50:```
51:
52:## W3
53:
54:```text
56:
58:
60:
62:
64:
66:
67:```
68:
69:## B3
70:
71:```text
73:
75:
77:
79:
81:
83:
84:```
85:
86:## E3
87:
88:```text
90:
92:
94:
96:
98:
100:
101:```
102:
103:
104:# Appendix D. Full auxiliary-polynomial certificate
105:
106:# Complete auxiliary polynomials
107:
108:AUTHOR_UNVERIFIED. These complete candidate expressions were checked against the independently generated coefficients and the full geometric source substitutions. They are subtrahends in exact residual identities, not generation inputs.
109:
110:```text
112:
114:```
115:
116:
117:# Appendix E. Exact residual expressions

exec
/bin/bash -lc "rg -n '\"r1\"|\"r2\"|\"t1\"|\"t2\"|r_i|sixth.*seventh|derivative.*suffix|jet.*notation' ../fact_graph/glossary.json --max-columns 350" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

codex
The \(K_1,K_2\) terms match the stated transport grouping, and the weighted source formulas retain their integration-by-parts terms. The signed-pole calculations and the small-origin argument also fit the recurrence. I’m completing the final consistency check and report.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9f5b514582892a911ee0092c6d658276bfc6d1e0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and proof pass sequential verification, including Appendices A-E. The five cited fact statements support the recurrence, lower-period identities, propagated constant responses, and actual two-phase entrance; their hypotheses and frame conventions match the uses made here. The based primitives retain their endpoint terms, and D0 together with P=0 supplies the periodicity and constant independence required by the argument. The denominator audit, removal of the apparent pole at zero, and finite Green pairing establish the rational reflection and exhaust the possible poles. The coefficient cutoff preserves the required coefficients. The displayed polynomial reductions and source equations give e3=A3(Phi), with Phi periodic; the opposite K0 corrections cancel in the complete source. Consequently the polynomial remainder vanishes and Delta=0 holds for the full rational prescription, including the interpretation at origin n=2. The two actual origins then give both undivided coefficient equations, the exhaustive zero/nonzero alternatives, and the sharp discrete ratio bound 49/33. Appendix B correctly retains the weighted integration-by-parts terms and the complete R_nm remainder in the original-source equations. No additional sign, physical realizability, or general uniqueness conclusion is inferred. No directly invoked external-paper theorem requires retrieval, and no hard-prohibition violation was found. Verification used text-only reasoning without executing mathematical computations.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9f5b514582892a911ee0092c6d658276bfc6d1e0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and proof pass sequential verification, including Appendices A-E. The five cited fact statements support the recurrence, lower-period identities, propagated constant responses, and actual two-phase entrance; their hypotheses and frame conventions match the uses made here. The based primitives retain their endpoint terms, and D0 together with P=0 supplies the periodicity and constant independence required by the argument. The denominator audit, removal of the apparent pole at zero, and finite Green pairing establish the rational reflection and exhaust the possible poles. The coefficient cutoff preserves the required coefficients. The displayed polynomial reductions and source equations give e3=A3(Phi), with Phi periodic; the opposite K0 corrections cancel in the complete source. Consequently the polynomial remainder vanishes and Delta=0 holds for the full rational prescription, including the interpretation at origin n=2. The two actual origins then give both undivided coefficient equations, the exhaustive zero/nonzero alternatives, and the sharp discrete ratio bound 49/33. Appendix B correctly retains the weighted integration-by-parts terms and the complete R_nm remainder in the original-source equations. No additional sign, physical realizability, or general uniqueness conclusion is inferred. No directly invoked external-paper theorem requires retrieval, and no hard-prohibition violation was found. Verification used text-only reasoning without executing mathematical computations.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The statement and proof pass sequential verification, including Appendices A-E. The five cited fact statements support the recurrence, lower-period identities, propagated constant responses, and actual two-phase entrance; their hypotheses and frame conventions match the uses made here. The based primitives retain their endpoint terms, and D0 together with P=0 supplies the periodicity and constant independence required by the argument. The denominator audit, removal of the apparent pole at zero, and finite Green pairing establish the rational reflection and exhaust the possible poles. The coefficient cutoff preserves the required coefficients. The displayed polynomial reductions and source equations give e3=A3(Phi), with Phi periodic; the opposite K0 corrections cancel in the complete source. Consequently the polynomial remainder vanishes and Delta=0 holds for the full rational prescription, including the interpretation at origin n=2. The two actual origins then give both undivided coefficient equations, the exhaustive zero/nonzero alternatives, and the sharp discrete ratio bound 49/33. Appendix B correctly retains the weighted integration-by-parts terms and the complete R_nm remainder in the original-source equations. No additional sign, physical realizability, or general uniqueness conclusion is inferred. No directly invoked external-paper theorem requires retrieval, and no hard-prohibition violation was found. Verification used text-only reasoning without executing mathematical computations.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9f5b514582892a911ee0092c6d658276bfc6d1e0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and proof pass sequential verification, including Appendices A-E. The five cited fact statements support the recurrence, lower-period identities, propagated constant responses, and actual two-phase entrance; their hypotheses and frame conventions match the uses made here. The based primitives retain their endpoint terms, and D0 together with P=0 supplies the periodicity and constant independence required by the argument. The denominator audit, removal of the apparent pole at zero, and finite Green pairing establish the rational reflection and exhaust the possible poles. The coefficient cutoff preserves the required coefficients. The displayed polynomial reductions and source equations give e3=A3(Phi), with Phi periodic; the opposite K0 corrections cancel in the complete source. Consequently the polynomial remainder vanishes and Delta=0 holds for the full rational prescription, including the interpretation at origin n=2. The two actual origins then give both undivided coefficient equations, the exhaustive zero/nonzero alternatives, and the sharp discrete ratio bound 49/33. Appendix B correctly retains the weighted integration-by-parts terms and the complete R_nm remainder in the original-source equations. No additional sign, physical realizability, or general uniqueness conclusion is inferred. No directly invoked external-paper theorem requires retrieval, and no hard-prohibition violation was found. Verification used text-only reasoning without executing mathematical computations.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The statement and proof pass sequential verification, including Appendices A-E. The five cited fact statements support the recurrence, lower-period identities, propagated constant responses, and actual two-phase entrance; their hypotheses and frame conventions match the uses made here. The based primitives retain their endpoint terms, and D0 together with P=0 supplies the periodicity and constant independence required by the argument. The denominator audit, removal of the apparent pole at zero, and finite Green pairing establish the rational reflection and exhaust the possible poles. The coefficient cutoff preserves the required coefficients. The displayed polynomial reductions and source equations give e3=A3(Phi), with Phi periodic; the opposite K0 corrections cancel in the complete source. Consequently the polynomial remainder vanishes and Delta=0 holds for the full rational prescription, including the interpretation at origin n=2. The two actual origins then give both undivided coefficient equations, the exhaustive zero/nonzero alternatives, and the sharp discrete ratio bound 49/33. Appendix B correctly retains the weighted integration-by-parts terms and the complete R_nm remainder in the original-source equations. No additional sign, physical realizability, or general uniqueness conclusion is inferred. No directly invoked external-paper theorem requires retrieval, and no hard-prohibition violation was found. Verification used text-only reasoning without executing mathematical computations.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9f5b514582892a911ee0092c6d658276bfc6d1e0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T141341Z_88d853339ae1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and proof pass sequential verification, including Appendices A-E. The five cited fact statements support the recurrence, lower-period identities, propagated constant responses, and actual two-phase entrance; their hypotheses and frame conventions match the uses made here. The based primitives retain their endpoint terms, and D0 together with P=0 supplies the periodicity and constant independence required by the argument. The denominator audit, removal of the apparent pole at zero, and finite Green pairing establish the rational reflection and exhaust the possible poles. The coefficient cutoff preserves the required coefficients. The displayed polynomial reductions and source equations give e3=A3(Phi), with Phi periodic; the opposite K0 corrections cancel in the complete source. Consequently the polynomial remainder vanishes and Delta=0 holds for the full rational prescription, including the interpretation at origin n=2. The two actual origins then give both undivided coefficient equations, the exhaustive zero/nonzero alternatives, and the sharp discrete ratio bound 49/33. Appendix B correctly retains the weighted integration-by-parts terms and the complete R_nm remainder in the original-source equations. No additional sign, physical realizability, or general uniqueness conclusion is inferred. No directly invoked external-paper theorem requires retrieval, and no hard-prohibition violation was found. Verification used text-only reasoning without executing mathematical computations.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
466,331
{
  "verification_report": {
    "summary": "The statement and proof pass sequential verification, including Appendices A-E. The five cited fact statements support the recurrence, lower-period identities, propagated constant responses, and actual two-phase entrance; their hypotheses and frame conventions match the uses made here. The based primitives retain their endpoint terms, and D0 together with P=0 supplies the periodicity and constant independence required by the argument. The denominator audit, removal of the apparent pole at zero, and finite Green pairing establish the rational reflection and exhaust the possible poles. The coefficient cutoff preserves the required coefficients. The displayed polynomial reductions and source equations give e3=A3(Phi), with Phi periodic; the opposite K0 corrections cancel in the complete source. Consequently the polynomial remainder vanishes and Delta=0 holds for the full rational prescription, including the interpretation at origin n=2. The two actual origins then give both undivided coefficient equations, the exhaustive zero/nonzero alternatives, and the sharp discrete ratio bound 49/33. Appendix B correctly retains the weighted integration-by-parts terms and the complete R_nm remainder in the original-source equations. No additional sign, physical realizability, or general uniqueness conclusion is inferred. No directly invoked external-paper theorem requires retrieval, and no hard-prohibition violation was found. Verification used text-only reasoning without executing mathematical computations.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
