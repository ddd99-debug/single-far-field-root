started_at_utc: 2026-10-14T03:17:25.301487+00:00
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
session id: 01a1386a-338e-7f40-a8c8-82603ab899fc
--------
user
Run_id: 20261014T031725Z_9f069a44654c. Statement: # Full second-period collapse and the remaining P-zero coefficient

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

. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json.
codex
I’ll use the required verification skills to check the proof in order, read the two cited facts, and write the verdict to the specified JSON file. All mathematical checks will use text-only reasoning.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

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
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "sed -n '1,240p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc "sed -n '1,240p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put

exec
/bin/bash -lc "rg -n '\"CB\"|\"SC\"|\"D0\"|\"P\"|\"FF4\"' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc "sed -n '140,400p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc "rg -n -C 3 'Do not cite|[Ww]ithdraw|\"CB\"|\"SC\"' ../expert_guidance/GUIDANCE.md ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: No such file or directory (os error 2)
../expert_guidance/GUIDANCE.md-161-
../expert_guidance/GUIDANCE.md-162-Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.
../expert_guidance/GUIDANCE.md-163-
../expert_guidance/GUIDANCE.md:164:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
../expert_guidance/GUIDANCE.md-165-
../expert_guidance/GUIDANCE.md-166-Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.
../expert_guidance/GUIDANCE.md-167-

exec
/bin/bash -lc "sed -n '1,220p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;

exec
/bin/bash -lc "sed -n '400,680p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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


exec
/bin/bash -lc "sed -n '220,560p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "rg --files ../fact_graph -g '*glossary*'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
 succeeded in 0ms:
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

The placement of the off-diagonal entry is a convention; its determinant
and the quadratic minimum used below are unaffected. All sphere norms and
integrals use ordinary area. We derive its original-wall expression,
including the $K^2p$ source term, its strict comparison with the forward
loss, and the precise physical equality case. The latter is stronger than
an arbitrary-data Cauchy–Schwarz estimate: except for axial incidence on an
obstacle invariant under this exact rotation, the matrix is positive
definite. At the exact cosine collar of fact 8648267cb5989c98 we also obtain
a quantified local ORIGINAL WALL source mismatch for these two derivatives.

These controls do not by themselves give the signed lower estimate for

\[
L_j(s)\quad\hbox{or}\quad R_K(s)=-I_K-W_{K,\mathrm{rest}}.
\]

Section 9 records the exact conditional consumer and its retained joint kernel.

## 2. Complete own-exterior Green pairing and original source representation

Let $v$ be any smooth outgoing Helmholtz solution in this one original
exterior, with complete wall data $f=v|_\Gamma$, $g=\partial_\nu v$, and
centered far field $F_{v,o}$. Direct Green identities give

\[
\int_\Gamma f\overline q
=\overline c\,F_{v,o}(d)
-i\beta\int_{S^2}F_{v,o}\overline {F_o}.
\tag{2.1}
\]

Here is the single-exterior reconstruction rather than an enlargement of
the nested statement of fact ccec61f8b1a236b2. On the region between the
complete wall and a large sphere, integrate

\[
\overline U(\Delta+k^2)v-v(\Delta+k^2)\overline U=0.
\]

The fluid inner normal is $-\nu$, so its wall contribution is

\[
\int_\Gamma f\overline q.
\]

The part of the outer Green flux containing $\overline p$ equals

\[
-\overline c\,F_{v,o}(d).

codex
The two cited facts provide the stated D0 construction and the one-obstacle current identity. I’m checking the new reflection argument and coefficient formulas, especially whether every term at the claimed orders is retained.

exec
/bin/bash -lc "sed -n '680,940p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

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

exec
/bin/bash -lc "sed -n '560,900p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
-\overline c\,F_{v,o}(d).
\]

To verify the sign, the outgoing exterior representation is

\[
v(x)=\int_\Gamma
\{f(y)\partial_{\nu_y}\Phi_k(x-y)-\Phi_k(x-y)g(y)\}\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{2.2}
\]

Its original-origin far field is

\[
F_v(\omega)=\int_\Gamma
[-ik(\omega\cdot\nu)f-g]e^{-ik\omega\cdot y}\,dS_y.
\]

Applying Green with the entire plane produces precisely the negative of
this expression in the outer flux. The outgoing/incoming part involving

\[
\overline s\,\partial_Rv-v\partial_R\overline s
\]

has limit

\[
\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
=i\beta\int F_{v,o}\overline {F_o}.
\]

This proves (2.1), with no shell, crossing continuation, or hidden-fluid
identification. Fixed-order differentiated far-field expansions follow
by differentiating (2.2) on a fixed enclosing surface; all its densities
are smooth and fixed.

The actual density $q$, not a free layer density, obeys

\[
s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
\qquad
F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
\tag{2.3}
\]

For example, insert $s|_\Gamma=-p$ and

\[
\partial_\nu s=q-\partial_\nu p
\]

in (2.2). The remaining plane representation is zero for $x\in G$,
giving (2.3). For x in the material, the exterior Green representation of s is zero.
Its densities are f=-p and g=q-partial_nu p. Hence
0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
The interior representation of the entire plane is
p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
\[
\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
\tag{2.4}
\]
Both formulas hold on every material component. This proves the interior
source identity without an assertion of analyticity through the wall.
If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
makes the extension locally H^1. For a compactly supported smooth test
function \(\psi\), integration by parts twice on G with inner normal
\(-\nu\) gives
\[
\langle(\Delta+k^2)\widetilde U,\psi\rangle
=\int_G U(\Delta+k^2)\psi
=\int_\Gamma q\psi.
\]
The term involving U times a normal derivative vanishes on the wall.
This is exactly the stated distributional equation.

No invertibility of the real-frequency single-layer trace has been used.
Any resonant nullspace of that trace remains; the physical $q$ is fixed
by the original solution and its normal derivative.

For the two original obstacles, (2.3)–(2.4) are two separate equations with
their own $q_j$. Equality of $F$ identifies their outgoing layer fields
in $E$; differentiation there is legitimate. A compact relative field

\[
\widetilde U_1-\widetilde U_2
\]

retains the difference on bounded common-fluid components and the actual
single field on each symmetric-difference component. Applying $K$ or

\[
\mathcal D
\]

to that distribution differentiates its two original surface sources; it
does not erase either source or any internal fluid component.

## 3. Nonaxial torque, its forward term, and center correction

Define the complete torque and the original wall source pairing

\[
W_K=\int_\Gamma\kappa|q|^2,
\qquad B_K=\int_\Gamma(Kp)\overline q,
\qquad z_K=\overline c\,(K_SF_o)(d).
\]

Equation (2.1) applied to $v_K$ gives

\[
W_K-B_K=z_K-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.
\tag{3.1}
\]

The complete nonaxial source can be evaluated from (2.3). Put

\[
b=a\times d,\qquad z=y-o.
\]

Then

\[
Kp(y)=-ik(b\cdot z)c e^{ikd\cdot z},
\]

whereas

\[
(K_SF_o)(d)=ik\int_\Gamma (b\cdot z)e^{-ikd\cdot z}q(y)dS_y.
\]

Consequently

\[
B_K=c\,\overline{(K_SF_o)(d)}=\overline {z_K}.
\tag{3.2}
\]

Combining (3.1) and (3.2), rather than deleting $Kp$, gives

\[
\boxed{
W_K=2\operatorname{Re}z_K
-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.}
\tag{3.3}
\]

The integral is purely imaginary by integration by parts on the complete
sphere. This formula retains both signs of the angular spectrum and its
zero channel. With $K_SF_{o,m}=imF_{o,m}$, it reads

\[
W_K=2\operatorname{Re}z_K+\beta\sum_{m\in\mathbb Z}m\|F_{o,m}\|_2^2.
\tag{3.4}
\]

Smoothness of the actual far field justifies the weighted sum; no angular
mode is projected away. If $d\parallel a$, $Kp=0$, and $K_S$ has zero
tangent vector at $d$; hence $z_K=0$, while the scattered signed sum
in (3.4) remains.

The center correction in original-origin variables is

\[
e^{-ik\omega\cdot o}K_SF_o
=K_SF-ik(a\times o)\cdot\omega\,F.
\tag{3.5}
\]

In particular, the forward term is

\[
z_K=(K_SF)(d)-ik(a\times o)\cdot d\,F(d).
\tag{3.6}
\]

As a calibration, the complete force vector is

\[
\mathbf Q=\int_\Gamma\nu|q|^2
=-\beta k\int_{S^2}(d-\omega)|F(\omega)|^2d\omega.
\tag{3.7}
\]

It follows from (2.1) applied to

\[
ik(d\cdot e)U-e\cdot\nabla U
\]

for every real constant vector $e$. Formula (2.1) with $v=s$ and (2.3)
also gives the optical identity

\[
\operatorname{Im}F(d)=\gamma\|F\|_2^2.
\tag{3.8}
\]

Using (3.8) in (3.3)–(3.6) verifies

\[
W_{K,o}-W_{K,0}=-(a\times o)\cdot\mathbf Q,
\tag{3.9}
\]

as required directly by $a\times(x-o)=a\times x-a\times o$.
This sign check uses the full incident-response term, not only radiation.

For equal data, (3.2) makes the source pairings on the two walls the SAME
number, and (3.3) makes their complete torques the SAME number. Thus this
scalar source elimination reconstructs the accepted common torque balance;
it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.

## 4. The complete mixed boundary form, including its source terms

Write the tangential parts as

\[
d_T=d-\delta\nu,\qquad X_T=X-\kappa\nu.
\]

There is no division by $q$. Define the two real phase-current densities

\[
j_d=\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q),
\qquad j_K=\operatorname{Im}(\overline q\,X_T\cdot\nabla_\Gamma q).
\tag{4.1}
\]

They are smooth across every critical zero of $q$.

For a real Killing field $Y$, differentiating the Dirichlet condition
and the Helmholtz equation at the original wall gives

\[
\partial_\nu(Y\cdot\nabla U)
=Y_T\cdot\nabla_\Gamma q-h_\Gamma(Y\cdot\nu)q.
\tag{4.2}
\]

Indeed the tangential Hessian trace is $h_\Gamma q$, the normal second
derivative is $-h_\Gamma q$, the mixed Hessian with a tangent vector $T$
is $Tq$, and $(\partial_\nu Y)\cdot\nu=0$ for a Killing field. These
identities follow by twice differentiating $U|_\Gamma=0$, with the
second fundamental form convention

\[
\mathrm{II}(T_1,T_2)=(\partial_{T_1}\nu)\cdot T_2.
\]

Thus the actual derivative Cauchy data are

\[
\begin{aligned}
g_D:=\partial_\nu v_D
 &=ikq-d_Tq+h_\Gamma\delta q,\\
g_K:=\partial_\nu v_K
 &=X_Tq-h_\Gamma\kappa q-\partial_\nu P.
\end{aligned}
\tag{4.3}
\]

Here $d_Tq$ and $X_Tq$ abbreviate the respective tangential derivatives.

For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives

\[
\int_\Gamma(\overline f_\ell g_m-f_m\overline g_\ell)
=i\beta\int_{S^2}F_m\overline {F_\ell}.
\tag{4.4}
\]

Its diagonal is

\[
\operatorname{Im}\int_\Gamma\overline f_\ell g_\ell
=\gamma\|F_\ell\|_2^2.
\tag{4.5}
\]

Inserting the FULL $f_K=\kappa q-P$ and (4.3), the mixed left side is

\[
\begin{split}
\int_\Gamma(\overline f_D g_K-f_K\overline g_D)
={}&\int_\Gamma[-\delta\overline q X_Tq
                  +\kappa q\,d_T\overline q+ik\kappa|q|^2]\\
&+\int_\Gamma\overline q\,[(d\cdot\nabla-ik)P].
\end{split}
\tag{4.6}
\]

To check the second line, before integration by parts it is

\[
\int_\Gamma[\delta\overline q\,\partial_\nu P
-ikP\overline q-Pd_T\overline q+h_\Gamma\delta P\overline q].
\]

Using

\[
\operatorname{div}_\Gamma d_T=-h_\Gamma\delta
\]

on the COMPLETE closed wall gives exactly the second line in (4.6).
For the actual coefficient-one plane,

\[
(d\cdot\nabla-ik)Kp=0,
\tag{4.7}
\]

because $Kp=-ik[b\cdot(x-o)]p$ and $b\cdot d=0$. The source therefore
cancels in this particular mixed form for a derived reason. It has not been
set to zero before the own-exterior calculation. In particular (4.7) does
not assert $Kp=0$.

Let

\[
Q_b=\int_\Gamma(b\cdot\nu)|q|^2,
\quad J=\int_\Gamma(\delta j_K+\kappa j_d),
\quad M_{DK}=kW_K-J.
\tag{4.8}
\]

The real part of (4.6) is

\[
\frac12\int_\Gamma(X_T\delta-d_T\kappa)|q|^2
=-\frac12Q_b.
\]

Here the symmetric second fundamental form cancels and

\[
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.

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
/bin/bash -lc "sed -n '940,1020p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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
/bin/bash -lc "sed -n '900,1080p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.
\tag{4.9}
\]

The imaginary part of (4.6) is $M_{DK}$. Consequently

\[
\boxed{Z=\frac{M_{DK}}2+\frac{iQ_b}{4}.}
\tag{4.10}
\]

On the sphere, this is also checked directly from

\[
K_Sw=b\cdot\omega,
\quad \operatorname{Re}\int w(K_SF_o)\overline {F_o}
=-\frac12\int(b\cdot\omega)|F_o|^2,
\]

and

\[
\int H\overline A=-ik\int w(K_SF_o)\overline {F_o}.
\]

In particular

\[
M_{DK}=\beta k\operatorname{Im}\int w(K_SF_o)\overline {F_o},
\quad Q_b=\beta k\int(b\cdot\omega)|F_o|^2.
\tag{4.11}
\]

There is a second direct source check of the entire complex mixed identity.
The field \(v_{DK}=\mathcal D KU\) is outgoing because
\(\mathcal D Kp=0\). Its far field is \(ik wH\), whose forward value is zero.
The actual complete wall trace is

\[
f_{DK}=ik\kappa q-\delta X_Tq-\kappa d_Tq
 +[h_\Gamma\delta\kappa-b\cdot\nu-\mathrm{II}(d_T,X_T)]q.
\tag{4.11a}
\]

Indeed \(d\cdot\nabla(KU)=(a\times d)\cdot\nabla U+
\nabla^2U(d,X)\), and the full normal/tangential Hessian decomposition
gives (4.11a). Since
\(d_T\kappa=b\cdot\nu+\mathrm{II}(d_T,X_T)\), integrating
\(\int f_{DK}\bar q\) once on the COMPLETE wall gives exactly the right
side of (4.6). Equation (2.1) for \(v_{DK}\) gives
\(\beta k\int wH\overline{F_o}\), the same complex right side as (4.4).
Thus both the transverse-force real part and the phase-current imaginary
part have been checked by a source-matched second-order derivative of the
same original field.

For the diagonal translation entry, (4.3)–(4.5) give

\[
\boxed{E_D=\int_\Gamma\delta(j_d-k|q|^2).}
\tag{4.12}
\]

For the diagonal rotation entry, expanding (4.5), using

\[
\operatorname{div}_\Gamma X_T=-h_\Gamma\kappa,
\]

and integrating once gives

\[
\boxed{E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}\int_\Gamma(K^2p)\overline q.}
\tag{4.13}
\]

The other source term is

\[
\operatorname{Im}\int_\Gamma\overline P\,\partial_\nu P=0,
\]

by Green inside the original material, since the entire field $P=Kp$
satisfies Helmholtz. Every component of the material is included. Explicitly,
with $z=x-o$,

\[
K^2p=[ik\{a(a\cdot d)-d\}\cdot z-k^2(b\cdot z)^2]p.
\tag{4.14}
\]

This source must also be kept under further differentiation: although
\(\mathcal D Kp=0\), the exact next commutator is
\[
\mathcal D K^2p=ik|a\times d|^2p.
\tag{4.14a}
\]
It follows by differentiating the polynomial in (4.14) along \(d\).
In particular the nonaxial calculation does not license a closure claim
that every iterated rotational derivative is annihilated by \(\mathcal D\).

Thus (4.13) uses only the original plane, its spatial derivatives, and the
actual original $q$. It requires no second incident direction. From (2.3),

\[
\int_\Gamma(K^2p)\overline q
=-c\,\overline{(K_S^2F_o)(d)},
\]

so the equivalent forward-source expression is

\[
E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}[\overline c(K_S^2F_o)(d)].
\tag{4.15}
\]

Both (4.13) and (4.15) retain the complete source contribution.

## 5. A strict comparison with the original forward loss

The full forward loss is

\[
\mathrm{Fwd}=\beta k\int_{S^2}w|F_o|^2
=\frac{k^2}{8\pi^2}\int(1-d\cdot\omega)|F|^2>0.
\tag{5.1}
\]

The strict inequality holds for every nonempty original obstacle. If $F=0$,
outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
the wall. A nonzero continuous far field cannot be supported at one point.

The original $d$-force is

\[
Q_d:=\int_\Gamma\delta|q|^2=-\mathrm{Fwd}.
\tag{5.2}
\]

Moreover,

\[
E_D=\gamma k^2\int w^2|F_o|^2
=k\vartheta_D\mathrm{Fwd},
\qquad
\vartheta_D=\frac{\int w^2|F_o|^2}{2\int w|F_o|^2}.
\tag{5.3}
\]

Since $0\le w\le2$ and $w(2-w)>0$ away from $\{d,-d\}$,

\[
0<\vartheta_D<1.
\tag{5.4}
\]

This factor is proved for the unchanged full source and all its angular
channels; it is not a parameter containing an unbounded error. The exact
strict gap is

\[
\boxed{
\mathrm{Fwd}-\frac{E_D}{k}
=\gamma k\int[1-(d\cdot\omega)^2]|F_o|^2
=-\frac1k\int_\Gamma\delta j_d>0.}
\tag{5.5}
\]

Thus the complete wall transport moment satisfies

\[
\int_\Gamma(d\cdot\nu)
\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q)<0.
\tag{5.6}
\]

It is a phase-sensitive source constraint, separate from the pressure
moment (5.2). No sign for its contribution on a small wall portion follows.

The full Gram bound, now with its precise physical wall terms, is

exec
/bin/bash -lc 'rg --files runs/20261014T031725Z_9f069a44654c' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
runs/20261014T031725Z_9f069a44654c/log.md

codex
The Green-pairing reflection argument and the deduction of the two-constant form pass so far. I’ve also confirmed the corrected whole-wall factor is \(-k^2F_{\mathrm{gap}}\). I’m continuing through the residue formula, coefficient appendices, and collar expansion.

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

exec
/bin/bash -lc "rg -n -A 110 'Hard Prohibitions to enforce' /home/ddd/src/Pharos/agents/contracts/verifier.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
198:## Hard Prohibitions to enforce
199-
200-Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.
201-
202-> The example phrasings below (e.g. "master reduction package", "post-W_q") are
203-> instances, not an exhaustive list. Enforce the *category* each prohibition
204-> names — citing the problem statement as a source, unproven conditional
205-> premises, vague appeals to well-known results — not only the exact wording.
206-
207-### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source
208-
209-If any proof step's justification is one of:
210-
211-- "as declared in problem.md" / "as declared in data/<NAME>.md"
212-- "from problem.md item N" / "from data/<NAME>.md item N"
213-- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
214-- "as known from the problem prompt"
215-- "by the verified reductions / building blocks listed in problem.md"
216-- "as stated in problem.md"
217-- "the master reduction package declared in problem.md"
218-
219-then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."
220-
221-`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.
222-
223-The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.
224-
225-### P3. Unproven conditional premises
226-
227-If a step has the form
228-
229-- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
230-- "Assume the verified post-W_q ... reductions have ..."
231-- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."
232-
233-then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."
234-
235-Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.
236-
237-### P5. Vague gestures at "well-known" results
238-
239-If any step's justification is
240-
241-- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
242-- "as is well known [that | in the literature]"
243-- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"
244-
245-then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."
246-
247-The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).
248-
249-### P6. Self-contained statement check
250-
251-Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."
252-
253-A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.
254-
255-### P3-supplement (chain check)
256-
257-When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."
258-
259-Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.
260-
261-### Notes on these prohibitions
262-
263-- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
264-- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

codex
The residue identities and signed-collar expansion also check out. The proof excludes the nonzero-\(P\) branch and leaves \(P\equiv0\) unresolved, as stated. I found no critical errors or gaps and am writing the verification report.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..022d6a0393e4932dfb24f58fcdead27a608d8fa1
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially, including the coefficient certificate, pole expansion, source-current companion, and hypothesis accounting, using text-only reasoning. Fact 49bf9327e2f93d1d supplies the complete finite prescription, D0 periodicity, constant-response law, rational degree bound, and two-origin entrance. Fact edce6d1507222d53 supplies the source identity at its applicable one-obstacle scope; its special two-wall geometry is not imported. The signed Green pairing establishes the reflection, and the Laurent-at-infinity cancellations give the claimed two-constant rational form. The residue recursion retains the forced state and yields the fifth-wall contribution; the weighted adjoint identity and periodic integration by parts give formula (E). Two distinct positive even zeros force both constants to vanish, proving the stated nonzero-P exclusion. The source normalization is correctly -k^2 Fgap, and the signed-collar expansions retain the entire complementary-wall currents. The P-identically-zero branch remains unresolved, exactly as stated. No prohibited premise, inherited conditional-premise defect, unsupported external citation, critical error, or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the proof sequentially, including the coefficient certificate, pole expansion, source-current companion, and hypothesis accounting, using text-only reasoning. Fact 49bf9327e2f93d1d supplies the complete finite prescription, D0 periodicity, constant-response law, rational degree bound, and two-origin entrance. Fact edce6d1507222d53 supplies the source identity at its applicable one-obstacle scope; its special two-wall geometry is not imported. The signed Green pairing establishes the reflection, and the Laurent-at-infinity cancellations give the claimed two-constant rational form. The residue recursion retains the forced state and yields the fifth-wall contribution; the weighted adjoint identity and periodic integration by parts give formula (E). Two distinct positive even zeros force both constants to vanish, proving the stated nonzero-P exclusion. The source normalization is correctly -k^2 Fgap, and the signed-collar expansions retain the entire complementary-wall currents. The P-identically-zero branch remains unresolved, exactly as stated. No prohibited premise, inherited conditional-premise defect, unsupported external citation, critical error, or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..022d6a0393e4932dfb24f58fcdead27a608d8fa1
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially, including the coefficient certificate, pole expansion, source-current companion, and hypothesis accounting, using text-only reasoning. Fact 49bf9327e2f93d1d supplies the complete finite prescription, D0 periodicity, constant-response law, rational degree bound, and two-origin entrance. Fact edce6d1507222d53 supplies the source identity at its applicable one-obstacle scope; its special two-wall geometry is not imported. The signed Green pairing establishes the reflection, and the Laurent-at-infinity cancellations give the claimed two-constant rational form. The residue recursion retains the forced state and yields the fifth-wall contribution; the weighted adjoint identity and periodic integration by parts give formula (E). Two distinct positive even zeros force both constants to vanish, proving the stated nonzero-P exclusion. The source normalization is correctly -k^2 Fgap, and the signed-collar expansions retain the entire complementary-wall currents. The P-identically-zero branch remains unresolved, exactly as stated. No prohibited premise, inherited conditional-premise defect, unsupported external citation, critical error, or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the proof sequentially, including the coefficient certificate, pole expansion, source-current companion, and hypothesis accounting, using text-only reasoning. Fact 49bf9327e2f93d1d supplies the complete finite prescription, D0 periodicity, constant-response law, rational degree bound, and two-origin entrance. Fact edce6d1507222d53 supplies the source identity at its applicable one-obstacle scope; its special two-wall geometry is not imported. The signed Green pairing establishes the reflection, and the Laurent-at-infinity cancellations give the claimed two-constant rational form. The residue recursion retains the forced state and yields the fifth-wall contribution; the weighted adjoint identity and periodic integration by parts give formula (E). Two distinct positive even zeros force both constants to vanish, proving the stated nonzero-P exclusion. The source normalization is correctly -k^2 Fgap, and the signed-collar expansions retain the entire complementary-wall currents. The P-identically-zero branch remains unresolved, exactly as stated. No prohibited premise, inherited conditional-premise defect, unsupported external citation, critical error, or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..022d6a0393e4932dfb24f58fcdead27a608d8fa1
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T031725Z_9f069a44654c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially, including the coefficient certificate, pole expansion, source-current companion, and hypothesis accounting, using text-only reasoning. Fact 49bf9327e2f93d1d supplies the complete finite prescription, D0 periodicity, constant-response law, rational degree bound, and two-origin entrance. Fact edce6d1507222d53 supplies the source identity at its applicable one-obstacle scope; its special two-wall geometry is not imported. The signed Green pairing establishes the reflection, and the Laurent-at-infinity cancellations give the claimed two-constant rational form. The residue recursion retains the forced state and yields the fifth-wall contribution; the weighted adjoint identity and periodic integration by parts give formula (E). Two distinct positive even zeros force both constants to vanish, proving the stated nonzero-P exclusion. The source normalization is correctly -k^2 Fgap, and the signed-collar expansions retain the entire complementary-wall currents. The P-identically-zero branch remains unresolved, exactly as stated. No prohibited premise, inherited conditional-premise defect, unsupported external citation, critical error, or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
113,519
{
  "verification_report": {
    "summary": "Verified the proof sequentially, including the coefficient certificate, pole expansion, source-current companion, and hypothesis accounting, using text-only reasoning. Fact 49bf9327e2f93d1d supplies the complete finite prescription, D0 periodicity, constant-response law, rational degree bound, and two-origin entrance. Fact edce6d1507222d53 supplies the source identity at its applicable one-obstacle scope; its special two-wall geometry is not imported. The signed Green pairing establishes the reflection, and the Laurent-at-infinity cancellations give the claimed two-constant rational form. The residue recursion retains the forced state and yields the fifth-wall contribution; the weighted adjoint identity and periodic integration by parts give formula (E). Two distinct positive even zeros force both constants to vanish, proving the stated nonzero-P exclusion. The source normalization is correctly -k^2 Fgap, and the signed-collar expansions retain the entire complementary-wall currents. The P-identically-zero branch remains unresolved, exactly as stated. No prohibited premise, inherited conditional-premise defect, unsupported external citation, critical error, or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
