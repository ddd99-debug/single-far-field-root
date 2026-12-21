# Exponential cost on a single clear path, without rotational clearance

Author refinement of **edge-limit-collar.md**. This result uses the joint symbol and exact leading coefficient of **sp5-circle.md** in the parallel mt-spectrum folder. The conclusion concerns many exact **complex** line readings at a genuinely tilted receiver. There is no assumption that the unknown field is even across the mirror or zero on a second sphere.

## 1. Statement

Keep the physical setting, $P,\Gamma,\Sigma,\epsilon,b,c_0,\alpha,K,R,h$ of §1 of **edge-limit-collar.md**, where the receiver sphere has radius one and $0<\epsilon<\pi/2$ is fixed. In particular $K$ is in a fixed compact positive interval and $U$ is the true exterior total of incident $e^{iK n\cdot X}$ and an outgoing scattered wave. At $P$, all mirror jets of $h=\partial_x U|_{x=0}$ of degree less than $m$ vanish, for example by vanishing on $m$ distinct outward rays. There is a fixed clean spherical collar around the **whole** intersection circle. Let $M$ bound the complex continuation of $U$ in a fixed neighborhood of that circle, including its angular variable in a fixed strip. Such a bound follows from the actual one-sided $L^2$ norm on the clean collar by the extension argument in §5 of that note.

A **single clear path** suffices in place of the rotational corridor there. Require a path from a fluid ball in the outer subcollar to the enclosing shell $R+1\le |X-C|\le R+2$ with uniformly positive fluid clearance and bounded length in a fixed bounded region. The start may be taken at a fixed small distance straight out from $P$ on the mirror. Moving the start a smaller fixed distance toward $P$ is harmless by the clean spherical geometry. A uniformly bounded chain of overlapping clear balls also suffices. The rest of the geometry can block rotations of the path. Then
$$
       1+\|U\|_{L^2(G_A\cap B_{R'}(C))}\ \ge\ c e^{a m}            \tag{A}
$$
for fixed $a,c>0$ and $R'$ enclosing the collar, path and shell with margin. Only a fixed-width fluid neighborhood of these sets is needed. All constants here may depend on the fixed tilt, compact frequency interval and geometric dimensions.

For rational $\alpha/\pi=p/q$ with $q$ even, a more local conclusion quantifies the exceptional pressure spectrum. For each $K$ and large $m$ there is a set $\mathcal B\subset[-C m,C m]\cap\mathbb Z$ of cardinality $o(m)$, uniformly in that interval of $K$, such that
$$
 \left\|U-\sum_{j\in\mathcal B} U_j e^{ijy}\right\|
                           \le C M e^{-a m}                        \tag{B}
$$
on a smaller **complex** neighborhood of $\Gamma$. In particular the same holds for pressure and its derivatives of any fixed order on smaller real collars by Cauchy estimates, projecting in the same azimuthal variable. This gives no estimate on the size within $\mathcal B$ itself. Moreover an integer $j_*$ from a fixed finite set can always be kept outside $\mathcal B$. The proof of (A) will annihilate $\mathcal B$ by a low-degree local differential operator, preserving that $j_*$. No angular continuation of the individual $U_j$ along the path is used.

For irrational angles or odd denominators the entire jet vanishing argument of §2 and propagation of §5 of **edge-limit-collar.md** apply to $U$ itself on a single path, without angular projection. We therefore assume $q$ even, $p$ odd, in the rest of the proof. Here $q\ge4$.

## 2. Uniform arithmetic estimates for the exceptional modes

Use the variables of (4)–(6) there. Write $T_l(K,j)$ for the resonant multiplier at $l\equiv q/2\bmod q$, and
$$
 \mathcal P_l(K,j)=-l P_l(L,\tfrac14-j^2;\alpha)/L,\qquad L=b^2 K^2.
$$
The absolute values $|\mathcal P_l|$ and $l|T_l|$ are comparable by constants independent of $l,j,K$. Denote $d=\lfloor(q-3)/2\rfloor$. We record explicitly the inputs from **sp5-circle.md**.

1. The function $\mathcal P_l$ is a polynomial of degree $d$ in $j^2$, with rational functions of $l$ as coefficients for each $K$, of bounded degrees depending only on $q$, with no poles for $l\ge1$. Its leading coefficient never vanishes by (Sph7). The formulas also define it for real $l\ge1$ by (Sph4)–(Sph6), without asserting resonance at nonintegral $l$.
2. Uniformly for compact positive $K$, as $l\to\infty$,
$$
  \mathcal P_l(K,j)=J((j^2-1/4)/l^2)
                +O\left(l^{-1}(1+|j/l|^2)^d\right),               \tag{C}
$$
where $J=J_q(\cdot;\alpha)$ has degree $d$ and $J(0)\ne0$. This holds also for complex $j$, by (Sph8) or its coefficientwise proof. Uniformity in $K$ follows from the fixed finite rational recursions with $L$ bounded away from zero. The same expansion holds for real $l\to\infty$ by those rational functions.
3. No real root $r$ of $J(r^2)$ is rational. Indeed a rational $r^2\ge0$ is fixed by the coefficient embedding carrying $\cos(p\pi/q)$ to $\cos(\pi/q)$, whereas $J_q(r^2;\pi/q)>0$ by (Sph14).
4. From the finite-pair result (Sph2) and §3 of **edge-limit-collar.md** we can choose $j_*$ from a fixed finite list, depending on $K$, with $|\mathcal P_l(K,j_*)|\ge c_*>0$ at all resonant $l$.

Let $N$ be a large integer, $A>2d+2$ fixed. Call $j\in[-N,N]\cap\mathbb Z$ bad if
$$
             |\mathcal P_l(K,j)|<N^{-A}
       \quad\text{for some resonant }1\le l\le N .                \tag{D}
$$
Take $\mathcal B_N$ to be all these indices. Then $j_*\notin\mathcal B_N$ for large $N$. We prove
$$
 \#\mathcal B_N=o(N),\qquad
 \sup_{\substack{|j|\le N\\ j\notin\mathcal B_N}}
    \ \prod_{\substack{l\le N\\ l\ {\rm resonant}}}
             \max(1,|\mathcal P_l(K,j)|^{-1})\ \le\ e^{C N}.       \tag{E}
$$
Both assertions are uniform for the stated $K$. If $d=0$, (C) and the fixed-degree leading formula give these immediately, so suppose $d\ge1$.

**Counting the bad indices.** The leading coefficient as a polynomial in $j$ has absolute value at least $c l^{-2d}$ by (C) and the leading formula on bounded $l$. By the product over its complex roots, each real component of $|\mathcal P_l|<N^{-A}$ is contained in a union of $2d$ intervals of radius $C l N^{-A/(2d)}$. Its length is $o(1)$ uniformly for $l\le N$. In particular there are at most $O(1)$ bad integers per $l$, and each is within $o(1)$ of a real root of
$$
                         \mathcal P_l(K,j)=\pm N^{-A}.             \tag{F}
$$
For any fixed small $\eta>0$ we can discard $l<\eta N$ at a cost of $O(\eta N)$ integers. For $l\in[\eta N,N]$, all the real branches of (F) have $j/l$ uniformly within $o(1)$ of the finite set of real roots $r$ of $J(r^2)$. Indeed after setting $j=l t$ the leading coefficient stays bounded away from zero, the other coefficients remain bounded, and the coefficients converge uniformly to those of $J(t^2)$ by (C). This argument does not require simple limit roots.

Here is an elementary control on the variation of these branches. After clearing the denominators each equation (F) is a polynomial equation in $(l,j)$ of bounded total degree independent of $K,N$. For each $r$ the real branches may be cut into a uniformly bounded number of intervals on which $j(l)-rl$ is monotone, apart from a bounded number of exceptional abscissas. To see this, translate $j=v+rl$, discard repeated factors, and factor over the reals. A factor in $l$ alone contributes only exceptional abscissas. A factor in $v$ alone gives constant branches. For every other irreducible factor $F(l,v)$ exclude real zeros of its leading coefficient in $v$ and of its two resultants in $v$ with $\partial_v F$ and $\partial_l F$. These resultants are nonzero by irreducibility and degree, and have degrees bounded in terms of the original total degree. Away from these points the ordered real roots give smooth branches, with derivatives never zero. This proves the uniform assertion. For large $N$ a continuous branch stays near a single limiting slope on its interval by separation of the finitely many distinct slopes. Thus on the monotone pieces belonging to slope $r$, the total variation of $j(l)-rl$ is $o(N)$, uniformly.

For a fixed integer $H_0\ge2$ the distance of $rh$ to the nearest integer for $1\le h<H_0$ has a positive minimum $\delta$ over all these slopes, by irrationality. Group consecutive integer abscissas in each monotone piece into blocks of size $H_0$. Except in $o(N)$ blocks the variation just obtained is below $\delta/3$. Such a block permits at most one abscissa where the branch is within $o(1)$ of an integer. Two of them would put some $rh$ within $\delta/3+o(1)$ of an integer. This bounds the upper density by $C\eta+C/H_0$. Letting $H_0$ grow and $\eta$ decrease proves the first claim of (E), including uniformity. If there are no real slopes the claim follows directly.

**Product for a good index.** Fix such an integer $j$. The terms with $l\le\sqrt N$ cost at most $\exp(O(\sqrt N\log N))$ by (D). For larger $l$, (C) gives a uniform lower bound away from fixed small neighborhoods of the real slopes in the variable $t=j/l$, also for $|t|$ large. On the bounded neighborhoods,
$$
       \mathcal P_l(K,j)=J(t^2)+O(N^{-1/2}).
$$
Where $|t-r|<N^{-\beta}$ for any slope, with $\beta=1/(8d)$, there are $O(1+N^{1-\beta})$ possible $l$, since each $r\ne0$ and $|j-r l|\le N^{1-\beta}$. Bound these factors using (D) again. On the remainder the polynomial has absolute value at least $c\,\min_r |t-r|^{2d}$ near its real roots and so dominates the error. The sum of positive logarithmic losses is $O(N)$: for any fixed $r$, at most $C(1+N e^{-u})$ integers $l$ have $|j/l-r|<e^{-u}$, and it suffices to integrate this bound over $0\le u\le\beta\log N$. This proves the second claim of (E).

## 3. Exact radial basis and the uniform exponential loss

For fixed $j$ put $s=|w|$, $\varphi=\arg w$, $t=-\log s$ for the meridian variables of (4) in the companion note. Use $D=1/4-j^2$. All identities in this section concern formal series, so no convergence of a basis for arbitrary boundary data is being assumed. The equation becomes
$$
    (T+\partial_\varphi^2)V+
             4L (2\cosh t-2\cos\varphi)^{-2} V=0,\qquad
    T=\partial_t^2+D/\sinh^2 t .                                 \tag{G}
$$
Let $F_l=s^l(1+O(s^2))$ be the unique radial eigenseries $T F_l=l^2 F_l$ of that parity, $l\ge0$. Its coefficients $f_a$ multiplying $s^{l+2a}$ are given by
$$
             a(l+a) f_a=-D\sum_{k=1}^a k f_{a-k},\quad f_0=1 .
$$
The key identity, valid for $l\ge1$, is
$$
  2\cosh t\,F_l=F_{l-1}+c_l F_{l+1},
          \qquad c_l=1+\frac{D}{l(l+1)}.                          \tag{H}
$$
Indeed for $A=\cosh t\,F_l$ and $B=\sinh t\,\partial_t F_l$, one has $TA=(l^2+1)A+2B$ and $TB=(l^2+1)B+2l^2 A$. The latter uses the derivative of $D/\sinh^2 t$. Thus $A-B/l$ and $A+B/l$ are eigenseries with eigenvalues $(l-1)^2$ and $(l+1)^2$, respectively. Their leading terms are $s^{l-1}$ and $c_l s^{l+1}$ by the coefficient formula, proving (H), also at $l=1$.

Set
$$
      \omega_l=\prod_{h=1}^l(1+|D|/h^2),
      \qquad 1\le\omega_l\le \exp(C(1+|j|)).
$$
The last bound follows by comparing the log sum to the integral of $\log(1+|D|/x^2)$ on the positive half-line. Multiplication by $Z=(2\cosh t)^{-1}$ acts by
$$
                    Z F_l= F_{l+1}-c_{l+1} Z F_{l+2}.
$$
Iterate formally. An entry in row $a>l$ has absolute value at most $\omega_a/\omega_l$: each $c_h$ occurs at most once at an index $l<h<a$. The same bound, up to $C^{a-l}$, holds for the sum of the absolute angular Fourier coefficients of the entries of multiplication by
$$
           Z^2(1-2Z\cos\varphi)^{-2}.
$$
Indeed expand in powers of $Z$, sum over compositions of the total shift $a-l$, use the telescoping weights, and note that the Fourier $\ell^1$ norm of $\cos\varphi$ is one. Entries have shift at least two and angular frequencies of absolute value at most $a-l-2$ with the parity of the shift.

We also need changes between ordinary powers and the radial basis. For all degrees $\le N$ and $|j|\le N$ they have entries bounded by $\exp(C N)$. Forward this follows from $|f_a|\le C^a\omega_a$ by induction using $a(l+a)\ge a^2$. For the reverse change the row $l>0$ coefficient of a series $f$ equals
$$
                            [s^0] F_{-l} f .
$$
Here the singular eigenseries is used **only through degree zero**, with leading $s^{-l}$ and coefficients determined at $1\le a\le l/2$ by the same recursion with $l$ replaced by $-l$. No logarithmic or resonant degree is reached. In the constant-term pairing $T$ is symmetric, since $(s\partial_s)^2$ has this property on monomials and the remaining term is multiplication. Hence $[s^0]F_{-l} F_k=0$ for nonnegative $k\ne l$, and it is one at $k=l$. The ignored residual has positive powers only. The reverse coefficients again have $|f_a|\le C^a\omega_a$, now by $a(l-a)\ge a^2$. Row zero simply reads the constant. This proves both conversion bounds; angular coefficients are unchanged. Crucially these large conversion factors are used only at input and output, not at every meridian degree.

## 4. Solving the triangular estimates on good modes

Write formally $V=\sum_{l\ge0} F_l v_l(\varphi)$. Each $v_l$ is a Fourier polynomial with frequencies of absolute value at most $l$ and parity $l$. Split into the even and odd parts in $\varphi$. For either part write $B_l=\|v_l\|_{\ell^1}/\omega_l$ and $I_l$ for the same normalized norm after omitting frequencies $\pm l$. By (G), the entry bounds just proved, and $|l^2-h^2|\ge l$ for $|h|<l$, one has
$$
              I_l\le\frac C l\sum_{s'=0}^{l-2}
                                C_0^{l-s'} B_{s'}\quad(l\ge2).  \tag{I}
$$
The top harmonic at each degree is free for the equation because the angular shifts of the potential stop at $l-s'-2$. In the following bounds let $E=C M e^{-a_0 m}$ with a fixed $a_0>0$ from (3) of the companion note. Perform all estimates for $|j|\le N$ and through degree $N$.

On the mirror $\partial_\varphi V(s,0)$ equals $s$ times the transverse derivative used in §4 of that note. The right hand side is bounded in Taylor coefficients through degree $N$ by $e^{CN}E$, uniformly in $j$, since the projection of the small reading is bounded by (3). Conversion to the $F_l$ basis keeps this form of bound by §3. The odd top harmonic at degree $l$ is a sine whose derivative at zero supplies the factor $l$, and all lower angular frequencies have derivative bounded by $l$ in the Fourier norm. Hence (I) and geometric induction give $B_l\le e^{CN}E$ for the odd part. In the same radial basis the even part is required to have trace $f_l=-v_l^{\rm odd}(\alpha)$ on the actual sphere. In particular $|f_l|/\omega_l\le e^{CN} E$. No radial reconversion at each step is needed.

For the even part repeat the block argument of §§3–4 of the companion note. The resonant multiplier is **unchanged**. Indeed a unit leading $F_l\cos(l\varphi)$ with lower terms zero has exactly the usual leading monomial pair. The preceding wall zeros through degree $l+q-1$ in either basis are equivalent by triangularity, and then the degree-$l+q$ coefficients agree on the wall. Thus the unnormalized multiplier for the wall residual is (5). For the normalized unknown at $l$ its value becomes $T_l\,\omega_l/\omega_{l+q}$. At nonresonant orders divide by the ordinary cosine. For resonant $l\le N-q$ set the pure coefficient temporarily to zero and apply (I) through the next $q$ degrees as in (9). The normalized mixed contribution at the last degree is bounded by
$$
       \frac{C}{l}\left(
               e^{CN}E+\sum_{s'<l} C_1^{l-s'} B_{s'}\right).
$$
The $1/l$ cancels the leading inverse loss on the old entries. Therefore for $0\le l\le N-q$,
$$
 B_l\le C a_l
              \left(e^{C N} E+\sum_{s'<l} C_1^{l-s'} B_{s'}\right),
 \quad
 a_l=
 \begin{cases}
  (\omega_{l+q}/\omega_l)\max(1,|\mathcal P_l|^{-1}),
                                         & l\text{ resonant},\\
  1,&\text{otherwise}.
 \end{cases}                                                    \tag{J}
$$
A possible factor $l$ on the new data alone was absorbed into $e^{CN}$. The product of the weight ratios over resonant $l$ telescopes since they are spaced by $q$. Thus by (E) $\prod_{l\le N-q}a_l\le e^{CN}$ on a good mode. Divide (J) by the partial product through $l$ and apply geometric induction to the resulting convolution. This gives $B_l\le e^{C N} E$. Removing the weights and converting to ordinary powers once more give the same bound, with a larger constant, on the true meridian coefficients through degree $N-q$ for every good $j$.

Now choose $N=\lfloor \delta m\rfloor$ for a sufficiently small fixed $\delta>0$. The analytic bound $M$ on a fixed larger collar supplies ordinary Taylor and Fourier tails. Explicitly in independent $w,z$ variables and an angular strip there are fixed $r_0,\sigma>0$ with
$$
 |[w^a z^{a'}](\sqrt{\rho}\,U_j)|
                    \le C M r_0^{-a-a'} e^{-\sigma |j|}.
$$
On smaller complex neighborhoods the tail with degree $>N-q$ or $|j|>N$ is bounded by $C M e^{-cN}$. The remaining good terms have the same bound by (J), absorbing the finite sums and the growth from a smaller angular strip in $e^{C N}E$. The analytic factor $1/\sqrt\rho$ is harmless. This proves (B) with $\mathcal B=\mathcal B_N$.

## 5. A local operator with small cost, and the actual radiation constraint

Let $\mathcal R=\partial_y$ be the infinitesimal rotation about the $x$-axis through $C$, interpreted globally as the Cartesian rotation field. Put $s_0=\#\mathcal B_N=o(N)$ and define the polynomial
$$
            Q(z)=\prod_{j\in\mathcal B_N}
                               \frac{z-ij}{i(j_*-j)} .
$$
It has $Q(ij_*)=1$. On any of our smaller analytic neighborhoods the norm of $Q(\mathcal R)$ from bounded analytic functions on a fixed enlargement to supremum norm costs only $\exp(o(N))$. In fact the rotation along each complexified angular parameter is analytic on a fixed small disk, also at axis points by the Cartesian rotation formula. Cauchy bounds on its $a$-th derivative give $a! C^a$ times the larger norm. Since $|j|\le N$ and $s_0=o(N)$, the numerator then costs at most $(C N)^{s_0}$ by expansion. The denominator, a product of distances from a fixed integer to distinct other integers, is at least $\lfloor s_0/2\rfloor!\lceil s_0/2\rceil!$. The logarithm of the ratio is at most $s_0\log(C' N/s_0)=o(N)$, with cost one for the empty product.

The field
$$
                             W=Q(\mathcal R)U
$$
satisfies Helmholtz on the original exterior because $\mathcal R$ commutes with the Laplacian. By (B) and the exact annihilation of its exceptional modes, its supremum on a smaller collar is at most $C M e^{-a_1 m}$. Let $B$ bound $U$ on the enlarged fluid neighborhoods of the path and shell. Local interior estimates via the harmonic lift give fixed complex radii there, with analytic bounds $C B$. Thus $W$ is bounded there on slightly smaller neighborhoods by $C B e^{o(m)}$. This step requires only local balls, not a rotationally clear fluid region.

The four-dimensional propagation argument of §5 of the companion note yields
$$
             \sup_{\rm shell}|W|
               \le C (M e^{-a_1 m})^\tau(B e^{o(m)})^{1-\tau}
$$
for a fixed $\tau>0$. But the coefficient on the outer shell against $\overline{Y_{j_*}}$ is exactly that of $U$ by $Q(ij_*)=1$ and angular integration on those complete spheres. The regular incident coefficient has strictly positive distance to the outgoing span uniformly for the finite list of $j_*$ and compact frequency interval as proved there. Hence $1\le C M^\tau B^{1-\tau} e^{-a_2 m}$ for large $m$ with $a_2>0$. Both $M$ and $B$ are bounded by a constant times the indicated physical $L^2$ norm by local spherical continuation and interior estimates. Adjusting the constants for bounded $m$ proves (A).

This is an obstruction at fixed nonzero tilt and fixed positive clearances with a controlled true field. It does not exclude growing near fields in degenerating families, nor does it impose any global model on the shapes of other wall portions. Its tested incoming coefficient comes from the prescribed plane. An arbitrary mixed incident field can lose that entire angular coefficient, so this lower-bound step cannot be transferred without checking the illumination.
