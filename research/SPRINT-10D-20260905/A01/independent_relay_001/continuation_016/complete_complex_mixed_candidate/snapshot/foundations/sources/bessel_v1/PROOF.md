# Complete author proof of a fixed-argument complex-order lemma

Status: AUDIT_FINDING_ONLY / AUTHOR_MATHEMATICAL_CANDIDATE. Terminal
CHECKPOINT. No independent-verifier conclusion is asserted. All quantitative
bounds below are newly derived here; DLMF 10.19(i) is not used as a complex
order asymptotic theorem. The exact definitions and basic Gamma identities
are the only special-function dependencies. Sources and exact scope are in
SOURCES.md. Symbols and quantified statements are in STATEMENT.md.

## 1. Exact starting identities and analytic domains

Write nu=s+i t, x=r/2>0 and z=x^2. The exact defining series is

    J_nu(r)=x^nu sum_(k>=0) (-z)^k/[k! Gamma(nu+k+1)].          (1)

It is locally uniformly convergent in nu, hence entire in nu: reciprocal
Gamma is entire, and on a compact order set the ratio of sufficiently high
terms is bounded by a constant times 1/k^2. The prefactor x^nu is entire.
For Re nu>=0 the normalized function in the statement is thus

    F_+(nu)=sum_(k>=0) (-z)^k/[k! (nu+1)_k].                (2)

Away from positive integer nu define

    F_-(nu)=sum_(k>=0) z^k/[k! product_(j=1)^k(nu-j)].     (3)

The empty product is one. This is Gamma(1-nu)x^nu J_(-nu)(r),
first wherever both expressions are defined, by (1), and then by meromorphic
continuation. The connection formulas and Gamma reflection give exactly

    G=F_- - pi cot(pi nu) D F_+,
    K=F_- - pi [cot(pi nu)-i] D F_+,
    D=z^nu/[Gamma(nu) Gamma(nu+1)].                        (4)

The signs can also be checked from K=G+i pi x^nu J_nu/Gamma(nu)
and H^(1)=J+iY. In particular the common leading normalization of Y and H
has been fixed explicitly, not inferred from a real-order asymptotic.

For fixed r>0 the full Y is entire in nu. To see the only possible integer
obstruction directly, the series (1) gives J_(-N)=(-1)^N J_N at every integer
N (negative powers vanish through reciprocal Gamma and the rest reindexes).
Thus the entire numerator cos(pi nu)J_nu-J_(-nu) vanishes at N and division
by the simple zero of sin(pi nu) is removable. H^(1)=J+iY is also entire.
Multiplication by x^nu/Gamma(nu) introduces no pole; 1/Gamma is entire.
In particular G and K are holomorphic on every closed disk used in Section 6.
The subtracted term z/(nu-1) is also holomorphic on those large positive disks.

## 2. The normalized J estimates

For s>=0 and every integer j>=1,

    |nu+j|^2-|nu+1|^2=(j-1)(2s+j+1)>=0.

The kth term of (2) has modulus at most tau^k/k!, where tau=Z/|nu+1|.
Removing the constant or the constant and linear terms gives respectively

    |F_+-1|<=e^tau-1,
    |F_+-1+z/(nu+1)|<=sum_(k>=2) tau^k/k!
                              <=tau^2 e^tau/2.             (5)

The last inequality uses (k+2)!>=2 k!. Gamma(nu+1) and x^(-nu)
are finite and nonzero in this half-plane. If tau<log 2, (5) gives
|F_+|>=2-e^tau>0 and hence the asserted zero exclusion for J.

## 3. A Gamma lower bound valid throughout a fixed sector

For s>0 Euler's product for Gamma implies

    |Gamma(s+i t)|^2/Gamma(s)^2
       =product_(j>=0) [1+t^2/(s+j)^2]^(-1).              (6)

This also follows by taking squared moduli in the finite Euler limit
Gamma(w)=lim_(M->infinity) M! M^w/[w(w+1)...(w+M)]
and dividing by the same expression at w=s. Its convergence follows from
sum 1/(s+j)^2<infinity. Since log(1+v)<=v for v>=0,

    |Gamma(s+i t)|^2 >= Gamma(s)^2
               exp[-t^2(1/s^2+1/s)].                    (7)

Here sum_(j>=0)(s+j)^(-2)<=s^(-2)+integral_0^infinity(s+y)^(-2)dy.
For s>=1 Euler's integral on just [s,s+1] gives

    Gamma(s)>=s^(s-1) exp[-(s+1)].                         (8)

Use Gamma(nu+1)=nu Gamma(nu), |nu|>=s, and |t|<=T s.
Putting C=2+T^2, (7)--(8) imply the completely explicit bound

    |Gamma(nu) Gamma(nu+1)|
             >=s^(2s-1) exp[-C(s+1)].                    (9)

No Stirling estimate for complex nu is assumed. The cost exp(C s) is
permitted because the reciprocal Gamma pair contains s^(-2s).

## 4. Bounds on the punctured sector

For now require dist(nu,integers)>=1/4, s>=S and |t|<=T s, with T>=1 and S
as in the statement. A nearest integer is used only to estimate sine.
If |t|>=1/8, then |sin(pi nu)|>=sinh(pi/8)>1/4. Otherwise the distance
of s from the nearest integer is at least sqrt(3)/8>1/8, and
|sin(pi s)|>=2 dist(s,integers)>1/4, using the chord lower bound for sine on
[0,pi/2]. Thus

    |sin(pi nu)|>=1/4,
    |cot(pi nu)|<=sqrt(17)<5,
    |cot(pi nu)-i|<6.                                    (10)

For the cotangent inequality use |cos(pi nu)|^2<=1+|sin(pi nu)|^2.
Let m=floor(s/2). For 1<=j<=m, |nu-j|>=s-j>=s/2.
For every other positive integer j, the puncture condition gives
|nu-j|>=1/4. Therefore the head k<m of (3) is bounded termwise by
(2Z/s)^k/k!. Its tail starting at k=m obeys

    sum_(k>=m) |z^k/[k! product_(j=1)^k(nu-j)]|
       <= (1/(2s))^m sum_(k>=m)(4Z)^k/k!
       <= e^(4Z) (2Z/s)^m/m!.                            (11)

The elementary exponential-tail bound used here is
sum_(k>=m) v^k/k! <= v^m e^v/m!, since (m+j)!>=m!j!.
When s>=16(1+Z), we have 2Z/s<=1/8, m>=s/4 and 4Z<=s/4.
Since log 8>2, (11) is at most

    exp(4Z-(s/4)log 8)<=exp(-s/4).                       (12)

For the subtracted first two terms, the head remainder is at most

    sum_(k>=2) (2Z/s)^k/k!
       <=2Z^2 s^(-2) exp(2Z/s)<=3Z^2/s^2,               (13)

because exp(1/8)<3/2. The first nonconstant term of (3) is exactly
z/(nu-1). Similarly its whole nonconstant head is at most
e^(2Z/s)-1<=4Z/s; use e^v-1<=2v for 0<=v<=1/8.

## 5. The second connection term is uniformly small

For W=G or K the absolute value of the second term in (4) is, by
(5), (9), and (10), no more than

    6 pi e^[Z/(s+1)+C] s [e^C (1+Z)/s^2]^s.             (14)

Indeed |z^nu|=z^s<=(1+Z)^s because x>0 and s>0.
The middle condition s>=4 e^(C/2)sqrt(1+Z) makes the bracket at most
1/16. The other conditions give Z/(s+1)<=1/16 and s>=8(C+4)>=16.
For such s,

    log(6 pi)+1/16+C+log s
       <=(C+4)+s/4<=3s/8<s log 2.                       (15)

Here log s<=s/4 for s>=16 follows at 16 and then by differentiation;
log(6 pi)+1/16<4 and log 2>3/8 are elementary numerical inequalities.
Thus (14) is at most 2^s 16^(-s)=8^(-s)<=exp(-s/4).

Adding (12) to (13), or to the nonconstant head bound, proves on the
punctured sector

    |W-1|<=4Z/s+2e^(-s/4),
    |W-1-z/(nu-1)|<=3Z^2/s^2+2e^(-s/4).                (16)

This is a proof using full series and absolute convergent infinite tails,
not a fixed finite sample or a real-order asymptotic extrapolation.

## 6. Integer disks: complete cancellation before estimating

Now let s>=S+1/2, |t|<=T s without the puncture condition. If nu is
outside all disks |nu-N|<1/4, (16) already gives the stated weaker
bound with u=s-1/2. If nu lies in such a disk, its center is a positive
integer N and every boundary point zeta satisfies

    Re zeta>=s-1/2=u>=S,
    |Im zeta|<=1/4<=T Re zeta,
    dist(zeta,integers)=1/4.

The second inequality uses T>=1. Both functions W(zeta)-1 and
W(zeta)-1-z/(zeta-1) are holomorphic on and inside this disk, as proved
in Section 1; in the second expression the scalar z=r^2/4 is fixed.
The maximum-modulus principle and (16) apply to their COMPLETE values.
The right sides of (16) decrease with the real argument. Their boundary
suprema are consequently bounded by E1(u) and E2(u), and the same bounds
hold at nu. This fills the entire disk, including its integer center.

There is no Gamma-normalization pole in these disks. One cannot instead
bound the two terms in (4) separately uniformly as nu approaches N:
the residue of F_- at positive N is

    z^N/[Gamma(N)Gamma(N+1)] F_+(N),                     (17)

as follows by reindexing every k>=N term in (3). The second term in (4)
has exactly this same residue because pi cot(pi nu) has residue one.
For large N, (5) makes (17) nonzero, so both separate terms actually
diverge while their difference is regular. The disk argument avoids that
false termwise estimate; it estimates the already-cancelled analytic object.

Since u>=16(1+Z),

    E1(u)<=1/4+2e^(-4)<1/2.                              (18)

Gamma(nu), x^nu and the nonzero scalar factors are finite and nonzero
in this region. Equation (18) proves zero exclusion for Y and H^(1).
Equation (5) also excludes J here. The displayed E2 is a uniform
O(s^(-2)) bound: for example 2e^(-u/4)<=128 e^(-2)/u^2,
by maximizing u^2e^(-u/4) at u=8. On a fixed T sector, |nu|/s is bounded,
so this is also O(|nu|^(-2)), with its dependence on T explicit.

For B=8, Z=16 and T=sqrt(3), C=5. The three thresholds are 272,
4e^(5/2)sqrt(17), and 72. The middle is less than 272: squaring,
16*17*e^5<16*17*(11/4)^5<272^2, using e<11/4. Thus S=272 is valid.

## 7. Exact two-radius quotient and the spherical shift

Write W_j=1+c_j+R_j with c_j=r_j^2/[4(nu-1)] and |R_j|<=E2(u).
The same normalization at the two radii gives

    Q_nu(r2)/Q_nu(r1)=(r1/r2)^nu W_2/W_1

for Q=Y or H^(1). Set Delta=c_2-c_1, d=Z/(s-1). Then
|Delta|<=d, |c_1|<=d and |W_1|>1/2. The exact identity

    W_2/W_1-1-Delta
       =[R_2-R_1-Delta(c_1+R_1)]/W_1

gives |R|<=4E2(u)+2d[d+E2(u)]. Multiplication by the two factors
sqrt(pi/(2r_j)) changes the leading ratio by sqrt(r1/r2).
Putting nu=lambda+1/2 gives exactly the spherical formula in STATEMENT.md.
No property of a continued forced sequence follows just from this quotient.

## 8. A rigorous failure outside fixed right sectors

Fix a positive integer N and r>0. Take nu=N+i t with t>0 tending to
infinity. Every factor |nu-j| in (3), and every |nu+j| in (2), is at
least t. Hence with z=r^2/4 fixed,

    |F_-|<=e^(z/t),  |F_+-1|<=e^(z/t)-1.                 (19)

In particular |F_+|>=1/2 eventually. Also

    cot(pi(N+i t))=-i coth(pi t),

so |cot|>=1 and |cot-i|>=2. Formula (6), used this time in the other
direction, shows that D grows exponentially. Explicitly for
t>=max{2N,1} and each j=0,...,floor t,

    N+j<=N+t<=3t/2,
    1+t^2/(N+j)^2>=13/9.

There are floor t+1>=t such factors. All the remaining factors exceed one.
Therefore

    |D|=z^N/[|N+i t| |Gamma(N+i t)|^2]
       >=z^N (13/9)^t/[|N+i t| Gamma(N)^2] -> infinity. (20)

The reverse triangle inequality in (4), combined with (19), now gives

    |G| >= (pi/2)|D|-e^(z/t) -> infinity,
    |K| >= pi |D|-e^(z/t) -> infinity.                  (21)

N was arbitrary. Thus moving a vertical boundary arbitrarily far right
does not give a whole-half-plane uniform dominant Gamma normalization.
Equations (20)--(21) do not assert zeros there and do not refute the fixed
sector theorem: on this sequence |Im nu|/Re nu tends to infinity.

## 9. What is not obtained

The proof supplies a special-function sector lemma, including all positive
integer-order limits, with an explicit second-order remainder. It does not
construct analytic continuations of the actual M02 forced recurrence,
exclude zeros of any other continued recurrence denominator, justify a
discrete-to-contour interpolation, prove growing-order remainder control,
identify Borel singularities, or estimate the actual alternating sum from
below. Those are separate mathematical obligations. Neither actual QTAIL
nor QTAIL4 nor the original fixed-plane-wave obstacle problem is decided.
