# NWK44-1. A positive density of compact-interval mode records for both actual axial traces

Use the interval $\mathcal I$ of N116. For **every** $[z_0-L,z_0+L]\subset\mathcal I$, $L>0$, set $c=kL$ and $g(t)=U_A(0,z_0+Lt)$. The other entry is $\bar g$ on the interval. Let $S_n$ be normalized real regular eigenfunctions in increasing order of
\[
      T_c v=-((1-t^2)v')'+c^2t^2v,\qquad T_c S_n=\lambda_n S_n
                           \quad(-1<t<1).
\]
Write $b_n=\int_{-1}^1 g S_n\,dt$, $\omega_n=(\lambda_n+1/4)^{1/2}$, $n=0,1,\ldots$.

**Claim.** There is $0<R<\infty$ with
\[
                 \limsup \omega_n^{-1}\log |b_n|=-R.                 \tag{1}
\]
For every $0<\eta<1$ there exist $\delta,\gamma>0$ so that along every sequence $n\to\infty$ attaining this limiting rate, eventually
\[
  \#\{m:|\omega_m-\omega_n|<\eta\omega_n,\quad
                         |b_m|\ge e^{-(R+\delta)\omega_m}\}
                       \ \ge\ \gamma\omega_n.                       \tag{2}
\]
The second entry has the conjugate coefficients. In particular a set of zero density cannot carry the trace even modulo an error with strictly better exponential decay. The constants may depend on the actual wave and interval. No one-sheet assumption, simplicity of a return or geometric condition on the obstacle is used.

## 1. The physical nonentire obstruction

Use the Legendre operator $T_0$ diagonal on the complete orthonormal polynomial basis with eigenvalues $n(n+1)$, whose quadratic form is the closure of $\int(1-t^2)|v'|^2dt$ on polynomials. The bounded potential preserves compact resolvent and self-adjointness, and the min-max bounds give
\[
                  n(n+1)\le\lambda_n\le n(n+1)+c^2 .
\]
Finite form energy excludes the logarithmic solution at each regular singular endpoint by its derivative. Thus the eigenvalues are simple by the regular endpoint initial value. Both endpoint values of each $S_n$ are nonzero, and these eigenfunctions continue to entire functions since the differential equation has no other finite singularities. Parity is $(-1)^n$ by continuous variation from $c=0$ and simplicity. The frequencies satisfy $\omega_n=n+1/2+O(1/(n+1))$ with a positive lower bound on their gaps for fixed $c$.

The actual trace $g$ is holomorphic on a tube about the closed interval. On a smaller fixed tube, $j$ applications of Cauchy's inequalities on nested tubes with equal width losses give $\|T_c^j g\|_\infty\le C(C_1j^2)^j$. Integration by parts through the regular endpoints in each step has no boundary term. Taking $j$ a small fixed multiple of $n$ rounded down gives exponential decay of $b_n$.

On each compact set of the complex plane $|S_n|\le C\exp(C'n)$. Indeed on a real interior interval the energy estimate gives $\|S_n'\|_{L^2}\le C(n+1)$, and the ODE bounds the second derivative polynomially there in $L^2$. Hence the initial data at zero have polynomial bounds. Continue $(S_n,S_n'/\omega_n)$ on bounded fixed paths avoiding $\pm1$, with system coefficients $O(n+1)$. The exponential bound follows by Gronwall and a finite cover, using the maximum principle on fixed small disks about the regular endpoints. Thus faster-than-every-exponential decay of $b_n$ would make $g$ entire by completeness and local uniform convergence.

This would contradict the physical end. In the original coordinate $z$, the scattered trace on the positive unbounded end equals $e^{ikz}B(1/z)$, and on the negative end $e^{-ikz}B(1/z)$ with its own $B$. Take just one end in the chosen access. These are convergent expansions with $B$ regular and vanishing at zero, by the compact outgoing source representation with the appropriate sign of the distance as in N90. If the total trace were entire, subtract $e^{ikz}$ and divide by that end's outgoing exponential. The entire function obtained agrees with $B(1/z)$ on the full large exterior by analytic continuation. Liouville forces zero. The regular axial recurrence would make the scattered field vanish near that end and throughout the connected exterior, against the nonvanishing specified plane on the full wall. This proves (1). The conjugate uses the other radiation sign.

## 2. Removing the angular potential on a finite vertical segment

Choose $0<\theta_0<\pi$ sufficiently close to zero for the positive end or to $\pi$ for the negative end. Then $g(\cos\theta)$ is holomorphic on a neighborhood of $\theta_0+i[-R-1,R+1]$. At zero or $\pi$ the segment maps to a compact part of the chosen real access after the affine change of variable. Use its analytic tube, then displace slightly toward the open interval and shrink the width. Define
\[
 u_n(\theta)=\sqrt{\sin\theta}\,S_n(\cos\theta),\qquad
 u_n''+(\omega_n^2-Q(\theta))u_n=0,\qquad
 Q=c^2\cos^2\theta-\frac1{4\sin^2\theta}.
\]
There are uniform upper and positive lower bounds at fixed $\theta_0$ for
\[
           E_n=|u_n|^2+|u_n'|^2/\omega_n^2.                          \tag{3}
\]
Indeed the absolute log derivative is at most $|Q|/\omega_n$, whose integral on $[\varepsilon/\omega_n,\pi-\varepsilon/\omega_n]$ stays bounded. At the first endpoint $v(\theta)=S_n(\cos\theta)$ solves
\[
  (\sin\theta\,v')'=-(\lambda_n-c^2\cos^2\theta)\sin\theta\,v .
\]
Twice integrate from zero to bound the oscillation from the endpoint by $C\varepsilon^2\sup|v|$ on the remaining small interval. Take $\varepsilon$ sufficiently small and use the same argument at $\pi$. This controls all of $\int |u_n|^2=1$ from above by $C E_n(\theta_0)$, and gives $|S_n(1)|\asymp\sqrt{\omega_n E_n(\theta_0)}$ by also using $|v'(\varepsilon/\omega_n)|\le C\varepsilon\omega_n\sup|v|$. The other inequality in (3) follows by integrating $E_n$ over a fixed interior interval, using unit norm and the form estimate.

Write $s=\theta-\theta_0$, $q(s)=Q(\theta_0+s)$. On a narrow symmetric open rectangle about the selected segment centered at $s=0$ use
\[
 M_{ss}-M_{tt}=q(s)M,\qquad
 M(s,s)=\tfrac12\int_0^s q(v)\,dv,\qquad M(s,-s)=0 .
\]
In $p=(s+t)/2,\ r=(s-t)/2$ this is $M_{pr}=q(p+r)M$. The double Volterra series starts from the first boundary value at $p$ and converges normally near all $t=\tau s$, $-1\le\tau\le1$, by the two ordered factorials. All sums of integration arguments lie inside the rectangle. The operator
\[
          \mathcal T a(s)=a(s)+\int_{-s}^{s}M(s,t)a(t)\,dt
\]
takes $a''+\omega^2a=0$ to $u''+(\omega^2-q)u=0$ with identical initial data. Differentiate twice and integrate $M a''$ by parts. The boundary coefficients are $2(d/ds)M(s,s)=q(s)$ and $2(d/ds)M(s,-s)=0$. The integral vanishes to second order at zero. Its inverse transformation on smaller symmetric rectangles is given by the alternating iterates of the integral term: the $j$th iterate is bounded by $(2C|s|)^j/j!$ times the available sup since absolute distances to zero are ordered.

Applying $\mathcal T^{-1}$ to $\sqrt{\sin(\theta_0+s)}g(\cos(\theta_0+s))$ therefore continues
\[
      \sum_n b_n\left[u_n(\theta_0)\cos(\omega_n s)
         +\omega_n^{-1}u_n'(\theta_0)\sin(\omega_n s)\right]          \tag{4}
\]
across both ends of the vertical segment. Near zero the identification follows from (1), (3) and completeness. If $a_n$ is the positive frequency coefficient, then $|a_n|=\sqrt{E_n(\theta_0)}\,|b_n|/2$ by reality at $\theta_0$. The negative frequency terms already converge near $s=-iR$. Putting $s=-i(R+\zeta)$, the function
\[
       D(\zeta)=\sum_n d_n e^{\omega_n\zeta},\qquad
                         d_n=a_n e^{R\omega_n}
\]
initially on $\Re\zeta<0$ therefore extends to a disk about zero. Its coefficients satisfy $\limsup\omega_n^{-1}\log|d_n|=0$.

## 3. A local record lemma

Take $\Delta>0$ sufficiently small that $D$ is bounded by $M$ on a closed disk of radius $r>2\Delta$ centered at $-\Delta$. Fix $\eta$ as in the claim and $\epsilon>0$. Suppose on a sequence with $|d_n|=\exp(o(\omega_n))$ the number of indices with $|d_m|\ge e^{-\epsilon\omega_m}$ in the relative $\eta$ window is $o(\omega_n)$. Set $w=\omega_n$, $p=\lfloor\Delta w\rfloor$. Let $J$ be the set of the other such indices there and $l=|J|$. Apply at $-\Delta$ the operator
\[
     e^{\Delta w}w^{-p}\partial_\zeta^p
                      \prod_{j\in J}\frac{\partial_\zeta-\omega_j}{w-\omega_j}.
\]
The target term is $d_n$. The product of denominator moduli is at least $a^l l!$ for some $a>0$ by the positive frequency gap, ordering on both sides. By Cauchy's inequalities the whole tested function has modulus at most
\[
 M e^{\Delta w}w^{-p}\frac{p!}{r^p}
     \frac{(2w+(p+l)/r)^l}{a^l l!}
                 \le \exp\{\Delta w\log(\Delta/r)+o(w)\},
\]
since $\log((Cw)^l/l!)=o(w)$. An individual surviving term at $\omega_m=vw$ has modulus bounded by
\[
                   |d_m|e^{\Delta w(1-v)}v^p
                              \frac{(w(2+v))^l}{a^l l!}.            \tag{5}
\]
In the relative window the last factor costs only $\exp(o(w))$, the central multiplier is bounded, and $|d_m|<e^{-\epsilon(1-\eta)w}$ except for the target. Outside, $1-v+\log v$ is strictly negative bounded away from zero on bounded ranges and at most $-v/2$ for sufficiently large $v$. Rounding the power costs at most $O(w)$ as a factor near zero by $\omega_0>0$. Use $|d_m|\le C_\kappa e^{\kappa\omega_m}$ for sufficiently small fixed $\kappa>0$. The factor $(2+v)^l$ costs at most $\exp(o(w)(1+v))$. By the gap, summing all nontarget terms is exponentially small, using geometric summation at large $v$ and $O(w)$ terms in bounded ranges. This contradicts $|d_n|=\exp(o(w))$.

A uniform positive lower fraction follows since otherwise one can choose a diagonal sequence with the fraction tending to zero, the target log rate tending to zero, and $w\to\infty$. Take $\delta>\epsilon$ to absorb (3). This proves (2).

## Scope

The argument used the specified plane when subtracting the incoming field at infinity. It would also give nonentire traces for a mixed example like R998 if the full added entire incidence were subtracted before applying the radiation argument. Thus this is a restriction on genuine pressure compatibility, not a standalone purity characterization. No claim is made that every Wick return forces sparse modes.
