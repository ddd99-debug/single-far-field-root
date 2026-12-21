# A fifth-order periodic compatibility equation for two actual phases

## 1. The obstruction

Put the wave number at one and use the circular coordinates (RG1), $z_{\rm phys}+iy=\rho e^{i\theta}$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. The mirror $M$ exchanges $u,a$. Let a legal wall have a whole exposed seam circle with the orthogonal intersection and tangent of **ring-pure**. Here we need **no** rotational invariance on either side. It suffices that near this circle the actual wall is $a=H(u,\theta)$ with the fluid on the increasing side and
$$
 H=\alpha u^2+\gamma u^3+h_4u^4+h_5u^5+O(u^6),
$$
all coefficients smooth periodic real functions, in the Taylor convention including factorials. We require the local positive diagonal to belong to the unbounded common exterior, as is automatic all round if it is true at one point of this transverse circle. There are no assumptions on the far geometry or the topology. In the local conclusions below even the accessibility assumption can be dropped if mirror symmetry of the full field jets is given.

Put $d=\gamma-2\alpha^2$. Define the holomorphic transverse polynomial
$$
        Z(w,\theta)=w+C w^2+D w^3+C_4 w^4,\qquad
       C=(-1+i)\alpha,\quad D=i d,\quad C_4=(1+i)c_4,              \tag{PC1}
$$
with $c_4$ chosen so that
$$
          H(\Re Z(s,\theta),\theta)-\Im Z(s,\theta)
                      =\mu(\theta)s^5+O(s^6)
                 \quad\text{for real }s .
$$
Indeed the second and third degrees agree, and $c_4$ enters the fourth discrepancy only as $-c_4$. This fixes $\mu$ with coefficient one on $h_5$. Set
$$
 E=d-\sqrt2\alpha/b-1/(4b^2),\qquad \lambda_j=(j+1)(j+3).
$$
Primes below mean angular derivatives. For $j=2,6,10,\ldots$ let $\mathcal N_j$ be the real space of smooth periodic solutions of
$$
 -2E p''+2(j+1)E'p'
 +\{(j+1)E''-2b^2 d-E/2+
                \lambda_j(2(\alpha')^2+4 b^2\mu)\}p=0 .           \tag{PC2}
$$

**Necessary dimension.** If the two complete complex far fields agree, or even if the full complex reflection jets agree on the whole circle, then
$$
                            \sum_j\dim_\mathbb R\mathcal N_j\ge2.
                                                                    \tag{PC3}
$$
This is a condition on the first five graph coefficients alone. If $E$ is nowhere zero, one can use the periodic self-adjoint equations
$$
    -z''-V z+\lambda_j W z=0,\qquad
        V=\tfrac14+b^2d/E,\quad
        W=\frac{(E')^2}{4 E^2}+\frac{(\alpha')^2+2b^2\mu}{E}.
                                                                    \tag{PC4}
$$
Indeed $p=|E|^{(j+1)/2}z$ in (PC2) gives (PC4). The same periodic conditions apply to the value and first derivative. No division by $E$ is made in (PC2).

For example, if the first operator in (PC4), with $\lambda_2=15$, is nonnegative and $W\ge0$ with $W\not\equiv0$, equality is impossible. A nonnegative first operator with a kernel has a positive ground state of multiplicity one. This follows by replacing a real minimizer by its absolute value, using the weak equation and ordinary differential equation uniqueness to rule out a zero, and using orthogonality to exclude a second minimizer. For larger $j$ the form is strictly positive on every nonzero vector in the original kernel and cannot have a null vector. This exclusion persists under small changes in the coefficients when $W$ is bounded below by a positive constant and the second periodic level of the first operator and the lowest level for $j=6$ remain positive. No nonnegativity at the new lowest level for $j=2$ is needed for this persistence.

## 2. How a physical phase enters the equation

Consider one nonzero real quadrature of the total field, multiplied by $\sqrt\rho$. Work with its transverse Taylor polynomials along the whole circle, from the own-fluid side. For the moment assume these jets are mirror symmetric. The conjugated equation is
$$
         (\partial_u^2+\partial_a^2+1+
                          \rho^{-2}(\partial_\theta^2+1/4))Y=0.
$$
Let $j$ be its least transverse degree nonzero as a coefficient function. Such a degree exists by boundary nonflatness as recalled below. The constant term vanishes by the wall. The leading term is harmonic and vanishes at $a=0$, so is $p(\theta)\Im(u+ia)^j$. Symmetry forces $j=2\bmod 4$, including when the coefficient vanishes at some points. Angular differentiation of all lower zero terms is legitimate.

In the transverse variables use $u+ia=Z(w,\theta)$, $w=s+i y_*$; this local coordinate $y_*$ is not the physical $y$. Since $Z(i\bar w)=i\overline{Z(w)}$, the change commutes with reflection and preserves the leading coefficient. The true wall is $y_*=\mu s^5+O(s^6)$ by the implicit function theorem. Multiplying the transformed equation by $|Z_w|^2$ gives exactly
$$
 \Delta_w \widetilde Y+|Z_w|^2\widetilde Y
      +|Z_w|^2\rho^{-2}(\mathfrak D^2+1/4)\widetilde Y=0,\qquad
 \mathfrak D=\partial_\theta-Q\partial_w-\bar Q\partial_{\bar w},
               \quad Q=Z_\theta/Z_w .                            \tag{PC5}
$$
Indeed the transverse Laplacian transforms conformally, and the angular derivative at fixed original physical $u,a$ uses exactly this inverse differential. This retains the three-dimensional metric, including mixed derivatives of a nonrotational wall.

Write $P_j=\Im w^j$. The order $j+1$ term is symmetric harmonic with zero real-axis trace, hence zero. At degree $j+2$ there is just a radial multiple of $P_j$:
$$
       -\frac{|w|^2 P_j}{4(j+1)}
                      \{p+(p''+p/4)/b^2\}.
$$
It solves the equation in that order, satisfies the still zero trace, and there is no homogeneous symmetric harmonic freedom with zero trace at this degree. Degree $j+3$ does not enter the order $j+4$ equation since the operator after $\Delta_w$ does not decrease transverse degrees. Only an order-$j+4$ real-axis trace $-j\mu p\,s^{j+4}$ can now cancel the evaluation of the leading term on the displaced wall. The free harmonic symmetric addition at that order has zero real-axis trace. We therefore compute the trace of one symmetric particular solution.

## 3. Calculation including the transverse change in the angular derivative

Write $\rho=b+L Z+\bar L\bar Z$, $L=(1-i)/(2\sqrt2)$. With $R_{11}$ a real coefficient, the expansions needed in (PC5) are
$$
\begin{split}
 Q &= C'w^2+Q_3 w^3+O_4,\qquad Q_3=D'-2CC',\\
 b^2|Z_w|^2\rho^{-2}
   &=1+A_1 w+\bar A_1\bar w+3i E(w^2-\bar w^2)
                            +R_{11}w\bar w+O_3,\quad A_1=2C-2L/b .
\end{split}                                                       \tag{PC6}
$$
For the pure $w^2$ coefficient use $3D-6CL/b+3L^2/b^2$. In $|Z_w|^2$ the corresponding coefficient is $3i d$. From the definitions,
$$
 Q_3+A_1 C'=iE',\qquad Q_3'+A_1 C''=i(E''+4(\alpha')^2),
                 \qquad (C')^2=-2i(\alpha')^2 .                   \tag{PC7}
$$
In particular differentiating the first equation without the extra product term would change the pencil.

Use $p w^j$ and take the imaginary part at the end, all physical operators being real. At transverse increment one, $\mathfrak D^2$ contributes $-j(2C'p'+C''p)w^{j+1}$. At increment two the coefficient of $w^{j+2}$ is
$$
             -j(2Q_3p'+Q_3'p)
                              +j(j+1)(C')^2p
$$
The last term follows by applying $-C'w^2\partial_w$ twice. The increment-one term also multiplies $A_1w+\bar A_1\bar w$ in (PC6). The part with $\bar A_1$ has real coefficient because $\bar A_1 C'$ and $\bar A_1 C''$ are real.

For the non-Laplace part of (PC5) in degree $j+2$, the only contributions that can have nonzero imaginary trace after the particular inversion are therefore
$$
          i\left(M_0-\frac{j}{b^2}M_1\right)w^{j+2}
                         -iM_0 w^j\bar w^2,
\quad
 \begin{cases}
 M_0=3d p+3E(p''+p/4)/b^2,\\
 M_1=2E'p'+(E''+2(j+3)(\alpha')^2)p.
 \end{cases}                                                     \tag{PC8}
$$
Here the degree-$j+2$ field itself contributes only a radial term with real coefficient. Use the inverse on monomials taking $w^l\bar w^k$ to $w^{l+1}\bar w^{k+1}/[4(l+1)(k+1)]$. This inverse commutes with the transverse mirror, as one verifies by exchanging exponents and the factors of $i$. Thus after the minus sign for the equation and taking imaginary part, the trace coefficient of our symmetric particular solution is
$$
        -\frac{M_0-j M_1/b^2}{4(j+3)}+\frac{M_0}{12(j+1)} .
$$
Adding $j\mu p$ and multiplying by $4b^2(j+1)(j+3)/j$ gives exactly (PC2).

## 4. Filtration of the actual two-dimensional phase space

For a plane-wave total, no nontrivial real linear combination of its two real components vanishes on an open subset of the own exterior, by continuation and its nonzero incident sinusoid on a ray at infinity. The two-dimensional real space of these combinations is denoted by $\mathcal P_{\rm real}$. No nonzero member has flat full jet at a single smooth wall point by the boundary nonflatness argument included below. In particular a member whose transverse jets vanish as functions through every order would be zero, by differentiation of those identities along the seam and the same nonflatness. Membership in the decreasing subspaces of $\mathcal P_{\rm real}$ whose orders are at least $j$ therefore eventually drops to zero. Indeed a nested sequence of subspaces of a finite-dimensional space with trivial intersection has this property. The quotient at an order where dimension drops injects by its leading coefficient into $\mathcal N_j$, by §§2–3. Summing the dimensions proves (PC3). This accounts for linear combinations whose first nontrivial order is strictly higher than that of either original quadrature. The same argument gives the following useful refinement: the vector space of all constant-phase combinations having mirror-symmetric jets has dimension at most the displayed sum, capped by two.

If the far fields are equal, the outgoing real and imaginary differences vanish in the unbounded common exterior. At each point of the circle that exterior contains the interior of a transverse cone. Smoothness to the wall gives equality of the full jets there by taking limits in the identical physical functions, with no continuation through the wall. This proves that (PC3) indeed tests the physical match.
