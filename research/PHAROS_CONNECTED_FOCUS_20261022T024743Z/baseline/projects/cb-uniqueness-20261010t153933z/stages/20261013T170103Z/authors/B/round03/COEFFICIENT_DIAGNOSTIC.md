# An actual additional n-dependent cubic-wall coefficient

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. This is a minimal logical
test of a candidate algebraic simplification, not a bounded obstacle
construction, source prescription, root search, or physical counterpair.

The proposed simplification under test is that the ENTIRE general-Q3
geometric functional always has the two-function form

    C_n=A+B/((n+1)(n+7)),                            (0.1)

with geometric constants A,B independent of n. This would make the
evaluated reference mechanism universal. The coefficient below shows
that (0.1) cannot be an identity on all the full geometric germs.
It does not show that any such germ is an actual equal-data pair.

## 1. Exact coefficient question and finite arithmetic

Use the normalized full finite recursion of DERIVATION.md, in the
coefficient-level specialization

    x=y=0, tau=t, delta=-1/6, P=1,
    f_1(t,r)=(-1/12-eta t)r^3+O(r^10),
    f_2(t,r)=(-1/12+eta t)r^3+O(r^10),              (1.1)

all other wall coefficients through nine being zero. The symbol eta
is a bookkeeping parameter; [eta] means its coefficient in the full
finite expression. All n are treated algebraically and the actual
allowed values remain n=2,8,14,... . Put lambda=k^2 and alpha=(n-2)/6.
Normalize by A=t^alpha. Its constant normalization factor is one here.

The exact tube operator has only Q0=(partial_t-t Jrot)^2+lambda.
All odd sections vanish because the original wall functions are odd
in r and the bulk operator preserves even normal degree. This is a
parity conclusion from the full recursion, not an angular truncation.
At even relative degree j only tags q=0,2,...,j occur, by induction
from Q0 and the harmonic additions. In particular no negative tag is
silently omitted; those tags are identically absent in this specialization.

For every occurring pair V_q=(c_q,s_q), put nabla=partial_t+alpha/t.
The complete Q0 action is

    Q0 V_q=(nabla^2 c_q+[lambda-(n+q)^2t^2]c_q
                              -(n+q)(2t nabla s_q+s_q),
             nabla^2 s_q+[lambda-(n+q)^2t^2]s_q
                              +(n+q)(2t nabla c_q+c_q)).        (1.2)

At target degree r, the particular pair at q is the negative of
Q0 V_(r-2,q) divided by (r-q)(2n+r+q). The harmonic cosine is minus
the SUM of that particular's first ray value and the complete first-wall
lower shift. The sine is the free even coordinate. For a lower degree j
the only possible wall multiplicity is h=(r-j)/2; its wall coefficient
is b_i^h, with b_1=-1/12-eta t and b_2=-1/12+eta t. The complete shift
on a tag q is

    D_(j,q,h)=sum_(v=0)^h(-1)^(h-v)
          binom(n+(j+q)/2,v)binom((j-q)/2,h-v),
    wall1: b_1^h D_(j,q,h)
                     [cos(h pi/2)c_q+sin(h pi/2)s_q],
    wall2: b_2^h D_(j,q,h)
              [cos((q+h)pi/2)c_q+sin((q+h)pi/2)s_q].             (1.3)

The second wall has already had its factor (-1)^(n/2) removed.
These finite polynomial formulas specify every entry in the calculation.
For checking the coefficient eta, use exactly

    [eta]b_1^h=-h(-1/12)^(h-1)t,
    [eta]b_2^h= h(-1/12)^(h-1)t.                    (1.4)

The normalized inverses at the two intermediate steps send t^r to
t^r/(r-1/3), respectively t^r/(r-2/3), for EVERY integer r. All
negative powers are retained. In (1.2), nabla t^r=(alpha+r)t^(r-1).
Thus the calculation is finite rational arithmetic in an indeterminate
n, without sampled interpolation or an unknown differential solution.

## 2. Both entire intermediate free states at the required coefficient

Let Z1,Z2 be the normalized free sines at degrees n+2,n+4. Their
full transport factors are -(n+3)/(n+2) and -(n+5)/(n+4), as in the
three complete passes. To coefficient order one in eta, the first
state is

    [1]Z1=0,
    [eta]Z1=
       -n(n-2)(5n+14)t^(-1)/[48(n+1)(n+2)]
       -3lambda n t/[2(n+1)(n+2)]
       -3n(n^2+4n+2)t^3/[8(n+1)(n+2)].              (2.1)

Here [1] means parameter coefficient eta^0. It follows either by
inserting(1.2)--(1.4) in the n+4 row or from the explicit first full
row with v=eta t, B=v/(36t^2)-v'/(6t)+v t^2,
R=v(lambda-t^2+3/(4t^2))/2, and
Sder=(t partial_t-1/3)(-v'/(2t)+v/(6t^2)). That row divided by n is
B+R/(n+1)+(Sder-R)/(n+3); inversion gives exactly(2.1).

For the second state, complete substitution of(2.1) yields

    [eta]Z2=0.                                      (2.2)

The independent part, which MUST NOT be dropped from the final row,
is the following whole five-term Laurent polynomial. Set
T=(n+1)(n+2)(n+3)(n+4). Then

    [1]Z2=
       -n(n-20)(n-14)(n-8)(n-2)t^(-4)/(41472 T)
       -lambda n(n-8)(n-2)t^(-2)/(576 T)
       -n[54lambda^2-35n^4-464n^3-1558n^2+596n+3912]/(1728 T)
       +lambda n(2n^2+5n+6)t^2/(16 T)
       +n^3(3n^2+20n+24)t^4/(32 T).                 (2.3)

Equations(2.2)--(2.3) can be verified without any residue argument:
construct the degree n+2 and n+4 particulars by(1.2), their cosines
by(1.3), and compare the n+6 compatibility coefficient. It is
-(n+4)/(n+5)(t partial_t-2/3) times the printed Z2, separately at
eta^0 and eta^1. Since every displayed monomial has a nonzero
eigenvalue, there is no missing inverse constant. This describes
the entire lower state to the parameter order under examination.
At n=2 the factors n-2 make any prohibited leading negative powers
in(2.1)--(2.3) vanish. The formal algebra never declares them smooth.

## 3. Complete final residue coefficient table

The fixed residue is R(g)=[t^1]g. Thus [eta]C_n is the coefficient
of eta t^1 in the COMPLETE last load E3, divided by n. Let W_j denote
the final lower wall1-minus-wall2 contribution from relative degree j,
already divided by n and after that coefficient extraction. Let B_q
denote the corresponding bulk contribution from tag q in -Q0 V6,
with the final angular factor 1/[(8-q)(n+(8+q)/2)]. There are exactly
the following six contributions; the other angular projections vanish
by the full sine-cosine integration, not a mode cutoff:

    W_0=0,
    W_2=-lambda(7n-24)/3456,
    W_4=lambda(7n^2+5n+16)/[1152(n+1)],

    W_6=lambda[360lambda^2 n+1656lambda^2
          -231n^5-3041n^4-15240n^3-40902n^2-79124n-95040]
                    /[27648(n+1)(n+3)(n+4)(n+5)],

    B_2=-lambda[360lambda^2 n+1656lambda^2
          -119n^5-1913n^4-13616n^3-46454n^2-76244n-56192]
                    /[27648(n+1)(n+3)(n+4)(n+5)],

    B_6=-lambda[59n^4+1029n^3+6378n^2+15296n+6648]
                    /[3456(n+1)(n+3)(n+4)(n+7)].                (3.1)

For a direct way to reproduce this table, use h=4,3,2,1 in(1.3)
on V0,V2,V4,V6 respectively, insert(1.4), and apply nabla t^r from
Section1 to their particulars. For the bulk entries retain precisely
q=2,6 after applying(1.2); q=0,4 have zero final projection. The free
coordinate at degree n+6 is zero only in the named load column; its
full undivided transport is the final unknown whose residue is being
tested. All forced cosines and both inverse states remain present.

The lambda^3 terms cancel BETWEEN W6 and B2. Their combined entry is

    W6+B2=-lambda[14n^5+141n^4+203n^3-694n^2+360n+4856]
                   /[3456(n+1)(n+3)(n+4)(n+5)].                 (3.2)

Multiply W2+W4+(W6+B2)+B6 by
3456(n+1)(n+3)(n+4)(n+5)(n+7)/lambda. The four numerator terms are

    -(7n-24)(n+1)(n+3)(n+4)(n+5)(n+7),
     3(7n^2+5n+16)(n+3)(n+4)(n+5)(n+7),
    -(14n^5+141n^4+203n^3-694n^2+360n+4856)(n+7),
    -(59n^4+1029n^3+6378n^2+15296n+6648)(n+5).

Their coefficients at degrees6,5,4 vanish. Their degree3,2,1,0
coefficients are respectively -1244,-14928,-49056,-36992. Hence their
sum is -4(n+4)(311n^2+2488n+2312). This verifies for ALL n the identity

    [eta]C_n=-k^2(311n^2+2488n+2312)
               /[864(n+1)(n+3)(n+5)(n+7)]
       =-(311k^2/864)/((n+1)(n+7))
          +(2353k^2/864)/((n+1)(n+3)(n+5)(n+7)).                 (3.3)

All denominators are nonzero at every positive allowed origin,
including n=2. This is an evaluated coefficient of the entire geometric
functional; the six displayed source contributions pay for the
cancellations instead of inferring the result from numerical samples.

## 4. What this refutes, and what it leaves open

If(0.1) were an identity for every germ(1.1), its eta coefficient would
also be A1+B1/((n+1)(n+7)). Formula(3.3) tends to zero as n tends to
infinity along the allowed progression, forcing A1=0. Multiplication
by (n+1)(n+7) leaves a nonconstant function

    -311k^2/864+2353k^2/[864(n+3)(n+5)],

so no constant B1 works. Therefore the two-function simplification is
refuted as a general algebraic identity. The concrete obstruction is
the nonzero coefficient 2353k^2/864 of the additional denominator.

Its own two-origin difference can also be evaluated. Put z=n+4,w=m+4
and D4(n)=(n+1)(n+3)(n+5)(n+7). Then

    {1/D4(n)-1/D4(m)}/(n-m)
       =-(n+m+8)[z^2+w^2-10]/[D4(n)D4(m)].          (4.1)

This follows by subtracting z^4-10z^2+9 and w^4-10w^2+9. Thus the
coefficient has an explicit additional full-source divided-difference
component; it cannot be absorbed into a common wall constant.

The method is consequently changed to the complete rational word
basis and coefficient tests SIGN/STEP in DERIVATION.md, which retain
this and every other coefficient. No universal sign of all those
coefficients has been proved. A probe with eta t^5 instead of eta t
gave, as supplementary symbolic evidence,

    [eta]C_n=5k^2(n^2+8n+34)/(72 D4(n)).

Both probes have substantial cancellations and decay as n^-2. They
DO NOT prove the anticipated growing-power obstruction, and they
DO NOT prove that general curvature and variable-kappa coefficients
have the same favorable decay. A blanket uniform small-perturbation
claim remains unsupported. The full sign/remainder tests explicitly
include high coefficients with zero reference margin.

## 5. Computation and status

Default-tier pharos compute collected the exact symbolic coefficient
and its source table using n as an indeterminate. Scripts and outputs
are copied exactly under round03/computation/ and indexed there.
Parameter truncation used the quotient by eta^2 only to extract [eta];
it did not truncate angular modes or Laurent terms. The lower
compatibilities were checked to vanish after BOTH complete inverses.
The written finite recurrences and coefficient table above supply the
checkable algebra; the machine output is supporting evidence only.

The whole result remains AUTHOR_UNVERIFIED. It does not enter the fact
graph, does not assert a realizable scattering pair, and does not
change the fixed physical problem or the UNIQUENESS_ONLY direction.
