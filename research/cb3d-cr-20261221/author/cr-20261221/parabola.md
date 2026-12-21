# A single rotational arm forces confocal parabolic jets to every order

## CP1. Scope

Use the physical one-room circular mirror geometry at unit wave number. Let $M$ reverse $x$ and illuminate with the sole wave $e^{iz_{\rm phys}}$. Write $\rho e^{i\theta}=z_{\rm phys}+iy_{\rm phys}$ and let the seam be $x=0,\rho=b>0$. Use the right-angle orientation of the question. Thus locally the wall of $A$ is $a=h(u,\theta)$ with $a=(\rho-b-x)/\sqrt2$, $u=(\rho-b+x)/\sqrt2$, fluid $a>h$, and $h(0,\theta)=h_u(0,\theta)=0$. The positive half is exposed, the negative half buried. Assume that, in a neighborhood of the entire circle, **one** half is independent of $\theta$. Either half suffices. There is no rotational hypothesis on the other half or on the distant geometry and no assumed analyticity or five-jet restriction.

If the full far fields of the two materials are equal, the Taylor series of the graph on both sides is forced. More precisely, use the meridian change
$$
      U+iV=\frac{u+ia}{\sqrt2 b}
                 =P(s+i t),\qquad
                 P(w)=w+\tfrac{1-i}4 w^2.                          \tag{CP1}
$$
Then the actual wall $t=H(s,\theta)$ satisfies
$$
                       \partial_s^j H(0,\theta)=0
                      \qquad(j=0,1,2,\ldots).                      \tag{CP2}
$$
The corresponding exact coordinate wall $t=0$ is a paraboloid of revolution. In particular the five-jet proposed in the question, which has no quadratic term, excludes a match under the indicated one-half rotational hypothesis. So does any jet different from (CP2), of arbitrarily high first discrepancy. The conclusion (CP2) alone does not assert equality of a smooth wall with its Taylor series.

## CP2. Two real radial solutions of different finite orders in every cosine channel

Assume matching. The true plane and the two outgoing conditions give identical totals on the unbounded common fluid by Rellich and continuation. When the exposed collar is rotational use this total in $E$. When the buried collar is rotational use instead the glued total in $G_A\cup G_{MA}$. This gluing is legitimate since the whole overlap is $E$, with no hidden common fluid. It is an even function of $x$ by reflection of the physical solutions. In the first case it vanishes on the two exposed walls and in the second on the two buried walls. In both cases it has smooth one-sided jets through the vertex common to the original two fields, by smooth Dirichlet regularity and equality in the open wedge. In the second case each point on a closed local piece is approached in one of the two own exteriors, with common jets at the rim. In particular Taylor remainders in this union of sectors are controlled to every finite order. We have a rotational meridian wedge of angle $\pi/2$ or $3\pi/2$, respectively, with zero data on both sides and leading directions the corresponding signed $U,V$ axes.

For $n=0,1,2,\ldots$ take the real cosine projection in $\theta$ of this complex total on complete circles, using the mean for $n=0$. Its real and imaginary parts are linearly independent on the local meridian wedge. To see this, the plane $x=0,\rho>b$ lies in $E$ since its only boundary in that plane is the given circle and it reaches infinity. Thus complete circles from the local wedge connect to the exterior of a large ball along this plane. Each has a meridian neighborhood of complete fluid circles by compactness. The projected solutions of the real meridian equation continue throughout this connected set of meridian points with $\rho>0$. The cosine projection of the incident wave equals $i^n$ times a nonzero real radial function $P_n(\rho)$, as follows by expanding the exponential or pairing $\theta,\pi-\theta$. Its leading coefficient at zero is nonzero by the $n$th harmonic of $\cos^n\theta$.

If a nonzero real projection of the cosine component vanishes locally, it vanishes also for large $x$ with any fixed $\rho>0$. Since the scattered part decays, that projection kills $i^n$. The scattered cosine component multiplied by $i^{-n}$ is then real valued outside a ball. Multiplying this coefficient by $\cos n\theta$ reconstructs a regular outgoing Helmholtz solution there (equivalently take the even azimuthal projection by rotations and reflection, which commute with the exterior equation outside a ball). A real outgoing solution there vanishes by the imaginary flux identity and Rellich. Thus the total cosine component is precisely the incident one on the local wedge as well. This contradicts its zero boundary trace, since $\rho$ runs through an interval along a side. This establishes independence with the exact physical incoming normalization.

Each nonzero real combination has finite order at the edge. We provide the argument also for the reentrant sector. Reconstruct the real mode by multiplying by $\cos n\theta$, then multiply by $e^\tau$ in a fourth coordinate to get a nontrivial harmonic function $v$. At an edge point, translated to the origin, let $e$ be the unit vector pointing radially outward in the original plane of the circle. For sufficiently small $r$, with $y=A r^2 e$ and $A$ a sufficiently large fixed constant, the vector $X=x-y$ satisfies $X\cdot n_{\rm out}\ge0$ on both faces in $B_r(0)$. Indeed the two exterior-domain outward normals have strictly negative component along $e$ at the point in both cases. On a smooth extended face $x\cdot n_{\rm out}=O(|x|^2)$ there. The center lies in the wedge.

For fixed $y$ and $0<d<r-|y|$ put $w=d^2-|X|^2$, integrating below over the wedge times the extra coordinate inside $B_d(y)$. In dimension $N=4$ set
$$
     H_y=\int v^2 w,\quad I_y=\int|\nabla v|^2 w^2,\quad
                   J_y=\int(X\cdot\nabla v)^2 w .
$$
Integration by parts gives $I_y=4\int v(X\cdot\nabla v)w$, and
$$
 dH_y'=(N+2)H_y+I_y/2,\qquad
 dI_y'=(N+2)I_y+8J_y+
              \int_{\text{faces}} (X\cdot n_{\rm out})|\nabla v|^2 w^2 .
$$
Use the divergences of $Xv^2w$ and $w^2(X|\nabla v|^2-2(X\cdot\nabla v)\nabla v)$, with the latter normal term computed from the Dirichlet data. Bounded first derivatives permit cutting out the edge and taking limits. Hence $I_y/H_y$ is nondecreasing by Cauchy–Schwarz, and $\log H_y$ is convex in $\log d$. For $G(r)=H_0(r)$, compare weights at centers separated by $\epsilon=Ar^2$ via $(d^2-|x-y|^2)_+\le((d+\epsilon)^2-|x|^2)_+$ and its converse with exchanged centers. Apply convexity at $r/4-\epsilon,r/2+\epsilon,r-\epsilon$ to obtain
$$
 \log(G(r/2)/G(r/4))\le (1+Cr)\log(G(r)/G(r/2)).
$$
The factor follows by taking the ratio of successive log spacings, smooth near $\epsilon/r=0$ with value one there. Thus dyadic log ratios are bounded by the convergent product of $1+Cr2^{-j}$, and $G$ has a positive power lower bound. Infinite-order vanishing of the meridian function is impossible.

The least nonzero transverse term of either projected real solution, after multiplication by $\sqrt{\rho/b}$, is harmonic, symmetric under $U,V$ interchange and vanishes on the axes. Therefore it is a real multiple of $\Im(U+iV)^j$ with $j=2\bmod4$. This also follows for negative axes by homogeneity. In each $n$ we have **two distinct** such values of $j$: if necessary cancel the common leading coefficient by real linear combination, and use the finite order just proved.

## CP3. The first resonance

All the following are formal Taylor computations on the rotational half. The other half has the same jets by smoothness. Set $B=b^2,\ A=1/4-n^2$ for the duration of this calculation (these letters here are scalars). The conjugated meridian equation in $U,V$ is
$$
       \Delta Y+2\left(B+\frac A{(1+U+V)^2}\right)Y=0.               \tag{CP3}
$$
This follows by removing the cylindrical first derivative and retaining the full angular eigenvalue. Write $V=\alpha U^2+\gamma U^3+\cdots$ on the chosen half. Set
$$
  C=(-1+i)\alpha,\quad d=\gamma-2\alpha^2,\qquad
  Z(w)=w+C w^2+i d w^3+(1+i)c_4 w^4 .
$$
This change commutes with interchange of the axes. On writing $U+iV=Z(w),\ w=s+it$, the transformed boundary becomes $t=\mu s^5+O(s^6)$ by choice of real $c_4$. Indeed on the real axis the imaginary coefficient at cubic order is $\gamma-2\alpha^2$, and $c_4$ enters the fourth-order trace difference with multiplier one.

In the transformed equation the lower-order coefficient is $2|Z'|^2(B+A/(1+U+V)^2)$. Its pure $w^2$ coefficient is $6i(Bd+AE)$ with $E=d-2\alpha-1/2$. To see this, write $U+V=LZ+\bar L\bar Z$, $L=(1-i)/2$, and use $3id-6CL+3L^2=3iE$. Normalize the leading harmonic to $\Im w^j$. Degree $j+1$ is zero, and degree $j+2$ is a radial multiple of this harmonic by the constant part of the potential and the zero side traces. At degree $j+4$ the symmetric free harmonic has zero trace. Only the pure quadratic monomials of the potential acting on the leading term can contribute to its trace, since radial products give zero trace after radial inversion and degree $j+1$ vanishes. Indeed applying $4\partial_w\partial_{\bar w}$ inversely to the negative of these two source terms gives the imaginary part of
$$
 -\frac{6i(Bd+AE)}{4(j+3)} w^{j+3}\bar w
       +\frac{6i(Bd+AE)}{12(j+1)}w^{j+1}\bar w^3.
$$
The real-axis trace coefficient is $-j(Bd+AE)/((j+1)(j+3))$. The displaced leading term adds $j\mu$. Thus
$$
                  \mu(j+1)(j+3)=Bd+AE.                            \tag{CP4}
$$
This is the constant-coefficient version of MT (PC2) in the present scaling, derived here for either half.

For one $n$ two distinct allowed orders imply $\mu=0$. Since $n$ is arbitrary and $B>0$, $E=d=0$. Consequently $\alpha=-1/4$, and the map $Z$ through degree three agrees with (CP1). In the coordinates of (CP1) the wall is $t=H(s)=O(s^4)$, with the dependence on $\theta$ absent on the chosen side. In these coordinates
$$
 1+U+V=(1+s)(1+t),\qquad
        2|P'|^2=(1+s)^2+(1+t)^2 ,
$$
and (CP3) becomes exactly
$$
 (\mathcal D_s+\mathcal D_t)Y=0,\qquad
 \mathcal D_s=\partial_s^2+V(s),\qquad
 V(s)=B(1+s)^2+A(1+s)^{-2}.                                     \tag{CP5}
$$
The letter $V$ in (CP5) denotes the potential. This separation is the reason the exceptional jet must be considered separately.

## CP4. Higher obstructions without a bound on the first discrepancy

For $f(s)=Y(s,0)$ and $p(s)=Y_t(s,0)$ use the formal jets. Interchange symmetry and (CP5), whose two operators commute, give
$$
           \mathcal D_s^{N/2}f(0)=0\qquad (N=2\bmod4).              \tag{CP6}
$$
Write $V_i=[s^i]V(s)$. Inductively suppose $H=O(s^L)$ with $L\ge4$ a multiple of four. We prove $H=O(s^{L+4})$. At degree $j+L$ in (CP6) the coefficient $[s^{L+1}]H$ must vanish. Indeed $p=j s^{j-1}(1+O(s^2))$ by the leading term and absence of the next harmonic, while $f=-Hp$ through this degree, and the normalized operator has no term of derivative order $N-1$. More precisely the wall condition gives $f=O(s^{j+L-1})$ by Taylor expansion. Since $Y_{tt}(s,0)=-(\mathcal D_s+V_0)f$ and the term with three or more powers of $H$ has order at least $j+3L-3$, we have
$$
       f=-Hp+O(s^{j+3L-3}).
$$
This also holds for $j=2$ using the bound on Taylor degrees. In particular it suffices through degree $j+L+4$. Write
$$
 H=a s^L+c s^{L+2}+d s^{L+3}+e s^{L+4}+h s^{L+5}+O(s^{L+6})
$$
with new coefficient labels. Let $p_k$ be the coefficient of $s^k$ in $p/(j s^{j-1})$ and $\delta$ equal one when $L=4$, zero otherwise. Direct recurrence gives
$$
\begin{split}
 p_1&=0,\qquad p_2=-V_0/(2(j+1)),\\
 p_3&=-V_1/(4(j+1))-\delta a(j+3),\\
 p_5&=\frac{V_0 V_1-(j+2)V_3}{8(j+1)(j+3)}
       +\delta\left(\frac{V_0 a(j-3)}{2(j+1)}+c(j+5)\right).
\end{split}                                                       \tag{CP7}
$$
For replicability here is the complete finite recursion for those entries. Write the term of degree $j+k$ as the imaginary part of $\sum_t A_{kt}w^{j+k-t}\bar w^t$, starting with $A_{00}=1$, missing entries zero. For $k=1,\ldots,5$ and $1\le t<k$ use
$$
 A_{kt}=-\sum_{l+m\le k-2}
  \frac{V_{l+m}{l+m\choose m}(1+(-i)^l i^m) A_{k-l-m-2,t-m-1}}
       {2^{l+m}4t(j+k-t)} .
$$
This inverts the Laplacian term by term and keeps interchange symmetry since radial inversion on a monomial preserves its angular frequency. For $k\ne4$ put
$$
 A_{k0}=(\gamma_k-i)\left(\sum_{t>0}\Im A_{kt}
                                    -[s^{j+k}]f\right),\qquad
 (\gamma_1,\gamma_2,\gamma_3,\gamma_5)=(1,0,-1,1).
$$
These are the symmetric harmonic choices with the required trace, using $w\mapsto i\bar w$. The subtracted trace equals $-\delta ja$ at $k=3$, $-\delta j(c+a p_2)$ at $k=5$, and zero at $k=1,2$. At $k=4$ the symmetric free harmonic cannot affect the displayed derivatives and may be omitted. Now $p_k=j^{-1}\sum_t (j+k-2t)\Re A_{kt}$, giving (CP7).

Put $N=j+L+4$. In $(N!)^{-1}\mathcal D_s^{N/2} f(0)$ the multipliers of $[s^{N-i}]f$ for $i=0,1,2,3,5$ are
$$
 1,\qquad 0,\qquad D_2=\frac{V_0}{2(N-1)},\qquad
 D_3=\frac{V_1}{4(N-1)},\qquad
 D_5=\frac{(N-2)V_3+V_0V_1}{8(N-3)(N-1)} .
$$
The fourth multiplier is unnecessary since $[s^{N-4}]f=0$. To verify the formulas expand the operator words. With $n_0=N/2$, one multiplication by $V_l s^l$ uses the sum of $(2t)(2t-1)\cdots(2t-l+1)$ over $0\le t<n_0$ times $(N-2-l)!/N!$, taking $t$ derivatives **in pairs** to its left. For the additional $V_0 V_1$ term count the constant insertion in $n_0$ positions after forming words of length $n_0-1$ with one linear factor. This gives $n_0(n_0-1)(n_0-2)(N-5)!/N!$.

Thus (CP6) requires
$$
   a(p_5+D_2 p_3+D_3 p_2+D_5)
             +c(p_3+D_3)+d(p_2+D_2)+h=0 .                         \tag{CP8}
$$
Define $D=(j+3)(j+L+1)$, $\widehat h=h+2\delta ac$ and $\widehat d=d+4\delta a^2$. Multiplying (CP8) by $D(D-2L)$ and collecting gives
$$
 \widehat hD(D-2L)
 -\left[\frac{L+2}4(V_1 c+2V_0\widehat d)+\frac{La}8 V_3\right]D
 +\frac{L(L-2)a}8(V_3+V_0V_1)=0.                                 \tag{CP9}
$$
Here $D-2L=(j+1)(j+L+3)$. In particular $V_0=B+A$, $V_1=2(B-A)$, $V_3=-4A$ and $V_3+V_0V_1=2(B^2-A^2-2A)$.

## CP5. An integer obstruction

For every integer $n\ge0$ equation (CP9) must have two distinct allowed $D$ by CP2. We claim that $\widehat h=0$. Suppose otherwise. Then $a\ne0$, since $D=0$ is not allowed. The sum of the two roots is affine in $n^2$, their product a degree-two polynomial in $n^2$ with nonzero leading coefficient. For large $n$ both roots are positive, bounded above by $C n^2$ from the sum and bounded below by $c n^2$ from the product. The discriminant is a polynomial of degree at most two in $n^2$, strictly positive at every nonnegative integer $n$. For either branch, ordered by size,
$$
           D_n=p^2 n^2 +q n+O(1),\qquad p>0 .
$$
Indeed expand the square root of the discriminant at positive infinity. A degree-two discriminant in $n^2$ gives no linear term, a degree-one discriminant contributes the linear term, and a constant needs no expansion. Thus the positive square roots
$$
         \sqrt{D_n+(L/2-1)^2}=j_n+L/2+2
                            =p n+q/(2p)+O(n^{-1})
$$
are integers. Their consecutive differences tend to $p$, hence equal $p$ eventually. Each root is consequently a polynomial $(p n+u)^2-(L/2-1)^2$ for sufficiently large integers, with possibly different constants on the two branches. The sum and product identities hold as polynomial identities in $n$. Both polynomials are therefore roots of (CP9) at **every** $n$.

If the leading coefficients differ, each root has $q=0$, so both have $u=0$. At $n=0$ both roots are nonpositive. If the leading coefficients agree, the positive slopes $p$ agree and the lack of a linear term in their sum forces opposite intercepts $u$. At $n=0$ this gives a repeated root. Both conclusions are impossible by CP2 at $n=0$. This proves the claim.

With $\widehat h=0$ the polynomial in $D$ is linear or constant, and must vanish identically for every $n$. The constant term forces $a=0$ because $B^2-A^2-2A$ is not identically zero. The linear term then gives $(B-A)c+(B+A)d=0$ for all $n$, so $c=d=0$ since $B>0$. Together with the previously vanishing coefficient at degree $L+1$, this proves $H=O(s^{L+4})$. Induction proves (CP2). Notice the need for all $n$ and for the two real orders, which were consequences of the prescribed pure plane.

In physical coordinates $t=0$ means
$$
       \rho=b(1+s),\qquad x=b(s+s^2/2)
                     =\frac{\rho^2-b^2}{2b}.
$$
In particular if the rotational half is analytic at the edge, it is this exact graph on some interval. For the positive half, even an exact open patch of this paraboloid through the edge gives a contradiction. Indeed the positive exposed face $M\Sigma$ is a zero surface of the other physical total in its own fluid. In the one-room disk-face case the entire open face is connected. More generally, the connected component containing the edge collar is closed relative to the open face. Analyticity of an interior smooth zero surface follows from the local analytic graph lemma appended below. Consequently the polynomial defining the paraboloid vanishes on this whole component by analytic continuation on the surface. The component is open in the paraboloid by equal dimension. Its finite limit points with $x>0$ belong to it, since the boundary of the open face in the compact physical wall is on the seam and components are relatively closed. It must then contain the whole connected unbounded part $x>0$ of the paraboloid, contrary to boundedness.

For an exact rotational negative paraboloid patch through the edge the appended negative-germ argument DA1–DA5 gives analytic continuation of the entire field at the analytic negative patch and forces the positive branch to equal the same graph. Hence the same contradiction holds. Without assuming analyticity, (CP2) still allows nonzero flat differences on the rotational half.
