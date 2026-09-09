# Independent audit of Lemma 6 and the exact countertests

Run: `20260909T023501Z_49cee83d92c0`.

RH_MODE = AUDIT_RH. Allowed history: the user-supplied statement and proof, the supplied agent contract, and fresh mathematical reasoning. This is a bounded native deduction audit; it does not adjudicate Lemmas 1–5 or 7, external primary references, the overall submitted proof, or the original global inverse problem. Model policy: gpt-6-astra / ultra. No numerical or computational theorem is used.

## Hypotheses and dependencies

For Lemma 6, the assumptions are precisely that P is a nonzero homogeneous harmonic polynomial of degree N on real three-dimensional Euclidean space, with possibly complex coefficients, vanishing identically on two distinct planes through the origin. The normal angle lies in (0, pi). For application to the physical theorem, the finite common order and the two tangent-plane zeros are dependencies supplied by Lemmas 1–2; they are not assumed proved by this bounded audit.

The countertests concern explicit auxiliary entire Helmholtz solutions at the fixed k > 0. They do not assert physical realizability by the prescribed coefficient-one incident plane wave and outgoing scattering.

## Lemma 6: all deductions

1. If R is reflection in a zero plane and Q = P + P composed with R, then Q is harmonic, because the Laplacian commutes with orthogonal changes of coordinates. Its value on the plane is zero. Its normal derivative there is also zero: the reflection fixes every point of the plane and sends its unit normal to its negative.
2. In coordinates (y,t) with that plane t = 0, expand Q as a finite polynomial sum of t^j q_j(y). The zero Cauchy data give q_0 = q_1 = 0; harmonicity gives (j+2)(j+1) q_(j+2) = -Delta_y q_j. Induction gives Q = 0. Thus P composed with R = -P. This works coefficient by coefficient over the complex numbers.
3. Composing the two reflection identities gives invariance under their product. About the line where the planes meet, the product is rotation by twice the directed normal angle, with its sign depending on the order of composition. Either sign gives the same divisibility conclusion.
4. In cylindrical coordinates (rho, phi, z), each Cartesian monomial of degree at most N has a finite angular Fourier expansion with integer frequencies in [-N,N]. This follows by expanding x = rho cos phi and y = rho sin phi. Hence the same is true of P. The frequency coefficients are functions of rho and z; their uniqueness is the ordinary uniqueness of a finite Laurent polynomial in exp(i phi).
5. Choose phi = 0 to be the first plane. Its reflection acts by phi -> -phi. Oddness forces the frequency-zero coefficient to vanish identically. Since P is not zero, some coefficient with m != 0 is nonzero.
6. Rotation invariance then forces exp(2 i m theta) = 1 for each nonzero coefficient. Therefore theta/pi is rational, and its reduced denominator divides |m|. Since 1 <= |m| <= N, that denominator is at most N.
7. Reversing one of the unit normals replaces theta by pi-theta. Replacing an oriented angle by the acute angle between the underlying unoriented planes has the same type of effect. If theta/pi = q/m is reduced, then (pi-theta)/pi = (m-q)/m is also reduced, so the denominator conclusion is independent of these conventions. Tangent angles 0 and pi are excluded in the transverse application.

There is no error or missing mathematical hypothesis in this argument. Homogeneity is stronger than needed for the Fourier cutoff; the actual use of degree N is valid.

## Angle constancy on connected subsets

For the physical boundaries, the two outward normal fields are continuous on their respective smooth boundaries. On the visible transverse intersection their dot product lies in (-1,1), so theta(a) = arccos(nu_1(a) dot nu_2(a)) is continuous. Its restriction to any connected subset, including one that is not path connected or not relatively open, has connected image. Lemma 6 puts theta/pi in Q pointwise. A connected subset of Q has at most one point: two different values would be separated by an irrational number lying between them. Thus theta is constant. No uniform bound on N over the subset is needed.

## First exact countertest: W_m

Put c_q = (-kappa^2/4)^q / [q! (m+q)!]. The series F_m(t) = sum c_q t^q has infinite radius of convergence, since the absolute consecutive-term ratio is |kappa^2 t|/[4(q+1)(m+q+1)]. It has real coefficients, and F_m(0) = 1/m!.

The polynomial H_m = Im(x+i y)^m is a real homogeneous harmonic polynomial of degree m in x,y. This notation is polynomial on real coordinates, and its complex-coordinate polynomial extension is [(x+i y)^m-(x-i y)^m]/(2i). Thus no antiholomorphic operation is involved in the claim of an entire extension.

For t = x^2+y^2, Euler homogeneity and Delta H_m = 0 give

    Delta_(x,y)(H_m F_m(t))
      = 4 H_m [t F_m''(t) + (m+1) F_m'(t)].

The coefficient of t^q in the bracket is

    (q+1)(m+q+1)c_(q+1) = -(kappa^2/4)c_q.

Consequently the transverse Laplacian is -kappa^2 H_m F_m. The z factor exp(i eta z) contributes -eta^2, and eta^2+kappa^2 = k^2, proving the exact Helmholtz equation.

Writing H_m = rho^m sin(m phi) gives all the asserted zero planes. At an arbitrary point (0,0,z_0) of the axis the Taylor expansion begins with

    exp(i eta z_0) H_m(x,y) / m!,

of degree m, so the order is exactly m. For coprime q,m yielding distinct planes, the normal or plane angle has reduced denominator m; taking a supplementary or acute representative does not change that denominator. The m = 1 case merely has one zero plane and makes no transverse sharpness example; the stated construction is still correct, and sharp transverse examples are furnished by m >= 2.

On any open set avoiding the zeros, the factor H_m F_m is real and has locally fixed sign, while eta = k/2 != 0. In particular partial_z W_m = i eta W_m. Its phase therefore cannot be constant on an open set.

This field cannot equal a coefficient-one incident plane wave plus an outgoing scattered field outside a ball: W_m vanishes on the entire z-axis, so its difference from any such plane wave has absolute value one on both axial rays. An outgoing three-dimensional radiating Helmholtz solution is O(1/r). Thus the physical exclusion asserted in the submitted scope statement is justified directly. The construction only shows that the local/entire Helmholtz class admits rational-angle crossings; it does not refute a stronger theorem restricted to physical scattering fields.

## Second exact countertest: concentric zero spheres

On (pi,3pi/2), tan t - t has negative left endpoint limit and positive infinite right endpoint limit. Its derivative is tan^2 t > 0 in the open interval, so it has exactly one root alpha. The same reasoning on (2pi,5pi/2) gives exactly one root beta. They satisfy 0 < alpha < beta, and cos alpha and cos beta are nonzero. Thus both are positive zeros of j_1(t) = [sin t - t cos t]/t^2.

The entire odd expansion of j_1 starts as

    j_1(t) = t/3 - t^3/30 + t^5/840 - ... .

Hence f(r) = j_1(kr)/r is an entire power series in r^2, beginning k/3 - k^3 r^2/30 + ... . Multiplying f(|x|) by x_1+i x_2 therefore produces an entire real analytic function on R^3; it even has the indicated entire complex-coordinate power series extension.

For L(x) = x_1+i x_2, elementary differentiation gives

    Delta(f(r)L) = L[f''(r) + (4/r)f'(r)]  (r > 0).

Let j = j_1 and t = kr. Direct substitution gives

    f''(r) + (4/r)f'(r) + k^2 f(r)
      = (k^2/r)[j''(t)+(2/t)j'(t)+(1-2/t^2)j(t)] = 0.

The last identity follows directly by differentiating the displayed formula for j_1, or from its explicitly stated spherical radial equation. Analyticity extends the Helmholtz equation through the origin.

At r = alpha/k and beta/k the radial factor is zero. The two balls therefore have their entire boundaries in the zero set of the same auxiliary Helmholtz field. These balls are bounded open smooth obstacles with connected exteriors and are distinct, strictly nested, and have disjoint boundaries. All the visible-contact restrictions are consequently vacuous for them.

The phase assertion also holds. On a sufficiently small open set where f(r) != 0 and x_1+i x_2 != 0, f has fixed real sign and the phase of W varies with azimuth. More algebraically, if exp(-i gamma)W were real on a nonempty open subset, then on its nonzero part the linear function -sin(gamma)x_1+cos(gamma)x_2 would vanish throughout an open set, which is impossible. A nonempty open subset cannot be wholly contained in the zero set of this nonzero analytic function. Thus there is no nonempty constant-phase open region.

Since j_1(kr) = O(1/r) and W(r omega) = j_1(kr)(omega_1+i omega_2), one has W = O(1/r) uniformly in direction. Also

    j_1'(t) = sin(t)/t + 2 cos(t)/t^2 - 2 sin(t)/t^3,

so (partial_r - ik)W = O(1/r). With the fixed incident field p(x) = exp(ik x dot d), on x = -r d one has p = exp(-ikr) and partial_r p = -ik p. Therefore

    (partial_r-ik)(W-p)(-r d)
      = 2ik exp(-ikr) + O(1/r).

This nondecaying term violates the Sommerfeld radiation condition. The argument applies to every prescribed d, including the directions for which W itself vanishes on this ray. Hence these geometries and this field do not form a physical equal-data pair.

## Remaining scope statements

Two unit spheres whose centers are distance sqrt(2) apart give the claimed purely geometric example of a transverse constant rational angle. At every intersection point their outward normals have dot product (1+1-2)/2 = 0, hence angle pi/2. This checks the assertion about geometry alone; it supplies no physical fields.

The concentric-sphere model disproves the auxiliary global implication from common-zero Helmholtz geometry plus the local restrictions to equality of boundaries. It leaves the stated physical arrow open, exactly as the submitted text says.

## Findings and reproduction

Within this bounded subtask, critical errors: none. Gaps: none. There is no first unsupported deduction in these sections. The first unresolved arrow expressly outside their scope remains the global exclusion of distinct physical equal-data obstacles whose unequal components are separated or meet only at allowed rational angles.

Reproduce this audit by the displayed polynomial Cauchy recurrence, finite Fourier expansion under reflection and rotation, coefficient recurrence for F_m, direct radial differentiation for j_1, and the calculation on the ray x = -r d. No software, numerical roots, external citation, or model consensus is a mathematical premise of these deductions. The contextual Fernandez-Bertolin–Grochenig–Jaming citation is left to the root's independent primary-source audit and is not needed for Lemma 6.
