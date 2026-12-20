# A real analytic finite center that fails the full real shape correction

HM author theorem, with the explicit bodies (G1)–(G4) in mirror-global-analytic-body.md and the physical continuation (G5)–(G12) in mirror-global-analytic-transfer.md. The wall is globally real analytic. The pressure equation uses all angular orders and does not require a transverse spectral gap.

## 1. Result and comparison field

Fix the prescribed incident wave with coefficient one. In the coordinates and notation of (G1), first fix any $K=kb>0$, then $\epsilon>0$ as in (G1), and then take any sufficiently small **positive** $T$. On the designated upper patch $\Gamma_*$ of the genuine body $A_T$ at positive clearance from its mirror, let $q_{A_T}$ be the physical normal pressure of its actual field $U$. For physical complex scalars, write $[a,b]=\Im(\bar a b)$, the real determinant on the two real components. Continue this determinant **bilinearly** after complexifying the independent variables.

**Theorem.** No nontrivial Helmholtz solution $Y$ throughout the fixed clearance neighborhood of §5 of the body file satisfies
$$
                            [Y,q_{A_T}]=0 \quad\text{on }\Gamma_* .         \tag{G13}
$$
Nontriviality means nonzero as a solution on its connected neighborhood. The allowed smallness of $T$ is independent of the particular $Y$. In particular this applies to the reflected Eulerian field
$$
                    Y=(\lambda U+V_H)\circ M
$$
with $\lambda$ real and $H$ an arbitrary smooth real normal velocity on the **entire** wall. Here $V_H$ is the true outgoing derivative with boundary value $-Hq_{A_T}$ in physical units. Consequently the perpendicular part of (10) is already impossible unless $\lambda=0$ and $H=0$. For the projected observation (8) on any visible plane patch and in any fixed unit phase,
$$
                 \lambda\mathcal L(A_T)+\mathcal L'(A_T)H=0
                             \quad\Longrightarrow\quad \lambda=0,\ H=0 . \tag{G14}
$$
In particular the physical mirror match itself is impossible. Further implications for two independent shapes and for approximate controls are given in §5.

## 2. Difference between the actual pressure and the terminal analytic model

Use (G5)–(G12). In this proof abbreviate $x=T-q$, $p=1/3$, $c=(2T)^{-1/3}$ and $\delta(x)=\exp(-c x^{-p})$ for $x>0$. Here $x$ is only a local scalar tending to zero and not the original Cartesian coordinate. Write
$$
                  M_* = m-m_0=\delta(x)(A(\phi)+O(x^{2p}))
$$
as in (G4). Define the remainder $E=H-\bar H$ of the integral solutions in (G8) and (G12). In formulas involving those solutions, $H(s,q,\phi)$ denotes the continued characteristic derivative, not the normal velocity of §1. Subtracting the two backward equations with common terminal data gives
$$
 E(s,q)=\tfrac14\int_q^T \mathcal P((s-b)/2)
       \left(\int_{m_0(b,\phi)}^{m(b,\phi)}\bar H(a,b)\,da
                 -\int_{m(b,\phi)}^s E(a,b)\,da\right)db .         \tag{G15}
$$

Work first with any constant nonzero complex combination of the two components. By §5 of the transfer file the scalar analytic model pressure has a finite transverse order $j$:
$$
                   \mathsf P_0(q,\phi)=x^j(b_j(\phi)+O(x)),\qquad
                                     b_j\not\equiv0 .
$$
This expansion holds around the full angular circle, with $j$ the lowest order whose coefficient is not identically zero. Write
$$
                       L=\mathcal P(0)=\partial_\phi^2+K^2+\kappa^2/4 .
$$
Then on the diagonal of the **actual** graph we have
$$
 \frac{ E(m(q,\phi),q,\phi)}{\delta(x)}
       =\frac{x^{j+p+1}}{4cp}
          \left[
                \left(1-\frac{j+p+1}{cp}x^p\right)L(A b_j)
                                    +O(x^{2p})\right].             \tag{G16}
$$
In particular the angular operator here acts on the **product**, not just the pressure coefficient.

To prove this, estimate on the terminal square of §4 of the transfer file. At $y=T-b$ the first integral inside (G15) is
$$
             M_*(b,\phi)\mathsf P_0(b,\phi)+O(\delta(y)^2)
                    =\delta(y)y^j\big(A b_j+O(y^{2p})\big)
$$
by analyticity of $\bar H$ in the integration variable and (G4). The bounds hold on a fixed smaller complex angular strip, with constants at fixed $T$. Hence the first two angular derivatives have the corresponding bounds by a fixed strip shrink. Replacing $\mathcal P((s-b)/2)$ by $L$ on this square has error $O(x)$ in its coefficients for fixed $s$, with $|s-T|\le2x$. For nonnegative integer $j$ one has
$$
 \int_0^x\delta(y)y^j\,dy
  =\frac{\delta(x)x^{j+p+1}}{cp}
        \left(1-\frac{j+p+1}{cp}x^p+O(x^{2p})\right).
$$
Indeed integrate twice by parts using $\delta'=cp\,y^{-p-1}\delta$ and bound the remaining positive integral by its first upper bound. This same upper bound applies for any nonnegative power of $y$.

The integrated source in (G15) therefore has size $O(\delta(x)x^{j+p+1})$ on the full terminal square and an intermediate strip. All terms beyond the source have a further $O(x^2)$ bound relative to this common size on a smaller strip by §4 of the transfer file. Evaluation at $s=m(q,\phi)$ is now legitimate, since these estimates were for the full disk in $s$. The source with $L(A b_j)$ integrated by the displayed formula gives (G16). All remainder estimates are absolute after removal of the common factor, including at any zeros of $L(A b_j)$.


## 3. Consequence of a single analytic comparison

Suppose (G13) holds with $Y$ nontrivial. Use the analytic continuation in the fixed clearance neighborhood from the body file and write the continued comparison in the tube as
$$
             \mathcal A(s,q,\phi)
                    =Y\big(n=(s-q)/2,\ z=i(s+q)/2,\ \phi\big)
$$
in real-pair notation. On the physical wall the characteristic derivative $w_s$ is a common nonzero factor times the two pressure components by §5 of the transfer file. Thus the continued determinant satisfies
$$
               [\,\mathcal A(m(q,\phi),q,\phi),\ \mathsf P(q,\phi)\,]=0
                          \qquad (0<q<T) .                           \tag{G17}
$$
This follows first from the actual real analytic germ on the patch and then by analytic identity along the path, using (G9). It holds on a fixed open angular subarc on which $A\ne0$. The comparison $\mathcal A$ is holomorphic through the terminal point in all variables there, while no such assertion is made for $\mathsf P$.

Expand $\mathcal A$ in $s-m_0(q,\phi)$ near $q=T$ on a smaller open subarc and remove the maximal common power of $s-m_0$ from its two components. This power is finite by nontriviality and the invertible local coordinate changes, with the complex continuation connected to the physical neighborhood. It can be removed in (G17), since $M_*\ne0$ for $q$ near $T$ on a smaller closed subarc by (G4). Thus the resulting comparison at $s=m$ and the actual characteristic derivative there have the forms
$$
 \begin{aligned}
       &a_0(q,\phi)+M_* a_1(q,\phi)+O(M_*^2),\qquad a_0\not\equiv0,\\
       &\mathsf P_0(q,\phi)+M_* B(q,\phi)+O(M_*^2)
                                      +E(m(q,\phi),q,\phi),
 \end{aligned}
$$
with $B=\bar H_s(m_0(q,\phi),q,\phi)$ and all displayed coefficients analytic through $T$. In particular the shift of the evaluation of $\bar H$ has been retained. By (G16) the remainder $E(m,q)$ is flat in size as $x\downarrow0$, meaning smaller than any fixed power. Hence the analytic function $[a_0,\mathsf P_0]$ is also flat and must vanish identically near $T$.

On a further open subarc the two leading nonzero vector coefficients in the Taylor series in $x$ of $a_0,\mathsf P_0$ are simultaneously nonzero. This uses analyticity and nontriviality of both. They are parallel, so some common coordinate is nonzero for both. Taking the ratio of that coordinate shows
$$
                       a_0=r\,\mathsf P_0
$$
where $r$ is an integral power of $x$ times an analytic unit. Substitute in (G17) and divide by $r M_*$. It follows that
$$
                \frac{[\mathsf P_0,E(m,q)]}{M_*}
                   =-[\mathsf P_0,B]-r^{-1}[a_1,\mathsf P_0]
                         +\text{a flat error}.                       \tag{G18}
$$
Indeed the other terms contain either $M_*$ or $E(m,q)$ after division, at worst times fixed powers of $x^{-1}$. Thus the left side is meromorphic in $x$ through zero up to a flat error. At each fixed angle of the subarc any first nonzero noninteger leading power in its asymptotic expansion is impossible. This reduction is essential because the analytic shift term $M_*B$ need not itself be negligible at the two orders below.

## 4. The two fractional powers force a contradictory angular equation

Let $j$ now be the least transverse order of the vector $\mathsf P_0=x^j(b+O(x))$ on the circle. Formula (G16) applied componentwise shows that the coefficient at the first power $x^{2j+1+p}$ on the left of (G18) is
$$
                               \frac{[b,L(A b)]}{4cp\, A} .
$$
A component with higher transverse order contributes zero at this order in place of its leading coefficient. Since the power is not integral this coefficient vanishes throughout the subarc. The numerator is analytic around the whole circle, hence zero everywhere. Now
$$
       A[b,L(A b)]
         =A^2[b,b_{\phi\phi}]+2A A_\phi[b,b_\phi]
         =\partial_\phi\big(A^2[b,b_\phi]\big).
$$
Thus $A^2[b,b_\phi]$ is constant. The zeros of $A$ in §5 of the body file force the constant to be zero. On a subarc where $A\ne0$ and one component of $b$ is nonzero the ratio of the two components is therefore constant. By analytic identity the vector $b$ lies on one fixed complex line around the whole circle.

Take a constant invertible complex change of the component pair putting this line on the first coordinate axis. The determinant quotient changes by a nonzero constant when the change is applied to both entries. Write the two resulting model components as
$$
       \mathsf P_{0,1}=x^j(b_1(\phi)+O(x)),\qquad
       \mathsf P_{0,2}=x^l(b_2(\phi)+O(x)),\qquad l>j .
$$
The second order is finite by §5 of the transfer file, and neither $b_1$ nor $b_2$ is identically zero. Formula (G16) in this basis gives the quotient on the left of (G18), up to the basis factor, as
$$
 \frac{x^{j+l+1+p}}{4cp\,A}
  \left\{
   b_1 L(A b_2)-b_2 L(A b_1)
    -\frac{x^p}{cp}
     \big((l+p+1)b_1 L(A b_2)-(j+p+1)b_2 L(A b_1)\big)
                       +O(x^{2p})\right\}.
$$
Here $M_*/\delta=A+O(x^{2p})$ and the analytic model corrections are $O(x)$ relative to the common size. Neither affects the two indicated powers. Both are noninteger, since $p=1/3$. By (G18) the two coefficients vanish consecutively, first on the tested subarc and then, after removal of the nonzero common factors there, around the whole circle by analyticity. Subtraction and $l>j$ imply $b_2 L(A b_1)=0$, whence $L(A b_1)=0$ everywhere. This is a nonsingular second-order ordinary differential equation on the analytic curve. At a point where $\Gamma_x=0$, formula (G4) gives a double zero of $A$ or higher. Thus $A b_1$ and its first derivative vanish there. Ordinary Cauchy uniqueness yields $A b_1=0$ around the circle, impossible since neither analytic factor is identically zero. This proves the theorem. The angular argument uses no invertibility assumption for $L$ and no angular truncation.


## 5. Physical implications

For (G14), use the actual Eulerian derivative $V_H$ as in mirror-phase-cost.md §1. The projected difference of $W=\lambda U+V_H$ and $W\circ M$ in the stipulated phase has zero real value and normal derivative on a nonempty open plane patch in the unbounded common exterior. It vanishes there by Cauchy uniqueness and throughout that connected component by continuation. The full difference is outgoing since $p\circ M=p$. Its FF4 expansion at radii with $K r=2\pi j$ and $K r=2\pi j+\pi/2$ gives zero for both quadratures of its far field in that phase. Rellich and continuation then give $W=W\circ M$ on the unbounded component. Taking the trace from that component on $\Gamma_*$ yields
$$
                     W(MX)=-H(X)q_{A_T}(X).
$$
The left hand side is a solution through the entire fixed neighborhood since that neighborhood misses the closed mirror body. Its determinant with the pressure is zero since $H$ is real. The theorem forces the left hand solution to be zero. By continuation in the connected own exterior this gives $W=0$ there, hence $\lambda=0$ by the incident term at infinity. The trace of the remaining derivative gives $H=0$ since the pressure cannot vanish on a nonempty open wall patch by Cauchy uniqueness. This proves (G14), including all smooth velocities without a magnitude or bandwidth constraint. In particular $\lambda=1,H=0$ is impossible. Nothing was equated inside the hidden common fluid.

The same argument gives the two-body injectivity (C1) of mirror-phase-cost.md with $A=A_T$ and **any** other legal $B$ missing the fixed closed comparison neighborhood and leaving the tested patch exposed to the unbounded common component. The two velocities can be independent, since equality of the affine far fields gives the other field as the analytic comparison on the patch. Both derivatives vanish on the respective connected own exteriors after the comparison is zero, then both velocities vanish. For (C2)–(C3) on these fixed bodies the bounded-load limiting argument of mirror-phase-cost.md §2 applies without change in the trace estimates. It produces a limiting comparison wave analytic through the fixed clearance neighborhood with the same unit incident field at infinity, whose determinant with the first pressure vanishes on the tested patch. This contradicts (G13), so no bounded sequence of loads in any one fixed negative Sobolev space can achieve those distributional limits.

One can exclude the nonlinear uncorrected match alone more directly. A nontrivial comparison wave analytic through the full clearance neighborhood cannot vanish on the tested wall. Indeed the same division by the maximal common power of $s-m_0$ in §3 would give $a_0+O(M_*)=0$, forcing the nonzero analytic $a_0$ to be flat at $T$. This simpler obstruction also gives an actual first-equation test on the mirror side as detailed in mirror-global-analytic-tests.md. It does not address (10) with real shape correction, for which the extra pressure directions in (G16)–(G18) are needed.

These are exclusions at the specified class of centers. They do not rule out exact matching after arbitrary nonlinear changes of their exposed surfaces, or at general real analytic walls. No assertion about a matched hidden return or general CB follows.

