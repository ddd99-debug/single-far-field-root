# Proposition 407. Positive transmission through the interior zeros of one physical field

## statement

Let \(U\) be a true total on its connected own exterior \(G\), and put
\[
   \rho=|U|,\quad \theta=\arg U\pmod{2\pi},\quad b=\nabla\theta,\quad V=|b|^2
\]
on \(\rho>0\). Assign any finite values to the angular variables and \(V\) on the zero set for volume integrals. Let \(S\) consist of the interior regular zero faces, where locally the complex zero set is a smooth surface with \(\nabla U\ne0\). On these faces use both angles \(\alpha,\alpha+\pi\) of the two opposite normal derivatives, and \(Q=|\nabla U|\).

Use \(\Omega=G\), or an open subset with \(\rho=0\) on its finite boundary, with traces taken from the physical side. For \(s\) sufficiently large let \(\psi_{\Omega,s}\) solve
\[
   K_s\psi=h,\qquad K_s=-\Delta-k^2+(1+s)V
\]
with the form domain \(H^1_0(\Omega)\cap L^2(V\,dx)\). Take \(h\ge0\) smooth nonzero compactly supported in \(\Omega\cap\{\rho>0\}\). On the angle circle define the finite positive measures
\[
 \mu_{\Omega,s}=\theta_*(\rho V\psi_{\Omega,s}\,dx),\quad
 \gamma=\theta_*(\rho h\,dx),\quad
 \sigma_{\Omega,s}=\int_{S\cap\Omega} Q\,\psi_{\Omega,s}
                           (\delta_{\alpha}+\delta_{\alpha+\pi})\,dS .
\]
Then
\[
       (s-\partial_\theta^2)\mu_{\Omega,s}
                       =\gamma+\sigma_{\Omega,s}.                   \tag{407.1}
\]
In particular for every odd integer \(n\),
\[
          \int e^{in\theta}\,d\mu_{\Omega,s}
                    =\frac{\int e^{in\theta}\,d\gamma}{s+n^2}.        \tag{407.2}
\]
This is a transmitting equation. No extra Dirichlet condition on \(S\cap\Omega\) is imposed in \(K_s\).

For a hypothetical original match take \(E\) to be the unbounded common fluid and \(G\) one own exterior with a nonempty open protrusion of the other material into it. Use \(h\) supported in \(E\cap\{\rho>0\}\). The excess \(\mu_{G,s}-\mu_{E,s}\) has a continuous density everywhere strictly positive, invariant under the antipodal map. The same is true after applying any power of \(-\partial_s\). These assertions retain the whole physical field in the bounded portions omitted from \(E\).

## proof

The real and imaginary quadratures are independent on every open set by continuation and their traveling-plane asymptotics. In particular \(V>0\) almost everywhere, by real analyticity of the current, and \(V\to k^2\) uniformly at infinity. The form of \(K_s\) is coercive for large \(s\). Indeed the infimum of \(\|\nabla f\|_2^2+(1+s)\|\sqrt V f\|_2^2\) at unit \(L^2\) norm tends to infinity. Otherwise the \(V\)-term confines mass to a fixed ball, and local compactness after zero extension gives a unit limit vanishing where \(V>0\), impossible. Reserving half the two positive terms gives coercivity in the full form norm. The form space is complete by the two norms and almost everywhere subsequences. Zero-extension subspaces for \(\Omega\) have the same estimate. The weak equation has a unique solution, nonnegative by testing with its negative part. It has exponential decay in the form norm outside a large ball. Test with \(\psi e^{2\eta\min(|x|,L)}\), expand the gradient square of the weighted solution, and absorb \(\eta^2\) by coercivity for small fixed \(\eta>0\). The compact right side stays bounded independently of \(L\). This proves the assertion by exhaustion.

For smooth periodic real \(f\), the function \(u_f=\rho f(\theta)\), extended by zero at zeros, is locally Lipschitz, since its defining function of the complex argument is homogeneous of degree one with bounded angular derivative. In particular it has local finite form norm by \(\rho^2 V\le|\nabla U|^2\). Off zeros,
\[
 \Delta\rho=(V-k^2)\rho,\qquad \operatorname{div}(\rho^2 b)=0,\qquad
 K_s u_f=\rho V(s f-f'')(\theta).
\]
At a regular zero face write \(U=t A\) with smooth nonzero \(A\) in signed distance \(t\). The value of \(u_f\) is zero, and the sum of its derivatives into the two sides is \(Q(f(\alpha)+f(\alpha+\pi))\). Thus in the weak pairing the additional term on the right is
\[
                  -\int_S Q(f(\alpha)+f(\alpha+\pi))\psi\,dS.       \tag{407.3}
\]

Here are details justifying this calculation even at the residual zeros. The complement of the regular faces within the interior zero set is relatively closed and locally of zero \(H^1\) capacity. At zeros of a fixed real quadrature of order at least two use two independent gradients of derivatives of order one less, as in Proposition 231. Such gradients exist since the leading nonzero harmonic polynomial cannot be a power of one linear form. The corresponding strata lie on countably many smooth curves. At regular quadrature zeros use the restriction of the other quadrature to its analytic zero surface. This either gives an open face or has its zeros covered by countably many smooth curves by the first nonzero derivative argument. Curve pieces have zero capacity by logarithmic transverse cutoffs. On compacts we can cut away the closed residual with arbitrarily small \(H^1\) cost, using a finite subcover of neighborhoods chosen with summable costs. For a bounded test of compact support with finite form norm the cutoff converges in that norm along a subsequence by domination. More generally first truncate the amplitude of the test and cut off near the physical smooth boundary using its zero trace and the one-dimensional Hardy estimate on normal segments. The latter estimate follows by integration by parts of \(u^2/t^2\) and Cauchy–Schwarz, initially for smooth zero-trace functions. At infinity use the exponential bound for the tests here. All cutoffs can be chosen between zero and one and equal to one eventually on each compact part of \(S\), or with convergence there in trace almost everywhere. In particular for nonnegative \(\psi\) the formula with \(f=1\) gives finiteness of the face integral by Fatou, since the volume terms converge by Cauchy–Schwarz in the form norms and exponential decay. Domination by this integrable face density then proves (407.3) for general \(f\).

Equivalently one can apply the calculation on \(G\) with \(\psi_{\Omega,s}\) extended by zero. Its trace vanishes almost everywhere on \(S\setminus\Omega\) by \(H^1_0(\Omega)\) approximation and the local trace theorem on each smooth face. In the equation on \(\Omega\) it is legitimate to test with \(u_f\) times a large cutoff: it vanishes continuously on the finite boundary, and truncation where \(|u_f|\le\delta\) gives internal \(H^1_0\) approximation, using its bounded gradient on compact physical sets. Exponential decay permits removing the cutoff. Comparing the two pairings proves (407.1). This argument also proves that no singular angular measures were lost at the physical wall or the residual zeros. Odd Fourier modes kill (407.3), proving (407.2).

For \(E\) the required boundary zeros follow by continuity of the common field and the two physical Dirichlet traces, using equality only on \(E\). The smaller-domain solution extended by zero satisfies \(\psi_{E,s}\le\psi_{G,s}\) by testing the difference on \(E\) with its positive part in the reversed order. This test has zero Dirichlet trace in the \(H^1_0(E)\) sense even for irregular \(E\): approximate the smaller-domain solution by compactly supported functions and take the positive part of their differences from the nonnegative larger solution. The limit is in \(H^1_0(E)\) and its weighted integrability follows by domination. The same reasoning applies with ordered nonnegative right sides.

The protrusion provides an open regular face of \(\partial E\) inside \(G\). Indeed take a path in \(G\) from a point in the other material to the remote fluid. A first hit from the remote end on its closure lies on a smooth wall patch in \(G\), whose local exterior belongs to \(E\). The field continues analytically across it in \(G\), and its normal derivative cannot vanish on an open patch by Cauchy uniqueness. On a smaller regular disk the larger solution is strictly positive. Away from the closed residual set the potential is locally bounded, including across regular faces, and the remaining open domain is connected since a countable union of smooth curves cannot separate a three-dimensional open connected set (perturb a polygonal path in interior balls). The strong minimum principle applied locally propagates positivity from the source. Thus \(\sigma_{G,s}-\sigma_{E,s}\) is positive and nonzero. Convolution with the circle inverse of \(s-\partial_\theta^2\), having kernel
\[
          \sum_{j\in\mathbb Z}\frac{e^{-\sqrt{s}|\theta+2\pi j|}}{2\sqrt{s}},
\]
proves the strict density and antipodal assertions.

Finally the functions \(\psi_m=(-\partial_s)^m\psi/m!\) solve \(K_s\psi_m=V\psi_{m-1}\) for \(m\ge1\). This follows by the form inverse series since multiplication by \(V\) is bounded from the form space to its dual. They are nonnegative and ordered under the same domain inclusion, and have exponential form decay by induction using the weighted test above. The inverse series also converges in a small exponential weight: the same test bounds the solution with source \(Vf\) there by a constant times the weighted form norm of \(f\). Therefore differentiation is valid for \(\mu\); alternatively apply the same face calculation directly to \(\psi_m\). It gives for the divided derivatives of the measure difference the circle equation with right side the preceding divided derivative plus the nonnegative antipodal difference of (407.3) with \(\psi_m\) as weight, taken with positive sign. Iterating the positive circle inverse proves the assertion for every \(m\).

# Proposition 408. A sequence of angular weights detecting every interior zero face at linear multiplicity and fixed spectral depth

## statement

Fix once and for all a smooth \(2\pi\)-periodic function \(a\), taking values in \([0,1]\), equal to one in a neighborhood of zero and supported modulo the period in \((-\pi/2,\pi/2)\). Set
\[
        a_N(\theta)=N^{-2}+(1-N^{-2})a(2N\theta),\qquad N\ge2.
\]
For the actual physical field in Proposition 407 define on real functions in \(H^1_0(G)\cap L^2(V\,dx)\)
\[
 B_N[f]=\int_G\left\{|\nabla f|^2+
      \left[\left(1+\frac{a_N''(\theta)}{a_N(\theta)}\right)V-k^2\right] f^2\right\}dx .
                                                                    \tag{408.1}
\]
Only the quadratic form is needed. No lower semibound at singularities is assumed. Then exactly one of the following holds.

* There is no interior open common zero face. All the forms are nonnegative.
* There is an interior open common zero face. There are \(c>0\), \(N_0<\infty\) and a fixed bounded region such that, for every \(N\ge N_0\), a space of at least \(cN\) independent tests supported in that region satisfies
\[
                             B_N[f]\le-c\|f\|_2^2 .
\]
One can use smooth compact interior tests in this assertion, avoiding the residual singular zeros but passing through regular faces.

This applies on the complete own exterior, including when the nonzero components incident to the test face are unbounded or are the same component. Consequently the second alternative is necessary on every side of an original match into which the other material protrudes. It is not enough to use (408.1) on the measured exterior alone.

## proof

Away from zeros \(w=\rho a_N(\theta)\) is positive and satisfies the zero equation for (408.1) by the polar identities in Proposition 407. The corresponding ground-state identity is
\[
                     B_N[w f]=\int w^2|\nabla f|^2.                 \tag{408.2}
\]
If no face exists, the capacity argument in Proposition 407, with bounded truncations and cutoffs followed by approximation away from zeros, proves nonnegativity. For fixed \(N\) the coefficients multiplying \(V\) are bounded, so this approximation in the original positive weighted form norm suffices.

Suppose there is a regular face. On a small open disk of it choose a signed normal coordinate \(r\) and write \(U=r A\) with \(A\ne0\). A branch \(t=\arg A\) on the box has nonzero tangential derivative on a smaller face disk: otherwise the pressure would have constant phase on an open face and a real quadrature would have zero Cauchy data, impossible at infinity. Thus \(t\) is a smooth coordinate in the box as well as on the disk. We have \(V=|\nabla t|^2\) there by continuity, bounded below away from zero. On the \(r>0\) side \(\theta=t\) and on the \(r<0\) side \(\theta=t+\pi\). The coefficient of (408.1) is the same smooth function of \(t\) through the disk by \(\pi\)-periodicity. Choose a smooth nonnegative compact cutoff \(\zeta\) in the box, positive on a smaller product neighborhood on the disk, and a small fixed angular interval \(I\) strictly within its range there. Shrink the entire box so the \(t\)-range avoids \(I+\pi\) modulo \(2\pi\).

Use centers \(t_j=\pi j/N\) with cells \(|t-t_j|<\pi/(2N)\) contained in \(I\), working within a single lift of this interval. There are at least \(c_0 N\) of them for large \(N\). Take smooth \(2\pi\)-periodic cutoffs \(g_j\) supported in their respective cells modulo \(2\pi\), equal to one for \(|t-t_j|\le\pi/(4N)\), with \(|g_j'|\le C N\) and derivatives supported where \(a_N=N^{-2}\). They can be taken as translates and rescalings of a fixed cutoff. In the box set
\[
                   \eta_j=\zeta\, a_N(t) g_j(t).
\]
There are bounds uniform in \(j,N\)
\[
    \|\eta_j\|_2^2\le C/N,\qquad |B_N[\eta_j]|\le C/N,\qquad
   \int_{r=0}|A|\zeta\,a_N(t)^2g_j(t)^2\,dS\ge c_1/N .             \tag{408.3}
\]
The first and last follow by smooth coordinates and the plateau. For the energy bound let \(a_*=a_N,\ g=g_j,\ F=a_* g\). The expression
\((F')^2+(a_*''/a_*)F^2=a_*^2(g')^2+(a_* a_*'g^2)'\).
Integrating this last derivative against \(\zeta^2|\nabla t|^2\) once by parts in space cancels the \(a_*a_*'\) cross term from \(|\nabla(\zeta F)|^2\), leaving
\[
 \begin{split}
  B_N[\eta_j]= {}&\int F^2(|\nabla\zeta|^2+(V-k^2)\zeta^2)
       +\int\zeta^2 V a_*^2(g')^2\\
   &+2\int\zeta a_*^2gg'\nabla t\cdot\nabla\zeta
       -\int\zeta^2 a_*a_*'g^2\Delta t .
 \end{split}
\]
In the last term replace \(a_* a_*'g^2\) by \((F^2)'/2-a_*^2gg'\) and integrate the derivative with \(\nabla t/V\), a bounded smooth vector in the box. All terms are now \(O(1/N)\) by the support width and the valley value on the support of \(g'\). This estimate would not follow by bounding the large angular potential and the gradient separately.

For the main tests choose two fixed heights \(l<h\) along \(d\) bracketing the box such that the phase on the two **entire** horizontal planes and in small neighborhoods of them avoids \(I\). Take them far out with \(k l,k h\) modulo \(2\pi\) outside a fixed neighborhood of \(\bar I\). The pure-plane asymptotic is uniform there. Thus within this slab, extended by zero outside it, we can take
\[
            f_j=\chi_R \rho\, a_N(\theta)g_j(\theta),
\]
where \(\chi_R\) is one on \(|x|\le R\), zero on \(|x|\ge R^2\), and linear in \(\log|x|\) between. Choose \(R\) large enough to contain the box. For fixed \(N,R\) these tests vanish at the physical wall and all zeros, with finite positive weighted form norm. Formula (408.2) holds for them, by using cutoffs zero on \(\rho<\epsilon\) and one on \(\rho>2\epsilon\). The cutoff error tends to zero since \(w\le\rho\), the gradients of the physical solution are bounded on the compact housing, and \(\rho^2 V\le |\nabla U|^2\). Consequently
\[
 \sum_j B_N[f_j]\le C/\log R+C_R N^{-2},
                 \qquad \sum_j\|f_j\|_2^2\le C_R .                \tag{408.4}
\]
Indeed the squared energy of the spatial cutoff in this fixed slab is \(O(1/\log R)\) by quadratic volume growth. All angular supports are disjoint, and \(a_N^2(g_j')^2\le C N^{-2}\) pointwise. All \(B_N[f_j]\) are nonnegative.

In the box \(f_j\) agrees with \(r|A|a_N(t)g_j(t)\) on the positive side and vanishes on the negative side. By integration by parts on the positive side,
\[
 B_N(f_j,\eta_j)=
     -\int_{r=0}|A|\zeta\,a_N(t)^2g_j(t)^2\,dS
        -\int_{r>0}\eta_j \rho V(2 a_N'g_j'+a_N g_j'')(t)\,dx .
\]
The second integral is \(O(N^{-3})\) using the same valley, \(a_N'=0\) on the derivative supports and \(g_j''=O(N^2)\). Thus for a fixed small \(\lambda>0\),
\[
              B_N[f_j+\lambda\eta_j]\le B_N[f_j]-c_2/N
\]
for all large \(N\). Choose \(R\) large once, then \(N\) large, so that the sum bound in (408.4) is smaller than \(c_0 c_2/8\). At most \(c_0N/4\) tests have \(B_N[f_j]>c_2/(2N)\), and at most another \(c_0N/4\) have \(\|f_j\|_2^2>4 C_R/(c_0 N)\). The remaining tests give the asserted fixed negative quotient. They are mutually orthogonal in mass and form, since their supports are disjoint in phase on the positive side, on the negative side of the box all \(f_j\) vanish, and the extended \(\eta_j\) have disjoint supports there. Zero values on other common faces cause no gradient cross terms almost everywhere. For each fixed \(N\), approximation away from the physical boundary and the residual zero set, followed by smoothing, preserves a strict negative estimate on this finite-dimensional space after slightly reducing the constant. This proves the claim.

# Proposition 409. Exactly two negative directions per angular period pair in a complete homogeneous shell with one interior zero sphere

## statement

There is a bounded spherical annulus and a homogeneous Helmholtz field on it, with a regular interior zero sphere away from two poles, for which the forms (408.1) with zero trace at the two cuts are bounded below by \(-k^2\) in the \(L^2\) quotient and have exactly \(2N\) negative directions for all sufficiently large \(N\), all below a fixed negative threshold. Here take the fixed bump of Proposition 408 even and nonincreasing on \([0,\pi]\). This tests both the rate and the use of sign in a proposed universal index bound. The local homogeneous field does not have the required plane end.

## proof

Let \(a_0>0\), take \(L(r)\) real solving
\[
 (r^2 L')'+(k^2 r^2-2)L=0,\qquad L(a_0)=0,\quad L'(a_0)=1,
\]
and let \(b_0\) be its next zero, which exists by the elementary spherical Bessel formulas. Use
\[
       U=L(r)\sin\vartheta\,e^{i\varphi},\qquad a_0<r<R
\]
in spherical coordinates, with \(R>b_0\) sufficiently close to \(b_0\). Then \(V=1/(r^2\sin^2\vartheta)\) almost everywhere, and the angular coefficient is unchanged on passing through \(b_0\) since \(a_N\) has period \(\pi\). This uses the free part of the model in reference 253. The calculation needs only this explicitly specified field.

On \(L^2((a_0,R),r^2\,dr)\) consider the radial Dirichlet form
\[
       \int_{a_0}^R (r^2|f'|^2+(\lambda-k^2r^2)f^2)\,dr .
\]
For \(R=b_0,\lambda=2\) the first eigenvalue is zero, simple, by the positive ground state \(L\) and ordinary uniqueness of the scalar ODE. For \(\lambda=6\) the entire form is strictly positive. For \(R>b_0\) close enough the latter strict bound persists and exactly one eigenvalue at \(\lambda=2\) is negative. Indeed the spectra are continuous in \(R\) by affine rescaling and the variational principle, and the first drops strictly since its zero-extended old ground function cannot solve the longer ODE. Fix such an \(R\).

The azimuthal operator
\[
                 -\partial_\varphi^2+a_N''/a_N
\]
is nonnegative by writing \(f=a_N g\), with energy \(\int a_N^2|g'|^2\). Its first \(2N\) eigenvalues are \(O(N^{-2})\) or smaller, using all \(2N\) cutoffs on the full angular circle as in (408.3): the cost on one cell is \(O(N^{-3})\), the mass at least \(c/N\). Every later eigenvalue is at least \(cN^2\). Indeed on the codimension \(2N\) subspace of zeros at all cell centers, on either half-cell parametrized by distance \(u\) from its center one has
\[
                a_N(u)|g(u)|\le \int_0^u a_N(v)|g'(v)|\,dv
\]
in the translated coordinates by monotonicity of the weight. Square and integrate over a half-cell of length \(\pi/(2N)\).

For each azimuthal eigenvalue \(\delta\) the remaining polar operator on \(L^2(\sin\vartheta\,d\vartheta)\) is the form of
\[
      -\frac1{\sin\vartheta}\partial_\vartheta
                (\sin\vartheta\,\partial_\vartheta)
                +\frac{1+\delta}{\sin^2\vartheta} .
\]
At \(\delta=0\) its first two eigenvalues are \(2,6\), by the degree-one azimuthal sector of spherical harmonics. For clarity, dividing its eigenfunctions by \(\sin\vartheta\) gives in \(x=\cos\vartheta\) the polynomial operator \(2-(1-x^2)\partial_x^2+4x\partial_x\) with measure \((1-x^2)\,dx\). Orthogonalizing the monomials gives eigenvalues \((j+1)(j+2)\), \(j\ge0\), by symmetry and triangularity, and polynomials are dense. The corresponding polar functions are in the finite energy domain, approximable by cutoff at the poles. For \(\delta\ge0\) the second eigenvalue is thus at least 6, and the first is between \(2+\delta\) and \(2+C\delta\) by the quadratic form and testing with \(\sin\vartheta\).

Separation of these forms is legitimate first away from the poles, then by closure: the domain has finite integral of the inverse-square term, so polar cutoffs with derivative bounded by a constant times \(1/\sin\vartheta\) approximate it. In the separated energy the azimuthal form is nonnegative and the unit inverse-square term remains, giving the uniform lower bound. The high azimuthal modes and all but the first polar modes have radial parameter at least 6 for large \(N\). Each of the \(2N\) small azimuthal modes supplies precisely one negative radial eigenvalue in its first polar mode. They converge uniformly to the strictly negative first radial eigenvalue at parameter 2, proving the claim.

The field continued outwards has only spherical degree one, and the other radial endpoint is an auxiliary Dirichlet cut for the test functions. In the coated realization of 253, independently checked at that scope in 265, the exterior conversion is an additional medium. For two bare concentric balls of radii \(a_0,b_0\) the phase shifts in degree zero would have to agree, requiring \(k(b_0-a_0)\in\pi\mathbb Z\). The determinant of the degree-one functions \(j_1,y_1\) at \(x=ka_0,y=kb_0\) would then have absolute value \((y-x)/(x^2y^2)>0\), incompatible with \(L\) vanishing at both. Thus this is a sharp test of an index inference and gives no original counterpair.
