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

