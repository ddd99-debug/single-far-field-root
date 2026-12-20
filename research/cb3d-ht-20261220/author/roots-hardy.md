# An exact infinite angular correction on a whole equator

**Later comparison.** [The twisted fold test](fold.md) rules out every true double-wall completion retaining the two equatorial rows (30), irrespective of the high-order corrections. It leaves calculations on outgoing fields without the two complete walls and conclusions with weaker hypotheses distinct.

## Statement

Use $k=1$, $d=e_3$, $R=8$, $r_c=R/3$, $s=R/r$, $t=u_Z$, $w=e^{i\theta}$, and
\[
  u=(\sqrt{1-t^2}\cos\theta,\sqrt{1-t^2}\sin\theta,t),\qquad
  C=\cos\theta,\qquad S=\sin\theta .
\]
The half-turn sends $w$ to $-w$. The outgoing data are on the inner sphere, as in (B1) in roots.md. The construction below works for all sufficiently small fixed $\epsilon>0$. Put
\[
 P=(s-1)^2-\epsilon^2 C^2,\qquad
 \beta=\sqrt{1-\epsilon^2},\qquad W_1=-2\epsilon\beta C S .
\]
The two roots at $t=0$ are $1\pm\epsilon C$. We solve an interpolation problem at **both moving roots** around the full equator. We do not use a fixed finite angular block.

**Proposition.** For every $\sigma\in[-1,1]$ there are actual even outgoing data such that $U=e^{itR/s}+v$ satisfies
\[
 \begin{split}
 U(s,\theta,0)&=P+P^4 E_0,\\
 U_t(s,\theta,0)&=W_1+i\sigma P^2+P^3 E_1                         \tag{H1}
 \end{split}
\]
with analytic remainders near $s=1$ for the full real angular circle. The data satisfy the optical identity in the FF4 convention. There is one uniform two-root contour in the $s$ plane on a latitude band. The symmetric root data of this contour agree through second order in $t$ with the real trial branches
\[
 s_\pm(t)=1+t^2\ \pm\
 \left[\epsilon C+\beta S t+
             \frac{1+2\epsilon^2}{2\epsilon}C t^2\right]+O(t^3).
                                                                    \tag{H2}
\]
Those two jets can be extended to global positive radial graphs about the given origin, exchanged by the half-turn, with one simple orthogonal crossing circle through the fixed poles and a strict margin above $r_c$. For $\sigma\ne0$ a nonzero third-order imaginary error occurs at $\theta=0$. For $\sigma=0$ the third-order imaginary error vanishes on both simple equatorial branches. For the particular extension below and the same data there is an independent whole-wall defect of modulus greater than $2/3$ on an open set. Neither the optical identity nor the equatorial solution certifies a physical obstacle.

## 1. How the full angular inverse works

### A radial multiplicity $d_0$ on each of the two moving graphs

We prove the following interpolation fact for either row $U$ or $U_t$ restricted to $t=0$. Fix $d_0\ge1$. Let $W(s,w)$ be a prescribed target, even in $w$, holomorphic on a neighborhood of $s=1$ times a closed angular annulus $1/8\le |w|\le8$. The particular targets below are Laurent polynomials in $w$. We require the chosen row minus $W$ to vanish to radial order $d_0$ on $s=1\pm\epsilon C$, including the combined order $2d_0$ at a coincident root. Each row may already contain an incident and a fixed outgoing part, holomorphic in the same product and even in $w$.

Use the complex angular basis about $e_3$, followed by the unitary change to real harmonics if desired. In row index $j=0,1$ choose
\[
 \ell=|m|+L+j+2b',\qquad
 m\in2\mathbb Z,\quad 0\le b'<2d_0 ,
\]
with $L$ a large even integer. At $t=0$, a degree of even $\ell-|m|$ has nonzero value and zero $t$ derivative, and one with odd $\ell-|m|$ has zero value and nonzero $t$ derivative. Divide out the nonzero coefficient of $w^m$ in the selected row. This costs at most polynomial factors of $\ell$ by the factorial formulas for the equatorial values and derivatives in roots.md. The two sets of controls are disjoint and do not affect the other row. After this normalization, controls $x_{mb'}$ add the terms
\[
        x_{mb'}w^m s^{\ell+1}K_\ell(s),\qquad
        K_\ell(s)=H_\ell(R/s)/H_\ell(R)
\]
to the chosen row. Here $h_\ell(r)=-i(2\ell-1)!!\,r^{-\ell-1}H_\ell(r)$ as in roots.md. In a fixed disk about one, $K_\ell=1+O(1/\ell)$ uniformly, also with any fixed number of derivatives in a smaller disk. Use the coefficient norm $\sum_{m,b'}4^{|m|}|x_{mb'}|$.

Multiply the row error by $s^{-L-j-1}$, calling the result $V(s,w)$. A single normalized control now adds
\[
                   x_{mb'}w^m s^{|m|+2b'} K_\ell(s).
\]
For the positive and negative angular frequencies use **different** variables, respectively
\[
                   z=sw,\qquad z=s/w .
\]
Thus $V^+(s,z)=V(s,z/s)$, $V^-(s,z)=V(s,s/z)$, and
\[
                V^-(s,z)=V^+(s,s^2/z).                          \tag{H3}
\]
In both new coordinates the equation of the two moving graphs is
\[
              P_*(s,z)=(s-1)^2-\frac{\epsilon^2}{4}
                                    (z/s+s/z)^2=0 .
\]
Fix a sufficiently small $a\in(0,1/16)$ in the common radial disk and integrate on $|s-1|=a$. For $1/6\le |z|\le6$ and sufficiently small $|\epsilon|$, each factor $s-1\pm\epsilon(z/s+s/z)/2$ has one simple zero within $a/4$ of one and no other zero in the disk of radius $a$. This follows from Rouché on both circles, uniformly in $z$. The two labeled roots are holomorphic functions of $z$ and $\epsilon$ there by the implicit function theorem, also when they equal each other. Let $D_\epsilon(s,z)$ be the monic polynomial of degree $N=2d_0$ having these two nodes each $d_0$ times. It has the same zeros with the same multiplicities there as $P_*^{d_0}$.

For a holomorphic input $A(s,z)$ take the degree $<N$ remainder in the variable $s-1$ by
\[
 \mathcal J_\epsilon A
  =\frac1{2\pi i}\int_{|\xi-1|=a}
      \frac{D_\epsilon(\xi,z)-D_\epsilon(s,z)}
           {(\xi-s) D_\epsilon(\xi,z)}
                                  A(\xi,z)\,d\xi
  =\sum_{j'=0}^{N-1} J_{j'}(z)(s-1)^{j'}.                      \tag{H4}
\]
The difference $A-\mathcal J_\epsilon A$ is holomorphically divisible by $D_\epsilon$, by Cauchy's formula. On the indicated circle the coefficient kernels in (H4) are uniformly bounded and differ from those for $\epsilon=0$ by $O(|\epsilon|)$ uniformly on the indicated angular annulus. This follows from holomorphic dependence and the lower bound $(3a/4)^N$ on the denominator polynomial. In particular the rule has no denominator involving the distance between the nodes.

### The projected equations and a bounded inverse

Use the nonnegative Laurent coefficients of each $J^+_{j'}$ from $V^+$, and the strictly positive coefficients of each $J^-_{j'}$ from $V^-$. There are only even powers, by parity. Sum their absolute values weighted by $4^n$ for exponent $n$. Each residue is first formed on an angular annulus about the unit circle. The projected operator from the stated control norm is bounded, and differs from its value at $\epsilon=0$ in operator norm by $O(|\epsilon|)$. Here and below constants may depend on the fixed $R,L,d_0,a$. We give the estimates because mere Fourier projection at moving radii would not have this property.

In the sign matching $m$, a control contributes $z^{|m|}s^{2b'}K_\ell(s)$. Without the factor $z^{|m|}$ the remainder coefficients are bounded on $1/6\le |z|\le6$, and the differences from $\epsilon=0$ are $O(|\epsilon|)$ there, uniformly in $m,b'$. Cauchy on the two circles bounds the full Laurent coefficients by these bounds times $6^{-|n|}$. Their two-sided sum with weights $4^{|n|}$ is bounded, and multiplication by $z^{|m|}$ costs at most $4^{|m|}$. For the opposite sign, before projection the contribution is $z^{-|m|}s^{2|m|+2b'}K_\ell(s)$. On $|z|=6$ the bound has the additional factor $((1+a)^2/6)^{|m|}$. The outer circle gives all required nonnegative coefficients, with the same difference estimate. This projection estimate is applied term by term. The original control series themselves converge normally near the unit angular circle and the radial contour. Thus the computed projected coefficients are those of the actual remainders there. The known analytic targets and base parts used here have finite projected norm by the same outer-circle estimate, since both substitutions stay within their prescribed angular annulus.

At $\epsilon=0$ the remainder is the Taylor polynomial through degree $N-1$ in $s-1$. Each frequency gives its own square system with columns equal to the Taylor coefficients of $s^{2b'}K_\ell(s)$. The zero frequency uses only the positive-sign system. All other opposite-sign terms are removed by projection. As $L$ increases the matrices converge uniformly in $m$ to
\[
                      \left(\binom{2b'}{j'}\right)_{0\le j',b'<N}.
\]
The limit is invertible because the binomial polynomials of degrees $0,\ldots,N-1$ form a basis and are evaluated at distinct points. Hence a sufficiently large even $L$ gives a uniformly bounded block inverse. For this $L$, take $|\epsilon|$ so small that the operator norm of the inverse times the perturbation is below $1/2$. The Neumann series then solves all the indicated projected equations with a bounded inverse. The prescription by (H4) and a norm-convergent series specifies actual coefficients and handles the full angular tail. The integer $L$ may be increased before choosing the small range of $\epsilon$.

### Why the unprojected traces vanish as well

Denote the two remainder polynomials by $J^\pm(s,z)$. Their coefficients are analytic at least on $1/2\le|z|\le2$ by actual convergence, since $2(1+a)^2<4$. The projected equations imply that $J^+$ has only strictly negative powers of $z$ and $J^-$ only nonpositive powers. Both thus extend to the angular exterior $|z|\ge1$. Let $B_\pm$ be the sum of the suprema of their coefficient moduli on $|z|=1$. These are finite and also bound the corresponding exterior suprema.

Using (H3) to change variables, each remainder is the remainder of the other evaluated at $s^2/z$. Indeed $P_*(s,s^2/z)=P_*(s,z)$ and the difference before the substitution is divisible by $P_*^{d_0}$. The analytic division holds on the required overlap. In particular on $|z|=1/2$,
\[
      J^-(s,z)=\mathcal J_\epsilon [J^+(s,s^2/z)],\qquad
      J^+(s,z)=\mathcal J_\epsilon [J^-(s,s^2/z)] .
\]
For this use of division all the arguments $s^2/z$ in the closed radial disk have modulus between $2(1-a)^2$ and $2(1+a)^2$. The original remainders converge on that larger annulus too, since $2(1+a)^4<4$. There $J^\pm$ are bounded by $B_\pm$ coefficientwise in $s-1$.

Replace the first operator on the right by $\mathcal J_0$. Its result has only strictly positive powers of $z$, because every $(s^2/z)^{-n}$ here has $n>0$. The replacement error on $|z|=1/2$ is $O(|\epsilon| B_+)$ in each coefficient in $s-1$. Cauchy on this circle bounds the nonpositive Laurent coefficients by this quantity times $2^{-|n|}$. In the second formula the $\mathcal J_0$ result has only nonnegative powers, so the same estimate applies to the strictly negative coefficients. We obtain
\[
                      B_-\le C|\epsilon| B_+,\qquad
                      B_+\le C|\epsilon| B_- .
\]
Shrinking the original range of $\epsilon$ gives $J^\pm=0$. Returning to $z=sw$ proves that the original row error is divisible by $P^{d_0}$ near both moving graphs, including at the mergers. This step proves exact interpolation rather than only a projected match.

## 2. Actual coefficients, the optical identity and the contour

Start with the sole incident wave and the outgoing monopole $i\lambda e^{ir}/(4\pi r)$ with $\lambda\in[3\pi,5\pi]$. Use the interpolation result in row $0$ with $d_0=4$ and target $P$, and in row $1$ with $d_0=3$ and target $W_1+i\sigma P^2$. Use a common sufficiently large even $L$. The two corrections now give (H1). For each harmonic take the coefficient just constructed divided by the nonzero row factor, and multiply by $h_\ell(r_c)/h_\ell(R)$ to obtain the coefficient at the inner sphere. This costs at most $C_L(1+|m|)^C 3^{|m|}$, by the bounds for $H_\ell$ and the equatorial factors. The weighted sum with $4^{|m|}$ proves square summability with an exponential margin. Thus the angular series, the outgoing condition, all real derivatives and the needed complex charts are covered by (B1) and its proof. For the angular remappings and radial contour the stronger direct convergence on the equator was proved above.

We can demand both
\[
       \|F_{\rm hi}\|_{C^0}<1/10,\qquad
       \sup_{r\ge9}|v_{\rm hi}|<1/8                              \tag{H5}
\]
for the sum of the two corrections. To check the order of choices, first put $\epsilon=0$. Then only $m=0$ controls occur. Their coefficients are at most polynomial in $L$, uniformly in $\lambda,\sigma$, since the inverse matrices are bounded and derivatives through order seven of the prescribed data times $s^{-L-j-1}$ grow at most polynomially in $L$. The reciprocal $1/h_\ell(R)$ decays at least as fast as $2R^{\ell+1}/(2\ell-1)!!$ at large degree. For $r\ge9$, the polynomial in $1/r$ giving $r e^{-ir}h_\ell(r)/h_\ell(R)$ has supremum on $|1/r|\le1/9$ bounded by $C(8/9)^\ell$ by the $H_\ell$ bound on the outer circle and the maximum principle. All remaining costs are polynomial factors of degree. Thus (H5) holds with half these tolerances for sufficiently large fixed $L$. Next let $|\epsilon|$ be sufficiently small. The inverse and data are continuous in the weighted norm uniformly on the compact low-parameter set. The inner-sphere controls converge in the data norm, so the bounds (H5) hold for the whole infinite series.

In FF4 the optical defect $\|F\|_2^2/(16\pi^2)-\Im F(e_3)$ differs from $\lambda^2/(4\pi)-\lambda$ by at most $(2\lambda/10+1/100)/(4\pi)+1/10$. This gives opposite signs at the endpoints. Take any zero in the interval. The scattered correction remains outgoing with the original incident coefficient exactly one. In particular
\[
                |U(ru)|>1-1/8-5/36>2/3\qquad(r\ge9).            \tag{H6}
\]

At $\epsilon=0$, $U=(s-1)^2+O((s-1)^8)$ at $t=0$ uniformly on the compact low-parameter set and the whole real angular circle. This follows from (H1) or the Taylor interpolation. Choose a fixed $\rho>0$ sufficiently small that on $|s-1|=\rho$ the error there is at most $\rho^2/4$. For example use the uniform bound from the constructed series at $|s-1|=a$ and Cauchy on the error divided by $(s-1)^8$. The estimates above give continuity in $\epsilon$ uniformly there, and (B1) gives continuity in $t$ on a common small complex chart. Thus with a further restriction $|\epsilon|<\rho/2$ and a sufficiently small fixed latitude range the contour has $|U|\ge\rho^2/2$ and contains exactly two roots by Rouché. This also gives a contour in $r$ by the one-to-one holomorphic map $r=R/s$ on this disk. At $t=0$ the pair is real everywhere by (H1), with two mergers and no other enclosed zeros.

## 3. Real latitude jets and where they fail

In these coordinates the exact Helmholtz equation is
\[
 s^2 U_{ss}+(1-t^2)U_{tt}-2tU_t+(1-t^2)^{-1}U_{\theta\theta}
                                 +R^2 U/s^2=0.                    \tag{H7}
\]
At $s_\delta=1+\delta\epsilon C$, $\delta=\pm1$, formula (H1) gives
\[
 U_s=2\delta\epsilon C,\quad U_{ss}=2,\quad U_t=W_1,\quad U_{st}=0,
 \quad \tfrac12 U_{tt}=-s_\delta^2-\epsilon^2(C^2-S^2)
\]
at $t=0$. Inserting $s_\delta+\delta\beta S t+\gamma_\delta t^2$ yields vanishing constant and linear coefficients, while the quadratic coefficient is
\[
  2\delta\epsilon C\gamma_\delta
                     -2\delta\epsilon C-(1+2\epsilon^2) C^2 .
\]
Taking $\gamma_\delta=1+\delta(1+2\epsilon^2)C/(2\epsilon)$ proves (H2) at the simple roots. The midpoint and the squared half-gap of the two contour roots are analytic in the angular variables by the contour formulas. Their first two latitude derivatives agree with the real formulas at every simple pair, hence also at both mergers by continuity. This argument does not assume a real analytic choice of exact roots off the equator.

For any real extensions of those jets let $D_\delta^3 U$ be the third derivative of $U$ along the resulting radial branch at $t=0$. Its imaginary part is
\[
 \Im D_\delta^3 U
   =2\sigma\big[(3\beta^2 S^2-s_\delta^2)P_s^2-P_\theta^2\big]
                                      \quad\text{at }s=s_\delta.   \tag{H8}
\]
Indeed all the imaginary derivatives of $U(s,\theta,0)$ through total order three vanish at the graphs by (H1). Those of $U_t$ through first order vanish, with second derivatives $2\sigma P_j P_l$ for $j,l\in\{s,\theta\}$. Differentiate (H7) in $s$ to get $\Im U_{stt}=0$, and in $t$ to get $\Im U_{ttt}=-2\sigma(s_\delta^2P_s^2+P_\theta^2)$ at these graphs. The remaining chain-rule term with nonzero imaginary part is $3(\delta\beta S)^2\Im U_{sst}$. This proves (H8). At $\theta=0$ the quantity is $-8\sigma\epsilon^2s_\delta^2$. Since $U_s$ is real nonzero there, a real third-order displacement cannot remove this error if $\sigma\ne0$. For $\sigma=0$ the error in (H8) vanishes identically. This tunable failure is specific to the prescribed jets.

### Global trial extension preserving a right angle

Use inverse radii $\mu(t)\pm H(t,\theta)$, $H=\kappa(t)\cos(\theta-\alpha(t))$. Put $a_2=(1+2\epsilon^2)/(2\epsilon)$. Near $t=0$ set
\[
 \mu=1+t^2,\qquad \kappa^2=(\epsilon+a_2t^2)^2+\beta^2 t^2,\qquad
 \alpha(0)=0,\qquad
 \alpha'=\left[
  \frac{(\mu^2+(1-t^2)(\mu')^2)/\kappa^2-(1-t^2)^{-1}}{1-t^2}
                         \right]^{1/2}.
\]
For fixed small $\epsilon>0$ the positive square root is smooth there and $\alpha'(0)=\beta/\epsilon$, $\alpha''(0)=0$. Thus the Taylor expansion is (H2). Along $H=0$ the orthogonality rule in inverse radii is
\[
     |\nabla_{S^2}H|^2=\mu^2+|\nabla_{S^2}\mu|^2.
\]
This follows by taking radial graphs $R/(\mu\pm H)$ and dotting their normals. The chosen differential equation gives exactly this rule.

Extend $\mu$ by replacing $t^2$ by $t^2\chi(t/\xi)$ for a smooth even cutoff $0\le\chi\le1$ equal to one near zero and zero for $|t|\ge1$, and small $\xi>0$. Extend $\alpha'$ by the same cutoff to the constant $2$, choosing $\xi$ sufficiently small that the initial expression is at least $2$ throughout the transition. Integrate from zero and define globally on $|t|<1$
\[
       \kappa^2=\frac{\mu^2+(1-t^2)(\mu')^2}
                            {(1-t^2)^{-1}+(1-t^2)(\alpha')^2}.
\]
This retains the initial germs. Since $\mu'=O(\xi)$ and the denominator is at least $4$, $0<\kappa<.6$ there for sufficiently small $\xi$. The ratio $\kappa/\sqrt{1-t^2}$ extends smoothly and positively to the endpoints. Hence $H$ extends by the formula
\[
  H=\frac{\kappa}{\sqrt{1-t^2}}
                 (u_X\cos\alpha+u_Y\sin\alpha)
\]
to both poles and is regular there. The latitude-dependent rotation by $-\alpha$ is a sphere diffeomorphism exhibiting the seam as one regular circle. It also gives the right-angle rule at the poles by continuity. The two positive inverse radii are exchanged by the half-turn and have supremum less than $2$, so the actual radii have a strict margin above $r_c$. The two materials are smooth star-shaped balls with a single connected difference room. Their symmetric difference has a fixed positive lower bound. In fact outside $|t|<\xi$ the two radii are $R/(1\pm H)$ with $\kappa=\sqrt{1-t^2}/\sqrt{1+4(1-t^2)^2}$. At $t=1/\sqrt2$ and $\theta=\alpha(t)$ one radius is $16$. An open patch around there has that radius at least $9$, and on this patch the other radius is strictly below $8$ after shrinking the patch. Its area can be bounded below uniformly since $\alpha'=2$ on that belt. The radial volume formula gives the asserted lower bound.

The same open patch now fails by (H6), for every allowed $\sigma$. Small perturbations in the inner-sphere norm and the global graph norm keep a strictly positive defect by the propagation bound in (B1). Thus no root-certifying contraction on a ball confined to this neighborhood can solve the full problem. In particular, removing (H8) at $\sigma=0$ does not remove this global failure. The Hardy inverse solved entire moving-circle trace equations and the indicated radial multiplicities. Its two signs use the same angular variable on the equator, and the independent latitude data away from it have not been paid for.
