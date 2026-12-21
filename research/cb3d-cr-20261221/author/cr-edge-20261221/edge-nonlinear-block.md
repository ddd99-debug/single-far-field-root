# Nonlinear pressure blocks on one actual envelope

## HN1. Result

Use HP in the actual physical pressure parameter $q$. Fix a signed real analytic member of the finite construction SN with the low data in HS. Its true exterior experiment, the chamber doublet, the three buried spectral adjustments and the two interior frame tests are fixed in advance. Take $1/2<\sigma<1$, $\delta=M^{-\sigma}$, and $K=\lfloor M^\varepsilon\rfloor$ as in HP. For an even $n$, let the reading be the $K+1$ real even Fourier coefficients of each component of the actual pressure coefficient multiplying
$$
                             q^{n-1}(\log q)^0 .
$$
Use the same sign, scaling and conormal direction on the actual exterior and chamber readings. The choice includes the original physical conormal after the fixed scaling. No higher-log term is combined with the reading. The fields themselves include all powers and logs.

**Theorem HN.** A constant $A_*>0$ can be chosen so that for every sufficiently large even $M$ one can change the buried wall of this same fixed member, keeping its entire envelope and its prescribed plane unchanged, to satisfy simultaneously the following exact conditions.

* For all even $2\le n<A_* M/\log M$ the indicated chamber readings are unchanged from the fixed member.
* For all even $A_* M/\log M\le n\le M$ the indicated chamber readings agree with the readings of the **actual exterior**.
* The complete doublet, the frame tests and the neighboring spectral gaps persist. The far three real retunings and the wall changes cost at most $C_a e^{-cM}$ in every fixed smooth order $a$. Outside the retuning supports the changed wall is supported within $\delta/2<s<2\delta$ as in HS. In particular the signed analytic boxes of FR of radius $R=c_0\delta$ are unchanged, and $M R\to\infty$.

In the second item one may instead prescribe arbitrary real readings of size at most $C_0^n n^{n/2}$ at each listed grade, for a fixed $C_0$, with adjusted constants. The result is not by successive changes to the preceding member. Each new room is made directly from the one fixed seed. The unchanged readings at low grades need not agree with the exterior except at grades where this is known at the seed. The theorem does not give vanishing pressure discrepancy jets through $M$.

## HN2. Uniform normalized nonlinear estimates

Use the finite profile space in HS7 with its Euclidean coefficient norm and real cutoff. The coefficient degrees are $O(M)$. On its support every basis function has all fixed derivatives bounded by fixed powers of $M$ times constants depending on the derivative order, because $|t-1|<1/4$. The number of coefficients is polynomial in $M$. Extend each profile to a wall variation as in HS1 by a fixed local graph construction scaled at $\delta$ in the transverse variables and held off the other wall. For example in a chart of the first wall multiply the increasing-$q$ displacement by a normal-coordinate cutoff equal to one there and zero at distance $c\delta$ for sufficiently small fixed $c$. The two boundary images stay separated. All real graph costs through any fixed order are bounded by $C_a M^{C_a}$ times the coefficient norm, before retuning.

There is a complex coefficient ball of radius at least $c M^{-C}$ on which the pullback and the three compensations give holomorphic pairs with uniformly bounded energy. Here and in what follows the two real components are complexified separately. To verify this, use the bordered form with the two fixed dual frame tests in untouched interior sets. For a core perturbation small in $W^{1,\infty}$ the metric and density are analytic in the input on this ball by the Jacobian formula. On a fixed smaller ball of this norm the bordered inverse is uniformly bounded by a Neumann series about the fixed inverse. Its symmetric two by two matrix of remaining equations is analytic, and its derivative in the three remote parameters is invertible by the fixed spectral condition. The analytic implicit function theorem in this fixed form neighborhood, or a contraction using its fixed derivative, gives the compensations. The analytic functions and radii here use the real base member only. Restriction to the finite spaces costs only the polynomial change of norm just given. The real compensated fields are the actual physical pair, and for small real changes the spectral gaps and the wall conditions persist by the fixed neighborhoods of the base member and continuity of the Dirichlet forms.

On this complex ball all fields, denoted $V$, solve the unchanged **real operator** on a fixed fraction of the inner collar $r<c_3\delta$, with zero side values. Let $\mathcal N_M$ be the finite vector of normalized nonlinear readings, using exactly the factors of (HP.1), subtracting the base readings. We claim
$$
                     \sup_{\text{ball}}\|\mathcal N_M\|_2\le C^M.
                                                               \tag{HN.1}
$$
To see this, take a unit dual vector for (HP.1) and transform by HP3 to the cylinder tests, which have collective norm at most $C e^{C K}$ on a fixed strip. Evaluate each cylinder by Green's formula on the unchanged inner collar, using the raw $\Xi_{n,\psi}$ of (HS.7). On the real annulus $c_3\delta/4<r<c_3\delta/2$ its value and its first derivatives in log radius, transverse argument and angle have scaled $L^2$ norm at most
$$
                         C^{n+1}e^{C K}\delta^{-n}
$$
by (HS.8), as in (HS.11). The first derivatives of $V$ in those variables with the usual radial energy weights are bounded in the annulus by the energy norm. The value of $V$ with respect to log radius and argument is also bounded there by angular Poincaré from the zero side values. Consequently the absolute value of the surface pairing averaged over these radii in $d\log r$ is bounded by the same displayed expression times a fixed constant. The Jacobian and inverse metric in the straight chart have bounded coefficients, with the radius in the surface density paying for the transverse derivative. The bulk term up to that surface costs at most $C^{n+1}e^{C K}(1+n)^{n/2}$ by (HS.9) and the uniform energy bound. There are no face terms. The subtracted base field satisfies the same estimates. Each normalized quantity after multiplication by $\delta^{n-1}/n$ is at most $C^M$ since $\delta\sqrt M\to0$ and $K=o(M)$. Summation preserves the estimate. This calculation proves (HN.1) and holomorphy, since the averaged Green expression is a continuous linear functional of the inner field in energy, with fixed tests depending on $M$. It makes no uniform smoothness assumption on the field at a moved annulus.

## HN3. A genuine ball and the target readings

By (HN.1) and Cauchy's inequality the second derivative of the measurement map has norm bounded by $e^{C M}$ on a smaller ball. One may take two unit directions and use a bidisk with radius a fixed fraction of the original polynomial radius to get the operator estimate. The real linear right inverse $B_M$ of the derivative at zero has coefficient norm at most $e^{CM}$ by the finite-dimensional construction in HS7 and HP5. Therefore there exist fixed $a,b>0$ such that every real target vector of normalized increments of norm at most $e^{-a M}$ is realized by a real coefficient vector of norm at most $e^{-b M}$.
 In detail write $\mathcal N_M(B_M z)=z+R_M(z)$. On a real ball $|z|\le e^{-a_0 M}$ the remainder has Lipschitz constant at most $1/2$ for sufficiently large $a_0$, by the second derivative bound and $R_M'(0)=0$. This ball maps by $B_M$ into the preceding complex ball. For $|f|\le e^{-a_0 M}/2$ solve $z=f-R_M(z)$ there by contraction, increasing $a_0$ once to ensure the desired positive $b$.

On the fixed seed both the actual chamber and exterior pressures have unscaled readings of size bounded by $C^n n^{n/2}$. This follows from the ordinary coefficient estimate of (HS.16) with index zero for the actual regular field and relative degree $n$ for the ray derivative. For the exterior use its two analytic sides in the same Mellin calculation, with $k_3=+1/4$ and equal quartic coefficients. There is no singular input, and (HS.11) follows from the actual bounded local energy and angular regularity as in FR2. An analytic scalar factor and the change to $q$ preserve the estimate by the Cauchy bound at the end of HP5. The ordinary coefficients include the correct constants induced by earlier log terms. The right side also bounds each individual Fourier coefficient, irrespective of the reading index.

For $n\ge A_* M/\log M$ the required normalized increments are thus bounded by
$$
      C M^C C_4^n M^{-(\sigma-1/2)n}.
$$
There are only polynomially many entries. A sufficiently large fixed $A_*$ makes the full normalized norm at most $e^{-aM}$ for all sufficiently large $M$, since $\sigma>1/2$. Put the lower increments exactly zero and use the genuine ball just proved. The polynomial cost for every fixed real derivative is absorbed by the exponential smallness of the coefficient vector. The three compensations obey the same bounds by the fixed implicit function neighborhoods. This proves HN.

The first unpaid steps concern the low prefix and the angular tail on the **same** increasing sequence. There is no estimate here for feeding back subsequent moves from smaller radii into those readings at uniform nonlinear cost. The complete Robin loss, or an equivalent full pressure match, is not obtained.
