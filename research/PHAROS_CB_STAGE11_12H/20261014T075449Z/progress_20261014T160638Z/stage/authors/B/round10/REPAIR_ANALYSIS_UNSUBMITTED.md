# B10 rejected-source repair propagation — AUTHOR_UNVERIFIED

This is a written repair analysis after native rejection
b4bdaf2f14e968dd, not a corrected accepted fact or a second submission.
The frozen rejected statement/proof/request remain unchanged. No
claim below is used as a downstream fact. A complete corrected whole
object and a separately allocated native review remain required.

Use all notation and original hypotheses of the preserved B10 object.
In this note, deltaV means corrected minus printed, and define

    epsilon=tau xi2 u, R2=X^2+Y^2,
    V=(epsilon/6)(H5-R2^2 H1)
      =(2epsilon/3)X^4 Y-2epsilon X^2 Y^3.

## 1. Local error and complete F4 correction

Accepted fact352e15c5acb74e86, equation(3.5), has

 SminusH=-x FH+y FC-xi1 A'-n tau xi2 A-(Kx+eta1)A/4.

At n=2,A=u this gives the negative term -2 tau xi2 u.
Independently, in the full general recurrence the term
-2 beta_geo mathcal D(uH2) is
-2 beta_geo u'H2+4tau beta_geo u C2.
With beta_geo=xi1 X+xi2 Y and
Y C2=(H3-R2 H1)/2, the coefficient in question is
-xi1 u'-2tau xi2u. The printed plus sign is therefore wrong.
This is an exact positive-side error; tau-flatness at0 does not erase it.

Changing that sign changes SminusH by -4epsilon, and hence

    deltaP5=-(epsilon/6)R2^2 H1,
    deltaW5=V,
    deltaZ1=2epsilon/3, deltaZ2=0,
    deltaSigma=2a epsilon/3,
    F4_correct-F4_printed=4a epsilon,
    b42_correct-b42_printed=-(5/6)a xi2.

Indeed deltaP5(v1)=0 and deltaP5(v2)=-epsilon/6, which restores
the +epsilon H5/6 harmonic boundary correction. Direct polynomial
differentiation gives Delta_perp V=-4epsilon R2 H1. The printed
section had exactly the opposite excess. The Z1 definition contains
-SminusH/6; every other term in the displayed F4 formula is unchanged.
Finally K4=24/5 and the first actual row reduces all u derivatives
before division by K4 tau, yielding the displayed b42 correction.

## 2. Propagation into the degree-six load

This comparison uses the same u,z4 and the same finite first-wall
reconstruction convention, with z6=0. No erroneous order-four
transport identity is imposed while comparing the two recipes.
Let the homogeneous harmonic-free inverses P_l, operators Q_a,
evaluation rays v1=(1,0),v2=(0,1), and wall shifts S_(i,l) be the
explicit general recipe (2.1)--(2.4) in the frozen proof. Set

    R=deltaW6^0=-(2/3)a epsilon C6,
    J7=-Q0 V,
    T=deltaW7^0=P7 J7+[-(2/3)b epsilon-(P7 J7)(v1)]C7
                   +[2e^2 epsilon-(P7 J7)(v2)]H7/sin(7pi/2).

Here every Q0 derivative acts on the full epsilon and its geometric
coefficients. These are finite differential-polynomial corrections,
not new source functions. To verify them, the degree-six PDE source
uses W4,W3,W2 and is unchanged. The degree-six wall corrections from
V are deltaS_(1,6)=(2/3)a epsilon and deltaS_(2,6)=0, giving R.
At degree seven, deltaGcal7=-Q0V. The full wall shifts are
deltaS_(1,7)=(2/3)b epsilon and deltaS_(2,7)=-2e^2 epsilon.
The first normal derivative of C6 vanishes at both rays, so R has no
degree-seven first-normal wall contribution. The odd reconstruction
then gives T exactly as displayed.

At degree eight the complete wall corrections are

 deltaS_(1,8)=[(2/3)c+8a^3]epsilon+a partial_Y T(v1),
 deltaS_(2,8)=[-4ef-10ae^2]epsilon-e partial_X T(v2).

For an explicit check, the necessary derivatives of V are
V_Y(v1)=2epsilon/3, V_YY(v1)=0, V_YYY(v1)=-12epsilon,
V_X(v2)=0, V_XX(v2)=-4epsilon, V_XXX(v2)=0.
The second normal derivatives of R are R_YY(v1)=20a epsilon
and R_XX(v2)=-20a epsilon. In the first wall sum, V contributes
(2c/3-2a^3)epsilon and R contributes10a^3epsilon. In the second,
V contributes-4efepsilon and R contributes-10ae^2epsilon.
The remaining terms are precisely the first normal derivatives of T.
No term of higher wall-shift order can reach degree eight.

Consequently the full differential load correction is

 F6_correct-F6_printed
   =Pi8[-Q0 R-Q1 V]
    +8{[(2/3)c+8a^3+4ef+10ae^2]epsilon
                         +a partial_Y T(v1)+e partial_X T(v2)}.

This retains every derivative in Q0,Q1 and P7; expanding those defined
finite operators gives all coefficients. It demonstrates why changing
only the displayed F4 number is insufficient. Before any renewed
review, rebuild both entire W6/W7 and F6 with the corrected W5 and
compare them to the original general recurrence directly.

For the interior reduced coefficients, keep alpha2,alpha4 unchanged,
replace b42 by its corrected value, and regenerate every row
e_(h,a+1)=e_(h,a)'+e_(h,a)B4 using the corrected B4. Both the changed
raw F6 and the changed lower derivative reduction belong in b62,b64.
No old reduced coefficient may be silently retained without this check.

## 3. Status and next obligation

The native verdict is WRONG for the whole submission. Its comment that
no separate scalar/rank defect was found is not an acceptance of those
pieces. This repair analysis has not passed a new verifier. The next
proper unit remains the entire corrected statement and both full proof
bodies, with all original scope restrictions and source compensation.
There was no second fact_submit and no automatic next round.
