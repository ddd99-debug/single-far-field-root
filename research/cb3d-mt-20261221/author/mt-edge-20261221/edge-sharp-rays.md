# A positive density of nonzero orders in the actual radiation problem

This is an author result for the one prescribed plane. It puts a lower bound on the order set of a real component of an **actual field** at one point. The bound concerns the total or scattered field along a ray, not the mirror-normal derivative required to vanish in (1). It is independent of an auxiliary analytic background or representative. No conclusion of uniqueness for all mirror pairs follows.

## 1. Result

Keep a legal obstacle $A$, its true total $U=e^{ikd\cdot X}+v$ with the prescribed coefficient one, and the full exterior outgoing condition. Use $P\in\partial A$ and a unit vector $e$ pointing strictly into $G_A$ from $P$ such that $P+r e\in G_A$ for every $r>0$. Define
$$
  \phi=\min\left\{\pi/2,\ \inf_{Y\in\partial A,\ Y\ne P}
                             \angle(e,Y-P)\right\}>0,\qquad
  \psi=\arcsin(e\cdot\nu_A(P)).
$$
Here $\nu_A$ points into $G_A$. Positivity of $\phi$ follows from the local tangent plane, compactness away from $P$ and the ray assumption. For $V=U$ or $v$, and every fixed $|\eta|=1$, let
$$
  J(V,\eta)=\{j\ge0:\ \Re(\eta\partial_e^j V(P))\ne0\},\qquad
  D(J)=\limsup_{L\to\infty} L^{-1}\#(J\cap[0,L]).
$$
The derivatives are smooth limits from the true exterior. Assume at this single point in Cartesian normal coordinates the wall obeys
$$
   |H(Y)-T_{m-1}H(Y)|\le C^{m+1}
             [m!\log^m(e+m)]^{1/\alpha}|Y|^m,\qquad m\ge1           \tag{B1}
$$
on a fixed disk, for $\alpha>1$. Then
$$
       D(J(V,\eta))\ \ge\
           \min\{\,\phi/\pi,\ \psi/\pi-1/(2\alpha)\,\}.             \tag{B2}
$$
In particular (10) on an orthogonal mirror receiver or the same one-point estimate on a single nonmirror obstacle gives a strictly positive bound for the unobstructed **normal** ray, at least $\min(\phi/\pi,1/4)$. There is no nonvanishing assumption on a pressure component or on the far-field value in that direction.

There is a better local aperture for a matched pair. Take orthogonal mirror coordinates $a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2$, with $G_A$ toward increasing $a$, $M$ changing the sign of $x$, and $d$ parallel to the mirror. Assume the local common wedge is in the unbounded common component and $A,MA$ have identical far fields. Use any escaping mirror ray
$$
                   e=\cos\lambda\,e_t+\sin\lambda\,e_s ,
                         \quad |\lambda|<\pi/2 .
$$
Then (B2) holds with $\psi$ replaced by $\psi_*=\pi/2-|\lambda|$. With (10) this gives
$$
              D(J(V,\eta))\ge
                    \min\{\,\phi/\pi,\ 1/4-|\lambda|/\pi\,\}.        \tag{B3}
$$
Thus every one of the directions (3) that escapes has a positive bound, even though using the own-fluid angle $\arcsin(\cos\lambda/\sqrt2)$ alone would give no such bound. On a closed family of clear rays in that angular interval the lower bound is uniform by compactness. The conclusion is separate for each phase and each of the two fields.

## 2. Real approximants and the gluing that enlarges the sector

Here is the precise use of the historical analytic cap lemma in HT **spectrum-germ.md**, §§2–4,7. For $n=2^l$ and $\rho_l=\delta(n\log(e+n))^{-1/\alpha}$ with $\delta>0$ sufficiently small, it gives true-side approximants $V_l$, Helmholtz and bounded holomorphic on complex balls $|X-P|<c_1\rho_l$, with
$$
 \begin{split}
 |V_l-V|&\le C e^{-c n}
             \quad\text{on the corresponding real own fluid},\\
 |V_{l+1}-V_l|&\le C e^{-c n}
                          \quad(|X-P|<c_2\rho_l,\ X\text{ complex}),\\
                T_m V_l&\longrightarrow T_m V
                                \quad(m\text{ fixed}).             \tag{B4}
 \end{split}
$$
Subtract the entire plane from both sides of the total-field approximation to obtain this for the scattered part. The proof of the lemma starts by truncating the true wall at order $n-1$. Condition (B1) gives $O(e^{-cn})$ real height error and a uniform quadratic holomorphic bound on disks of radius $4\rho_l$, since $\rho_l(n\log(e+n))^{1/\alpha}$ is small. The local zero-boundary cap solution compares to a smooth extension of the true solution by the small-ball barrier of that §2. After scaling, the flattened analytic coefficients have uniform factorial bounds, and the two-level tangential/normal derivative induction (G4)–(G5) gives the fixed proportional extension radius. The comparison of adjacent caps in §4 uses polynomial extrapolation from a real interior box and Cauchy estimates. In this use of the lemma only the initial height estimates involve $\alpha$. All reciprocal radii still grow polynomially in $n$ and the consecutive radii have bounded ratio. These are the hypotheses needed for the telescoping Taylor comparison there. The proof does not take derivatives of an error on moving boundaries.

In the mirror assertion the two true fields agree on the local common wedge by Rellich and continuation. In a small real ball they define one genuine Helmholtz field on the union of the two own-fluid portions, by using their respective branches where only one is defined. The local common quadrant is connected after shrinking by transversality, so no hidden branch enters this definition. The analogous approximants from the second wall have the same scale, since reflection carries its graph to the first. Compare the two bounded analytic caps on a fixed proportional real box in the common wedge, where the difference is $O(e^{-cn})$. On a smaller complex ball it is also $O(e^{-c'n})$. Indeed scale by $\rho_l$, truncate at degree $\lfloor\epsilon n\rfloor$, and extrapolate from a box of width $c\lambda$ at distance $\lambda$ from the vertex to a complex ball of radius $\lambda$ there. The polynomial cost is at most $C^{1+\lfloor\epsilon n\rfloor}$ by the tensor Chebyshev formula independent of small fixed $\lambda$. The Taylor error is at most $C(C'\lambda)^{1+\lfloor\epsilon n\rfloor}$ by Cauchy. Choose $\lambda$ small first and then $\epsilon$ small. It follows that the **same** $V_l$ in (B4) approximates the glued real solution on this smaller ball throughout its real union of fluids.

Write $f(z)$ for the holomorphic continuation of $r\mapsto\Re(\eta V(P+r e))$ from the positive real interval. For complex arguments always continue this as
$$
    \tfrac12\left(\eta V(P+z e)+
                           \overline{\eta V(P+\bar z e)}\right).
$$
Define $f_l$ similarly. At small $z$ the following holds in every fixed closed sector $|\arg z|\le\psi_0<\psi$, or $\psi_0<\psi_*$ in the matched assertion:
$$
                |f(z)-f_l(z)|\le C e^{-c n},
                 \qquad c_3\rho_l\le |z|\le c_4\rho_l .            \tag{B5}
$$
The outer factor $c_4$ may be taken arbitrarily small and the ratio $c_4/c_3$ arbitrarily large and fixed.

For verification put the real center at $P+(\Re z)e$ and take the disk perpendicular to $e$ of radius $|\Im z|$ there. Its minimum signed height in the own normal is
$$
             (\Re z)\sin\psi-|\Im z|\cos\psi .
$$
This is at least $c|z|$ on the indicated smaller sectors. In the mirror case use instead signed height $t$ in the $e_t$ direction. Its minimum is
$$
             (\Re z)\cos\lambda-|\Im z|\,|\sin\lambda| .
$$
This likewise has margin $c|z|$ for $\psi_0<\psi_*$. Since $a+u=\sqrt2 t$, at least one of $a,u$ has positive margin comparable to $|z|$ everywhere on the disk, hence lies beyond its corresponding true wall by the two quadratic graph bounds. A collar of proportional width also lies in the union. This is where the improved aperture uses physical matching.

For clarity, evolve the difference of the fields in (B4) on the perpendicular plane at this real height by $W_{\tau\tau}=(\Delta_\perp+k^2)W$ with velocity $i\partial_e$ of its initial displacement. Use real cutoffs outside the disk through its collar. The standard energy obtained by integrating $|W_\tau|^2+|\nabla W|^2+|W|^2$ on shrinking unit-speed disks has nonpositive boundary flux and derivative bounded above by a constant times this energy, in either time direction. This proves locality and bounds, also for fixed derivatives. The Cauchy–Riemann difference $W_\tau-i\partial_{\Re z} W$ has zero Cauchy data by Helmholtz, so evaluation at $\tau=\Im z$ gives a holomorphic continuation of the true ray solution. It coincides with ordinary complex-ball evaluation for the cap. To bound their difference rescale by $\rho_l$. The real solution difference is exponentially small in a collar of scaled width bounded below, and scaled derivatives of each fixed order have the same bound by harmonic lifting and interior estimates. Fixed-order wave energy and Sobolev embedding now give (B5). Thus the approximation holds on a single sectorial branch, not just on positive real arguments.

## 3. A multiplier with the exact density cost

Suppose (B2) or its strengthened form is false. Use $\Psi=\psi$ or $\psi_*$ respectively and put $J=J(V,\eta)$. Then one can choose
$$
       \pi D(J)<\theta<b<\min\{\phi,\Psi-\pi/(2\alpha)\}.
$$
The entire function
$$
            Q(w)=w\prod_{j\in J,\ j>0}(1-w^2/j^2)
$$
has precisely the indicated integer zeros and their negatives, and zero at the origin. It satisfies $|Q(w)|\le C_\theta e^{\theta|w|}$. In fact the logarithm of the majorant of the product at radius $R$ is
$$
   \int_0^\infty \#(J\cap[1,t])\frac{2R^2}{t(t^2+R^2)}\,dt
       \le \pi (D(J)+\epsilon)R+O_\epsilon(\log(e+R)).
$$
This uses the definition of limsup above a fixed threshold, with the remaining integral over a bounded interval starting at 1. Choose $\epsilon$ sufficiently small.

Use $\mathcal E=z\partial_z$. The value $Q(\mathcal E)g$ on an analytic germ having $g(e^\tau z)$ holomorphic up to $|\tau|\le b$ is given by
$$
                 \sum_{l\ge0}[w^l]Q(w)
                          \left.\partial_\tau^l g(e^\tau z)\right|_{\tau=0}.
$$
It costs at most $C_{\theta,b}\sup_{|\tau|\le b}|g(e^\tau z)|$. Indeed the coefficients for $l\ge1$ cost $C_\theta(e\theta/l)^l$ by Cauchy, and the derivatives cost $l! b^{-l}$, giving a summable bound by Stirling's estimate and $\theta<b$. The expression is holomorphic in $z$ wherever a neighborhood has this continuation. It acts by the multiplier $Q(j)$ on $z^j$ for every integer $j$, including negative powers.

Take $\Psi_1>\pi/(2\alpha)$ with $\Psi_1+b<\Psi$. By (B5) in a slightly larger sector and the enlarged annuli needed to allow $e^{-b}\le|e^\tau|\le e^b$, we get
$$
             |Q(\mathcal E)(f-f_l)(z)|\le C e^{-c n}
           \qquad (|\arg z|\le\Psi_1,\ |z|\asymp \rho_l).
$$
The annular factors can be fixed small enough that $Q(\mathcal E)f_l$ is bounded holomorphic on a disk several times larger than the annular outer radius. Its successive differences on corresponding smaller disks are exponentially small by (B4) and the multiplier estimate. Each fixed Taylor coefficient tends to zero since the limiting coefficient is $Q(j)\Re(\eta\partial_e^j V(P))/j!$.

These last three facts give $|Q(\mathcal E)f_l(z)|\le C e^{-c'n}$ on the chosen annuli after another fixed shrink. Here is the estimate. For $m\le\epsilon_1 n$, the contribution of the coefficient of order $m$ is bounded by the telescoping sum of successive differences
$$
       C\sum_{h\ge l} e^{-c 2^h}(C_6 |z|/\rho_h)^m
          \le C\sum_{h\ge l} e^{-c 2^h/2}.
$$
We used $\rho_l/\rho_h\le C_7^{h-l}$ and chose $\epsilon_1$ sufficiently small. The tail of orders larger than $\epsilon_1 n$ is exponentially small by the bounded analytic disk. Summing and using the bounded ratio between scales gives
$$
 |Q(\mathcal E)f(z)|\le C\exp[-c |z|^{-\alpha}/\log(1/|z|)]
                \qquad (|\arg z|\le\Psi_1,\ 0<|z|<r_*).
$$
It follows that $Q(\mathcal E)f=0$ there. Indeed take $\alpha'<\alpha$ with $\pi/(2\alpha')<\Psi_1$. After $z=w^{-1/\alpha'}$ the bound is $C e^{-c|w|}$ throughout a far right half-plane. A nonzero bounded holomorphic function cannot have this decay. Map the disk to a slightly smaller half-plane taking zero to a real point of nonvanishing, and normalize the modulus to be $\le1$. Its negative logarithmic modulus has circular averages bounded by its value at zero. The boundary line except at infinity lies inside the original domain, and the lower bound on this negative logarithm near the angular preimage of infinity is $c'/|\vartheta|-O(1)$, contradicting Fatou's lemma.

## 4. Propagation through the physical exterior

The actual ray solution continues to the whole sector $|\arg z|<\phi$, $z\ne0$. For example represent the actual scattered field by its smooth compact wall layer, obtained by Green's formula from the true pressure. The complex squared distances on the ray are
$$
        z^2-2z\,e\cdot(Y-P)+|Y-P|^2 .
$$
For $Y\ne P$ their two roots have arguments $\pm\angle(e,Y-P)$, while $Y=P$ gives just zero. The sector is simply connected, the square roots have their positive branch on the ray and on each compact subset the distance denominators have uniform positive lower bounds. Thus the actual outgoing kernel continues by integration, and so does the conjugate partner by the double-branch formula in §2. The prescribed plane poses no restriction. Because $b<\phi$ the identity $Q(\mathcal E)f=0$ continues along the whole positive axis. The conclusion uses the finite angular clearance for this specific ray, not global analyticity through the walls.

For the exterior of a sufficiently large disk the actual scattered field has a single-valued analytic continuation of the form
$$
                 v(P+z e)=e^{ikz} A(1/z),\qquad
                         A(w)=\sum_{m\ge1} a_m w^m .              \tag{B6}
$$
Indeed the square root there is $z$ times the root tending to 1 in the variable $1/z$, uniformly for the compact sources. Its difference from $z$ is analytic in $1/z$. This proves the convergent expression, including on all arguments of sufficiently large $z$ by continuation from the positive ray. Also $A$ is **not** identically zero. Otherwise the scattered field vanishes on the positive ray by analytic continuation and at its boundary point by continuity, contrary to $v(P)=-e^{ikd\cdot P}$. This does not require $a_1\ne0$.

On a still larger exterior disk the multiplier is holomorphic and the zero identity holds everywhere there by analytic continuation from the positive ray. Its Laurent series is obtained by multiplying every coefficient of the actual two-branch expansion of $f$ by $Q(j)$, by normal convergence on compact subannuli and the estimate in §3. The two-branch expansion for the scattered field is
$$
      \tfrac12\left(\eta e^{ikz}A(1/z)+
                \bar\eta e^{-ikz}\overline{A(1/\bar z)}\right).
$$
For the total field add the exact incident contribution
$$
        \tfrac12(\eta c e^{i\omega z}+\bar\eta\bar c e^{-i\omega z}),
               \qquad \omega=k\,d\cdot e,\quad c=e^{ikd\cdot P}.
$$
If $m_0$ is the first nonzero index of $A$, write the coefficient of $z^j$ of the scattered contribution for large positive $j$ as
$$
 \frac{k^j}{j!}\left(
 \frac{j!}{(j+m_0)!}\Re[\eta i^j(ik)^{m_0}a_{m_0}]
                              +O(j^{-m_0-1})\right).             \tag{B7}
$$
This follows by multiplication, since $|a_m|\le C^{m+1}$ and $j!/(j+m)!\le j^{-m}$. For at least one parity of $j$ the real factor in brackets has a fixed nonzero magnitude. Thus all sufficiently large indices of that parity are present. For $|\omega|<k$ the additional incident coefficient is exponentially smaller after normalization, so the conclusion also holds for the total. For $|\omega|=k$ the incident term itself supplies a nonzero leading coefficient of fixed magnitude on at least one parity, dominating the scattered term.

Consequently $Q(j)$ must vanish at every sufficiently large positive index of a whole parity. This would give $D(J)\ge1/2$, whereas the chosen $\theta$ requires $D(J)<1/2$. This contradiction proves (B2) and (B3).

## 5. Scope and contrasting experiments

The result yields a check on a proposed full pressure or wall construction before a positive or negative decision on (1). Even deleting arbitrary finitely many initial readings, neither real quadrature of the true total, nor of the scattered part separately, can have sparse orders below the bounds above. No mirror derivative is among the mandatory nonzero orders: the theorem does not contradict an exactly vanishing $\partial_x U$ on a visible mirror plane. It does not determine a positive **lower** density, a uniform magnitude of the nonzero coefficients, or a required count at every finite degree. The common-field enlargement is unavailable for a truncation that merely fits a finite number of mirror conditions.

The absolute incident contribution matters for the total. For instance for a sphere of radius $R$ and the mixed regular incident $j_0(kr)=\sin(kr)/(kr)$ choose $kR$ not an integer multiple of $\pi$. The radial total
$$
  \frac{\sin(kr)-\sin(kR)e^{ik(r-R)}}{kr}
         =e^{-ikR}\frac{\sin(k(r-R))}{kr}
$$
has the true sphere trace and a purely outgoing scattered term. A fixed phase makes the real projection identically zero. The regular mixed illumination supplies its own incoming and outgoing spherical coefficients and can cancel the leading orders in (B7). This is a genuine mixed scattering experiment, not the posed coefficient-one plane. For the latter (B6) and the exact atom comparison exclude such cancellation.

A second check is a real incident phase whose real part vanishes identically on the selected ray, for example $\omega=0$ and $\Re(\eta c)=0$. It does not furnish an exception: the complex scattered field has value $-c$ on the wall, so its first nonzero coefficient in (B6) exists and (B7) still detects one parity. The estimates also show why an entire regular comparison with a fitted local phase cannot be inserted as the true exterior. Formula (B6) uses the actual compact obstacle and outgoing condition.
