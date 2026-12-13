# A signed Poisson measure at a second wall and a true plane-wave amplitude test

## Statement

Fix \(k>0\), a unit \(d\), and the coefficient-one incident plane \(p_d(x)=e^{ikd\cdot x}\). For an original sound-soft reference \(A\), let \(P_A(x,y)=\partial_{\nu_y}G_A^+(x,y)\) be the radiating exterior Dirichlet Poisson kernel, with the normal pointing into the fluid. Put
\[
             M_A(x)=\int_{\partial A}|P_A(x,y)|\,dS_y,\qquad x\in G_A .
\]
Consider a distinct rival in the original class, using only the complete complex far field of this plane. At every exposed rival point \(x\in\partial B\cap\partial E\cap G_A\) one has \(M_A(x)\ge1\). In strict nesting use the inner body for \(A\). In a crossing either side may be used. On at least one exposed analytic face the strict inequality holds on an open dense subset. In fact a suitable nonempty disk strictly inside the other body's material contributes nonzero *signed phase cancellation* on an open dense set of that face. A disk on which \(p_d\) is constant supplies strict inequality at every exposed rival point. These statements allow hidden bounded common fluid.

At any exterior zero of the actual total at which \(M_A(x)=1\), the direction \(d\) is the sole incident direction for a zero there at that same wavenumber. In fact there is a constant \(c(x,A,k)>0\) for which
\[
 \Re\!\left(e^{-ik\omega\cdot x}U_A(x;\omega)\right)\ \ge\ c(x,A,k)|\omega-d|^2,
                 \qquad \omega\in S^2.                                      \tag{1}
\]
This implication uses only the one specified equality for its hypothesis.

The condition \(M_A(x)>1\) can hold on an entire enclosing sphere of a single legal obstacle already at \(ka=3\). For every specified \(k,d\), take \(A=B(0,a)\), \(a=3/k\). On the entire sphere of radius \(4/k\) one has \(M_A>\sqrt{11/10}\). For the *unchanged* incident direction \(d\), the outgoing scattered field \(s_A\) on the axial interval \(t=k|x|\in[24/5,49/10]\), \(x=td/k\), crosses \(|s_A|=1\) at precisely one point. The crossing is transverse, with \(\frac{d}{dt}|s_A|^2<-14/100\) on this interval. A two-dimensional analytic patch of the exact level \(|s_A|=1\) in the true fluid passes through the point, on which \(|U_A|>1/4\) after restricting the patch. Thus a legitimate physical plane yields an exterior unit-amplitude level patch with a nonzero phase error. Neither this patch nor the receiving sphere is a second sound-soft wall. The strict gain condition by itself does not rule out an enclosing rival.

## Proof

**The transfer row.** At an exposed rival point the prescribed total is zero by Rellich and the trace from \(E\). The boundary datum of the outgoing \(-s_A\) on \(\partial A\) is \(p_d\). The bilinear Green representation therefore gives a complex measure of mass one,
\[
 d\mu_x(y)=\overline{p_d(x)}\,P_A(x,y)p_d(y)\,dS_y,\qquad \int_{\partial A}d\mu_x=1.
\]
Its total variation is \(M_A(x)\). The nonnegative cancellation integral
\[
 M_A(x)-1=\int_{\partial A}
   \left(|P_A(x,y)|-\Re\{\overline{p_d(x)}\,P_A(x,y)p_d(y)\}\right)dS_y       \tag{2}
\]
vanishes precisely when \(\mu_x\) is a probability measure. Its support then contains the entire wall. If the Poisson kernel vanished on an open wall patch, the Dirichlet Green function with pole \(x\) would have zero Cauchy data there and vanish in the punctured exterior by continuation, contradicting its pole. Every such patch has strictly positive measure for \(|P_A(x,\cdot)|dS\).

Choose a smooth buried input disk \(Y\), separated from the actual exposed boundary \(\Sigma=\partial E\), as in the accompanying exposed-phase proof. If \(p_d\) varies on \(Y\), a smaller rectangle has \(p_d/\bar p_d\) as a regular one-dimensional phase coordinate. The entire transfer and trace-class proof there applies with \(p_d\) in place of \(q_A\): the only uses of the multiplier on the input rectangle are smooth nonvanishing and this regular coordinate. In particular on at least one exposed analytic rival face \(P\), the real outputs \(\Im(\overline{p_d(x)}K^+(p_d h)(x))\), for real smooth \(h\) supported on the rectangle, have infinite rank. At least one fixed \(h\) has output that does not vanish identically on \(P\). This analytic scalar has an open dense nonzero set in \(P\). At each such point the integrand in (2) is positive somewhere on \(Y\), by testing its imaginary part against \(h\); continuity in \(y\) then makes its integral there strictly positive. This proves the strict inequality independently of the outer geometry beyond the exposed entrance. If \(p_d\) is constant on all of \(Y\), phase collinearity of \(P_A(x,\cdot)p_d\) on \(Y\) is impossible at any \(x\in G_A\). It would make a fixed real quadrature of \(G_A^+(x,\cdot)\) have zero Cauchy data there. This would force the Green function to be real up to a constant phase throughout the punctured exterior. There it would be both incoming and outgoing outside a large sphere, hence zero by Rellich, contradicting the pole. This proves the stated alternative. Open dense strictness is about a physical face, not every pair of compact sets in the fluid.

At saturation \(\mu_x\) is positive and has full wall support. For every real unit \(\omega\),
\[
 e^{-ik\omega\cdot x}U_A(x;\omega)
       =1-\int_{\partial A}e^{ik(\omega-d)\cdot(y-x)}\,d\mu_x(y).
\]
If its real part vanishes, continuity and full support force \(k(\omega-d)\cdot(y-x)\in2\pi\mathbb Z\) throughout the connected wall. The wall of a nonempty bounded three-dimensional material cannot lie in a plane. Thus \(\omega=d\). The real matrix \(\int (y-x)(y-x)^{\mathsf T}d\mu_x\) is positive definite by the same support argument. The Taylor estimate for \(1-\cos s\) near zero gives (1) locally, and compactness of the complementary part of the sphere gives it globally. In particular an extra return direction or a zero without this quadratic directional separation needs strict variation excess in (2).

**Exact sphere calculation.** Set \(t=kr\), \(z=ka=3\), \(h_\ell=h_\ell^{(1)}\) and \(b_\ell(t)=e^{-it}h_\ell(t)\). At the downstream point the plane coefficient is \(e^{it}\). Separation on the actual Dirichlet ball, the plane expansion and outgoing uniqueness give its normalized scattered field
\[
 W(t)=e^{-it}s_A(td/k;d)
   =-\sum_{\ell=0}^\infty(2\ell+1)i^\ell
          \frac{j_\ell(3)}{h_\ell(3)}b_\ell(t).
\]
In particular \(e^{-it}U_A=1+W\). The normalized radial functions are finite Laurent polynomials,
\[
 b_\ell(t)=\sum_{m=0}^\ell i^{m-\ell-1}
     \frac{(\ell+m)!}{2^m m!(\ell-m)!}\, t^{-m-1}.
\]
For real argument \(j_\ell(3)/h_\ell(3)=(1+e^{-6i}\bar b_\ell(3)/b_\ell(3))/2\). The formulas and positivity of the coefficients in \(|h_\ell(t)|^2=\sum_{m=0}^\ell s_m(\ell+1/2)t^{-2m-2}\) are given by NIST DLMF, https://dlmf.nist.gov/10.49.E6 and https://dlmf.nist.gov/10.49.E18 . In particular \(|h_\ell(t)|\le |h_\ell(3)|\) for \(t\ge3\), and \(|h_{\ell-1}(t)|\le |h_\ell(t)|\) by the coefficient formula (10.49.17). For the derivative, \(h_\ell'=h_{\ell-1}-(\ell+1)h_\ell/t\) gives \(|b_\ell'|\le (\ell+3)|h_\ell(3)|\) for \(\ell\ge1\). The alternating power series of \(j_\ell(3)\) for \(\ell\ge19\) bounds its modulus by \(3^\ell/(2\ell+1)!!\). Consequently after \(\ell=18\) both the field and derivative tails are bounded by \((10/9)\,22\,3^{19}/37!!\). The successive majorant ratios \(3(\ell+4)/((2\ell+1)(\ell+3))\) are below \(1/10\) there. These estimates justify termwise differentiation on the interval.

The appended rational certificate supplies the finite arithmetic. It uses Gaussian rational polynomial coefficients, except for \(e^{-6i}\), for which the Maclaurin polynomial through degree 80 has error at most \(6^{81}/81!\) by the integral Taylor remainder on the real parameter. The triangle inequality bounds both resulting coefficient errors for \(t\ge3\) by this remainder times \(\sum_j(j+1)(|\Re B_j|+|\Im B_j|)3^{-j}\), with \(B_j\) the displayed phase coefficients. Combined with the tail the error is less than \(10^{-9}\). Evaluating the polynomial by rational upper and lower bounds on each power \(t^{-j}\) gives
\[
 |W(4)|^2>1.1,\quad |W(24/5)|^2>1.009,\quad |W(49/10)|^2<0.995.
\]
Subdividing \([24/5,49/10]\) into 100 equal closed intervals gives throughout
\(\Im W>0.27\) and \(\Re(\bar W W')<-0.07\). Each bound includes the infinite tail. The intermediate value theorem, strict radial derivative and the analytic implicit function theorem give the stated patch. At its center the imaginary part of \(e^{-it}U_A\) is greater than \(0.27\), and continuity gives the lower bound \(1/4\) on a smaller patch. Finally the row norm \(M_A\) on a centered sphere is rotationally invariant. It dominates the modulus for each physical Dirichlet input \(p_\omega\) of modulus one. Rotation of the value at \(4d/k\) proves the strict lower bound at *all* points on radius \(4/k\). Only the rotating-direction row-norm bound uses other directions; the crossing on the fixed ray and the exclusion of that patch use precisely the originally specified \(d\).

## History and scope

The complete fixed-parameter and simultaneous-all-experiment generic uniqueness proofs already exist. The C095 mixed-incidence two-wall fields and the actual torus feedback counterpairs with disconnected material do not answer the original connected single-plane question. The present calculation tests (2) at a true pure plane before attempting any positivity argument. It leaves open whether the correctly phased value \(s_A=-p_d\) can occur on an entire exposed rival wall.



# Reproducible exact rational certificate (Python standard library)

~~~python
"""Rational certificate for a unit plane on the sound-soft ball of radius 3/k."""
from fractions import Fraction as F
from math import factorial, prod

degree = 18
zero = (F(0), F(0))
one = (F(1), F(0))
powers_i = (one, (F(0), F(1)), (F(-1), F(0)), (F(0), F(-1)))


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def scale(p, a):
    return (a * p[0], a * p[1])


def times(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def size_squared(p):
    return p[0] ** 2 + p[1] ** 2


def abs_upper(p):
    return abs(p[0]) + abs(p[1])


def coefficient(ell, m):
    scalar = F(factorial(ell + m), 2 ** m * factorial(m) * factorial(ell - m))
    return scale(powers_i[(m - ell - 1) % 4], scalar)


def poly(coeffs, u):
    value = zero
    for c in reversed(coeffs):
        value = add(c, scale(value, u))
    return value


phase = zero
for m in range(81):
    phase = add(phase, scale(powers_i[(-m) % 4], F(6**m, factorial(m))))
phase_error = F(6**81, factorial(81))
coeffs = [zero] * (degree + 2)
phase_weights = [zero] * len(coeffs)
for ell in range(degree + 1):
    hankel = [zero] + [coefficient(ell, m) for m in range(ell + 1)]
    b = poly(hankel, F(1, 3))
    bc = (b[0], -b[1])
    ratio = scale(times(bc, bc), 1 / size_squared(b))
    factor = scale(powers_i[ell % 4], F(-(2 * ell + 1), 2))
    for j in range(1, len(hankel)):
        a = times(factor, hankel[j])
        weight = times(a, ratio)
        coeffs[j] = add(coeffs[j], add(a, times(phase, weight)))
        phase_weights[j] = add(phase_weights[j], weight)

# Both the field and its axial derivative are controlled on t >= 3.
first_missing = degree + 1
def tail_majorant(ell):
    return F(3**ell, prod(range(1, 2 * ell, 2)))

# For the normalized outgoing radial mode the first derivative costs <= ell+3.
# The ratio of consecutive bounds (ell+3)*3**ell/(2*ell-1)!! is <= 1/10 for ell >= 19.
assert F(3 * (first_missing + 4), (2 * first_missing + 1) * (first_missing + 3)) < F(1, 10)
tail = F(10, 9) * (first_missing + 3) * tail_majorant(first_missing)
coefficient_error = phase_error * sum(
    (j + 1) * abs_upper(c) / 3**j for j, c in enumerate(phase_weights)
)
error = coefficient_error + tail
assert error < F(1, 10**9)

def real_interval(scalar, lo, hi):
    return (min(scalar * lo, scalar * hi), max(scalar * lo, scalar * hi))


def interval_component(t_lo, t_hi, coord, derivative):
    lo, hi = -error, error
    for j, a in enumerate(coeffs):
        power = j + int(derivative)
        c = (-j if derivative else 1) * a[coord]
        v, w = real_interval(c, 1 / t_hi**power, 1 / t_lo**power)
        lo, hi = lo + v, hi + w
    return (lo, hi)


def bounds(t_lo, t_hi, derivative=False):
    return tuple(interval_component(t_lo, t_hi, i, derivative) for i in range(2))


def product(p, q):
    candidates = [a * b for a in p for b in q]
    return (min(candidates), max(candidates))


def modulus_bounds(t):
    re, im = bounds(t, t)
    a, b = product(re, re), product(im, im)
    return (a[0] + b[0], a[1] + b[1])


left, right = F(24, 5), F(49, 10)
assert modulus_bounds(F(4))[0] > F(11, 10)
assert modulus_bounds(left)[0] > F(1009, 1000)
assert modulus_bounds(right)[1] < F(995, 1000)
for i in range(100):
    t_lo = left + (right - left) * i / 100
    t_hi = left + (right - left) * (i + 1) / 100
    re, im = bounds(t_lo, t_hi)
    dre, dim = bounds(t_lo, t_hi, True)
    assert im[0] > F(27, 100)
    assert product(re, dre)[1] + product(im, dim)[1] < -F(7, 100)
print("All rational inequalities and the uniform infinite tails verified.")


~~~

# Full supporting operator and geometry proofs

# Independent normal-phase residuals for every original pair, including exposed crossings

## Statement

Fix \(k>0,d\in S^2\), the coefficient-one plane \(e^{ikd\cdot x}\) and its full complex far field. Suppose two *distinct* original sound-soft bodies \(A,B\) match at this experiment. Their materials, complete compact smooth one-sided walls and own exteriors are connected, with no assumption on genus or the connectedness of their joint fluid. Write \(G_A,G_B\) for the own exteriors and \(E\) for the unbounded component of \(G_A\cap G_B\).

In a strict nesting label \(A\) as the inner body. In the crossing case either labeling is allowed. Choose **any** nonempty wall disk with closure in \(\partial A\cap B\), and vary only that disk by real smooth supported normal velocities \(h\). Such disks exist on the indicated side(s). Write \(v_h\) for the shape derivative of the true field of \(A\), and \(P_B=\partial E\cap\partial B\cap G_A\) for the exposed portions of the other wall away from \(A\).

1. On at least one connected component \(P\) of \(P_B\), for every measurable choice of a complex line over the reals at its points, the projection of \(v_h|_P\) perpendicular to that line has infinite real rank. A measurable unit representative \(\ell\) gives the projection coordinate \(\Im(\bar\ell v_h)\). The component may depend on the chosen control disk. It is a real analytic surface. On any specified nonempty open subpatch of \(P\), and for an open dense set of ordered \(m\)-tuples in \(P^m\) for each \(m\ge1\), both real phases of \(v_h\) can be prescribed independently at the selected points. More precisely, full rank is generic in \(P^m\) and hence intersects every product of subpatches. Any fixed finite list of real linear conditions on \(h\) may be imposed. For the actual conormal \(q_B=\partial_{\nu_B}U_A\) on \(P\), the projected map \(\Im(\bar q_B v_h)\) has infinite rank on every nonempty open subpatch. Arbitrary real outer-wall motion adds \(h_B q_B\) on this exposed face, giving zero in that projection. Allowing simultaneous first-order retuning of \(k,d\) adds only a three-dimensional parameter space.

2. Choose a sufficiently small connected regular wall graph in \(P\), where the true \(q_B\ne0\). For any \(m\ge1\) there are \(m\) real controls \(h_1,\ldots,h_m\) on the given buried disk of \(\partial A\) and a fixed open spatial graph box \(V\Subset G_A\) about the chosen face. Real normal graph displacements \(\sum a_j h_j\) give original bodies \(A_a\). At every sufficiently small \(a\in\mathbb R^m\setminus\{0\}\) the true total of \(A_a\), at the unchanged incident plane, has real zero-set dimension at most one in \(V\). Hence **no** original rival of \(A_a\) agreeing at this plane can have an open smooth wall patch in \(V\) exposed to its unbounded common fluid. This conclusion allows arbitrary geometry of the putative rival outside and inside the box. Along \(m\) fixed graph-transverse line segments in the box one has the quantitative version
\[
              \max_{1\le i\le m}\ \inf_{x\in L_i}|U_{A_a}(x)|\ge c_m |a|
\]
after shrinking the parameter ball. This is a conclusion about actual plane fields in the box. It does not assert a uniform far-field norm estimate against unrestricted competitors.

3. For any original reference body \(A\), any nonempty open wall disk of real smooth shape controls, and any measurable set \(D\subset S^2\) of positive area, let \(v_h^\infty\) be the outgoing FF4 amplitude of the shape derivative for the prescribed unit plane. For **every** measurable unit phase \(\ell\) on \(D\), the map
\[
                       h\longmapsto \Im(\bar\ell\,v_h^\infty)|_D
\]
has infinite real rank. The same holds for the actual derivative \(h\mapsto 2\Re(\overline{F_A}\,v_h^\infty)|_D\) of the one-plane far-field intensity, and after any finite list of real homogeneous linear conditions on the controls. At an open dense set of \(m\)-tuples of directions, all \(2m\) real components of the complex amplitudes can be independently prescribed to first order, for each finite \(m\). This angular assertion already holds for a single reference, without assuming any rival. At a matched pair it applies in particular to every buried input disk specified above.

The original equality for an unperturbed pair is not determined by these first variations.

## Proof

**Geometry actually used.** The complete historical exposed-contact theorem (Pharos e069ec44db95bf21, Sections 1–8, carrying proof included below) applies to the original smooth connected solids. A distinct matching pair is strictly nested or has finitely many disjoint transverse exposed crossing circles. Near each such circle a smooth coordinate change writes the local common fluid as \(\{a>0,b>0\}\), all in \(E\); the other sign sectors contain exclusive fluid or joint material. Thus \(\Sigma=\partial E\) is a compact Lipschitz boundary. Near sole-wall points it is a smooth one-sided boundary; a transverse quadrant is Lipschitz also through its edge. The filled compact complement of \(E\) serves solely as an auxiliary exterior Dirichlet boundary for this argument. We never replace either actual smooth obstacle in the target, nor compare fields in a hidden fluid component. In a crossing, either original wall has open disks strictly in the other's material adjoining the indicated circles. In nesting the entire inner wall is buried. After removal of the finitely many circles, \(\Sigma\) consists of exposed faces of \(A\) or \(B\). There are only finitely many exposed \(B\)-faces: their relative boundary in the compact smooth \(\partial B\) is contained in those exposed circles. Indeed a boundary point of an exposed face lies in \(\partial E\), cannot enter the open \(A\)-material and is still locally exposed in any neighborhood disjoint from \(\bar A\). Cutting a compact surface along finitely many disjoint embedded circles yields finitely many components. The same description covers strict enclosure with one entire \(B\)-wall.

**Radiation transfer on the actual outside envelope.** Choose a coordinate subdisk \(Y_0\) compactly inside the prescribed input disk, where \(q_A\ne0\) and the phase \(q_A/\bar q_A=e^{is}\) is a regular coordinate on a product rectangle \(J\times L\), as proved in the preceding complete enclosing-wall argument. The open material of \(B\) separates \(\bar Y_0\) from \(\Sigma\) by positive distance. Let \(K^\pm:L^2(Y_0)\to L^2(\Sigma)\) be the traces on the envelope of the outgoing and incoming exterior Dirichlet solutions for \(A\), with datum on \(Y_0\) extended by zero. These kernels are bounded on their separated product: the \(A\)-Green Poisson kernel is smooth away from its boundary diagonal up to the smooth wall from the fluid side. It takes the prescribed zero trace on the exposed \(A\)-wall away from \(Y_0\). Hence \(K^\pm\) are Hilbert-Schmidt. Both are injective because zero trace on \(\Sigma\) kills the wave on \(E\) by exterior Dirichlet uniqueness, then in the connected \(G_A\) by continuation, and then its input by the \(L^2\) trace argument in the preceding proof. For \(L^2\) input, the field is smooth up to the \(A\)-wall off \(\bar Y_0\), so its restriction to \(E\) has the usual local finite energy including at the edges of \(\Sigma\).

On all of \(L^2(\Sigma)\) there are bounded operators \(H_\pm=I+\text{trace-class}\) with
\[
            K^+=H_+K^-,\qquad K^-=H_-K^+.                                  \tag{1}
\]
Unlike the strictly separated smooth-wall proof, no density on the shared faces is needed. We give the construction so that even resonance of auxiliary bounded regions is allowed.

For the Lipschitz exterior \(E\), let \(E^-\) send a Dirichlet trace to the FF4 incoming far amplitude of its incoming solution. It extends boundedly \(L^2(\Sigma)\to L^2(S^2)\). Indeed incoming reciprocity and Green's identity give a kernel of plane-total conormals on \(\Sigma\), up to a sign, conjugation and a reflection of the angular variable. These conormals belong to \(L^2(\Sigma)\) uniformly in the incident direction: use a fixed cutoff of the total near \(\Sigma\), the fixed-frequency \(H^1\) exterior Dirichlet bound on a compact housing, and the local Lipschitz Rellich-Nečas estimate controlling its conormal in \(L^2\) by its \(H^1\) boundary trace and \(H^1(D;\Delta)\) norm. The total trace is zero; a cutoff removes the distant spherical boundary. The fixed exterior-bound and Lipschitz conormal assertion are in Chandler-Wilde, Graham, Langdon and Spence, Theorems 2.10, 2.12 and A.5, https://www.personal.rdg.ac.uk/~sms03snc/chandlerwilde120405X.pdf . The usual bilinear proof of reciprocity uses Green's formula on the containing ball exterior to the filled object. The known free incident term at the distant sphere pairs with the outgoing or incoming far coefficient; the two equal-sign radiating parts have zero bilinear flux. These identities give the integral kernel on \(H^1\) smooth traces at first and its bounded extension on \(L^2\). The outgoing analogue follows by conjugation.

Let \(\mathcal U_A g=\int_{S^2}U_A(\omega,\cdot)g(\omega)\,d\omega\) denote the physical Herglotz total in \(G_A\). Its trace on \(\Sigma\) maps \(L^2(S^2)\to L^2(\Sigma)\) by a trace-class operator \(W\). All angular derivatives of the fixed smooth-\(A\) solution are uniformly bounded on this compact subset of \(\overline{G_A}\), including at the shared \(A\)-faces. For instance \(W\) factors through \((I-\Delta_{S^2})^{-2}\) on the angular input by integrating by parts. That multiplier is trace class by its spherical-harmonic eigenvalues, and the other factor has bounded differentiated kernel. At shared \(A\)-faces the total is zero.

For smooth data in \(Y_0\), let \(f^-\) be the incoming angular amplitude of the incoming solution outside \(A\). It also equals the output of \(E^-\) on the trace \(K^-f\) by uniqueness on \(E\). For \(r\to\infty\), the free Herglotz wave has spherical leading term \((2\pi/(ikr))(e^{ikr}g(\theta)-e^{-ikr}g(-\theta))\), by stationary phase on the sphere. Choose \(g(-\theta)=ik f^-(\theta)/(8\pi^2)\). Adding \(\mathcal U_A g\) to the incoming solution cancels its incoming component \(e^{-ikr}f^-(\theta)/(4\pi r)\) and preserves the inner boundary data. The resulting field is outgoing: the smooth far expansions and their radial derivatives satisfy Sommerfeld after that cancellation. It is the outgoing solution. Thus one may take \(H_+=I+W(ik/(8\pi^2))P E^-\), where \(P\) reverses the sphere. Conjugating this identity yields \(H_-\) with the analogous incoming kernel and proves (1) on the dense smooth inputs, hence on \(L^2(Y_0)\). No shell inverse appeared.

**The phase obstruction and the selected face.** Suppose a measurable output line \(\ell\) on the complete envelope had finite rank for the projection of \(K^+(q_A h)\) from real smooth \(h\). As in the preceding proof, complexification and dividing by \(\bar q_A\) on \(Y_0\) give
\[
 K M = QK+R,\qquad K=K^+,\quad M h=(q_A/\bar q_A)\,h,\quad
 Q=M_{\ell^2}H_-,\quad \operatorname{rank}R<\infty .
\]
Here \(Q^*Q-I\) is trace class. It also satisfies \(\|Kf\|\le\|H_+\|\|QKf\|\) by (1) and unit-modulus multiplication. These suffice for the elementary trace-class obstruction in the accompanying proof. Explicitly the only occurrence of \(Q^{-1}\) there bounded \(\sqrt\epsilon K(K^*Q^*QK+\epsilon)^{-1}\). The displayed bound on the range gives this same estimate directly from the spectral multipliers of \(QK\). Every other step of the regularized commutator and the multiplicity-\(N\) Fourier compression proof is unchanged. It follows that **every** measurable phase on \(\Sigma\) has infinite projected rank. All outputs are zero on the exposed \(A\)-faces, and the seam circles have zero area. If each of the finitely many \(B\)-faces admitted even one measurable line field with finite projected rank, assembling these choices would give finite rank on \(\Sigma\). Thus at least one face \(P\) has the required property for all line choices. Removing a finite-codimensional space of controls from consideration in the sense of imposing finitely many linear equations changes the image by at most finite codimension.

Every point of \(P\) is in the open \(G_A\). In a small ball \(U_A\) is analytic and vanishes on a full smooth \(B\)-wall disk by equality on the adjacent side in \(E\). That disk is real analytic: the local regular two-dimensional sheets of the analytic zero locus, after discarding its lower-dimensional strata, are selected open-and-closed in each connected sheet by the smooth wall, and their local closure is the wall. A smaller graph chart is smooth subanalytic, hence analytic by Tamm's theorem (https://doi.org/10.5802/aif.1438). In particular \(P\) is a connected real analytic surface, and the analytic \(q_B\) is nonzero outside a set of area zero by Cauchy uniqueness. The infinite-rank assertion with \(\bar q_B\) now follows on each disk by analytic continuation on \(P\). For the full complex evaluations, apply the measurable-line selection argument from the preceding proof to the images on \(P\), using local uniform convergence on a countable exhaustion to obtain a countable dense subset if necessary. It finds two independent real values after any finite list of control conditions. Induction and the analytic evaluation determinant on \(P^m\) give the asserted open dense set. On compact disks the first variation on the moving outer wall is \(v_h+h_B q_B\); the extra experimental tangents have real dimension at most three.

**Direct calculation on the sphere at infinity.** We now use the actual outgoing and incoming angular amplitude spaces themselves. Use \(C\) for complex conjugation, \(Jg(\theta)=g(-\theta)\) and \(\mathcal F_A g\) for the outgoing FF4 scattered amplitude of the single reference \(A\) under Herglotz incidence with density \(g\), integrated against area measure. With the same phase-coordinate rectangle \(Y_0\) in the chosen control disk, let \(K_\infty^\pm f\) be the FF4 amplitude of the outgoing or incoming Dirichlet solution for boundary data \(f\) supported there. Both maps take \(L^2(Y_0)\) into \(L^2(S^2)\). For example take a smooth sphere strictly enclosing \(\bar A\); the separated Dirichlet-to-sphere transfer is Hilbert–Schmidt and the sphere trace-to-amplitude map is bounded by Green reciprocity or diagonal spherical expansion. Interior regularity on that sphere and exterior uniqueness identify the composition with the original solution's amplitude. If the amplitude vanishes, Rellich gives zero in the exterior, unique continuation gives zero throughout the connected \(G_A\), and the Dirichlet weak trace recovers \(f=0\). Hence both maps are Hilbert–Schmidt and injective. They satisfy \(K_\infty^- = C K_\infty^+ C\), distinguishing the conjugations in the two underlying function spaces.

For smooth \(f\), put \(a=K_\infty^- f\). The incoming wave has leading term \(e^{-ikr}a(\theta)/(4\pi r)\). Add the *outgoing physical Herglotz total* of \(A\) with density \(g=(ik/(8\pi^2))Ja\). This addition has zero inner trace. The free Herglotz wave contributes FF4 incoming coefficient \(-8\pi^2 g(-\theta)/(ik)=-a(\theta)\), and outgoing coefficient \(8\pi^2g(\theta)/(ik)=(Ja)(\theta)\). Its scattered part adds outgoing coefficient \(\mathcal F_Ag\). The outgoing solution with the original data therefore has amplitude
\[
 K_\infty^+f=T_+K_\infty^-f,\qquad
 T_+=\left(I+\frac{ik}{8\pi^2}\mathcal F_A\right)J.
\]
Density proves the operator identity. Conjugation gives \(K_\infty^-=T_-K_\infty^+\), \(T_-=CT_+C\). Both \(T_+-J\) and \(T_--J\) are trace class. Indeed the smooth kernel \(F_A(\theta;\omega)\) of \(\mathcal F_A\) factors the latter on the input side through \((I-\Delta_{S^2})^{-2}\) by integration by parts as above. The reflection \(J\) is unitary. Thus \(T_-^*T_--I\) is trace class.

If the phase projection on the whole sphere had finite rank for real controls, the same complexification as for the finite envelope, including division by \(\bar q_A\), would give \(KM=QK+R\), where \(K=K_\infty^+\), \(M\) is multiplication by the phase \(q_A/\bar q_A\) on \(Y_0\), \(Q=M_{\ell^2} T_-\), and \(R\) has finite rank. Here \(Q^*Q-I\) is trace class, and \(\|Kf\|\le\|T_+\|\|QKf\|\) follows from the two angular transfer identities. The regularized trace-norm commutator proof on \(J_{\mathrm{arc}}\times L\) in the accompanying proof applies literally with these spaces. The symbol \(J_{\mathrm{arc}}\) here denotes the positive-length range of the input phase coordinate and is unrelated to the angular reflection. The arbitrarily large transverse multiplicity contradicts finite rank. The overall minus sign from the true normal derivative datum \(-q_A h\) leaves a real projected rank unchanged. Finitely many imposed control conditions remove at most finite rank.

For a positive-area measurable observation set \(D\), suppose a projection there has finite rank, even after those conditions. Its kernel on the control space has finite real codimension. For any two outputs \(u,v\) of this kernel, the real analytic function \(\Im(\bar u v)\) on the connected sphere vanishes almost everywhere on \(D\). A nonzero real analytic function has area-zero zero set in local analytic charts, so the function vanishes identically on \(S^2\). Thus all those outputs lie pointwise in a common real line field on the full sphere. A measurable representative is obtained by choosing a countable uniformly dense subset of their image in \(C(S^2;\mathbb C)\), taking the normalized first nonzero value at each point, and setting it equal to one where all vanish. This would annihilate a cofinite space of controls on the full sphere, a contradiction. The physical \(F_A\) is nonzero as a real analytic angular function: zero far field would force zero scattered field and the nonvanishing incident plane would violate the wall trace. Its zero set has area zero. Using \(\ell=-iF_A/|F_A|\) where it is nonzero and multiplying the projection by \(2|F_A|\) gives exactly the intensity derivative, preserving infinite rank. For joint complex evaluation, after previously imposed point values the same measurable-line argument gives a receiving direction where the available complex values span both real dimensions. Induction gives full rank at some tuple, hence at an open dense set by the nonzero real analytic evaluation determinant for the selected controls. These arguments take place on the actual amplitude sphere, without passing a phase projection through a large-radius limit.

**An actual local change eliminates every exposed smooth zero patch in a fixed box.** On a regular disk take Cartesian coordinates \(x=(z,s)\), with fixed unit vertical direction \(\xi\) transverse to the disk. Fix unit \(\alpha\in\mathbb C\) such that \(\partial_s\Re(\bar\alpha U_A)\) has a strict uniform sign on a sufficiently small closed box. The zero real quadrature is a graph over an open rectangle with compact closure in the chart; choose the vertical top and bottom so it crosses each column strictly between them. Small variations on the remote input disk leave this a fixed fluid neighborhood. The true field is \(C^1\) in the finite shape parameters in every needed local smooth norm, by the fixed-domain outgoing inverse with a compactly supported shape diffeomorphism. It is analytic in the spatial coordinates. Thus the same real quadrature of \(U_{A_a}\) has a unique graph \(s_a(z)\) there, analytic in \(z\) and \(C^1\) in \(a\). Put
\[
                 r_a(z)=\Im\big(\bar\alpha U_{A_a}(z,s_a(z))\big).
\]
At zero its derivative along \(h\) is
\[
             D r_0[h](z)=
             \frac{\Im(\overline{\partial_s U_A}\,v_h)}
                       {\Re(\bar\alpha\,\partial_s U_A)}
                \bigg|_{(z,s_0(z))}.
\]
This follows by differentiating the real trace zero to eliminate \(\partial_a s_a\). The numerator contains \(\partial_s U_A=(\xi\cdot\nu_B)q_B\), with nonzero real normal factor. Pick \(m\) points on the graph where the phase evaluations are independent, and choose \(m\) smooth real controls on the given input patch making this derivative matrix invertible. Hence \(\max_i|r_a(z_i)|\ge c|a|\) on a small parameter ball, by differentiability and invertibility at zero. For \(a\ne0\), \(r_a\) is not identically zero on the connected rectangle. Its real analytic zero locus has dimension at most one. All full complex zeros in the box must lie over that locus on the unique real graph. Uniform lower and upper bounds for the vertical derivatives of the real quadrature (in modulus, bounded below) and of the imaginary quadrature (bounded above) show
\(\inf_s|U_{A_a}(z_i,s)|\ge c'|r_a(z_i)|\). Indeed when \(|s-s_a(z_i)|\) exceeds a small fixed constant times \(|r_a(z_i)|\) the real part gives the bound; otherwise the imaginary part at the graph loses at most half its modulus. A smooth exposed rival patch would give a full two-dimensional zero disk there by Rellich on its own unbounded common exterior, impossible. No field in a hidden fluid was transported in this step.

## Dependencies

The full proofs of the abstract phase obstruction and of the original exposed-contact dichotomy accompany this packet. The old archive's real range calculation ca5bd8b5e32425123a5b606df905b4425eb55a7d, Section 8, explicitly left rank on a specific closed outer wall open. The recent two-wall positive-support perturbation estimates concern sign-controlled profiles, not infinite independent real phase variations from a buried patch. This result has no implication that an isolated physical match exists, and the original unrestricted CB alternatives remain open.



# Complete supporting proof for the operator estimates and the real rank argument

# Real shape variations have infinite phase rank on every complete enclosing surface

## Statement

Fix an original nonempty bounded smooth sound-soft solid \(A\subset\mathbb R^3\) with connected material, compact connected embedded one-sided wall and connected own exterior. Use one preassigned plane \(p_d=e^{ikd\cdot x}\), \(k>0\), \(|d|=1\), of coefficient one. Let \(U_A\) be its true total and \(q_A=\partial_{\nu_A}U_A\). Throughout, both surface normals point out of the respective materials. On any prescribed nonempty open disk \(Y\subset\partial A\) allow real smooth normal velocities \(h\) supported compactly in \(Y\). The physical shape derivative \(v_h\) is the outgoing solution with boundary trace \(-q_A h\).

Let \(B\) be any original smooth solid with \(\bar A\subset B\); put \(\Gamma=\partial B\). Its topology, size and positive clearance are arbitrary. For **every** measurable unit complex function \(\ell\) on \(\Gamma\),
\[
 C_c^\infty(Y;\mathbb R)\longrightarrow L^2(\Gamma;\mathbb R),\qquad
                h\longmapsto \Im(\bar\ell\,v_h|_\Gamma)                       \tag{1}
\]
has infinite real rank. In particular on a nonempty relatively open part of this specific enclosing surface the map \(h\mapsto v_h(x)\) attains the whole complex plane over the reals. Any prescribed finite number of real linear restrictions on the smooth controls leaves (1) of infinite rank. No holding fixed of the incident amplitude, frequency or direction is relaxed.

If \(\Gamma\) is real analytic, then for every \(m\) there is an open dense set of \(m\)-tuples in \(\Gamma^m\) on which the simultaneous map \(h\mapsto(v_h(x_1),\ldots,v_h(x_m))\) is onto \(\mathbb C^m\) over the reals. The tuple can therefore be selected in any prescribed product of open wall disks. The same holds after any fixed finite list of real homogeneous linear restrictions on \(h\).

If \(A,B\) are a putative *actual* strictly nested pair with equal full complex far field at the one prescribed plane, no assumption of analyticity of the competitor is needed in this last conclusion. On its whole wall let \(q_B=\partial_{\nu_B}U_A=\partial_{\nu_B}U_B\). The unresolved physical operator in the archived real boundary-control calculation satisfies
\[
             h\longmapsto \Im\big(\overline{q_B}\,v_h|_\Gamma\big)
                \quad\hbox{has infinite real rank on every open wall disk}.       \tag{2}
\]
At arbitrarily many generic wall points, independent residuals in this phase cannot be canceled to first order by arbitrary real motions of the outer wall. The same infinite-rank conclusion in the quotient persists if variations of \(k,d\) are allowed, because they contribute at most three real directions. It is a conclusion about a stipulated positive-clearance configuration, not an exclusion of an isolated pair. The kernel or cokernel of (1) is not asserted to be finite.

## Proof

We first prove the wave propagation identities needed at the real frequency, including at Dirichlet shell eigenvalues. Write \(\Gamma_0=\partial A,\ \Gamma_1=\Gamma\). Let \(P^\pm:L^2(\Gamma_0)\to L^2(\Gamma_1)\) denote the trace on the outer wall of the outgoing or incoming exterior Dirichlet solution for an arbitrary complex inner trace. The kernels are \(P^\pm(x,y)=\partial_{\nu_A(y)}G_A^\pm(x,y)\), \(x\in\Gamma_1,\ y\in\Gamma_0\), with \((\Delta+k^2)G=-\delta\). They are smooth on the separated compact product and are complex conjugate. Thus each \(P^\pm\) is Hilbert-Schmidt. Both are injective with dense range. For injectivity, zero outer trace eliminates the wave in the exterior of \(B\) by radiation uniqueness, then everywhere in \(G_A\) by continuation. The recovered inner Dirichlet datum is zero. For an \(L^2\) datum the Poisson representation has that datum as its weak trace. One can see this by transposition: for a compactly supported \(L^2\) volume load in a fixed ball the local opposite-radiation Dirichlet resolvent is bounded into \(H^2\) near the smooth wall, so its conormal in \(L^2(\Gamma_0)\) is bounded by the norm of the load. Green's identity therefore bounds the local \(L^2\) norm of the Poisson field by its \(L^2\) boundary datum. Approximation by smooth data preserves the Green testing identity against smooth compact collar functions with zero wall value. Their conormals can be prescribed arbitrarily in \(C^\infty(\Gamma_0)\) using a normal linear cutoff, which proves the weak-trace assertion. For density, if a trace on \(\Gamma_1\) is orthogonal to the range, form its opposite-radiation single layer on \(\Gamma_1\) using \(G_A^\mp\). It has zero Cauchy data on \(\Gamma_0\). The shell \(B\setminus\bar A\) is connected: a path in \(B\) from any of its points to \(A\) meets the connected full exterior collar of \(\partial A\) inside \(B\) before entering \(A\). Continuation makes the layer zero in the shell. Its trace on \(\Gamma_1\) is continuous in the Sobolev sense. Radiation uniqueness outside \(B\) then makes its exterior value zero, so its normal jump and hence its density are zero.

There is a bounded invertible \(H:L^2(\Gamma_1)\to L^2(\Gamma_1)\) such that
\[
                     P^+=H P^-,\qquad H-I\ \text{is trace class}.              \tag{3}
\]
Let \(\Lambda_1^\pm\) be the exterior outgoing and incoming Dirichlet-to-Neumann operators for \(B\), with the same outward-from-material normal. Their difference is smoothing. Indeed \(\Lambda_1^-=(\Lambda_1^+)^*\) on smooth traces by the incoming-outgoing Green identity. The polarized flux identity gives \((\Lambda_1^+-\Lambda_1^-)/(2i)= k E^*E/(16\pi^2)\), where \(E\) is the outgoing Dirichlet-trace-to-FF4 operator (the FF4 outgoing coefficient is \(e^{ikr}F/(4\pi r)\)). The kernel of \(E\) is smooth on \(S^2\times\Gamma_1\) by the fixed smooth obstacle Green representation, or by reciprocity with the smooth plane-wave conormal. Thus the difference extends to a smoothing trace-class operator on \(L^2\). Let \(S_A^+\) now denote the *trace on \(\Gamma_1\)* of the single layer on that wall with outgoing Green kernel of \(A\). It is bounded on \(L^2(\Gamma_1)\): the only diagonal singularity is the ordinary integrable \(1/(4\pi|x-y|)\) on a smooth compact surface. Put
\[
                   H=I+S_A^+(\Lambda_1^+-\Lambda_1^-).
\]
Given smooth inner trace \(f\), keep its incoming solution in the shell and continue its trace \(g=P^-f\) outside \(B\) by the outgoing exterior solution. The outer-minus-inner normal jump at \(\Gamma_1\) is \((\Lambda_1^+-\Lambda_1^-)g\). Adding the outgoing single layer with this density cancels the jump since a positive density has jump minus that density. Its trace on \(\Gamma_0\) is zero. The glued field is the outgoing Dirichlet solution for \(f\) at \(A\), proving (3) on a dense class. Reversing the two radiation signs gives \(H'=I+S_A^-(\Lambda_1^--\Lambda_1^+)\) with \(H'P^+=P^-\). By the two dense ranges \(H'H=HH'=I\). This proof uses no Dirichlet inverse on the bounded shell.

Every disk \(Y\) contains a smaller disk on which \(q_A\ne0\) and the phase map \(m=q_A/\bar q_A\) has a regular point. Indeed if the conormal vanished on any wall disk the total would have zero Cauchy data there; if it took values in one fixed real line on such a disk a fixed real quadrature would have zero Cauchy data. Extension by zero locally and unique continuation rule out both cases. No real quadrature can vanish in the entire true exterior: on distant points along incident-axis lines that quadrature of the plane takes values of modulus one, whereas the scattered wave decays. Thus on any sufficiently small disk avoiding zeros a smooth phase cannot be constant on any open subdisk. Its differential is nonzero somewhere. Choose a smaller relatively compact coordinate rectangle \(Y_0\subset Y\) about such a point with \(|q_A|\) bounded below and, in coordinates \((s,t)\in J\times L\), \(m=e^{is}\), where \(J\) is an open arc of positive length less than \(2\pi\), \(L\) a nonempty interval. The surface measure has a smooth positive density.

Write \(K=P^-|_{Y_0}\) with extension by zero from \(L^2(Y_0)\). This is an injective Hilbert-Schmidt map. Suppose (1) had finite real rank already for smooth controls supported inside \(Y_0\). The sign of \(v_h\) is irrelevant. On real \(h\) the complex-linear operator
\[
            P^+(q_A h)-\ell^2 P^-(\bar q_A h)
             = 2i\ell\,\Im\big(\bar\ell\,P^+(q_A h)\big)
\]
therefore has finite-dimensional image on those controls. By complexification and density its complex \(L^2(Y_0)\)-operator has finite rank. Division by \(\bar q_A\) on \(Y_0\) and (3) give
\[
       K M=QK+R,\qquad M f=m f,\qquad Q=H^{-1}M_{\ell^2},                     \tag{4}
\]
where \(R\) has finite rank \(r\) and \(M_{\ell^2}\) denotes multiplication by \(\ell^2\). The angular symbol \(M\) in (4) is unitary on \(L^2(Y_0)\). Since \(H^{-1}-I\) is trace class and \(|\ell|=1\), \(Q\) is bounded invertible with \(Q^*Q-I\) trace class.

We give the operator obstruction explicitly. Set \(D=K^*K\), \(D_1=M^*DM\), \(D_2=K^*Q^*QK\). For \(\epsilon>0\) put \(p_\epsilon(D)=D(D+\epsilon I)^{-1}\). These are positive trace-class contractions since \(D\) is trace class, and tend strongly to \(I\) as \(\epsilon\downarrow0\) by injectivity. Formula (4) gives \(\operatorname{rank}(D_1-D_2)\le2r\): expand the difference as \((QK)^*R+R^*(QK+R)\). The resolvent identity gives the same rank bound for \(p_\epsilon(D_1)-p_\epsilon(D_2)\), of operator norm at most one as a difference of positive contractions.

Moreover \(\|p_\epsilon(D_2)-p_\epsilon(D)\|_1\to0\), where the subscript denotes trace norm. Its difference, with the indicated order, equals
\[
 \sqrt\epsilon(D+\epsilon I)^{-1}K^*
   (Q^*Q-I)\,K(D_2+\epsilon I)^{-1}\sqrt\epsilon .
\]
The left factor and its adjoint are uniformly bounded and converge strongly to zero, by polar decomposition of \(K\) and the spectral multipliers \(\sqrt{\epsilon\lambda}/(\lambda+\epsilon)\). The right factor is uniformly bounded, by \(K=Q^{-1}(QK)\) and the same estimate for \(QK\). Finite-rank approximation to the middle trace-class factor now proves trace-norm convergence. Consequently
\[
            \limsup_{\epsilon\downarrow0}\|[p_\epsilon(D),M]\|_1\le2r .      \tag{5}
\]

To contradict (5), identify \(L^2(Y_0)\) unitarily with \(L^2(J,ds/(2\pi))\otimes L^2(L,dt)\) by removing the smooth density; \(M\) is multiplication by \(e^{is}\) on the first factor. On the full circle let \(S\) be multiplication by \(e^{is}\) and \(P_+\) projection on the Fourier modes \(n\ge0\). Then \([S,S^*P_+]\) is the negative rank-one projection on the mode \(n=-1\), as is checked on \(e^{ins}\). Compress \(S^*P_+\) to \(L^2(J)\) by extension by zero followed by restriction. Since the arc projection commutes with \(S\), its commutator with the arc multiplication is the same compressed rank-one operator. Its trace is \(-|J|/(2\pi)\) and the compressed test has norm at most one. Tensor this test with a rank-\(N\) orthogonal projection in \(L^2(L)\), giving a contraction \(Y_N\). Then \([M,Y_N]\) has finite rank and trace \(-N|J|/(2\pi)\). By strong convergence of \(p_\epsilon(D)\) and cyclicity of the trace,
\[
 \frac{N|J|}{2\pi}
   =\lim_{\epsilon\downarrow0}
       \left|\operatorname{Tr}\big(p_\epsilon(D)[M,Y_N]\big)\right|
   =\lim_{\epsilon\downarrow0}
       \left|\operatorname{Tr}\big([p_\epsilon(D),M]\,Y_N\big)\right|
   \le 2r .
\]
The interval \(L\) supplies arbitrarily large \(N\). This contradicts finite rank and proves (1) on arbitrary input patches. Restricting the controls further by finitely many real linear conditions alters their algebraic image by at most finite codimension.

For the evaluation assertions, work in any such finite-codimensional space of smooth controls. If the real values of its outputs had dimension at most one at every \(x\), choose measurable lines containing those values: choose a countable dense subset of the output functions in their uniform norm and at each point take the line of the first nonzero value, or a fixed line if all vanish. Such a dense subset exists as \(C(\Gamma)\) is separable. A measurable unit representative \(\ell\) gives zero projection on the restricted space and hence finite-rank projection on all controls. This contradicts (1). Thus two outputs have nonzero real determinant at some point, and on a disk by continuity. Impose vanishing of all complex evaluations already selected as extra real linear constraints and repeat. Induction supplies a tuple with full simultaneous rank, since the next evaluation is surjective on the kernel of the preceding evaluations. With an analytic \(\Gamma\), the outputs for fixed smooth controls are analytic in the open fluid of \(A\), and their restrictions are analytic on the wall. Choose \(2m\) controls exhibiting full rank at that tuple. Their real evaluation determinant is analytic on connected \(\Gamma^m\), so full rank holds on an open dense set.

For a true strict match the true \(A\)-field is analytic across \(\Gamma\) and vanishes there. In any compact coordinate box in that fluid, the analytic common zero set is subanalytic of dimension at most two by unique continuation. In its open regular two-dimensional locus the compact smooth wall is relatively closed and locally open wherever it meets a stratum. Thus it takes entire connected regular sheets, locally finitely many; its remaining points are limits of these, since the lower-dimensional locus cannot contain a wall disk. Taking smaller boxes to discard their artificial edges makes the wall locally subanalytic. In a graph chart a smooth subanalytic graph is analytic by Tamm’s theorem (van den Dries and Miller, https://doi.org/10.5802/aif.1438). This is also the compact-sheet recognition in the archived full proof of enclosure classification. The analytic \(q_B\) does not vanish on any disk and is nonzero almost everywhere. Choose \(\ell=q_B/|q_B|\) there, with any values at its zeros. Multiplication by \(|q_B|\) is injective on \(L^2\); hence (2) has infinite rank globally. All its smooth-control images are real analytic, so restriction to any open disk is injective on this image by continuation. For the physical marked wall trace the first variation equals \(v_h(x)+h_B(x)q_B(x)\) when the outer wall moves with real speed \(h_B\). The imaginary projection in (2) kills the second term pointwise. Choose full-rank tuples with \(q_B\) nonzero at every point, an open dense condition. The imaginary coordinates there can be prescribed independently. Derivatives in the three experiment parameters add only a finite-dimensional subspace of the residual space. These facts establish the stated scope without asserting persistence or absence of an exact original match.

## Prior work and sources

The full archived proof at Git object ca5bd8b5e32425123a5b606df905b4425eb55a7d, especially Sections 2, 5 and 8, established the smooth real boundary operator, the physical adjoint constraint, rank at generic points of the *three-dimensional fluid*, and left the prescribed complete outer wall undecided. Its accepted-scope report is 33f05166092605f14aa9a5c19e1a02b48179888f. B001, 08c8a9319b2bbf59013724132c151dd5bce025d7, gives the constant adjoint obstruction at a genuine root. Infinite rank here is compatible with that obstruction and supplies neither dense range nor an exact nonlinear counterpair. The classification and full smooth-wall analyticity proof are in all-smooth-enclosing-rivals-and-uniform-exposed-curvature-for-an-analytic-reference.md and its accompanying complete packet. For the standard exterior Dirichlet layer argument see R. Kress, *Boundary integral equations in time-harmonic acoustic scattering*, Section 1, https://doi.org/10.1016/0895-7177(91)90068-I. The trace-class and Fourier commutator argument above is proved explicitly.



# Original geometry, with full proof and hidden-fluid conventions

---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.
