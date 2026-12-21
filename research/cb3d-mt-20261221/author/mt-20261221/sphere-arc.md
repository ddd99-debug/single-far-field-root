# From one analytic germ to an entire turn on the universal cover

Continue with (Sph1)–(Sph7) of sp5-circle. The following continuation argument is needed because a physical body given on a small spherical patch is not assumed to have any rotational collar. The argument on the universal cover alone does not give periodicity.

**Continuation claim.** Suppose $V$ is an analytic solution of (Sph3) near $(w,z,y)=(0,0,y_0)$, vanishing on the two indicated diameters, with $K>0$. Here $z=\bar w$ on the real slice, and independent complex variables are used for germs. For every finite $T$ there is $r_T>0$ for which this germ continues as a single analytic function in
$$
            |w|,|z|<r_T,\qquad |y-y_0|<T.
$$
It continues to satisfy the equation and both diameter conditions. The claim does not require a full circle of physical data.

It suffices to treat one parity at a time. Unless the germ vanishes identically we have $\alpha/\pi=p/q$ as in the circle proof. Use $w=r e^{i\phi}$, $z=r e^{-i\phi}$ in each homogeneous polynomial. Thus the angular coefficients at degree $l$ have frequencies $-l,-l+2,\ldots,l$. Put $E=r\partial_r$, $D=\tfrac14+\partial_y^2$, $L=b^2K^2$, and
$$
  V_0(r)=\frac{4D r^2}{(1-r^2)^2},\qquad
  W(r,\phi)=\frac{4L r^2}{(1-r e^{i\phi})^2(1-r e^{-i\phi})^2}.
$$
The equation is $(E^2+\partial_\phi^2+V_0+W)V=0$. We first use only formal series and scalar $D$. Each entry of every triangular matrix below involves finitely many coefficients and is polynomial in $D$.

## 1. Radial conjugation and bounds for large tangential derivatives

Let $C$ send $r^j$ to the regular series
$$
 R_j=r^j\sum_{a\ge0}c_{j,a}r^{2a},\qquad c_{j,0}=1,\qquad
        (E^2+V_0)R_j=j^2R_j .
$$
It is unit lower triangular in the ascending power basis, with
$$
          a(j+a)c_{j,a}=-D\sum_{h=1}^a h\,c_{j,a-h}.
$$
Write $B=C^{-1}rC$ for multiplication by $r$ in this basis, $A=C^{-1}EC$, $N=\operatorname{diag}(0,1,\ldots)$. We have
$$
          A^2+V_0(B)=N^2,\qquad [N^2,B]=2BA+B.                 \tag{R1}
$$
The latter is the conjugate of the commutator of $E^2+V_0$ with $r$. In particular $A_{jj}=j$, $B_{j+1,j}=1$, and $B$ is strictly lower triangular.

For any fixed $H>0$ and $l\ge1$, uniformly for scalar $|D|\le H l^2$,
$$
 \begin{split}
     |C_{lj}|+|(C^{-1})_{lj}|&\le C_H^l,\quad 0\le j\le l,\\
     \|[C^{-1}W C]_{lj}\|_{\phi,1}
                     &\le C_H^{l-j},\qquad j\le l-2 .           \tag{R2}
 \end{split}
$$
Here the angular norm is the sum of the absolute Fourier coefficients, and constants may also depend on the fixed problem. The second bound is zero in the sense that the entries vanish for $j=l-1,l$. Angular degree in that bound is $\le l-j-2$, and parity of the frequencies is that of $l-j$.

For the first bound, the corresponding recurrence for $R_{-l}$ with leading $r^{-l}$ is used only up to $a\le l/2$, far short of its singular step. For $l>0$ use the dual identity
$$
                  (C^{-1})_{lj}=[r^{-j}]R_{-l}.                  \tag{R3}
$$
Indeed $[r^0]R_j R_{-l}=0$ for $0\le j<l$, since applying $E$ to $(ER_j)R_{-l}-R_j ER_{-l}$ gives $(j^2-l^2)R_j R_{-l}$ through degree zero, and the Euler derivative has zero constant term. The pairing is one for $j=l$ and zero for $j>l$. This proves (R3) and does not require a negative degree solution through its later singular step.

For the positive recurrence the divisors are at least $a^2$ in modulus. For the truncated negative one $a(l-a)\ge a^2$ as well. A contribution from $p$ steps with positive increments $h_1+\cdots+h_p=a$ is bounded by
$$
       \frac{(H l^2)^p}{(p!)^2}\,\prod_i h_i
                     \ \le\ e^{2\sqrt H\, l}\, 2^a .
$$
There are at most $2^a$ compositions. The same bounds apply throughout the finite matrix of indices $\le l$ with this same $D$ range, even when the row is smaller than $l$. Consequently $C^{-1}WC$ is bounded by $C_H^l$ by raw multiplication, since $W$ has at most polynomial growth of coefficient norms. For $j<l/2$ this suffices after squaring the constant. The order, angular degree and parity follow directly from the series for $W$ and the radial increments of even size.

The near-diagonal estimate requires more. Restrict the lower triangular identities (R1) to the block $\lceil l/2\rceil\le i,j\le l$. Let $a_h$ majorize the absolute entries of $A/l$ at positive distance $h$ from its diagonal, and $b_h$ the absolute entries of $B$ there. The needed recursions, writing $a(X)=\sum_{h\ge1}a_h X^h$, $b(X)=\sum_{h\ge1}b_h X^h$, are majorized by
$$
          a=a^2+4H\,\frac{b^2}{(1-b^2)^2},
              \qquad b=X+4 b a .                              \tag{R4}
$$
In the first identity take $(i,j)$ with $i>j$; the diagonal terms give $(i+j)A_{ij}$ with $i+j\ge l$. In the second, for $i>j+1$, the diagonal right term gives
$$
    (i^2-(j+1)^2)B_{ij}=2\sum_{s=j+1}^{i-1} B_{is} A_{sj},
$$
with divisor at least $l$ in this block. This justifies (R4) by induction on $h$. The majorant functions with constant term zero are convergent near zero by the finite analytic implicit function theorem and have nonnegative coefficients by recursion. The substitution $C^{-1}W C=W(B,\phi)$ is legitimate on lower triangular blocks. Its absolute angular coefficients are majorized by the coefficients of $4L b^2/(1-b)^4$. This yields the remaining bound in (R2).

## 2. The triangular system and the cost of a resonance

Write
$$
               V=C Y,\qquad Y=\sum_{l\ge0}r^l Y_l(\phi,y).
$$
The matrices are applied formally with $D=\mathcal D$; this substitution is exact since all these operators have constant coefficients in $y$. Each $Y_l$ is an angular trigonometric polynomial of the same parity in $\phi$ as the chosen reflection part, with frequencies in the same degree range as before. Its value at $\phi=\alpha$ is zero because the radial transform commutes with that evaluation. We have $Y_0=0$. Put $W_{lj}=[C^{-1}W C]_{lj}$. Then
$$
   (l^2+\partial_\phi^2)Y_l
              =-\sum_{j\le l-2} W_{lj}(\mathcal D,\phi) Y_j.    \tag{R5}
$$
The right side contains only frequencies of magnitude $\le l-2$. Write $G_l$ for its angular inverse using only these frequencies. For $l\ge2$ the divisor is at least $4(l-1)$. In the fixed reflection part the only remaining term of $Y_l$ is $a_l(y)h_l(\phi)$ where $h_l=\cos(l\phi)$ or $\sin(l\phi)$. For a nonresonant $l$, set
$$
                  a_l=-G_l(\alpha,\cdot)/h_l(\alpha).
$$
The nonzero denominators are bounded away from zero by rationality. For a resonant $l$ one needs $G_l(\alpha,\cdot)=0$ and the coefficient $a_l$ is not determined at that step.

Start at a resonant $n\ge1$. With all $Y_j$ for $j<n$ held as inputs, $Y_n=G_n+a_n h_n$. Solve at $n+1,\ldots,n+q-1$ by the nonresonant rule and form the compatibility at $n+q$. It reads
$$
           \sigma_n P_n(L,\mathcal D;\alpha)a_n
                     +\sum_{j<n} T_{nj}(\mathcal D)Y_j=0,        \tag{R6}
$$
where $\sigma_n=-\sin(n\alpha)\sin\alpha$ in the even case or $\cos(n\alpha)\sin\alpha$ in the odd case. To see the coefficient exactly, set all preceding inputs zero. In the original series the term $r^n a_n h_n$ starts the branch, and each subsequent nonresonant pure harmonic is fixed by the trace, giving precisely (Sph4)–(Sph6). Applying $C$ back adds only terms of zero trace from earlier orders and cannot change the first nonzero compatibility residual. The choice of the pure harmonic at the final degree is immaterial. This argument retains every intermediate order.

For any fixed $H>0$, scalar $|D|\le H(n+q)^2$, the operator from the angular $\ell^1$ coefficient vector to a scalar obeys
$$
                    \|T_{nj}(D)\|\le M^{n-j}/n\qquad(j<n) .    \tag{R7}
$$
Indeed (R2) for intermediate rows $l\in[n,n+q]$ holds with $H$ replaced by $H(1+q)^2$. Multiplication by a trigonometric polynomial costs at most its coefficient norm. Every summand has at least the inverse in the final equation, costing $O(1/n)$. The number of intermediate paths is bounded in terms of $q$, and products of the exponential constants cost at most $C^{n+q-j}$, which can be absorbed as $n-j\ge1$. This is why solving the resonance will not cost an uncompensated power of $n$.

## 3. A uniform norm on the sequence of all tangential jets

For $d=\lfloor(q-3)/2\rfloor$, (Sph7) and (Sph8) give constants $c,C>0$ such that for all the resonant $n\ge1$, writing
$$
    \sigma_nP_n(L,\tfrac14+\partial_y^2;\alpha)
                           =\sum_{a=0}^d p_{n,a}\partial_y^{2a},
$$
we have
$$
     |p_{n,a}|\le C n^{-1-2a},\qquad |p_{n,d}|\ge c n^{-1-2d}.
                                                               \tag{R8}
$$
For the upper bounds take scalar $D$ in a fixed disk of radius proportional to $n^2$ and extract polynomial coefficients by Cauchy, then shift by $1/4$. The explicit leading coefficient is unaffected by the shift, and the finitely many small indices have nonzero leading coefficient by (Sph7).

Fix $B_*>1$ large. For germs in $y$ of index $l\ge1$ use
$$
             \|f\|_l=\sup_{p\ge0}
       \frac{\|\partial_y^p f(y_0)\|}{(B_* l)^p},
$$
using absolute value or the angular coefficient sum. Allow the value infinity until an estimate has been established. The following elementary bound will be used with $j\le l$. If a scalar or angular operator polynomial $T(D)$ has norm at most $M$ for $|D|\le 2(1+B_*^2) l^2$, then
$$
              \|T(\mathcal D)f\|_l\le2M\|f\|_j .
$$
Indeed its $D^a$ coefficient costs at most $M[2(1+B_*^2) l^2]^{-a}$ and each $\mathcal D^a$ costs at most $(1/4+B_*^2 j^2)^a$ in the index-$j$ norm. This estimate also works with the scalar input norm and target both indexed by $j$, using the same disk when $l\ge j$. The recurrence (R7) allows exactly the disks needed after choosing $H$ once, depending only on $B_*$.

The initial derivatives of $a_n$ up to order $2d-1$, when present, have size $\le C_1^n$ at $y_0$. To check it for the transformed coefficients $Y_n$, the original analytic coefficients $V_j$ in $r$ have derivatives of order $h$ bounded in the angular coefficient sum by $C^{j+h+1}h!$ by Cauchy on a fixed small polydisk. Each inverse matrix entry on row $n$ has degree $\le(n-j)/2$ in $D$. By (R2) and Cauchy its coefficient of degree $a$ is bounded by $C_2^n n^{-2a}$. For $2a\le n$ and $p<2d$, $(2a+p)!\, n^{-2a}\le C_d^n$. The binomial expansion of $\mathcal D$ and the sum over the row preserve an exponential bound. In fact the highest angular frequency of $Y_n$ is already unchanged by the lower radial entries.

Apply $\partial_y^p$ to (R6), divide by $|p_{n,d}|(B_* n)^{p+2d}$ and use (R8). The total coefficients multiplying earlier normalized derivatives of $a_n$ are at most
$$
                   (C/c)\sum_{a<d} B_*^{-2(d-a)}<1/2
$$
by our fixed choice of $B_*$. For $d=0$ the sum is empty. The inverse multiplier on the forcing costs at most $C' n$ in the corresponding normalized units. By (R7) that cost is canceled. Induction in $p$ (not an a priori finiteness assumption on the supremum) yields
$$
       \|a_n\|_n\le C_3^n+\sum_{1\le j<n} C_3^{n-j}\|Y_j\|_j.
$$
In using (R7) at degree $n$ the input norm has index $j<n$; the larger polynomial disk for $n+q$ is more than sufficient. Every statement has been obtained from finite differentiations of a germ.

Combining with the angular inverse and the nonresonant trace rule of (R5) gives, on increasing a fixed constant,
$$
           \|Y_l\|_l\le C_4^l+
                       \sum_{1\le j<l} C_4^{l-j}\|Y_j\|_j .
$$
Beginning with zero constant term this proves $\|Y_l\|_l\le C_5^l$, for instance by division by $C_4^l$ and an elementary geometric sum. Going back by $C$ and the first part of (R2) gives
$$
                 \|\partial_y^p V_l(y_0)\|_{\phi,1}
                           \le C_6^l (B_* l)^p                 \tag{R9}
$$
for every $p\ge0$, again by polynomial coefficient bounds. Each $V_l$ consequently has an entire extension with coefficient sum bounded by $(C_6 e^{B_* T})^l$ on $|y-y_0|\le T$. The angular coefficients of $r^l V_l$ are exactly the coefficients of monomials $w^a z^{l-a}$. The full series converges normally on a polydisk of radius, for example, $(2C_6 e^{B_*T})^{-1}$ in $w,z$. It agrees with the given germ. All the identities continue by analyticity. This proves the continuation claim.

## 4. Sliding along the true spherical wall

Assume one solution is the actual total field in the connected exterior of a smooth one-sided material, or any fixed nontrivial real projection of it. Suppose near one point of the intersection circle the material wall agrees with one of the spheres, and the field has an analytic continuation there, zero on that sphere and the second sphere. The field is not identically zero: in the exterior a unit plane plus a decaying correction cannot vanish, and a real projection cannot vanish either by varying the incident phase along a ray.

Use the claim with $T>2\pi+1$. On this lifted circular tube the continued field is analytic and vanishes on both spheres. Multiplication back by $1/\sqrt\rho$ is regular throughout a sufficiently small tube. Starting from the given arc, propagate the property that the true wall is locally the first sphere and that the continuation equals the actual field on the fluid side. We justify the closed step. At a limit along this lifted arc, the circle point lies on the actual wall by closedness. The normals and all wall jets agree by continuity in fixed graph coordinates. Take a ball in a single sheet of the continued tube with a small graph box at that point. In its connected fluid side the continued field and the actual field agree by analytic continuation from earlier points in the same box. Thus the analytic function is zero on the actual graph. Write it in analytic surface coordinates of the sphere as $a H(a,Y)$ with $a$ a signed normal distance and $H$ analytic. The actual smooth graph is $a=f(Y)$ with all jets zero at the origin of the chart. If $f$ is nonzero arbitrarily close to that origin, $H(f(Y),Y)$ vanishes on open sets accumulating there. Its derivatives of every fixed order are zero at the limit by continuity. Their jets are those of $H(0,Y)$ by flatness of $f$. Thus $H(0,Y)$ vanishes identically near the point, giving both zero Cauchy data on the sphere. The analytic solution would be zero, impossible. Hence $f=0$ locally. This proves the closed step, including possible pressure zeros. The property is open by definition, so it persists through an entire turn and a little beyond.

On overlap after a full turn the two germs agree on the actual fluid side with the same physical solution, so they agree by analyticity. This proves periodicity near the circle and gives a single-valued analytic solution in a whole circular tube. No extension across an independently chosen second solid or through a bounded common-fluid component is being imposed. The complete-circle theorem of sp5-circle now applies.
