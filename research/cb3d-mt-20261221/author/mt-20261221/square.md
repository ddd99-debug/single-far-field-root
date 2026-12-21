# A quadratic count on each of the specified oblique rays

We keep all the physical conventions of kelvin.md and the exact probes (L2)–(L3) of lattice.md. For clarity the word “quadratic” refers to **inverse physical distance**, not to the index $j$. The new construction will achieve at least $c'_m H_1^{2/3}$ actual pairs with index at most $H_1$ in each fixed direction of the question, for all sufficiently large $H_1$. All estimates used before choosing $r$ are uniform in sufficiently small $r$ and the size of the test list. Fix any $\lambda>1$ for the wall and $1<\lambda_0<\lambda$ for the faster auxiliary cutoffs.

## 1. The perturbed square lattice

Use the same notation as in lattice.md §1 but for each integer $i\ge i_0$ set
$$
 m_i=\begin{cases}
 \operatorname{ord}_2(i),&2^{\operatorname{ord}_2(i)}\le i^{1/4},\\
 0,&\text{otherwise}.
 \end{cases}
$$
For every fixed $m$, all sufficiently large $i$ with $\operatorname{ord}_2(i)=m$ still have that assignment. Use the progression $j_i=2^{m_i}(2l_i-1)$ as before but choose the index for which
$$
 w_i^-=(s_{m_i}\rho_i^-)^2
$$
is nearest to $i$ (smaller index for a tie). Put $w_i^+=(s_{m_i}\rho_i^+)^2$, $\rho_i=\rho_i^-$, $\Delta_i=\rho_i^+-\rho_i^-$. This time it matters that every $s_m=\sin(\pi/[12(m+1)])$ is positive. Uniformly,
$$
 |w_i^\pm-i|\le C r^3 i^{-1/4},\qquad
 \rho_i\asymp\sqrt i/s_{m_i},\qquad
 \Delta_i\asymp r^3/\rho_i^2.                                    \tag{S1}
$$
Indeed the ideal real index has size comparable to $(\sqrt i/(r s_{m_i}))^3$ and has a comparison index within $2^{m_i}$ on rounding in the progression. Compare to that index for the bound on $w_i^-$ by minimality, and use monotonicity to bound the selected index up to a fixed factor. Apply the mean value theorem twice, using $rD\le1$. The $w$ groups are disjoint, and so are the physical index pairs by the progression assignment. We choose the first integer $i_0$ large and then $r$ small, so all follow the prescribed finite prefix.

Counting $i\le c (r s_m H_1^{1/3})^2$ in each fixed progression proves the claimed lower count. Also $j_i\ge c i^{3/2}/r^3$, so the upper count even across the entire list is $O(H_1^{2/3})$. Thus on each fixed ray the squared lengths of the selected schedule sum to infinity by comparison to $\sum_{\operatorname{ord}_2(i)=m}1/i$, and across the entire list the powers $2+\epsilon$ are summable for every $\epsilon>0$. In particular the reciprocal index sum is finite. This is not the critical sector sum for any one of the specified oblique rays.

## 2. Coefficient estimates with the full Helmholtz corrections

Take a real finite test
$$
 q=q_{\rm pol}+\sum_{i,\pm} b_i^\pm Q_i^\pm .                     \tag{S2}
$$
Use the polynomial tests of kelvin.md §3, **enlarged through degree two**. Thus degrees $k=0,1,2$ are unrestricted. For higher $k$, $D_{k+1}$ is odd in $a$ and orthogonal on the hemisphere to the odd-in-$a$ harmonics invariant under swapping $a,u$. Put
$$
 T_y=1+|y|,\quad
 v_*(y)=(1+|y|)^{(B-3)/2}(|y_1|+T_y^{-1})^2e^{-\Psi(|y|)},\qquad
 \|q\|_*=\|v_*q\|_2 .
$$
Here $y=(y_1,y_2)$ is a point on the inverted real plane. For $\|q\|_*\le1$ we claim
$$
 |b_i^-+b_i^+|+|\Delta_i b_i^+|\le C e^{C_0\rho_i^2},\qquad
 |[u]q_{\rm pol}|+|[us]q_{\rm pol}|\le C.                         \tag{S3}
$$
In coefficient notation $(u,s)$ denote the two polynomial variables. The second bound is important because the Fourier test used later will annihilate all other allowed polynomial terms.

### 2.1. Boundary data of an auxiliary harmonic difference

Use an entire function $G(t,s)$ and form
$$
 W(t,x,s)=x\,\mathop{\rm avg}_{\omega\in S^2}
                     G(t+i x\omega_1,s+i x\omega_2).
$$
This is an auxiliary harmonic function by the spherical expansion of lattice.md §3.2 (which works for any entire function in two variables). It is antisymmetric under $a\leftrightarrow u$ with $\partial_x W(t,0,s)=G(t,s)$. We use functions with rapid decay on the entire quadrant $a,u\ge0$, that is $t\ge|x|$, including first derivatives. Extend
$$
              h(u,s)=W(u/\sqrt2,u/\sqrt2,s),\quad u\ge0,
$$
oddly in $u$. By quadrant uniqueness as in lattice.md, with the odd-in-$u$ Poisson integral of $h$,
$$
 \begin{split}
   \int h Q_\rho^0&=\tfrac12\rho^3G(c_m\rho,s_m\rho),\\
   \int h Q_\rho&=\tfrac12\rho^3
       \left[G(c_m\rho,s_m\rho)+
       \int_0^1 L_\rho(v') (v')^{-3}
                     G(c_m\rho/v',s_m\rho/v')\,dv'\right].         \tag{S4}
 \end{split}
$$
Here $Q_\rho$ denotes (L3) at fixed $m$. The second line uses the actual multiplier, with no approximation of the wave equation.

Such $h$ integrates to zero against the permitted polynomials except possibly their $u$ and $us$ coefficients. Even terms in $u$ give zero. The odd-in-$u$ part of a test harmonic in a constrained degree is odd in both variables $a,u$, and is antisymmetric under interchange: its symmetric part is exactly its orthogonal projection on the swap-invariant odd-in-$a$ harmonics, since the swap preserves inner products on this odd-odd subspace by extension to the sphere. Green's identity with this harmonic and $W$ on the quadrant gives zero boundary pairing. The polynomial vanishes on both faces and the two integrals of its normal derivatives against $W$ agree by the antisymmetries. Truncation at infinity is justified by rapid decay. This proves the assertion because the integral on the full plane is twice that on the positive side. This argument works for all rapidly decaying smooth harmonic differences antisymmetric in the quadrant, not just the entire spherical means.

### 2.2. A paired inverse in the $s^2$ coordinate

Use the entire product $B_*(w)$ of lattice.md §3.3 with the pairs $w_j^\pm$ from (S1) in place of $z_j^\pm$, and similarly $D_j(w)=(w-w_j^-)(w-w_j^+)$ and $B_{*,j}=B_*/D_j$. The same upper and lower bounds hold. In the product estimate replace the sum there by $C r^3\sum j^{-1/4}/|w-j|$ outside the disks. This is uniformly bounded by splitting at $|w|/2$ and $2|w|$, using a harmonic sum on comparable indices where the bound is $C |w|^{-1/4}\log(e+|w|)$ for large $|w|$. The product converges normally, and $B_*(w)$ is bounded by $C e^{2\pi|\Im w|}$. On $|w-j|\le1/4$, $B_{*,j}$ has upper and positive lower bounds.

Use large fixed real constants $A,B_1>0$ independent of the groups, and put
$$
 G(t,s)=e^{-t-A t^2-B_1s^2}
       B_*(s^2)\sum_{j\ge i_0}
              \frac{\alpha_j+\delta_j(s^2-w_j^-)}{D_j(s^2)} ,
 \qquad \|b\|_{\rm seq}=\sup_j j(|\alpha_j|+|\delta_j|).
$$
The symbol $b$ for the auxiliary sequence does not denote the coefficients in (S2). The entire product times the sum in variable $w$ is bounded by $C\|b\|_{\rm seq} e^{2\pi|\Im w|}$ as in (L10). On the spherical arguments in the quadrant the resulting exponent apart from $-t$ is at most
$$
  -A(t^2-x^2\omega_1^2)-B_1 s^2+B_1 x^2\omega_2^2+
                                       4\pi |s x\omega_2| .
$$
Since $t^2-x^2\omega_1^2\ge x^2\omega_2^2$, choosing $B_1>0$ fixed and $A>B_1+8\pi^2/B_1+1$ leaves at most $-B_1s^2/2$. The same decay with polynomial losses holds for derivatives by differentiating the Gaussians and using Cauchy in $w$ on disks of radius one. In particular $\|h/v_*\|_2\le C\|b\|_{\rm seq}$.

For group $i$ set $s=\sqrt w$ near $w=i$, $\rho=s/s_{m_i}$, $t=c_{m_i}\rho$. Divide the right side of (S4) by
$$
                    \tfrac12 \rho^3 e^{-t-At^2-B_1s^2}B_{*,i}(w).
$$
Report its value at $w_i^-$ and its divided difference between the two members with denominator $w_i^+-w_i^-$. The direct term yields $(\alpha_i,\delta_i)$. For $|w-i|\le1/4$ the normalized integral is holomorphic and bounded by
$$
 C r^2\rho_i^{-2}\|b\|_{\rm seq}
    \int_0^1 (v')^{-3/2}e^{-c\rho_i^2((v')^{-2}-1)}\,dv'
 \le C r^2 i^{-1}\|b\|_{\rm seq}.
$$
Indeed $\Re(At^2+B_1s^2)\ge c\rho_i^2$ and the extra exponential in the entire product is at most $e^{2\pi|\Im w|/(v')^2}$, which is absorbed with a constant and a decrease of $c$. The estimate on $L_\rho$ is as in (L8)–(L10). Cauchy controls the divided difference at the same cost. This proves invertibility in the indicated sequence norm by a Neumann series.

Prescribe the pair of pairings in (S4) to be $1,1$ or $0,\Delta_k$ at a selected group $k$ and to vanish elsewhere. On the target disk these values come from the analytic functions $1$ or $\sqrt w/s_{m_k}-\rho_k$. After the same normalization the sequence norm costs at most $C e^{C_0\rho_k^2}$ by the disk bounds and Cauchy, enlarging $C_0$ for the polynomial factors. Write $M$ for the sum of the two exceptional polynomial coefficient moduli in (S3). Integration of (S2) against these duals proves
$$
           |b_i^-+b_i^+|+|\Delta_i b_i^+|
                           \le C e^{C_0\rho_i^2}(1+M).            \tag{S5}
$$
The rate and constants can be taken independent of increasing the starting index $i_0$, since all product, separation and sequence estimates only used uniform upper bounds on the indicated sums and the perturbation sizes.

### 2.3. Removal of the two exceptional moments

Use two more means with
$$
 G(t,s)=e^{-t-A_0 t^2-B_1(s-s_0)^2},\qquad s_0=0,1 .
$$
Take $A_0$ sufficiently large after $C_0$ is fixed. The two $u$ moments coincide and are nonzero. Indeed after integrating in $s$ the translated Gaussian contributes a common nonzero factor, also on the complex shifts by contour translation. The remainder is a nonzero constant times
$$
   \frac12\int_{-1}^1\!\int_0^\infty
       t^2\exp[-(1+i b)t-A_0(1+i b)^2t^2]\,dt\,db
 = \left(\tfrac12\int_{-1}^1(1+i b)^{-3}db\right)
           \int_0^\infty t^2e^{-t-A_0t^2}\,dt .
$$
The parenthesis is $1/4$ and the rotation is valid up to angle $\pi/4$ by the linear decay. The $us$ moments differ by the common $u$ moment, so the matrix is invertible. Against each of these $h$, (S4) and its $\rho$ derivative are bounded by $C e^{-c A_0\rho^2}$ with $c>0$ independent of $A_0$, since $c_m\ge\cos(\pi/12)$. Differentiation under the integral costs just polynomial factors in $\rho/v'$ absorbed with a decrease of $c$. By (S5) the total $Q$ contribution is bounded by
$$
      C(1+M)\sum_{i\ge i_0} e^{-(c A_0-C_0)\rho_i^2}.
$$
Use the group combination
$(b_i^-+b_i^+)Q_i^-+(\Delta_i b_i^+)(Q_i^+-Q_i^-)/\Delta_i$
here and throughout. Choose $c A_0>C_0+1$, then increase $i_0$ so that the coefficient of $M$ after matrix inversion is less than $1/2$. As $\|h/v_*\|_2$ is finite, this proves (S3). The bounds are homogeneous in $\|q\|_*$ by the same calculation, giving uniqueness of representation even for a zero sum.

## 3. A uniform analytic estimate for a smoothed Fourier transform

Use Fourier phase $-i(ku+l s)$ and let $F(k,l)$ be the Fourier transform of the finite $Q$ sum in (S2). In formulas for complex $k$ extend the multiplier in (L11) with $D(k,l)=\sqrt{k^2+l^2}$ on the branch of positive real part (this symbol is local to the present argument). More precisely the multiplier before (L3) is
$$
 \rho^3\frac{D(k,l)-ik}{\sqrt2}
        \exp[-a_m\rho D(k,l)-i\rho(a_m k+s_m l)].                 \tag{S6}
$$
This is the result of the source derivative in the direction $e_x=(-1,1,0)/\sqrt2$. The continuation and differentiation in $\rho$ of (L3) are on regions of absolute convergence.

Fix a even nonnegative smooth cutoff $\chi$ supported on $[-1,1]$ of integral one, positive near zero, with
$$
        \|\chi^{(j)}\|_\infty
              \le C^{j+1}j!\log^{\lambda_0 j}(e+j).
$$
Use the convolution construction of kelvin.md §1 with the exponent $\lambda_0$. For real $L$, fixed real $y=(y_1,y_2)$, put
$$
 \mathcal A(z)=\int_{\mathbb R^2}\chi(b)\chi(d)
        e^{i(b y_1+d y_2)} F(z+b,L+d)\,db\,dd.                    \tag{S7}
$$
We will work in either of the two closed regions
$$
 \begin{array}{ll}
 \Re z\ge K_*,\quad\Im z\le0, &\text{all }L,\\
 \Im z\le0,\quad |z|\le |L|/2,\quad |L|\ge 4K_* .&
 \end{array}                                                       \tag{S8}
$$
Here $K_*$ is a sufficiently large fixed constant. Set $T=|z|+|L|$. Throughout these regions $D(z+b,L+d)$ has real part bounded below by a fixed positive constant, also in fixed small complex neighborhoods of the real $b,d$ square. Indeed for $k=X+iY$, $l=P+iQ$, $X>|Q|$ one has
$$
             \Re\sqrt{k^2+l^2}\ge \sqrt{X^2-Q^2}.
$$
To see this, $(\Re D)^2$ is the larger root of
$w^2-(X^2-Q^2+P^2-Y^2)w-(XY+PQ)^2=0$.
Substitution of $X^2-Q^2$ gives $-(XP+YQ)^2$. This proves the first region estimate and rules out the branch cut there. For the second use the dominance of $|l|$. With **real** $b,d$ one also has
$$
             \Re D(z+b,L+d)-\Im z\ge cT .
$$
Use $\Re D\ge|\Re(z+b)|$ when $L+d$ is real and, when $|L|\ge 3 |z|$ with $|L|$ large, use $\Re D\ge c |L|$. Thus the multiplier (S6), its $\rho$ derivative and the transformed (L3) using it are bounded by $C e^{-c T\rho}$. All such bounds hold for large fixed $K_*$ and $\rho\ge1$. The analytic continuations extend locally to open neighborhoods where strict decay persists.

The estimate that uses cancellation between the different radii is
$$
                |\mathcal A(z)|\le M_y
                     :=C(1+|y|)^C e^{\Psi(|y|)} .                 \tag{S9}
$$
Indeed on the quadrant $a,u>0$ take the harmonic function
$$
 V(a,u,s)=\int \chi(b)\chi(d)e^{i(b y_1+d y_2)}
      e^{-aD(z+b,L+d)-i(z+b)u-i(L+d)s}\,db\,dd.
$$
Use $W=V(a,u,s)-V(u,a,s)$ and its odd boundary extension $h$ as in §2. The same quadrant uniqueness argument of lattice.md §3.2 gives
$$
         \int h Q_\rho^0=\rho^3(\partial_x V)(\rho e_m)
$$
since $2\partial_x V=\partial_x W$ on the diagonal. Thus $\mathcal A$ is precisely the integral of $h$ against the $Q$ part, including (L3).

To bound the functional, write $\Phi_0(R)=R/\log^{\lambda_0}(e+R)$. On the first face $a=0,\ u>0$, $V$ is bounded by
$$
 C e^{-c\Phi_0(|u-y_1|)-c\Phi_0(|s-y_2|)} .
$$
On the other face, for $V(u,0,s)$ the bound is
$$
 C e^{-cu} e^{-c\Phi_0(|s-y_2|)} .
$$
In fact the factor $e^{-aD}$ is bounded by $e^{-ca}$ on the fixed complex neighborhoods of $b,d$. Multiplying the cutoffs by this factor preserves their derivative estimates with this exponential factor and enlarged constants by Cauchy and Leibniz. Integrate by parts in $b,d$, optimizing derivative orders as in (K1). This also proves rapid decay throughout the quadrant including first derivatives at fixed $z,L$, with the extra factors $D,k,l$ bounded for fixed parameters. The same arguments hold with $y$ complex at distance at most a fixed constant from the real plane, using the real parts in the spatial bounds and including bounded exponential factors in the cutoff. Subadditivity of $\Phi$, $\lambda_0<\lambda$ and polynomial losses from $1/v_*$ give $\|h/v_*\|_2\le M_y$ with enlarged constants. Pair with $q$ and subtract the two bounded exceptional polynomial moments as proved in §2. This proves (S9).

## 4. Removing the high-radius tail by a complex frequency estimate

The crude coefficient bound in (S3) grows faster than the individual exponential damping in (S6) at any fixed frequency. We will use analytic estimates for the **whole smoothed sum**, without attempting to bound the high-radius coefficients one by one after that damping.

In (S7) group each pair as at the end of §2. Denote its contribution by $a_i(z)$. The bounds (S3), (S6) and the mean value theorem imply
$$
          |a_i(z)|\le C\exp(C_0\rho_i^2-cT\rho_i).
$$
The constants are independent of $y$ real, and the same holds at bounded complex distance as above. Take $S=(1+|z|^2+L^2)^{1/2}$, and let $\vartheta$ be a smooth real function equal to zero up to 1 and one above 2. For sufficiently small fixed $\epsilon>0$ consider
$$
        \mathcal T(z)=\sum_i \vartheta(\rho_i/(\epsilon S))a_i(z).
$$
The potentially very large terms are all retained, so the estimates in (S8) give
$$
 |\mathcal T-\mathcal A|\le C e^{-cT},\qquad
 |\bar\partial_z\mathcal T|\le C e^{-cT^2},\qquad
 |\mathcal T|\le C M_y.                                          \tag{S10}
$$
Indeed for $\rho_i<2\epsilon S$ one absorbs $C_0\rho_i^2$ in $cT\rho_i$ and sums using $\rho_i\ge c\sqrt i$. The cutoff derivatives are supported where $\rho_i$ is also bounded below by $\epsilon S$, and the $a_i$ are holomorphic. Since the sum for each finite test is finite, $\mathcal T$ vanishes outside a bounded set that can depend on that test. The estimates do not depend on the radius of this set.

On the first region in (S8) put $\zeta=z-K_*$. Multiply $\mathcal T$ by $\exp(i d_0\zeta^2)$ with sufficiently small fixed $d_0>0$ (unrelated to the Taylor degree). The log modulus of this weight is $2d_0\Re\zeta(-\Im\zeta)$, zero on both edges and at most $d_0|\zeta|^2$. The $\bar\partial$ derivative of the product is therefore bounded by $C e^{-c' T^2}$. Extend just this derivative by zero to the plane, and convolve with $1/(\pi z)$. The Cauchy transform is continuous, bounded by a fixed constant by the local integrability of $1/|z|$ and the integrable majorant at infinity, and tends to zero at infinity. By the fundamental solution identity for $\bar\partial$ (integration by parts on punctured disks), subtracting this transform leaves a holomorphic function in the quadrant. The maximum principle on truncated quadrants and (S10) on the edges yield
$$
        |\mathcal T(z)|\le C M_y
                   \exp[-2d_0(\Re z-K_*)(-\Im z)].                \tag{S11}
$$

There is a corresponding estimate for $|\Re z|\ll |L|$ near the real axis when $|L|$ is large. On the lower half disk $|z|\le |L|/2$ take $h_0$ harmonic on the lower unit half disk with boundary values given by a smooth nonnegative nonzero bump on the arc strictly inside $\{\Re w>1/4,\ \Im w<-1/4\}$ and zero elsewhere. It can be obtained by odd extension of the data and disk Poisson integration. It has a smooth harmonic conjugate on the closed half disk. For $|w|\le1/2,\ \Im w\le0$ it is bounded below by $c(-\Im w)$: subtract the two reflected Poisson kernels on the bump, whose denominator product stays comparable to one there. Use the exponential holomorphic weight with log modulus $d_1 |L|^2 h_0(2z/|L|)$. On the arc where this is positive (S11) pays its cost for small $d_1>0$. On the rest of the boundary use (S10). Decrease $d_1$ also to preserve the Gaussian bound for the weighted $\bar\partial$ derivative. The same Cauchy transform argument gives
$$
        |\mathcal T(z)|\le C M_y e^{-c |L|(-\Im z)}
                                   \quad(|z|\le |L|/4,\ \Im z\le0).
$$

For the negative real side use conjugation of (S7) with $z\mapsto-\bar z$, $L\mapsto-L$, using real $q$, even cutoffs and real $y$ (conjugate $y$ as well in the optional complex version). All analytic expressions are the continuations from the real axis. Thus for $z=k-i d$, $0\le d\le1$, $k\in\mathbb R$, $T'=|k|+|L|$ sufficiently large,
$$
        |\mathcal A(k-i d)|\le C M_y e^{-cT' d}.                   \tag{S12}
$$
In fact if $|k|\ge |L|/8$ use (S11) or its reflection, and otherwise use the half disk. The small discarded portion of (S10) also satisfies this bound. The analytic branch used here is consistent across the strip pieces since $\Re\sqrt{(k-i d+b)^2+(L+d')^2}>0$ for the unit translations in the real frequency variables at such high frequencies. The half-disk argument is needed for (S12) to hold uniformly, including near $k=0$.

## 5. Return to a weighted analytic estimate on the inverted plane

Write $\psi(t)=\int\chi(b)e^{-ibt}\,db$ and, for fixed real $y$,
$$
              f_y(\xi)=q(\xi)\psi(\xi_1-y_1)\psi(\xi_2-y_2).
$$
For each finite test this is a Schwartz function. Its ordinary Fourier transform at $(k,L)$ equals $\mathcal A(k)$ at high frequencies, by (S7), evenness of $\chi$ and the fact that the polynomial part contributes only on the fixed unit square. Choose an even real smooth function $\gamma$ on the line equal to one on $[-1,1]$ and zero outside $[-2,2]$, with the same derivative bounds as $\chi$, by convolution. Use the square Fourier cutoff $\Gamma(\xi)=\gamma(\xi_1)\gamma(\xi_2)$ and at scale $S_0$ set $\Gamma_{S_0}(\xi)=\Gamma(\xi/S_0)$. The differences $\Gamma_{2S_0}-\Gamma_{S_0}$ are supported where $S_0\le\max(|k|,|L|)\le4S_0$.

We first prove that for $S_0\ge C_* T_y$ and real or complex $w$ with $|w|\le c_*$ the inverse transform of such a difference times $\widehat f_y$, at $y+w$, has modulus at most
$$
                       C M_y e^{-c S_0}.                          \tag{S13}
$$
Here $C_*$ is large enough and $c_*$ small enough. For fixed real $L$ deform only the $k$ integral from the real axis to $\Im z=-1$. In the frequency multiplier difference replace its $k$ dependence $g(k)$ by the Taylor polynomial
$$
                 \widetilde g(k-i d)=
                 \sum_{j=0}^{J}\frac{(-i d)^j}{j!}g^{(j)}(k),
                      \qquad J=\lfloor S_0\rfloor .
$$
This extension has the same projected real support. It is bounded uniformly and $|\bar\partial\widetilde g|\le C e^{-C' S_0}$ for any fixed $C'$ at sufficiently large $S_0$, because only the last differentiated term remains and the derivative bound gives a polynomial factor times
$(C\log^{\lambda_0}(e+J)/S_0)^J$.
All terms in the real square surrounding zero where (S12) would not be valid vanish identically. Thus the deformation by Green's formula uses only the holomorphic continuation on the support, with no branch crossing. The factor $e^{i z(y_1+w_1)+iL(y_2+w_2)}$ costs at most $e^{d(|y|+c_*)+8c_* S_0}$. On the lower line (S12) pays this by choice of $C_*,c_*$. In the area error use also the $\bar\partial$ bound just proved. Integration over the support and absorption of polynomial factors prove (S13).


Set $S_0=C_* T_y$. Sum (S13) over its dyadic enlargements. These entire frequency shells give a normally convergent high part on $|w|\le c_*$, agreeing on real points with the actual high part of $f_y$. On $|w|\le c_*/S_0$ the inverse kernel of the remaining $\Gamma_{S_0}$ is bounded by
$$
      C S_0^2\exp[-c\Phi_0(S_0|y-\xi|)]
$$
at $y+w-\xi$, by the derivative estimates or the sinc product proof of (K1). Since $\psi(0)=1$, we can divide by both $\psi$ factors near $y$. This gives analytic control of $q$ there. In fact
$$
    \sup_{|w|\le c_*/S_0} v_*(y)|q(y+w)|
       \le C\int K(y,\xi) v_*(\xi)|q(\xi)|\,d\xi+C e^{-c S_0},
 \qquad
    K(y,\xi)=T_y^2 (1+T_y|y-\xi|)^{-8}.                           \tag{S14}
$$
Indeed $v_*(y)/v_*(\xi)\le C(1+T_y|y-\xi|)^C e^{\Phi(|y-\xi|)}$ by the zero-line factors and subadditivity. The latter cost is absorbed by the faster $\Phi_0$ decay. In the high part $M_y v_*(y)$ is only polynomial by (S9). This proves (S14) after enlarging constants. In particular the left side is at most $C T_y$ by Cauchy–Schwarz.

As in (K1) the mass near the zero line is uniformly small. For precision put $E_\delta=\{|y_1|\le\delta/T_y\}$. One has $\sup_y\int K(y,\xi)d\xi<\infty$ and
$$
                \sup_\xi\int_{E_\delta} K(y,\xi)\,dy\le C\delta .
$$
On $|y-\xi|\le T_\xi/2$ the scales are comparable and this follows by integrating the rescaled kernel on the strip. On the complement $|y-\xi|\ge1/2$, bound $K$ by $C(1+|y-\xi|)^{-8}$ and the width by $2\delta$. Squaring (S14) by weighted Cauchy–Schwarz and integrating gives $\int_{E_\delta} v_*^2 |q|^2\le C\delta$, also for the exponentially small error. Outside this strip $v_*\le C_\delta W$ where $W^2=y_1^4 |y|^{B-3}e^{-2\Psi(|y|)}$ is the original weight (not the auxiliary harmonic function). Choosing a fixed sufficiently small $\delta$ proves, by homogeneity,
$$
 \|q\|_*\asymp\|q\|_{\mathcal H},\qquad
  \sup_{|w|\le c/T_y}|q(y+w)|\le C T_y v_*(y)^{-1}\|q\|_{\mathcal H}.
                                                                  \tag{S15}
$$
This estimate has no dependence on the number of point pairs.

## 6. Returning to the actual displaced physical wall

We give the details that change in (K1)–(K13). Close the space (S2) in the original $\mathcal H$ norm. Evaluation and differentiation on compact sets follow from (S15) by normal convergence. On the real plane every fixed derivative of an element of the unit ball is bounded by a fixed polynomial in $1+|y|$ times $e^{\Psi(|y|)}$. At zero the homogeneous coefficients on the unit disk have bounds $C C_1^j$ from a **small** fixed complex disk. This suffices for (K6), since there $r/S$ is arbitrarily small, including the gain for a fixed number of deleted homogeneous degrees. The physical probes are (L2) and the multipoles (K2), and the expansion and analytic continuation in §4 of lattice.md apply with the following adjusted estimates.

In the proof of (K4), write $\xi=y$, $R=|\xi|$, and suppress a unit test norm. Use the ordinary homogeneous expansion for $R$ smaller than a fixed small number $b_0>0$ inside the disk of convergence from (S15). There the correction is $O((r/R)^2)$ as before. For $R\ge b_0$, split the dilation integral in the proof of (K4) at $t=b_0/(4R)$ and $t=1/2$, taking $b_0$ sufficiently small. On the first part the Taylor tail from degree $j$ costs $(C tR)^j$ with a fixed extra factor. On the next part the removed terms after multiplication by $t^{-j}$ cost $C^j(1+R)^j$, and the value term costs $C^j(1+R)^{j+C} e^{\Psi(R/2)}$. On the final part $1/2\le t\le1$, use
$$
       v_*(\xi)/v_*(t\xi)\le C,\qquad
       \|v_*(\cdot)q(t\,\cdot)\|_2\le C\|q\|_* .
$$
Both follow by monotonicity of $\Psi$ and comparison of the polynomial factors, then the change of variables. Thus the value term there after multiplication by $t^{-j}$ costs $C2^j$ in the star norm. The removed terms and directly omitted lower degrees in (K2) have the same polynomial costs as above. After multiplication by $(r/R)^{2j}/(2^j j!)$ the high-radius pieces are summable at cost $C r^2$ in the star norm, by the gap $\Psi(R)-\Psi(R/2)$ and $R\ge b_0$. Consequently (K4) holds with $v_*$ replacing $v$ and the same power $r^{2\beta_{\rm cut}}$ for $S=r^{\beta_{\rm cut}}$.

For complex arguments near $\xi$ of radius $c\min(R,(1+R)^{-1})$, the same formulas give pointwise bounds by $C(1+R)^C e^{\Psi(R)}$ for the entire corrected sum of (K3) on $r/S\le R$ in this local continuation. Indeed (S15) applies at $t\xi$ as well, with the perturbed argument multiplied by $t$. The bilinear radial square remains comparable in modulus to $R^2$. The earlier bounds on the three intervals hold with additional constants to power $j$ and with the final value term estimated by (S15). The small-$R$ Taylor calculation can be used on a slightly smaller fixed disk if needed. Thus (K5) and its derivative estimate hold with
$$
  V(\xi)\text{ replaced by }C(1+R)^C e^{\Psi(R)},\qquad
             \delta_Y=c\, r/[R(1+R)^2].
$$
Indeed the change of the inverted variable on the associated tangential disks has precisely the preceding size, and the Cauchy recurrence in $a$ is unchanged. These continuations agree with the actual tests by the exterior series and real analytic uniqueness, as established in lattice.md. No entire-function estimate independent of the real base point is used.

Use the same $X_0$ family of §4 of kelvin.md, now prescribing at the finite start also the zero real quadratic pressure coefficients. Take all prescribed moment equations through $d_0$ there, with compatible higher coefficients through this finite order still free. Add one independent complex finite observation at the central point $P+(D+1)^{-1}e_z$, with target $\partial_x U_A=1$. This point is different from every prescribed tilted point and lies in the protected chart. Its independence is exactly the finite observation result of illumination.md. Include it among the auxiliary parameters for the final Brouwer step. This makes the failure on the central ray explicit.

For (K7) retain **all** polynomial tests through $n=3$. The target remains the degree-two regular solution with leading polynomial $au$. On the enlarged space define the physical reading for a pole by (L2) and the cutoff Green identity in lattice.md §5, namely $r\,\partial_x\Re U(P+r Z_d)$. The target is zero on every pole. For any finite combination the homogeneous Taylor tests through any order are allowed because of the harmonic pairing argument of lattice.md §5. The center estimate after finite low subtraction is therefore valid with no extra finite point constraints in the pre-calibration.

Apply (K9) with the new closed test space. It is still analytic off $P$ and smooth everywhere, with (K0), all the stated $C^j$ displacement costs and the same physical $L^1$ cost. The derivative estimates from (S15) give only polynomial losses against the remaining exponential. In particular $|a_p(Y)|<\delta_Y/2$ uniformly for $0<|Y|\le S$ for small $r$: at large $R$ the height is $O(r^m)$ times a fixed polynomial times $e^{-\Psi}$ plus the Gaussian term, while at $R\le1$ the displacement has the high-order zero in (K9). The shell estimate, including its Lipschitz version, and (K11)–(K13) follow unchanged in order. The quadratic error from (K5) now costs extra powers of $1+R$, harmless as the integrand has at least one remaining $e^{-\Psi}$ and the same small-radius behavior. The Gaussian replacements absorb the new polynomial losses too.

Let $\mathcal P_0$ now be all real polynomials through degree two and $\mathcal P_1$ its weighted orthogonal complement in the enlarged space. On the exact low graph, the true wall factor in (K13) satisfies
$$
 Q_p(Y)=Y_1+O(|Y|^3),\qquad
 |Q_p-Q_{p'}|\le C r^{m-J}|Y|^3\|p-p'\|_{\mathcal H}.
$$
Indeed the true pressure through degree two is exactly $u$ in its real part by the regular harmonic resolution and the flat wall jet. Use $C^3$ pressure bounds here, choosing the fixed order $J$ before $m$ to cover this one additional derivative and the corresponding pullback estimates. Thus the cost in (K13) of replacing $Q_p/r$ by $\xi_1/R^2$ is Lipschitz $O(r^2)$, because
$$
        r^2 |\xi_1|^3 R^{B-4} e^{-2\Psi(R)}\le C r^2 v_*^2 .
$$
For $R\ge1$ the quotient after removing $r^2$ is bounded by $C/(R(|\xi_1|+(1+R)^{-1}))$; for $R\le1$ use $B\ge8$. This is the reason to keep the extra low degree. For low tests on the whole input ball the off-constraint perturbation still costs $O(r^{m-J-1})$ by the preserved exponential, since the low tests are polynomials of fixed degree at most two. Equations (K4), (S15) and $W\le v_*$ for the weight give the remaining leading inner product and small Lipschitz errors as in kelvin.md. The two contractions and the auxiliary finite-dimensional calibration therefore work with this one changed low subspace. For continuity on the low graph use the same proof with the continuous $C^3$ pressure remainder and the new domination displayed above.

The result is one legal material for each fixed finite initial prescription with the whole pressure and spectral conditions, (9), (K0), the finite complex prefix, the prescribed nonzero central derivative and **both** exact real readings zero at every selected pair in §1. It retains the strict failed reflected wall test, so there is no equality of complex far fields. There is no assertion of a common family for growing initial prescriptions. The inverse-frequency estimate used the tilted component $s_m\ne0$ in the choice of pairs, and does not justify making the divergent second-power count on the central ray.
