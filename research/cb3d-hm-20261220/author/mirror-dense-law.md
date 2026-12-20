# The local pressure contradiction and density with fixed clearance

HM author proof of (D1), using (D2)–(D11) of mirror-dense-body.md and (D12)–(D18) of mirror-dense-transfer.md. The comparison field is analytic only in a fixed real ball through the exposed point. No global symmetry, periodic angular section or analyticity of the rest of the body is needed.

## 1. Two fractional orders of the continued pressure

Write $x=T-q$, $p=1/3$, $\delta(x)=\exp(-x^{-p})$, $M_*=m-m_0$ for the endpoint difference in (D11). Write
$$
              n_*(\phi)=\tfrac12(m_0(T,\phi)-T),\qquad h_*=1+n_*/R,
$$
and define an angular operator
$$
               L=k^2+h_*^{-2}\left(\partial_\phi^2+\frac1{4R^2}\right).
$$
The factor $h_*^{-2}$ multiplies **after** differentiation. It is analytic and nonzero by (D10). Write $E=H-\bar H$ for the difference of the characteristic derivatives in (D16), (D18). Subtraction with their common terminal value gives
$$
 E(s,q)=\tfrac14\int_q^T\mathcal P((s-b)/2)
  \left(\int_{m_0(b,\phi)}^{m(b,\phi)}\bar H(a,b)\,da
               -\int_{m(b,\phi)}^s E(a,b)\,da\right)db .             \tag{D19}
$$

For every nonzero constant complex combination of the two components, (D18) has a finite transverse order
$$
                       \mathsf P_0(q,\phi)=x^j(b_j(\phi)+O(x)),
                       \qquad b_j\not\equiv0 ,
$$
where $j$ is the lowest order with analytic coefficient not identically zero in the angular disk. We claim, for that component,
$$
 \frac{E(m(q,\phi),q,\phi)}{\delta(x)}
      =\frac{x^{j+p+1}}{4p}
          \left(\left(1-\frac{j+p+1}{p}x^p\right)L(A b_j)
                         +O(x^{2p})\right).                         \tag{D20}
$$

Indeed at $y=T-b$ the first inner integral in (D19) is
$$
                  M_*(b,\phi)\mathsf P_0(b,\phi)+O(\delta(y)^2)
                         =\delta(y)y^j(A b_j+O(y^{2p}))
$$
by (D11) and the analytic model. On a smaller fixed angular disk for this body the bounds also hold through two angular differentiations by Cauchy estimates. The elementary identity
$$
 \int_0^x\delta(y)y^j\,dy
       =\frac{\delta(x)x^{j+p+1}}{p}
                   \left(1-\frac{j+p+1}{p}x^p+O(x^{2p})\right)
$$
follows by integrating twice by parts with $\delta'(y)=p\,y^{-p-1}\delta(y)$ and bounding the positive remaining integral by its leading upper bound. Thus after the outer integration the source has norm $O_T(\delta(x)x^{j+p+1})$ on the whole rectangle for $s$ and $T-x\le q\le T$. The rest of the iterates cost a further $O_T(x)$ relative to this size by §3 of the transfer file.

In the source perform all angular differentiations with $s$ fixed. Then substitute $s=m(q,\phi)$. In the coefficients of the operator $(s-b)/2=n_*(\phi)+O_T(x)$ by (D10). Thus the source at this evaluation has the claimed expansion with $L(A b_j)$, since the change in coefficients costs $O_T(x)$ and no derivative acts on $n_*$ after substitution. This proves (D20) with absolute remainders after the displayed common factor, also at zeros of the leading coefficient. The larger terminal rectangle in the transfer file loses one power of $x$ compared with a fixed terminal point argument, but $x=o(x^{2p})$ suffices.

## 2. The comparison field imposes an impossible ordinary differential equation

Assume a nontrivial $Y$ as in (D1). Regard physical complex numbers as real pairs and their bracket $[a,b]=\Im(\bar a b)$ as the determinant. Continue the determinant bilinearly on the complexified pairs of functions. In the local coordinates define
$$
          \mathcal A(s,q,\phi)
                    =Y\big(n=(s-q)/2,\ z=i(s+q)/2,\ \phi\big).
$$
The interior ball formula in §4 of the body file gives its analytic continuation on the entire required tube. The last paragraph of the transfer file identifies the physical pressure direction with $u_s$ on the wall. Thus (D1) gives
$$
                 [\,\mathcal A(m(q,\phi),q,\phi),\mathsf P(q,\phi)\,]=0
                                     \qquad 0<q<T                  \tag{D21}
$$
for small real angles. Initially this is analytic identity in the actual germ near $P$ using the invertible wall parameter there. It then holds along the path by (D16). No holomorphic extension of the true pressure through the terminal point is used.


Expand $\mathcal A$ at the terminal graph in powers of $s-m_0(q,\phi)$. Divide out the maximal common power from its two components. It is finite by nontriviality, invertible local coordinates and analytic identity in the fixed ball. This division is permitted in (D21) near $T$ on a short open subarc away from $\phi=0$, since $A\ne0$ there in (D11). The resulting comparison pair and the actual pressure derivative have expansions at $s=m$ of the form
$$
 \begin{aligned}
       &a_0(q,\phi)+M_*a_1(q,\phi)+O(M_*^2),\qquad a_0\not\equiv0,\\
       &\mathsf P_0(q,\phi)+M_*B_1(q,\phi)+O(M_*^2)+E(m(q,\phi),q,\phi),
 \end{aligned}
$$
with $B_1=\bar H_s(m_0(q,\phi),q,\phi)$ and all displayed coefficients analytic through $q=T$. The shift of the model evaluation cannot be dropped. Since $M_*$ and the remainder $E$ are smaller than every power by (D11), (D20), the analytic function $[a_0,\mathsf P_0]$ vanishes identically near $T$. On a smaller subarc the first nonzero vector coefficients in their expansions in $x$ are both nonzero. Analyticity and this determinant identity give $a_0=r\mathsf P_0$, where $r$ is an integral power of $x$ times an analytic unit, by taking the ratio of a common nonzero coordinate. Substitution and division by $rM_*$ in (D21) now show
$$
               \frac{[\mathsf P_0,E(m,q)]}{M_*}
                     =-[\mathsf P_0,B_1]-r^{-1}[a_1,\mathsf P_0]
                               +\text{a flat error}.                 \tag{D22}
$$
Indeed all further terms contain $M_*$ or $E$ after division, at worst times fixed powers of $x^{-1}$. The right side is meromorphic in $x$ up to an error smaller than every power. At each fixed angle of the subarc, any first nonzero nonintegral power on the left is therefore impossible.

Let $j$ now be the least order for the model pair, $\mathsf P_0=x^j(b+O(x))$. Formula (D20) gives the first displayed power on the left of (D22) as $x^{2j+1+p}$ with coefficient
$$
                               [b,L(A b)]/(4p A).
$$
Since the power is nonintegral the numerator vanishes throughout the subarc and hence throughout the angular neighborhood of zero by analytic identity. The scalar terms in $L$ drop out. Thus
$$
                   \partial_\phi\big(A^2[b,b_\phi]\big)
                                =A h_*^2[b,L(A b)]=0 .
$$
The zero of $A$ at $\phi=0$ forces the constant to be zero. On a smaller arc where a component of $b$ does not vanish the ratio of the two components is constant. By analytic identity $b$ lies on a fixed complex line throughout the neighborhood.

Make a constant invertible complex change of basis putting the line on the first axis. The determinant quotient changes by a constant nonzero factor when both of its entries are transformed. The two scalar components of the model now have orders $j<l$, both finite by §3 of the transfer file, with corresponding coefficients $b_1,b_2$ not identically zero. Applying (D20) in this basis gives the quotient, up to that basis factor, as
$$
 \frac{x^{j+l+1+p}}{4p A}
 \left\{
   b_1 L(A b_2)-b_2 L(A b_1)
    -\frac{x^p}{p}
       \big((l+p+1)b_1 L(A b_2)-(j+p+1)b_2 L(A b_1)\big)
                         +O(x^{2p})\right\}.
$$
Here $M_*/\delta=A+O(x^{2p})$ and the first analytic corrections are of relative order $x$. Neither changes the two indicated coefficients. Both powers are nonintegral. By (D22) the two coefficients vanish consecutively. The numerator identities continue to the full angular neighborhood, giving $b_2 L(A b_1)=0$ since $l>j$. Therefore $L(A b_1)=0$ identically. This is a nonsingular analytic ordinary differential equation since $h_*\ne0$. At $\phi=0$ the function $A b_1$ and its first derivative vanish by (D11), forcing $A b_1=0$ by ordinary uniqueness. This contradicts nontriviality of the two analytic factors and proves (D1).

## 3. Fixed-clearance applications to actual bodies

Start with legal $A,B$ and a point $P$ of an exposed patch of $\partial A$ missing $\overline B$. Exposure means the one-sided own-fluid neighborhood belongs to the unbounded common exterior. Take $\mathcal B$ with positive margin in $G_B$ and sufficiently small. Apply the construction to $A$ to obtain $\widehat A=D_T$. The comparison body $\widehat B$ can be any legal body missing the fixed ball and leaving that patch exposed. In particular one can keep $B$ fixed. Exposure of the marked patch persists for small perturbations. An exterior point just off it can be joined to a distant point by a compact fluid path of positive clearance and the short starting segment is in a smooth own-fluid chart disjoint from the other body.

The affine map
$$
    (\lambda,H_A,H_B)\longmapsto
       \lambda(F_{\widehat A}-F_{\widehat B})
                + F_{\widehat A}'[H_A]-F_{\widehat B}'[H_B]         \tag{D23}
$$
is injective for real $\lambda$ and all smooth real normal velocities on the two full walls. Indeed the actual Eulerian derivative for body $D$ is outgoing with trace $-H_D q_D$. To recall the argument, pull back the weak exterior problem by an ambient deformation equal to identity outside a large ball. Its inverse is differentiable by the same operator perturbation used for (D14). The derivative in material coordinates has zero trace. Subtract the velocity dotted with the physical gradient to obtain the Eulerian derivative and the displayed Dirichlet condition. Its equation in the open exterior is homogeneous and its far field is the derivative of the original one by representation on a fixed enclosing sphere.

A zero output in (D23) makes the two affine fields $\lambda U_D+V_{H_D}$ equal throughout the unbounded common exterior by equality of the incident parts, Rellich and continuation. The second one is analytic throughout $\mathcal B$ and on the exposed wall equals $-H_A q_{\widehat A}$ by the trace. Thus (D1) forces it to vanish. On the connected own exteriors both fields must then vanish, giving $\lambda=0$ by the incident term and both velocities zero since neither true pressure can vanish on an open patch. No continuation into a hidden common chamber was used.

In the mirror setting take $B=MA$ and a marked point $P$ away from the mirror plane with its own fixed ball of exposure. Then $\widehat B=M\widehat A$ misses this ball after shrinking and taking $T$ small. For $W=\lambda U_{\widehat A}+V_H$, the condition
$$
                         [W(MX),q_{\widehat A}(X)]=0
$$
on the marked face alone forces $\lambda=H=0$, by (D1) and continuation in the connected own exterior. Hence even this one real part of the full comparison (10) already fails for every real velocity when $\lambda=1$. On any nonempty visible open plane patch and at any fixed unit phase,
$$
                  \lambda\mathcal L(\widehat A)+
                       \mathcal L'(\widehat A)H=0
                              \quad\Longrightarrow\quad\lambda=0,\ H=0 . \tag{D24}
$$
Indeed the projected difference of $W$ and $W\circ M$ has zero real Cauchy data on the patch and vanishes throughout the unbounded common exterior by analytic continuation. The full difference is outgoing by invariance of the actual plane. In FF4 the two sequences $kr=2\pi j,\ 2\pi j+\pi/2$ force both far-field quadratures to vanish. Rellich gives equality of the two full fields there. The physical trace is exactly (10) with $\lambda$ multiplying the total field. This proves (D24), also excluding the nonlinear match at $\lambda=1,H=0$.

The same fixed negative Sobolev cost conclusions (C2)–(C3) in mirror-phase-cost.md §2 hold in these applications. For bounded loads the distributional limit argument there gives a comparison analytic through this **fixed** ball with the original nontrivial incident term and satisfying (D1) in the limit by the local trace test. This is impossible. These consequences concern fixed $T$ and do not assert any uniform price as $T$ varies.


## 4. Scope of density and retention of the hidden chamber

The marked-point construction and (D23)–(D24) imply the following density statements.

* Within globally real analytic walls, use the $C^\infty$ topology on the real embeddings. Given a marked exposed point and fixed positive comparison clearance, the exclusion holds arbitrarily close in this topology, keeping the full wall real analytic. No analyticity norm on a fixed complex tube is asserted to be small. In the mirror problem $J$ and any prescribed finite jet order on the plane of the intersections can be retained by (D4).
* Within smooth walls the perturbation can be restricted to the marked open patch and its $J$ image if required. Thus the entire two rims, even as smooth germs, and the buried and hidden walls can be left fixed. If the initial patch is not analytic, first approximate its graph in any prescribed finite $C^m$ norm by a graph analytic near the marked point. For example use its Taylor polynomial of degree $m+2$ in tangent coordinates on a small disk, joined back by a smooth cutoff on twice that disk. The error in orders up to $m$ tends to zero with the radius by Taylor's theorem and the scaling of the cutoff derivatives. Use a symmetric disk at fixed points and reflected copies otherwise. A small normal graph change extends to an ambient diffeomorphism by a cutoff in a fixed tube, so legality is preserved. Now perform (D4) in the analytic neighborhood just made. Taking $m$ increasing gives smooth-topology density. Even a single analytic cap or dense real analytic faces do not protect the full derivative test from arbitrarily small such changes.
* In the smooth option the support near the marked exposed point and its reflected support on the other body can be kept disjoint, since each is at positive distance from the other body. All intersections and the hidden components then persist, with the modification confined to an exterior wall patch. In the globally analytic option suppose, as in the stated HM geometry, the two full walls intersect only in transverse curves lying in the mirror plane. The curves are fixed pointwise and their angles retained. No new wall intersections occur for small $T$ by compactness away from the curves and local transverse coordinates near them. To check stability of the common fluid, interpolate the ambient displacements in (D4) from zero to their final values. The same smallness and transversality bounds hold throughout. Near either moving wall a velocity field transporting its defining equation $f_t=0$ is obtained from $\nabla f_t\cdot V=-\partial_t f_t$. Near a crossing solve both such equations simultaneously, using the independent gradients and their invertible Gram matrix. A smooth partition of unity in space and time combines these solutions, choosing the two-equation charts near the crossings and one-equation charts away from the other wall. Cut off away from the walls. The compactly supported flow carries the original two walls to the two final walls together, preserving the material sides, the unbounded component and the distinct bounded common component. All membership assertions for fixed plane disk interiors also persist by continuity along this path, since the plane intersections are unchanged.

In particular these real analytic exclusions can be inserted at a safe positive-clearance point of a given finite template, preserving any specified finite order of its local angle compatibility. The argument does not require that template to have small diameter, an eigenvalue gap, a circular rim or a simple topology. Nor does it impose $J$ on (D23) or (D24). The actual nonlinear and linear failures at the inserted centers cannot be passed to an arbitrary limiting center by density.
