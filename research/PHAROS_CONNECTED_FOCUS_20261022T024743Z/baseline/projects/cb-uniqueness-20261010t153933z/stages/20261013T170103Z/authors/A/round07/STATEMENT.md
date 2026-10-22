# A07 whole partial result for review

Execution backend: PHAROS. AUTHOR_UNVERIFIED. No new fact_id.
Accepted inputs: aa913544e84338bb and ca96da6a801f83a9 only.

Use the original fixed unit plane, complete CB obstacles and own-exterior
fields of those facts. Restrict to the exposed closed orthogonal curve
with nowhere-zero twist tau, psi(L)=0, D0 and identically-zero accepted
second polynomial P. All original wall coefficients and full sources
are retained. The whole body defines every geometric coefficient,
operator, state, integration constant, and source used here.

Let E3(n) be the full third raw residual divided by (n+8)h_n, let
rho3=w^3/tau, and let G(n)=integral_0^L rho3 E3(n)/n. Then the proposed
whole periodic calculation gives

    G(n)=C0+C9/((n+1)(n+7))+C1/((n+3)(n+5)).

Its missing last step has now been reconstructed: with the full periodic
coefficients K1,K2 of the second forced state retained, e3=[n^3]E3 is
A3 Phi for the complete explicitly printed Phi. Consequently
integral rho3 e3=[w^3 Phi]_0^L=0. The finite identity has the same bulk
and wall generators in the local and periodic notations. The periodic
basepoint corrections are explicitly restored; no local inverse
uniqueness is imported. The proof contains the full coefficient
certificate and all of the local T0.

If the original equal-data pair exists, its two actual positive even
origins n<m satisfy G(n)=G(m)=0 with their actual constants retained.
Writing lambda_j=(j+4)^2, D9=(lambda_n-9)(lambda_m-9), and
D1=(lambda_n-1)(lambda_m-1), either C0=C9=C1=0 or

    C1=-(D1/D9)C9, C0=8C9/D9,
    C9*C1<0, 1<-C1/C9<=49/33.

Equality in the last bound occurs exactly for n=2,m=4. The ratio is
in the corresponding discrete two-origin set. The all-zero branch
is explicitly retained and remains open.

The concrete source consumer extracts the ENTIRE fifth-wall part of
C1. Put S5=f_(1,5)+f_(2,5), D5=f_(1,5)-f_(2,5). Let (Pc,Ps) be the
residue of the relative-degree-four tag2 particular at parameter -3,
specified by the three-operator formula (9.1) with inputs (9.2).
Let R2=Res_(n=-3)E2 and K=-2T2 R2 be the complete second-inverse residue.
Let H3 be the full remaining third-pole coefficient in (9.4).
The proof gives

    C1=-(2/3)integral rho3[H3-Ps S5+K D5]
      =(2/3)integral rho3[Ps S5+K B-H3-2I R2].

Using the accepted P=0 fifth-wall equation produces the exact comparison

    (3/2)C1=integral rho2[(w Ps-c Vstar)S5
                          +w K B-w H3-2w I R2-4c L5]

for every real constant c, with all terms fully defined in the body.
In particular Ps=Ps0-(3/4)Vstar J, so the old scalar period does not
annihilate the new nonconstant weight. This is the specific unpaid
comparison, not an assertion that these source coordinates are free.

The second P=0 constant condition also gives an actual periodic
primitive T7 of its full seventh-wall load. The complete C9 formula
then retains both the signed seventh-wall difference and the primitive
pairing 12 integral rho1 R T7. The entire eighth/ninth contribution to
C0 is 6 integral rho3(e f_(1,8)+a f_(2,8)) plus
integral rho3(f_(1,9)-f_(2,9)). The signed complete own-wall current from
ca96 remains -k^2 Fgap, including both entire complementary wall terms.

The attempted source reduction does not contradict the two-origin
equations and does not eliminate the simultaneous all-zero case.
The precise next debt is an additional ACTUAL relation incompatible
with D9 C1+D1 C9=0 and C0 D9-8C9=0 for these full source formulas.
The previously completed off-diagonal test is not new input.
General N/X/CB/SC and this P=0 layer remain OPEN.

Supplementary evidence: two default-tier pharos compute calls, thirteen
zero symbolic differences. The first reads the printed finite identity;
the second checks the low-order source weights and pole seed. Neither
regenerates the large expansion or constitutes a verifier verdict.
