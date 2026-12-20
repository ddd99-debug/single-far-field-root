# A single smooth radiating pair passing the two parabolic rim tests to all orders

HM author proof. We upgrade [rooms-caps-jets.md](rooms-caps-jets.md) from any one prescribed finite order to **every order on the same two bodies**. The limiting walls are smooth but no longer analytic at the circles. The comparison has one real chamber phase and retains the opposite incident atom. These qualifications are essential.

## 1. Statement and exact dependencies

Keep the fixed translated housing, the two fixed crossing radii $R_i,R_o$ and the scalar template in §§1–2 of the jets note. For any $0<\eta<1$ and $L\ge1$ there is a **single** legal $C^\infty$ pair $B=MA$, $JA=A$, arbitrarily close in $C^1$ to the template, with the following properties.

1. The two complete walls have at both crossing circles the full infinite jets of the signed model paraboloids and their reflections (U1). Each wall is analytic away from these circles, agrees with neither model on an open collar, and has no open rotational patch. The aperture, hidden chamber, connected exteriors and positive geometric clearances of the physical construction are preserved. Near an edge this refers to the transverse crossing angle and clearance away from the edge. The auxiliary source supports themselves have no uniform clearance from the edge.
2. At each circle there are independent real analytic $M,J$-even Helmholtz germs whose Taylor series vanish on both actual wall jets to every order. For example use orders zero and one of the local model in §2 of the jets note. These are local germs, with no claim that the same germ continues to the other circle. Every **finite** prescribed jet order can also be attained at both circles at once by two independent entire smooth-density Herglotz waves.
3. There is an actual incident measure
\[
       \alpha=\delta_e+\delta_{-e}+h\,d\omega,\qquad e=e_z,\qquad
       h\in C^\infty(S^2;\mathbb C),\qquad
       \alpha|_{\{\omega_z>\eta\}}=\delta_e,\qquad
       \Pi_L\alpha=\Pi_L\delta_e .                               \tag{V1}
\]
The two physical complete FF4 patterns for this input agree, are nonzero and are obtained by actual outgoing radiation on both full own exteriors. The physical total is real and $M,J$ even with $h_I=0$, and satisfies the full aperture and pressure match. On the zero-aperture-derivative subspace the complete chamber return has **exactly one real direction**, since the hidden mode is positive and simple.
4. For the stipulated **pure** $e^{iz}$ the two full patterns differ by a fixed positive amount and the actual exposed pressure remains separated from the complete chamber-mode pressures, even allowing nonzero $h_I$. The cost estimate (P3) of [rooms-caps-mask.md](rooms-caps-mask.md) holds. None of these pure conclusions depends on a finite mismatch in the formal jets.

We use the following already proved inputs. The scalar geometry and construction of a finite-order analytic pair are those in rooms-caps-jets.md §§1–5. For every radial order $n$ we use the same fixed translation and fixed interval $K$ of remote source radii, the arbitrary-order solve of §3 there, and the moment-preserving mask (P8) of rooms-caps-mask.md. Stability of the pure pressure uses the $C^1$ comparison in §4 of the jets note and (C6) in [rooms-caps.md](rooms-caps.md). All new infinite steps are justified below.

## 2. A fixed region of estimates and the correction at one order

Work in coordinates relative to the fixed translated center. Write $t=r-R$ near a circle of radius $R$ and $\sigma_{R_i}=-1,\ \sigma_{R_o}=1$, so that the material overlap points in the direction $\sigma_R t<0$. Fix small $\ell>0$ and the open subsets
\[
       0<-\sigma_R t<\ell,\qquad |x|<|t|/4 .
\]
They are strictly in the common material of the template and of all sufficiently $C^1$-close paired walls with the fixed circles and slopes. This follows from the first derivatives and the fixed positive distance from the other sheet. Fix also an open tubular region containing all carrier circles of radii in $K$ with closure in the common material, disjoint from the crossing neighborhoods. Use a fixed closed ball containing the apparatus in its interior and remove from it these three open sets. Denote the remaining compact set by $\mathcal D_*$. It contains the potential fluid and the selected wall collars on the fluid side, including the two circles themselves. For a smooth function near this set use the supremum of all ambient derivatives there through a given order. The near carriers of radii $R-\sigma_R d b$, $1\le d\le2$ and $0<b<\ell/4$, have distance at least $c b$ from $\mathcal D_*$ for a fixed $c>0$, by the cone inequalities. The remote carriers have a fixed positive distance from it.

Start with the finite construction with radial rows through $p_0\ge8$. Choose its near distances small enough that all its carriers are in the indicated open sets. Its real field has the form
\[
              U^0=\mathcal H q^0+S\lambda^0
\]
before translation in (P11) notation. Here $q^0$ has precisely the two unit atoms plus a smooth density, is Hermitian, and $\lambda^0$ is a finite list of real smooth even ring densities. The exact radial targets are the jets of $N C_R P_{0,R}(r)^2$ at each $R$, with the same large finite $N$ fixed from now on. Each angular density in the source list has Fourier coefficients bounded by $C^{m+1}/m!$ at order $m\ge0$, with a constant allowed to depend on the list. Indeed this holds for the trigonometric corrections and for the full incident solves by the factorial bounds of §3 in the mask and jets notes. All symmetries in the following are as in those notes.

**Increment assertion.** Suppose a finite-stage field $U^{\rm old}$ with the stated finite list and regularity satisfies the target rows through $n-1$, where $n>p_0$. For any $\varepsilon>0$ we can correct it to include row $n$, preserving all earlier rows, the moment equations and the open cap. Write the increment as
\[
                     \Delta U=\mathcal H\Delta q+S\Delta\lambda .
\]
The new list added is finite, with the same factorial-tail property at that step. Its remote part is in $K$, and its near part can be required to have distances less than any prescribed positive number from the two limiting circles. We can achieve
\[
  \|\Delta\lambda\|_{\ell^1 L^1}
       +\|\Delta q\|_{C^n(S^2)}+
                \|\Delta U\|_{C^{n-2}(\mathcal D_*)}<\varepsilon. \tag{V2}
\]
Here $\Delta q$ denotes a regular density with no atoms. In the last norm the functions at this finite step are analytic on some neighborhood of the compact set. No fixed radius of that neighborhood is needed.

**Proof.** The residual vector $\mathcal E$ of target minus actual plane jets through order $n$ is zero except for the two final rows. Its coefficients in angular order $m$ have a bound $C^{m+1}/m!$ at the current stage. For $\mathcal H q^{\rm old}$ use the series in the mask proof. For each old source ring the radial derivatives of the kernel on a separated circle have bounded Fourier coefficients. They multiply the old factorially decreasing density coefficients. There are only finitely many rings at this step, so the possibly large derivative constants are finite.

For the fixed $n$, first set up the remote operators $D_{0,n},B_n,D_{1,n}$ of the jets note. Thus
\[
 \mathcal R_n(\mathcal H\mu+S D_{1,n}\mu)=0,\quad
     \mathcal M A D_{1,n}=0,\qquad
       \mathcal R_n S B_n=0,\quad \mathcal M A B_n=1_{\rm mat}.
\]
The output of these operators uses only radii in $K$. Also fix the operator $K_{1,n}$ on real symmetric sources from the mask proof. It consists of multiplication of $iA\lambda/(4\pi)$ by the smooth odd cutoff equal to one for $\omega_z\ge\eta$, plus a smooth correction in the band $|\omega_z|<\eta/2$. It has $\mathcal M K_{1,n}=0$ and
\[
      \|D_{1,n}K_{1,n}\|<1/2,\qquad
                   \|K_{1,n}\lambda\|_{C^n(S^2)}
                              \le C_n\|\lambda\|_{\ell^1 L^1}.
\]
These statements are uniform over the choices of near circles at this step. In fact the map $\lambda\mapsto A\lambda$ has bounded derivatives on the sphere at every fixed order controlled by the maximum source radius. The band correction in (P8) is a fixed bounded map from angular measures to a finite span of smooth densities. Its approximation tolerance can be chosen using this same radius bound, since only the remote operator $D_{1,n}$ follows it in the contraction. The constants in this paragraph may depend on $n,L,\eta$.

Split $\mathcal E$ at a finite angular cutoff $m_0$. Solve
$\mathcal R_n S\lambda^{\rm hi}=\mathcal E_{m>m_0}$
on the remote main radii. Each inverse costs at most $C_n D_*^m$ in angular order $m$ by §3 of the jets note. Hence the solution has a factorial tail, and its norm can be made arbitrarily small by increasing $m_0$. This is an exact solution on the unbounded set of remaining angular orders.

For the finite list $0\le m\le m_0$ use $n+1$ near circles per end with distinct fixed $d$'s and common small length $b$, different from every old radius. Solve
$\mathcal R_n S\lambda^{\rm lo}=\mathcal E_{m\le m_0}$
on them. Multiply the derivative rows of order $j$ by $b^j$ and divide the value rows by $\log(1/b)$. The limiting matrices at $b=0$ are invertible by (U3). The only nonzero right-hand rows carry a factor $b^n$. Thus
\[
                    \|\lambda^{\rm lo}\|_{\ell^1 L^1}
                                \le C_{n,m_0,{\rm old}} b^n .      \tag{V3}
\]
No assertion uniform in $m_0$ is needed. The order of choices is first $m_0$ and then $b$.

Put $\ell_0=\lambda^{\rm hi}+\lambda^{\rm lo}$ and solve
\[
    \Delta\lambda=\ell_0-B_n\mathcal M A\ell_0
                           +D_{1,n}K_{1,n}\Delta\lambda,\qquad
                 \Delta q=K_{1,n}\Delta\lambda .                  \tag{V4}
\]
This is a norm contraction with $\|\Delta\lambda\|_{\ell^1 L^1}\le C'_n\|\ell_0\|_{\ell^1 L^1}$. It preserves the factorial tail property, since the last term is an exact incident solve for a finite angular measure, together with trigonometric corrections. Direct substitution gives
\[
 \mathcal R_n\Delta U=\mathcal E,\qquad
          \mathcal M\Delta q=\mathcal M A\Delta\lambda=0,\qquad
        \left.(\Delta q-i A\Delta\lambda/(4\pi))\right|_{\omega_z>\eta}=0 .
\]
In particular the real form of the regular part and the prescribed global moments are respected.

The near part of $\Delta\lambda$ is exactly $\lambda^{\rm lo}$, all other terms being remote. The remote field contribution and $\mathcal H\Delta q$ are bounded in the last norm of (V2) by $C''_n\|\ell_0\|_{\ell^1 L^1}$ since all remote distances are fixed. For the near contribution the kernel and its derivatives through order $n-2$ cost at most $C_n b^{-(n-1)}$ by the distance bound on $\mathcal D_*$. Multiplying by (V3) gives $O_{n,m_0,{\rm old}}(b)$. This proves (V2) by the stated order of choices and establishes the increment assertion.

## 3. A single smooth pair

Iterate (V2) for $n=p_0+1,p_0+2,\ldots$ with tolerances $\epsilon_0 2^{-n}$ for a small fixed $\epsilon_0>0$ and with near lengths tending to zero, decreasing at least geometrically. The source series defines a finite real signed measure on the rings. The regular correction converges in every angular smooth norm, and $\sum A\Delta\lambda$ converges in every such norm by the bounded source radii and summability. For each fixed $k$ the functions and ambient derivatives through degree $k$ converge uniformly on $\mathcal D_*$, since $n-2\ge k$ except in finitely many steps. The initial $p_0$ allows the entire change to be small at least through order four. Let $U$ denote the resulting field there. In the ordinary open regions of positive distance from the closed support of the rings it is given by the regular wave plus the absolutely convergent standing layer and is analytic by the Helmholtz equation. In particular the two limiting circles may be in the **closed support** of the auxiliary sources. We must justify regularity from the fluid side there, without assuming analytic continuation through the material.

Near a crossing use a chart with $x=t\zeta$ for $|\zeta-\sigma_R|\le1/4$ and $|t|$ small, which stays in $\mathcal D_*$. For each stage field the value and first derivatives vanish on the circle. Therefore
\[
 \frac{U^{\rm old}(t\zeta,R+t,\phi)}{t^2}
  =\int_0^1(1-u)(\zeta\partial_x+\partial_r)^2
                U^{\rm old}(ut\zeta,R+ut,\phi)\,du.               \tag{V5}
\]
Only the indicated arguments are varied in applying the derivative on the right. All their points stay in the fixed compact region. The integral and each of its fixed chart derivatives converge uniformly including at $t=0$, by the estimates with two extra ambient derivatives. Thus the limiting quotient extends smoothly on the full chart. At zero its value is $N C_R(1-\zeta^2)$ and its $\zeta$ derivative at $\sigma_R$ is nonzero. The implicit root $\zeta(t,\phi)$ gives the desired signed wall $x=t\zeta(t,\phi)$ smoothly across the crossing. Every prescribed finite set of radial coefficients stabilizes by (V4). The ambient jets at the circle are therefore those of the even local model, by the finite differential recurrence at each step and convergence. Applying (V5) or the signed-root argument of §2 of the jets note through arbitrary degree proves the exact infinite jets (U1). The reflected chart gives the other wall. No value of $U$ on the open axis of the removed source cone was used to form this root.

Elsewhere the finite-stage wall gradients have a positive minimum on the fixed remaining compact pieces. The ordinary implicit charts with the small cumulative change give the continued walls there, and agree with (V5) on overlaps. The same lower bound holds on each smaller patch off the circles. These walls are analytic there by the positive distance to the source support and the analytic implicit function theorem. Take the initial finite construction sufficiently close to the template in $C^1$, then $\epsilon_0$ sufficiently small. Formula (V5) and ordinary implicit continuation keep both walls as close as desired in $C^1$ to the template. The simultaneous paired diffeomorphisms of §4 of the jets note preserve the full topology. In particular the removed open cones and the remote tubular carriers are indeed inside the final common material. Both own fluid closures are in the region of the estimates within the ball. Uniform convergence of ambient derivatives on their closures and ordinary differentiation on their interiors give smoothness up to the full own walls, also in smooth boundary charts at the crossings.

The hidden restriction is positive. Off the crossing this is stable by the starting strict positivity and the simple wall roots. Near the hidden crossing, on the aperture side $t<0$ the full short fibers between the walls stay in $\mathcal D_*$. The $x$ second derivative is negative near the circle, so the field is positive between its two symmetric roots. The ground-mode and zero-aperture-derivative conclusions in §6 of the jets note follow unchanged.

To verify the absence of rotational patches, fix in the original cubic-perturbation template three small graph neighborhoods, one strictly inside the inner circle, one in the middle annulus and one just beyond the outer circle. In each choose a radius at which the signed graph is nonconstant in angle. This is possible by the nonconstant cubic-to-quadratic ratio at each circle and the resulting variation of the second root coefficient. Keep the perturbations small enough that all three strict value distinctions persist. These neighborhoods lie in the three connected components of the wall with the two circles removed. If an infinitesimal rotation were tangent on one open patch, analyticity propagates tangency over that component, hence to every formal jet at one bounding circle. The infinite jets are those of a model paraboloid (U1). The rotation must be tangent to that entire model, since the expression for tangency is analytic. Explicitly, in coordinates relative to the center write the affine rotation field as
\[
                 (a_x+b\cdot u,\ a_u-bx+C u),
\]
where now $u=(y,z)$ and $C$ is skew. Its pairing with $(1,-\sigma_R u/R)$ on (U1) is a polynomial. The cubic term forces $b=0$, and the linear and constant terms then force $a_u=a_x=0$. The remaining motion rotates about the $x$ axis, excluded by the angular distinction on that component. Thus no open patch rotates. In particular the walls cannot coincide with the actual paraboloids on any one-sided open patch, despite the infinite-order agreement. They are not analytic at the circles.

## 4. Passing to actual physical solutions

Write $q,\lambda$ for the resulting regular wave measure and signed source measure, including their initial terms. Away from the apparatus the outgoing field is obtained by replacing the cosine in $S\lambda$ by the outgoing exponential. All three-dimensional exterior estimates and the FF4 formula apply by direct integration of the kernel expansion at infinity against the finite measure of bounded support. Formula (P11) holds:
\[
 \alpha=e^{-iT\omega_z}\left(q-\frac{i}{4\pi}A\lambda\,d\omega\right),
                     \qquad F_{\rm sc}=4\pi e^{-iT\omega_z}A\lambda .
\]
The cap equality and global moments in (V1) follow from the initial exact data and the zero increments in (V4). In particular the anti-Hermitian first moment forces $F_{\rm sc}\ne0$. The outgoing field is smooth throughout both open own exteriors, since any compact subset there has positive distance to the closed source support. Its boundary traces are those just verified for the total minus the regular incident field. Thus the constructed totals solve both full exterior problems and are the unique physical ones. The auxiliary measure gives zero mass to the limiting circles and lies in the common material up to this accumulation. We have not put a layer on the aperture, the fluid, or either physical wall. Green's formula across the artificial interface has no jump because both restrictions are of the same smooth own-fluid solution. This gives the exact two equations with the actual pressure of (V1).

Finally the pure pressure and pure far-field separations use only the fixed $C^1$ neighborhood of the scalar template. They follow as in §§4–5 of the jets note, and the cost argument of §8 of the mask note gives (P3). The formal tests of §6 of the jets note now work at **every** order on this one pair. They do not give a second actual zero-derivative phase. Nor is a growth bound of Gevrey type at the flat seam implied by the summable choices in (V2). The construction does not address arbitrary nonzero-aperture-derivative matching spaces or remove either extra type of incidence in (V1).
