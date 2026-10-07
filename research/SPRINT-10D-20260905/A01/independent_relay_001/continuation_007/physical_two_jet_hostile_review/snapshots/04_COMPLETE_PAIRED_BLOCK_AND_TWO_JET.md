# The full paired second-order block and the remaining scalar range condition

Complete author candidate. Original fixed-plane obstacle uniqueness remains
unresolved. This theorem concerns exact outgoing Taylor equations at the
specified auxiliary complex dipole base, not an exact nonlinear family.

## 1. Statement and conventions

Let a,b be the first two positive zeros of j_1, with
4493/1000<a<4494/1000 and 7725/1000<b<7726/1000. Put

    h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), kappa_R=j_1'(R),
    t=theta_z, s=sqrt(1-t^2), Psi=theta_x+i theta_y=s e^(i phi).

For an entire function F write F#(t)=overline(F(overline(t))). All
conjugations on the real interval are restrictions of this operation.
The outgoing convention is exp(ir)/r. Fix any entire functions A_R,B_R,
M_R, R=a,b, and the smooth complete spherical loads

    Q_R(theta)=bar(Psi) A_R(t)+Psi M_R(t)+Psi^3 B_R(t).       (1)

We seek a C-infinity outgoing Helmholtz field Z on r>=a and real smooth
h_a,h_b on the complete sphere satisfying

    Z(R theta)+Q_R(theta)+kappa_R Psi(theta)h_R(theta)=0.     (2)

Write M_R=sum_(l>=1) m_R,l P_l'(t) and q_R,l=Im m_R,l. Define

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.              (3)

The denominators in (3) are nonzero, as proved below. A sequence is
rapidly decreasing if sup_l (1+l)^N |c_l|<infinity for every integer N>=0.

**Theorem.** Equation (2) has a solution if and only if

    q_b,1=tau_1 q_a,1, and (C_l)_(l>=2) is rapidly decreasing. (4)

All solutions need not be classified to assert this equivalence. The
paired sectors m=-1 and m=3 always have a unique outgoing solution within
those sectors, with entire angular traces, for every pair of entire
A_R,B_R. Thus (4) is the complete formal second-order range condition,
not just a condition on the central angular sector. The proof includes
the full infinite paired operator, the two lowest rows and both poles.

For the specified plane-generated first-order field of continuation006,
the loads f_R partial_r W_p have form (1). Its complete construction is
provided as an explicit dependency when applying this theorem. The real
scalar condition in (4) is automatic by its exact shell flux identity.
No assertion that the actual sequence (3) decays is made. In particular
this theorem establishes neither an exact nonzero-parameter family nor
continuation to coefficient-one plane incidence.

## 2. Angular coefficients and a complete triangular identity

Set T_l=sP_l' for l>=1 and H_l=s^3P_l''' for l>=3. These are the real
amplitudes of unnormalized spherical harmonics with azimuthal orders one
and three, respectively. Differentiating the Legendre equation and using
the derivative and three-term recurrences gives, for every l>=3,

    H_l=-(l-1)(l-2)T_l
            +4 sum_(1<=j<l, j=l mod2)(2j+1)T_j.           (5)

Here is the polynomial calculation. The differentiated equation is
(1-t^2)P_l'''=4tP_l''-(l-1)(l+2)P_l'. Differentiating
tP_l'=lP_l+P_(l-1)' gives tP_l''=(l-1)P_l'+P_(l-1)''.
Finally P_(l-1)'=sum_(0<=j<=l-2, j=l mod2)(2j+1)P_j,
and differentiation eliminates j=0. Substitution and multiplication
by s prove (5). No finite-degree extrapolation is used.

Let E be the resulting coefficient map, from indices l>=3 to j>=1:

    (EY)_j=-(j-1)(j-2)Y_j+4(2j+1) sum_(l>j,l=j mod2)Y_l,   (6)

where Y_1=Y_2=0. All sums below are absolutely convergent.

Every entire function F has a unique P_l' expansion with coefficients
decreasing faster than every geometric sequence. To see this directly,
orthogonality with weight 1-t^2 gives squared norm 2l(l+1)/(2l+1).
For any fixed R>2, Cauchy's estimate bounds the error of its degree l-2
Taylor polynomial on [-1,1] by a constant times R^(-l+1). That polynomial
is orthogonal to P_l'; the coefficient of the error is bounded by its
supremum times a polynomial in l, using |P_l'|<=l(l+1)/2. Since R is
arbitrary, the asserted coefficient decrease follows. Uniqueness follows
from this orthogonality and polynomial density. Conversely such a
coefficient sequence converges with all derivatives on every complex
compact set, by the explicit finite polynomial formula for P_l.

## 3. Exact reduction of the paired problem

Discard the m=1 term temporarily. On the sphere write

    F_R(t)=A_R(t)-(1-t^2)B_R#(t)=sum_(j>=1) f_R,j P_j'(t).

The paired outgoing ansatz is

    Z_pair=e^(-i phi) sum_(l>=1) X_l h_l(r)/h_l(a) T_l(t)
                +e^(3i phi) sum_(l>=3) Y_l h_l(r)/h_l(a) H_l(t).  (7)

Reality of (Z_pair+bar(Psi)A_R+Psi^3B_R)/Psi on the punctured sphere is
equivalent to equality of its two amplitudes after conjugation. At a
this says X=E bar(Y)-f_a. At b it says

    diag(tau)X-E diag(bar(tau))bar(Y)=-f_b.

Taking the conjugate after eliminating X gives the exact equation

    [E diag(tau)-diag(bar(tau))E]Y
                    =bar(f_b)-diag(bar(tau))bar(f_a)=D.     (8)

Set, for j>=1,

    delta_j=tau_j-bar(tau_j),
    d_j=(j-1)(j-2)/(4(2j+1)) for j>=3, and d_1=d_2=0,
    R_j=D_j/[4(2j+1)].

For j>=3 define e_j=tau_j-bar(tau_(j-2)),
q_j=(R_(j-2)-R_j)/e_j, and S_j=sum_(l>=j,l=j mod2)Y_l.
Then Y_j=S_j-S_(j+2). The normalized operator is

    (HS)_j=[1+d_j delta_j/e_j+d_(j-2)delta_(j-2)/e_j]S_j
       -[d_(j-2)delta_(j-2)/e_j]S_(j-2)
       -[(1+d_j)delta_j/e_j]S_(j+2), j>=3.                (9)

The nonexistent S_1,S_2 coefficients are zero. The residual of row j
of (8), divided by 4(2j+1), is

    L_j=sum_(l>j,l=j mod2)(tau_l-bar(tau_j))Y_l
                              -d_j delta_j Y_j-R_j.

Direct substitution proves

    L_(j-2)-L_j=e_j(HS)_j-(R_(j-2)-R_j), j>=3.           (10)

Consequently HS=q and L_j->0 recover every original row, including
j=1 and j=2. We now prove every denominator is nonzero and H is invertible
on l-infinity; these are facts about this new operator, not an import
of the previous m=0/2 finite matrix check.

## 4. All-order estimates and a new finite certificate

Write xi=a/b, D_l=(2l-1)!! and E_l=(2l+1)!!. The exact spherical identity

    |h_l(z)|^2=sum_(m=0)^l
      (2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!] z^(-2m-2)         (11)

implies for real z>0

    D_l z^(-l-1)<=|h_l(z)|
            <=D_l z^(-l-1) exp(z^2/(l+1)).               (12)

Indeed divide by the last positive term in (11). With p=l-m, the ratio
to the preceding normalized term is
2(l-p+1)z^2/[p(2l-2p+1)(2l-p+1)]<=2z^2/[p(l+1)].
The resulting exponential sum proves (12). Formula (11) is DLMF
10.49.17–18, and can also be obtained by multiplying the finite outgoing
polynomial in DLMF10.49.6 by its conjugate; both conventions use h=j+iy.
Primary source: https://dlmf.nist.gov/10.49#iv .

Also |j_l(z)|<=z^l/E_l. For a direct proof use
j_l(z)=z^l/(2^(l+1)l!) integral_(-1)^1 exp(izv)(1-v^2)^l dv;
its series verifies the spherical Bessel equation and leading term,
and taking absolute values and the beta integral gives the bound.

Let H_l^*=8^(2l+1)/(D_l E_l). Since 4<a<5, 7<b<8 and xi<3/5,
for j>=128 the preceding estimates give

    |tau_j|/|tau_(j-2)|
       <=(3/5)^2 exp(64/(j+1)+25/(j-1))<3/4,
    |e_j|>xi^(j-1)/5,                                   (13)
    |delta_j/e_j|<15 H_j^*,
    |delta_(j-2)/e_j|<40 H_(j-2)^*.                       (14)

For details, the lower bound for |tau_(j-2)| is
xi^(j-1)exp(-25/(j-1))>4xi^(j-1)/5. Further, for l>=126,

    |delta_l|<=2[|j_l(b)|/|h_l(a)|
                      +|j_l(a)||h_l(b)|/|h_l(a)|^2]
       <=2xi^(l+1)H_l^*[1+xi^(2l+1)exp(64/(l+1))]
       <=8xi^(l+1)H_l^*.

Combining this with (13) and xi<3/5 yields (14). All elementary
exponential constants at the smallest indices are strictly checked
by the certificate; the displayed bounds improve with larger indices.

Since 0<=d_j<=j/4, each row j>=128 of H-I has sum of absolute values
at most

    15(1+j/2)H_j^*+20(j-2)H_(j-2)^* <=30j H_(j-2)^*.     (15)

Here H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)], so jH_(j-2)^*
decreases for j>=130.

The NEW program certify_outer_m13.py uses 768-bit Arb/Acb ball arithmetic.
It brackets both roots by exact rational endpoint signs, checks the
nonzero derivative on each initial interval, refines by320 bisections,
and evaluates exact spherical Hankel recurrences on those entire boxes.
It checks e_j!=0 for all j=3,...,130. It builds the two NEW64 by64
principal matrices of (9) on3,5,...,129 and4,6,...,130. Each verified
inverse has every absolute row sum<1000. Every row enclosure is saved
in outer_m13_certificate.json. This actual run passed. The certificate
is a carrying finite computation for precisely (9), not evidence
for a different operator. Its source/provenance is separately recorded.

Let H_0 be these two principal blocks and the identity on the remaining
indices. By (15) all omitted tail rows, now j>=131, have norm less than

    30*130*H_128^* <10^(-200).                            (16)

The only additional entries are finite-to-tail upper entries in rows129
and130. Their bounds15(1+j/4)H_j^* are also below (16). The certificate
checks (16) with exact rational arithmetic. Therefore

    ||H-H_0||_(infinity->infinity)<10^(-200),
    ||H_0^(-1)||<1000,
    ||H_0^(-1)(H-H_0)||<10^(-197)<1/2.

The convergent Neumann series proves that the full H is invertible with
||H^(-1)||<2000. The estimates also prove the previously unverified
nonzero e_j for all j>130.

## 5. Reconstruction and the poles

The entire functions F_R give supergeometrically decreasing f_R,j.
The transfer tau_j is geometrically bounded, and (13) divides by only
a geometric quantity. Thus q is bounded and supergeometrically decreasing.
For S=H^(-1)q, the tail rows and (15) yield

    |S_j|<=|q_j|+30jH_(j-2)^*||S||_infinity.

This proves supergeometric decrease of S and Y=S_j-S_(j+2). Their
parity sums telescope absolutely. The map E in (6), its conjugation and
f_a preserve this decrease, so X=Ebar(Y)-f_a does as well. The original
residuals L_j tend to zero, and (10) now proves every row of (8).

Series (7) converges with every derivative on compact subsets of r>=a.
Radial Hankel quotients and fixed radial derivatives have at most
geometric times polynomial growth in l on each such compact set,
by (12) and h_l'=h_(l-1)-(l+1)h_l/r. Smoothness in Cartesian angular
coordinates follows from the spherical harmonic polynomials, rather
than singular polar coordinates. Identify this series with the unique
outgoing exterior solution of its smooth inner-sphere trace, mode by
mode. This proves the Sommerfeld condition without interchanging an
infinite series with a nonuniform infinity limit.

Let V_R(t)=sum_(l>=3) [h_l(R)/h_l(a)]Y_l P_l'''(t)+B_R(t), an entire
function. Equation (8) says that the complete m=-1 amplitude of Z+Q
is s^3 V_R# and its m=3 amplitude is s^3 V_R. In Cartesian variables,

    Z_pair+bar(Psi)A_R+Psi^3B_R
         =bar(Psi)|Psi|^2 V_R#+Psi^3 V_R
         =2Psi Re(Psi^2 V_R).

Thus h_R,pair=-2Re(Psi^2 V_R)/kappa_R is real analytic on the entire
sphere, including both poles. This verifies all of (2) for the pair.
Uniqueness within those two outgoing sectors follows by applying the
invertible homogeneous system to the coefficients of a smooth zero-load
solution. Their rapid decrease makes S bounded, so Y=0, and then X=0.

## 6. The central block, with all its denominators checked

The central outgoing series has coefficients c_l at r=a:

    Z_1=e^(i phi) sum_(l>=1)c_l h_l(r)/h_l(a)T_l(t).

Reality of (Z_1+Psi M_R)/Psi gives exactly

    Im c_l=-q_a,l,   Im(tau_l c_l)=-q_b,l.                (17)

The numbers h_l(a),h_l(b) are nonzero by (11). Since j_1(a)=j_1(b)=0,
tau_1=y_1(b)/y_1(a) is nonzero real. For l>=2, Im tau_l cannot vanish.
If it did, the real radial function
j_l(r)y_l(a)-y_l(r)j_l(a) would vanish at both a,b and would be nonzero
by the spherical Wronskian j_l y_l'-j_l' y_l=1/r^2. With psi=r times
this function, it would solve -psi''+l(l+1)psi/r^2=psi with Dirichlet
endpoints. On the other hand phi=-rj_1(r)>0 for a<r<b, because a,b
are consecutive roots, and integration by parts gives

    integral (|v'|^2+(2/r^2-1)|v|^2)
                      =integral phi^2 |(v/phi)'|^2>=0

for compactly supported v, hence a nonnegative left side for every
H_0^1 function by density. Adding [l(l+1)-2]integral|v|^2/r^2 is
strictly positive for nonzero v. This contradicts the purported
eigenfunction. The Wronskian follows from the Bessel equation and the
initial small-r terms, or DLMF10.50.1 with the same h convention.

Solving (17) for l>=2 gives c_l=C_l-iq_a,l with C_l from (3).
At l=1, solvability is exactly the scalar equation in (4), and Re c_1
is arbitrary. Smooth spherical traces have rapidly decreasing harmonic
coefficients after these polynomial normalizations. Conversely rapidly
decreasing c_l yield smooth outgoing data and solution on r>=a. Because
the q_a,l are supergeometrically decreasing, this is equivalent to
rapid decrease of C_l. The quotient of the central trace by Psi is
the rapidly convergent series sum c_l P_l' plus M_R, with every real
t derivative convergent up to t=+-1; it defines a smooth zonal function
on the whole sphere. Condition (17) makes it real there. Therefore
h_R,1=-(Z_1+Psi M_R)/(kappa_R Psi), interpreted by this smooth series,
is well defined at the poles.

For necessity in a general solution of (2), take Fourier coefficients
in phi. The m=1 component of Psi times a real smooth h is Psi times
the real m=0 component of h, so (17) and the rapid coefficient condition
are forced even if other sectors are present. For sufficiency add the
central solution just constructed to the paired solution of Sections3–5.
There is no remaining forcing in other sectors. This proves the theorem.

## 7. Application to the actual specified first-order field

For the full plane-generated first-order field W_p and real velocity
of continuation006, write its exact boundary quantities as

    f_R=-(Psi K_R+bar(Psi)K_R#)/kappa_R,
    partial_r W_p=P_R(t)+Psi^2 L_R(t),                    (18)

where K_R,L_R,P_R are entire by its complete coefficient and convergence
proof. Multiplication, without any truncated angular projection, gives

    f_R partial_r W_p=bar(Psi)A_R+Psi M_R+Psi^3B_R,
    A_R=-K_R# P_R/kappa_R,
    B_R=-K_R L_R/kappa_R,
    M_R=-[K_RP_R+(1-t^2)K_R#L_R]/kappa_R.                (19)

Thus this is an instance of (1), with no assumed analyticity beyond
the already explicitly constructed first-order field. On each sphere
W_p=-kappa_R Psi f_R. Its conserved current in the annulus gives

    Im integral bar(Psi)[b^2 kappa_b Q_b-a^2 kappa_a Q_a]dOmega=0.

Only the l=1 part of M_R contributes. Moreover kappa_R=j_0(R) and,
at a zero of j_1, y_1(R)kappa_R=-1/R^2 (substitute sin R=R cos R
in the elementary formulas). Hence
tau_1=a^2 kappa_a/(b^2 kappa_b), proving exactly the scalar equation
in (4). This does not address rapid decrease of (3).

For a radial Taylor graph R+epsilon f_R+epsilon^2 g_R and field
U_0+epsilon W_p+epsilon^2 Z, the boundary Taylor equation is (2)
with h_R=g_R-f_R^2/R, because j_1''(R)=-2kappa_R/R.
For the desired interpolating incidence (1-epsilon)U_0+epsilon exp(iz),
replace W_p by W_p-U_0; its Q changes by -kappa_R Psi f_R. This is
absorbed by replacing h_R by h_R+f_R, without changing Z or (3).
The m=0/2 terms produced by this replacement are therefore accounted for,
not discarded by the three-sector notation of (1).

The theorem is about complete smooth outgoing formal Taylor equations.
It is a necessary condition for any sufficiently differentiable exact
equal-data continuation through the specified first derivative. No
convergence of a Taylor series, existence of a nonlinear same-data family,
or actual rapid decrease/nondecrease of the central C_l is asserted.

## 8. Evidence boundary

The finite root/inverse result is the new actual Arb certificate. Sections
2–6 supply its analytic infinite tail, reconstruction and complete scope.
The application uses the complete frozen first-order proof, code and
certificate, supplied in the verifier input; an old correct verdict is
not a premise. No Lean formalization, original uniqueness proof, or exact
distinct physical same-data obstacle pair is claimed by this candidate.
