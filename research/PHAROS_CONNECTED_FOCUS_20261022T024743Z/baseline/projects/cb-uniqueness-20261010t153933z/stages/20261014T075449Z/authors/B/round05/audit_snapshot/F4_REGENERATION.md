# Independent written regeneration of the complete F4

Checker sub48, 2026-10-14. Advice only. No mathematical computation was
run. This supplements the pre-proof frozen reconstruction with a direct
polynomial verification of ENDPOINT_TRANSFER.md 486–571. Every equality
below is a finite smooth-jet identity, not convergence or realization.

Use A=z2, R2=X²+Y², H_l=Im(X+iY)^l, C_l=Re(X+iY)^l. Write
D=d_t−tau Jrot, Jrot=−Y d_X+X d_Y, rho=xX+yY,
beta=xi1 X+xi2 Y, D beta=eta1 X+eta2 Y, K=x²+y², V0=k²+K/4.
The first three terms of the exact gauged operator are

    Q0=D²+V0,
    Q1=2rho D²+2beta D+(K rho+D beta)/2,
    Q2=3rho² D²+6rho beta D+3K rho²/4
                        +3rho(D beta)/2+5beta²/4.

All differential operators act on the complete expression to their right.
The definitions xi1=x'−tau y, xi2=y'+tau x,
eta1=xi1'−tau xi2, eta2=xi2'+tau xi1 include all twist derivatives.

## 1. Solve the degree-two through degree-four equations

The first two polynomials are

    W2=2A XY=A H2,
    W3=−2A(a C3+e H3)
       =−2Aa X³+6Aa XY²−6Ae X²Y+2Ae Y³.

The source for W4 is

    −Q0 W2=−[A''+(V0−4tau²)A]H2
                          +2(2tau A'+tau'A)C2.

Since Delta_perp(R2 H2)=12H2 and likewise for C2, define

    P=−[A''+(V0−4tau²)A]/12,
    Q=(2tau A'+tau'A)/6.

The two degree-four wall requirements are

    W4(1,0)=−2bA+6aeA,
    W4(0,1)= 2fA+6aeA.

Indeed W2 supplies 2bA and −2fA to the respective shifts, while W3
supplies −6aeA to each. Writing W4=R2(PH2+QC2)+J2 C4+z4 H4, the
requirements give Q=−(b+f)A=−delta A, exactly T2 A=0, and

    J2=(f−b+6ae)A=2(v+3ae)A.

Thus the author's W4 includes its actual free z4 and the full radial
particular polynomial. The equations impose no division by A.

## 2. Generate every mode of the degree-five source

Put

    FH=A''−4tau²A, FC=−2(2tau A'+tau'A),
    Da=(Aa)'−3tau Ae, De=(Ae)'+3tau Aa,
    Ua=(Aa)''−9tau²Aa−3[2tau(Ae)'+tau'Ae],
    Ue=(Ae)''−9tau²Ae+3[2tau(Aa)'+tau'Aa].

The −Q0 W3 contribution is
2(Ua+V0 Aa)C3+2(Ue+V0 Ae)H3. To expand −Q1 W2, use

    XH2=(H3+R2 H1)/2,     YH2=(R2 C1−C3)/2,
    XC2=(C3+R2 C1)/2,     YC2=(H3−R2 H1)/2.

The four coefficients of the full source −Q0 W3−Q1 W2 are therefore

    S+C=2(Ua+V0 Aa)+yFH−xFC+xi2 A'
                            +2tau xi1 A+(Ky+eta2)A/4,
    S+H=2(Ue+V0 Ae)−xFH−yFC−xi1 A'
                            +2tau xi2 A−(Kx+eta1)A/4,
    S−C=−yFH−xFC−xi2 A'+2tau xi1 A−(Ky+eta2)A/4,
    S−H=−xFH+yFC−xi1 A'−2tau xi2 A−(Kx+eta1)A/4.

Here plus modes multiply C3,H3 and minus modes multiply R2 C1,R2 H1.
The radial inverse gives precisely

    P5=R2(S+C C3+S+H H3)/16
                         +R2²(S−C C1+S−H H1)/24.

The denominators are 4(1)(3+1)=16 and 4(2)(1+2)=24.

## 3. Both complete degree-five wall corrections

On wall 1, the degree-five shifts from W2,W3,W4 are respectively

    2cA,
    6a³A−6ebA,
    2aP+4az4.

On wall 2 they are respectively

    −2gA,
    −6afA−6e³A,
    −2eP+4ez4.

Hence define

    T1=2[(-c+3eb−3a³)A−aP],
    T2w=2[(-g−3af−3e³)A−eP].

The required ray values of the z4=0 representative are T1 and −T2w.
Since C5(1,0)=1, C5(0,1)=0, H5(1,0)=0, H5(0,1)=1,

    W5^0=P5+[T1−P5(1,0)]C5+[−P5(0,1)−T2w]H5,
    W5=W5^0−4z4(a C5+e H5).

The second formula restores the entire odd response of z4. Differentiating
these explicit polynomials gives

    Z1=partial_Y W5^0(1,0)=S+H/2−S−H/6−5T2w,
    Z2=partial_X W5^0(0,1)=5T1−S+C/2−S−C/6.

For example partial_Y P5(1,0)=3S+H/16+S−H/24 and
P5(0,1)=−S+H/16+S−H/24, giving Z1 exactly. The analogous X derivative
at (0,1) is −3S+C/16+S−C/24 and gives Z2. This verifies the signs at
the second wall without suppressing its minus-X graph direction.

## 4. Degree-six wall sum, term by term

At r=6 the angular endpoint sign is sigma6=−1, so the relevant lower
wall difference is S1,6+S2,6. Excluding only the separately restored z4
column, the contributions are

| Section | Complete contribution |
| --- | --- |
| W2 | 2(d1−d2)A |
| W3 | 12(a²b−e²f)A−6(ec+ag)A+2ae(a²+e²)A |
| W4^0 | 2P(b−f)−6J2(a²+e²) |
| W5^0 | aZ1−eZ2 |

To verify the W3 row directly, on wall 1 its three contributing monomials
are 6Aa X f1², −6Ae X²f1 and 2Ae f1³, supplying
12a²bA, −6ecA and 2a³eA. On wall 2 the monomials −2Aa X³,
6Aa XY² and −6Ae X²Y supply 2ae³A, −6agA and −12e²fA.
For W4, R2 C2=X⁴−Y⁴ has no degree-six shift; this is why Q contributes
no wall term in this n=2 row. R2 H2 gives 2P(b−f), and C4 gives the
quadratic-normal terms −6J2(a²+e²). These exhaust both binomial substitutions.
Their sum is precisely Sigma in the author's (6.5).

## 5. Complete angular PDE projection

Let Pi6 F=integral_0^(pi/2) sin(6theta)F(cos theta,sin theta)dtheta.
The required scalar projections are

    Pi6 H2=Pi6 H4=Pi6 C2=0,
    Pi6 C4=3/5,                  Pi6 C0=1/3.

In particular the zero-frequency cosine is retained. All radial P,Q
terms under Q0 remain frequency two; their projection vanishes exactly,
including the apparent higher derivatives of A. Set

    VJ=J2''+(V0−16tau²)J2.

Then Pi6(−Q0 W4^0)=−3VJ/5.

For the Q1 W3 part,

    Pi6(rho C3)=3x/10,     Pi6(rho H3)=−3y/10,

with x,y replaced by xi1,xi2 or eta1,eta2 for beta or D beta. This gives

    Pi6(−Q1 W3)=(6/5) Zop,
    Zop=xUa−yUe+xi1 Da−xi2 De
                      +[(Kx+eta1)a−(Ky+eta2)e]A/4.

For the final part, product-to-sum and polarization yield the full table

| Product | Pi6 value |
| --- | --- |
| rho² H2 | −2xy/15 |
| rho² C2 | 7(x²−y²)/30 |
| rho beta H2 | −(x xi2+y xi1)/15 |
| rho beta C2 | 7(x xi1−y xi2)/30 |
| rho(D beta) H2 | −(x eta2+y eta1)/15 |
| beta² H2 | −2xi1 xi2/15 |

For instance the first two use both Pi6 C0=1/3 and Pi6 C4=3/5.
Define S=x xi2+y xi1, E0=x xi1−y xi2, T0=x eta2+y eta1. Inserting
EVERY term of Q2, including its scalar potential terms, gives

    Pi6(−Q2 W2)=(2/5)G,
    G=xyFH+S A'+7tau E0 A+Kxy A/4+T0 A/4
          +5xi1xi2 A/12+(7/2)(2tau A'+tau'A)(x²−y²).

The last term comes from −3rho² FC C2, and its factor 7/2 is essential.
Thus the total PDE projection is

    −3VJ/5+6Zop/5+2G/5.

The integration-by-parts compatibility adds 6Sigma, proving

    F4=6[Sigma−VJ/10+Zop/5+G/15].

Finally the restored z4 column contributes (24/5)T4 z4. Indeed
its C4 source coefficient is 4(2tau z4'+tau'z4), with projection 3/5,
and its two cubic wall shifts give 6·4delta z4=24delta z4. The quadratic
products from its full odd response cancel. Consequently

    (24/5){tau z4'+[tau'/2+5delta]z4}+F4=0.

This independently reproduces all of the displayed F4, including free
z4, its complete W5 response, and the still-free H6 at the next section.
No next harmonic or source has been removed.

## 6. Exact check of the finite-row diagnostic

Setting x=y=a=e=c=g=0 gives every S mode and both Z derivatives zero,
J2=2vA and

    Sigma=2dA−4vP,   d=d1−d2,
    VJ=2[(vA)''+(k²−16tau²)vA],  Zop=G=0.

Therefore the fully regenerated specialization is

    F4=(4/5)vA''−(12/5)v'A'−(6/5)v''A
                  +(4/5)k²vA+(56/5)v tau²A+12dA.

For the author's v=1 and d=−(14/15)tau0² this becomes
F4=(4/5)(A''+k²A), exactly its (7.7). The term 56tau²A/5 cancels
12dA; it was not dropped. Its integral-defined tau0,delta0 make
T2 f0=0 and T4 a0=−(1/6)(f0''+k²f0), so the full two rows hold.
No infinite tower, actual physical geometry or outgoing source is inferred.
