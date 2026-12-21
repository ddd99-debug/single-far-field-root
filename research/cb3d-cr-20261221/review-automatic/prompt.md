Run_id: 20261221T131232Z_0e004dde4b48. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Assume the two open exposed faces are connected, the indicated surface incidence is exact, and $G_A$ is the union of $E,Q,\Sigma$. Use model frequency one. In the chapters AD and PD the variable naming for the two *real Dirichlet modes* of $Q$ may differ. There is no Robin operator in this test.
Prove AD1–AD5 including automatic continuation and the alternative for all completions, and PD for the separately stated sufficient condition. In AD1 the additional general smooth-frame sufficient condition uses the precise definition given at the end of AD5. Only the circular case of that additional condition uses (PD.1) with complex angle. No actual counterexample is claimed.
# A test of every completion using one smooth chamber with critical sampling

## AD1. What is automatic and how to use it

Use the one-room right-angle mirror geometry in the statement. The two faces of the envelope are fixed and $\Sigma$ is connected. No analyticity is assumed, even on the open surfaces. The seam can be any smooth embedded closed curve in the mirror plane. By a completion we mean any admissible choice of the interior wall giving that same one-room exterior and the prescribed smooth join; take the same side for $Q$ throughout.

On $\Sigma$ near the seam take coordinates $(u,y)$ where $y$ is nearest seam arclength and $u$ is the projection onto the inward unit conormal of the surface at that seam point. This is a smooth collar by the inverse function theorem. In **one** completion (called the probe), suppose there are two fixed real Dirichlet modes $w_1,w_2$ of its room at one. For each $l=1,2$ use the actual discrepancy
$$
              d_l(u,y)=g_l-\partial_\nu w_l .
$$
No normalization or basis restriction is needed. Suppose on a dense set of $y$ (allowed to depend on $l$) the sum of the positive zero radii of $d_l(\cdot,y)$ tending to zero, weighted by multiplicities in $u$, diverges. Identity on a short interval $(0,\epsilon)$ counts. In particular it suffices to have exact simultaneous equality on disjoint complete graphs at distances comparable with $r_i\downarrow0$ with $\sum r_i=\infty$. The graphs can also be replaced by disjoint winding curves at these distances since they meet every meridian.

**Theorem AD.** Under these hypotheses one of the following holds.

* Both full equalities on the probe hold, and the probe itself gives a counterexample to complete three-dimensional CB.
* There is no matching completion of this envelope, even with a different interior wall and no restriction on its spectrum.

In particular **one** nonzero discrepancy at **one** open point of this probe decides against every completion. The alternatives use no bound whatsoever on the norms of the wall sequence that might have been used to construct the probe. A further sufficient condition for the first alternative, when the open face is analytic, is the tangent disk condition (PD.1) locally along the seam with a common radius and smooth parameters, as in PD for the circle. Below we need only a local version to prove the dichotomy even without analyticity.

The proof includes an automatic continuation fact at a putative match. On some open subarc of **every** open seam arc, the exposed graph has a bounded holomorphic continuation in $u$ to
$$
                 \Re u>D|u|^2,\qquad |u|<r_*,                 \tag{AD.1}
$$
of order $O(|u|^2)$, with all fixed real arclength derivatives of the same order after arbitrary fixed shrinkages. There are full smooth power expansions in that region. Neither a nonzero second-order coefficient everywhere nor a finite angular rank is required. The estimate follows from the single actual smooth wall of a hypothetical match. This fact is used for a **different** room; a conormal of its own exterior field is never substituted for $g_l$.


# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

. Proof:
# theorem thm:all_completions_critical_density

## statement
Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Assume the two open exposed faces are connected, the indicated surface incidence is exact, and $G_A$ is the union of $E,Q,\Sigma$. Use model frequency one. In the chapters AD and PD the variable naming for the two *real Dirichlet modes* of $Q$ may differ. There is no Robin operator in this test.
Prove AD1–AD5 including automatic continuation and the alternative for all completions, and PD for the separately stated sufficient condition. In AD1 the additional general smooth-frame sufficient condition uses the precise definition given at the end of AD5. Only the circular case of that additional condition uses (PD.1) with complex angle. No actual counterexample is claimed.
# A test of every completion using one smooth chamber with critical sampling

## AD1. What is automatic and how to use it

Use the one-room right-angle mirror geometry in the statement. The two faces of the envelope are fixed and $\Sigma$ is connected. No analyticity is assumed, even on the open surfaces. The seam can be any smooth embedded closed curve in the mirror plane. By a completion we mean any admissible choice of the interior wall giving that same one-room exterior and the prescribed smooth join; take the same side for $Q$ throughout.

On $\Sigma$ near the seam take coordinates $(u,y)$ where $y$ is nearest seam arclength and $u$ is the projection onto the inward unit conormal of the surface at that seam point. This is a smooth collar by the inverse function theorem. In **one** completion (called the probe), suppose there are two fixed real Dirichlet modes $w_1,w_2$ of its room at one. For each $l=1,2$ use the actual discrepancy
$$
              d_l(u,y)=g_l-\partial_\nu w_l .
$$
No normalization or basis restriction is needed. Suppose on a dense set of $y$ (allowed to depend on $l$) the sum of the positive zero radii of $d_l(\cdot,y)$ tending to zero, weighted by multiplicities in $u$, diverges. Identity on a short interval $(0,\epsilon)$ counts. In particular it suffices to have exact simultaneous equality on disjoint complete graphs at distances comparable with $r_i\downarrow0$ with $\sum r_i=\infty$. The graphs can also be replaced by disjoint winding curves at these distances since they meet every meridian.

**Theorem AD.** Under these hypotheses one of the following holds.

* Both full equalities on the probe hold, and the probe itself gives a counterexample to complete three-dimensional CB.
* There is no matching completion of this envelope, even with a different interior wall and no restriction on its spectrum.

In particular **one** nonzero discrepancy at **one** open point of this probe decides against every completion. The alternatives use no bound whatsoever on the norms of the wall sequence that might have been used to construct the probe. A further sufficient condition for the first alternative, when the open face is analytic, is the tangent disk condition (PD.1) locally along the seam with a common radius and smooth parameters, as in PD for the circle. Below we need only a local version to prove the dichotomy even without analyticity.

The proof includes an automatic continuation fact at a putative match. On some open subarc of **every** open seam arc, the exposed graph has a bounded holomorphic continuation in $u$ to
$$
                 \Re u>D|u|^2,\qquad |u|<r_*,                 \tag{AD.1}
$$
of order $O(|u|^2)$, with all fixed real arclength derivatives of the same order after arbitrary fixed shrinkages. There are full smooth power expansions in that region. Neither a nonzero second-order coefficient everywhere nor a finite angular rank is required. The estimate follows from the single actual smooth wall of a hypothetical match. This fact is used for a **different** room; a conormal of its own exterior field is never substituted for $g_l$.


# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

## proof
# A test of every completion using one smooth chamber with critical sampling

## AD1. What is automatic and how to use it

Use the one-room right-angle mirror geometry in the statement. The two faces of the envelope are fixed and $\Sigma$ is connected. No analyticity is assumed, even on the open surfaces. The seam can be any smooth embedded closed curve in the mirror plane. By a completion we mean any admissible choice of the interior wall giving that same one-room exterior and the prescribed smooth join; take the same side for $Q$ throughout.

On $\Sigma$ near the seam take coordinates $(u,y)$ where $y$ is nearest seam arclength and $u$ is the projection onto the inward unit conormal of the surface at that seam point. This is a smooth collar by the inverse function theorem. In **one** completion (called the probe), suppose there are two fixed real Dirichlet modes $w_1,w_2$ of its room at one. For each $l=1,2$ use the actual discrepancy
$$
              d_l(u,y)=g_l-\partial_\nu w_l .
$$
No normalization or basis restriction is needed. Suppose on a dense set of $y$ (allowed to depend on $l$) the sum of the positive zero radii of $d_l(\cdot,y)$ tending to zero, weighted by multiplicities in $u$, diverges. Identity on a short interval $(0,\epsilon)$ counts. In particular it suffices to have exact simultaneous equality on disjoint complete graphs at distances comparable with $r_i\downarrow0$ with $\sum r_i=\infty$. The graphs can also be replaced by disjoint winding curves at these distances since they meet every meridian.

**Theorem AD.** Under these hypotheses one of the following holds.

* Both full equalities on the probe hold, and the probe itself gives a counterexample to complete three-dimensional CB.
* There is no matching completion of this envelope, even with a different interior wall and no restriction on its spectrum.

In particular **one** nonzero discrepancy at **one** open point of this probe decides against every completion. The alternatives use no bound whatsoever on the norms of the wall sequence that might have been used to construct the probe. A further sufficient condition for the first alternative, when the open face is analytic, is the tangent disk condition (PD.1) locally along the seam with a common radius and smooth parameters, as in PD for the circle. Below we need only a local version to prove the dichotomy even without analyticity.

The proof includes an automatic continuation fact at a putative match. On some open subarc of **every** open seam arc, the exposed graph has a bounded holomorphic continuation in $u$ to
$$
                 \Re u>D|u|^2,\qquad |u|<r_*,                 \tag{AD.1}
$$
of order $O(|u|^2)$, with all fixed real arclength derivatives of the same order after arbitrary fixed shrinkages. There are full smooth power expansions in that region. Neither a nonzero second-order coefficient everywhere nor a finite angular rank is required. The estimate follows from the single actual smooth wall of a hypothetical match. This fact is used for a **different** room; a conormal of its own exterior field is never substituted for $g_l$.

## AD2. A true field at an arbitrary order of vanishing

Suppose some completion $A'$ matches. By exterior uniqueness, Rellich and continuation in $E$, $W=U_{A'}$ agrees there with $Z$ and is zero on $\Sigma$ within its own fluid. It is smooth up to the entire physical boundary of $A'$, whose nearby part consists of $M\Sigma$ and the buried wall of this completion. In particular the two sets of jets in this proof come from a single ordinary smooth field. Let $V=\Re W$, which cannot be identically zero because its incoming plane projection takes value one on arbitrarily remote planes, with outgoing correction tending to zero. It has finite order at every point of that smooth boundary.

Indeed, suppose that $V$ were flat at a boundary point. Lift to the harmonic function $e^\tau V$ in four dimensions and use smooth boundary normal coordinates on the product cylinder, orthonormal at the point. Odd reflection of the lifted function and even reflection of the density-weighted inverse metric $A$ give a weak divergence form equation across the plane, because the metric has zero mixed normal entries and the fluxes agree. The matrix is Lipschitz and $A(0)=1$ in matrix notation. Below are details of the elementary frequency bound so that no boundary analyticity assumption enters.

Use $v$ for this real reflected function, $n=4$, and set
$$
 \mu=\hat x^t A\hat x,\quad X=Ax/\mu,\quad
 H(r)=\int_{\partial B_r}\mu v^2,\qquad
 D(r)=\int_{B_r}\nabla v\cdot A\nabla v .
$$
Here $\mu=1+O(r)$ has bounded derivatives, $X=x+O(r^2)$ has derivative $\mathrm{Id}+O(r)$, and $X\cdot\hat x=r$. Neither $D$ nor $H$ can vanish at a small radius by the equation, oddness and nontriviality in the connected exterior. The identities
$$
 \begin{split}
 H'&=((n-1)/r+O(1))H+2D,\\
 D'&=((n-2)/r+O(1))D+2\int_{\partial B_r}(A\nabla v\cdot\hat x)^2/\mu
 \end{split}
$$
hold for almost all radii. For the first use $D=\int_{\partial B_r}v A\nabla v\cdot\hat x$ and integrate the tangential term by parts on the sphere; the tangential part of $A\hat x$ is $O(r)$ with bounded surface derivatives. For the second integrate the divergence of $X(\nabla v\cdot A\nabla v)-2(X\cdot\nabla v)A\nabla v$. The bulk term is $(n-2)D+O(rD)$ by the derivative estimates. These integrations hold on the two smooth halves with matching interface fluxes, or by local $H^2$ regularity. Weighted Cauchy gives $(\log(rD/H))'\ge-C$. Thus $rD/H$ is bounded above as $r\downarrow0$, and integration of the first identity gives $H(r)\ge c r^K$ for some finite $K$. This contradicts flatness.

Let $\Gamma(y)$ be the seam in arclength and use the orthonormal normal frame $e_u(y),e_a(y)$ given respectively by the inward surface conormals of $\Sigma,M\Sigma$. In real coordinates
$$
                X=\Gamma(y)+u e_u(y)+a e_a(y)
$$
the interface is $a=H(u,y)$, $u>0$, and the physical wall is $u=L'(a,y)$ for signed $a$, with fluid $u>L'(a,y)$. A prime on a graph here labels the matching completion. Both graphs start at degree at least two. The same frame applies to the probe with a different $L$ for $a<0$ and identical $L$ for $a\ge0$.

On any open subarc take the least transverse degree $j$ of a nonzero Taylor coefficient of $V$ anywhere on that arc. This exists since otherwise all transverse and hence all mixed jets would vanish. Lower coefficients vanish identically there. Since the normal plane has the Euclidean orthonormal metric at $u=a=0$, the degree $j$ homogeneous part is two-dimensional harmonic by the equation, taking degree $j-2$ for $j\ge2$. It vanishes on the two axes by the two zero faces. Consequently $j$ is even, at least two, and the term is
$$
       P_j(u,a,y)=C(y)\big((u+ia)^j-(u-ia)^j\big)/(2i).
$$
On a smaller arc with compact closure in the first we have $|C|\ge c_0>0$. For every finite order the jets and remainders are uniform there. We will use a subarc of this type.

## AD3. A complex neighborhood from a shrinking real box

Fix a large number $K$. For $z$ in (AD.1) write $r=|z|$, $t=\Re z$. We continue the field at $u=z$ also in the independent variable $a$ for $|a|<2K r^2$, taking $D$ sufficiently large depending on $K$. We give estimates to all fixed orders. No continuation across the real physical boundary is presumed.

At the chosen seam point take the four-dimensional harmonic lift as above. Use the true fluid cylinder cut by the ball of radius $8r$ centered at the lifted point. For complex target $(z,a,0,0)$ in the orthonormal frame at that point (last two coordinates are tangent to the seam and the lift coordinate), use Green's formula with the harmonic kernel in four variables. This kernel is a constant times the reciprocal of
$$
                   (z-p)^2+(a-q)^2+h^2+l^2
$$
at a real boundary point $(p,q,h,l)$. On the spherical part the real part of this denominator is bounded below by $c r^2$. On the physical wall, $|p|\le C_1r^2$ by smoothness and its tangent plane. If $|\Im z|< t/2$, the real part is at least $c t^2$ by $t>Dr^2$. Otherwise the imaginary part has magnitude at least
$$
             2|\Im z|(t-C_1 r^2)-2(8r+2Kr^2)2Kr^2
                        \ \ge\ c r t
$$
for $D$ sufficiently large. In the first case $t\asymp r$, as used in the first estimate. Thus all kernel bounds and any fixed finite derivatives cost at most fixed powers of $1/r$. Green's two boundary terms are ordinary surface integrals; the two boundary portions meet transversely and their junction has surface measure zero.

For clarity one may fix the integration radius in a band $r/2<|z|<2r$, using $8r$ as before and increasing $D$. The same bounds hold. Each such connected parameter region connects to the real interior by decreasing $|\arg z|$ at fixed modulus with $a=0$, after contraction in the $a$ disk. On a real open subset the formula gives the actual field. Thus the holomorphic continuations are compatible on overlaps by uniqueness, as is also seen directly on the overlapping bands. Subtract the ordinary harmonic Taylor polynomial of the lift of high degree $N$ at the base point. It is harmonic term by term by smoothness and the interior equation. The same Green formula gives the polynomial exactly, by continuation. The boundary values and first derivatives of the remainder are $O_N(r^{N+1})$ and $O_N(r^N)$. This proves the full asymptotics of the continued field, to each order by choosing $N$ high enough. In particular we can use all the Taylor terms of the original field on the slice where the extra variable is zero.

The construction also gives the expansions after every fixed number of real $y$ derivatives. For instance differentiate the local representation keeping the physical integration surface fixed in a neighborhood of each chosen center, using the varying target in the chosen moving frame. The margins persist locally at each fixed scale and the differentiated formulas agree on overlaps by the same real identity. At the central parameter subtract the fixed Taylor polynomial of sufficiently high degree there before estimating these differentiated formulas. Its derivatives under this change of frame are precisely the finite-jet expansion of the differentiated field to any prescribed lower order by the ordinary chain rule. Uniformity uses only uniform smooth bounds on the smaller arc.

On $|a|\le K r^2$ the leading part of the continued $V$ is $j C(y) z^{j-1}a$, up to the pure $z^{j+1}$ term from the next degree and $O_K(r^{j+2})$. Choose $K$ so large that on the boundary the displayed term dominates all the others strictly, uniformly for small $r$, and so that the real graph belongs to this disk. Hence there is a unique simple root in the disk, which extends $H$ there by holomorphic uniqueness. The derivative $V_a$ at the root is $j C z^{j-1}+O_K(r^j)$. Successive formal solution is unique: a change in degree $m\ge2$ changes degree $j-1+m$ by $j C$ times that change. Equivalently divide by $z^{j+1}$ after setting $a=z^2 A$, to get a uniformly simple equation in bounded $A$ with full power expansions, including derivatives. Finite Taylor substitution and division by the nonvanishing averaged derivative then give actual asymptotic remainders of any order. Differentiation in $y$ gives the corresponding differentiated bounds by the simple-root formula. This proves the automatic continuation claimed in AD1. In particular $H_z=O(|z|)$ on a smaller region by Cauchy's formula with radius comparable to $|z|^2$ after first subtracting a sufficiently long polynomial.

## AD4. Continuation for the two pressures of the probe

Here we supply the localized variant of the pressure argument. Use a box $0<X,Y<R$, $y\in J$ an interval compactly in the arc above. In the exterior and probe room respectively use the real charts
$$
     u=X+L(\sigma Y,y),\qquad a=\sigma Y+H(X,y),\qquad
                      \sigma=+1,-1 .
$$
These have nonsingular Jacobian at the seam and map the axes onto the actual two boundaries. Each of $\Re Z,\Im Z,w_1,w_2$ has finite energy on its side with zero Dirichlet values on the two near sides. Use the weak gradient matrix $A$ and density $m$ of the Helmholtz form in the box, so for the Cartesian Jacobian $J_0$ they are $|\det J_0|J_0^{-1}J_0^{-t}$ and $|\det J_0|$. In complexifying $X$ retain the fixed real orientation sign, without complex conjugations. Only $H(X,y)$ and its derivatives require continuation. Those are available from AD3. The physical frame is evaluated at real $y$ and the other graph at real $\sigma Y$ throughout.

Take $\delta=\kappa\sqrt{t}$, $0<t\ll1$, with $\kappa>0$ fixed sufficiently small and set
$$
 f=\delta\eta(X/t)\beta(Y/(L_0\delta))\psi(y),
 \qquad X\mapsto Z_\lambda=X+\lambda f,\qquad
        |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1.
$$
Here $\eta,\beta,\psi$ are smooth real cutoffs between zero and one, equal to one near $1$, $0$ and a smaller interval in $J$, with supports respectively in $(1/2,2)$, $[0,1)$ on the half-line and compactly in $J$. Take $L_0$ large. Then $|\nabla_{Y,y} f|\le1/10$ for small $t$, $|f_X|\le C\delta/t$. For real parameters this gives a box diffeomorphism fixing the four distant or lateral sides and preserving the two near faces. On the support $\Re Z_\lambda\asymp t$, $|Z_\lambda|\le C(t+\delta)$ with the AD3 estimates and Cauchy margins of order $t$ if $c_0,\kappa$ are small. Thus
$$
           |A(Z_\lambda,Y,y)-\mathrm{Id}|+
           |m(Z_\lambda,Y,y)-1|\le C L_0\delta
$$
by the orthonormal frame and the first derivative estimates. Every fixed number of derivatives costs at most polynomial growth in $1/t$.

Write $d=1+\lambda f_X$ and $h=\lambda\nabla_{Y,y} f$, and $J_f$ for the triangular derivative with first row $(d,h^t)$ and lower two rows the identity rows. Use
$$
       A_\lambda=d J_f^{-1} A(Z_\lambda,Y,y) J_f^{-t},
       \qquad m_\lambda=d m(Z_\lambda,Y,y).
$$
For $A=\mathrm{Id}$ the transformed matrix has entries $(1+h^th)/d,-h^t,-h,d\,\mathrm{Id}$ in block order. Its real part dominates $c\,\mathrm{diag}(|d|^{-2},1,1)$, a Hermitian inequality since the matrix is complex symmetric. In fact $\Re d=1+O(c_0)$ and $|\Re\lambda|\,|d|\le C c_0$. After weighting the first variable by $|d|$, the first entry of the real part is
$$
     (1+\Re(\lambda^2)|\nabla_{Y,y}f|^2)\Re d
       +2\Re\lambda\Im\lambda|\nabla_{Y,y} f|^2\Im d,
$$
bounded below by $1-1/100-O(c_0)$, and the real mixed block is $O(c_0)$. In these weights the matrix error is $O(|d| L_0\delta)=O(L_0(\delta+\kappa^2))$ since $J_f^{-t}\mathrm{diag}(|d|,1,1)$ is bounded. The real mass stays bounded by the same estimate. Choose $\kappa$ small, then $t$ small. Off the support the operator retains its real smooth coefficients. Taking the box initially small, one-dimensional Poincaré in $Y$ absorbs the mass on $H^1_0$ tests. The resulting inverse has norm at most a fixed power of $1/t$.

Lift the Dirichlet data on the whole box with the actual field. Solve for the correction with zero boundary on the whole box by coercivity. The solution depends holomorphically on $\lambda$ in $H^1$, by the coefficient formulas and local inverse series. It has polynomial norm bounds and agrees with the exact reparametrization for real parameters. This uses no chamber spectral inverse. Its first derivatives at $(t,0,y)$ in the smaller interval are holomorphic with polynomial bounds as well. Indeed on half-balls there of radii comparable with $t$ the boundary is flat with homogeneous zero values. Tangential difference quotients with nested cutoffs, testing with the differentiated solution times the cutoff squared, give estimates at each fixed order with polynomial losses. The gradient terms from differentiated coefficients use lower orders and the differentiated $L^2$ term is bounded by the preceding gradient estimate. The missing second $Y$ derivative follows from the equation since $\Re (A_\lambda)_{YY}\ge c>0$, and further derivatives by increasing normal order. Scaled Sobolev estimates give the point evaluations, obtained as uniform limits of smooth averages for holomorphy.

At such a point the real reparametrization has $f=\delta$ locally. The signed $Y$ derivative there (multiply by $\sigma$) is the physical $\partial_a$ at the graph, since $L_a(0,y)=0$. It suffices to compare these derivatives because on a Dirichlet face $\partial_a=(e_a\cdot\nu)\partial_\nu$ on the solution, with a common nonzero smooth factor. Thus their differences have exactly the prescribed real zeros and orders. They extend to $|\Re z-t|<c_0t$, $|\Im z|<\delta$ by $z=t+\lambda\delta$, with polynomial bounds. These rectangles glue since overlapping ones intersect on a real interval. They cover a disk $\Re z>D'|z|^2$ after increasing $D'$, where the growth is at most polynomial in $1/|z|$.

## AD5. Transfer from a short arc to the whole probe

For each of the indicated dense meridians multiply the difference by $z^N$ for a sufficiently large integer $N$ to obtain a bounded holomorphic function on that disk. If nonzero, take $h>0$ small with nonzero value at $h$. On $|z-h|<h$ divide by any finite list of the zero Blaschke factors with the indicated multiplicities. The supremum bound persists by the maximum principle on circles approaching the boundary. Evaluating at the center gives
$$
 \sum_{u_i<h/2} m_i u_i\le h\log(\mathrm{supremum}/|\mathrm{value\ at\ }h|)
$$
since the modulus of each factor there is $1-u_i/h$. This contradicts divergence. By density and continuity both derivatives agree on an open surface patch.

On a neighborhood of that patch inside the probe room the complex mode $w_1+iw_2$ agrees with $W$. Indeed $W$ is defined on both sides of every open point of $\Sigma$ and has the prescribed data on that surface. Zero extension of the difference across the patch and interior uniqueness give equality. The open set $Q\cap G_{A'}$ has a single component incident to the whole open $\Sigma$ on the room side: join any two surface points along a compact path in the connected smooth open face, cover by fluid balls of $A'$ with a single local side of the probe room and follow the path by a sufficiently short inward offset. Continuation through that component gives equality next to every open face point. It follows that both pressure identities hold everywhere. This step uses no real analyticity of the rest of $\Sigma$.

Finally glue $w_1+iw_2$ to $Z$ along $\Sigma$ in the probe. The traces are zero and the same-direction normal derivatives coincide. This gives a locally finite-energy field by the Lipschitz decomposition, with zero complete physical trace (the seam is surface-null). Every interior test avoids the seam, so Green's formula gives the homogeneous equation throughout the own exterior. The outgoing correction is unchanged, hence uniqueness gives its true total. Reflection gives the second real obstacle's total, equal in the exterior since $Z$ is even by uniqueness. Their full complex amplitudes coincide and the room is nonempty. For any prescribed wave number $k$ and direction $d$ rotate by $P e_z=d$ and scale materials by $k^{-1}P$. Evaluating the fields at $kP^t X$ gives the unit plane and the far-field amplitudes $k^{-1}F(P^t\omega)$ in FF4. Smoothness, all connectivity assumptions and strict positive difference volume are preserved.

This proves the dichotomy. For the sufficient condition mentioned in AD1 in the circular case, the proof PD below uses only the prescribed positive graph and analytic open face, so does not require any matching completion. In the smooth-frame version of that sufficient condition, require (AD.1) with $H=O(|z|^2)$ and its smooth arclength derivatives of this same order on each smaller region. Cauchy's estimate now gives only $H_z=O(\delta^2/t)$ on the deformation support. Replace $\delta$ by $\kappa t^{2/3}$, making the weighted error $O((1+\delta/t)(\delta^2/t+L_0\delta))$ small, as $\delta^3/t^2=\kappa^3$. The continuation thus reaches $\Re z>D'|z|^{3/2}$, with the same divergent-zero test after $z=w-w^{5/4}$ as in PD5. On the analytic open face the conormals are analytic by analytic elliptic boundary regularity for zero Dirichlet data, so equality on a patch extends throughout without $W$. This sufficient test is separate from the automatic estimates under a match.


# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

## PD2. Two real quadrants and a localized complex change

Use a small box $0<X<R,\ 0<Y<R,\ \theta\in\mathbb R/(2\pi\mathbb Z)$ and one of the two charts
$$
       u=X+H(\sigma Y,\theta),\qquad
       a=\sigma Y+H(X,\theta),\qquad
       \sigma=1\ (E),\quad -1\ (Q).
$$
These are true smooth real quadrant charts by the first jets. The fields have finite local energy and zero Dirichlet values on the two adjacent sides $X=0$ and $Y=0$. In $(u,a,\theta)$ the gradient matrix of the weak Helmholtz equation is $\operatorname{diag}(\rho,\rho,\rho^{-1})$ and the mass density is $\rho=b+(u+a)/\sqrt2$. Write $A(X,Y,\theta),m(X,Y,\theta)$ for their pullbacks by the real chart. For example with Jacobian $J$ the first matrix is
$\sigma\det J\, J^{-1}\operatorname{diag}(\rho,\rho,\rho^{-1}) J^{-t}$.
Use the algebraic extension in $X$, with no complex conjugation in the coefficients. Put $A_0=\operatorname{diag}(b,b,b^{-1})$.

Write $p=2$ in the general case and $p=3$ under the stronger graph estimate. Fix $t>0$ small. Let $\delta=\kappa t^{2/(p+1)}$, $\kappa>0$ a small fixed constant. Put
$$
  f(X,Y)=\delta\,\eta(X/t)\,\beta(Y/(L\delta)),
$$
where $\eta,\beta$ are real smooth cutoffs, between zero and one, $\eta=1$ near 1 with support in $(1/2,2)$ and $\beta=1$ near zero, supported for $Y/(L\delta)<1$. First choose $L$ large so $|f_Y|\le1/10$. We have $|f_X|\le C\delta/t$. In the box use
$$
      X\mapsto Z_\lambda=X+\lambda f(X,Y),\qquad
      |\Re\lambda|<c_0 t/\delta,\qquad |\Im\lambda|<1               \tag{PD.4}
$$
leaving $Y,\theta$ unchanged. For real parameters in this range we have a diffeomorphism of the box to itself, fixed on the two far sides and $X=0$, preserving $Y=0$. Choose $c_0$ small. On the support, $\Re Z_\lambda\asymp t$ and $|Z_\lambda|\le C(t+\delta)$. Hence (PD.1) holds with room for disks of radius $c' t$ in both arguments about each such point with real $\theta$ for small $t$, choosing $\kappa$ sufficiently small also in the $p=3$ case. Cauchy estimates give
$$
 |\partial_z H|+|\partial_\theta H|
      \le C (t+\delta)^p/t,
 \quad
 \|A(Z_\lambda,Y,\theta)-A_0\|+|m(Z_\lambda,Y,\theta)-b|
      \le C\big((t+\delta)^p/t+L\delta\big).                       \tag{PD.5}
$$
The $Y$ arm is evaluated only on the real line. Its first derivatives are $O(Y)$ and its value is $O(Y^2)$. Derivatives of every fixed order in the three real coordinates of these coefficients grow at most polynomially in $1/t$ by the same estimates and ordinary smoothness of the $Y$ arm.

## PD3. Coercivity in the deformed variables

Apply the algebraic change with Jacobian
$$
       J_f=\begin{pmatrix}d&h&0\\0&1&0\\0&0&1\end{pmatrix},
       \qquad d=1+\lambda f_X,\quad h=\lambda f_Y .
$$
The new gradient matrix and mass are
$$
    A_\lambda=d J_f^{-1} A(Z_\lambda,Y,\theta)J_f^{-t},\qquad
    m_\lambda=d m(Z_\lambda,Y,\theta).
$$
One must check ellipticity even where $|d|\gg1$. For $\lambda=i\tau$ the real part of the principal matrix with $A$ replaced by $A_0$ is diagonal,
$$
      \operatorname{diag}\big(
       b(1-\tau^2 f_Y^2)/|d|^2,\ b,\ b^{-1}\big).
$$
This is also its Hermitian part since the matrix is symmetric. For $\lambda=\lambda_0+i\tau$ the real part from $A_0$ has first entry
$$
 b\,\frac{(1+(\lambda_0^2-\tau^2)f_Y^2)\Re d
                       +2\lambda_0\tau f_Y^2\Im d}{|d|^2},
$$
off-diagonal entry $-b\lambda_0 f_Y$, and other diagonal entries $b\Re d,b^{-1}\Re d$. Since $|\lambda_0|(1+|f_X|)\le C c_0$ for small $t$, it still dominates $c_b\operatorname{diag}(|d|^{-2},1,1)$ by taking $c_0$ small. The matrix error in these weights is bounded by
$$
 C |d| \|A-A_0\|
       \le C (1+\delta/t)((t+\delta)^p/t+L\delta),
$$
because $J_f^{-t}\operatorname{diag}(|d|,1,1)$ has bounded norm. The bound can be made arbitrarily small, first fixing $\kappa$ small and then $t$ small, since $\delta^{p+1}/t^2=\kappa^{p+1}$ and $\delta^2/t\le\kappa^2$ for $t<1$. The real part of the mass is bounded by the same calculation and bounded $\Re d$. Outside the support use the unchanged real coefficients. Choose the box size $R$ small so that the mass term is absorbed by the $Y$-derivative on zero-boundary tests using one-dimensional Poincaré. This proves coercivity on $H^1_0$ of the box with periodic angle, with inverse bound polynomial in $1/t$ in the ordinary energy norm. Smallness choices are compatible: the constants in the local estimates are bounded on a previously fixed chart, and shrinking $R$ only requires using smaller $t$ afterward.

## PD4. From the local inverse to the conormal

Take any one of the four real fields $Z_l,v_l$ in its own box. Use the actual field in the real chart as the fixed $H^1$ lift of the box boundary values. The coefficients in PD3 are holomorphic functions of $\lambda$ with values in the bounded coefficients on the real box, by the disk margins and the explicit formula. Solving for the difference with the lift on the zero-boundary space gives an $H^1$-valued holomorphic family $W_\lambda$ by local inverse series, of norm bounded by a polynomial in $1/t$. For real $\lambda$ in (PD.4) it is exactly the transformation of the actual field, by the weak change of variables and uniqueness. All far-side data stay unchanged and the other two data are zero. This local inversion has no spectral assumption on the full room.

Near $(t,0,\theta)$ the solutions are smooth up to the flat zero boundary $Y=0$. On half balls of radii comparable to $t$, separated from $X=0$, the bounds on all fixed derivatives are at most polynomial in $1/t$ uniformly on (PD.4). Indeed use tangential difference quotients in $X,\theta$ with nested cutoffs of derivative $O(1/t)$, testing the differentiated equation against the cutoff square times the differentiated unknown. The inverse ellipticity constant, coefficient norms through each fixed order and inverse cutoff margins are polynomially bounded by PD2–PD3. All gradient terms with differentiated coefficients use previously bounded derivatives, and a first differentiated $L^2$ norm is controlled by the preceding gradient norm. Absorption therefore costs only a fixed additional power at each finite step. The missing double $Y$ derivatives follow by solving the equation for $\partial_Y^2$ since $\Re (A_\lambda)_{YY}$ is uniformly positive, and higher ones by repeated differentiation in increasing normal order. Scaled Sobolev embedding gives the asserted bounds, also for fixed angular derivatives of the resulting conormal. The evaluations of these derivatives are holomorphic in $\lambda$: approximate them by tests in the half balls, using the uniform higher estimates for local uniform convergence.

At $(t,0,\theta)$ the real change has $f=\delta$ and $f_Y=0$, and $\partial_Yu=0$, $\partial_Ya=\sigma$ at the boundary in the original quadrant map. Thus
$$
        \sigma\partial_Y W_\lambda(t,0,\theta)
       =\partial_a W^{\rm phys}(t+\lambda\delta,
                          H(t+\lambda\delta,\theta),\theta)
$$
for real $\lambda$, writing $W^{\rm phys}$ for the corresponding field in $(u,a,\theta)$. Its derivative in direction $\nu$ is this expression times
$$
        \big(1+H_u^2+\rho^{-2}H_\theta^2\big)^{1/2}
$$
by the boundary condition, with positive sign since $E$ is on the side $a>H$. The factor extends on (PD.4) by (PD.5) with its branch near one. Thus the measured conormal extends to the rectangles
$|\Re z-t|<c_0 t$, $|\Im z|<\delta$. Every pair of overlapping rectangles intersects on the real line, so the functions agree by uniqueness. Their union covers (PD.3) with exponent $(p+1)/2$ for sufficiently large $D'$ and small $r'$. The polynomial bounds in $1/t$ imply polynomial bounds in $1/|z|$ there since $\Re z\ge D'|z|^{(p+1)/2}$. This proves the continuation. The angular parameter and all its real derivatives are retained.

## PD5. Zeros and the borderline weight

Put $\zeta(w)=w-w^{5/4}$ using the principal branch for $\Re w>0$. For all sufficiently small $w$ in this half-plane the image is inside (PD.3) for either exponent. Indeed in fixed narrow sectors next to the two imaginary rays the real part of $w^{5/4}$ is negative with magnitude at least $c|w|^{5/4}$, and in the remaining sector $\Re w\ge c|w|$. Moreover $|\zeta(w)|\asymp |w|$, and on the short positive interval $\zeta$ increases with derivative bounded above and below by positive constants. Take a small disk $|w-h|<h$, $h>0$, mapped into this region. A real meridian discrepancy gives a bounded holomorphic function there after composition with $\zeta$ and multiplication by $w^N$ with a sufficiently large fixed integer $N$. The same is true for every fixed finite collection of angular derivatives by increasing $N$.

If the resulting function is not identically zero, choose a center with nonzero value (decrease $h$ if needed). If its supremum is at most $M$ and center modulus is $m>0$, then all the positive zeros $u_i=\zeta(w_i)$ for $0<w_i<h/2$ satisfy
$$
       \sum_i m_i u_i\le
       \sum_i m_i w_i\le h\log(M/m).                            \tag{PD.6}
$$
In fact on the unit disk with coordinate $(w-h)/h$ divide by any finite collection of zero Blaschke factors, respecting multiplicities. By the maximum principle on circles approaching radius one, the quotient has the same upper bound. Evaluate at the center and use $-\log(1-w_i/h)\ge w_i/h$. Thus (PD.2) forces meridian identity. The two fields have real analytic conormals on the open analytic arm by analytic boundary regularity for the homogeneous equation with analytic zero Dirichlet data. In particular identity on the set of meridians in PD1 gives identity on the connected open face, first by angular analyticity for fixed small radii and then by continuation on the surface.

For uniformity in angle suppose one discrepancy is nonzero on the open face. It cannot be identically zero on the open collar by analyticity. Take one fixed small positive radius where its analytic angular function is nonzero as a function. Meridians of identity belong to its finite zero set. Near any such angle $\theta_0$ divide the discrepancy by $(\theta-\theta_0)^k$, where $k$ is the first angular derivative order for which the meridian function is not identically zero. This $k$ is finite by the chosen radius, and lower derivatives vanish also on the continuation by holomorphic identity. Taylor's integral formula in the real angle and PD4 give the same polynomial growth for the quotient with a possibly increased exponent. At the central angle this quotient has a nonzero meridian function. Hence after choosing $h$ with nonzero center evaluation, (PD.6) has a uniform bound on a neighborhood by continuity and the uniform upper bounds. Near every other angle apply the same argument with $k=0$. Take a finite cover and the smallest of the resulting positive collars. This proves the uniform necessary bound when one discrepancy is nonzero.

## PD6. Returning to the actual pure incident wave

When both pressure equalities hold on $\Sigma$, glue $v_1+i v_2$ on $Q$ to $Z$ on $E$. The traces are both zero and the same-direction normal derivatives agree. The combined function belongs locally to the energy space with zero physical trace on $I$ and $M\Sigma$. This follows from trace gluing on the smooth interface and integration of first derivatives on the two Lipschitz pieces, the edges being surface null. Compact interior tests in $G_A$ avoid the edge on $\partial A$, so Green's identity gives the homogeneous equation throughout $G_A$. The outgoing condition is that of $Z-e^{iz_{\rm phys}}$ outside a ball. Uniqueness gives the actual $U_A$. By reflection the analogous solution for $MA$ agrees with it on $E$ since $Z$ is mirror even by the same exterior uniqueness. Thus all observed complex amplitudes agree. The individual materials are legal by hypothesis and unequal because $Q$ is nonempty. For prescribed $k,d$ choose a rotation $P e_z=d$ and scale the bodies by $k^{-1}P$. The fields are evaluated at $kP^\top X$, preserving unit incident coefficient, with the FF4 amplitudes transformed to $k^{-1}F(P^\top\omega)$. The density hypothesis has not been realized here.


Use AGENTS.md to verify the above proof for the statement.