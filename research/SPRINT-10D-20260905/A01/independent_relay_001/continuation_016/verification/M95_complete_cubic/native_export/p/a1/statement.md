# M95: complete cubic wall jets and the precise fourth-order trace criterion

This is a scoped author candidate prepared for fresh independent verification.
It is not a verifier acceptance, a proof of the original inverse problem, or a
physical equal-data obstacle pair. Configured mathematical roles are
gpt-6-astra / ultra; effective backend identity is UNVERIFIED. No new Lean
claim is made. The original coefficient-one fixed k,d problem below is unchanged.

No standalone STATEMENT.md exists in the terminal native generation output.
This introductory statement is editorial. The original statement sections,
their complete local definitions, and original RESULT are reproduced below.
Every original proof file is also supplied in full, with separate byte-exact
copies and source bindings. The full current proof establishes its own inputs;
the following claims are not globally conditional on an unproved M13 inverse.

Fix k>0, d in S2, an orthonormal frame (e1,e2,d), r=k|x|,
t=x dot d/|x|, rho=sqrt(1-t²), q=rho exp(i phi), and p=exp(irt).
Let a<b be the first two positive zeros of j1, A_r=j1'(r),
U0=j1(r)q, h_l=j_l+i y_l, P_l(1)=1 and
R_l^(m)=rho^m P_l^(m), with no Condon sign.
A trace sequence is factorial if bounded by C K^l/l! for fixed constants;
it is rapid if every polynomially weighted absolute sum is finite.
Dimensionless radii and real wall heights are divided by k in physical space.
Only p at the explicitly retained endpoint is the original plane incidence.

The entire scope submitted for independent verification is as follows.

1. **Generic complete infinite inverses, m=0,1,2,3.**
For arbitrary two factorial source sequences in R_l^(m) at r=a,b,
there is exactly one outgoing amplitude pair of orders m+2 and -m
with rapid inner traces satisfying
z_(m+2)-conjugate(z_(-m))=S_r at both walls. The traces are factorial.
This includes every degree and the j=m,m+1 equations and all polar conditions.
The exact finite principal heads are m+2 through 129; inverse bounds are
strictly below 13, 4.184, 1.750 and 1.173 for blocks 02,13,24,35.
The analytic infinite perturbation bound, including both head-tail couplings,
is 10^5 E128<10^-100 with E_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].
The infinite reconstruction and factorial regularity are mathematical claims
requiring their full proof, separately from the finite certificate.
This is precisely PROOF Lemmas 1–3, for the stated paired sectors.

2. **Actual first field and quadratic sources.**
PROOF Lemma 4 applies m=0 to the exact plane coefficients and constructs
the selected forced 0,2 first derivative F=u+v exp(2i phi), W=F-U0,
with v=conjugate(u) on both walls. The real smooth height H satisfies
W=-A_r q H, including the poles. The actual quadratic sources g_r,S_r,
as defined there by radial differentiation before restriction, are factorial;
their normalized amplitudes are entire of finite exponential type.
The factorial fields converge with all spatial derivatives on every compact
annulus r>0 and satisfy the outgoing radiation condition.

3. **Exact scalar resonance, QTAIL equivalence and entire repair.**
For the actual g_r the degree-one compatibility is automatic by shell flux.
Every l>=2 determinant D_l=y_l(a)j_l(b)-y_l(b)j_l(a) is nonzero.
The real r_l,s_l of PROOF (RS) have factorial r_l h_l(a) and
|s_l|<=C K^l. Thus J=i sum_(l>=2) s_l j_l R_l^(1) exp(i phi)
is an entire Helmholtz field, and the repaired scalar second field has
an actual smooth outgoing scattered part. On the entirely outgoing scalar
equation, solvability down to r=a is equivalent to rapid s_l h_l(a),
called QTAIL. No truth or falsity of actual QTAIL is asserted.

4. **Actual full second real wall jet on I2.**
The actual M13 source in claim 2 has a unique factorial outgoing solution,
including its lowest two degrees; no additional M13 low-mode compatibility
is imposed. Along
I2(epsilon)=(1-epsilon)U0+epsilon p+epsilon²(1-epsilon)J/2,
the full second field is Z=J+s2, and the explicit real height K of GEOMETRY
Lemma 1 satisfies the complete second boundary equation at both spheres.
All pole quotients are removed. The actual polynomial approximate field and
two distinct nested smooth radial obstacles of GEOMETRY Lemma 3 have
C^s boundary residual O(epsilon³) for every nonnegative integer s.
Their connected exteriors and small-parameter admissibility are included.
The residual is not exact zero.

5. **The fixed I2 cubic equation and the return of QTAIL.**
For these selected first and second jets on the same fixed I2,
the complete third real wall equations are GEOMETRY (CUBIC),(M3),
including both even pairs and every polar factor.
The scalar outgoing cubic coefficients must be 3r_l+6i s_l for l>=2.
Its smooth exterior scalar solvability is equivalent to the old QTAIL;
the (-1,3) pair is three times the solved second-order pair.
This scalar statement alone does not solve the two even cubic pairs
or imply inward extension of an arbitrary rapid trace.

6. **Actual full cubic jet on the explicitly changed path I3.**
Set I3=I2+epsilon³(1-epsilon)J
=(1-epsilon)U0+epsilon p+epsilon²J/2+epsilon³J/2-epsilon⁴J.
It preserves I3(0)=U0 and I3(1)=p, and keeps the first two derivatives
at zero but changes the third derivative to +3J.
The generic m=0,2 inverses solve the even cubic pairs for the actual
factorial sources. With E in modes -2,0,2,4, the selected cubic field
T=3Z+E=3J+s3 and explicit real height M solve all third equations.
The equality M_even=6(K-2H) and the azimuthal support asserted in GEOMETRY
are included. Its actual approximate field and distinct nested admissible
radial graphs have residual O(epsilon⁴) in every C^s norm.
This is a complete cubic jet for I3, not a cubic jet for unchanged I2.

7. **Complete fourth boundary equations and actual resonance.**
Fix this I3 and the selected cubic jet, with derivative convention epsilon^n/n!.
The fourth incident derivative is -24J. The full source is
Q4=4HT'+6KZ'+6H²Z''+4MF'+12HKF''+4H³F'''.
The formula (HEIGHT4) and the full pair conditions in GEOMETRY Lemma 7
are included, including j1''''/A_r=4/r-40/r³ and all poles.
For the actual infinite source f_r=24 Im J1-Im(Q4)_1,
FOURTH_ORDER Lemma 1 asserts factorial coefficients and automatic
b² A_b f_(b,1)=a² A_a f_(a,1), by a moving-shell current-flux argument.
No fourth scalar inverse is assumed in that flux proof.

8. **All noncentral fourth pairs are actually solvable.**
For each m=0,1,2,3 the actual source
conjugate((Q4)_(-m))-(Q4)_(m+2) is in the factorial input class.
The unique paired outgoing solutions are supplied by claim 1 and include
all low equations and polar factors. These are unconditional statements
about the selected actual cubic jet, not assumptions that every fourth
equation has a solution.

9. **Exact fourth trace-jet equivalence, and its limit.**
There exists a smooth outgoing s4 on r>=a satisfying the full fourth
boundary Taylor equations with Y=-24J+s4 and real smooth fourth heights
if and only if, for every integer N>=0,
sum_(l>=2)(1+l)^N |h_l(a)|
 |y_l(a)f_(b,l)-y_l(b)f_(a,l)|/|D_l| is finite (QTAIL4).
This is an iff criterion, not a proof of QTAIL4 for the actual f.
It supplies smooth exterior trace coefficients only. Rapidity alone is
not asserted to give an inward Helmholtz extension, a nonlinear family,
or any eps=1 physical counterpair. Additional azimuthal sectors cannot
remove the necessity of the central projection.

10. **Diagnostics, archived assertions and exact original scope.**
Finite Decimal N=40,60 nonlinear diagnostics, and the older N100/120
tables, are explicit NONPREMISES. No finite large coefficient or small
residual proves an infinite nonsmoothness claim, QTAIL/QTAIL4, nonlinear
existence, or physical far-field equality. Historical all-mode sources
and their full proofs are supplied without importing M94 acceptance.
The new PROOF resolves the specific geometric input hypotheses internally;
historical statements that M13 was then open retain their historical scope.

The first open arrow on the selected continued path is actual QTAIL4.
Even its proof would leave inward extension where needed, higher compatibility,
nonlinear integration and continuation to epsilon=1 with distinct admissible
physical obstacles. Nothing here excludes other seeds, paths, homogeneous
directions, or arbitrary same-data pairs in the original full class.


# Exact original target (unchanged mathematical text)

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.



# Original definitions and full statement sections: PROOF.md

# All-degree coupled inversion and the full quadratic wall jet

RH_MODE=RETHLAS_ONLY. Native author continuation on Device A. Allowed history:
the original problem was read and assessed in MCP memory before the selected
matching references. One bounded gpt-6-astra/ultra helper produced the geometric
reconstruction and cubic continuation in GEOMETRY.md. Effective backend identity
is not independently verified. No controller verification is represented here.

The statements below concern the actual infinite quadratic sources of the
selected first derivative. Finite Decimal tables are not premises. The only
computational premises are exact integer interval inequalities in
`certify_blocks.py`, executed separately for blocks 02, 13, 24 and 35. The global
fixed-plane inverse problem is not resolved.

# Definitions

Use an orthonormal frame (e1,e2,d), dimensionless r=k|x|,
t=x·d/|x|, rho=sqrt(1-t²), and q=rho exp(i phi). Thus p=exp(irt)
is exactly the original coefficient-one plane wave, without changing k or d.
Physical radial displacements are dimensionless displacements divided by k.
Let a<b be the first two positive zeros of j1, and A_r=j1'(r), r=a,b.
The auxiliary entire seed U0=j1(r)q vanishes on both spheres; it is not p.

Define P_l by the Legendre recurrence and P_l(1)=1. Write

    R_l^(m)(t)=rho^m (d/dt)^m P_l(t), l>=m.

The superscript here is an order, with no Condon sign. Put R_l=R_l^(1),
T_l=R_l^(3). All coefficient conjugations below are taken at real t and r.
Entire continuation of a conjugate means conjugation of its Taylor coefficients.

The radial functions are fixed by

    j_l(r)=r^l sum_{v>=0}(-r²/2)^v/[v!(2l+2v+1)!!],
    y0=-cos(r)/r, y1=-cos(r)/r²-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

These solve the spherical radial Helmholtz equation. The three-term recurrence
and the l=0,1 values give

    h_l(r)=(-i)^(l+1)e^(ir)/r
            sum_{v=0}^l (l+v)!/[v!(l-v)!] (i/(2r))^v.       (H)

The Wronskian j_l y_l'-j_l' y_l=1/r² follows from the radial equation and
the l=0 normalization, propagated by the recurrence. Therefore h_l never
vanishes for positive real r. At a root of j1,

    A_r=j0(r)=cos(r) !=0, y1(r)=-1/(r² A_r), j1''(r)=-2A_r/r.

A sequence is factorial if |v_l|<=C K^l/l! for some finite C,K>0, and rapid
if sum_l(1+l)^M |v_l|<infinity for every integer M>=0. Factorial implies rapid.



# Lemma 1: estimates for every sufficiently large degree

## statement

For l>=1 and r>0, with B_l=(2l-1)!!,

    |h_l(r)|²=r^-2 sum_{v=0}^l
       (l+v)!/(l-v)! * (2v)!/[v!²(2r)^(2v)],              (HP)
    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r²/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r²/[2(2l+3)]).            (B)

Set q_j=h_j(b)/h_j(a), b_j=conjugate(q_j), delta_j=q_j-b_j,
d_j=b_(j+2)-b_j, and

    E_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].

For j>=128,

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |delta_j|/|q_j|<=4E_j,
    E_(j+1)/E_j=64/[(2j+1)(2j+3)]<1/1000.              (Btail)

Also |q_j|^-1<=C(b/a)^(j+1), with a fixed C, for all j.



# Lemma 2: four complete coupled operators

## statement

Fix m in {0,1,2,3}. Let S_a(t),S_b(t) have factorial coefficients S_(r,j)
in the basis R_j^(m), j>=m. There exists exactly one pair of outgoing
fields

    z_(m+2)=sum_{l>=m+2}e_l h_l R_l^(m+2),
    z_(-m)=sum_{l>=m}c_l h_l R_l^(m)

with rapid inner traces, satisfying at both r=a,b

    z_(m+2)-conjugate(z_(-m))=S_r.                       (Cm)

Both inner trace sequences e_l h_l(a) and c_l h_l(a) are factorial.
There is no extra low-degree compatibility for these four operators.
The assertion concerns these paired sectors, not the separate scalar m=1
phase equation.



# Lemma 3: exact computational premises and their meaning

## statement

The d_j for 0<=j<=131 are nonzero. The finite principal matrices of (Am)
for m=0,1,2,3 are invertible, with coefficient l1 sup inverse bounds less
than 13, 4.184, 1.750, and 1.173 respectively. All four therefore satisfy the
weaker common bound 10^6. The root isolations and 10^5 E128<10^-100 are
also exact computational conclusions.



# Lemma 4: reconstruction of the actual first derivative and its sources

## statement

There are factorial trace sequences c_l h_l(a), e_l h_l(a), e0=e1=0,
such that, for

    u=p+sum c_l h_l P_l, v=sum_{l>=2}e_l h_l R_l^(2),
    F=u+v exp(2i phi), W=F-U0,

one has v=conjugate(u) at both walls. These sequences are unique within
the forced 0,2 sector with rapid traces. With

    u=(1-t²)conjugate(E), v=(1-t²)E on each wall,
    h=-rho conjugate(E)/A_r,
    H=h exp(-i phi)+conjugate(h)exp(i phi),

the height H is real and smooth and W=-A_r q H at the walls. All these
fields extend smoothly across either base sphere, indeed to every compact
annulus with r>0. Their outgoing parts satisfy Sommerfeld radiation.

For U=partial_r u and V=partial_r v, differentiated before restricting
to the walls, the actual quadratic sources

    g_r=2 Im(vU+uV)/(A_r rho),
    S_r=2 conjugate(h)(conjugate(U)-V)                   (sources)

have factorial coefficients in R_l. The functions g_r/rho and S_r/rho
are entire functions of t of finite exponential type.



# Lemma 5: exact scalar resonance, tail criterion, and explicit entire repair

## statement

Expand the real scalar source g_r=sum_{l>=1}g_(r,l)R_l. It satisfies

    b² A_b g_(b,1)=a² A_a g_(a,1).                      (COMP)

For l>=2 put

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/D_l,
    s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/D_l.              (RS)

Every D_l is nonzero. The sequences r_l h_l(a) are factorial and
|s_l|<=C K^l. Define r1=-a² A_a g_(a,1), s1=0. The regular field

    J=i sum_{l>=2}s_l j_l(r)R_l(t)exp(i phi)             (J)

is entire on physical R³ and solves Helmholtz. Then

    Z1=J+sum_{l>=1}r_l h_l(r)R_l(t)exp(i phi)            (Z1)

satisfies Im(z1)=g at both walls and has a smooth outgoing scattered part.
For an entirely outgoing scalar second derivative, the necessary and
sufficient condition instead is

    sum_{l>=2}(1+l)^M |s_l h_l(a)|<infinity
                for every integer M>=0.               (QTAIL)

No assertion that the actual source satisfies or violates QTAIL is made.



# Proposition 6: the previously unclosed M13 is fully solvable

## statement

For the actual source S in Lemma 4, the equations

    -(j-1)(j-2)e_j^(2)h_j(r)
       +4(2j+1)sum_{l>=j+2, parity}e_l^(2)h_l(r)
       -conjugate(c_j^(2))conjugate(h_j(r))=S_(r,j),
       j>=1, r=a,b, e1^(2)=e2^(2)=0                   (M13)

have exactly one solution with rapid inner traces. These traces are
factorial; the corresponding fields z3 and z_minus1 are smooth outgoing
Helmholtz fields on r>0, in particular across both base spheres. There is
no independent degree-one or degree-two compatibility in M13.



# Original definitions and full statement sections: GEOMETRY.md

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



# Original definitions and full statement sections: FOURTH_ORDER.md

# The exact next scalar arrow on the fixed cubic-repaired path

RH_MODE=RETHLAS_ONLY. This is an author derivation using PROOF.md and
GEOMETRY.md, not a separate verifier result. It does not decide the source's
tail condition or assert nonlinear existence.

# Definitions

Fix precisely

    I3(eps)=(1-eps)U0+eps p+eps² J/2+eps³ J/2-eps⁴ J,

and the complete H,K,M,W,Z,T constructed in the two preceding proof files.
This path has coefficient-one p at eps=1. At either root sphere write

    Q4=4H T'+6K Z'+6H² Z''+4M F'+12HK F''+4H³ F'''.      (Q4)

An azimuthal subscript denotes the amplitude multiplying exp(i m phi),
and all primes are dimensionless radial derivatives taken before restriction.
Define the real scalar source

    f_r(t)=24 Im J1(r,t)-Im (Q4)_1(r,t)
          =sum_{l>=1} f_(r,l) R_l(t).                   (F4)

The original r_l,s_l,J are those in PROOF Lemma 5; do not confuse them
with the new fourth-order coefficients below. Put, for l>=2,

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    u_l=[f_(a,l)j_l(b)-f_(b,l)j_l(a)]/D_l,
    v_l=[y_l(a)f_(b,l)-y_l(b)f_(a,l)]/D_l.              (UV4)



# Lemma 1: the actual fourth source is factorial and its resonance is automatic

## statement

The coefficients f_(r,l) are factorial and

    b² A_b f_(b,1)=a² A_a f_(a,1).                     (COMP4)

The assertion concerns the actual infinite H,K,M,W,Z,T, not finite
approximations of their products.



# Lemma 2: every noncentral fourth-order pair is solvable

## statement

There are factorial-trace outgoing amplitudes z_-m,z_(m+2), for m=0,1,2,3,
satisfying the noncentral real-wall conditions for Y=-24J+s4:

    z_(m+2)-conjugate(z_-m)
                =conjugate((Q4)_(-m))-(Q4)_(m+2)       (C4m)

at both walls. They are unique in each paired sector with rapid traces.
All poles and low-degree equations in these paired blocks are included.



# Proposition 3: a single scalar criterion for the fourth trace jet

## statement

There is a smooth outgoing s4 on r>=a for which the fourth-order trace
equations and smooth real fourth heights of GEOMETRY Lemma 7 hold if
and only if

    sum_{l>=2}(1+l)^N |h_l(a)|
       *|y_l(a)f_(b,l)-y_l(b)f_(a,l)|/|D_l|<infinity
                      for every integer N>=0.          (QTAIL4)

This is an equivalence for the fourth boundary Taylor equations with
smooth exterior coefficients. It does not by itself give an inward
Helmholtz extension of a merely rapid fourth trace, a nonlinear family,
or an eps=1 physical obstacle pair.



# Full original author RESULT.md

# Native nonlinear continuation

Terminal verdict: **CHECKPOINT**.

The full original fixed-plane inverse obstacle problem remains unresolved.
This lane supplies author proofs and exact computational evidence for new
infinite-dimensional steps; independent controller verification is pending.

The actual coupled quadratic M13 system is solved in every degree, including
its low equations and polar conditions. Together with the explicitly entire
J correction, it gives a full real second wall jet. The proof uses a bounded
infinite inverse with a uniform tail estimate, not a finite harmonic match.

The nonlinear continuation was then carried further:

- On I2=(1-eps)U0+eps p+eps²(1-eps)J/2, the cubic scalar outgoing
  coefficients must be 3r_l+6i s_l. Thus the old QTAIL returns exactly.
- On the further explicit path I3=I2+eps³(1-eps)J, a complete real cubic
  wall jet exists. Both paths have precisely p=exp(ik x·d) at eps=1.
  The constructed common Helmholtz field has an O(eps⁴) boundary residual
  in every C^m norm on actual admissible small deformations. That residual
  does not make it a physical sound-soft solution.
- For fixed I3 and this selected cubic jet, every noncentral fourth-order
  block is solved. The scalar degree-one compatibility is automatic by
  the current identity on the actual moving shell. The full smooth
  exterior fourth trace-jet equations reduce to one exact scalar tail
  criterion, QTAIL4, for their actual infinite source.

The one active first open arrow is:

> The actual fourth source f_r=24 Im J1−Im(Q4)_1 on fixed I3 satisfies QTAIL4.

Here Q4=4H T'+6K Z'+6H² Z''+4M F'+12HK F''+4H³ F''', and QTAIL4 is
the rapidity of

    h_l(a) [y_l(a) f_(b,l)-y_l(b) f_(a,l)] /
           [y_l(a)j_l(b)-y_l(b)j_l(a)], l>=2.

This is missing evidence, not a false-claim finding. Neither QTAIL4 nor
the old actual QTAIL was decided. Even a fourth trace jet would leave
inward extension where needed, exact nonlinear integration, and continuation
to admissible distinct obstacles at eps=1 to be established.

Exact integer interval executions certify principal inverse bounds below
13, 4.184, 1.750 and 1.173 for M02, M13, M24 and M35, respectively.
The analytic unsampled tail has operator bound below 10^-100, so the safe
finite inverse bound 10^6 yields a Neumann product below 10^-94. The
factorial actual-source estimates and reconstruction from infinity are
separate proof steps. Rounded N40/N60 computations reproduce the selected
first derivative and compute actual finite quadratic sources and M13 traces;
they are labelled diagnostic throughout.

Read `blueprint.md` for the assembled proof packet and original complete
target, `PROOF.md` for coupled inverses and quadratic sources, `GEOMETRY.md`
for real heights and cubic equations, and `FOURTH_ORDER.md` for the exact
next scalar criterion. `RESUME.md` contains reproducible commands and the
frozen continuation input. `CHECKSUMS.sha256` binds the artifacts.

RH_MODE=RETHLAS_ONLY; history visibility=original first, matching selected
A references second, then public primary sources and this lane only. One
bounded gpt-6-astra/ultra geometry helper was used. Effective backend identity
is unverified. No B, Git, Goal, shared configuration, service, runtime or
package changes were made. No duplicate verifier was called and no
`blueprint_verified.md` or fabricated verification JSON was produced.
