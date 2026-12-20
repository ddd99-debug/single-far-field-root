# Cubic coupling at the first angular curvature of a parabolic crossing

Author derivation in the local parabolic model. The [transformed product estimates](pressure-parabolic-products.md) will be used with a different choice of **free harmonic additions** in the second phase. This permits the first even graph coefficient itself, at degree two, to be nonzero at fixed amplitude with nonconstant angular profile. The PDE solutions below are local and their two complete graph equations are solved formally. There is no outgoing exterior realization in this result.

## 1. Prescription and theorem

Keep the signed coordinates, angular gauge, $T_n$ and model phases $H^{(1)},H^{(5)}$ in [parabolic.md](parabolic.md). Let $K\ge2$ be even, $g=K-1$, and $f$ any real even trigonometric polynomial in $\varphi$ of degree at most $n_*$, where $n_*\ge1$. Use
\[
             z=t^{-1}\mathscr T^{-1}(Pb),\qquad
             b=\mathscr T(tz)/P,\qquad z_{\rm even}=t^K f(\varphi)
\]
with $z_{\rm even}$ referring to powers of $t$. The coefficients through order $K-1$ vanish. Thus $b_K=f$ and higher even coefficients of the original graph are outputs. In particular $K=2$, $f=\eta\cos\varphi$ with any fixed $\eta\ne0$ gives a quadratic displacement with nonconstant angular curvature. Both signed graphs are used, with the same $b$ under interchange.

**Claim.** With the harmonic coupling below, the two exact nonlinear formal trace equations (140) have unique formal solutions in the indicated free coordinates. All graph and field-trace coefficients at index $k$ have angular support
$|n|\le n_*(k-1)/g$ and Fourier $\ell^1$ norms at most
\[
                         C^k(k!)^{1/g}.                              \tag{PC1}
\]
Here field-trace index $k$ means degree $k+a$ prior to the direct transforms on phase $a$. The same estimate up to an exponential factor bounds the full homogeneous harmonic polynomials at that degree, including their zero-trace parts. Truncation at $N\ge K$ produces actual local Helmholtz solutions with the exact fixed leading graph displacement, bounded on a transverse bidisk of radius $c N^{-1/g}$ and a small angular strip independent of $N$. The residuals of both phases on both moved walls are $O(e^{-c'N})$ on the one-quarter radius. Constants may depend on the prescription. In particular this gives $C^k k!$ and radius $c/N$ for angular quadratic curvature. It does not assert convergence of the formal series. Section 7 first removes the finite Fourier support by a coarser argument. Section 8 restores the same coefficient and radius estimates for every even analytic angular profile, including $c/N$ at $K=2$. Section 9 also permits direct prescription of the entire even part of the physical graph with exponent $1/\min(K-1,2)$.

## 2. Harmonic coordinates and the cubic identity

Put $\xi=u+i v$ and $F_0=-i\xi^2/2$. Then
\[
       \Re F_0=uv,\qquad
       \Re(-4 F_0^3/3)=u^5v+uv^5-(10/3)u^3v^3 .
\]
These are the leading homogeneous harmonics of the two model phases. Their next possible total degrees are four and eight, respectively. Indeed in harmonic coordinates the models are products of the free odd series for $p_\lambda$ as in §3 of parabolic.md. Their degrees are even, and the direct transforms have no shift of one. In particular there is no term of degree seven in $H^{(5)}$.

All harmonic expressions below are formal in $u,v$ with real even angular coefficients for their real and imaginary parts. The real and imaginary parts refer to coefficientwise real variables and are taken before any complex continuation. Define
\[
       C_j(\xi)=e^{-ij\pi/4}\xi^j/\cos(j\pi/4),
                       \qquad j\not\equiv2\pmod4 .
\]
Take
\[
 \begin{split}
   F&=F_0+F_h,\qquad
        F_h=\sum_{k\ge K,\ k\not\equiv1\ (4)}h_k(\varphi) C_{k+1}(\xi),\\
   H_w&=\sum_{k\ge K+2,\ k\not\equiv1\ (4)} w_k(\varphi)\Re C_{k+5}(\xi),\\
   A_h&=\Re F_h,\qquad
   B_h=\Re\left[-\tfrac43(F^3-F_0^3)\right].
 \end{split}
\]
The functions $h_k,w_k$ at missing indices are set to zero. The symmetric harmonic polynomial $B_h$ may have components whose traces on the original axes vanish. They are retained as specified by this formula. The linear part is $\Re(\xi^4 F_h)$, since $-4F_0^2=\xi^4$. Its trace is exactly $t^4 A_h(0,t)$ on the axis. The quadratic and cubic parts involve products of two or three coefficients of $F_h$.

Write $\mathscr D$ for applying $T_n$ to both transverse variables on each resulting angular frequency. The two full gauged formal fields are
\[
           U_1=H^{(1)}+\mathscr D A_h,\qquad
           U_5=H^{(5)}+\mathscr D(B_h+H_w).                           \tag{PC2}
\]
They solve the gauged equations formally by the harmonic intertwining. Under $u\leftrightarrow v$ the variable $\xi$ becomes $i\bar\xi$, and $F_0,C_j$ become their complex conjugates. Hence both phases are symmetric, and the second wall equation follows from the first. The leading components are unchanged.

Put
\[
          E_a=t^{-a}\mathscr T^{-1} U_a(b(t,\varphi),t,\varphi)
                 \qquad (a=1,5).
\]
We will separate the contributions of lowest shifts in these formal series. Define
\[
   E_1^0=t^{-1}\Re F(z,t),\qquad
   E_5^0=t^{-5}\{\Re(-4F^3/3)+H_w\}(z,t),
\]
where the suppressed arguments include $\varphi$, and the polynomial arguments are $u=z(t,\varphi)$ and $v=t$. This is **only** a bookkeeping operation in the transformed variable. Evaluation in $E_a$ still uses the physical graph $b$. The terms in $E_a^0$ are obtained by using the leading part of each model, the identity part of all transforms, and the leading multiplier $t/P=1+O(t^2)$ in the graph expansion. Thus their difference from $E_a$ has at least two extra degrees as detailed below.

The exact real cubic identity gives
\[
        E_5^0=G E_1^0+t^{-5}H_w(z,t),\qquad
        G=-\frac4{3t^4}\big((\Re F)^2-3(\Im F)^2\big)(z,t).          \tag{PC3}
\]
Since $z=O(t^2)$ and $F_h$ starts at degree three or higher, $F(z,t)=it^2/2+O(t^3)$, so $G=1+O(t)$ is a well-defined formal series. Write $R_a=E_a-E_a^0$. Our two equations are exactly
\[
          0=E_1^0+R_1,\qquad
          0=t^{-5}H_w(z,t)+R_5-G R_1 .                              \tag{PC4}
\]
Multiplying the first equation by $G$ and adding back recovers $E_5=0$. The cancellation in (PC3) removes an entire class of products which otherwise enter the two-degree look-ahead at too low a degree when $K=2$.

## 3. Strictly lower-order dependencies

Assign weight $p=k-1$ to each of $h_k,z_k$, and $p=k-3$ to $w_k$. All weights start at $g=K-1\ge1$. A row at index $j$ has weight $j-1$ in the first equation and $j-3$ in the second. For any monomial with $m$ unknown children of weights $p_i$ put $D=p-\sum p_i$. The following verification shows that every nonlinear product in (PC4) has at least two children and $D\ge0$.

First, the complete linear part is
\[
               h+z,\qquad w+(\mathcal R-I)z ,
           \qquad \mathcal R_n z=t^{-5}(Q/P)(A_n)(tz)
\]
in the notation of §2 of pressure-parabolic-products.md, where $A_n=T_n^{-1}tT_n$. Indeed the correction on its own unmoved axis is recovered exactly in harmonic coordinates by the postcomposition inverse. The linear terms of the first model and the leading first model give the identical row $z$ by the definition of $b$; hence $R_1$ has no linear term. The difference of the second model linear terms is $(\mathcal R-I)z$ starting at shift two. The axis contribution of **every** correction cancels in $R_a$, including the pure products from $B_h(0,t)$. No unknown from those products is lost in (PC4), since (PC3) already accounted for their complete zero-shift expression.

Here are the product weights. The extra shift $d$ includes powers added by the transforms in both variables, the graph factors $t/P$ and the final inverse. Each such addition is either zero or at least two.

* In $E_1^0$, a correction monomial with one $h_k$ and $r\ge1$ graph children of indices $\ell_\alpha$ has index $j=k+\sum(\ell_\alpha-1)$. Its loss is zero. In $R_1$ the corresponding corrections have $d\ge2$ and loss $d$ in the first equation. A nonlinear model monomial $u^r v^{k+1-r}$ has $r\ge3$, $k\ge3$ after removal of the linear term, and gives loss $k-1+d\ge2$. Thus every product in $R_1$ has at least two **spare** powers in the first-row weight.
* For $t^{-5}H_w(z,t)$ beyond its axis contribution the loss is zero with one $w_k$ and $r\ge1$ graph children. The corresponding terms in $R_5$ have loss $d\ge2$.
* A homogeneous term in $B_h$ with $b'$ copies of $F_h$, $1\le b'\le3$, has degree $6+\sum_{\rm h}p_i$. In $R_5$ it must have $r\ge1$ graph children because the unmoved-axis contribution cancels exactly. Moreover $d\ge2$ since the entire shift-zero term was subtracted in $E_5^0$. The final index is $j=1+\sum_{\rm h}p_i+\sum_{\rm graph}p_i+d$, so the loss in the second equation is $d-2\ge0$.
* A nonlinear second-model term with powers $u^r v^{k+5-r}$ has $r\ge3$ and gives loss $k-3+d$. Either $k=1$ with $d\ge2$ after subtraction of the leading term, or $k\ge3$ by absence of degree seven. Thus this loss is nonnegative too.
* In $G$ a term with $b'$ factors of $F_h$ or their conjugates and $2-b'$ leading factors has total polynomial degree $4+\sum_{\rm h}p_i$ prior to graph substitution. Each substituted power of $u$ replaces one degree by $\ell_\alpha$, gaining exactly the graph weight. Division by $t^4$ shows its contribution to the index is the sum of all its input weights. Thus $G R_1$ introduces no loss except that the second equation uses weight $j-3$ instead of $j-1$. The two spare powers in $R_1$ pay for this.

To solve at weight $p\ge g$, put $k=p+1$. If $k$ is even, $z_k$ is prescribed. If $k\equiv1\pmod4$, the first row at $k$ has no $h_k$ and determines $z_k$. If $k\equiv3\pmod4$, the second row at $j=k+2$ has no $w_j$ and determines $z_k$ by (135), valid already at $k=3,j=5$. Each other linear term there involves a strictly lower weight. In the nonmissing rows then determine $h_k$ and $w_{k+2}$. These two steps only require the current $z_k$ and lower weights. There is no equation below the start with a nonzero contribution: the first linear row starts at index $K$, the second at $K+2$, and all products have weight at least $2g$. This proves formal existence and uniqueness in the coordinates specified. Frequencies add under multiplication and each leaf is a prescribed coefficient of weight $g$ with $|n|\le n_*$. Hence a coefficient of weight $p$ has $|n|\le n_*p/g$.

## 4. Bounding the products after cubic coupling

We prove that the multiplier of each nonlinear node, before the child coefficient norms and after summing internal transform choices, is bounded by
\[
          C_\epsilon^{D+m+1} e^{\epsilon s} p^{m-1},
      \qquad s=\sum_i p_i-\max_i p_i, \qquad \epsilon>0 .             \tag{PC5}
\]
Here $m$ is the number of children, including all individual copies of $h_k,w_k,z_k$ in that node. Constants can depend on $n_*$. We spell out the points where this prescription differs from (PP5).

For a homogeneous correction having $r\ge1$ graph factors and $b'\ge1$ field factors, its degree before the direct transforms is $k+a$ with either $k$ the single field index or $k=1+\sum_{\rm h}p_i$ in the cubic terms. The absolute coefficient of $u^i v^{k+a-i}$ before transformation is at most $C\binom{k+a}{i}$. Indeed products of up to three normalized complex powers remain a single power of $\xi$ times a scalar of bounded modulus before taking the real part. Consequently the initial $u$ coefficient with $i\le r$ and the direct $u$ shift to $r$ cost $C^{r+1} p^r$ in total. This uses $k\le p+3$ and $|n_h|\le C p$ at the combined frequency of the field factors, with the disk estimate of §2 of parabolic.md. In the untransformed expressions the same bound follows directly with $i=r$. Here $r\le m-1$. For a model monomial the raw coefficient is instead bounded by $C^{k+1}$ with $k\le D+3$ before grouping with $G$ (or $k\le D+3$ after that grouping). No power of $p$ is needed for its graph factors.

For terms with transforms, after accounting for the $u$ shift there is at most one combined field factor $T_{n_h} t^{k+a-i}$, or a bare $t^{k+a-r}$ for a model. There are $r$ graph factors $T_{n_\alpha} t^{\ell_\alpha+1}$ and the multiplier $P^{-r}$. Select the largest-weight child. If it is one of multiple field children, select the **entire** combined field factor. Otherwise use the selected graph factor. Let $T_\nu t^M$ denote this selection and $n$ the output frequency. Then $|n-\nu|\le C s$ in either case. Peeling off the selected factor, the others have the form $t^q G_1(t)$ with $q\ge0$. Indeed:
 
* Every graph power is at least three. If a field is selected, the remaining graph powers pay for $t^{-r}$ in $P^{-r}$.
* If a graph is selected and $r\ge2$, $3(r-1)-r\ge1$. If $r=1$, there is a correction with remaining power at least $k+a-1\ge2$. A model term has $r\ge3$.

The exponent $q$ is bounded by $C(s+m+D+1)$ since a remaining combined correction has degree at most the sum of the remaining field weights plus eight, and a bare model has $k\le D+3$. On a small fixed disk of radius $R$, $G_1$ has bound $C^{m+1}e^{CRs}$ by dividing each remaining transformed monomial by its initial power and using the segment bounds of §2 of pressure-parabolic-linear.md, together with $(t/P)^r$. Apply (PP4) with $|n-\nu|\le C s$ and small enough exponential constant. Its condition $|\nu|\le C_0(M+1)$ holds for a selected graph and for a selected combined field with $M\ge k/2$. If the combined field is selected with $M<k/2$, one has $r\ge i>k/2$, so $|\nu|\le C r$ and the direct and inverse fixed-disk estimates alone suffice, just as in §4 of pressure-parabolic-products.md. Since $d\le D+2$, all these costs have the form in (PC5). Sum over the at most $r+1$ initial $u$ exponents. The transformations and the final inverse are estimated together; estimating the two independently at each degree could introduce additional factorials.

It remains to handle a whole node from $G R_1$. Treat its $R_1$ block by the preceding estimates. Its first-row output weight is at most $p+2\le3p$, so it costs at most $C^{m+1}p^{m_1-1}$ in the polynomial part for $m_1$ children there. Its loss in that estimate is $D+2$ and its secondary weight sum is at most $s$ because removing a largest weight in a subset leaves at most the sum after removing a largest weight in the whole set. In the $G$ block a term with $r'$ graph factors has coefficient bounded by $C^{r'+1} p^{r'}$ by the binomial estimate on the product of two complex powers or their conjugates, with total degree bounded by $p+4$. Here $r'$ does not exceed the number of children in that block, so $m_1-1+r'\le m-1$. This proves (PC5) for the whole grouped node. Choices of the two blocks, phase signs and at most three field positions have at most exponential count in $m$. The internal shift or model degree at fixed loss has at most $C^{D+m+1}$ possibilities by the formulas in §3. All angular convolutions are controlled by the product of the Fourier $\ell^1$ norms, with no frequency count.

## 5. Summation and local truncation

Use (PP6) with $g=K-1\ge1$. Its elementary factorial proof also covers $g=1$. Indeed remove $g$ from each child except a largest one. The falling factorial gives a power $p^{D+g(m-1)}$ at exponential cost in $D+m$, and the multinomial on the remaining parts is at least $2^{s-g(m-1)}$ because they are successively adjoined to a larger part. The removed factorials cost at most $C_g^m \exp((\log2)s/2)$. Thus the quotient bounds the factor in (PC5) after taking the $1/g$ power and choosing $\epsilon<(\log2)/(2g)$. Normalization by $(p!)^{1/g}$ leaves each nonlinear multiplier bounded by $C^{D+m+1}$. The linear shifts cost $C^{D+1}$ by (PA6) since $|n|\le C j$, and (135) has a fixed positive lower bound.

Every product has at least two children and nonnegative loss. A linear step of zero loss goes from $h_k$ or $w_{k+2}$ to $z_k$ and cannot repeat consecutively. The only nonzero leaves are at weight $g$. As in §5 of pressure-parabolic-products.md there are $O(p)$ vertices with total nonnegative loss at most $p$, ordered trees and losses have exponential count by parentheses and weak compositions, and the estimates sum to $C^p$ after normalization. This proves (PC1) for $h,w,z$. The physical $b$ follows by one application of $\mathscr T(tz)/P$, at exponential cost by the fixed-disk bounds. The full homogeneous harmonics in (PC2) obey (PC1) too: in $B_h$ the individual field weights sum to $k-1$, their product of factorials is bounded by $(k-1)!$, and the binomial coefficients of the resulting homogeneous polynomial contribute at most an exponential in $k$. The remaining terms are linear. This also proves the stated frequency bound.

For the truncation retain $b_k$ through $N$, and retain the correction polynomials in (PC2) through their **output** indices $k\le N$ before applying both direct transforms exactly. Use the exact base phases and divide by $\sqrt\rho$ after gauging back. The resulting fields solve the local three-dimensional Helmholtz equation exactly. The bound $(k!)^{1/g}N^{-k/g}\le1$, the support bound, and the fixed-disk operator estimates make all sums geometric after selecting $c$ small on the stated disks and angular strip. Keeping $K$ powers in the graph costs only the additional factor $k^{K/g}$, so the graph is $O(|t|^K)$. The first omitted graph index or harmonic index cannot affect the trace through degree $N+a$ on phase $a$, by the degree formulas with nonnegative shifts. On the one-quarter disks the uniform bounds and vanishing Taylor coefficients then imply exponentially small residuals. Both walls are covered by symmetry.

The cubic identity is used in the formal transformed equations. Cubing a true physical Helmholtz field would not solve the linear PDE. Here only the harmonic-coordinate polynomial before the two direct transforms is cubed in a specified combination. No physical matching, global boundary closure, or convergence on a fixed collar follows from (PC1).

## 6. Resolving the first nonlinear collision explicitly

Set $K=2$. The first collision tests both the angular product and the shift of three degrees. The result is
\[
                        b_3=2f^2-D^{-1}E f .                         \tag{PC6}
\]
No commutation of an angular multiplier with $f$ is needed. Write
\[
          V=v_0+L^{-1}\partial_\varphi^2,\qquad
          D=\frac{2v_0}{21}I-\frac{2}{45} V,\qquad
          B_f=v_0 f/6-(Vf)/10 .
\]
Here the multiplier $E$ has eigenvalue $E_n=V_0'(0)/21-V_n'(0)/45$ at angular frequency $n$, with the derivatives taken in the original signed coordinate. The diagonal $D$ is positive on every frequency, by (135). The first row gives $h_2=-f$. The shift two of $\mathcal R-I$ is $D$ both on $z_2$ and on $z_3$ because the inverse shift-two denominators in (138) coincide for the adjacent input powers three and four, and likewise for seven and eight. Consequently $w_4=-Df$ from the second row. Also $b_3=z_3$ and the contribution of $z_2=f$ to $b_4$ is $B_f$, by applying the direct transform to $t^3f$ and dividing by $P$.

At $j=5$ of the second row the linear term is $Dz_3+Ef$, since the order-five $w$ index is missing. To check the second summand, the inverse shift-three coefficient from (137) on an odd input power $m$ is
\[
    \ell_{m,3}=\frac{V_n'(0)\sum_{j'=0}^{(m-1)/2}(m-2j'+1)}
                        {(m+1)(m+2)(m+3)}
               =\frac{V_n'(0)}{4(m+2)} .
\]
The direct shift-three coefficient is its negative since shift one vanishes. Thus $[t^7](Q/P)=V_0'(0)(1/12-1/28)=V_0'(0)/21$ by the direct orders on $t$ and $t^5$. The reduced shift three at $z_2$ is therefore $V_0'(0)/21+\ell_{7,3}-\ell_{3,3}=E_n$. Dropping this lower-index term would lose the entire linear response to the prescribed curvature.

The zero-shift nonlinear term from $H_w$ at $j=5$ is $9w_4 f$ by the degree-nine harmonic polynomial. In $R_5-GR_1$ at that index the nonlinear terms use $h_2$, one graph factor and two extra degrees. Nonlinear model terms have $r\ge3$ and first enter these remainders at $j\ge6$. The constant of $G$ suffices since $R_1$ starts at $j=5$. For a harmonic of degree $m=a+2$ with $a=1,5$ the $uv^{m-1}$ coefficient is $-m h_2$. There are three shift-two contributions: the graph factor $B_f$, the direct transform on the even power $m-1$, and the inverse at the combined frequency on the even power $m+1$. Their sum in phase $a$ is
\[
       -m\left(h_2 B_f-\frac{(Vh_2)f}{2m}
                          +\frac{V(h_2 f)}{2(m+2)}\right).
\]
With $h_2=-f$ the difference between $m=7$ and $m=3$ is $4f B_f+(4/45)V(f^2)$. Hence the **quadratic** forcing is
\[
         9w_4f+4 f B_f+(4/45)V(f^2)
                    =-2D(f^2).
\]
In particular both separate $f(Vf)$ terms cancel and replacing $V(f^2)$ by $fVf$ would invalidate the result.
Combining the linear and quadratic terms gives (PC6).

### Exact finite-jet check

The accompanying [standard-library Python script](pressure-parabolic-check.py) uses signed Fourier coefficients and rational arithmetic at $L=1$, $f=\cos\varphi$, $K=2$. It builds the direct transform on monomials from its differential recursion, the inverse by triangular subtraction, and the two base phases from the scalar $p_\lambda$ equations. At each weight it evaluates the original axis substitutions before forming (PC4). The final assertions include the two **raw** wall traces, interchange symmetry and the gauged Helmholtz coefficients. Run with ordinary assertions enabled:

```text
python pressure-parabolic-check.py 6
```

At weight six the run checks the PDE through total degree twelve in both fields and the two raw traces through degrees eight and twelve, respectively. It gives
\[
    b_2=\cos\varphi,\qquad b_3=1+\cos(2\varphi)+\tfrac1{17}\cos\varphi,
       \qquad b_4=\tfrac{11}{60}\cos\varphi .
\]
In particular the signed order-one coefficient of $b_3$ is $1/34$. The quadratic forcing alone would miss it. This finite calculation checks the low collisions and does not establish the all-order bound, radiation or physical realization.

## 7. Arbitrary analytic angular curvature

There is a trade between the angular hypothesis and the factorial bound. Keep $K$ fixed and even, including $K=2$. Now take **any** real even analytic periodic $f$. Choose $\sigma>0$ so that $\sum_n |\widehat f_n|e^{\sigma |n|}<\infty$, possible by a holomorphic strip and contour displacement. The same construction gives the full nonlinear formal trace equations and the estimate
\[
    \|b_k\|_{\sigma/2}+\|z_k\|_{\sigma/2}+
    \|h_k\|_{\sigma/2}+\|w_k\|_{\sigma/2}
        \le C^k (k!)^{3+1/g},
      \qquad \|a\|_\tau=\sum_n|\widehat a_n|e^{\tau|n|}.               \tag{PC7}
\]
The homogeneous coefficients in (PC2) obey this estimate as well, in the sum of absolute monomial norms. No Fourier support bound is imposed. Truncation gives the local exponentially small residual conclusion on the reduced scale $c N^{-(3+1/g)}$. In particular for $K=2$ the leading angular curvature is now arbitrary analytic, at scale $c N^{-4}$.

Here is the proof, without using a frequency bound in (PC5). Expand the triangular recursion in the same trees, and first fix one angular assignment to their leaves. Write $S$ for the sum of the absolute frequencies of **all leaves** of this tree. Use two grades:
\[
 \begin{array}{c|cc}
         & p & q\\ \hline
   z_k,h_k & k-1 & k-1\\
   w_k & k-3 & k-1 .
 \end{array}
\]
The grade $p$ is unchanged and controls factorials and tree size. The auxiliary $q$ counts the index budget available for powers of $1+S$.

At an internal node use the small disk of radius $c/(1+S)$ in each transverse transform. Every frequency there is at most $S$ in absolute value. The two integral kernels of §2 of pressure-parabolic-linear.md show that the direct or inverse transform of a monomial divided by the same monomial is uniformly bounded on this disk, independently of the input degree. This follows by integrating on the segment, where the inner power has modulus at most the outer power, and using the removable value at zero. Hence an extra shift of $d'$ costs at most $C^{d'+1}(1+S)^{d'}$. The analytic multiplier $t/P$ obeys the same estimate. In a linear term of $\mathcal R$ remove the inherent factor $t^4$ from $Q/P$ before counting extra shifts; its remaining multiplier is analytic.

Let $d$ be the sum of all extra shifts at this vertex. For the linear rows take the shift in the normalized operator on $z$ (zero for the first-row identity). For a product use the shifts of §3, including any shift in $u$. If it contains a $G$ block, the graph in that block is exactly $z$ and contributes no transform shifts. In all cases
\[
       d\le q_{\rm out}-\sum_i q_i+
                 2\,\mathbf1_{\{\text{solving for }z_{j-2}
                            \text{ in the second row}\}} .           \tag{PC8}
\]
Indeed the raw output index $j$ minus one, before the two-degree look-ahead, is the sum of all the $q_i$ plus $d$ for a correction. In a model term there is the additional nonnegative $k-1$. A $G$ block contributes exactly the sum of its child grades $q_i$. These assertions include a $w$ child, since its $q$ uses the full index $k-1$. The linear shift is also exactly the difference of raw indices. The inverted diagonal in a missing row is bounded away from zero by (135), at **all** frequencies.

Consequently the estimates at a nonlinear node can be taken as $C^{D+m+1}p^{m-1}(1+S)^d$. To see this, use the preceding monomial bound instead of (PP4), and the same scalar binomial bounds as in §4 for the initial harmonic or model coefficient. The number of allocations of the total extra shift among the $O(m+1)$ direct, inverse and scalar factors is at most exponential in $d+m+1$, and $d\le D+2$. The $u$ exponent in the pre-transform coefficient is at most the number of substituted graph powers, so the polynomial expense is still at most $p^{m-1}$. A linear node costs $C^{D+1}(1+S)^d$. Removing $(p!)^{1/g}$ at the output and restoring the child factorials absorbs the polynomial expense by (PP6). Thus the only new tree factor is $(1+S)^{\sum d}$.

For a tree of root weight $p$ with $l$ leaves, at most $p-gl$ unary nodes can have positive loss. A unary node determining $z_{j-2}$ in the second row always has positive loss, since shift two is the inverted diagonal. The number of branching nodes is at most $l-1$. Hence there are at most $p$ occurrences of the indicated look-ahead. Summing (PC8) down the tree gives
\[
               \sum d\le q_{\rm root}-gl+2p\le3q_{\rm root}.
\]
For the final reconstruction of $b$ the additional operator shift is just the index difference and satisfies the same telescoping bound.

Multiply by the target angular weight, which is at most $e^{\sigma S/2}$. The available input weights have product $e^{\sigma S}$. For a root at index $k$ the difference pays for the angular expense because
\[
    (1+S)^{3(k-1)} e^{-\sigma S/2}
                         \le C_\sigma^k(k!)^3 ,
\]
by maximizing the left side over $S\ge0$ and using $k!\ge(k/\exp(1))^k$. Summing the absolute leaf coefficients with their weights costs at most $\|f\|_\sigma^l$. The tree count of §5 gives (PC7). This also justifies absolute convergence of the Fourier sums for every coefficient separately. Products in the harmonics of (PC2) preserve the bound by the factorial product inequality and the weighted convolution inequality.

For fixed truncation the angular series may still be infinite. Choose $c$ small so the two exact direct transforms on the truncation disks together cost at most $C e^{\sigma|n|/8}$ by §2 of pressure-parabolic-linear.md. Then all terms converge normally in a fixed angular strip of width less than $\sigma/4$, and so do differentiated series on smaller sets. The local PDE is exact. With the new factorial exponent, the same geometric summation and Taylor remainder argument as in §5 applies on disks of radius $c N^{-(3+1/g)}$. These are shrinking neighborhoods for a prescribed analytic angular profile. No claim of convergence of the whole Taylor series follows.

## 8. Removing the extra factorials by adapting the angular norm

In fact the cost in (PC7) can be reduced to that in (PC1) even for arbitrary analytic $f$. We give the argument separately because it must control angular cancellation at a missing row. With the same $\sigma$ as in §7 one has
\[
   \|b_k\|_{\sigma/4}+\|z_k\|_{\sigma/4}
       +\|h_k\|_{\sigma/4}+\|w_k\|_{\sigma/4}
                     \le C^k(k!)^{1/g}.                             \tag{PC9}
\]
There is no assertion of finite support. Thus at $K=2$ even an arbitrary prescribed analytic even curvature allows the scale $c/N$. We retain §7 as a coarser proof independent of the following norm.

### 8.1. The angular weight and frequency cancellation

At each coefficient use the auxiliary grade $q=k-1\ge1$ of §7. Choose $B\ge\max(1,8/\sigma)$ and set
\[
      X(q,n)=1+\frac{|n|}{Bq},\qquad
      \|a\|_{[q]}=\sum_n\frac{e^{\sigma|n|}}{X(q,n)^q}|\widehat a_n| .
\]
This norm dominates the weighted norm with exponent $\sigma-1/B$, uniformly in the degree. At a given node of output frequency $n$ with child frequencies $n_i$ take
\[
      S=\sum_i|n_i|,\qquad x=1+\frac{S}{Bq},\qquad
      y_i=\frac{X(q_i,n_i)}x,\qquad Q=q-\sum_i q_i .
\]
Here $S$ is **local to the node**. Let $\delta=1$ when solving for $z_{j-2}$ in the second row, and zero otherwise. By (PC8) and the grade definitions,
\[
                       d\le Q+2\delta,\qquad Q\le D+2 .
\]
In the case $\delta=1$ the already inverted diagonal in (135) has reciprocal at most $C X(q,n)^{-2}$ since $j=q+3$. Use
\[
 \frac{\prod_i X(q_i,n_i)^{q_i}}{x^q}
    =x^{-Q}
       \exp\left(Q(1-1/x)-\sum_i q_i \Phi(y_i)\right),
 \qquad \Phi(y)=y-1-\log y\ge0 .                                     \tag{PC10}
\]
Indeed $\sum_i q_i(y_i-1)=Q(1-1/x)$ follows directly by substituting the definition of $x$. Let $p_0$ be a maximal child grade as in §4, $s=\sum_{i\ne0}p_i$, and $S_*=\sum_{i\ne0}|n_i|$. Since $\Phi(y)\ge y/2-\log 2$ and $q_i\le p_i+2\le3p_i$, the sum in (PC10) is at least
\[
            \frac{S_*}{2 B x} - (3\log 2) s .
\]
We will use only a small fraction of this inequality and use nonnegativity for the rest.

For a multiplier of size $x^d$ before diagonal inversion the angular weights, including inversion, therefore cost at most
\[
 \begin{split}
 e^{-\sigma(S-|n|)}
   X(q,n)^{-q-2\delta} \prod_i X(q_i,n_i)^{q_i} x^d
   &\le C^{D+m+1}\exp\left(-\sum_i q_i\Phi(y_i)\right).
 \end{split}                                                       \tag{PC11}
\]
In fact $x^{d-Q-2\delta}\le1$ and
$(x/X(q,n))^{q+2\delta}\le\exp(3(S-|n|)/B)$ since $q\ge1$. This is paid for by the actual drop of angular frequency under cancellation. Replacing the output frequency in the diagonal by $S$ without this step could be invalid.

### 8.2. Local multiplier estimate at scale $x$

Before the possible division by (135), the product multiplier at the node is bounded by
\[
        C_\epsilon^{D+m+1}p^{m-1}x^d
                         \exp\!\big(\epsilon(s+S_*/x)\big).          \tag{PC12}
\]
The analogous linear cost is $C^{D+1}x^d$ by (PA6) since $|n|\le S$, the raw shift in the normalized $\mathcal R$ is $d$, and $j\ge q$. All constants may depend on $B$.

Here are details for (PC12). Rescale each scalar transform on monomials by
\[
                T_n^{[x]}F(t)=(T_n(F(x\,\cdot)))(t/x) .
\]
A shift of $l$ powers now has coefficient $x^{-l}$ times its original coefficient. Use the same scaling of the unit multiplier $(t/P)(t/x)$, meaning the function $s'\mapsto s'/P(s')$ evaluated at $s'=t/x$. Restoring the original coefficients costs $x^d$. No input monomial degree is charged in this rescaling. The potential of the rescaled transform is $x^{-2}V_n(t/x)$, with order-$l$ Taylor bounds $C^{l+1}(1+|n|^2/x^2)$ uniformly for $x\ge1$. The ordinary signed-kernel bounds hold with frequency $|n|/x$. So do (PP3)–(PP4) with frequencies divided by $x$: the commutator of the two rescaled transforms uses
$(\nu^2-n^2)x^{-2}(\sqrt L+t/x)^{-2}$ in the conjugated multiplication, whose last factor has uniformly bounded analytic coefficients. The divided-power majorant in (PA5) and the mismatch insertion count use only these coefficient bounds and $|\nu^2-n^2|/x^2\le (|n-\nu|/x)(|n|+|\nu|)/x$. The estimates do not require rescaled frequencies to be integers.

For a correction the combined field frequency divided by $x$ is bounded by $S/x\le Bq\le3Bp$. Thus the $u$-transform coefficient and the initial binomial still cost at most $C^{r+1}p^r$ as in §4. Model terms cost at most $C^{D+m+1}$. A $G$ block has no transforms and its cost remains as in §4. To estimate the remaining transforms use the following cases.

* If $q>4p_0$, then $q\le p_0+s+D+2$ implies $q\le C(s+D+2)$. Bound all rescaled transforms directly on a sufficiently small fixed disk of radius $R$. After division by the initial powers their total cost, with the inverse included, is at most $C^{m+1} e^{C R S/x}$ before extracting shifts, since the sum of the absolute frequencies of the transformed input factors is at most $S$ and the output is at most $S$. The bound $S/x\le Bq$ permits $R$ sufficiently small to absorb this cost into $C_\epsilon^{D+m+1}e^{\epsilon s}$. Extracting the shifts costs at most $R^{-d}$ after enlarging the base. The same argument works if a maximal child is in the $G$ block, since the transforms then see only the remaining frequencies and cost at most $C^{m+1}e^{C R S_*/x}$.
* Otherwise $q\le4p_0$ and one can select a maximal child in the transformed block. The total scaled frequency is at most $4Bp_0$. If a graph child is selected its exponent is at least $p_0$. If a combined field is selected its degree before the $u$ split is $k+a$ with $k\ge p_0$. For remaining exponent $M\ge k/2$ the chosen transformed frequency $\nu$ therefore satisfies $|\nu|/x\le C_B(M+1)$. The same holds for the graph case. Use (PP4) as in §4: the frequency difference is at most $S_*/x$, the remaining analytic factors cost $C^{m+1}e^{C R S_*/x}$ and their extracted nonnegative initial power is at most $C(s+D+m+1)$. Choosing $R$ and the exponential constant of (PP4) small proves the stated bound. For a selected field with $M<k/2$ one has $r>k/2$ and hence $S/x\le C_B r$. The direct fixed-disk estimate alone is then enough, at cost exponential in the number of children.

Only finitely many shifts through $d\le D+2$ are involved in a term. The same placement and combinatorial bounds as in §4 complete (PC12), including the grouped $G R_1$ terms. In particular an individual high angular frequency on the maximal child was not estimated as an exponential in its entire angular order at each occurrence.

### 8.3. Closing the estimates

The available factorial quotient (PP6) after taking its $1/g$ power pays for $p^{m-1}$ and retains the factor $\exp(c_0s/g)$, up to an exponential in $D+m+1$. Use a fraction $\lambda\in(0,1)$ of the nonnegative sum in (PC11) with $(3\log 2)\lambda<c_0/(2g)$. Then take $\epsilon<\min(c_0/(2g),\lambda/(2B))$ in (PC12). Both secondary expenses in (PC12) are absorbed by (PC11) and the factorial quotient. Thus in the norms $\|\cdot\|_{[q]}$ the normalized product costs at most $C^{D+m+1}$, and the normalized linear steps cost at most $C^{D+1}$. This follows first on each angular assignment and then by summing absolute Fourier coefficients. The node norms of the children are exactly those needed in the next step because their $q_i$ refer to the same unknown types throughout.

The same tree count gives the bound $C^k(k!)^{1/g}$ in these norms for $h,w,z$. The prescribed leaf has finite norm by the choice of $\sigma$. These estimates justify the Fourier sums coefficient by coefficient by absolute convergence, or by taking the limit of finite Fourier truncations of the leaf data. The resulting coefficients are bounded in angular norm at exponent $\sigma-1/B$. Reconstructing $b$ once via $T_n(tz)/P$ on a fixed sufficiently small disk costs at most $C^{k+1}e^{C r|n|}$ by the signed-kernel estimate, absorbed by reducing the strip. This proves (PC9). For the homogeneous harmonics one uses ordinary weighted convolution after passing to a common smaller strip. The final truncation argument of §7 then uses radius $c N^{-1/g}$ with a further fixed strip reduction. These are still approximate traces on shrinking neighborhoods. The gain concerns angular regularity and does not convert the local prescription to an exterior scattering solution.

## 9. Prescribing the actual even graph, including its entire higher tail

At quadratic order the bound can also be obtained while **fixing all even coefficients of the physical graph**. More generally let $K\ge2$ be even and prescribe an arbitrary jointly analytic, real, even-in-angle germ $b_{\rm even}(t,\varphi)$ even in $t$ and vanishing through order $K-1$. Retain the cubic coupling in (PC2). Put $g_*=\min(K-1,2)$. Then the formal equations have a unique solution in these coordinates with the bound (PC9) with $g$ replaced by $g_*$. The corresponding local truncation radius is $c N^{-1/g_*}$. Thus one may prescribe exactly $b_{\rm even}=t^2 f(\varphi)$ with no higher even powers, for any even analytic $f$, with $C^k k!$ and radius $c/N$. This variant does not impose the original vanishing of all free harmonic additions in the second phase.

Indeed retain $z$ as a computational variable. Whenever $k$ is even determine $z_k$ from
\[
           b=\frac{t}{P}\,t^{-1}\mathscr T(tz).
\]
This is a unit diagonal followed by shifts $d\ge2$. Its new unary nodes have $D=d$ in both weights, with no look-ahead. Their required bound on a fixed signed frequency $n$ at output index $k$, $p=q=k-1$, is
\[
            C^{d+1} X(q,n)^d p^{d/2}.                              \tag{PC13}
\]
To see this, rescale by $x=X(q,n)$ as in §8, so $|n|/x\le Bp$, and remove the factor $x^d$. For the direct rescaled transform put $a_{m,l}=[t^{m+l}]T_n^{[x]} t^m$, $a_{m,0}=1$, $a_{m,1}=0$. If the rescaled potential coefficients are $V_j$, intertwining gives
\[
   (m+l)(m+l-1)a_{m,l}=m(m-1)a_{m-2,l}
                           -\sum_{j=0}^{l-2}V_j a_{m,l-2-j}.
\]
The first term is absent for $m<2$. Normalize by $(m+l)!/m!$. At each potential insertion the factorial ratio is at most $(m+l)^j$ and $|V_j|\le C^{j+1}(1+B^2p^2)$. With $J=m+l$ fixed at the initial step, the index never increases and the number of ordinary descents before each potential insertion is at most $J+1$ choices. As in (137), $a$ insertions require $2a+\sum j=l$, with at most $2^l$ possible lists. Dividing back by $J!/m!\ge(J/\exp(1))^l$ yields
\[
       |a_{m,l}|\le C^{l+1}(1+p^2/J)^{\lfloor l/2\rfloor},
                         \qquad J\ge1 .
\]
If $J\ge p/2$ this costs at most $C^{l+1}p^{l/2}$. Otherwise the shift still needed in the analytic multiplier $t/P$ exceeds $p/2$ since the final degree before division by $t$ is $k+1$. In that case the fixed-disk direct-transform bound $C^{l+1}e^{Cp}$ is at most $C_1^{d+1}$. The rescaled $t/P$ has coefficients of at most fixed exponential growth. Summing over $l\le d$ proves (PC13).

Now (PC11) pays for the factor $X(q,n)^d$ and the ratio $(p!/(p-d)!)^{1/g_*}$ pays for $p^{d/2}$ at exponential cost. All previous product bounds still hold since the minimal leaf weight $K-1$ is at least $g_*$ and $1/g_*$ is at least $1/(K-1)$. Prescribed leaves can now have any allowed weight at least $K-1$; their sum plus nonnegative losses is the root grade. Encoding their weights with the losses is a weak composition and costs at most exponential growth. Analyticity of the prescribed germ bounds the product of all the leaf norms by an exponential in their total weight, on choosing the initial strip in §7 suitably. This proves the asserted formal bound.

One can even keep the prescribed even part exactly in each local approximate graph, adding its full analytic tail above $N$ to the odd truncation. It remains uniformly $O(|t|^K)$ on the shrinking disks, with no change to any Taylor coefficient through degree $N$. The same residual conclusion follows.

If one prescribes the full analytic even germ of $z$ instead, the new unary nodes are absent. The leaf argument alone then extends §8 to that prescription without changing its original $g=K-1$.

The check script also supports this second prescription. Running `python pressure-parabolic-check.py 6 physical` at $L=1$ with $b_{\rm even}=t^2\cos\varphi$ checked the PDE through degree twelve and the raw traces through eight and twelve, as in §6. Here the same cubic coefficient was obtained and $b_4=b_6=0$ exactly. The two graph prescriptions therefore differ starting at degree four in this check.
