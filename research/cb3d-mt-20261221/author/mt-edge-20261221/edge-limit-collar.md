# Fixed tilt and the cost of many exact mirror rays on a spherical collar

Author argument. The whole-circle arithmetic input is isolated below; it comes from **sp5-circle.md**, §§2 onward, in the parallel mt-spectrum folder. The present estimates concern the real receiver field, with no assumption of an exactly symmetric field. In particular the reflected zero wall is **not** assumed.

## 1. Geometry and claims

Scale the receiving sphere to radius one. Fix $0<\epsilon<\pi/2$, $b=\cos\epsilon$, $c_0=\sin\epsilon$ and $0<K_-\le K\le K_+<\infty$. Take the mirror $x=0$ and coordinates $(x,\rho,y)$ with planar polar origin $C=-b n$, measured from direction $n$ in the mirror. The physical field $U$ has incident $e^{iK n\cdot X}$ and outgoing scattered part. Here $n$ is unit. Write
$$
 \Sigma:\ x^2+\rho^2-b^2=-2c_0x,\qquad
 \Gamma:\ x=0,\quad \rho=b,\qquad P=0\quad (y=0).
$$
Assume $\Sigma$ is the complete physical wall in a fixed collar of $\Gamma$, with exterior on the outside of the sphere, and the field is zero there. The extensions in this note are only local across that clean collar. Let
$$
                   h(\rho,y)=\partial_x U(0,\rho,y).
$$
Suppose $h$ has a zero of order at least $m$ at $P$ in the two mirror variables. This follows from $m$ distinct straight lines through $P$ with zero reading, even if just an open one-sided segment ending there in the fluid is given on each. A homogeneous Taylor part of degree less than $m$ vanishing on all these directions is zero. No bound on angular spacing is used.

Use one of the following analytic norms. Constants may depend on all fixed geometric dimensions and the compact frequency interval, never on $m$, the body elsewhere, or the line directions.

* $H$ is a bound on the **single reading** $|h|$ for complex $|\rho-b|<d,\ |\Im y|<d$, periodic in real $y$, for some fixed small $d>0$.
* $M$ bounds the field on a complex neighborhood of fixed size of the real circle, with its local continuation. One may always bound $H$ by $C M$ on a smaller set.

For rational $\alpha/\pi$, $\alpha=\arctan(b/c_0)$, there is a finite list of nonnegative integers such that, for each $K$ in the interval, at least one $j$ in that list has
$$
 \sup_{|x|+|\rho-b|<r}|U_j(x,\rho)|\le C H e^{-a m},\qquad
 U_j=\frac1{2\pi}\int_0^{2\pi}U(x,\rho,y)e^{-ijy}\,dy. \tag{1}
$$
Here $r,a>0$ are fixed. This holds on a complex bidisk of smaller size as well, hence for all fixed-order pressure jets projected onto that $j$. It need not estimate the whole pressure at $P$. For irrational $\alpha/\pi$ the entire field is bounded by $C M e^{-a m}$ on a fixed smaller neighborhood of $P$, and the pressure jets through order $m-1$ are exactly zero. The analogous vanishing holds at rational angles of odd denominator.

Here is one physical consequence for both cases. Suppose the material lies in $B_R(C)$ with $R>3$ fixed. Require in addition a fixed clear rotational corridor from the outer side of the collar along the annulus $x=0,\ b<\rho\le R+2$ to the shell $R+1\le |X-C|\le R+2$. Precisely, outside any smaller collar retained in the proof, the corresponding compact annulus has a fixed positive fluid clearance, and the starting annulus overlaps the collar on its fluid side. For example a fixed clean wall collar and all remote additions staying at fixed positive distance from the mirror suffice. Then
$$
            1+\|U\|_{L^2(G_A\cap B_{R+3}(C))}\ \ge\ C^{-1} e^{a' m},
                    \qquad a'>0.                                  \tag{2}
$$
In fact the full volume in (2) may be replaced by the fixed-width fluid neighborhoods of the clear collar, the corridor, and the final shell used below. For rational tilt a more precise tradeoff is given in §5. This establishes a cost, not an assertion of a general upper bound for the receiver field. The construction of arbitrarily many finite lines with tilt tending to zero has no such fixed-tilt hypothesis.

## 2. Propagating the one reading

If $H$ is available, the analytic bound on $h$ on a smaller complex disk in $\rho$ around $b$, uniformly for all real $y$, is
$$
                           E=C H e^{-a m}.                         \tag{3}
$$
Indeed at $(b,0)$ all Taylor terms of total degree below $m$ vanish also in these regular coordinates. Cauchy estimates and summation on disks of radius $d/8$ give $C H 2^{-m}$. For each such $\rho$, continue in $y$ by disks centered along the real circle. If one has smallness on radius $d/8$, use the three-circles inequality at radii $d/8,d/4,d/2$ and shift by at most $d/8$. Finitely many steps suffice, so a fixed positive exponential rate remains. A complex strip of smaller width is obtained at the same time.

When all $\cos(l\alpha)$, $1\le l\le m$, are nonzero, the whole field Taylor jet at $P$ through degree $m$ vanishes. To verify this, use the mirror parity and the Helmholtz equation: the odd part has zero jet through degree $m$, since its trace is zero and its normal derivative has zero jet through degree $m-1$ on the mirror. This follows by recursion on normal derivatives. If an even leading part of total degree $l\le m$ survives, it is harmonic and zero on the tangent wall. The degree-zero case is impossible. In coordinates tangent to the seam and its normal plane take the highest nonzero power of the seam variable. Its coefficient is an even harmonic homogeneous polynomial in the two normal variables, zero on the wall line. In meridian angle from the mirror it is proportional to $\cos(l'\varphi)$ for some $0\le l'\le l$. The tangent angle has cosine test $\cos(l'\alpha)\ne0$ including $l'=0$, a contradiction. Thus the stated pressure vanishing follows by one differentiation. On a fixed smaller neighborhood Cauchy estimates now give $C M e^{-a m}$.

## 3. What is required of the resonance coefficient

Put $\alpha/\pi=p/q$ in lowest terms. For the $j$-th angular projection set
$$
 w=\frac{x+i\rho-ib}{x+i\rho+ib},\qquad z=\bar w,\qquad
 V=\sqrt{\rho}\,U_j,\qquad L=b^2 K^2,\quad D=\tfrac14-j^2 .
$$
The independent power series variables are $w,z$. The mirror exchanges them and the wall has $(w,z)=(t e^{i\alpha},t e^{-i\alpha})$. The conformal scale squared $4b^2/|1-w|^4$ and the conjugation by $\sqrt\rho$ give
$$
             V_{wz}+\left(\frac{L}{(1-w)^2(1-z)^2}
                          +\frac D{(1-wz)^2}\right)V=0 .          \tag{4}
$$
The even harmonic coefficient at degree $l>0$ is its multiplier on $(w^l+z^l)/2$. It is resonant when $\cos(l\alpha)=0$, possible only for $q$ even, then exactly $l\equiv q/2\bmod q$. Start with zero coefficients below a resonant $l$, put this multiplier equal to one and set all subsequent wall residuals through degree $l+q-1$ equal to zero. The next wall residual, independent of the harmonic coefficient at $l+q$, is
$$
             T_l=-\sin(l\alpha)\sin\alpha\,P_l(L,D;\alpha),       \tag{5}
$$
with exactly the recurrence (Sph4)–(Sph6) of **sp5-circle.md**. In fact, solving from the branch $w^l$ and then averaging with its exchange gives this cosine factor from $\cos((l+i-j')\alpha)=-\sin(l\alpha)\sin((i-j')\alpha)$.

For fixed $K$ the arithmetic result needed here is only that one $j\ge0$ has all $T_l\ne0$. This follows from finiteness of the exceptional integer pairs in (Sph2) there. No quantitative Diophantine estimate from that result is needed. To see this, for any fixed $j$ and $l\to\infty$ the branch entries of positive shift through $q$ are $O(l^{-1})$, by (4) and bounded division by the nonzero intermediate $|\sin(r\alpha)|$, $0<r<q$. In mixed entries of shifts $i,j'\ge1$, $i+j'=q$, the first insertion in (4) therefore gives
$$
 h_{ij'}=-\frac{Li+D\,{\bf1}_{i=j'}}{l}+O(l^{-2}).
$$
The diagonal drops from the sine projection. Since $p$ is odd in the resonant case,
$$
 \sum_{i=1}^{q-1} i\,\frac{\sin((2i-q)\alpha)}{\sin\alpha}
                      =\frac{q\cot\alpha}{2\sin\alpha}\ne0 .
$$
This follows by summing the derivative of the geometric series at $e^{2i\alpha}$. Thus $|T_l|\ge c/l$ for all large $l$, uniformly on the fixed compact frequency interval for this $j$. For the finitely many smaller $l$ the chosen nonzero entries remain bounded away from zero on a neighborhood of the chosen $K$. Covering the compact interval gives finitely many choices of $j$ and one bound
$$
                            |T_l|\ge c/l                           \tag{6}
$$
for every required resonant $l$ with the choice at each $K$. If $q$ is odd no such test is needed and $j=0$ will do.

## 4. Exponential, not factorial, cost for a fixed angular mode

Denote the sum of the absolute coefficients of the degree-$l$ part of a series by $B_l$, and that of the mixed coefficients at this degree by $I_l$. For a solution of (4) and a fixed member of the finite list one has
$$
 I_l\ \le\ \frac{C}{l}\sum_{s=0}^{l-2} C_0^{l-s} B_s,\qquad l\ge2. \tag{7}
$$
Indeed the inverse on $w^a z^b$ with $a+b=l$, $ab\ne0$ divides by $ab\ge l-1$; the potential coefficients are bounded exponentially in degree. Here and below constants can be enlarged uniformly over the finite list.

Apply this first to the odd part under exchange of $w,z$. On the real diameter $w=t+i\sigma$ its transverse derivative at $\sigma=0$ is
$$
          -\frac{2b}{(1-t)^2}\sqrt{\rho}\ h_j(\rho),
                         \qquad \rho=b\frac{1+t}{1-t}.
$$
This follows by differentiating $x+i\rho=ib(1+w)/(1-w)$, and $h_j$ is the Fourier projection of the single reading. Its coefficients in $t$ are bounded by $C_1^{l}E$ in degree $l-1$ by (3). The same derivative test on degree $l$ multiplies each coefficient by $i(a-b)$ for the monomial $w^a z^b$, while the odd pure pair contributes $2il$ times its first coefficient. Thus $B_l\le C_1^l E/l+2 I_l$ for the odd part. Induction in (7) gives $B_l\le C_2^{l+1} E$: take the geometric base large so the convolution of ratios sums to less than $1/2$. Hence the prescribed wall trace $f_l$ for the even part, the negative of the odd trace, satisfies
$$
                              |f_l|\le C_2^{l+1} E .                \tag{8}
$$

For the even part a nonresonant degree has $B_l\le C(|f_l|+I_l)$ by bounded division by $\cos(l\alpha)$, with degree zero read directly. At a resonant $l$ handle the whole block through degree $l+q$. Temporarily set its pure multiplier to zero, retain the mixed terms determined from older degrees, and solve the prescribed nonresonant equations at $l+1,\ldots,l+q-1$. The trace in degree $l$ is already satisfied because the actual solution exists and the multiplier has no effect there. In the temporary solution the mixed trace in degree $l+q$ has absolute value bounded by
$$
       \frac{C}{l}\left(
           \sum_{s<l} C_3^{l-s} B_s+\sum_{r=1}^{q-1}|f_{l+r}|
                         \right).                                \tag{9}
$$
Indeed apply (7) at most $q+1$ times through the block, with bounded pure divisions, and use (7) once in the last degree. Only a fixed number of shifts is involved. Reinserting the unknown multiplier adds exactly $T_l$ times it by linearity and (5). Subtract (9) from the prescribed last trace and apply (6). The $1/l$ in (9) cancels the inverse loss on all older terms. Including $I_l$ we obtain at every degree, increasing constants if needed,
$$
         B_l\le C_4^{l+1} E
                    + C_4 \sum_{s<l} C_4^{l-s} B_s .               \tag{10}
$$
Here the factor $l$ on $|f_{l+q}|$ has been absorbed in the exponential bound (8). Taking a larger geometric base gives $B_l\le C_5^{l+1}E$ by induction. Summation on a smaller bidisk proves (1) by analytic uniqueness. In this last step no uniform norm of the unknown even field was used. A bound on the reading $h$ alone suffices.

## 5. Transport to the incoming wave

In the rational case use $W=e^{ijy} U_j$ in the rotationally clear fluid corridor. This is a true local Helmholtz solution obtained by averaging rotations of the physical field there. In the irrational case use $W=U$ and begin directly in the smaller ball on the exterior side of $P$ given in §2. All continuation paths used have fixed positive clearance. Let $B$ bound $|W|$ on the fixed neighborhoods used from the starting fluid ball to and over the entire final shell. Write $A_0=C H e^{-a m}$ in the rational case and $A_0=C M e^{-a m}$ in the irrational one.

There is a fixed $0<\tau<1$ with
$$
    \sup_{R+1\le |X-C|\le R+2}|W|
                   \le C A_0^\tau B^{1-\tau}.                     \tag{11}
$$
For completeness, $e^{K t}W(X)$ is harmonic in four real variables. On concentric four-balls the mean-square norm is logarithmically convex in the logarithm of the radius by the homogeneous harmonic expansion and orthogonality on spheres. The same argument applies to complex values. Combine the radii $r,3r,4r$ with the usual interior mean-value bound on the ball $2r$ and restrict back to $t=0$. This advances a small bound on the three-ball of radius $r$ by a step of length at most $r$ at a fixed positive interpolation exponent. Cover the chosen path and then the shell by finitely many such steps, with radii reduced initially to fit all fixed clearances. The factor from bounded $K$ is harmless. One can use the smallest exponent throughout by first reducing the initial bound to $\min(A_0,B)$.

The left side of (11) is bounded below by a fixed positive number. In the rational case project on the sphere of radius $r$ about $C$ against the conjugate of
$$
     Y_j(\omega)=(\omega\cdot n+i\,\omega\cdot n^\perp)^j
$$
with the orientation of $y$ chosen accordingly. This is the restriction of a harmonic homogeneous polynomial, and the projection of $W$ is the same as that of $U$. In the irrational case take $j=0$. The regular radial coefficient from the incident wave at the origin of these coordinates has leading term
$$
             e^{iK n\cdot C}
             \frac{(iK r/2)^j}{j!}
                      \int_{S^2} |Y_j|^2\,d\omega .
$$
This follows by azimuthal Fourier expansion of the Taylor series of the given plane wave. It is nonzero, including when $j=0$. The outgoing scattered coefficient in the shell is a multiple of $h_j^{(1)}(Kr)$ by the radial equation and radiation condition outside the enclosing ball. The regular coefficient is a multiple of $j_j(Kr)$, linearly independent of that outgoing solution, as seen for instance from the different orders at zero of the radial basis. Thus on $[R+1,R+2]$ the $L^2$ distance of the regular coefficient to the outgoing span is positive, continuously in $K$, with a uniform minimum for the compact interval and finite list. This proves the lower bound without a bound on the far field or on the outgoing multiplier. In particular
$$
                H^\tau B^{1-\tau}\ \ge\ c e^{a\tau m}              \tag{12}
$$
in the rational case, with $M$ replacing $H$ otherwise. This argument uses the complex reading and complex field.

To obtain (2), the corridor and shell interior bounds follow from the same harmonic lift and the interior mean-value inequality applied to the true field, then angular averaging where needed. For the collar bounds one may use the local spherical extension from **edge-ray-reflection.md**, §1. In logarithmic radius about the receiving sphere center, on a fixed compact subcollar the interior extension of the radius-weighted field equals the negative of its outer reflected value plus a bounded Volterra integral of exterior values along that same radius. The kernel is uniformly bounded for the compact range of $K$, directly by the convergent successive integrals in (R6) there. Choose the collar small enough that the corresponding radial segments lie within the fixed clean patch, so no remote wall sources occur. The formula therefore gives a true homogeneous extension with its local $L^2$ norm bounded by a constant times the one-sided physical $L^2$ norm, by Cauchy–Schwarz and integration in log radius. This local argument uses only the clean spherical patch and Dirichlet trace. Equivalently one can apply (R6) directly in such a normal patch since the angular differential operator commutes with the radial integral; the common trace and first derivative join the two equations weakly. The four-dimensional harmonic lift on a smaller collar supplies a complex-neighborhood bound by this local $L^2$ norm. Indeed the Poisson kernel of a fixed four-ball is uniformly holomorphic in the evaluation point in a smaller complex ball by its explicit rational expression, and its boundary data can be bounded by the interior mean-value estimate on a larger ball. A finite covering gives uniform complex coordinates, and Cauchy estimates bound $h$ as well. These estimates and (12) prove (2).

The signs of the mirror coordinates never affect the estimates. A radius other than one is handled by scaling $K$ to $k$ times that radius. Geometric constants in this argument can deteriorate when the tilt, the analytic collar, the corridor clearance, the enclosing radius or the compact frequency range are changed. No conclusion for arbitrary smooth nonspherical contact or quantitative uniformity as $\epsilon\to0$ follows.
