# Simultaneous removal of the exterior logarithms on the whole circle

## C1. What is being solved

Throughout this chapter a wall change means a change of the actual material and of the reflected material. We always solve the physical exterior problem again. We use the actual edge expansion E, the trace identities (T3), (T6), (T7), and Lemma P on annular changes. The circle radius $b$, the incident coefficient, frequency and direction, and the five-jet of $H$ are fixed.

**Theorem C.** Let the positive arm of a smooth one-seam pair have the fixed five-jet of O1, let the outer envelope be $J$-symmetric, and suppose its true free coefficient $c=c_2$ satisfies
$$
  \min |c|>0,\qquad
       \min\big|\Im(\bar c c')/\sin\theta\big|>0                   \tag{C.1}
$$
with the smooth extension at the endpoints. There exist arbitrarily small $C^2$ changes, in a prescribed seam collar and preserving that five-jet, making the *actual* exterior field have no logarithms of any order along the entire seam. The two sides of the changed $A$-wall join smoothly. The sixth wall jet is unchanged. The changes of $c$ can be made arbitrarily small in any prescribed finite angular norm. For each $n=10,14,\ldots$ one can instead arrange that degree $n$ is the first genuine logarithmic degree.

In particular, starting from the construction of Theorem O, one can arrange all the following simultaneously in the all-order statement, or at each indicated first logarithmic degree.

* The new pair is legal, has just the one visible crossing circle, no hidden common fluid, positive asymmetric volume and a connected difference chamber.
* The outer envelope has no rotational open patch, and the real leading pressure directions retain (O.5)–(O.6).
* The complete Dirichlet spectrum at one on the chamber is precisely a doublet, with the two real pressure projections forming an invertible matrix (O.11). Only the outer envelope need remain $J$-symmetric when imposing this last condition. The buried adjustments do not affect the exterior.

Absence of all exterior logarithms gives smooth one-sided exterior jets by E. This theorem imposes neither full Cauchy matching on the exposed face nor the vanishing of the Robin loss. In particular no extension across the whole face is inferred from the edge jets.

## C2. A real transport equation with one scalar compatibility condition

Let $m=6,10,14,\ldots$, $n=m+4$, $\gamma=m/6$. We use even circle functions for the $J$-symmetric geometry. Put $\omega=\Im(\bar c c')$. This is odd under $\theta\mapsto-\theta$ and by (C.1) has just two zeros, simple at $0,\pi$. For even $F$ define
$$
 \ell_\omega(F)=\operatorname{FP}\int_0^\pi
                           \frac{F}{\omega|\omega|^\gamma}\,d\theta .
                                                                    \tag{C.2}
$$
The finite part subtracts the diverging powers at the two endpoints, using the ordinary distance to each endpoint. An integral value by this convention is equivalent to the constant term after separate cutoffs tend to zero. There are no logarithmic endpoint integrals because $\gamma=1+2j/3$ for $j\in\mathbb N_0$, and an integral $\gamma$ is always odd, while the Taylor indices of the smooth factors at the endpoints are even.

For integer $q>\gamma$ the equation
$$
                      \omega f'-\gamma\omega'f=F                   \tag{C.3}
$$
has an even $C^q$ solution exactly when $\ell_\omega(F)=0$, for $F\in C^q$ even and $\omega\in C^{q+1}$ odd as above. The solution is unique. Indeed on the open interval $(f/|\omega|^\gamma)'=F/(\omega|\omega|^\gamma)$. At the left endpoint $x=\theta$ write $|\omega|=x w(x)$ with $w>0$ even, and $B=F/(\operatorname{sign}(\omega)w^{1+\gamma})$. The unique branch with even regularity there is
$$
 f(x)=w(x)^\gamma\left[
          \sum_{0\le j<q,\ j\ {\rm even}}\frac{B_j x^j}{j-\gamma}
          +\int_0^1 t^{-1-\gamma}\big(B(tx)-P_{q-1}B(tx)\big)\,dt
                              \right] .                             \tag{C.4}
$$
Here $P_{q-1}B$ is the Taylor polynomial and $B_j$ its coefficients. After $l\le q$ derivatives the differentiated remainder is bounded by a constant times $\|B\|_{C^q} t^q x^{q-l}$ before multiplication by $t^{-1-\gamma}$. Thus the solution is bounded in $C^q$. The other homogeneous branch, a nonzero multiple of $|\omega|^\gamma$, has no even $C^q$ extension. At the right endpoint use $x=\pi-\theta$ and a reversed sign for $B$. Agreement of the two primitives is exactly (C.2) equal to zero.

These operations are real analytic in the stated norms locally, by the formulas, bounded division of odd functions by the endpoint variable with loss of one derivative, and smooth pointwise powers of positive functions. To define an analytic solution map for general right sides, choose a smooth nonnegative nonzero $\eta$ compactly supported in $(0,\pi)$, extended evenly to the circle. Apply (C.4) and the interior primitive to
$$
                F-\eta\,\ell_\omega(F)/\ell_\omega(\eta) .
$$
Denote the result by $\mathcal S_\omega F$. This map is consistent as $q$ increases, by uniqueness of the even solution for the corrected right side.

## C3. The missing scalar is supplied by an actual annulus

At a step $m$ write $T$ for the formal order $n=m+4$ polynomial obstruction using the actual free coefficients through $c_m$ and the specified wall jets, before adding two direct changes
$$
                    \Delta h_{m+1}=f,\qquad \Delta h_{m+3}=g .
$$
In taking the direct changes, keep the physical coefficients at their values for the *changed* shape. In other words, use the same coefficient list to evaluate both polynomials. For intermediate data where earlier rows may not vanish, one may simply define the polynomial by the ordinary recursion omitting logarithmic additions at all lower resonant degrees. Whenever the lower rows vanish this is the actual obstruction by E. The high-jet trace identity (T6) is algebraic in this polynomial, or follows by subtracting the recursions at fixed lower degrees. The order $n$ row is
$$
             T+\Lambda_m(f)+2cg=0,\qquad
             \Lambda_m(f)=\frac{L_0(cf)}{2(m+3)}-\frac{f L_0c}{6}.
                                                                    \tag{C.5}
$$
By (T7), for data held fixed the row is equivalent to the following three real equations, two of them function-valued,
$$
 \begin{split}
        &\ell_\omega(F)=0,\qquad
                    F=-(m+3)b^2\Im(\bar c T),\\
        &f=\mathcal S_\omega F,\qquad
        g=-\frac{\Re\{\bar c(T+\Lambda_m(\mathcal S_\omega F))\}}
                       {2|c|^2}. 
 \end{split}                                                        \tag{C.6}
$$
This recovers both real phases. In (C.6) the data will themselves depend on the unknowns through the full exterior problem and through the recorrection of earlier rows.

Take the annulus (P.2) with a real $D$ compactly supported in $(0,\pi)$ and extended evenly. Assume for the moment that any correction of earlier rows amounts to a smooth baseline converging to the starting shape as $\delta\downarrow0$, also with two derivatives in the bounded amplitude parameter $\lambda$. We justify that assumption below. Set the two high-jet displacements to zero in the physical shape for the moment. By (T3) the coefficient multiplying $c_m$ in $T$ is the nonzero real constant
$$
              \beta_m=\sigma\frac{m(m-2)(m+6)}{120b^2(m+1)(m+3)}.
$$
The lower physical coefficients and all wall jets through $m+3$ converge to their starting values by Lemma P and the baseline assumption. Equations (P.3)–(P.4) give, with subscript $0$ for the starting data,
$$
 \ell_\omega(F)=\ell_{\omega_0}(F_0)+
      \lambda\frac{4\sigma(m+3)\beta_m}{\pi(m-1)}\,
        \ell_{\omega_0}\left(\omega_0 D'
                          -\frac{m-4}{6}\omega_0'D\right)+o(1)      \tag{C.7}
$$
in $C^1$ of the bounded amplitude parameter. In particular at $m=6$ the quadratic term of (P.3) drops out of this projection. The coefficient in the last functional equals
$$
   \ell_{\omega_0}\left(\omega_0D'-\frac{m-4}{6}\omega_0'D\right)
       =\frac23\int_0^\pi D\frac{\omega_0'}{\omega_0}
                                      |\omega_0|^{-\gamma}\,d\theta,
                                                                    \tag{C.8}
$$
by ordinary integration by parts on the compact support. Choose $D$ of one sign supported where $\omega_0'/\omega_0$ has a strict sign, possible near a simple endpoint. We have obtained a nonzero scalar slope. Take a finite interval centered at the root of the limiting affine function. For sufficiently small positive $\delta$ the exact scalar equation has an interior simple root. No uniform bound on these intervals as $m$ increases is needed.

## C4. Extensions of real jets and the finite correction chart

Here we prove the recorrection assertion required above and show that (C.6) holds with the two direct changes physically implemented. Work on a fixed small collar of the *whole* $A$-wall in the graph coordinate $u$, using functions supported inside it. For $k,s$ nonnegative integers use the mixed norm $C_u^k C_\theta^s$ of all derivatives through the indicated orders. The even symmetry in $\theta$ is imposed on every perturbation. To implement a degree $r$ jet $v(\theta)=\sum_{l\ge0}v_l\cos(l\theta)$ put
$$
        \mathcal E_r^\tau v
            =u^r\sum_{l\ge0} v_l\cos(l\theta)
                     \zeta((1+l)^B u/\tau),                       \tag{C.9}
$$
where $\zeta$ is smooth even, one near zero and supported in $(-1,1)$. Here $B$ is a positive integer fixed at the given step and $\tau>0$ is small. For smooth input the result is smooth, with just the one nonzero Taylor coefficient $v$ in degree $r$. This follows by uniform termwise differentiation of every finite order, since the Fourier coefficients decay faster than any polynomial. This definition implements both sides of the seam and has no separate junction error.

The general estimate needed below is
$$
 \|\mathcal E_r^\tau v\|_{C_u^k C_\theta^{s+L}}
        \le C\,\tau^{r-k}\|v\|_{C^s}
       \quad(k<r,\ B(r-k)>L+1,\ 0<\tau<1).                        \tag{C.10}
$$
Each term with $i\le k$ radial derivatives uses the factor $\big(\tau/(1+l)^B\big)^{r-i}$, and $|v_l|\le C_s(1+l)^{-s}\|v\|_{C^s}$. This proves (C.10). Conversely for a previously fixed extension with $B,\tau$ fixed, any output norm $C_u^k C_\theta^{s+L}$ is bounded from $C^{s+L'}$ with a fixed loss $L'$ independent of $s$. One can take $L'=L+B\max(k-r,0)+2$. These two estimates permit later steps to use higher radial derivatives of earlier charts without a loss increasing with the angular index.

We give the precise induction assertion. At the end of step $m$ the actual smooth graph $H^{[m]}$ has all rows through $m+4$ zero. There is a correction map $R_m(X)$, $R_m(0)=0$, consisting of a finite list of amplitudes for previously chosen annuli and functions for previously chosen extensions (C.9), including those of this step. We also use $R_m$ to denote their combined graph displacement. For every sufficiently small smooth extra displacement $X$ with zero jets through $m+3$,
$$
                        H^{[m]}+X+R_m(X)                          \tag{C.11}
$$
again solves the rows through $m+4$. The size required of $X$ is smallness in a fixed finite norm only. For each $s\ge s_m$, the map to the coefficient list (circle functions in $C^s$ and finitely many scalars) is locally real analytic on inputs of finite $C_u^m C_\theta^{s+L_m}$ norm inside a fixed neighborhood of zero in the *base* norm $C_u^m C_\theta^{s_m+L_m}$. The integers $s_m,L_m$ are fixed during the step. Larger angular norms need not be small. The formulas for different $s$ agree.

For this assertion allow Banach inputs $X$ with zero jets through $m$ only. In the equations used to define the correction, direct changes of higher Taylor coefficients of $X$ are labeled zero, whether or not those coefficients exist. This defines analytic auxiliary maps without making any Taylor claim for low-regularity inputs. The input $X$ is always included in the *physical graph* used to extract $c_l$, $l\le m$, for which $C_u^m$ and enough angular derivatives suffice by E. Direct jets of the controlled extensions are likewise recorded by their indicated labels. For a smooth $X$ with zero jets through $m+3$, all labels agree with the true jets after the solution is shown smooth. Only this latter case is used to assert the physical conclusion (C.11).

### Induction step

At $m=6$ there is no older chart or previous nonautomatic row. Otherwise set $p=m-4$ and take the old chart at $H^{[p]}$, writing $R_p$ for its combined correction. At the first step write $H^{[p]}$ for the given starting graph and $R_p=0$. Put
$$
 \begin{split}
      Y&=X+\lambda F_\delta+\mathcal E_{m+1}^\tau f+
                                       \mathcal E_{m+3}^\tau g,\\
      H_{\rm real}&=H^{[p]}+Y+R_p(Y). 
 \end{split}                                                        \tag{C.12}
$$
The two extensions use a new $B$ chosen below. When $\tau=0$ in the auxiliary formulas the extensions are the zero operators into $C_u^m$, and their direct jet labels in (C.5) remain $f,g$. For $\tau>0$ they are actual two-sided wall motions.

First set $X=0,\tau=0$. If $p\ge6$ then $\|\lambda F_\delta\|_{C_u^p C_\theta^s}=O_s(\delta)$ for every fixed $s$ on bounded $\lambda$ intervals, also under two amplitude differentiations. The correction $R_p(\lambda F_\delta)$ converges to zero in every required finite mixed norm, with the same parameter differentiability, by the old chart and the fixed-extension bounds after (C.10). This proves precisely the baseline assumption of C3, since
$$
          H_{\rm real}=(H^{[p]}+R_p(\lambda F_\delta))+\lambda F_\delta .
$$
The earlier equations hold for this real geometry before the provisional new jet labels are used. A change of direct jets of degrees $m+1,m+3$ cannot affect the earlier polynomial rows at fixed physical coefficients.

Consequently choose a finite small $\delta$ and a simple root $\lambda_*$ in (C.7). At this fixed $\delta$ use (C.6) to obtain smooth $f_*,g_*$. All inputs other than the direct labels in (C.6) at $\tau=0$ are independent of $f,g$. We next justify in detail the regularity of the full system with nonzero $\tau$.

At the input $Y$ in (C.12) form the actual coefficients through $m$ from $H_{\rm real}$, and use the old control list for the lower direct jets of $T$. Include the starting jets unchanged at the new controlled degrees when computing $T$, since the new direct terms are separately included by (C.5). Old extensions have their single nonzero jet at lower degrees, and annuli have zero jets. The map from $Y$ to this data, followed by the right sides in (C.6) including the scalar functional, sends
$$
          C_u^m C_\theta^{s+L_m}\longrightarrow
                      C^{s+1}\times C^{s+1}\times\mathbb R          \tag{C.13}
$$
locally analytically for $s\ge s_m$ sufficiently large and a finite loss $L_m$ independent of $s$. In this assertion $Y$ is regarded as a graph input, with no direct labels at the new degrees and zero jets through $m$. Here are the bounds behind (C.13).

1. Use $q=s+3>\gamma$ in the transport solve of C2. It suffices to control $T$ in $C^{s+3}$ and $c$ in $C^{s+4}$, since computing the new $g$ uses two derivatives of $\mathcal S_\omega F$. The polynomial recurrence through $n$ uses a finite number of angular derivatives of the free coefficients and wall jets, bounded for instance by $2n$ as each recursion uses at most two additional derivatives. Thus $C^{s+4+2n}$ on these data suffices.
2. By E the true extracted amplitudes need $C_u^m C_\theta^{s+4+2n+2m+6}$ on the graph, with the exterior field pulled back in the prescribed collar. The pullback is analytic by the exact exterior formulation of O2. On this fixed collar one may always use its displayed quadrant map in model units, since all perturbations are supported inside a smaller collar. The pullback outside uses transverse cutoffs as there.
3. For the old list, use the fixed-extension bounds after (C.10) with $k=m$ and the induction assertion for $R_p$. This uses at most a fixed further loss depending on $m$ and the old extensions, independent of $s$. Increase $L_m$ by this amount and by $L_p$ if needed. Increase $s_m$ to cover the earlier base indices. These estimates hold locally at every input at which the old base chart is defined, the graph stays close in the base norms required for the pullbacks, and (C.1) holds. Smoothness at higher orders uses the same physical inverse and only boundedness of each higher norm locally. The base neighborhood can be taken common to all higher indices.

In particular (C.13) holds in a neighborhood of the chosen input $Y=\lambda_*F_\delta$. The old chart's smallness condition is met in its lower-radial-order norm by choosing $\delta$ small. The $C_u^m$ norm of this finite annulus may be large. The actual exterior pullback requires smallness only in a Lipschitz displacement from the previously admissible structure, which follows here from $\delta^{m-4}\to0$ and the older corrections. The higher bounds in E are local finite bounds at this graph, without any uniformity as $\delta\to0$.

Choose $B>L_m+2$ in both new extensions so that (C.10) holds into the input space of (C.13). Take $X$ in $C_u^m C_\theta^{s_m+L_m}$ with the stated zero jets. Use the residuals $f$ minus its right side in (C.6), $g$ minus its right side there, and the scalar $\ell_\omega(F)$, on
$$
                       C^{s_m}_{\rm even}\times C^{s_m}_{\rm even}
                                                  \times\mathbb R .
$$
At $X=0,\tau=0$ the derivative in $(f,g,\lambda)$ is triangular, with identity on the two function components and a nonzero scalar derivative after them. The maps are analytic in the graph inputs and the unknowns. In this application one can regard the two extension operators themselves as bounded linear operator parameters with initial value zero. By (C.10) their norms into the required graph space tend to zero as $\tau\downarrow0$. The Banach implicit function theorem thus gives a solution near $(f_*,g_*,\lambda_*)$ for all sufficiently small $\tau>0$, analytic for $X$ in a base neighborhood of zero. No derivative of the cutoff as a function of $\tau$ at zero is needed.

Fix such a positive $\tau$. Formula (C.13) improves the angular regularity of each of $f,g$ by one derivative whenever $X$ has the stated higher regularity. Indeed if the unknowns are locally analytic in $C^s$ for inputs of finite $C_u^m C_\theta^{s+L_m}$ norm in the base neighborhood, use (C.10), (C.12), (C.13) and their actual equalities in (C.6) to get the same local analyticity in $C^{s+1}$ on inputs of the next regularity. The scalar has already been solved in the base norm. Induction gives every finite index on this same base neighborhood. All old coefficients inherit the required regularity by (C.12). Thus smooth $X$ gives smooth controls. For convergence as the extension operators go to zero at $X=0$, the same argument gives convergence in any fixed finite index at fixed $\delta$, by induction using (C.10) at that index. This avoids a smallness requirement for infinitely many operator norms simultaneously.

At $X=0$ set $H^{[m]}=H_{\rm real}$ in (C.12) with these solved controls. At other inputs subtract from the whole control list its value at zero, including the old corrections evaluated at the respective $Y$. This defines $R_m(X)$ in (C.11) with the asserted analytic bounds. If $X$ is smooth with zero jets through $m+3$, then $Y$ is smooth and has zero jets through the previous threshold $p+3=m-1$. Thus the old equations hold for $H_{\rm real}$ by the old chart. All labels at the present step are now true, so E and (C.5)–(C.6) give the actual new equation. This proves the induction assertion.

## C5. Smooth limit with the actual physical equations

At step $m$ the change $H^{[m]}-H^{[p]}$ can be made arbitrarily small in $C^{m-4}$, or in $C_u^{m-4} C_\theta^j$ for any fixed finite $j$. First, the bare annulus in (C.12) at $\tau=0$ has this bound of order $O_j(\delta)$, and the earlier corrections converge in every fixed smooth norm. The actual new $c$ approaches the old one in every prescribed finite angular norm by Lemma P. Then at the chosen finite $\delta$ let $\tau$ be small. The new extensions and the further changes of old corrections are small in the indicated norms by (C.10), the bootstrap just proved and the old chart. The new $c$ is close to the value at $\tau=0$ by E. There is no need to keep the cost small in the norm of the very highest new jet.

Carry this out for $m=6+4j$, $j=0,1,\ldots$, with summable bounds for $C^{m-4}$ changes and summable $C^2$ changes of $c$, imposing any desired additional finite angular order on $c$. Use sufficiently small totals for the geometry and (C.1). Smallness of $c$ in $C^2$ controls the endpoint ratios in (C.1) by evenness. Each individual graph remains smooth, and the graphs converge in $C^\infty$ since the controlled orders tend to infinity. They have the same five-jet and sixth coefficient. The positive-sided annuli and two-sided extensions in this process are changes of a single smooth wall and their limit is smooth across the seam. At every fixed degree the pulled-back outgoing fields converge locally in energy by continuity of the exterior inverse, and the free amplitudes converge in the required angular orders by E. Every finite row is exactly zero from its step on, hence also zero in the limit. The expansion E then gives ordinary Taylor polynomials of all orders and differentiated remainders, in particular smoothness up to the seam on the exterior side. This proves the first assertion in C1.

To arrange a specified first logarithmic degree $n=m+4$, first solve through degree $m$. At $m=6$ use the given automatic degree-six compatibility. Use the old chart with the extra displacement
$$
                X=\lambda u^{m+3}\zeta(u/\epsilon).
$$
It is small in $C_u^m C_\theta^j$ for every fixed $j$ and bounded $\lambda$, with size $O(\epsilon^3)$. The old correction if present tends to zero in every required fixed smooth norm. Thus $c_l$ through $m$ converge to the previous actual values while the only direct new jet is $\Delta h_{m+3}=\lambda$. By (C.5) we obtain
$$
                          T_n=T_n^{\rm old}+2\lambda c^{\rm old}+o(1).
$$
One of $\lambda=0,1$ gives an actual nonzero row for small finite $\epsilon$, while all earlier ones still vanish. This proves the additional finite-order assertion, with a real obstruction that excludes every smooth completion of the chosen exterior.

## C6. Keeping the geometric and spectral tests

Start at the $J$-symmetric Theorem O geometry with sufficient room in (O.5), with the two buried derivative tests of O8, and with an unaltered neighborhood of their test circle. All changes above can be made inside a smaller seam collar, leaving these buried neighborhoods untouched. Require small total $C^2$ cost and the indicated small $C^2$ cost for the free coefficient $c$. Then topology, clearance, (O.5)–(O.6), and the fixed full cluster neighborhood of O5 persist. At the end first restore the doublet in the even and odd sectors by buried changes as in O5. The derivative tests of O8 persist by local regularity away from the changes and energy convergence of the spectral projections. With the newly computed exterior pressure use O8 to restore the invertible projection by changing the buried side and dropping $J$ there. These operations leave all exterior compatibility equations untouched. There is no assertion of a uniform gap along an unbounded family with varying initial neck size or collar scale.

For completeness, the absence of any open rotational patch can also be preserved. Unlike finite-order strict tests, this need not follow merely from a small perturbation. We give the additional argument.

### Small effect of localized one-jet changes after correction

Fix one of the finite charts (C.11) at a smooth input in its base neighborhood. Consider a fixed open patch of the positive arm compactly contained away from the seam, also allowing its $J$-image. In that patch take a graph direction $X_\epsilon$ with prescribed bounded one-jets at finitely many distinct points, each component supported on a patch of diameter $O(\epsilon)$ around its point and its reflection. We take each as its affine jet times a rescaled cutoff, so its size is $O(1)$ and first derivatives are $O(\epsilon^{-1})$. At each fixed finite chart the derivative of its correcting coefficient list in this direction tends to zero in every fixed finite angular norm.

Here are details. First, for any fixed smooth current geometry the direct shape derivative of each true free coefficient in this direction is small in every fixed angular norm. Implement the graph motion by a three-dimensional displacement $V_\epsilon$ supported over the indicated patch in a tube of depth $O(\epsilon)$, in the graph direction, extended by an additional scaled transverse cutoff. Use the reflected displacements on the other patches. Its $H^1$ norm is $O(\epsilon^{1/2})$. Differentiate the pulled-back truncated problem with the incident wave unchanged. The derivative of the form applied to the base solution has dual norm $O(\epsilon^{1/2})$, since it involves only $V_\epsilon$, its first derivatives, and bounded field values and gradients on the fixed smooth patches. Hence the material derivative has that energy bound. It is a homogeneous field in an unchanged smaller seam tube, so E gives the stated derivative estimates there. This argument uses a convenient extension to estimate a derivative that is intrinsic to the graph, with the pullback equal to the identity in the smaller seam tube.

Next argue inductively through the charts. At fixed new unknowns in (C.12) the variation of $Y$ is $X_\epsilon$. The older correction has small derivative in every required norm by induction, evaluated at the smooth input $Y$. Hence all lower labels have small derivatives and all changes of the actual graph other than the direct localized direction are small in any fixed mixed norm by the fixed-extension bounds. The preceding energy estimate handles the direct change of the exterior coefficients. Thus the derivative of the residual in (C.6) at fixed new unknowns tends to zero in the base norm and in each required higher angular norm. The inverse derivative in the base implicit system is bounded at the fixed smooth input, shrinking the base neighborhood if necessary. So the solved controls have small derivatives there. The gain in (C.13), applied to the derivative in the unknowns at this fixed input, then gives smallness at every higher angular index by induction, using the already small inhomogeneous derivative at fixed unknowns. The total older correction now has the same property by the chain rule. This proves the assertion, also after re-centering a finite chart at a nearby smooth input. No bounded inverse on the full space of remote-to-face responses is used.

It follows that in any such subpatch away from $y=0$ we may attain the six independent rows $(\mathbf n,\mathbf X\times\mathbf n)$ of O6 after exact recorrection. Choose six points with a nontrivial determinant as a function of their graph one-jets, by the open-position and open-normal argument in O6. Take the eighteen localized jet directions, reflected at $J$, for value and two tangential derivatives at these points. The derivative from their amplitudes to the resulting corrected one-jets tends to the identity as $\epsilon\downarrow0$, by the preceding assertion. Fix a sufficiently small positive $\epsilon$. The ordinary inverse function theorem shows that the corrected jets fill an open neighborhood. The determinant is analytic in the pointwise jets and is not identically zero there, so one can make it nonzero by an arbitrarily small such change. Each such input has zero direct jets at the seam. No degeneration of actual geometric norms in this existence statement is needed since the amplitudes may be taken arbitrarily small after $\epsilon$ is fixed.

Use a countable basis of patches in the positive open collar off $y=0$, with closures away from the seam, taking one patch and its reflected partner at a time. At step $m$ of the infinite construction, after solving its equations, enforce the rank on the next patch using its chart. Re-center the chart at this new smooth graph by replacing $R_m(X)$ by $R_m(X_*+X)-R_m(X_*)$ for the accepted input $X_*$. This keeps the induction assertion since $X_*$ is supported off the seam. The extra change can be as small as needed in the finite norms of that step. Impose on future $C^1$ changes a summable tail smaller than the persistence radius of the finitely many tests already obtained. For example for each new test reserve a positive tolerance for its determinant via $C^1$ continuity and allot the later steps successive geometric fractions of that tolerance. At each finite step only finitely many upper bounds are imposed. The smooth limit then meets all tests. At a fixed first logarithmic degree one can instead apply Baire's theorem in the finite chart for the previous rows to smooth extra inputs supported in the collar and flat at the seam, keeping the strict nonzero test in an open neighborhood. The same jet argument gives openness and density for each patch. If there is no previous chart use the direct jet variations. Outside the modified collar the original exterior already has no rotational open patch by O6. This completes Theorem C.
