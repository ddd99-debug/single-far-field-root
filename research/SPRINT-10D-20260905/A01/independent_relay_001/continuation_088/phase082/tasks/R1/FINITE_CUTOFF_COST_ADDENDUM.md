# Data-specific real wall-control cost at the radial physical seed

AUTHOR_RESEARCH, independently unverified. RH_MODE=RETHLAS_ONLY. This new addendum preserves the preceding R1 interface packet unchanged. It answers the root's reallocation to a quantitative finite-cutoff calculation. No original uniqueness theorem or original-plane same-data counterpair is claimed.

## 1. Exact selected statement

Fix k>0, d∈S², an integer m≥1, a real amplitude A>0 and 0<x<1. Put a=x/k, b=(x+mπ)/k, y=kb and

    I0(X)=A j0(k|X|),
    U0(r)=A exp(−ix) sin(kr−x)/(kr),
    I_t=(1−t)I0+t p_d,     p_d(X)=exp(ik X·d).

U0 is the actual common total field of the two sound-soft balls B_a and B_b under I0. Consider arbitrary real smooth normal velocities h_a,h_b of both walls and the actual first total-field variations v_a,v_b for this incident family. Let N be an integer. Assume only that their scattered far-field derivatives have equal spherical-harmonic projections in every degree 0≤ℓ≤N. This is a finite first-order equality; it is not an equality of the original measured full data.

For each ℓ≤N satisfying ℓ(ℓ+1)>y², let η_(a,ℓ) be the coefficient of P_ℓ(θ·d) in the rotational average of h_a about d. Then

    η_(a,ℓ)=−a(2ℓ+1)/A [cos(x+ℓπ/2)j_ℓ(x)
                                      +sin(x+ℓπ/2)y_ℓ(x)].       (1.1)

Choose one fixed parity P such that |sin(x+ℓπ/2)|≥1/√2 for all ℓ in P. Such a parity exists because its two squared values are sin²x and cos²x. For every ℓ in P with 2≤ℓ≤N and ℓ(ℓ+1)>y²,

    |η_(a,ℓ)| ≥ a(2ℓ+1)(2ℓ−1)!!/(8A x^(ℓ+1)).                 (1.2)

With the unit-sphere pullback Sobolev norm defined by

    ||h||_(H^s(S²))²=Σ_(ℓ,r)(1+ℓ(ℓ+1))^s |<h,Y_(ℓ,r)>|²,

for any real s≥0,

    ||h_a||_(H^s(S²))² ≥ π/(16 A² k²)
      ·Σ_(ℓ∈P, ℓ≤N, ℓ≥2, ℓ(ℓ+1)>y²)
         (2ℓ+1)(1+ℓ(ℓ+1))^s [(2ℓ−1)!!]²/x^(2ℓ).              (1.3)

In the C088 seed A=√(4π), the coefficient is 1/(64k²). A single surviving degree gives

    ||h_a||_(H^s(S²)) ≥ sqrt(2ℓ+1)(1+ℓ(ℓ+1))^(s/2)
                          ·(2ℓ−1)!!/(8k x^ℓ).                 (1.4)

All shell Dirichlet resonances are retained exactly. They are described by the two-by-two endpoint matrix in section4 and cannot cancel a nonresonant high-degree term in (1.3). For every finite N the projected first-order matching condition is attainable by some pair of real smooth finite-harmonic velocities; therefore this cost statement is not vacuous.

## 2. Actual seed, shape derivative and dependencies

The identity

    U0=I0−A exp(−ix)sin(x) exp(ikr)/(kr)

proves that its scattered part is outgoing. U0 vanishes at both a and b. Exterior Dirichlet uniqueness therefore identifies it with the actual total field for each ball. Its whole physical normal derivatives are

    q_a=A exp(−ix)/a,
    q_b=A exp(−ix)(−1)^m/b.                                  (2.1)

The original fixed k,d and coefficient-one p_d appear in the incident derivative p_d−I0. The incident seed I0 is explicitly auxiliary; the geometry is not substituted for the arbitrary original pair.

The shape derivative theorem used here has the following precise scope. For a bounded connected C² sound-soft obstacle in dimension two or three, fixed k>0 and plane incidence, and a real C² boundary deformation vector field H, the derivative of its far field is the far field of the outgoing solution w of (Δ+k²)w=0 in the reference exterior with w=−(H·ν)∂νU on the complete reference wall. The field difference quotients converge on fixed compact exterior subsets; the following remarks give the corresponding Frechet formulation. Source: Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems9 (1993),81–96, DOI10.1088/0266-5611/9/1/005; paper_id=Kirsch1993DomainDerivative; theorem_id=Theorem2.1 and following Remarks(a),(b); no arXiv id. R1 read the complete extracted Section2 proof at `../R4/downloads/Kirsch_1993.txt`, lines95–394, including the real deformation convention and pullback of the fixed truncated exterior variational problem. The geometry here consists of smooth connected balls, so the theorem's exact hypotheses hold.

Integrating that result against the smooth constant angular density gives the radial Herglotz seed. Boundedness of the reference exterior response and the compact angular parameter justify the integration. Changing incidence adds its actual linear response. Thus the actual total variations satisfy

    v_j=p_d−I0+s'_j,       v_j|_(r_j)=−h_j q_j,                (2.2)

where only s'_j is outgoing. This is a consequence of the real physical wall deformation; no arbitrary complex boundary load is introduced. The relevant exterior foundations and normalized expansions also appear with complete proofs in staged C087 REQ3 AppendixA, already read by R1.

The elementary spherical recurrence used below is f_(ℓ+1)=(2ℓ+1)f_ℓ/z−f_(ℓ−1), for f=j or y and ℓ≥1. It follows from the radial equation and the initial functions j0=sin z/z, y0=−cos z/z, j1=sin z/z²−cos z/z, y1=−cos z/z²−sin z/z. These formulas and their recurrence can equivalently be obtained by differentiating the radial equation's raising operator; NIST DLMF10.51.1 records the same identity. The integral representation used in section5 is derived there from Rodrigues and agrees with DLMF10.54.1. These official sources were checked; the needed estimates are proved here, not imported as asymptotic black boxes.

## 3. Why finite data matching forces the stated actual mode

Average the two variations and the two real velocities around the axis d. Averaging preserves both reference balls, the actual radial q constants, outgoingness, and equality of their selected far-field harmonics. It is an orthogonal projection in every displayed Sobolev norm and imposes no symmetry restriction on the original velocities.

Use the complete plane expansion

    p_d(rθ)=Σ_(ℓ≥0)(2ℓ+1)i^ℓ j_ℓ(kr)P_ℓ(θ·d).

This follows by projecting exp(ikrμ) against P_ℓ and using Rodrigues integration by parts; no truncated replacement of the actual incidence is made. The subtraction −I0 changes only ℓ=0.

For 1≤ℓ≤N, equality of the two far-field coefficients implies equality of their outgoing Hankel coefficients, because the nonzero outgoing multiplier is (−i)^(ℓ+1)/k. Denote this common coefficient by t_ℓ. The genuine reference first-variation coefficient is therefore

    v_ℓ(r)=(2ℓ+1)i^ℓ j_ℓ(kr)+t_ℓ h_ℓ^(1)(kr),              (3.1)

with the same expression on both walls. Put C_ℓ=(2ℓ+1)exp(ix)i^ℓ and T_ℓ=exp(ix)t_ℓ. Since h_ℓ^(1)=j_ℓ+i y_ℓ,

    Im(exp(ix)v_ℓ)=(Im C_ℓ+Im T_ℓ)j_ℓ+Re T_ℓ y_ℓ.         (3.2)

The reality of BOTH normal velocities, together with (2.1)–(2.2), makes (3.2) zero at both a and b. For ℓ(ℓ+1)>y² it is identically zero: a nonzero radial Dirichlet solution R on [a,b] would obey

    ∫[r²|R'|²+ℓ(ℓ+1)|R|²]dr
        =k²∫r²|R|²dr ≤y²∫|R|²dr,

which is impossible. Independence of j_ℓ,y_ℓ then forces

    Re T_ℓ=0,     Im T_ℓ=−Im C_ℓ,
    t_ℓ=−i exp(−ix)(2ℓ+1)sin(x+ℓπ/2).                     (3.3)

Substitution into (3.1) gives the REAL normalized coefficient

    exp(ix)v_ℓ(r)=(2ℓ+1)[cos(x+ℓπ/2)j_ℓ(kr)
                                      +sin(x+ℓπ/2)y_ℓ(kr)].

At r=a, division by exp(ix)q_a=A/a gives exactly (1.1). At r=b the corresponding real velocity coefficient is

    η_(b,ℓ)=−(−1)^m b(2ℓ+1)/A
                      ·[cos(x+ℓπ/2)j_ℓ(y)+sin(x+ℓπ/2)y_ℓ(y)].

There is no independent complex choice of q or boundary load in either formula.

## 4. Exact retention of every resonant degree

In any fixed REAL spherical-harmonic basis, let α_(ℓ,r) be the incident derivative's coefficient multiplying j_ℓ, C=exp(ix)α and T=exp(ix)t. In degree zero α includes the subtraction of I0. Set z=Im C+Im T and u=Re T. The exact condition on the imaginary normalized field is

    M_ℓ (z,u)^T=0,
    M_ℓ=[[j_ℓ(x),y_ℓ(x)],[j_ℓ(y),y_ℓ(y)]].                 (4.1)

No row of this matrix is zero, because the real Wronskian j_ℓ y'_ℓ−j'_ℓ y_ℓ=1/z² forbids simultaneous zeros. If det M_ℓ≠0, then z=u=0 and (3.3) follows. If det M_ℓ=0, select any nonzero real vector (J_ℓ,Y_ℓ) in its one-dimensional kernel. Every solution is

    T=−i Im C+τ_(ℓ,r)(Y_ℓ+iJ_ℓ),     τ_(ℓ,r) real.         (4.2)

Its REAL normalized wall coefficient is

    Re C·j_ℓ+Im C·y_ℓ+τ_(ℓ,r)(Y_ℓ j_ℓ−J_ℓ y_ℓ).          (4.3)

The corresponding imaginary part is τ_(ℓ,r)(J_ℓ j_ℓ+Y_ℓ y_ℓ), the genuine radial Dirichlet eigenfunction. Each of the 2ℓ+1 real angular modes has its own real parameter. Equations(4.1)–(4.3) retain the FULL shell E, including all nonradial resonances. The energy argument only says that resonances cannot occur when ℓ(ℓ+1)>y². Orthogonality of distinct degrees prevents the retained low-mode parameters from reducing the high-degree lower bound.

For R4's explicit high-E seed, take

    L0=2π, s0=(−15+sqrt(40L0²−375))/4,
    x=(−L0+sqrt(L0²+4s0))/2, y=x+L0.

Since 3<π<22/7 and π²<10, 0<s0<5, and x(x+L0)=s0 gives 0<x<5/6<1. Thus y<299/42 and y²<56; every degree ℓ≥7 is nonresonant. The shell has at least the radial and all degree-three modes: with P(z)=z³+6iz²−15z−15i and h3(z)=exp(iz)P(z)/z⁴,

    Im(P(y)conjugate(P(x)))
      =−(y−x)[6(xy)²+45xy+225−15(y−x)²]=0

because xy=s0 and 2s0²+15s0+75−5L0²=0. Since exp(i(y−x))=1, the degree-three Dirichlet determinant vanishes. The Wronskian makes its radial eigenfunction nonzero, giving all seven independent degree-three modes in addition to the radial one. Other low-degree resonances, if any, are also retained; no exhaustion statement is made.

## 5. An explicit factorial lower bound, proved without asymptotic error

Let 0<x<1, and define

    T_ℓ=x^(ℓ+1)(−y_ℓ(x))/(2ℓ−1)!!,

with (−1)!!=1. The initial functions give T0=cos x and T1=cos x+x sin x. The recurrence gives

    T_(ℓ+1)=T_ℓ−x² T_(ℓ−1)/[(2ℓ−1)(2ℓ+1)],   ℓ≥1.        (5.1)

We prove by strong induction that 0<T_ℓ≤T1 for all ℓ and T_ℓ≥T1/2 for ℓ≥1. The first two terms are positive and T0≤T1. If the assertion holds through ℓ, telescope (5.1):

    T_(ℓ+1)=T1−x² Σ_(j=1)^ℓ T_(j−1)/[(2j−1)(2j+1)]
       ≥T1[1−x² Σ_(j=1)^ℓ 1/((2j−1)(2j+1))]
       >T1(1−x²/2)>T1/2.

The sum is (1−1/(2ℓ+1))/2<1/2. Positivity of the subtracted term in (5.1) also gives T_(ℓ+1)≤T_ℓ≤T1, closing the induction. Since cos x≥1−x²/2>1/2, this proves the explicit uniform bound

    −y_ℓ(x)≥(2ℓ−1)!!/(4x^(ℓ+1))  for all ℓ≥0.             (5.2)

Next, Rodrigues integration by parts gives

    j_ℓ(x)=x^ℓ/(2^(ℓ+1)ℓ!) ∫_(-1)^1 exp(ixt)(1−t²)^ℓ dt.

Taking absolute values and evaluating the elementary beta integral (or integrating it recursively) yields

    |j_ℓ(x)|≤x^ℓ/(2ℓ+1)!!.                                (5.3)

For a surviving parity put φ=x+ℓπ/2, so |sinφ|≥1/√2. For ℓ≥2, set D_ℓ=(2ℓ−1)!!/x^(ℓ+1). Then (5.2)–(5.3) imply

    |cosφ j_ℓ(x)+sinφ y_ℓ(x)|
      ≥[1/(4√2)−x^(2ℓ+1)/((2ℓ+1)!!(2ℓ−1)!!)]D_ℓ
      ≥[1/(4√2)−1/45]D_ℓ
      ≥D_ℓ/8.                                             (5.4)

For the last inequality one may use √2<3/2, giving 1/(4√2)−1/45>1/6−1/45=13/90>1/8. This controls the actual real cancellation between the regular and Neumann parts. It is not just a magnitude bound on one term. Equation(1.2) follows from (1.1).

## 6. Sobolev cost and a cutoff-only lower bound

The Legendre norm is ∫S²|P_ℓ(θ·d)|²dθ=4π/(2ℓ+1). Orthogonality, and contractivity of rotational averaging, therefore give

    ||h_a||_(H^s(S²))²≥Σ_(selected ℓ)
          4π/(2ℓ+1)(1+ℓ(ℓ+1))^s |η_(a,ℓ)|².

Substituting (1.2) and a=x/k proves (1.3). For the exact R4 high-E seed and A=√(4π), N≥8 ensures that the largest surviving parity degree ℓ_N≤N obeys ℓ_N≥N−1≥7. Hence

    ||h_a||_(H^s(S²))≥sqrt(2ℓ_N+1)(1+ℓ_N(ℓ_N+1))^(s/2)
                           ·(2ℓ_N−1)!!/(8k x^(ℓ_N)).       (6.1)

In particular, a simple completely x-independent version is

    k||h_a||_(L²(S²))≥sqrt(2N−1)(2N−3)!!/8,   N≥8.         (6.2)

This lower bound uses only x<1 and ℓ_N≥N−1. It is weaker than (6.1), but convenient for exact finite-cutoff cost comparisons. Factorial divergence follows already from (2ℓ−1)!!≥ℓ!≥(ℓ/e)^ℓ, the latter inequality following by integrating log t between1 andℓ. The bound is data-specific: the forced factor (2ℓ+1)i^ℓ is precisely the original coefficient-one plane's angular coefficient.

Physical surface L² norms can be recovered by ||h_a||_(L²(Γa))=a||h_a||_(L²(S²)). The displayed norms are pullbacks to the fixed unit sphere, the usual graph-coordinate convention; no unnoticed area factor is suppressed.

## 7. Finite-cutoff feasibility with actual real velocities

The lower bound is not a disguised impossibility claim for finite N. For each degree ℓ≤N and each real angular basis vector, let C=exp(ix)α be its actual incident derivative coefficient. Choose T=−i Im C, including the resonant degrees (this is τ=0 in (4.2)). The normalized total coefficient is then the real radial combination Re C·j_ℓ+Im C·y_ℓ on both walls. Define real wall coefficients by dividing its negative by exp(ix)q_a=A/a and exp(ix)q_b=(−1)^m A/b. Use these finitely many coefficients and zero velocities in degrees above N. This produces actual real smooth wall velocities.

Solve the two genuine reference exterior first-variation problems (2.2). On a sphere each degree decouples. For ℓ≤N, the chosen outgoing coefficient satisfies its exact physical boundary value, so exterior uniqueness in that mode identifies it with the actual solution. Therefore both actual far-field derivatives agree through degree N. Degrees above N are the actual zero-wall-velocity responses to the full incident derivative; they have not been deleted or replaced by zero incident data.

For each fixed N the real radial graphs r_j+t h_j(θ) are complete C-infinity embedded spheres for all sufficiently small positive t, with positive radii and a positive gap. For example t·max(||h_a||∞,||h_b||∞)<min(a/2,(b−a)/4) suffices for positivity and nesting. These graph obstacles are bounded and have connected exteriors. This establishes legal local graph realizability of the finite tangent data, not exact nonlinear equality of even the finite measured projections for t>0.

## 8. Nonlinear interpretation and first remaining arrow

The calculation proves that exact matching of progressively more actual plane-wave derivative modes has no uniformly bounded real inner-wall control in any of the displayed Sobolev norms. All allowed resonant parameters and all nonaxisymmetric velocity components remain available, but cannot cancel this cost. If one insists on a fixed small graph-displacement budget for the straight first-order step t h_j, then t must shrink at least inversely with its actual control norm. For instance L²≤sqrt(4π)L∞ and (6.2) force a corresponding small scale for remaining within a prescribed C0 graph neighborhood.

For every fixed N, however, some positive legal step exists. There is no uniform nonlinear remainder estimate as N grows in this proof. Finite first-order agreement is not finite exact agreement, and neither is full far-field agreement. The bound does not exclude nondifferentiable, non-Lipschitz, higher-order-flat, or remote paths, nor a distinct original pair unrelated to this seed. It supplies no compactness theorem and no convergence to an admissible final geometry.

First unproved arrow for a construction based on this seed: obtain an exact nonlinear same-data continuation toward the coefficient-one plane with controlled admissible geometry despite the divergent real first-order correction cost, or prove a static obstruction that does not assume such a differentiable continuation. No such arrow is closed here.

## 9. Reproduction and evidence grade

Reproduce (3.3) from the two real wall conditions; retain the entire kernel of (4.1); check the elementary positive recurrence argument and Rodrigues bound; then project the real velocity onto the actual plane's zonal harmonics. `finite_cost_exact_checks.py` and its saved output contain exact rational checks of the telescoping coefficients and the squared cutoff lower bound, not a floating scattering solve. No solver, external paid model, installation, verifier or formalization was used. The theorem-search raw return is saved beside this addendum and supplied no imported result.

Terminal verdict for this bounded addendum: CHECKPOINT.
