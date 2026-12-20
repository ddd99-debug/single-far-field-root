# Full radial shape coupling at every real oblique pole

HM author proof. This note **removes (L1)** from the radial result of oblique-levels.md, by a different calculation at the edge. It is independent of the shape Hessian in that file. It does not require the primitive to be a plane. The mixed singular exponent and one coefficient from the physical three-dimensional radial operator are both needed.

## 1. Result

Let $D=\{|u|<R\}$ and let $f$ be any smooth radial graph on the closed disk, regular at the center, with
$$
                      f(R)=0,\qquad f'(R)=1.
$$
At any real positive pole $k$ of (O2), take any angular order $m\ge0$ carrying that pole. Use the real angular factor $\cos(m\vartheta)$ from the $z$ axis, since rotation gives the same pure cosine pole if one starts with a sine mode. Use a primal and bilinear transposed kernel pair $V,\psi$ in this sector. Then the real map on radial velocities
$$
 h\ \longmapsto\ \int_D h(1+|\nabla f|^2)\,\zeta q\,du,\qquad
       \zeta=V|_f,\quad q=\psi_{xx}|_f,                             \tag{R1}
$$
is onto $\mathbb C$, even with $h$ compactly supported strictly inside any full inner collar. The two vectors are each taken nonzero. The conclusion includes poles with higher algebraic multiplicity.

Consequently there is a smooth radial velocity preserving every rim jet such that for the perturbed graphs $f+t h$, $t>0$ small, an outgoing auxiliary pole approaches $k$ from the open upper half-plane. There is also such a perturbation into the open lower half-plane. The assertion is per chosen angular order, even if several orders occur at the same real frequency. This does not show that a real pole exists or exclude an upper pole. The pure horizontal plane has already been excluded at a radial graph by the rotation argument of (O4).

## 2. Two mixed fields in the same angular order

In a pure cosine order the primal kernel has dimension at most one by the primitive injection in oblique.md §3, because regular planar Helmholtz solutions of this order on the disk are multiples of $J_m(kr)\cos(m\vartheta)$, where $r=|u|$. Equivalently separation in the radius gives the Bessel equation and its unique regular solution up to a scalar. The index-zero argument of (O3) applies within that angular sector. Thus both kernels have dimension exactly one when that order carries the pole.

Write $W$ for the outgoing primitive of $V$. The planar function $-W|_f$ extends from the disk to all horizontal coordinates by the indicated Bessel formula. Add this $x$-independent function to $W$ and call the resulting field $U$. We have
$$
           U_x=V,\qquad U|_f=0,\qquad U_x=0
                                 \ \text{on the exterior plane}.
$$
This is an auxiliary mathematical construction in a single order. The injection used here is valid before prescribing the actual incident wave. In particular $U$ has finite energy locally at the rim and is nonzero, and its $x$ derivative also has finite energy there.

The transpose field gives $Z=\psi_x=Z_b$ by (F6). The hypotheses used for that step are the transpose equation, finite energy of $\psi$ and the right-angle outer crossing. No physical column is required. Thus $Z$ satisfies the same mixed conditions as $U$ off the rim but has a nonzero singular coefficient. By invariance and uniqueness its $b$ and the $c_b$ of (F2) have the form
$$
        b=b_0\cos(m\vartheta),\qquad
        c_b=c_0\cos(m\vartheta),\qquad
                     b_0\ne0,\quad\Im(c_0/b_0)>0                     \tag{R2}
$$
by the strict power in (F3).

After removing the angular factor from either mixed field, multiply its meridional function by $\sqrt r$. The new function $y$ solves
$$
  (\partial_x^2+\partial_r^2+\mathcal V(r))y=0,\qquad
           \mathcal V(r)=k^2-\frac{m^2-1/4}{r^2}.                    \tag{R3}
$$
This follows directly from $\partial_r^2+r^{-1}\partial_r-m^2/r^2$. The mixed conditions are unchanged. There is no issue at the axis in this transformation because it will only be used near $r=R>0$.

## 3. Third-order reduction to a straight sector

Let the physical complex transverse coordinate be $(r-R)-i x$ and use a new coordinate $w=s e^{i\theta}$ in $0<\theta<\alpha=3\pi/4$. There is a real-coefficient polynomial
$$
               P(w)=w+a_2 w^2+a_3 w^3+a_4 w^4
$$
taking the positive real ray to the exterior plane and the ray $\theta=\alpha$ to the graph through order four at the vertex. In the graph equation $-\Im P=f(R+\Re P)$ the contribution of $a_j$ at order $s^j$ is $-\sin(j\alpha)-\cos(j\alpha)$ times $a_j$, nonzero for $j=2,3,4$. Choose them successively. This use of finite jets does not assume analyticity.

Correct this map by $O(s^5)$ to make both faces exact, keeping the coordinate directions orthogonal at the two faces. On $\theta=\alpha$ take the point of the true graph with the same horizontal coordinate as $P$ there. The displacement is $O(s^5)$ with smooth dependence on $s$. Prescribe the $\theta$ derivative there to be $i s$ times the derivative in $s$ of that corrected boundary curve, again an $O(s^5)$ correction to $P_\theta$. Extend the two corrections by fixed smooth angular cutoffs prescribing the value and first angular derivative independently at $\alpha$ and zero near zero angle. The correction remains $O(s^5)$ under $s\partial_s,\partial_\theta$ and any fixed number of their iterations. Its Cartesian first derivative is $O(s^4)$. Thus the corrected map is a local diffeomorphism away from the vertex and bi-Lipschitz to the vertex on a small sector by closeness to the identity.

In logarithmic coordinates $\tau=\log s$ the equation takes the form
$$
 (\partial_\tau^2+\partial_\theta^2)y
       +s^2 V_0 y+s^3 V_1\cos\theta\, y+s^4 \mathcal R y=0,
 \qquad
 V_0=\mathcal V(R),\qquad V_1=\mathcal V'(R)+4a_2\mathcal V(R),       \tag{R4}
$$
where $\mathcal R$ has order at most two with coefficients bounded with all derivatives in $(\tau,\theta)$ near $\tau=-\infty$. Indeed before the correction the Laplacian changes conformally and the potential is $|P'|^2\mathcal V(R+\Re P)$. In divergence form the corrected principal coefficient in Cartesian coordinates differs from the identity by $O(s^4)$, and each Cartesian derivative costs at most one inverse power. Multiplication by $s^2$ gives the stated logarithmic bounds. We retain exact $\partial_\theta y=0$ at zero and $y=0$ at $\alpha$. The graph traces of the physical $x$ derivatives of both original mixed fields, after angular separation, are the corresponding $s^{-1}\partial_\theta y|_\alpha$ times the **same nonvanishing real function**. Indeed the tangential derivative along the graph is zero. The coordinate change is nonsingular and transverse, the physical graph normal has nonzero $x$ component and the factor $1/\sqrt r$ is real.

## 4. Expansion of a real component

For any real component of the separated mixed fields, if it is nonzero near the rim, its first exponent is
$$
                    \mu=-2/3+4j/3,\qquad j=0,1,2,\ldots .            \tag{R5}
$$
The singular value $-2/3$ is absent for finite-energy components. For the components of $U$ the value $2/3$ is also absent because its $x$ derivative would fail to have finite energy, as in (E2). We claim that the angular derivative on the Dirichlet face, with the common $s^{-1}$ factored as shown, is
$$
 \begin{aligned}
    \left.s^{-1}\partial_\theta y\right|_\alpha
       = A_\mu s^{\mu-1}
         \left[
                1+B_\mu s^{4/3}
                 -\frac{V_0}{4(\mu+1)}s^2
                 +D_\mu s^{8/3}
                 +\frac{\sin\alpha\,V_1}{4(\mu+1)}s^3
                 +o(s^3)
          \right],
 \qquad A_\mu\ne0 .                                                 \tag{R6}
 \end{aligned}
$$
The coefficients $B_\mu,D_\mu$ are not prescribed. All coefficients here are real.

### Strip justification and finite order

Cut off the field smoothly near the vertex in the sector and use the full strip in $\tau$. A function has weight $a$ in this argument when multiplication by $e^{-a\tau}$ puts it in the indicated ordinary strip Sobolev space. Each of the fields starts in weight $-1$ in $L^2$ by physical $L^2$. For finite energy one can start in weight zero by angular Poincaré. Smooth local estimates on overlapping unit strips with the mixed endpoints separated give the same weight for all fixed derivative orders. The coefficients have uniform smooth bounds and the boundary operators at the two ends are fixed.

For the operator $\partial_\tau^2+\partial_\theta^2$ a right side in weight $a$, away from the indicial exponents $\pm(2n+1)2/3$, has an inverse in that weight by the denominators $(a+i\xi)^2-((2n+1)2/3)^2$ in the Fourier and angular variables. In particular $L^2$ gives $H^2$ with the mixed endpoints, and local estimates then give the higher bounds for smooth loads. Increasing the weight from $a$ to $a'>a$ when the right side allows it adds precisely the homogeneous powers with exponents in $(a,a')$. Indeed after subtracting the full-strip inverse in the new weight each angular mode has only its two homogeneous powers. Near negative infinity the old weight excludes exponents below $a$. At positive infinity the cutoff and the new weight exclude those above $a'$. This proves the assertion, including for a cutoff remainder after finite powers are subtracted.

Equation (R4) allows gains of any step less than two until a first nonzero homogeneous term occurs. If all terms were absent, the field would vanish to infinite order. Here this alternative is impossible even though we used only smooth walls. For clarity, map the straight sector to a quadrant by $\omega=w^{2/3}$. In the divergence equation the coefficient is $I+O(|\omega|^6)$ with derivative of the error $O(|\omega|^5)$, since conformal change rotates the principal error. The potential is bounded, the additional Jacobian being $O(|\omega|)$. The coefficient has zero cross entry at both axes by the orthogonal coordinate construction. Reflect evenly across the Neumann side and oddly across the Dirichlet side, reflecting the coefficient on both indices and the potential evenly. The result solves an equation with a symmetric Lipschitz principal coefficient and bounded real potential. Under the infinite-order alternative it is $H^1$ through the origin, and the equation holds there by logarithmic cutoffs. In two dimensions these have squared gradient norm tending to zero, and bounded tests suffice.

One can remove this potential locally. On a small disk solve the same real equation for a multiplier $g$ with boundary value one. After scaling to a unit disk the coefficient tends to $I$ in $W^{1,\infty}$, and the potential tends to zero in $L^\infty$ by the scale factor. The zero-boundary Poisson inverse $L^p\to W^{2,p}$ on a disk, for a fixed $p>2$, and a Neumann series give $g-1$ small in $W^{2,p}$, hence in $C^1$. Dividing by this positive $g$ gives a divergence equation with coefficient $g^2$ times the original one, symmetric Lipschitz and positive. Rescale the coefficient by its scalar value at the origin. The frequency computation of oblique-flux.md §3, valid also for $n=2$, gives a lower power bound on sphere mass for a nonzero solution. The putative all-weight bounds, with strip Sobolev embedding and the power coordinate change, contradict this. Nontriviality near the vertex is understood whenever applying this argument. This proves (R5).

### Coefficients through relative order three

Write the first term as $a_\mu s^\mu\cos(\mu\theta)$. There is no coefficient of relative order one in (R4). Through relative order three the other free homogeneous exponents are $\mu+4/3$ and $\mu+8/3$. The first forced term is
$$
          -a_\mu\frac{V_0}{4(\mu+1)}
                              s^{\mu+2}\cos(\mu\theta).
$$
At order $\mu+3$ use $a_\mu V_1 s^{\mu+3}g_\mu(\theta)$, where
$$
 \begin{aligned}
 g_\mu''+(\mu+3)^2g_\mu
                      &=-\cos\theta\cos(\mu\theta),\\
 g_\mu&=-\frac{\cos((\mu+1)\theta)}{8(\mu+2)}
         -\frac{\cos((\mu-1)\theta)}{16(\mu+1)}
         +\frac{\mu\cos((\mu+3)\theta)}{16(\mu+2)(\mu+1)} .
 \end{aligned}
$$
Substitution gives $g_\mu'(0)=g_\mu(\alpha)=0$ and
$$
           \frac{g_\mu'(\alpha)}{-\mu\sin(\mu\alpha)}
                               =\frac{\sin\alpha}{4(\mu+1)} .
$$
No denominator vanishes for (R5).

For a precise remainder, after isolating the leading power the right side of the flat equation is in every weight below $\mu+2$. Shift to $\mu+4/3-\varepsilon$ with small $\varepsilon>0$. Subtract the two explicit forced terms as well as the leading power, using the same cutoff. The remaining right side lies in every weight below $\mu+10/3-\varepsilon$ by (R4). Shift to any nonexceptional weight strictly between $\mu+3$ and $\mu+10/3-\varepsilon$. This introduces only the two listed free exponents. The higher strip bounds and trace embedding give (R6).

## 5. Why a common phase of the shape products is impossible

Suppose the real image of (R1) were a proper real subspace of $\mathbb C$. Multiplying one field by a constant phase and using all real radial bump velocities, the product of the two radial traces $\zeta_m q_m$ would be real on a whole inner collar, since the omitted factors are positive. By the common nonvanishing real factor in §3, the product of the two traces in (R6), now for the complex separated fields, is real as well.

Rotate the two fields by opposite phases so that the leading coefficient of the singular field $Z$ is positive real. For its real and imaginary components the first exponents are
$$
            \mu_0=-2/3,\qquad \mu_0+d=2/3,
                  \qquad d=4/3 .
$$
Indeed after this rotation the imaginary part has no singular coefficient and has nonzero positive-exponent coefficient by (R2). The change of variables and the $\sqrt r$ multiplier are real. They preserve the first exponent of a real component, up to a nonzero real factor in the coefficient, since the transverse change has identity differential and $\sqrt R\ne0$.

The product being real implies that the leading coefficient of $U$ is real. Its real component has some first exponent $\mu\ge2$ by §4. Its imaginary component cannot vanish identically, since the imaginary component of $Z$ has nonzero trace in (R6). Comparing the lowest powers in the imaginary part of the product gives the first exponent $\mu+d$ for this imaginary component. Thus after discarding the common nonzero real factors the two products
$$
             (\Re U)_\theta(\Im Z)_\theta,
             \qquad
             (\Im U)_\theta(\Re Z)_\theta
$$
on the straight Dirichlet ray sum to zero, with opposite leading coefficients. The notation here refers to the separated fields after the real changes of §2–3.

Normalize each product by its leading term. The relative-order coefficients at powers two and three must match. No combinations of the free powers $4/3,8/3$ contribute to either order. Formula (R6) therefore gives
$$
                 V_0\,D=0,\qquad V_1\,D=0,\qquad
 D=\left(\frac1{\mu+1}-\frac1{\mu+d+1}\right)
      -\left(\frac1{\mu_0+1}-\frac1{\mu_0+d+1}\right).
$$
The function $s\mapsto 1/(s+1)-1/(s+d+1)$ decreases strictly for $s>-1$, hence $D\ne0$. This would give both $\mathcal V(R)=0$ and $\mathcal V'(R)=0$. But
$$
                       \mathcal V'(R)=\frac{2(m^2-1/4)}{R^3}\ne0
$$
for every integer order. This contradiction proves (R1). In particular the equality threshold in (L1) is handled by the third-order coefficient. Omitting the three-dimensional radial weight from (R3) would change the calculation.

## 6. Passage to an actual pole displacement

Use the scalar analytic reduction in that angular sector at $k$. Let the variable frequency be $k+z$ and let the deformation parameter be $t$. In kernel and transpose coordinates as in (P4) the reduced scalar has expansion
$$
             C_s z^s + t\,H(h)+O(z^{s+1})+O(tz)+O(t^2),
                      \qquad C_s\ne0,\quad s\ge1,
$$
where $H(h)$ is (R1) after the fixed normalization of the two kernel vectors. Choose a real radial $h$ with $H(h)=-C_s i^s$. Put $z=t^{1/s}w$ for $t>0$ and divide by $t$. The limiting polynomial $C_s(w^s-i^s)$ has a simple root at $i$. A small upper-half-plane circle about that root gives a nearby outgoing pole for all sufficiently small positive $t$ by root counting. Replacing $i$ by $-i$ gives the lower displacement. Angular sectors remain invariant because the velocity is radial. This completes the proof.
