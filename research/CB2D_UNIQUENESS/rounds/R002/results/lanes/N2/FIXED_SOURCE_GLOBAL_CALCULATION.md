# A distinct fixed-source global calculation: complex moments and high modes

R002 N2 author derivation; RH_MODE=RETHLAS_ONLY. This route keeps exactly p=exp(ik d dot x), all signed angular modes, and the original densities. It does not prove N2. It is independent of the positive-unitary-path calculation and uses no wall reflection.

## 1. Exact complex-direction comparison and its loss of source information

Assume, only for testing a hypothetical strict nested pair, that U=U_- vanishes on Gamma_+. Put A=D_+ minus closure(D_-), q_-=partial_nu- U and q_+=partial_nu+ U. The field on G_+ is the actual U_+ by exterior uniqueness, so these are the actual original two sources.

For any zeta in C² with zeta dot zeta=-k², v_zeta=exp(zeta dot x) solves Helmholtz. Green's identity in the complete annulus, whose inner outward normal is -nu_-, gives

    integral_(Gamma_+) exp(zeta dot y) q_+(y) ds
      - integral_(Gamma_-) exp(zeta dot y) q_-(y) ds = 0.       (1)

This includes every complex observation direction and every derivative along the characteristic curve. It is exact, not asymptotic. But (1) follows for every annular Dirichlet eigenfunction, whether or not its incoming angular source is the prescribed atom.

Indeed, extend U|A by zero to w on the plane. Since its complete Dirichlet trace is zero,

    (Delta+k²)w = q_- delta_(Gamma_-) - q_+ delta_(Gamma_+).   (2)

The sign follows from -partial_nA U on each component. With Fourier convention hat f(xi)=integral exp(-i xi dot x)f(x)dx,

    hat(q_+ delta_+ - q_- delta_-)(xi)
       = (|xi|²-k²) hat w(xi).                               (3)

All quantities are entire in complex xi. Thus restriction to the complex characteristic shell cancels the factor identically. Complex growth of (1) cannot by itself recover a strict support gap: the exact cancellation is supplied by the full shell eigenfunction. This is not a physical counterexample; it identifies the information lost when the two physical source representations are subtracted.

## 2. A source-specific longitudinal moment exposes the missing volume term

The fixed p can be used without inventing an extra illumination. Let e be any real constant vector and test the same annulus against

    v(x)=(e dot x) conjugate(p(x)).

Since L v=-2ik(e dot d) conjugate(p), Green's identity gives

    integral_(Gamma_+) (e dot y) conjugate(p)q_+ ds
      - integral_(Gamma_-) (e dot y) conjugate(p)q_- ds
       = 2ik(e dot d) integral_A U conjugate(p) dx.           (4)

For e perpendicular to d, the right side is zero and this is a tangential observation-direction derivative of the given far field. For e=d, it exposes an unknown complex shell volume integral. It is not a derivative along the fixed-frequency observation circle and cannot be set to zero from the single given column. The complete source has therefore not disappeared magically: it remains in precisely the term on the right of (4).

For comparison, the ordinary real dilation identity gives

    integral_(Gamma_+) (y dot nu_+) |q_+|² ds
      - integral_(Gamma_-) (y dot nu_-) |q_-|² ds
       = 2k² integral_A |U|² dx >0.                         (5)

To derive (5), take the real part of L U=0 against y dot grad conjugate(U), integrate by parts, and use U=0 on both boundary components. In two dimensions the gradient bulk coefficient is zero and the displayed mass term remains. Formula(5) is compatible with the equality of the unweighted translation-pressure vectors; it supplies no equality of the weighted boundary terms from the original far field. There is no extra input-frequency derivative available to remove its right side.

Thus neither complex shell moments nor a direct source-specific affine test closes the gap. The first unjustified line would be erasing the right side of (4), or assigning a sign to its complex volume integral from p alone.

## 3. Exact all-index disk calibration using the ORIGINAL unit source

This calculation tests a possible global capacity invariant; it does not replace the arbitrary nested branch by disks. Rotate coordinates so d has angle alpha and let the original material be the disk of radius a centered at zero. Separation gives, for every integer m,

    U_m(r)=i^m exp(-im alpha)
       [J_m(kr)-J_m(ka)H_m^(1)(kr)/H_m^(1)(ka)].

The original normalization in the problem implies that an outgoing coefficient c_m H_m^(1)(kr) has far-field coefficient -4i i^(-m)c_m. Hence

    F_m=4i exp(-im alpha) J_m(ka)/H_m^(1)(ka),
    q_m=-2i i^m exp(-im alpha)/(pi a H_m^(1)(ka)).             (6)

The second formula is the full source Wronskian, with the unit amplitude and m=0 retained. As m tends to positive infinity at fixed ka,

    J_m(ka)=(ka/2)^m/m! (1+O(1/m)),
    H_m^(1)(ka)=-i (m-1)! (2/(ka))^m/pi (1+O(1/m)).

Consequently

    F_m=-4pi exp(-im alpha)(ka/2)^(2m)/(m!(m-1)!)(1+O(1/m)).  (7)

The normalized 2m-th root recovers ka/2 for a disk. This looks tempting as a strictly inclusion-monotone capacity surrogate, but it depends on circular diagonalization.

The fixed-argument estimates here can be checked directly: divide the defining J_m series by (ka/2)^m/m!; its j>=1 remainder is O(1/m). The integer-order Y_m formula from the order limit has leading finite-sum term -(m-1)!(2/(ka))^m/pi. The remaining finite-sum terms have total relative size O(1/m), and its J_m/log/digamma terms are smaller by factorial factors. Thus H_m=J_m+iY_m has the displayed leading term. No large-k asymptotic or uniformity in a moving physical radius is being assumed.

## 4. An exact analytic outward perturbation destroys the same high-mode scale at first order

Let z=exp(i theta). The actual q from(6) has a Laurent series analytic on C minus {0}, because its positive and negative coefficients have factorial decay. Choose 0<rho<1 such that q(z=1/rho) is nonzero. Such rho exists: otherwise the analytic function q would vanish on a real interval and hence identically, contradicting zero-Cauchy uniqueness for the actual nonzero source.

Choose the strictly positive real-analytic normal speed

    h(theta)=(1-rho²)/(1-2rho cos(theta)+rho²)
            =sum_(n in Z) rho^|n| exp(in theta).

The radial walls r=a+t h(theta) are legal, strictly nested outward perturbations for sufficiently small positive t. No same-data condition is asserted. Their physical shape derivative has boundary -h q, so its outgoing and far-field coefficients are exactly

    dot F_m=4i i^(-m) (h q)_m/H_m^(1)(ka).                  (8)

The convolution satisfies

    (h q)_m/rho^m
       = sum_(l<=m) q_l rho^(-l)
          + sum_(l>m) q_l rho^(l-2m)
       -> q(1/rho) !=0.                                    (9)

Factorial decay justifies both the limiting Laurent sum and the vanishing tail, with no finite mode truncation. Therefore

    dot F_m = -4pi i^(-m) q(1/rho)
                 (rho ka/2)^m/(m-1)! (1+o(1)).             (10)

This derivative has a SINGLE factorial scale; the unperturbed disk column(7) has a DOUBLE factorial scale. The source is still exactly the same unit plane wave, and h is positive and analytic. The new high-mode scale comes from a genuine boundary multiplication h q, not a freely assigned wall density or different incident source.

### Exact limitation of this test

Equations(8)--(10) are an exact derivative calculation and an exact asymptotic. They refute any claim that the disk's double-factorial coefficient bound is preserved by physical shape differentiation with a locally uniform bound at that scale. They do not by themselves prove a precise growth law for the nonlinear far field at every fixed t>0, and they do not refute an arbitrary more subtle capacity-recovery theorem. Claiming that stronger consequence would require a uniform complex-t estimate or a separate nonlinear singularity argument.

This is why the naive single-column capacity route does not presently give the required arbitrary-geometry N2 mechanism. A genuinely geometric invariant would have to retain the full mode coupling and the source-specific cancellations, not just the disk asymptotic.

## Dependencies, first open arrow and reproducibility

Dependencies are direct weak zero extension, Green identities, the exact original source normalization, the all-index Bessel Wronskian, and fixed-argument large-order Bessel estimates obtainable from their defining series. No external uniqueness result is imported. Native theorem searches for a general capacity invariant and shell-source support theorem did not return a usable theorem; their actual returns are in raw/search_0003.json and search_0004.json.

The branch still requires a physical fixed-source property excluding delta_alpha from the actual nested comparison kernel. This file supplies a distinct global calculation and exact failure diagnosis, not a renamed proof of that exclusion.

Reproduce(1)--(4) with the annular normal signs, derive(5) by dilation integration, derive(6) from the Wronskian and far-field prefactor, and check(9) directly from the Poisson-kernel Fourier series. There are no numerical claims.
