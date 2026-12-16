# NGC33-3. A two-mode detuning barrier at order n to the power minus three halves

Use arbitrary smooth legal axial strict pairs in a fixed housing and at a fixed positive wall clearance as in NGC33-2. The assumptions on the family are just those giving the uniform inner compact-source estimate of that note, in particular they hold for any sequence whose inner Hausdorff limit still has connected complement, or a fixed inner obstacle and unrestricted outer bodies with the stated housing and gap. No lower-mode count, simplicity or outer regularity restriction occurs. This is an inverse-construction bound, not an assumption of an actual matching deformation.

Write $\Omega=B\setminus\bar A$. In its real axial Dirichlet spectrum let $\tau_2$ be the second smallest of the numbers $|\lambda_\ell-k^2|$, counted with multiplicity. Write $K_n=K_n(A,B)$ as in N231. There are positive constants independent of $n$ and of the late members of such a sequence with
\[
             \boxed{\quad K_n\ge c n
                 \left(\frac{n\tau_2}{1+n\tau_2}\right)^2.\quad}      \tag{1}
\]
Consequently for a bounded-cost inverse construction both required shell eigenvalues have to lie within $O(n^{-3/2})$ of $k^2$. Even the weaker $K_n=o(n)$ forces $\tau_2=O(\sqrt{K_n}\,n^{-3/2})=o(1/n)$. These are estimates on the two actual domains at each order; no path of matched bodies or truncation to two modes is assumed.

There is a vector estimate carrying more information. Set $D=H_\Omega-k^2$ for the axial shell operator and $W=(|D|+1/n)^{-1}$. Use the actual unit-plane total $U=U_A$ restricted to the shell, and let $f=p+g$ for any axial correction feasible in N231 at order $n$. Then
\[
      \|WD\,U\|_{L^2(\Omega)}
           +\|n^{-1}W(U-f|_\Omega)\|_{L^2(\Omega)}
                \le C\sqrt{E(g)/n}.                                \tag{2}
\]
Here $WD$ is a **bounded spectral multiplier** on $L^2$, so no assertion is made that $U$ already satisfies the outer Dirichlet condition. For example, at bounded cost the full shell component outside a window of width $M n^{-3/2}$ is bounded in norm by $C(1/M+1/\sqrt n)$. This controls participation of all the eigenvalues, not merely the presence of a doublet at some fixed distance.

## 1. A positive uniform base cost

Write $b>0$ for the clearance. At the positive real mass $m$ let $w$ be the decaying Yukawa solution on $G_A$ with data $p$ on the inner wall. The maximum principle applied to each real phase projection gives $|w|\le1$. For $y\in\partial B$ its spherical average on a sphere of radius $r<b$ centered at $y$ equals $w(y)\sinh(mr)/(mr)$, by the radial equation for the average and regularity at the center. Hence
\[
          |R_A(m)p(y)|=\frac{|p(y)-w(y)|}{m^2+k^2}
             \ge \frac{1-mb/\sinh(mb)}{m^2+k^2}>0 .
\]
All first-order feasible $g$ cancel this at every wall point. Positive-mass domination and Cauchy-Schwarz give $|R_A(m)g(y)|\le C\sqrt{E(g)}$ uniformly on the housing, using $\|g/|x|\|_2\le2\sqrt{E(g)}$ and the free Yukawa kernel times $|x|$ in $L^2$. Thus $E(g)\ge c_0>0$ for every feasible $g$ and every order, without requiring any spectrum information. This also explains a specific use here of the constant-modulus input.

## 2. An analytic shell identity without a projection loss

Put $a_*=-ik$, $t=a^2+k^2$ and
\[
     F(a)=t R_A(a) f|_\Omega,\qquad
     P(a)=(WD)F(a)+t W(F(a)-f|_\Omega),\qquad \Re a>0 .              \tag{3}
\]
For an axial correction these are axial fields. For arbitrary feasible $g$ the same conclusion below for the cost uses its axial average; formula (2) itself is understood for axial $g$, or for the axial component of the second term on the left. Equivalently one may use the full shell operator in (3) when all the terms are included and the full inverse estimate is available. Only the axial version is needed here.

The analytic $L^2$-valued function $P$ has a zero of order at least $n$ at $m$. Indeed $R_A(m)^\ell f$ vanishes on both walls for $1\le\ell\le n$ and the equation inside gives successively
\[
             R_A(m)^\ell f|_\Omega=(H_\Omega+m^2)^{-\ell}f|_\Omega .
\]
Thus the first $n$ Taylor coefficients of $R_A(a)f|_\Omega$ in $a^2-m^2$ coincide with those of the shell resolvent. The latter cancels exactly in (3). Analyticity and the use of Taylor coefficients on the weighted input are justified by NGC33-1 §2. The spectral regularization by $W$ makes the identity valid uniformly on the **whole spectrum**, including values arbitrarily close to $k^2$.

Let $x=\Re a$. The same compact-source estimates as in NGC33-2 §§1–2, now in $L^2$ on the entire housing intersected with $G_A$, give
\[
     \|F(a)-U\|\le C |a-a_*|(1+\sqrt{E(g)/x})\quad(a\text{ near }a_*).
                                                                         \tag{4}
\]
Indeed the compact inverse is bounded in the truncated form norm, the plane expression is regular in $a$, and the free contribution of $g$ is controlled by radial integration by parts as there. No estimate of spatial derivatives near the varying walls is required. On the half-plane $x\ge1/n$ the norm of $P$ has a global polynomial bound $C n^M(1+|a|)^M(1+\sqrt{E(g)})$ for a fixed $M$, by the same global estimate there, $\|WD\|\le1$, $\|W\|\le n$ and the local Hardy bound on $f$.

Set
\[
    X=WD\,U,\qquad Y=n^{-1}W(U-f|_\Omega),\qquad
    \alpha=\sqrt{E(g)/n}.
\]
On $x\ge1/n$ near $a_*$ the exact leading expansion is
\[
 P(a)=X+n tY+\mathcal E(a),\qquad
 \|\mathcal E(a)\|
   \le C(1+n|a-a_*|)^2\alpha .                                     \tag{5}
\]
In fact the remainder is $(WD+tW)(F-U)$; use (4) and $1/n\le C\alpha$ from §1. In particular one must keep the unknown vector $Y$ at the same time as $X$.

## 3. Interpolating both leading coefficients

On $x=1/n$, division by $(1+n(a-a_*))^L$ for a sufficiently large fixed $L$ bounds the result by $C(\|X\|+\|Y\|+\alpha)$, by (5) near the pole and the global polynomial bound elsewhere. Divide also by $((a-m)/(a+m-2/n))^n$, using the zero at $m$. The half-plane maximum principle on scalar dual projections now gives for $a=a_*+z/n$ at each fixed real $z\ge2$ and all sufficiently large $n$,
\[
     \|P(a)\|\le C(1+z)^L e^{-\gamma_m(z-1)}
                       (\|X\|+\|Y\|+\alpha),
       \qquad \gamma_m=2m/(m^2+k^2).
\]
Apply this at $z$ and $2z$. The coefficients $n t$ in (5) are $-2ikz+z^2/n$ and $-4ikz+4z^2/n$. Their difference has modulus at least $2kz$. Solving these two scalar coefficient equations for the two vectors bounds $\|X\|+\|Y\|$ by
\[
   C'(1+2z)^L e^{-\gamma_m(z-1)}(\|X\|+\|Y\|+\alpha)
                         +C''(1+2z)^2\alpha .
\]
First choose one sufficiently large $z$ to absorb the first two norms on the right, and then take $n$ large. This proves (2) without a logarithmic loss. In particular one cannot discard the shell correction $f|_\Omega$ merely because the incident plane is fixed.

## 4. Two independent real directions

The $L^2$ mass of every normalized real projection $\Re(cU)$, $|c|=1$, is bounded below by a positive constant on the actual shells in the sequence. To see this choose a highest point of $K$ and translate it vertically upward by $b/3$. A fixed small ball there is disjoint from the late inner obstacles, within distance $b$ from them and hence contained in each late shell. It is in $G$. On the ball $U\to U_G$ smoothly. No nonzero real projection of $U_G$ can vanish on the ball: by analyticity and connectedness it would vanish in the entire exterior, contrary to the nondecaying coefficient-one plane projection and the decaying scattered wave. Compactness of the coefficient circle proves the mass bound.

If $\tau_2>0$, the real axial spectral subspace for $|\lambda-k^2|<\tau_2$ has dimension at most one. Choose a normalized real projection of $U$ orthogonal to it. On this projection the multiplier $|WD|$ is at least $n\tau_2/(1+n\tau_2)$. The operator commutes with real projections. The mass bound and (2) give (1) after minimizing; $\tau_2=0$ makes (1) automatic. The argument holds after a change of constants for any finitely many small orders by §1. The two real projections here are actual components of a single prescribed complex total.

## Limitation

On a tuned exact doublet the scalar barrier (1) is zero. It does not force a nonzero cost rate on that locus. Nor may one create a deformation preserving matching to leave that locus. R998 already has a true mixed doublet; the above scalar estimate would have no force just from its two exact eigenvalues. The full incident selection in N231 and the full trace of the true field are still necessary.
