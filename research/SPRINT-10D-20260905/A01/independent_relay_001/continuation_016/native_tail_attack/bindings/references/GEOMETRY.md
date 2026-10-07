# Real wall jets through cubic order and the exact next path equations

RH_MODE=RETHLAS_ONLY. Role: bounded author-side mathematical helper, requested
gpt-6-astra / ultra, not an independent verifier. Allowed history: the complete
original input was read and an original-target assessment was appended to MCP
memory before the matching staged references were opened. No other lane was
read. This file supplies geometry and the next nonlinear equation; the root
owns the M13 inverse, its exact certificate, and dependency adjudication.

The target remains the coefficient-one plane wave at the prescribed k,d.
The calculations below concern a selected auxiliary interpolation. A smooth
jet or an approximate equal-data field is not an exact physical counterpair.

# Definitions and explicit dependency boundary

Choose an orthonormal frame (e1,e2,d), put r=k|x|, t=x dot d/|x|,
rho=(1-t^2)^(1/2), q=rho exp(i phi), and p=exp(irt). Heights below are
dimensionless: a height H corresponds to physical height H/k. Let a<b be the
first two positive zeros of j1, A_i=j1'(r_i) for r_i=a,b, and
U0=j1(r)q. Radial primes below mean differentiation in dimensionless r,
before taking the trace r=r_i. The spherical radial ODE gives

    j1''(r_i)=-2A_i/r_i,
    j1'''(r_i)=(8/r_i^2-1)A_i.                         (G0)

The first identity follows by substituting j1(r_i)=0 into
j1''+2j1'/r+(1-2/r^2)j1=0. Differentiating that equation gives the second.

The following input hypotheses are explicit. Their all-degree existence is
not proved by this helper's geometric calculation.

Root integration note: these four inputs are now established in this lane's
`PROOF.md`, not assumed accepted from the staged author's audit. Specifically,
PROOF Lemma 4 establishes input 1 and the actual factorial sources; Lemma 5
establishes input 2, including the flux compatibility, nonzero determinants,
and entire J; Proposition 6 with Lemma 2 establishes input 3; Lemma 2 for
m=0,2 establishes input 4 using the exact certificates in Lemma 3. The
historical references below identify where the notation originated. The
unedited helper submission is preserved in `archive/GEOMETRY_helper_original.md`.

1. The selected first derivative from staged `PROOF.md`, Theorem 6, has
   F=p+s1=u+v exp(2i phi), W=F-U0, and the outgoing scattered coefficients
   obey factorial trace bounds C B^l/l! at r=a. At each seed wall,
   v=conjugate(u), v=rho^2 psi_i(t), with psi_i smooth (in fact entire in t
   in the stronger estimates). Consequently

       h_i=-u/(A_i rho),
       H_i=h_i exp(-i phi)+conjugate(h_i)exp(i phi)       (G1)

   is smooth and real and W=-A_i q H_i at both walls. The pole quotient in
   (G1) means its smooth extension h_i=-rho conjugate(psi_i)/A_i.
2. Define R_l=rho P_l', with no Condon sign. The real scalar source is

       g_i=2 Im[v u'+u v']/(A_i rho)
          =-2 Im[conjugate(h_i)u'+h_i v'].              (G2)

   Its coefficients g_(i,l) in R_l obey C B^l/l!. For l>=2 put

       Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a),
       r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/Delta_l,
       s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/Delta_l.        (G3)

   Here r_l is a real coefficient, not a radius. All Delta_l are nonzero.
   The exact degree-one compatibility is
   b^2 A_b g_(b,1)=a^2 A_a g_(a,1), so set
   r_1=-a^2 A_a g_(a,1), s_1=0. Assume the consequences proved in staged
   `NONLINEAR.md`, Lemma 8 and Proposition 10: |r_l h_l(a)|<=C B^l/l!
   and |s_l|<=C B^l after changing constants. Then

       J=i sum_(l>=2) s_l j_l(r) R_l(t)exp(i phi),
       Z1=J+sum_(l>=1)r_l h_l(r)R_l(t)exp(i phi).        (G4)

   J is entire and Z1 has scalar wall amplitude with imaginary part g_i.
3. The root's all-degree M13 construction supplies outgoing fields

       Z_-1=sum_(l>=1)D_l h_l(r)R_l(t)exp(-i phi),
       Z3=sum_(l>=3)E_l h_l(r)rho^3 P_l'''(t)exp(3i phi)

   with |D_l h_l(a)|+|E_l h_l(a)|<=C B^l/l!. At either wall their amplitudes
   satisfy

       z3-conjugate(z_-1)
          =2 conjugate(h_i)(conjugate(u')-v').          (G5)

   No omitted low-mode condition or finite-cutoff surrogate is being
   supplied by this hypothesis: the full equations include degrees 1,2.
4. Only for the later cubic construction on (IP2), use the root's general
   factorial-source inverses for the pairs of spherical orders (0,2)
   and (2,4). Precisely: for m=0 or 2, any two source amplitudes
   rho^m A_i(t), whose coefficients in rho^m P_l^(m) have bounds C B^l/l!,
   admit outgoing amplitudes of orders m+2 and -m satisfying
   t_(m+2)-conjugate(t_(-m))=rho^m A_i(t) at r=a,b. Their normalized
   outgoing trace coefficients have the same factorial form. These are
   the full all-degree inverses, including the lower endpoint degrees.
   The helper does not replace them by finite numerical matrix evidence.

Write Z=Z_-1+Z1+Z3=J+s2, where s2 is outgoing, and use z_-1,z1,z3 for
its scalar azimuthal amplitudes. For the formulas on one wall suppress i
and write U=u', V=v'. The factorial hypotheses above are stronger than
mere smooth traces. Their use to extend across r=a is proved below.

The incident path fixed for this file is exactly

    I_epsilon=(1-epsilon)U0+epsilon p
                       +epsilon^2(1-epsilon)J/2.      (IP)

It has I0=U0, I0'=p-U0, I0''=J, I0'''=-3J, and I1=p with coefficient one.

# Lemma 1: the complete real second wall height, including its poles

## statement

Under the input hypotheses above, define

    beta= -[z_-1+2hU]/(A rho)+2h^2/r,
    kappa= -[z1+2(conjugate(h)U+hV)]/(A rho)
                                                +4|h|^2/r,
    K=2H+beta exp(-2i phi)+kappa
                              +conjugate(beta)exp(2i phi).              (K)

The quotients in (K) have smooth extensions to the poles, kappa is real,
beta=rho^2 times a smooth function of t, and K is a real smooth function
on S2. It satisfies the full second boundary equation

    Z+2H W'+H^2 j1'' q=-A q K.                         (G6)

In the selected azimuthal sector, (K) is the unique such smooth K.

## proof

Put B=Z+2H F'+H^2 j1''q. Its three amplitudes are

    B_-1=z_-1+2hU+j1''rho h^2,
    B1=z1+2(conjugate(h)U+hV)+2j1''rho |h|^2,
    B3=z3+2conjugate(h)V+j1''rho conjugate(h)^2.         (G7)

Equations (G2),(G4) give Im B1=0. Equation (G5), and reality of j1'',
give B3=conjugate(B_-1). Thus B/q is real away from the poles. Since
W'=F'-Aq on a seed wall, (G6) is equivalent to

    K=2H-B/(Aq).

Substitute j1''=-2A/r into (G7); its coefficients are exactly (K).

This phase calculation alone does not license division at a pole. Here
z3=rho^3 times a smooth t function, V=rho^2 times a smooth t function,
and h=rho times a smooth t function. Hence B3 has a rho^3 factor.
The equality B_-1=conjugate(B3) gives the same extra factor for B_-1,
although a general smooth m=-1 amplitude need only contain rho. Therefore
-B_-1/(A rho)=beta is rho^2 times smooth, as required for azimuthal order
-2. Likewise its conjugate gives a smooth order 2 function. Every term
of B1 contains rho, and B1/rho is smooth and real. This proves the stated
regularity of kappa and K at both poles. Uniqueness follows from division
on rho>0 and continuity at the two remaining points.

# Lemma 2: factorial outgoing traces extend across the inner sphere

## statement

Fix any finite collection of azimuthal orders. Suppose an outgoing
spherical series uses their standard associated-Legendre harmonics and
its radial coefficients c_l satisfy |c_l h_l(a)|<=C B^l/l!. It converges
with every spatial derivative on every compact annulus 0<r0<=r<=R.
It therefore defines an actual smooth Helmholtz field on r>0, including
a neighborhood on both sides of r=a. It is outgoing for r>=a.

This applies to s1 and s2 in the input hypotheses. Their possible
singularity at the origin is harmless for the small displaced obstacles.

## proof

Use the explicit normalization

    h_l(r)=(-i)^(l+1)e^(ir)/r
             sum_(m=0)^l (l+m)!/[m!(l-m)!]*(i/(2r))^m.

Its modulus satisfies the elementary bounds from staged `PROOF.md`,
Lemma 2 (also derivable by multiplying this finite sum by its conjugate):

    (2l-1)!!/r^(l+1)<=|h_l(r)|
       <=(2l-1)!!/r^(l+1) exp(r^2/(l+1)).              (G8)

In particular, uniformly on the indicated real annulus,

    |h_l(r)|/|h_l(a)|
       <=(a/r0)^(l+1) exp(R^2/(l+1)).                 (G9)

The finitely many l=0 terms can be treated separately. Repeatedly use
h_l'=l h_l/r-h_(l+1). After any fixed number d of radial derivatives,
the result is a finite sum of h_(l+j), j<=d, multiplied by inverse powers
of r and polynomials in l. Inequality (G8) bounds
(2l+2j-1)!!/(2l-1)!! by a polynomial in l for fixed j. Thus radial
derivatives in (G9) add only a fixed polynomial factor in l.

Angular differentiation is also harmless here. For fixed m>=0,
rho^m exp(plus/minus im phi)P_l^(m)(t) is
(omega_1 plus/minus i omega_2)^m P_l^(m)(omega_3), a polynomial on S2.
The Legendre recurrence bounds the sum of absolute monomial coefficients
of P_l by 3^l: if b_l is that sum, b_(l+1)<=2b_l+b_(l-1), starting
with b0=b1=1. Any fixed number of differentiations adds a polynomial
factor in l. These estimates also control derivatives in any fixed
finite smooth coordinate atlas on S2. Consequently every differentiated
term is bounded by

    C_d (1+l)^N [3B max(1,a/r0)]^l/l!,                 (G10)

for fixed constants depending on the derivative order and annulus.
This is summable by the ratio test. Uniform termwise differentiation
proves smoothness and the Helmholtz equation throughout r>0.

For completeness, the positive polynomial identity for |r h_l(r)|^2
gives r|h_l(r)|<=a|h_l(a)| for r>=a. The derivative recurrence and (G8)
also give a polynomial-in-l bound for r|h_l'-i h_l| by |h_l(a)| on that
whole exterior. Each fixed-l term has Sommerfeld remainder tending to
zero, directly from the finite formula. The factorial trace bound permits
dominated summation, including angular derivatives. Hence the constructed
field is actually outgoing, not only a formal sum of outgoing modes.

The regular field J also converges with every derivative on every bounded
set. Indeed |s_l|<=C B^l, while the regular j_l series has denominator
(2l+1)!! and numerator bounded by a fixed exponential to degree l there.
The origin is removable because r^l R_l exp(i phi) is a homogeneous
harmonic polynomial and j_l(r)/r^l has a power series in r^2 converging
everywhere. The same observations apply to U0 and p.

# Lemma 3: a genuine approximate family with residual O(epsilon^3)

## statement

Define, for i=a,b,

    R_(epsilon,i)(omega)=r_i+epsilon H_i(omega)
                                      +epsilon^2 K_i(omega)/2,
    U_app,epsilon=I_epsilon+epsilon s1+epsilon^2 s2/2
       =U0+epsilon W+epsilon^2 Z/2-epsilon^3 J/2.       (APP)

For sufficiently small real |epsilon| these are two distinct, nested,
smooth radial boundaries of bounded open sets with connected exteriors.
The same actual Helmholtz field U_app,epsilon is defined throughout the
exterior of the inner boundary, and its scattered part is outgoing.
For every nonnegative integer m there are constants C_m,epsilon_0>0
such that the pulled-back traces obey

    ||U_app,epsilon(R_(epsilon,i)(omega),omega)||_(C^m(S2))
                       <=C_m |epsilon|^3              (RES)

for i=a,b and |epsilon|<=epsilon_0.

## proof

The sphere is compact, so H_i,K_i and all their angular derivatives are
bounded. Shrink epsilon_0 so R_(epsilon,a)>a/2 and
R_(epsilon,b)-R_(epsilon,a)>(b-a)/2. Positive smooth radial graphs are
smooth embeddings of S2: the radial component of their differential
retains the nonzero radius times each angular tangent vector. They bound
star-shaped open sets, and the set outside each graph is connected by
radial paths and a sufficiently large sphere. The sets are distinct and
nested by the displayed gap. Physical radii are R_(epsilon,i)/k in the
frame fixed above, without changing the prescribed k,d.

Lemma 2 defines U_app,epsilon on a fixed neighborhood of both moving
walls. Thus (APP) is an actual smooth function of (epsilon,omega), rather
than an evaluation of exterior boundary data outside their domain.
Let f_i(epsilon,omega) be its pulled-back trace. At epsilon=0,

    f_i(0)=0,
    f_i'(0)=W+A_i q H_i=0,
    f_i''(0)=Z+2H_i W'+H_i^2 j1''q+A_i q K_i=0.

Taylor's integral remainder is an identity in each C^m(S2):

    f_i(epsilon)=epsilon^3/2
                  integral_0^1 (1-tau)^2 f_i'''(tau epsilon) d tau.

The C^m norm of the integrand is bounded on a common compact parameter
interval, by Lemma 2, the polynomial formula (APP), and smooth composition.
This proves (RES), including the poles and every angular derivative.

The Helmholtz and outgoing assertions follow termwise from (APP) and
Lemma 2. The common scattered field has one common far field as an
auxiliary field, but its boundary traces are only (RES). It is therefore
not asserted to be either obstacle's physical zero-Dirichlet solution.

# Lemma 4: the full third-order real-wall equation for this path

## statement

Suppose the selected second jet extends to a third-order common field
and real wall jet with

    U_epsilon=U0+epsilon W+epsilon^2 Z/2+epsilon^3 T/6+o(epsilon^3),
    R_(epsilon,i)=r_i+epsilon H_i+epsilon^2 K_i/2
                                  +epsilon^3 M_i/6+o(epsilon^3).

The fixed incident path (IP) requires

    T=-3J+s3,  with s3 outgoing.                       (TINC)

At either sphere put

    Q=3H Z'+3K F'+3H^2 F'',  B=T+Q.                   (Q3)

Then the third real wall condition is that B/q be smooth and real, and
the required third height is

    M= -B/(Aq)+3K+6HK/r-6H^2/r+(1-8/r^2)H^3.         (M3)

For a third field restricted to the forced modes -2,-1,0,1,2,3,4,
write t_m for its azimuthal amplitudes. With beta,kappa from (K),
U2=u'', V2=v'', the amplitudes of Q are explicitly

    Q_-2=3[h z_-1'+beta U+h^2 U2],
    Q_-1=6hU,
    Q0=3[h z1'+conjugate(h)z_-1'+kappa U+beta V
                                      +2|h|^2 U2+h^2 V2],
    Q1=6[conjugate(h)U+hV],
    Q2=3[h z3'+conjugate(h)z1'+conjugate(beta)U+kappa V
                                      +conjugate(h)^2 U2+2|h|^2 V2],
    Q3=6conjugate(h)V,
    Q4=3[conjugate(h)z3'+conjugate(beta)V+conjugate(h)^2 V2].       (QC)

The complete phase equations, with pole conditions retained, are

    t4-conjugate(t_-2)=conjugate(Q_-2)-Q4,
    t3-conjugate(t_-1)=6conjugate(h)(conjugate(U)-V),
    t2-conjugate(t0)=conjugate(Q0)-Q2,
    Im t1=3g.                                          (CUBIC)

Here every field amplitude has its standard smooth spherical behavior,
rho^|m| times a smooth t function, and the equalities are exact on the
whole closed interval. These conditions are sufficient for smooth real
division by q; they are not equations just on the punctured sphere.

## proof

Third differentiation of U_epsilon(R_(epsilon,i),omega)=0 gives

    T+3H Z'+3K W'+3H^2 W''+3HK j1''q+H^3 j1'''q+AqM=0.       (CHAIN3)

Substitute W'=F'-Aq, W''=F''-j1''q and (G0). All terms excluded from
B in (Q3) are q times real functions. Solving for M gives (M3), with
the displayed signs and factorial convention. Expanding the three products
in (Q3) gives (QC). In particular, K has odd modes precisely 2H;
HZ' and H^2F'' have only even azimuthal modes. This explains why the
three odd Q coefficients take their simpler forms.

For a finite azimuthal expansion B=sum B_m exp(im phi), reality of
B/q on rho>0 is equivalent to

    B_m=conjugate(B_(2-m)).                             (PAIR)

The pairs are (-2,4),(-1,3),(0,2), and the central real B1. Substitution
of (QC) and (G2) proves (CUBIC). Conversely, (CUBIC) proves (PAIR).

The polar conditions are substantive. Smoothness of the upper partner
forces B4=rho^4 times smooth, so (PAIR) forces the same extra rho^4
factor in B_-2. Division by rho then gives rho^3 for modes plus/minus 3
of B/q. Likewise B3=rho^3 forces B_-1=rho^3, giving rho^2 for modes
plus/minus 2 of the quotient. B2=rho^2 forces B0=rho^2, giving rho
for quotient modes plus/minus 1. Finally B1=rho times smooth and is
real. Each resulting amplitude is therefore precisely a smooth angular
polynomial factor (omega_1 plus/minus i omega_2)^j times a smooth
function of omega_3. There is no unresolved pole division in (M3).

In particular the even cubic pairs are concrete additional equations:
they cannot be dropped after solving the scalar or the (-1,3) pair.

# Lemma 5: the original scalar tail condition returns at cubic order

## statement

For the fixed path (IP) and the selected first and second jets, the scalar
m=1 outgoing part of s3 must have coefficients

    alpha_l=3r_l+6i s_l,  l>=2,                        (A3)

and Re alpha_1=3r_1 with Im alpha_1 free. Its existence as a smooth
outgoing scalar field down to r=a is equivalent to

    for every N>=0,
    sum_(l>=2)(1+l)^N |h_l(a)|
      *|y_l(a)g_(b,l)-y_l(b)g_(a,l)|/|Delta_l|<infinity.       (QTAIL)

The cubic (-1,3) pair alone is solved by t_-1=3z_-1 and t3=3z3.
The even cubic pairs remain to be solved separately. No conclusion
that (QTAIL) is true or false for the actual source is made here.

## proof

By (TINC), t1=-3J1+sum alpha_l h_l R_l. Since s_l is real,
Im J1=sum s_l j_l R_l. The last equation of (CUBIC) therefore reads
at both radii

    y_l Re alpha_l+j_l Im alpha_l
                   =3g_(i,l)+3s_l j_l
                   =3r_l y_l+6s_l j_l.                (SC3)

For l>=2 the determinant is Delta_l!=0, so (SC3) has the unique solution
(A3). At l=1, j1(a)=j1(b)=0 and the compatibility already assumed in
the inputs is simply multiplied by three. It fixes Re alpha_1=3r_1;
there is no division by the zero degree-one determinant.

The r_l trace is factorially decreasing. Because r_l and s_l are real,
|alpha_l|=(9r_l^2+36s_l^2)^(1/2). Hence the rapid weighted summability
of alpha_l h_l(a) is equivalent to that of s_l h_l(a), which is exactly
(QTAIL) by (G3). For this fixed azimuthal order, smoothness of spherical
traces is equivalent to rapid coefficient decay: necessity follows by
repeated integration by parts with the spherical Laplacian, using its
eigenvalue l(l+1) and the polynomial normalization of R_l; sufficiency
follows by termwise differentiation and polynomial derivative bounds.
The outgoing radial series of a rapid trace converges smoothly down to
a by the exterior Hankel estimates used in Lemma 2. This establishes
the asserted equivalence for the scalar block. It does not assert inward
extension of a merely rapid cubic trace, nor solution of the even blocks.

The noncentral odd equation in (CUBIC) is three times (G5), so the stated
choice t_-1=3z_-1, t3=3z3 proves that pair with genuine outgoing fields.

# Corollary: a further explicit path change repairs the odd cubic block

Replacing (IP) by

    I_hat,epsilon=I_epsilon+epsilon^3(1-epsilon)J       (IP2)

preserves I_hat,0=U0, I_hat,1=p and both its first and second derivatives
at zero, but changes the third derivative to +3J. One may then choose
T_odd=3Z, whose outgoing part is 3s2 and whose incoming part is exactly
3J. Indeed (CUBIC)'s three odd equations are then three times the
second-order equations. This changes the path again. This observation
alone leaves both even cubic pairs open. The next lemma uses the extra
all-degree inverse hypotheses to solve those pairs as well. No iteration
theorem or endpoint assertion follows from the odd-block observation.

# Lemma 6: a complete cubic jet on the explicitly changed path (IP2)

## statement

Under input hypothesis 4 as well as hypotheses 1--3, there is an outgoing
field E with azimuthal modes -2,0,2,4 such that

    T=3Z+E,
    s3=3s2+E,
    T=3J+s3                                             (NEW3)

and the real smooth height M given by (M3) satisfy the full third wall
equation on both seed spheres. The new scattered field s3 extends
smoothly through r=a. Set

    R_hat,(epsilon,i)=r_i+epsilon H_i+epsilon^2 K_i/2
                                             +epsilon^3 M_i/6,
    U_hat,app,epsilon=I_hat,epsilon+epsilon s1
                              +epsilon^2 s2/2+epsilon^3 s3/6
        =U0+epsilon W+epsilon^2 Z/2+epsilon^3 T/6-epsilon^4 J.    (APP3)

For sufficiently small |epsilon| the two walls are distinct, nested,
real smooth boundaries with connected exteriors, and for every m

    ||U_hat,app,epsilon(R_hat,(epsilon,i),omega)||_(C^m(S2))
                                   <=C_m |epsilon|^4.        (RES3)

This is a complete third jet and an actual approximate family for (IP2).
It is not a third jet for (IP), nor an exact nonzero-epsilon zero-wall pair.

## proof

The formulas (QC) depend only on the already constructed H,K,F,Z, so
their even parts are fixed before choosing T. Choose E's amplitudes to solve

    E4-conjugate(E_-2)=conjugate(Q_-2)-Q4,
    E2-conjugate(E0)=conjugate(Q0)-Q2.                   (EVEN3)

We check the input class for the two inverse statements rather than assume
it from smoothness. A factorial trace series in rho^m P_l^(m) has its
normalized amplitude entire in t and bounded by C exp(B|t|): the monomial
bound used in Lemma 2, followed by the factorial sum, proves this, absorbing
fixed polynomial factors in an enlarged B. This remains true for every
fixed radial derivative at a,b by the radial recurrence. Complex conjugation
on real t means conjugating Taylor coefficients, preserving that property.

The normalized height h/rho is entire of finite exponential type by (G1).
In (K), beta/rho^2 can be read from -conjugate(B3)/(A rho^3) using (G7),
so it too is an entire finite-exponential-type function; kappa has the same
property directly from its formula. Products and polynomial factors preserve
this property. The explicit list (QC) now shows that
conjugate(Q0)-Q2 is an entire finite-exponential-type function of t, while
[conjugate(Q_-2)-Q4]/rho^2 is such a function. In particular Q_-2 contains
rho^2 and Q4 contains rho^4; no division was made by a nonvanishing
assumption at the poles.

For clarity, these entire bounds imply the needed factorial coefficients.
If A(t) is entire of finite exponential type and m=0 or 2, take an m-fold
entire antiderivative B with the same property after enlarging constants.
Cauchy's estimate on a circle of radius l/max(1,T) bounds B^(l) on [-1,1]
by C K^l, using l!<=l^l. Rodrigues' formula and l integrations by parts
then give a Legendre coefficient bound C(2l+1)K^l/(2^l l!). Differentiating
the convergent Legendre series m times shows that the coefficients of
rho^m A(t) in rho^m P_l^(m) have a factorial bound. The possible integration
polynomial of degree below m disappears on differentiating.

Thus (EVEN3)'s second pair is in the m=0 inverse's input class and its
first pair is in the m=2 inverse's input class. Hypothesis 4 gives the
actual outgoing E with factorial traces. Lemma 2 extends E across r=a.
Its absence from odd azimuthal modes means (NEW3) retains the already
proved odd cubic equations. The even equations hold by (EVEN3), and
Lemma 4 proves smooth real polar division and hence the third height M.

As a useful algebraic check, the even-azimuthal part of this M is

    M_even=6K_even=6(K-2H).                            (MEVEN)

Indeed B_odd=3Z+6HF'=3[Z+2HF'], so from (G6)
B_odd/q=-3A(K-2H)-3j1''H^2. Substitute this in (M3), take the even
part, and use K_odd=2H: the three H^2/r contributions cancel. The remaining
terms are 6K_even. M has modes only -3,-2,-1,0,1,2,3.

The incidence in (APP3) is exactly (IP2), since its added polynomial has
coefficient -J at epsilon^4. All fields extend on a common annulus by
Lemma 2. The arguments of Lemma 3 therefore apply one order higher:
the zeroth through third derivatives of the trace vanish, and the fourth
derivative is bounded in every C^m. Taylor's integral remainder proves
(RES3). Compactness and the fixed sphere gap preserve admissibility and
distinctness for small |epsilon| just as before.

# Lemma 7: the next equation is fourth order with incoming derivative -24J

## statement

Fix precisely the changed path (IP2), the complete cubic jet in Lemma 6,
and use the derivative convention

    U_epsilon=U0+epsilon W+epsilon^2 Z/2+epsilon^3 T/6
                                         +epsilon^4 Y/24+o(epsilon^4),
    R_(epsilon,i)=r_i+epsilon H_i+epsilon^2 K_i/2+epsilon^3 M_i/6
                                         +epsilon^4 N_i/24+o(epsilon^4).

The incident derivative is I_hat''''(0)=-24J, so Y=-24J+s4 with s4
outgoing. At each wall define

    Q4star=4H T'+6K Z'+6H^2 Z''+4M F'
                                      +12HK F''+4H^3 F''',
    B4star=Y+Q4star.                                   (FOUR)

The next equation is smooth real division of B4star by q. More explicitly,
the necessary and sufficient fourth-height formula is

    N= -B4star/(Aq)+4M+12HK j1''/A+4H^3 j1'''/A
          -(4HM+3K^2)j1''/A-6H^2K j1'''/A-H^4 j1''''/A,       (HEIGHT4)

where all radial j1 derivatives are evaluated at the corresponding root,
and j1''''/A=4/r-40/r^3. In the forced modes -3 through 5 the complete
conditions are, with b_m the amplitudes of B4star,

    b5=conjugate(b_-3), b4=conjugate(b_-2),
    b3=conjugate(b_-1), b2=conjugate(b0), Im b1=0.       (PAIR4)

Each amplitude retains its standard smooth spherical factor. These
pairings enforce, respectively, the extra polar factors rho^5,rho^4,
rho^3,rho^2 in the lower partners. In particular no pole can be discarded
from the fourth-order problem.

## proof

Direct fourth differentiation of the boundary composition gives

    Y+4H T'+6K Z'+6H^2 Z''+4M W'+12HK W''+4H^3 W'''
       +(4HM+3K^2)j1''q+6H^2K j1'''q+H^4j1''''q+AqN=0.

Substituting W=F-U0 and isolating the real q multiples gives (FOUR)
and (HEIGHT4). Differentiating the radial ODE twice, or differentiating
the identity used for j1''' in (G0), gives j1''''/A=4/r-40/r^3 at a root.
The path (IP2) is
U0+epsilon(p-U0)+epsilon^2 J/2+epsilon^3 J/2-epsilon^4 J,
which proves the incoming derivative -24J without an unspecified path jet.

The support of H,K,Z,T,M in azimuthal modes, including (MEVEN), puts
Q4star in modes -3 through 5. Applying the same reality identity (PAIR)
gives (PAIR4). The upper partner's standard smooth factor gives precisely
the extra factor required in each lower partner; after division by rho
the quotient has orders -4 through 4 with their required rho^|order|
factors. This proves smooth pole removal if the full paired outgoing
equations can be solved. No fourth-order solvability is claimed here.

# Scoped theorem: second and third jets on two explicit incident paths

## statement

Under the explicit all-degree first-derivative, scalar-repair, and M13
factorial hypotheses stated above, the incident path (IP) admits the
real smooth second wall jet (G1),(K) on both seed spheres. The outgoing
first and second fields extend smoothly across the inner sphere and
produce the actual approximate family (APP), with residual (RES) in
every C^m(S2) norm. Any third jet extending these selected data along
this same fixed path must satisfy the complete equations (CUBIC),
including their polar divisibility conditions; in particular its scalar
outgoing coefficients are exactly (A3), so its scalar solvability is
equivalent to the original (QTAIL).

Under the additional all-degree pair inverse hypothesis 4, the explicitly
changed path (IP2) admits the complete real smooth cubic jet (NEW3),(M3)
and the actual approximate family (APP3), with boundary residual (RES3)
in every C^m norm. Any fourth jet along that same path must satisfy
(FOUR),(PAIR4), with Y=-24J+s4 and s4 outgoing. Existence of that fourth
jet is not part of this statement.

## proof

Apply Lemmas 1--3 for the second jet and actual approximate family, and
Lemmas 4--5 for the necessary cubic equations and scalar equivalence.
All factors of 2 and 6 refer to derivatives in the epsilon^2/2 and
epsilon^3/6 convention. The transformations to physical coordinates
only divide dimensionless radii and wall heights by the prescribed k;
the incident endpoint remains exp(i k x dot d) with coefficient one.

With the additional all-degree pair inverses in hypothesis 4, Lemma 6
establishes the separate complete cubic result (NEW3),(RES3) for (IP2).
Its next compatibility condition is the specific fourth equation in
Lemma 7, with the incoming term -24J fixed by that path.

# Scope, first unsupported arrow, and reproducibility

For the original fixed path (IP), Lemma 5 identifies its unresolved scalar
cubic condition exactly as (QTAIL). The continued route in Lemma 6 uses
the explicitly different path (IP2). Its one first unsupported arrow is:

    There exists a smooth outgoing s4 such that Y=-24J+s4 makes
    (Y+Q4star)/q smooth and real on both walls, as required by (PAIR4).

This is missing evidence, not a proved false assertion. The next required
work is fourth-order compatibility for the actual sources, including its
scalar tail and any low-degree equations. Even a positive answer would
still require higher compatibility, exact integration, and an endpoint
argument. Neither this selected path nor this selected jet is a
reduction of arbitrary original smooth obstacle pairs. Other choices of
first derivative, other second-order azimuthal sectors, other paths, or
other seeds have not been excluded. An exact local family with the
auxiliary incidence would still not settle the fixed-plane target until
the prescribed endpoint is reached with admissible distinct obstacles.

Reproduce the algebra by substituting (K) into (G6), expanding the
composition through degree three to obtain (CHAIN3), and multiplying
the finite azimuthal products in (Q3) to obtain (QC). All analytic
summations are controlled explicitly by (G8)--(G10). The root's source
and exact logs must be used for the separate M13 input; this file does
not duplicate or certify that finite computation. No executable was
produced by this helper and no verifier was run.

Two public theorem-retrieval calls were made for radial extension and
third boundary derivatives. Their returned results concerned different
equations or settings and are not dependencies. NIST DLMF sections
[10.49](https://dlmf.nist.gov/10.49) and
[10.51](https://dlmf.nist.gov/10.51) were consulted for normalization
background only; the used radial formulas are explicitly given locally.
No external paper theorem is imported by this file. Memory entries tagged
`helper_quadratic_geometry` preserve the assessment, equations, source
scope, and failed inference. The root controls final hashes and review.

Terminal verdict: CHECKPOINT.
