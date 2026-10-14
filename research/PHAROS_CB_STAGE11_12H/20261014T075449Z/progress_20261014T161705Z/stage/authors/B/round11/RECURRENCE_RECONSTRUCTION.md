## 14. Literal degree-five reconstruction and the complete degree-eight source

This section is part of the same whole proof attempt. It reconstructs
Sections 8--9 from (2.1)--(2.4), including the degree-six source and its
lower derivative matrix. It changes no sign in the frozen B10 formulas.
The accepted mathematical input is fact 352e15c5acb74e86, its exact tube
operator and equations (3.5)--(4.7). B10 itself and its rejection are not
mathematical premises. The calculation below is AUTHOR_UNVERIFIED and
does not override that rejection. No new verification was requested.

### 14.1. All four coefficients of the actual degree-five PDE

Use the physical hypotheses and symbols of the statement. Put
R2=X^2+Y^2, rho=xX+yY, beta=xi1 X+xi2 Y and
eta_geo=eta1 X+eta2 Y. Here eta_geo is D beta, whereas eta in the
interval I=(-eta,0) is an unrelated positive interval length.
Write D=partial_s-tau J, J=-Y partial_X+X partial_Y. The operators
needed through degree eight are, explicitly,

 Q0=D^2+K/4+k^2,
 Q1=2rho(D^2+K/4)+2beta D+eta_geo/2,
 Q2=3rho^2(D^2+K/4)+6rho beta D+3rho eta_geo/2+5beta^2/4,
 Q3=4rho^3(D^2+K/4)+12rho^2 beta D+3rho^2 eta_geo+5rho beta^2,
 Q4=5rho^4(D^2+K/4)+20rho^3 beta D
                               +5rho^3 eta_geo+25rho^2 beta^2/2. (14.1)

These are the five corresponding substitutions in (2.1). In particular,
the k^2 term occurs only in Q0. Derivatives act on the complete expression
to their right, including its coefficient functions.

Start with u=z2 and v=z4. The actual first transport row is T2u=0.
The degree-four PDE and the two wall values give (8.1)--(8.2), with
Q=(2tau u'+tau'u)/6=-delta u and J2=(f-b+6ae)u. More explicitly,

 W4(v1)=Q+J2=(-2b+6ae)u,
 W4(v2)=-Q+J2=(2f+6ae)u.                                (14.2)

Both are the negative lower wall shifts at degree four; vH4 vanishes
on both rays. The equality Q=-delta u is used only after T2u=0, as is
appropriate for these actual lower coordinates. An arbitrary test u
which fails that row cannot be assigned both actual degree-four walls.

Set A_a=au and A_e=eu only in this subsection. Then

 D(A_a C3+A_e H3)=Da C3+De H3,
 D^2(A_a C3+A_e H3)=Ua C3+Ue H3,

where Da,De,Ua,Ue are precisely (8.3). Thus

 -Q0W3=2(Ua+V0 au)C3+2(Ue+V0 eu)H3.

For the other source, D(uH2)=u'H2-2tau uC2 and
D^2(uH2)=F_H H2+F_C C2. The four product identities needed are

 XH2=(H3+R2 H1)/2,   YH2=(-C3+R2 C1)/2,
 XC2=(C3+R2 C1)/2,   YC2=(H3-R2 H1)/2.                 (14.3)

Every term of -Q1(uH2) is accounted for in this table. Columns mean
coefficients of C3,H3,R2 C1,R2 H1, respectively.

| Term | C3 | H3 | R2 C1 | R2 H1 |
| --- | --- | --- | --- | --- |
| -2rho F_H H2 | y F_H | -x F_H | -y F_H | -x F_H |
| -2rho F_C C2 | -x F_C | -y F_C | -x F_C | y F_C |
| -2beta u'H2 | xi2 u' | -xi1 u' | -xi2 u' | -xi1 u' |
| +4tau beta uC2 | 2tau xi1 u | 2tau xi2 u | 2tau xi1 u | -2tau xi2 u |
| -(K rho+eta_geo)uH2/2 | (Ky+eta2)u/4 | -(Kx+eta1)u/4 | -(Ky+eta2)u/4 | -(Kx+eta1)u/4 |

Adding the displayed -Q0W3 gives exactly SplusC,SplusH,SminusC,
SminusH in (8.3). In particular the actual last coefficient is

 SminusH=-xF_H+yF_C-xi1 u'-2tau xi2 u-(Kx+eta1)u/4.       (14.4)

No T2 substitution is required for this PDE calculation. The negative
term is already the literal submitted term, not a change proposed now.
Since Delta_perp(R2 C3)=16C3 and
Delta_perp(R2^2 C1)=24R2 C1, with the identical sine identities,
the P5 of (8.3) satisfies

 Delta_perp P5=-Q0W3-Q1W2.                               (14.5)

### 14.2. Both complete degree-five wall values and derivatives

The contributions from W2,W3,W4 to the degree-five wall shifts are

| Section | Wall 1 shift | Wall 2 shift |
| --- | --- | --- |
| W2 | 2cu | -2gu |
| W3 | -6ebu+6a^3u | -6afu-6e^3u |
| W4 | 2aP+4av | -2eP+4ev |

The second wall uses displacement -f2 in the X direction. Hence
S_(1,5)=-T1+4av and S_(2,5)=T2w+4ev. The required values are

 W5(v1)=T1-4av,   W5(v2)=-T2w-4ev.                     (14.6)

The ray values of the particular polynomial are

 P5(v1)=SplusC/16+SminusC/24,
 P5(v2)=-SplusH/16+SminusH/24.

As C5(v1)=H5(v2)=1 and C5(v2)=H5(v1)=0, (14.5)--(14.6)
determine uniquely the very W5 printed in (8.3):

 W5=P5+[T1-P5(v1)]C5+[-P5(v2)-T2w]H5
                                      -4v(aC5+eH5).     (14.7)

Indeed the difference of any two solutions is harmonic of degree five;
its two ray values kill both harmonic coefficients. The last displayed
term is harmonic and gives both retained v-wall responses.

For W5^0, differentiate (14.7) with v=0. Its two derivatives needed
at the next degree are

 partial_Y W5^0(v1)=SplusH/2-SminusH/6-5T2w=Z1,
 partial_X W5^0(v2)=5T1-SplusC/2-SminusC/6=Z2.           (14.8)

For example partial_Y P5(v1)=3SplusH/16+SminusH/24,
and the H5 correction contributes -5P5(v2)-5T2w.
These combine to the first formula. For the second,
partial_X P5(v2)=-3SplusC/16+SminusC/24 and the C5
correction contributes 5T1-5P5(v1). This checks both derivative
signs independently of a recollection of the accepted formula.

### 14.3. Entire F4: both walls and all three PDE summands

Set v=0 only to extract the lower forcing. The degree-six residual
uses W2,W3,W4^0,W5^0. Since sigma6=-1, its wall combination is
S_(1,6)+S_(2,6). Its contributions are

| Section | Contribution to S_(1,6)+S_(2,6) |
| --- | --- |
| W2 | 2(d1-d2)u |
| W3 | 12(a^2b-e^2f)u-6(ec+ag)u+2ae(a^2+e^2)u |
| W4^0 | 2P(b-f)-6J2(a^2+e^2) |
| W5^0 | aZ1-eZ2 |

This is exactly Sigma in (8.4). The normal-displacement signs in
the last row use (14.8), so it is aZ1-eZ2, not aZ1+eZ2.

For any quartic F=sum_(p=0)^4 F_p X^(4-p)Y^p the projection is

 Pi6 F=(F_0+F_4)/5-F_2/30.                              (14.9)

One can check this without evaluating an integral: for an arbitrary
degree-six polynomial V, its Laplacian coefficients are
(6-p)(5-p)V_p+(p+2)(p+1)V_(p+2). Applying the weights in (14.9)
gives 6(V_0+V_6), which is the integration-by-parts identity (2.4).
Delta_perp is onto quartics, so this determines Pi6 on every quartic.
In particular Pi6 C4=3/5, Pi6 C2=Pi6 H2=Pi6 H4=0 on the unit
circle, and Pi6 C0=1/3. The constant angular mode is retained.

Apply (14.9) to each complete PDE term. The results are

 Pi6(-Q0W4^0)=-3VJ/5,
 Pi6(-Q1W3)=6Zop/5,
 Pi6(-Q2W2)=2G/5,                                      (14.10)

with exactly VJ,Zop,G of (8.4). Here is an explicit expansion check
for the last two rows, with all products evaluated on the unit circle:

 Pi6(rho C3)=3x/10,       Pi6(rho H3)=-3y/10,
 Pi6(beta C3)=3xi1/10,    Pi6(beta H3)=-3xi2/10,
 Pi6(eta_geo C3)=3eta1/10, Pi6(eta_geo H3)=-3eta2/10,
 Pi6(rho^2 H2)=-2xy/15,
 Pi6(rho^2 C2)=7(x^2-y^2)/30,
 Pi6(rho beta H2)=-(x xi2+y xi1)/15,
 Pi6(rho beta C2)=7(x xi1-y xi2)/30,
 Pi6(rho eta_geo H2)=-(x eta2+y eta1)/15,
 Pi6(beta^2 H2)=-2xi1 xi2/15.                            (14.11)

For -Q1W3, the terms 4rho(Ua C3+Ue H3),
4beta(Da C3+De H3), and (K rho+eta_geo)(au C3+eu H3)
give 6Zop/5. For -Q2W2, use D^2(uH2)=F_H H2+F_C C2
and D(uH2)=u'H2-2tau uC2 in (14.1). The terms yield,
in order, (2/5)xyF_H, -(7/10)(x^2-y^2)F_C,
(2/5)S u', (14/5)tau E0u, (1/10)Kxyu,
(1/10)T0u, and (1/6)xi1xi2u. Since
F_C=-2(2tau u'+tau'u), their sum is 2G/5.
For -Q0W4^0, all radial P,Q terms retain frequency two and
have zero projection, including their higher tangential derivatives;
the only projected cosine coefficient is -VJ C4.

Combining the walls and (14.10) proves exactly

 F4=6[Sigma-VJ/10+Zop/5+G/15].                           (14.12)

Restoring vH4 and -4v(aC5+eH5) adds
(24/5)[tau v'+(tau'/2+5delta)v]. For the wall portion,
the shifts 4bv and 4fv survive and the quadratic products
-20aev and +20aev cancel. The PDE portion is
(3/5)4(2tau v'+tau'v). Thus the complete actual row is
K4 T4v+F4=0, K4=24/5, with no v-column omitted.

This derivation gives F4_B11=F4_B10. Applying the hypothetical
+4a tau xi2u variation from the old repair note to this original
would introduce a new discrepancy; it is not a repair to (14.12).

### 14.4. Explicit finite inverses and all degree-six to degree-eight walls

The following formulas expose the entire F6 calculation without an
unspecified inverse or unevaluated angular integral. If F has normal
degree four and G has normal degree five, their harmonic-free inverses
are

 P6 F=R2 F/20-R2^2 Delta_perp F/640
                                      +R2^3 Delta_perp^2 F/23040,
 P7 G=R2 G/24-R2^2 Delta_perp G/960
                                      +R2^3 Delta_perp^2 G/46080. (14.13)

These polynomials have no top harmonic, since every term is divisible
by R2. To verify their Laplacians, for F of degree l-2 use

 Delta_perp(R2^(q+1) Delta_perp^q F)
 =4(q+1)(l-1-q) R2^q Delta_perp^q F
                              +R2^(q+1) Delta_perp^(q+1)F.

The successive coefficients in (14.13) cancel every latter term;
Delta_perp^3 F=Delta_perp^3 G=0 at these degrees. This proves both
inverse identities and matches the P_l convention in (2.2).

Write W_j=sum_(p=0)^j w_(j,p) X^(j-p)Y^p, taking coefficients
outside 0<=p<=j as zero. In this subsection w_(j,p) is a monomial
coefficient, not a current. For j<=5 the polynomials are (8.2), (14.7)
with the full actual u,v; for j=6,7 they will be W6^0,W7^0.
Write A6=[r^6]f1, A7=[r^7]f1, B6=[r^6]f2, B7=[r^7]f2.
These are actual wall coefficients, including their factorials.

The entire degree-six shifts are

 S16=2d1u+c w31+2ab w32+a^3 w33+b w41+a^2 w42+a w51,
 S26=-2d2u-g w32+2ef w31-e^3 w30-f w43+e^2 w42-e w54.  (14.14)

For readability only in these finite formulas, w31 means w_(3,1),
and likewise for the other two-digit subscripts; S16 means S_(1,6).
After W6^0 is reconstructed below, the complete degree-seven shifts are

 S17=2A6u+d1 w31+(2ac+b^2)w32+3a^2b w33
       +c w41+2ab w42+a^3 w43+b w51+a^2 w52+a w61,
 S27=-2B6u-d2 w32+(2eg+f^2)w31-3e^2f w30
       -g w43+2ef w42-e^3 w41-f w54+e^2 w53-e w65.     (14.15)

After W7^0 is reconstructed, the complete degree-eight shifts are

 S18=2A7u+A6 w31+(2ad1+2bc)w32+(3a^2c+3ab^2)w33
       +d1 w41+(2ac+b^2)w42+3a^2b w43+a^4 w44
       +c w51+2ab w52+a^3 w53+b w61+a^2 w62+a w71,
 S28=-2B7u-B6 w32+(2ed2+2fg)w31-(3e^2g+3ef^2)w30
       -d2 w43+(2eg+f^2)w42-3e^2f w41+e^4 w40
       -g w54+2ef w53-e^3 w52-f w65+e^2 w64-e w76.     (14.16)

Here is a direct check that these lists are exhaustive. On wall1,
the q-th normal Taylor coefficient at v1 is w_(j,q); on wall2
it is (-1)^q w_(j,j-q). At target degree l the accompanying
coefficient is [r^(l-j+q)]f_i^q. Since f_i starts at degree two,
only 1<=q<=min(j,l-j) can occur. For j=2 the q=2 term is zero
because W2=2uXY. For j=3,4,5,6,7 the successive possibilities at
l=8 are q<=3,4,3,2,1, respectively. Expanding these powers gives
every term of (14.16). The same rule with l=6,7 gives (14.14)--(14.15).
Thus neither sixth/seventh wall coefficients nor cubic/quartic wall
shifts have been dropped.

### 14.5. Reconstructing W6, W7, and the full F6

Using the entire operators (14.1), set successively

 G6=-Q0W4-Q1W3-Q2W2,
 W6^0=P6G6+[-S16-(P6G6)(v1)]C6,
 G7=-Q0W5-Q1W4-Q2W3-Q3W2,
 W7^0=P7G7+[-S17-(P7G7)(v1)]C7
                              +[S27+(P7G7)(v2)]H7,
 G8=-Q0W6^0-Q1W5-Q2W4-Q3W3-Q4W2.                       (14.17)

The S17,S27 use the already constructed W6^0, and S18,S28 use
W6^0,W7^0. The sign of the H7 coefficient follows from H7(v2)=-1.
W6^0 has the specified first ray value and solves its PDE. Its second
ray value holds exactly when the already retained lower row
K4 T4v+F4=0 holds. Indeed (2.4) at degree six, or (14.9), gives

 6[W6^0(v1)+W6^0(v2)]=Pi6G6,
 Pi6G6+6(S16+S26)=K4 T4v+F4.

No first-wall convention is silently imposed as a two-wall solution
for arbitrary coordinates violating the lower row. On the actual
lower state this identity gives W6^0(v2)=-S26. For W7^0 both ray
values follow directly from (14.17); the remaining harmonic freedom
at degree six is exactly A H6, with A=z6, and has been set to zero
only to extract the load.

Write G8=sum_(p=0)^6 g_(8,p)X^(6-p)Y^p. The complete projection is

 Pi8G8=(g_(8,0)-g_(8,6))/7+(g_(8,4)-g_(8,2))/105.       (14.18)

For verification, apply these weights to the Laplacian coefficients
(8-p)(7-p)V_p+(p+2)(p+1)V_(p+2) of an arbitrary degree-eight V.
The interior V_2,V_4,V_6 coefficients cancel and the result is
8(V_0-V_8). Odd coefficients have zero weight. Surjectivity of the
Laplacian, also supplied by its harmonic-free inverse, and (2.4)
prove (14.18) on every sextic.

The promised fully specified finite differential expression is therefore

 F6=(g_(8,0)-g_(8,6))/7+(g_(8,4)-g_(8,2))/105
                                                   +8(S18-S28). (14.19)

Every symbol on its right is determined by (8.1)--(8.3), (14.1),
and (14.13)--(14.18); the free z6 and z8 do not occur. For a completely
componentwise use of the differential operators, on a degree-j
coefficient array w one has

 (D_j w)_p=w_p'-tau(p+1)w_(p+1)+tau(j-p+1)w_(p-1).      (14.20)

Apply this twice for D^2 and use ordinary finite polynomial products
for rho,beta,eta_geo. Equations (14.13)--(14.20) contain only
differentiation, additions, multiplications, and the displayed nonzero
integer divisions. They therefore determine every coefficient of F6,
not merely its principal part, even at tau=0. Derivative order is at
most six in u and four in v: W4 has orders two and zero, W5 has orders
two and zero, W6^0 has orders four and two, and W7^0 has orders four
and two; applying Q0 in G8 gives the asserted upper bounds.

These are exactly the five PDE terms and both full wall sums in (9.2).
The uniquely determined W5 agrees by (14.5)--(14.7); the even
harmonic-free choice and c6 agree by (14.13)--(14.14); the uniquely
determined W7 agrees by (14.15)--(14.17). Hence the whole F6 agrees
with the original (9.2) on the actual lower state. This comparison
does not require an estimate after division by tau.

Restoring A H6 and its full response -6A(aC7+eH7) changes the
degree-eight residual by K6 T6A, K6=48/7. The projected PDE term is
Pi8[C6]6(2tau A'+tau'A)=(4/7)6(2tau A'+tau'A).
The wall terms are 6bA and 6fA; the quadratic products from the odd
response cancel. Their contribution to the residual is 48delta A.
Together these are (48/7)[tau A'+(tau'/2+7delta)A]. A new z8H8
has zero transverse Laplacian and zero ray values, so cannot alter
this row. Thus (14.19) is the entire source of the actual A equation.

### 14.6. Full derivative-reduction matrix, including derivatives of b42

Work only in the interior of a component where tau!=0. Write
alpha=alpha2, beta4=alpha4, b=b42 in this subsection; this b is the
transport coefficient, not the wall coefficient b in other sections.
To avoid any numerical or symbolic omission, extract the real coefficient
functions in the complete expressions just derived as

 F4=r0 u+r1 u'+r2 u'',
 F6=sum_(a=0)^6 p_a u^(a)+sum_(a=0)^4 q_a v^(a).         (14.21)

These coefficient functions are defined by collecting the independent
formal derivative variables in (14.12) and (14.19), respectively.
The formulas defining them are finite and explicit above; no source
is replaced by an arbitrary function. Although a chosen raw extension
away from the lower equations need not obey both walls, the derivative
reduction below is applied to the actual lower state throughout.

Set d0=1 and d_(a+1)=d_a'+alpha d_a. In particular
d1=alpha and d2=alpha'+alpha^2. The complete second row is

 b42=-(r0+r1 alpha+r2(alpha'+alpha^2))/(K4 tau),
 B4=[[alpha,0],[b42,beta4]],       (u,v)'=B4(u,v)^T.      (14.22)

All derivatives of geometry in the r_a from (14.12) are included.
For the v-derivatives define c0=0,t0=1 and

 c_(a+1)=c_a'+alpha c_a+b42 t_a,
 t_(a+1)=t_a'+beta4 t_a.                               (14.23)

Induction and the product rule give
u^(a)=d_a u and v^(a)=c_a u+t_a v. The first three v rows are

 (c1,t1)=(b42,beta4),
 (c2,t2)=(b42'+(alpha+beta4)b42, beta4'+beta4^2),
 (c3,t3)=(b42''+(2alpha+beta4)b42'
       +(alpha'+2beta4'+alpha^2+alpha beta4+beta4^2)b42,
                       beta4''+3beta4 beta4'+beta4^3). (14.24)

Use (14.23) once more for the required fourth row and the d recursion
through order six. This is exactly e_(h,a+1)=e_(h,a)'+e_(h,a)B4,
with e_(u,a)=(d_a,0) and e_(v,a)=(c_a,t_a); hence it explicitly
includes b42',b42'',b42''' and derivatives of both diagonal entries.
The final complete entries are

 b62=-[sum_(a=0)^6 p_a d_a+sum_(a=0)^4 q_a c_a]/(K6 tau),
 b64=-[sum_(a=0)^4 q_a t_a]/(K6 tau).                   (14.25)

Thus the lower derivative matrix used in (9.3) also agrees, entry by
entry, after the actual complete rows are imposed. There is no
delta b42=-(5/6)a xi2 change to the original; that quantity was the
variation for a different, plus-sign input. Nor is there an induced
change to b62,b64 for this unchanged original.

The use of b as a temporary transport abbreviation ends here. All
remaining occurrences of b retain the original wall meaning unless
explicitly subscripted b42,b62,b64.

### 14.7. Both original sources and the remaining n=6 obstruction

The source map remains the exact two formulas (7.1)--(7.2), with
their positive real metric/gauge multipliers. On a nonzero component
its first and third normal coefficients have the form

 a_(1,1)=a_(2,1)=2u,
 a_(1,3)=4v+p1 u,   a_(2,3)=-4v+p2 u,

where p1,p2 are the complete real functions obtained from (14.20)--
(14.23) and the original graph substitutions. Consequently the two
actual minors are 8Delta and -8Delta with Delta=Im(conj(u)v).
For any pair a1=c u, a3=d v+p u with real constant c,d and real p,
their order-four longitudinal current coefficient is

 Im(conj(a1)a3'+conj(a3)a1')=cd(beta4-alpha)Delta.

Indeed the derivatives of p and the b42u forcing multiply |u|^2;
the imaginary parts cancel, and beta4-alpha=-2delta/tau. This
proves the actual S11a coefficients from the complete reduced rows,
including the source term. The undivided conormal map proves their
smooth flat extension; no separate bound on delta/tau is used.

Using the last complete row (14.25) gives all the minor equations
(9.4), and directly

 Im(conj(A)A')=-b62 Im(conj(u)A)-b64 Im(conj(v)A),
 Im(conj(A)F6)=-(48/7)tau Im(conj(A)A').                 (14.26)

The full compensation in (9.7)--(9.9) therefore stays in the whole
object, as do both annular terms and the complementary original source
of (10.1)--(10.2). No whole-source upper bound has emerged from this
reconstruction. The scalar smooth-domain argument, the n=2,n=4 and
distinct-origin (2,4) restrictions, and the full surviving n=6 comparison
are retained together. Higher origins and general N/X/CB/SC remain OPEN.

The precise audit conclusion is limited: the actual negative-sign B10
degree-five formula and its F4/F6 derivative reduction agree with the
general recurrence in this written reconstruction. This resolves the
literal-reason discrepancy on paper. It is neither a new accepted fact
nor an assertion that disagreement with the previous verdict establishes
the whole theorem. Only a later explicitly allocated native whole review
could change the present unaccepted status.
