# From a common buried collar to single-valuedness at the circular edge

## M1. What the real two-phase test forces

Use E, A and B. Let $W=\sqrt{\rho/b}\,Z$ be the physical even exterior field. Use (E7) through order five, with all the actual logarithms absent. Use the wide-sector hypothesis of G2 on the positive arm, including its power asymptotics on smaller sectors with a fixed angular strip. For the proof it also suffices to assume directly the **conclusion** of G2 for the physical field with its power asymptotics in the characteristic variables. Suppose there is a constant $\xi_0\ne0$ such that
$$
 c_1=\Re(\bar\xi_0 c)>0,\qquad c_2=\Im(\bar\xi_0 c),\qquad
 \omega=c_1 c_2'-c_2 c_1'
$$
on the real circle, and $\omega$ has at least one simple real zero. Here $c$ is the degree-two amplitude of E. The indices $1,2$ in this chapter label real phases. In particular $c_2$ **in this chapter** denotes the second real component. Primes are angular derivatives. The hypotheses hold in the wide-sector version of the calibrated construction in G and R.

**Theorem M.** The following conditions are equivalent.

1. The residual $\mathcal R$ in (B5) vanishes on a nonempty open subset of the small connected negative collar.
2. Both real phases have single-valued, bounded holomorphic characteristic data on a full punctured disk times a fixed angular strip at the vertex. These agree with the original data on their initial sector.
3. The physical $W$ is real analytic across the circular edge.
4. The positive graph $H_+$ is real analytic at the circular edge.

Condition 1 means an open set of the surface, with both its coordinates free. By real analyticity in the open negative collar it gives the entire collar. Neither the selected common sites of G nor the infinitely many complete rings of R entail this condition.

In particular **any** genuinely nonanalytic positive germ satisfying these hypotheses rules out a match for **every** choice of smooth buried completion. It is enough that the positive germ fail to be jointly analytic at one point of the edge. No lower bound on the size of a real residual at an individual site enters this criterion. Conversely, in the analytic case all the actual log conditions suffice for a common local negative wall, namely the unique continuation of that germ. They do not ensure that it closes into a global physical chamber.

Only the implication from 1 to 2 needs a substantial new argument. We prove it below. The difficulty is that the physical residual of B, even if flat to every order, can be nonzero. Also a single zero wall need not transmit both phases after a turn. We use **two** real zero walls together with a simple angular zero of $\omega$. The proof derives a transport equation for a primitive of the exact one-turn difference. Its higher angular derivatives obey a cancellation estimate in the radial integral kernel. We give that estimate and the uniqueness argument for flat solutions explicitly.

## M2. The two exact graph identities

Let $z=t+ix$, $w=t-ix$ denote independent complex variables in this chapter. The Cartesian axial coordinate does not occur as a free variable in the proof. Let $W_1,W_2$ be the analytic continuations of the real and imaginary parts of $\bar\xi_0 W$ on the real slice. Thus no pointwise real or imaginary part is taken after complexification. The domains and the equation are invariant under complex conjugation with interchange of $z,w$, and both components are even under $z,w$ interchange. Equations (A6), (G2) give
$$
 \begin{split}
 W_i(z,w)&=f_i(z)+f_i(w)-
     \int_0^z\int_0^w L(s,h) W_i(s,h)\,dh\,ds,\\
 L(s,h)&=\alpha(s,h)\partial_\theta^2+\beta(s,h),\qquad
 \alpha=\frac{1}{4(b+(s+h)/2)^2},\qquad
 \beta=\tfrac14+\tfrac14\alpha .
 \end{split}                                                    \tag{M1}
$$
Each argument ranges over $(-5\pi/4-\epsilon,5\pi/4+\epsilon)$ on the covering for small radii, and $\theta$ belongs to a fixed strip. Angular strips and closed subsectors may always be narrowed by fixed positive margins. The same formal power series applies on different sheets. The data $f_i$ have zero constant term and admit these asymptotics by restriction to the characteristic axes as in B3. Substitution of the data into (M1) gives the corresponding two-variable bounds by the double Volterra estimate of (A6). In particular, writing $L_0=1+b^{-2}(\partial_\theta^2+1/4)$,
$$
 W_i=\tfrac12 c_i(z^2+w^2)
       -\tfrac1{24}(L_0 c_i)zw(z^2+w^2)
       +h_3 c_i(z^4+w^4)+O((|z|+|w|)^5),                      \tag{M2}
$$
where $h_3=1/(4b^2)$. This follows from (E1) and the side condition through degree four. In particular the coefficient of $zw(z^2+w^2)$ comes from integrating the full $L(0,0)$ against the quadratic term.

Consider a small convex sector of the plane about the **negative real** $z$-ray, and use the two lifts with arguments near $-\pi$ and $+\pi$, called low and high respectively. For each lift there are simple roots of $W_1$ on the two $w$-sectors near $+iz$ and $-iz$. Use the $w$ arguments near $-\pi/2$ and $+\pi/2$ respectively for both lifts. In detail, divide $W_1(z,zv)$ by $z^2$. Its leading expression $\frac12 c_1(1+v^2)$ is uniformly simple at $v=\pm i$ on a smaller angular strip. The analytic implicit function theorem or Rouché's theorem on fixed small disks gives the two root graphs $w=\pm iz+O(z^3)$. Their expansions on the two lifts coincide to every algebraic order by (M1)–(M2) and implicit substitution.

**Both** roots on **both** lifts are common roots of the two phases. To check the continuation, fix a lifted difference $\delta$ of arguments near which the graph is taken. The possible center differences on the four lifts just used are
$$
                  \delta=\pi/2,\ 3\pi/2,\ -3\pi/2,\ -\pi/2.
$$
Use the connected interval in $\arg z$ joining the indicated lift to $-\delta/2$, with fixed small margins. Both $\arg z$ and $\arg z+\delta$ stay strictly inside the sectors of (M1). At the real-slice end one has a physical common arm near $\arg z=-\delta/2$, by the exposed Dirichlet conditions for the two smaller differences and by condition 1 and evenness for the other two. For fixed real $\theta$, the holomorphic restriction of $W_2$ to the graph vanishes along that arm and hence identically. Continue next in $\theta$.

Write $g_\pm(z,\theta)$ for the two high root graphs. Near each low root the quotient $W_{2,\rm low}/W_{1,\rm low}$ extends holomorphically by cancellation of that simple root. Let $m_\pm$ be its value at $w=g_\pm$. These values are well-defined even where the two lifts' roots coincide, and
$$
 m_\pm=m\mp\frac{i z^2\omega'}{12b^2 c_1^2}+O(z^3),
 \qquad m=\frac{c_2}{c_1},\qquad m'=\frac{\omega}{c_1^2}.       \tag{M3}
$$
Indeed the quotient at the low root is the ratio of the $w$ derivatives there. By (M2) the derivative of component $i$ divided by $w$ at that root is
$$
       c_i\mp i z^2 (L_0 c_i)/12-4h_3 c_i z^2+O(z^3).
$$
The displacements of the roots are flat. The quotient is uniformly bounded on smaller fixed disks in $v$ by simple division, so these displacements do not affect the displayed orders. All bounds hold with any fixed number of angular derivatives upon narrowing the strip. In particular $\partial_z m_\pm=O(z)$ by Cauchy estimates.

Take the differences between the high and low lifts in **$z$ alone**, with $w$ fixed. Write $d_i=f_{i,\rm high}-f_{i,\rm low}$, $D_i=W_{i,\rm high}-W_{i,\rm low}$. Each $d_i$ is flat in this $z$-sector with angular strip bounds. The common $f_i(w)$ cancels in (M1), so $D_i$ extends in $w$ to a full disk about zero by (A6) with zero data on $z=0$. In particular
$$
 \partial_w D_i=A(w)D_i,\qquad
 (A(w)v)(z)=-\int_0^z L(s,w)v(s)\,ds,\qquad D_i(z,0)=d_i(z).
                                                                    \tag{M4}
$$
Every radial integral below is along the straight segment with limiting value at zero. The graph identities just proved give the exact linear constraints
$$
             D_2(z,g_\pm)=m_\pm(z)D_1(z,g_\pm).                \tag{M5}
$$
Suppressing the $\theta$ argument in evaluations does not suppress its differentiation in (M4).

## M3. Propagation of a multiplier specified on a graph

Fix one graph $g=g_\pm$ and put $m_g=m_\pm$. Consider a variable operator
$$
 (M_g(w)v)(z)=m_g(z)v(z)+\int_0^z K(z,s,w)v(s)\,ds              \tag{M6}
$$
where $K$ acts by angular differentiation with coefficients on the left. We seek
$$
            \partial_w M_g=[A,M_g],\qquad K(z,s,g(z))=0 .
$$
In the terminal condition evaluation in $w$ is **after** differentiation of the input, without differentiating the substituted graph. For the kernel recursion write
$$
 \begin{split}
 K&=\sum_{j\ge1} K^{[j]},\qquad
 K^{[j]}=\sum_{l=0}^{2j} K_{jl}(z,s,w,\theta)\partial_\theta^l,\\
 K^{[1]}&=\int_{g(z)}^w\left[
   (m_g(z)-m_g(s))L(s,h)
    -2\alpha(s,h)m_{g,\theta}(s)\partial_\theta
    -\alpha(s,h)m_{g,\theta\theta}(s)\right]dh,\\
 K^{[j+1]}&=\int_{g(z)}^w\int_s^z
   [K^{[j]}(z,t,h)L(s,h)-L(t,h)K^{[j]}(t,s,h)]\,dt\,dh .
 \end{split}                                                     \tag{M7}
$$
Here and below $g(z)$ and $m_g(s)$ include their angular dependence. These are ordinary compositions of differential operators in $\theta$ at fixed $h$. The recursion follows by the product rule and interchange on the triangular radial domain. In particular no derivative of a kernel coefficient containing $g$ is dropped.

### Kernel estimates

Use a fixed sufficiently small convex sector about the negative ray and a fixed smaller strip. For $z$ in that sector with $|z|=r$ sufficiently small, $s$ between $0$ and $z$, $|w|\le C_0r$, and $h_*=|z-s|/r$, we claim
$$
 |K_{jl}|\le \frac{C^j}{l!}\,r^{2j-1}
                  h_*^{\max(j-1,l-1)} .                         \tag{M8}
$$
Here $C_0$ can be taken to be any fixed sufficiently large constant with adjusted $C$ and radius. Estimates for $0<|s|<r$ after one $\partial_s$ cost an additional $C^j/\min(|s|,|z-s|)$, which can be absorbed by enlarging the exponential constant except for the denominator. For $j=1$ we also have at $w=0$, writing $\alpha_0=1/(4b^2)$,
$$
 \begin{split}
 K_{12}&=O(r^2|z-s|),\\
 K_{11}&=\pm 2i\alpha_0 m' z+O(r^2),\\
 K_{10}&=\pm i\alpha_0 m'' z+O(r^2).
 \end{split}                                                     \tag{M9}
$$
The last two remainders after $\partial_s$ are bounded by $Cr^2/|s|$. The first bound follows from $\partial_s m_g(s)=O(s)$. The other two are immediate from (M7), with the signs referring to $g_\pm$. The derivative bound for the remainders follows by Cauchy's inequality on disks of radius comparable to $|s|$, since their size estimate holds for all $s$ in the slightly larger sector of radius $2r$.

Here is a proof of (M8). It is important that the exponent at order $l$ can be as large as $l-1$. Estimating the two highest-order terms separately without a cancellation would lose this property.

Fix a terminal index $N\ge1$. Use nested convex $z,s$ sectors with radii between $2R$ and $R$, with angular widths shrunk by equal steps of order $1/N$ through a fixed margin. Use the same narrowing scheme for the strip in $\theta$. Take $|w|\le C_0 R$ throughout with $C_0$ large enough to contain $g(z)$ on all these sets. In this proof $z,s$ can be arbitrary nonzero points in the same sector and the $t$ integrals are on their segment. Set
$$
 \Delta=|z-s|,\qquad \mu=\min_{t\in[s,z]}|t|,\qquad
 \eta=\min(1,\Delta/\mu),\qquad
 \Lambda=R+|w-g(z)|+C_1\Delta .
$$
The graph has bounded $z$ derivative on the chosen sets, and $C_1$ exceeds that bound. We show for $1\le n\le N$ on the corresponding sets that
$$
 |K_{nl}|
 \le C^n N^{2n-l}\frac{N^{n-1}}{(n-1)!}\,
       \frac{\Lambda^n \Delta^{n-1}}{n!(n-1)!}\,
       \eta^{(l-n)_+} .                                          \tag{M10}
$$
Vanishing powers on the diagonal are interpreted by continuity, with zeroth power one. The first line of the recursion at $n=1$ has the claim by boundedness of $m_g$, its first two angular derivatives and the estimate on its radial derivative.

In either term of the recursion, a subsegment has $\eta_{\rm sub}\le\eta$, and at the integration point $h$ the new $\Lambda$ is bounded by $R+|h-g(z)|+C_1\Delta$. Thus integration of that $n$-th power from $g(z)$ to $w$ costs at most $\Lambda^{n+1}/(n+1)$. Integration of the $(n-1)$-st power of a subgap along the segment costs $\Delta^n/n$. For a term that adds $p=0$ or $1$ to the order of differentiation of the input, the product rule costs at most $C N^{2-p}$ by Cauchy's inequality in $\theta$. Indeed the graph changes by at most $C R/N$ on those Cauchy disks, so the $n$-th power of $\Lambda$ increases by at most a fixed factor. The $\eta$ exponent needed for the new order is no larger than the old exponent. These bounds prove the desired step for these terms, using $N/n\ge1$ for the extra factor in (M10).

For $p=2$ no angular derivative hits a coefficient. The same direct bound suffices when $\Delta\ge\mu$, as then $\eta=1$. When $\Delta<\mu$ we must gain one power of $\eta$. Reflect $t\mapsto z+s-t$ in the first term of the inner integral in (M7). For a fixed old order $l$ the difference now reads
$$
       \alpha(s,h)K_{nl}(z,z+s-t,h)
         -\alpha(t,h)K_{nl}(t,s,h).                             \tag{M11}
$$
The two pairs have the **same gap** $t-s$. Interpolate by simultaneous translation of the two variables by $z-t$. Every intermediate pair bounds a subsegment of $[s,z]$ of the same length $|t-s|$. Its $\Lambda$ is bounded by $R+|h-g(z)|+C_1\Delta$, since the displacement of its first endpoint from $z$ plus the new gap is at most $\Delta$. For the derivative in the translation direction take a complex Cauchy disk of radius $c\mu/N$, staying within the preceding domain. This leaves the gap unchanged and changes $\mu_{\rm sub}$ by at most a fraction $c/N$ and $\Lambda$ by at most $C R/N$. Thus in the estimate for the difference of the kernel values the previous bound with this common gap is multiplied by at most $C N |z-t|/\mu$. Since
$$
 \int_{[s,z]} |z-t|\,|t-s|^{n-1}|dt|
                       =\frac{\Delta^{n+1}}{n(n+1)},
$$
the additional cost relative to the usual radial integral is at most $C (N/n)\eta$. The remaining difference of the two $\alpha$'s costs $C\Delta\le C\eta$ on the small domain. This proves the step $p=2$, with exactly the available ratio $N/n$ and the necessary extra power of $\eta$. Only a bounded number of terms enter each new order. This completes (M10).

Put $N=n=j$. Elementary factorial bounds give
$$
 \frac{j^{j-1}}{(j-1)!}\le C^j,\qquad
 \frac{j^{2j-l}}{j!(j-1)!}\le C^j/l!,\qquad 0\le l\le2j .
$$
Use $R$ comparable to $|z|$ and large enough to include $|s|$ and small relative disks about it. For $\Delta<|z|/2$ one has $\mu\ge |z|/2$. Otherwise $\Delta/R$ is bounded below. Hence (M10) gives (M8), including on $s$ disks of radius a fixed small multiple of $\min(|s|,|z-s|)$ with an enlarged constant. The asserted derivative estimates follow. For general $|z|,|s|\le R$, (M10) without the $\eta$ gain gives the simpler bound $C^j R^{2j-1}/l!$.

### Validity of the propagated multiplier

On inputs bounded and holomorphic in a fixed angular strip the last simpler estimate sums on a smaller strip for sufficiently small $R$. Indeed the $l!$ from the angular derivative cancels, and the strip loss to the power $-l$ is at most exponential in $j$. Use positive intermediate margins to differentiate the sum and to apply $A$ on either side. Thus rearranging (M7) gives the claimed commutator on such inputs. In particular $V=D_2-M_g(w)D_1$ satisfies $\partial_w V=A(w)V$ on a slightly smaller strip and $V(z,g(z))=0$ by (M5). We verify uniqueness here to account for the variable terminal graph.

In $|z|<R$, $|w|<C_0 R$ the function $V$ is bounded and
$$
 V(z,w)=-\int_{g(z)}^w\int_0^z L(t,h)V(t,h)\,dt\,dh.
$$
Set $\Lambda_*=R+|w-g(z)|+C_1|z|$. For each $N$ apply this equality $N$ times with angular strip margins of size $c/N$. After $n\le N$ applications the upper bound starting from the uniform bound $B_0$ is
$$
 B_0\,(C N^2)^n\,|z|^n\Lambda_*^n/(n!)^2 .
$$
For the induction the Cauchy cost is $CN^2$, with changes of $g$ of size $O(R/N)$ inside the weight. On $t\in[0,z]$ the weight at $(t,h)$ is at most $R+|h-g(z)|+C_1|z|$. This supplies one factorial in $h$ and one in $t$. At $n=N$ the bound tends to zero for sufficiently small fixed $R$, by $N^N/N!\le e^N$. We have proved $D_2=M_g(w)D_1$ for both graphs. At $w=0$ they therefore give
$$
  (m_+-m_-)d_1(z)
       +\int_0^z [K_+(z,s,0)-K_-(z,s,0)]d_1(s)\,ds=0.          \tag{M12}
$$
This identity is exact and uses the evolution of the **same** characteristic difference in the two graph equations.

## M4. The transport equation and its error bounds

Define the flat primitive
$$
             I(z,\theta)=\int_0^z \frac{d_1(s,\theta)}{c_1(\theta)}\,ds .
$$
The strip is chosen such that $c_1$ stays nonzero. Multiply (M12) by $6 i b^2 c_1/z$. By (M3) its first term is $(\omega'+O(z))z I_z$. The contribution from the displayed leading terms of $K_{11}$ and $K_{10}$ in (M9) is
$$
       -3 c_1(2m'\partial_\theta+m'')(c_1 I)
             =-3\omega'I-6\omega I_\theta .
$$
In particular the $I$ term uses the derivative of $c_1^2m'$ and cannot be discarded. Let $\theta_*$ be a simple zero of $\omega$. On a complex disk about that point divide by the exact coefficient $\omega'+O(z)$, which is bounded away from zero. Transfer the resulting errors in the two displayed lower terms to the other side. Use the local analytic coordinate $y=\omega(\theta)$ on a disk about zero with inverse $\theta(y)$. On the negative $z$-ray put
$$
 z=-e^{-\tau},\qquad r=e^{-\tau},\qquad F(\tau,y)=I(z,\theta(y)).
$$
Then for all sufficiently large real $\tau$,
$$
         F_\tau+3F+6y F_y=\mathcal E(\tau,y).                  \tag{M13}
$$

We specify the bounds on $\mathcal E$. Its signs will not matter. There are local terms with coefficients $O(r)$ multiplying $I$ and $I_\theta$ at $z$. In addition it has the form of an integral
$$
 \int_0^1\sum_{l\ge0} e_l(z,\sigma,\theta)
       \frac{\partial_\theta^l(c_1 I(\sigma z,\theta))}{l!}
                                      \frac{d\sigma}{\sigma},
 \qquad \theta=\theta(y),                                       \tag{M14}
$$
where with $h_*=1-\sigma$ the uniform bounds are
$$
 |e_l|\le Cr\quad(l=0,1),\qquad
 |e_l|\le C^{l+1}r(\sqrt r\,h_*)^{l-2}\quad(l\ge2).              \tag{M15}
$$
These are bounds of holomorphic functions on a fixed complex disk, also for the local coefficients.

To see this, subtract the displayed leading terms of (M9), and integrate each remaining kernel by parts in $s$ using $d_1=c_1 I_s$. At zero there is no term by flatness. At $s=z$ (M8) leaves only $j=1$, $l=0,1$, giving local errors of size $O(r)$ after the factor $1/z$. In the integral put $s=\sigma z$. For $j=1$, $l=0,1$ use the derivative bound following (M9). For $j=1$, $l=2$ the improved bound on $K_{12}$ also holds on the relative disks, and after differentiation, the factor $1/z$ and conversion to $d\sigma/\sigma$ the coefficient is $O(r^2)$. For $j\ge2$ (M8) with one derivative gives a bound after factoring out $1/l!$ of
$$
      C^j r^{2j-2} h_*^{\max(j-1,l-1)-1}.
$$
For $l\ge2$, $2j-2\ge1+(l-2)/2$ whenever $j\ge2$ and $l\le2j$. Summing the resulting geometric tails proves (M15). These estimates and flatness justify the integrations and sums, for instance on strictly smaller angular disks.

## M5. Analytic estimates that rule out a flat difference

Here $\tau$ is a real variable tending to $+\infty$ and $\lambda$ denotes the log of an angular disk radius in the coordinate $y$. Expand $F(\tau,y)=\sum_{n\ge0} F_n(\tau)y^n$. For $j=0,1,2,3$ use the moments
$$
 T_j(\tau,\lambda)=\sum_{n\ge0}(1+n)^j |F_n(\tau)| e^{n\lambda}.
$$
Let $E_j$ be the corresponding moments for $\mathcal E$. Choose any nontrivial compact interval $[a_0,b_0]$ of log radii strictly within the analytic disk, with a fixed margin above $b_0$ on which all functions and coefficients used below are analytic. Every $T_j$ on a slightly enlarged interval decreases faster than every exponential by flatness and Cauchy bounds. The same holds for the differentiated inputs at any fixed order on smaller disks.

We first show, uniformly for $\lambda$ in the interval and a small enlargement, for $j=0,1$,
$$
 \begin{split}
 E_j(\tau,\lambda)\le C e^{-\tau}\bigg[ T_{j+1}(\tau,\lambda)
   +\int_\tau^\infty T_{j+2}\big(
          v,\lambda+C e^{-\tau/2}(1-e^{-(v-\tau)})\big)\,dv\bigg].
 \end{split}                                                     \tag{M16}
$$
To verify this, for a power series in $y$ let $\|\cdot\|_d$ be the sum of absolute coefficient values times $d^n$, $d=e^\lambda$. This norm is submultiplicative. The first moment is the sum of this norm and the norm after $y\partial_y$. Analytic coefficient bounds on a larger disk give the same bounds up to constants in both norms. For small complex $\zeta$ we have
$$
          \|\omega(\theta(y)+\zeta)\|_d\le d+C|\zeta|,
$$
since $\omega(\theta(y))=y$ and the $\zeta$ derivative has a uniform analytic bound on a larger disk. As $d$ is bounded below, the second $\zeta$ derivative of
$$
       c_1(\theta(y)+\zeta)\,\omega(\theta(y)+\zeta)^n
$$
has $j$-th moment at most $C(1+n)^{2+j}d^n\exp(C|\zeta|n)$ for $j=0,1$, by the product rule. For the $l$-th angular derivative with $l\ge2$ use Cauchy's formula for the remaining $l-2$ derivatives in $\zeta$ on a circle of radius $K\sqrt r\,h_*$. Take $K$ fixed large compared with the constant in (M15). For sufficiently large $\tau$ this fits in the reserved margin, and the sum over $l$ is geometric by (M15), including the factor $(l-2)!/l!$. For $l=0,1$ and the local terms use just the ordinary product rule at $\zeta=0$. Apply the estimates to each monomial of $F(v,y)$ with $v=\tau-\log\sigma$. This proves (M16).

The loss of radius and the two extra powers of the index inside the integral in (M16) require care. We next show
$$
                E_0(\tau,\lambda)\le C e^{-\tau} T_1(\tau,\lambda)
                \qquad (a_0\le\lambda\le b_0).                  \tag{M17}
$$
Fix $\tau,\lambda$ and choose the path
$$
 \lambda(s)=\lambda+\kappa(1-e^{-(s-\tau)/2}),\qquad s\ge\tau ,
$$
with a sufficiently small fixed $\kappa>0$ inside the margin. By (M13), coefficientwise absolute values give almost everywhere
$$
 \frac{d}{ds} T_1(s,\lambda(s))+c T_2(s,\lambda(s))
                         \le E_1(s,\lambda(s))                  \tag{M18}
$$
for some $c>0$, since $3+6n-\lambda'(s)n\ge c(1+n)$. These differentiations are valid by local absolute continuity, with sums controlled on any larger disk in the margin. At zeros of a complex coefficient the absolute-value inequality holds almost everywhere as well.

Integrate (M18) to infinity and apply (M16) at $(s,\lambda(s))$. The local error costs at most $C e^{-\tau}\int_\tau^\infty T_2(s,\lambda(s))ds$. For $v\ge s\ge\tau$,
$$
 \lambda(v)-\lambda(s)\ge
          (\kappa/2)e^{-(s-\tau)/2}(1-e^{-(v-s)}).
$$
For large enough $\tau$ this absorbs the radius shift in (M16) with at least half the displayed gap left. For $n\ge0$ and $v\ge\tau$,
$$
 \int_\tau^v e^{-s}(1+n)
    \exp\big[-c_0 n e^{-(s-\tau)/2}(1-e^{-(v-s)})\big]\,ds
                       \le C e^{-\tau}                         \tag{M19}
$$
for fixed $c_0>0$. Indeed on $v-s\ge1$ the substitution $q=e^{-(s-\tau)/2}$ bounds this integral divided by $e^{-\tau}$ by $2(1+n)\int_0^1 q e^{-c_2^* n q}\,dq$. On $v-s\le1$ put $q_0=e^{-(v-\tau)/2}$ and bound the corresponding contribution by
$$
      C(1+n) q_0^2\int_0^1 e^{-c_3^* n q_0 h}\,dh .
$$
Both expressions are uniformly bounded for positive constants $c_2^*,c_3^*$. By interchanging nonnegative sums and integrals, (M19) controls the integrated $T_3$ term by $C e^{-\tau}\int_\tau^\infty T_2(v,\lambda(v))dv$. Absorb both errors in the left side of (M18) after integration, using finiteness and the zero limit of $T_1$ at infinity. Thus
$$
             \int_\tau^\infty T_2(v,\lambda(v))\,dv
                      \le C T_1(\tau,\lambda).
$$
The same path dominates the shifted radius at $s=\tau$ in (M16), proving (M17).

Suppose $F$ is nonzero at some sufficiently large $\tau_0$ as a function of $y$. Until it next vanishes identically as a function of $y$, let
$$
                   P(\tau,\lambda)=\log T_0(\tau,\lambda).
$$
This function is increasing in the non-strict sense and convex in $\lambda$, by the positive sum of exponentials. The coefficient equations of (M13) in both directions for absolute values and (M17) imply for each fixed radius almost everywhere in $\tau$
$$
            |P_\tau+3+6P_\lambda|
                  \le \epsilon_\tau (1+P_\lambda),
                 \qquad \epsilon_\tau=C e^{-\tau}.              \tag{M20}
$$
In fact $T_1/T_0=1+P_\lambda$. Write
$$
      D(\tau)=P(\tau,b_0)-P(\tau,a_0)\ge0 .
$$
Take $\tau_0$ sufficiently large that $\epsilon_\tau<6$. By (M20) and convexity,
$$
 \begin{split}
 D' &\le -(6-\epsilon_\tau)P_\lambda(\tau,b_0)
               +(6+\epsilon_\tau)P_\lambda(\tau,a_0)+2\epsilon_\tau \\
    &\le 2\epsilon_\tau\left(1+\frac{D}{b_0-a_0}\right).
 \end{split}
$$
The error is integrable, hence $D$ stays bounded from this starting time. Consequently $P_\lambda(\tau,a_0)\le D/(b_0-a_0)$ is bounded. The lower bound on $P_\tau(\tau,a_0)$ in (M20) excludes a zero at any finite later time and implies a lower bound for $P(\tau,a_0)$ decreasing at most linearly as $\tau\to\infty$. This contradicts flatness. Therefore $F$ vanishes identically for all sufficiently large $\tau$.

## M6. Return to the physical wall

The identity theorem first in $z$ and then in $\theta$ now yields $I=0$ on a small sector and the connected angular strip. Thus $d_1=0$ and (M6) at $w=0$ gives $d_2=0$. The analytic data $f_i$ glue around the full punctured disk. They are bounded with a uniform strip and hence extend holomorphically across zero by the removable singularity theorem, also jointly by Cauchy's integral formula. This proves 1 implies 2. If one starts directly from condition 2, the stated boundedness on the entire punctured disk and a fixed angular strip gives removability by the same Cauchy argument. The values at the origin are zero by the initial sector asymptotics. Thus (A6) on the full disk proves 2 implies 3 without invoking condition 1.

Under 3, substitute $a=u v$ in the first phase and divide by $u^2$. The result is analytic with leading term $2c_1 v$. Its zero near $v=0$ is simple, uniformly in real $\theta$. Therefore the positive graph is analytic at the edge, proving 4. Under 4, Theorem A applies because the actual exterior is log-free. The analytic continuation of the graph through the edge is a common zero graph by the identity theorem. Its first-phase zero is (B4) on the negative side, proving 1.

This finishes the equivalence. In a physical mirror match (B5) must vanish by Theorem B, which uses the actual exterior and Cauchy uniqueness inside the adjacent fluid. The argument does not identify fields in hidden common fluid, does not select arbitrary corner amplitudes and does not assume a global continuation of the chamber field. It leaves open the analytic-germ case and geometries without the sector, leading-phase or simple-zero hypotheses.
