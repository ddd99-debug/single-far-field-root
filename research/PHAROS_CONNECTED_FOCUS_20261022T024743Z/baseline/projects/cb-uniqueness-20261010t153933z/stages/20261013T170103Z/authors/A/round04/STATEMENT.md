# Full second-period collapse and the remaining P-zero coefficient

Stage11 A04. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No native submission is authorized or made.**
This statement and PROOF.md are one proposed whole object. Its mathematical
inputs are accepted facts 49bf9327e2f93d1d and, for the separate source-current
test, edce6d1507222d53. The earlier B03 reflection draft is motivation only.

Fix k>0 and d in S^2 before choosing two original CB obstacles D_i: nonempty
bounded smooth one-sided embedded obstacles with path-connected material,
connected complete boundary Gamma_i and connected own exterior G_i.
Let U_i=exp(ik d dot x)+s_i be their actual sound-soft fields, with outgoing
s_i and FF4 far fields F_i. Suppose their exposed common boundary contains
a smooth closed orthogonal intersection curve gamma(s), of length L,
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
 h_j=sqrt(|tau(0)|/|tau|)exp(-(j+1)psi),
 ell0=-tau'/(2tau), rho2=w^2/tau,
 F(n)=integral_0^L rho2 E_n(0)/n=J7+B_n^(2).

E_n is the COMPLETE raw residual divided by (n+6)h_n, after solving
every lower row through n+5, with the full degree n+2 forced state and
the zero representative at degree n+4. Its definition is not only a
top-wall or bulk term. F(n) denotes its accepted rational extension;
negative arguments are algebraic tests, never physical origins.

Assume the entire D0 layer of the cited fact:

 psi(L)=0, K_new=0, J5+Z=0.

The first-forcing geometric functions B,R,Vaux and Vstar below are
precisely those of 49bf; their definitions are reproduced in PROOF.md.
Define the periodic primitives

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

2. If e_j=[n^j]E_n in the constant gauge specified in the proof, the full
   high coefficients, before integration, are

       e6=e5=0,
       rho2 e4=-(w^2 H)'/24,
       rho2 e3=[-w^2 I(a^2-e^2/2)+I0 w a^2/2
                       -5w^2 H/24+w^2 a e v]'.          (B)

   The proof includes a finite coefficient certificate. These are
   periodic derivatives under D0, not nonnegative densities inferred
   from vanishing unsigned integrals.

3. PROOF.md gives a four-row finite residue prescription, using the full
   operators and all original coefficients through order five, for a
   function Rminus(s)=Res_(n=-1) E_n(s). Its complete scalar is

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

The further actual-source test is recorded in SOURCE_CURRENT_TEST.md:
it computes the complete leading two-phase normal-source current on BOTH
original collars and retains the entire remaining-wall current. Its
exact remainder tends to the accepted strictly negative source value;
it supplies no contradiction on P identically zero.

No claim is made that the signed terms in (D)--(E) can be independently
assigned in an actual pair. No wall is modified, no physical counterpair
is constructed, no hidden-fluid field is identified across obstacles,
and no resonant component or source term is removed. All other X
geometries, general N, and general CB/SC remain OPEN.

