# Complete tangent-space test of the central obstruction

RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra; effective backend
UNVERIFIED. This is a new author derivation for controller/root verification.
No result of pending M78 or any other verifier is a premise.

## 1. Objects and exact problem at this base

Work in dimensionless k=1,d=e_z coordinates. Let a,b be the roots of
sin r-r cos r in (4.493,4.494) and (7.725,7.726). Put

    Psi=theta_x+i theta_y, t=theta_z, M=1-t^2=|Psi|^2,
    U0=j1(r)Psi, kappa_R=j1'(R), R=a,b,
    h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a),
    delta_l=tau_l-conj(tau_l), e_j=tau_j-conj(tau_{j-2}).

The spherical Bessel functions are real on positive real radii. The roots
are simple and kappa_R y1(R)=-1/R^2. In particular h1(R)=i y1(R).
The complete retained c006 construction fixes the actual infinite particular
first derivative Wp=exp(i x_z)+V, where

    V=sum X_l h_l(r)P_l(t)/h_l(a)
           +Psi^2 sum_{l>=2}Y_l h_l(r)P_l''(t)/h_l(a).

Its exact X,Y and bounded-tail normalization, finite certificate and complete
infinite-tail proof are reproduced in the retained support in PROOF.md. They
are actual mathematical dependencies, not accepted because a verifier is
pending. We have rerun the root-isolation/first-order finite certificate into
this new namespace and compared its full output. Its proof supplies
supergeometric decay, meaning decay faster than every geometric sequence.

Use the full entire functions K_R,L_R,P_R and real speeds

    K_R=sum h_l(R)Y_l P_l''/h_l(a),
    L_R=sum h_l'(R)Y_l P_l''/h_l(a),
    P_R=sum [(2l+1)i^l j_l'(R)+X_l h_l'(R)/h_l(a)]P_l,
    f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R.           (1)

P_l means a Legendre polynomial; P_R means the complete radial derivative
function, including the plane term. Bars of entire functions mean Schwarz
reflection Q#(z)=conj(Q(conj z)); on the real interval they are conjugates.

The incident interpolation is literally v_epsilon=(1-epsilon)U0+epsilon plane.
Thus the first total derivative is W=Wp-U0. A homogeneous physical tangent
is any smooth outgoing Helmholtz field H on r>=a with

    H(R,theta)=-kappa_R Psi(theta) h_R(theta),
    h_a,h_b real and C-infinity on S2.                 (2)

No angular ansatz is imposed on H or h_R. Here h_R is a speed, whereas h_l
is a Hankel function. The space in (2) is a real vector space. We will prove
that it has exactly one real dimension and then solve the complete quadratic
correction caused by that freedom. This is more than uniqueness within the
c006 two-sector coefficient ansatz.

## 2. Every noncentral azimuth belongs to a controlled pair

For any fixed azimuth m, smooth spherical data have the expansion in

    T_l,m=Psi^q P_l^(q)(t), m>=0,
    T_l,m=conj(Psi)^q P_l^(q)(t), m<0, q=|m|, l>=q.

Ordinary polynomial derivatives are used, with no hidden associated-Legendre
phase. Their squared norms in normalized surface measure dOmega/(4pi) are
(l+q)!/[(2l+1)(l-q)!]. Integration of the Legendre ODE q times by parts
proves this norm and orthogonality. Repeated integration against the spherical
Laplacian, with eigenvalue -l(l+1), proves that the coefficients of a smooth
trace decrease faster than every inverse power of l, for each fixed m.
Every fixed derivative of P_l is polynomially bounded in l, by the telescoping
derivative identity. Hence the coefficient functions after factoring Psi^q
or its conjugate are smooth on [-1,1], including both poles. The complete
argument, norm and completeness proof are in kernel_helper/PROOF.md Section 2,
reproduced in full as support. No bound uniform in m is required here.

Reality of H/Psi away from the poles pairs azimuths m and 2-m. The unique
unpaired azimuth is m=1; every other pair is (-p,p+2) for an integer p>=0.
Write one pair at a radius as

    H_pair=conj(Psi)^p A_R(t)+Psi^(p+2) C_R(t).

The exact smooth real-phase condition is

    A_R=M conj(C_R).                                   (3)

It follows by Fourier coefficient comparison on -1<t<1 and extends by
continuity. Conversely (3) writes H_pair as Psi times
conj(Psi)^(p+1)conj(C_R)+Psi^(p+1)C_R, a globally smooth real function.
This proves the pole condition rather than dividing by Psi there. A smooth
field or speed supported only at the two poles is zero by continuity.

The general polynomial identity is, for every p>=0 and l>=p+2,

    M P_l^(p+2)=-(l-p)(l-p-1)P_l^(p)
           +2(p+1)sum_{p<=j<l, j=l mod2}(2j+1)P_j^(p). (4)

To prove it, differentiate p times the identity
tP_l'=lP_l+sum_{j<l,same parity}(2j+1)P_j, obtained from the Legendre
three-term and telescoping derivative recurrences. It gives
tP_l^(p+1)=(l-p)P_l^(p)+sum(2j+1)P_j^(p). Differentiating the Legendre
ODE p times gives
M P_l^(p+2)=2(p+1)tP_l^(p+1)-[l(l+1)-p(p+1)]P_l^(p).
Substitute the former into the latter. Terms j<p vanish. This proves all
indices, not merely the 888 exact polynomial instances tested in this pass.

Let B_p be the real matrix in (4), and write inner coefficients x_l for A
in P_l^(p) and y_l for C in P_l^(p+2), putting y_p=y_{p+1}=0. These are new
unknowns, distinct from the particular tangent's X,Y. The outgoing radial
ODE makes the outer coefficients tau_l x_l and tau_l y_l. Eliminating x
between the two instances of (3), and conjugating, yields

    [B_p diag(tau)-diag(conj(tau))B_p]y=0.             (5)

Smoothness supplies absolutely summable, rapidly decreasing y_l for each
fixed p. Set S_j=sum_{l>=j,same parity}y_l, j>=p+2, and

    d_j^(p)=(j-p)(j-p-1)/[2(p+1)(2j+1)], j>=p,
    (H_p S)_j=[1+(d_j^(p)delta_j+d_{j-2}^(p)delta_{j-2})/e_j]S_j
       -d_{j-2}^(p)delta_{j-2}S_{j-2}/e_j
       -(1+d_j^(p))delta_j S_{j+2}/e_j.               (6)

The first lower-index terms vanish since d_p^(p)=d_{p+1}^(p)=0. If row j of
(5), divided by 2(p+1)(2j+1), is L_j, direct subtraction gives

    L_{j-2}-L_j=e_j(H_p S)_j,
    L_j=sum_{l>j,same parity}(tau_l-conj(tau_j))y_l
                     -d_j^(p)delta_j y_j.             (7)

This is an exact identity, including j=p+2,p+3. Thus every smooth physical
homogeneous tangent gives a bounded solution H_p S=0. No uniform-in-p
regularity assumption has been inserted. The next section proves the
needed injectivity for EVERY p, not just the earlier p=0,1 cases.

## 3. The new complete all-p inverse certificate and all-index tail

### Quantitative radial support

For integer l>=0 and real r>0 the exact identity is

    |h_l(r)|^2=sum_{s=0}^l
      [(2s)!(l+s)!/(2^(2s)(s!)^2(l-s)!)]r^(-2s-2).    (8)

All coefficients are positive. Comparing with its highest-power term and
bounding the remaining positive terms gives, with D_l=(2l-1)!!,
E_l=(2l+1)!!,

    D_l r^(-l-1)<=|h_l(r)|<=D_l r^(-l-1) exp(r^2/(l+1)).

Also |j_l(r)|<=r^l/E_l, from the elementary integral of
exp(irs)(1-s^2)^l. Define q=a/b in (1/2,3/5) and
Hstar_l=8^(2l+1)/(D_l E_l). The complete retained proof's all-index estimates,
reproduced in PROOF.md, give for j>=128

    |e_j|>q^(j-1)/5,
    |delta_j/e_j|<15 Hstar_j,
    |delta_{j-2}/e_j|<40 Hstar_{j-2},
    Hstar_{l+1}/Hstar_l=64/[(2l+1)(2l+3)].            (9)

For clarity, their bridge uses |tau_j|/|tau_{j-2}|<3/4 from the two Hankel
bounds, and |delta_l|<=8q^(l+1)Hstar_l. The elementary exponential constants
are included in the retained certificate, freshly rerun here. Formula (8)
also proves |tau_l|<=1. No complex-r positivity is assumed.

Source of (8): NIST DLMF, paper_id=NIST_DLMF_Ch10,
theorem_id=10.49.18 with coefficient definition 10.49.17, arXiv_id=none,
https://dlmf.nist.gov/10.49.E18 . It applies to integer spherical order and
real positive radius, with h=j+i y. Multiplication of the terminating
spherical Hankel polynomial by its conjugate also proves the finite identity.
The radial derivative recurrence h_l'=h_{l-1}-(l+1)h_l/r agrees with
https://dlmf.nist.gov/10.51.E2 and is used only in this convention.

### Uniform row bound

For j>=p+2, 0<=d_j^(p)<=j/4: its numerator is at most j(j-1), its denominator
at least 2(2j+1). The same bound applies to d_{j-2} when its index occurs;
the two low values are zero. Equation (9) therefore gives

    ||(H_p-I)_j||_row
      <=15(1+j/2)Hstar_j+20(j-2)Hstar_{j-2}
      <=30j Hstar_{j-2}, j>=max(128,p+2).             (10)

This bound is uniform in p. The ratio in (9) shows jHstar_{j-2} decreases
for j>=128; directly, its next ratio is
((j+1)/j)*64/[(2j-3)(2j-1)]<1.

### All finite exceptions and all remaining azimuths

For p=0,...,125 let F_p={p+2,...,129}, with its two parity blocks, and let
H_p^0 equal those principal blocks on F_p and the identity on omitted indices.
The NEW source certify_homogeneous_family.py evaluates every one of these
252 blocks at the complete exact a,b root boxes, in 768-bit Arb/Acb. It
checks all e_j!=0 for 2<=j<=129 and computes enclosed inverses. Every one
of the 8253 inverse-row absolute sums is strictly less than 1000. The full
balls are in HOMOGENEOUS_FAMILY.json and the equal mathematical replay.

COMPACT_INVERSE_CERTIFICATE.json contains a strict integer upper bound for
each of those SAME 8253 rows, with p and row ordering. It is not a sampled
subset or an estimated maximum. The replay script parses every full row
ball and proves it is strictly below its recorded integer. All row data
and the complete executable computation are retained and hash-bound.

Every omitted row j>=130 in H_p-H_p^0 is bounded by 30*130 Hstar_128 using
(10). The only possible finite-to-tail entries, rows 128 and 129, have
magnitude at most 15(1+j/4)Hstar_j, also below that same number. Exact rational
checks give

    ||H_p-H_p^0||<30*130 Hstar_128<10^-200,
    ||(H_p^0)^-1||<1000,
    ||(H_p^0)^-1(H_p-H_p^0)||<1/2.

The Neumann series on l-infinity gives ||H_p^-1||<2000 for EVERY p<=125.
For EVERY p>=126, the first index is at least 128, so the entire operator
already obeys

    ||H_p-I||<=30*128 Hstar_126<10^-190<1/2.

The last strict bound is checked with exact rational factorials. Thus
||H_p^-1||<2 for all p>=126, without any further finite-p scan. This is the
explicit infinite-azimuth and infinite-degree bridge. A finite family of
matrices alone would not prove it.

Consequently (6) has no nonzero bounded homogeneous solution for any p.
Equation (7) and the actual smooth coefficient bounds prove y=0 and x=0
in (5). Every paired physical azimuth vanishes. This discharges, with
computation AND proof, the KERNEL-INVERSE dependency in the complete helper
proof. Its RADIAL-NONRESONANCE dependency is discharged next.

## 4. Complete kernel classification and the affine tangent line

The remaining m=1 field is Psi sum_{l>=1} c_l h_l(r)P_l'. Reality of its
quotient at a and b is exactly

    y_l(R) Re c_l+j_l(R) Im c_l=0, R=a,b.              (11)

The same fresh family certificate encloses nonzero determinants
j_l(a)y_l(b)-j_l(b)y_l(a) for l=2,...,7 (and l=0 as a harmless extra check).
For l>=8, a zero determinant would give a nonzero radial solution w vanishing
at both endpoints. Its ODE and integration by parts imply

    int_a^b [r^2|w'|^2+l(l+1)|w|^2]dr
      =int_a^b r^2|w|^2dr<=b^2 int_a^b |w|^2dr.

But l(l+1)>=72>b^2. Thus all c_l in (11) vanish except c1=i beta with beta
real. There is no l=0 member in azimuth 1. Substitution and continuity at
the poles prove the full classification

    H=i beta h1(r)Psi,
    h_R=beta y1(R)/kappa_R, beta in R.                 (12)

The two other azimuths of the radial l=1 resonance were already paired and
eliminated; they are not additional real shape freedoms. A nonzero annular
zero-trace field j1 Psi would escape this conclusion if outgoing radiation
were removed, which is why the outgoing hypothesis is essential.

The difference of any two common first derivatives for the same literal
incident interpolation is outgoing and obeys (2). Therefore ALL smooth
physical first-order tangents at these two base balls have

    Wp_beta=Wp+i beta h1 Psi,
    f_beta,R=f_R+s_R, s_R=beta y1(R)/kappa_R.          (13)

This is exhaustive, not a selected ansatz. Tangential reparametrizations of
the boundary change no first normal shape trace. Nearby smooth surfaces can
be written as radial graphs about these spheres; arbitrary real second
radial acceleration is allowed below. Changing the incident field, adding
an entire nonoutgoing wave, or translating the incident together with the
obstacles is not an omitted freedom for this fixed interpolation.

## 5. The surviving freedom is exactly integrable in an auxiliary family

For every real eta set

    c(eta)=-eta/(eta+i),
    U_eta=[j1(r)+c(eta)h1(r)]Psi
          =i/(eta+i)[j1(r)-eta y1(r)]Psi.              (14)

Define F(R)=R-arctan R for R>0, and define R_a(eta),R_b(eta) by

    F(R_a(eta))=pi-arctan eta,
    F(R_b(eta))=2pi-arctan eta.                        (14a)

F maps (0,infinity) bijectively onto (0,infinity), with
F'(R)=R^2/(1+R^2)>0. Both right sides in (14a) are positive for EVERY real
eta, so these radii exist uniquely and are real analytic for all finite eta.
To check the root equation exactly, the numerator of R^2(j1-eta y1) is

    (1+eta R)sin R+(eta-R)cos R
      =sqrt(1+R^2)sqrt(1+eta^2)sin(F(R)+arctan eta).

Thus both complete spherical traces in (14) vanish exactly, and at eta=0
the radii are the specified a,b. The real analytic implicit-function theorem
applies at every finite eta because F'(R)>0. In its
elementary scalar form, this theorem states that a real analytic F(R,eta)
with a zero and nonzero radial derivative has a unique local real analytic
root. Apply it to F(R)-n pi+arctan eta at each point of (14a).

The radii are positive and strictly ordered for every real eta. Indeed
pi=F(R_b)-F(R_a)<R_b-R_a because 0<F'<1, so their gap is uniformly greater
than pi. Each R_n lies between (n-1/2)pi and (n+1)pi. Their balls are distinct
bounded analytic obstacles with connected exteriors for the whole real
parameter line. The
field (14) vanishes on both whole spheres, solves Helmholtz in both exteriors,
and its common scattered part c(eta)h1 Psi is outgoing. Exterior uniqueness
therefore identifies it as the physical solution for BOTH balls and the
SAME fixed Herglotz incident U0. Its singularity at zero lies inside both
obstacles. The algebra and boundary conditions are exact.

The new check_global_family.py also constructs ten strict exact-rational
root brackets in 384-bit Arb, for eta=-3,-1,0,1,3 and n=1,2. Every bracket
has opposite strict phase signs, encloses the zero boundary load and has
certified gap greater than pi. GLOBAL_FAMILY.json and raw stdout retain
all endpoints. These are direct tests of the nonlinear physical mechanism;
the monotonicity and phase identity above prove the statement for every eta.

Differentiating gives

    c'(0)=i, c''(0)=-2,
    R'_R(0)=y1(R)/kappa_R,
    R''_R(0)=2y1(R)^2/(kappa_R^2 R)
                       +2y1(R)y1'(R)/kappa_R^2.       (15)

The last equation follows from two differentiations of the root equation
and j1''(R)=-2kappa_R/R. With eta=beta epsilon, the first derivative is (12)
and the scattered second derivative is -2beta^2 h1 Psi. Thus the surviving
kernel direction is an exact auxiliary deformation, not an artifact of a
linearized equation. It does not move the incident U0 toward a plane wave.

## 6. Exact full quadratic invariance under EVERY tangent freedom

Use literal radial graph and Eulerian conventions

    r_R(epsilon)=R+epsilon f_beta,R+epsilon^2 g_beta,R/2+o(epsilon^2),
    U_epsilon=U0+epsilon(Wp_beta-U0)+epsilon^2 Z_beta/2+o(epsilon^2).

Twice differentiating the composed zero trace gives

    Z_beta=F_beta,R-kappa_R Psi gamma_beta,R,
    F_beta,R=-2f_beta,R partial_r Wp_beta,
    gamma_beta,R=g_beta,R-2f_beta,R-2f_beta,R^2/R.       (16)

All factors of two and the -2f interpolation term follow from
partial_r(Wp_beta-U0)=partial_r Wp_beta-kappa_R Psi and the radial ODE.
For every real smooth f the passage between real smooth g and gamma is a
bijection. It adds no restriction at a pole.

Put v_R=i beta h1'(R)=-beta y1'(R)+i beta kappa_R. Direct expansion of (16)
using the COMPLETE P_R,L_R,K_R from (1) gives

    F_beta-F_0=J0_R+Psi^2 J2_R+Psi J1_R,
    J0_R=-2s_R P_R+(2v_R/kappa_R)M conj(K_R),
    J2_R=-2s_R L_R+(2v_R/kappa_R)K_R,
    J1_R=-2s_R v_R.                                   (17)

The first two coefficients are entire. J1 is constant in t, so its azimuth-1
contribution has only degree l=1. Every central coefficient of F_beta at
l>=2 is consequently unchanged, exactly. No incident residual G, quadratic
product or radius has been discarded.

There is a stronger conclusion than high-mode invariance. For any entire
data E_a,E_b the equation A_R-M conj(C_R)=E_R in outgoing azimuths 0,2 can
be solved completely. To see this, eliminate its inner coefficients as in
(5). Its RHS is diag(conj(tau))conj(E_a)-conj(E_b). The Legendre coefficients
are supergeometric: approximation by Taylor polynomials on [-1,1] with any
geometric rate, followed by orthogonality, proves this with a polynomial
coefficient prefactor. Divide row j by 2(2j+1), and the residual subtraction
(7) gives H_0 S=q with supergeometric q, since 1/e_j has only geometric
growth. The bounded inverse in Section 3 gives a bounded S. Each high row
then gives |S_j|<=|q_j|+30j Hstar_{j-2}||S||, so S,x,y are supergeometric.
The original row residual tends to zero and (7) recovers every low row.
The resulting smooth inner traces have unique outgoing spherical Poisson
solutions; all radial and angular derivatives converge. A,C are entire,
and the relation is global, including both poles. Bounded invertibility
alone was not presumed to give this regularity; the row estimate supplied it.

Apply this to E_R=J0_R-M conj(J2_R). With Z_side=A+Psi^2 C and
Eplus_R=C_R-J2_R, one has

    Z_side-(J0_R+Psi^2 J2_R)
       =Psi[conj(Psi)conj(Eplus_R)+Psi Eplus_R].

This is a smooth real multiple of Psi. For the remaining dipole term,
Im J1_R=-2beta^2 y1(R), and the common outgoing correction
Z_c=-2beta^2 h1 Psi has exactly that imaginary trace coefficient. The
remaining quotient is the real constant -2beta^2 y1(R)y1'(R)/kappa_R.
Thus, setting

    delta_gamma_R=-[conj(Psi)conj(Eplus_R)+Psi Eplus_R]/kappa_R
                        +2beta^2 y1(R)y1'(R)/kappa_R^2,
    Delta Z=Z_side+Z_c,

gives Delta Z=(F_beta-F_0)-kappa_R Psi delta_gamma_R on both spheres.
Adding or subtracting this explicit correction proves

    full smooth second-order solvability for beta
       if and only if full smooth second-order solvability for beta=0. (18)

Conversion to the actual acceleration adds
2s_R+(4s_R f_R+2s_R^2)/R to delta_gamma. Every term is real and smooth.
This completes the full quadratic correction, not just its central projection.
The dipole coefficient change -2beta^2 also agrees with the independent exact
family (14)-(15). These calculations were independently checked by the one
bounded helper, whose complete derivation and 2144 rational checks are retained.
Its first report undercounted 100 assertions; both reports are retained, and
EXACT_ALGEBRA_V2.json records the corrected count. No algebra test failed.
Agreement is supporting evidence; the equations above are the proof.

## 7. Independent check of the commutator and residual scale

The new audit provides mathematical input rather than a verifier verdict.
Here are the direct identities needed to connect it to the invariant problem.
Write lambda_l(R)=h_l'(R)/h_l(R)=alpha_l+i beta_l, where this beta_l is a
radial multiplier and is DISTINCT from the free scalar beta above. The
Wronskian implies beta_l=1/(R^2|h_l(R)|^2)>0. Let alpha_0,beta_0 act on P_l,
and alpha_2,beta_2 on P_l'', with those real symbols. Define

    C_R=alpha_0 M-M alpha_2,
    G_R=sum [-i(2l+1)i^l/(R^2 h_l(R))]P_l,
    P_R=(alpha_0+i beta_0)(M K_R#)+G_R,
    L_R=(alpha_2+i beta_2)K_R.

For the base tangent the complete central load is
d_R=(2/kappa_R)Im[K_R P_R+M K_R# L_R]. Subtracting its reflected alpha
product and retaining every remaining term yields, exactly,

    (kappa_R/2)d_R
      =[K_R C_R(K_R#)-K_R# C_R(K_R)]/(2i)
       +Re[K_R beta_0(M K_R#)+M K_R# beta_2 K_R]
       +Im(K_R G_R).                                  (19)

No approximation is involved. For k_l=h_l(R)Y_l/h_l(a), equation (4) at
p=0 gives

    C_R K_R=2 sum_j(2j+1)
                sum_{l>j,same parity}(alpha_j-alpha_l)k_l P_j. (20)

The diagonal cancels, while j=0,1 remain. The rational projection integral

    Gcal_{n;mj}=(2n+1)/(2n(n+1)) int_{-1}^1 M P_n' P_m'' P_j dt

vanishes unless n<=m+j-1 and n+m+j is odd, by degree, weighted orthogonality
and parity. Thus the alpha term's coefficient is

    (4/kappa_R) sum_{m,l>=2} sum_{j<l,same parity}
       (2j+1)(alpha_j-alpha_l)Im(k_m conj(k_l))Gcal_{n;mj}. (21)

All sums converge absolutely with the required polynomial weights. The
exact finite polynomial tests in ALGEBRA_AND_AUDIT.json independently check
(19) with arbitrary rational real symbols alpha,beta and complex coefficients;
the analytic derivation (19)-(21), not those finite tests, proves all degrees.
Neither diagonal cancellation nor positivity of beta_l is a sign theorem
for the projected whole load. Low beta modes multiplied by high K modes,
the incident G term, and the two-radius subtraction must all be retained.

Expand d_R=sum_{l>=1} d_{R,l}P_l' with
d_{R,l}=(2l+1)/(2l(l+1)) int M d_R P_l' dt. For l>=2 the forced central
outgoing coefficient c_l=u_l+i v_l satisfies

    y_l(R)u_l+j_l(R)v_l=d_{R,l}, R=a,b.

For sufficiently large l, y_l(a)!=0. Put

    r_l=y_l(b)/y_l(a), Delta_l=d_{b,l}-r_l d_{a,l},
    B_l=j_l(b)-r_l j_l(a),
    chi_l=a^(l+1)b^l/(D_l E_l).

Elimination gives

    v_l=Delta_l/B_l,
    z_l:=c_l h_l(a)
      =[j_l(a)/y_l(a)]d_{a,l}
          -[|h_l(a)|^2/(y_l(a)B_l)]Delta_l+i d_{a,l}.  (22)

The fixed-radius bounds and integral series give
j_l(R)=R^l/E_l[1+O(1/l)], y_l(R)=-D_l R^(-l-1)[1+O(1/l)]. The sign of y_l
follows by continuity from small r, since its magnitude stays nonzero on
0<r<=b for large l. Consequently

    chi_l |h_l(a)|^2/(y_l(a)B_l) -> -1.

The other terms in (22) are rapidly decreasing. Multiplication by a sequence
bounded above and away from zero eventually preserves rapid decrease.
Thus, with all quantifiers intact,

    z_l is rapidly decreasing iff Delta_l/chi_l is rapidly decreasing. (23)

The complete M78 proof shows this is equivalent to full second-order
solvability for the beta=0 tangent: the central dipole is compatible by exact
flux and every paired side sector is solvable. Sections 3 and 6 independently
supply the needed paired inverse and its extension. Combining with (18),
(23) is now the criterion for EVERY smooth first-order physical tangent at
this base and this literal incident path.

Define Q_l=-(2l+3)(2l+5)Delta_{l+2}/Delta_l at nonzero terms. Direct factorial
cancellation gives

    |(Delta/chi)_{l+2}|/|(Delta/chi)_l|
         =|Q_l|(2l+1)(2l+3)/(a^2 b^2).               (24)

Therefore the audit's proposed bound |Q_l|>=1 on ONE complete infinite parity
tail, starting nonzero, would exclude rapid decrease. We did not prove that
bound. The stored scan was inspected in its entirety, and all 599 ratios
were recomputed from its outward-rounded complete-load intervals. Q560<0
is confirmed, disproving the proposed even positive-sign cone. All 22 staged
audit hashes match. This inspection neither extends the scan beyond 700 nor
converts its finite odd pattern or post-hoc l^15 fit into an asymptotic theorem.

## 8. Opposing exact test of the proposed analytic stopping criteria

The ordinary generating function sum v_l zeta^l being entire is necessary
for a smooth trace, because |h_l(a)|>=D_l a^(-l-1). It is not sufficient,
and failure of |Q_l|>=1 does not prove smoothness. An explicit simultaneous
countertest is available within general auxiliary central loads.

Set d_a=0 and d_b=sum_{l>=8}chi_l P_l', with side data zero. These functions
are real on [-1,1] and entire, by the two-factorial coefficient bound. The
central dipole compatibility is zero. Here Delta_l=chi_l, so (22) and its
asymptotic show z_l->1 along every sufficiently large degree. The trace is
not smooth. Nevertheless

    v_l=chi_l/B_l=a^(l+1)/D_l[1+O(1/l)],

so sum v_l zeta^l is entire. Also

    Q_l=-a^2 b^2/[(2l+1)(2l+3)] ->0.

This example violates neither of the audit's correctly stated sufficient
implications; it refutes the tempting converses. It is NOT asserted to be
the actual physical quadratic load. It shows why a failed inequality search
or an entire generating function would still leave the exact criterion (23).

Conversely finite polynomial data satisfying the low compatibility always
give finite outgoing harmonic sums, however huge any selected coefficient.
This retained opposing mechanism remains valid after the tangent classification.
The large mode-200 certificate cannot by itself negate smoothness.

## 9. A quantitative consequence valid for all first tangents

The complete retained M78 tail calculation and actual FULL_LOAD_FINAL.json
certify, for the ACTUAL particular load,

    |z_200|>10^320, |c_200|>10^18,
    ||F_0,a||_sup<10^100,
    ||2f_a+2f_a^2/a||_sup<10^100, |kappa_a|<1.         (25)

The controlling source checks every finite solution interval separately;
its degree-448 computation is combined with the complete infinite inverse
and weighted-tail error proof. That ENTIRE proof/support, code and actual
certificate are reproduced in PROOF.md. A pending M78 verdict is not used
to justify (25), nor are the finite probes used in its place.

These bounds imply a new uniform statement with NO bound on the free beta.
Let rho_l(F) denote the coefficient of Psi P_l' in the azimuth-1 trace of F.
For l>=2, equation (17) gives rho_l(F_beta)=rho_l(F_0). Moreover

    rho_l[Psi(2f_beta+2f_beta^2/a)]
      =rho_l[Psi(2f+2f^2/a)].                          (26)

Indeed f has only azimuths -1,+1 and s is constant. The difference of the
shift is 2s+4sf/a+2s^2/a; after multiplication by Psi the constant terms
have only central degree 1 and the sf term has azimuths 0,2. Projecting
(16) therefore gives, for l=200 and EVERY beta,

    kappa_a rho_l(Psi g_beta,a)
       =rho_l(F_0,a)-z_l
                    +kappa_a rho_l[Psi(2f_a+2f_a^2/a)]. (27)

The norm of Psi P_l' is sqrt(l(l+1)/(2l+1))>=1. Cauchy-Schwarz bounds each
of the two remainder coefficients in (27) by 10^100 using (25). Orthogonality
and |Psi|<=1 give

    ||g_beta,a||_normalized_L2
      >=||Psi g_beta,a||_normalized_L2
      >=|rho_200(Psi g_beta,a)|>10^319.                (28)

There is no unjustified uniform bound on F_beta or on the full beta-dependent
shift: those may grow quadratically with beta. Instead their potentially
large added terms vanish in the exact projection (26). This proves the
acceleration lower bound for ANY smooth common first tangent, even if beta
is arbitrarily large. The original class imposes no acceleration bound,
so (28) is not a nonexistence theorem.

## 10. Combined scoped theorem and exact original boundary

### Statement

At the fixed complex-dipole base and the two stated j1-zero spheres, all
smooth homogeneous common outgoing shape tangents form exactly the real
line (12). Every first tangent for the stated incident interpolation is
the affine line (13). The homogeneous line integrates exactly into the
global auxiliary Herglotz equal-data family (14), with separation greater than
pi for every real parameter. For the interpolation, full smooth
second-order boundary solvability is independent of that line parameter,
and is equivalent to rapid decrease of the actual invariant sequence
Delta_l/chi_l. The quantitative necessary bound (28) holds for every such
realization. The commutator and residual-scale identities are exact; the
proposed infinite-tail lower bound and actual generating-function singularity
remain unproved. The auxiliary example in Section 8 demonstrates why their
converses would be invalid.

### Proof

Sections 1-9 give the full argument, including all azimuths, all omitted
angular degrees, low resonances, outgoing uniqueness and pole regularity.
The finite exceptional operator family is certified by complete Arb/Acb
source/data and the all-p/all-index Neumann bounds, not by finite extrapolation.

### Scope limitations and first unproved line

The first open arrow is precisely:

    the ACTUAL complete invariant central residual Delta_l/chi_l
       -> either rapid decrease, or a proved infinite-subsequence failure.

There is no nonradial homogeneous tangent at this base that can repair that
sequence. If an all-tail obstruction is eventually proved, it will exclude
every C2 equal-data interpolation path through THIS base pair with the fixed
incident derivative p-U0; it will not prove unrestricted obstacle uniqueness.
If rapid decrease is proved instead, the resulting second-order boundary jet
will still require nonlinear persistence and continuation to epsilon=1.

The exact family (14) keeps incident U0 throughout and supplies no plane-wave
pair. For the original k,d take an orthogonal rotation Q with Qe_z=d and
y=kQ^T x. Radii, normal velocities and accelerations divide by k; the outgoing
far field becomes F0(Q^T hat_x)/k. At epsilon=1 the interpolation plane has
exactly coefficient one. This transformation preserves equality if established,
but creates none here. The physical version of (28) is greater than
10^319/k in angular normalized L2. No connectivity, symmetry, nesting, size
or spectral restriction has been imposed on the original target; the spheres
are an explicitly auxiliary base for this scoped theorem. Neither original
alternative A nor B is resolved.
