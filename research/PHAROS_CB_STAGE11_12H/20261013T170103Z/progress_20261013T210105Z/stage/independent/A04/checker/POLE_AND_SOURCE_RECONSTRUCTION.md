# Separate P-zero residue and actual-source checks

Checker sub42. These calculations do not supply a sign or a P-zero exclusion.
The core two-term result does not depend on the source test below.

## 1. The pole is coefficient algebra, not a negative physical phase

At n=-1 use the rationally continued OFFSET arrays, keeping all tags distinct.
The normalized even-origin wall rules do not become actual ray traces at this
odd value. In particular do not combine sine/cosine tags using odd-parameter
physical boundary values. This restriction is correctly explicit in the
530-line PROOF version f04c5079... .

All poles at -1 are simple in accepted49bf's denominator audit. Denote the
residue of V_j by A_j. A0=A1=0. For j=2,...,5, a source from any lower
nonzero residue has offset at least 4-j. The singular particular divisor
can only occur at offset q=2-j, so its source has zero residue; its REGULAR
value is supplied only by -Qhat_(j-2)^- Vlead. Thus

 p_(j,2-j)^res=(-Qhat_(j-2)^- Vlead)_(2-j)/[2(j-(2-j))],
 p_(j,q)^res=(-sum Qhat_a^- A_(j-2-a))_q
                                      /[(j-q)(j+q-2)]  (q>2-j).

The same complete wall sums at n=-1 then give each harmonic cosine and
odd sine. The degree-two forced sine has residue 2J and the degree-four
chosen sine residue is zero. At the first row these rules give

 (A2)^s_0=-Vstar/4, (A2)^c_0=0, (A2)^s_2=2J,
 Vstar=k^2+Kc/4-tau^2+l'+l^2.

The cosine zero uses 2tau l+tau'=0; the full J and its derivatives stay
in all later rows. The final residue is

 Rminus=U_(1,6)^res+U_(2,6)^res
  +(-Qhat_4^- Vlead)^c_(-4)/10
  +(-sum_(a=0)^4 Qhat_a^- A_(4-a))^c_0/12
  +(-sum_(a=0)^4 Qhat_a^- A_(4-a))^c_4/8.                (P1)

This proves the finite residue prescription directly from the full accepted
recursion. The edge divisor has derivative 2(j-q), explaining its factor
2; the final three denominators are respectively 10(n+1),6(n+3),2(n+5).
All derivatives of J, all fifth-section wall responses, and every Q_a are
included. A separate bounded exact implementation of (P1) reproduces the
entire 12,123-byte pole expansion, not merely selected terms.

Since 1/n=-1 at this pole and Res_-1 1/((n+1)(n+5))=1/4,

 Cminus=-4 integral rho2 Rminus.                        (P2)

## 2. Fifth coefficients and the full adjoint reduction

A residue starts only at relative degree two. Hence sixth/seventh wall
coefficients cannot occur in (P1). The fifth coefficients occur only in
the first displacement of A2 at the final wall row. The two sine tags give

 Rminus|fifth=Vstar(d1+d2)/4+2J(d1-d2).

Here D_(2,0,1)(-1)=-1, D_(2,2,1)(-1)=1; the second tag has the opposite
second-wall sine sign. This checks the complete fifth contribution and
its sign in the statement after multiplication by -4.

The differential recurrence is linear in J, so write exactly

 Rminus=H0+A0 J+A1 J'+A2 J''+A3 J'''.

Coefficient extraction is bookkeeping, not freedom to choose J separately
from its actual forcing R. The full expansion specifies H0. The coefficient
of J''' is tau/16. With rho2'/rho2=4u+2l, the correct weighted adjoint is
Dstar=-D-4u-2l. Full collection of the coefficients from (P1) gives

 A0+Dstar A1+Dstar^2 A2+Dstar^3 A3
   =2(d1-d2+B)+R/2+tau(Hc'+2uHc),                       (P3)
 Hc=-5a^2+2e^2-Vaux-Vstar/16+tau^2/2-lu/2-u^2-u'/4.

The displayed complete A1,A2,A3 and full A0 in the preserved appendix,
with the complete B,R,Vaux definitions, make (P3) a finite differential
polynomial identity. The independent expansion checked it exactly, retaining
Gminus/4 in R. There are no sampled values of s,n or geometric parameters.
The geometrical quantities enter only as formal jets in a universal identity;
this is not an assertion that actual geometries realize arbitrary jets.

The remaining integrations can be checked directly, without expanding H0:

 integral rho2 J R = integral IR IR' = 0,
 integral rho2 J(d1-d2+B) = integral IR I0'
                          =-integral I0 IR'=-integral rho2 I R,
 integral rho2 J tau(Hc'+2uHc) =-integral rho2 Hc R.

For the last equality use rho2 J tau=w IR and (wHc)'=w(Hc'+2uHc).
Every boundary term vanishes by the COMPLETE D0 periodicity of I0 and IR.
Therefore

 Cminus=-4 integral rho2[H0-(Hc+2I)R].                  (P4)

Writing H00=H0-Vstar(d1+d2)/4 gives

 Cminus=-integral rho2 Vstar(d1+d2)
         -4 integral rho2(H00-HcR)+8 integral I0 IR'.    (P5)

These signs and factors check. Formula (P5) is signed, not coercive.
This audit finds no missing term in the residue prescription or its reduction;
it supplies no geometric independence assumption and no P-zero rigidity.

## 3. The source companion has a normalization correction

The full source companion is read, not presumed true from author readback.
Its cited accepted edce6d1507222d53 was read in the actual graph at statement
parts 1–3 and the complete carrying proof Sections 0–5. Only its general
one-obstacle scope is used; none of its special-circle hypotheses is imported.

Let Ksphere=integral_S2[1-(d dot omega)^2]|F|^2. Directly from the accepted
translation energy and force identities,

 integral_Gamma delta j_d
 =E_D+k Q_d
 =k^3/(16pi^2) integral[(1-d dot omega)^2-2(1-d dot omega)]|F|^2
 =-k^3/(16pi^2) Ksphere<0.                              (S0)

The author's Fgap=k/(16pi^2) Ksphere therefore does NOT make this -k Fgap.
Keep (S1),(S5) as printed by correcting Fgap to k^2/(16pi^2) Ksphere.
The alternative is to keep the old definition and change those occurrences
to -k^2 Fgap. This is a genuine coefficient error for general fixed k>0,
although it changes neither the strict sign nor the qualitative conclusion.
See SOURCE_NORMALIZATION_CORRECTION.md for exact source identity.

## 4. Both collar coefficients and the complete remainder

After a constant UNIT phase rotation let the first real/imaginary orders
be even n<m, with coefficients alpha h_n,beta h_m, alpha>0,beta real nonzero.
The leading source expansions from the actual first odd section are

 q1[j]=j h_j t^(j-1)(1+[x/2-(j+1)e]t)+O(t^(j+1)),
 q2[j]=-j sigma_j h_j t^(j-1)(1+[y/2+(j+1)a]t)+O(t^(j+1)).

The physical gradient of the first defining function is
 e2-2at e1-tau t T+O(t^2), and of the second is
 e1+2et e2+tau t T+O(t^2). Their normalization affects only O(t^2).
The real gauge contributes x/2 and y/2. Thus both signs and first corrections
in the source companion are correct on the actual signed own-wall parameters.
No equality of fields across a hidden fluid component is used here.

Put N=n+m, Delta=m-n, DT=d dot T, D1=d dot e1, D2=d dot e2.
For two source terms A_n t^(n-1)(1+b_n t), A_m t^(m-1)(1+b_m t),
q's t-current is A_n A_m[Delta t^(N-3)
 +(Delta(b_n+b_m)+b_m-b_n)t^(N-2)]+O(t^(N-1)).
The first s-current is -Delta u A_n A_m t^(N-2), since
(log h_m-log h_n)'=-Delta u. Higher real Taylor sections cannot reach
these two orders, but remain in the remainder.

On wall 1 the t-current coefficient becomes Delta[x-(N+3)e], and
on wall 2 Delta[y+(N+3)a]. Multiply by the actual tangential direction,
normal factor and area density. The x and y factors cancel against the
respective 1-xt and 1-yt area densities, giving exactly

 L1=-(N+3)e D1D2+2a(D2^2-D1^2)-tau DT D1-u DT D2,
 L2= (N+3)a D1D2+2e(D2^2-D1^2)+tau DT D2-u DT D1.

The odd power t^(N-3) integrates to zero on the symmetric SIGNED collar.
The even power integrates to 2epsilon^(N-1)/(N-1). Consequently

 C1=2alpha beta nm Delta epsilon^(N-1)/(N-1)
                                *integral h_n h_m L1+O(epsilon^N),
 C2=2alpha beta nm Delta sigma_n sigma_m epsilon^(N-1)/(N-1)
                                *integral h_n h_m L2+O(epsilon^N).

These are the proposed complete leading weights. They have no proved sign.
With the normalization correction above, the EXACT complement integrals are

 R_i(epsilon)=-k Fgap-C_i(epsilon),
 R1-R2=C2-C1, R_i(epsilon)->-k Fgap<0.

The entire remaining own wall is retained. Thus the source test gives no
contradiction and cannot close P identically zero.
