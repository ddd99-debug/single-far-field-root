# A genuinely complex spherical base admits the full plane-wave first-order direction

Complete author candidate, including a finite Arb certificate and an analytic
infinite-tail proof. No native verifier was called by this author.
This is a statement about first derivatives, not an exact nonlinear equal-data
family and not a counterexample to single-plane inverse-obstacle uniqueness.

## 1. Exact statement

First set k=1 and d=e_z. Let a and b be the unique roots of
sin r−r cos r in, respectively,

    4493/1000 < a < 4494/1000,
    7725/1000 < b < 7726/1000.                 (1.1)

The root isolation and uniqueness are included in the certificate below.
They are positive simple zeros of j_1. Write

    Ψ(θ)=θ_x+iθ_y,  U_0(x)=j_1(r)Ψ(θ).

This is the entire Herglotz incident field with density
(ω_x+iω_y)/(4πi) on S². Its scattered field for either ball B_a or B_b
is exactly zero, since U_0 vanishes on both complete spheres.
Set κ_R=j_1'(R), R=a,b; these are nonzero real numbers.

**Theorem C.** There exist real analytic, real-valued normal velocities
f_a,f_b on S² such that, for the actual obstacles

    D_ε={rθ:0≤r<a+εf_a(θ)},
    H_ε={rθ:0≤r<b+εf_b(θ)}

and the common incident field

    v_ε=(1−ε)U_0+ε exp(ix_z),                 (1.2)

the two physical scattered far fields have equal derivatives at ε=0.
In particular their difference is o(ε) in the usual smooth far-field
topology. For sufficiently small real ε the obstacles are smooth,
bounded, strictly nested and have connected exteriors.

The velocities are valid at both polar zeros of Ψ, with no division
singularity; in fact f_a=f_b=0 at those poles. All angular degrees in the
incident plane and outgoing correction are included.

For any prescribed k>0 and d∈S², rotation and x↦kx give the same theorem
with radii a/k,b/k and physical velocities f_a/k,f_b/k. The coefficient
of the plane at the target endpoint ε=1 is one. **No continuation to
ε=1, and no exact far-field equality for ε≠0, is proved.**

## 2. The exact first-order physical boundary problem

For real normal speed f_R, the Eulerian derivative of the physical total
field obeys the complete Dirichlet equation

    W(Rθ)=−κ_R f_R(θ)Ψ(θ).                   (2.1)

For the incident path (1.2) it must have the form

    W=exp(ix_z)+V−U_0,

where V is outgoing and homogeneous Helmholtz outside B_a. If a common
V satisfies (2.1) on both spheres, uniqueness of the exterior Dirichlet
problem identifies V with both physical scattered-field derivatives.
Their full far-field derivatives therefore agree.

This characterization is the sound-soft domain derivative: differentiating
U_ε((R+εf_R)θ)=0 gives (2.1). The physical differentiability and outgoing
property follow from the fixed-domain variational proof of Kirsch,
Theorem 2.1, with the linear incident perturbation added. Smooth
Herglotz incident data are obtained by integration of the same formula.
The paper treats real C² deformations in dimension three; the analytic
velocities constructed here satisfy that requirement.
[Primary full text, pp. 83–87](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Since U_0=0 on both spheres, we first construct

    W_p=exp(ix_z)+V

with the boundary values in (2.1). Then W=W_p−U_0 has exactly those same
boundary values and the correct incident derivative for (1.2).

## 3. A complete smooth azimuthal ansatz

Put t=θ_z=cos θ and let φ be azimuth away from the poles. Define

    Q_l(t)=(1−t²)P_l''(t), l≥2.

Then Q_l(t)e^(2iφ) is the smooth spherical harmonic of degree l and
azimuthal order two, in an unnormalized convention. We seek

    V(r,θ)=Σ_(l≥0) X_l [h_l(r)/h_l(a)] P_l(t)
           +e^(2iφ) Σ_(l≥2) Y_l [h_l(r)/h_l(a)] Q_l(t),       (3.1)

where h_l=j_l+i y_l is outgoing. Convergence with every derivative will
be proved, not assumed. No other azimuthal sectors are required.

For a function W_p=W_0(t)+e^(2iφ)W_2(t), the identity

    W_0(t)=conjugate(W_2(t))                 (3.2)

at a sphere is sufficient for the real-phase boundary condition. We
will also establish the required polar vanishing, rather than infer
smoothness from (3.2) alone.

Let B be the infinite triangular coefficient matrix in the identity

    Q_l=−l(l−1)P_l
          +2Σ_(0≤j<l, j≡l mod 2)(2j+1)P_j.                (3.3)

Thus

    (BY)_j=−j(j−1)Y_j
              +2(2j+1)Σ_(l>j, l≡j mod 2)Y_l,             (3.4)

with Y_0=Y_1=0. Identity (3.3) follows from the Legendre differential
equation and the telescoping derivative identity
P_l'=Σ_(j<l, l−j odd)(2j+1)P_j. The latter follows by telescoping
P'_(j+1)−P'_(j−1)=(2j+1)P_j; inserting
tP_j=((j+1)P_(j+1)+jP_(j−1))/(2j+1) proves (3.3), including its
top coefficient. Hence this angular multiplication identity is valid
at all degrees, not merely at the tested truncations.

Use

    p_l(R)=(2l+1)i^l j_l(R),
    d_l(R)=conjugate(p_l(R))=(2l+1)(−i)^l j_l(R),
    τ_l=h_l(b)/h_l(a).

The incident plane has coefficients p_l(R). At r=a, (3.2) is achieved
exactly by

    X_l=conjugate((BY)_l)−p_l(a).            (3.5)

The same condition at r=b is then equivalent to the infinite system

    [B diag(τ)−diag(conjugate(τ)) B]Y
          =d(b)−diag(conjugate(τ))d(a).     (3.6)

These are complex equations for Y; the real shape velocities will be
recovered from the resulting full boundary traces.

## 4. Exact reduction to a tridiagonal infinite operator

Set

    δ_j=τ_j−conjugate(τ_j),
    d_j^*=j(j−1)/(2(2j+1)),
    R_j=[d_j(b)−conjugate(τ_j)d_j(a)]/[2(2j+1)].

The symbol d_j^* is a real scalar and is distinct from the incident
coefficient d_j(R).

Introduce tail sums and their inverse relation

    S_j=Σ_(l≥j, l≡j mod 2)Y_l,  j≥2,
    Y_j=S_j−S_(j+2).                         (4.1)

For j≥2 put

    e_j=τ_j−conjugate(τ_(j−2)),
    q_j=(R_(j−2)−R_j)/e_j.                  (4.2)

Every e_j is nonzero, by the finite certificate for j≤129 and the
analytic estimate below for j≥128.

Define H on the sequences indexed by j≥2, with two parity blocks, by

    (HS)_j =
      [1+d_j^*δ_j/e_j+d_(j−2)^*δ_(j−2)/e_j]S_j
      −[d_(j−2)^*δ_(j−2)/e_j]S_(j−2)
      −[(1+d_j^*)δ_j/e_j]S_(j+2).           (4.3)

The term with S_0 or S_1 is absent because d_0^*=d_1^*=0. We solve

    HS=q.                                   (4.4)

Here is an algebraic verification of the reduction. Divide row j of
(3.6) by 2(2j+1), and denote its residual by

    L_j=Σ_(l>j, l≡j mod 2)(τ_l−conjugate(τ_j))Y_l
             −d_j^*δ_jY_j−R_j.

Substituting (4.1) directly gives

    L_(j−2)−L_j=e_j(HS)_j−(R_(j−2)−R_j).   (4.5)

Thus (4.4), together with L_j→0, implies every row of (3.6), including
rows zero and one. The decay proving this limit is supplied below.
No low-degree boundary equations are discarded.

## 5. Uniform all-order Hankel estimates

For real z>0 let D_l=(2l−1)!! and E_l=(2l+1)!!. We use

    D_l z^(−l−1) ≤ |h_l(z)|
          ≤ D_l z^(−l−1) exp(z²/(l+1)).     (5.1)

For completeness, the exact positive-coefficient identity is

    |h_l(z)|²=Σ_(m=0)^l
      [(2m)!(l+m)!/(2^(2m)(m!)²(l−m)!)] z^(−2m−2).         (5.2)

It is the elementary spherical-function identity in NIST DLMF
10.49.17–18. The m=l summand is D_l²z^(−2l−2).
After dividing by that leading summand and writing p=l−m, successive
positive terms have ratio

    2(l−p+1)z² /
      [p(2l−2p+1)(2l−p+1)] ≤ 2z²/[p(l+1)].

Their sum lies between 1 and exp(2z²/(l+1)), proving (5.1).
[Exact primary identity](https://dlmf.nist.gov/10.49.E18).

We also use

    |j_l(z)|≤z^l/E_l  for real z>0.          (5.3)

Indeed the integral

    j_l(z)=z^l/(2^(l+1)l!) ∫_(-1)^1 exp(izs)(1−s²)^l ds

is obtained by expanding the exponential and evaluating the elementary
beta integrals. The absolute value of the exponential is one, and the
integral of the weight gives (5.3). This argument also establishes that
the bound holds at every order.

Put q=a/b, so 0<q<3/5, and

    H_l^*=8^(2l+1)/(D_l E_l).                (5.4)

This H_l^* is a scalar bound, not the operator H. Since 4<a<5 and
7<b<8, (5.1) gives, for j≥128,

    |τ_j|/|τ_(j−2)|
      ≤q² exp(64/(j+1)+25/(j−1)) <3/4.

The last inequality follows at j=128 and improves thereafter; the
certificate verifies its strict numerical constant with Arb. Also
exp(−25/127)>4/5. It follows that

    |e_j|≥|τ_(j−2)|−|τ_j| > q^(j−1)/5.      (5.5)

For l≥126, using h=j+iy and real j,y,

    |δ_l|=2|Im(h_l(b)/h_l(a))|
      ≤2[ |j_l(b)|/|h_l(a)|
                + |j_l(a)||h_l(b)|/|h_l(a)|² ]
      ≤2q^(l+1)H_l^* [1+q^(2l+1)exp(64/(l+1))]
      ≤8q^(l+1)H_l^*.                       (5.6)

The last constant is deliberately loose; exp(64/127)<2.
Combining (5.5)–(5.6), for j≥128,

    |δ_j/e_j| <15H_j^*,
    |δ_(j−2)/e_j| <40H_(j−2)^*.             (5.7)

Since 0≤d_j^*≤j/4, the sum of the absolute values in row j of H−I
is at most

    15(1+j/2)H_j^*+20(j−2)H_(j−2)^*
      ≤30j H_(j−2)^*.                       (5.8)

Finally

    H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)].       (5.9)

Thus jH_(j−2)^* decreases for j≥130. These are bounds for the entire
infinite tail, with no truncated-spectrum inference.

## 6. Finite certified blocks and the infinite inverse

Let F consist of the even indices 2,4,...,128 and odd indices
3,5,...,129. Let H_F be the two corresponding 64 by 64 principal
blocks of (4.3). Define H_0 to act as H_F on F and as the identity
on all remaining indices.

The accompanying program certify_complex_dipole.py uses 768-bit
Arb/Acb ball arithmetic. It does the following finite checks:

1. It brackets the unique a,b in (1.1), proving opposite endpoint signs
   and a fixed nonzero derivative sign for sin r−r cos r. It refines
   each bracket by 320 exact rational bisections. The resulting root
   intervals have width below 10^−99.
2. On those entire intervals it computes h_l by its exact two-term
   initial formulas and the three-term recurrence. It verifies e_j≠0
   for j=2,...,129.
3. It constructs both matrices H_F and obtains verified ball enclosures
   for their inverses. Every row sum of absolute inverse entries is
   strictly below 1000. Thus ||H_0^−1||_(∞→∞)<1000.
4. It verifies the elementary exponential constants used above and the
   exact rational inequality

       30·130·H_128^* < 10^−200.             (6.1)

The actual run completed with status PASS. Its root intervals, all
128 inverse row-sum enclosures and the stated bounds are saved in
complex_dipole_certificate.json. This certified finite computation,
together with Sections 5–7, is a premise of this computer-assisted
proof. The exploratory NumPy calculations are not premises.

By (5.8), all tail rows j≥130 of H−H_0 have row sum at most the
left side of (6.1). The only additional entries are the omitted
finite-to-tail upper entries in rows 128 and 129. By (5.7) their
magnitudes are at most 15(1+j/4)H_j^*, also below (6.1).
Therefore

    ||H−H_0||_(∞→∞)<10^−200,
    ||H_0^−1(H−H_0)||<10^−197<1/2.          (6.2)

The ordinary convergent Neumann series on ℓ∞ proves that the full
infinite H is invertible, with ||H^−1||<2000.
The certificate proves a finite inverse; (6.2) is the explicit bridge
from it to the infinite problem.

## 7. The solution and all angular derivatives converge

The forcing q in (4.2) is bounded and decreases faster than every
geometric sequence. To see this, cancel the factor 2j+1 to write

    R_j=(−i)^j[j_j(b)−conjugate(τ_j)j_j(a)]/2.

Bounds (5.1), (5.3), q=a/b>1/2 and (5.5) show for large j, with an
absolute constant C independent of j,

    |q_j| ≤ C 16^j/(2j−3)!!.                (7.1)

The finitely many remaining q_j are finite because e_j≠0.
The ratio of successive factorial factors proves the stated
supergeometric decrease.

Let S=H^−1q∈ℓ∞. From each tail row of HS=q,

    |S_j|≤|q_j|+30jH_(j−2)^* ||S||∞.        (7.2)

Both terms on the right decrease faster than every geometric sequence.
Thus S, and consequently Y_j=S_j−S_(j+2), have that same property.
Their parity sums telescope absolutely to S_j. Formula (3.4) also
defines supergeometrically decreasing BY, because multiplying by a
polynomial in j and summing a rapidly decreasing tail preserve this
property. The incident coefficients p_l(a) have the same decay by
(5.3); hence X from (3.5) does too.

The Legendre polynomials and each fixed derivative grow at most
geometrically with l on every compact subset of the complex t-plane,
as follows directly from their finite coefficient formula. Thus

    K_a(t)=Σ_(l≥2)Y_l P_l''(t),
    K_b(t)=Σ_(l≥2)τ_lY_l P_l''(t)            (7.3)

are entire functions of t. Here |τ_l| is at most geometrically
decreasing for large l by (5.1), so the second series has the same
property.

For r in any compact subset of [a,∞), the ratios h_l(r)/h_l(a) and
each fixed radial derivative are bounded by a geometric factor
times a fixed power of l. Formula (5.1) gives the ratio bound;
the derivative identity h_l'=h_(l−1)−(l+1)h_l/r and induction give
the derivatives. Hence (3.1) converges with all spatial derivatives
up to r=a and solves Helmholtz term by term.

It is outgoing: equivalently, take its smooth inner-sphere Dirichlet
data and the unique outgoing spherical Poisson solution. Its modal
coefficients are exactly X_l/h_l(a) and Y_l/h_l(a), which proves
equality with (3.1), outgoing radiation and a smooth full far field.
No attempt is made to pass an infinite sum through a nonuniform
large-radius asymptotic without this exterior uniqueness argument.

Finally each original residual L_j tends to zero by the established
decay, while (4.5) makes it constant along each parity. Thus L_j=0
for every j≥0, and all of (3.6) holds.

## 8. Real analytic velocities, including the poles

At the sphere R_i, put T_l=1 for i=a and T_l=τ_l for i=b. The
m=2 angular part is

    W_2(t)=(1−t²)K_i(t),  K_i=Σ T_lY_lP_l''.

The exact infinite system gives W_0=conjugate(W_2). Therefore the
whole trace, now written without singular azimuthal coordinates, is

    W_p(R_iθ)
      =(θ_x²+θ_y²)conjugate(K_i(θ_z))
            +(θ_x+iθ_y)² K_i(θ_z)
      =2Ψ(θ) Re(Ψ(θ)K_i(θ_z)).              (8.1)

Define on the entire sphere

    f_i(θ)=−2 Re(Ψ(θ)K_i(θ_z))/κ_i.          (8.2)

These functions are real-valued and real analytic. At either pole,
θ_x=θ_y=0, so f_i=0. Equation (8.1), not only a phase equation
away from the poles, proves exactly

    W_p(R_iθ)=−κ_iΨ(θ)f_i(θ)

at every boundary point, with every required smooth extension.
The m=0 trace vanishes to order at least two at the poles because it
contains θ_x²+θ_y². Thus no pole compatibility has been suppressed
by dividing by the vanishing base normal derivative.

## 9. Return to the physical shape derivative

The real analytic f_a,f_b define legitimate real radial shape paths
for sufficiently small |ε|. Their suprema are finite, so positivity
and the fixed gap b−a guarantee smooth strictly nested star-shaped
obstacles and connected exteriors.

For the interpolation (1.2), take

    W=exp(ix_z)+V−j_1(r)Ψ.

The last term vanishes on both base spheres. By (8.1)–(8.2), W
satisfies the complete shape boundary condition (2.1) for both.
Its incident part is exactly the derivative of (1.2), and V is a
single genuine outgoing Helmholtz field. The derivative
characterization in Section 2 and exterior uniqueness prove Theorem C.

For use in higher-order calculations, the exact normalization is:

    X_l=conjugate((BY)_l)−(2l+1)i^l j_l(a),
    V as in (3.1),
    W=exp(ix_z)+V−U_0,
    f_i as in (8.2).

For the additive path U_0+εexp(ix_z), the first derivative is instead
W_p. Its radial derivative differs by κ_iΨ from that of W at each
sphere. These two incidence paths must not be silently identified
in a second-order expansion.

## 10. What the construction does and does not establish

The complete complex phase Ψ enables a real smooth boundary response
that is absent at constant-phase real-angular bases. The radial
full-spectrum no-go result does not extend to all Herglotz bases.

This construction is an **exact first-order solvability result** for
the prescribed plane-minus-base incidence derivative. It includes a
certified infinite angular solution and the full polar boundary
conditions. It is stronger than feasibility of finitely many modes
or of phase constraints alone.

It does not construct any nonzero-ε pair with exactly equal full
far fields. At second and later orders the common field must satisfy
new constraints, and a differentiable or convergent nonlinear
continuation to the single-plane endpoint has not been proved.
The unrestricted original inverse-obstacle Goal remains unresolved.

## 11. Reproduction and source boundary

The finite certificate uses the already installed interpreter
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
with python-flint Arb/Acb. Run certify_complex_dipole.py and compare
its full JSON output artifact and recorded checksums. No NumPy
value, approximate root or floating residual is imported into the
certificate or analytic tail argument.

The positive Hankel-square identity was checked directly in NIST
DLMF 10.49.17–18. The recurrence and initial spherical functions
agree with DLMF 10.49 and 10.51. Kirsch's Theorem 2.1 and its
fixed-domain proof were read from the primary paper linked in
Section 2. Only these stated tools are borrowed; the infinite
coupled system, tail inverse and polar reconstruction are derived
above.

The exploratory program complex_dipole_probe.py and its original
floating output remain separate historical research evidence.
Their truncated residuals and stable coefficients are not an
existence proof. No package was installed and no native verification
or publication was performed by this author.
