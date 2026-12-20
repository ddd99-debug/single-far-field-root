# From one finite angular band to the actual far-field discrepancy

This is the one-geometry search of [inner-gap.md](inner-gap.md), now with **nonlinear changes of the inner wall**. We give estimates before taking a limit. The incident is always $p=e^{iz}$ and the measured column is the whole complex FF4 amplitude.

## Fixed and variable data

Use the positive radial case in [core.md](core.md) with a single regular seam. Fix the outer radial graph $o$ of $O$, its seam and the labeling of the two faces. Let $S=\partial A\cap G_{RA}$ be the fixed open outer face of $A$. Require that the smooth embedded surface with boundary $\bar S$ have analytic charts extending across its boundary (including a regular analytic seam). Keep the continuation of $\partial A$ fixed on a neighborhood of **one** right-angle seam point $P$, with the data of [inner-gap.md](inner-gap.md) there. Otherwise the two inner graphs can move, coupled by $R$. We assume the following uniform conditions:

1. Near $P$, $\partial B$, $B=RA$, has the given tangent plane and is a graph over a fixed disk in it, with height bounded by $M|v|^2$ in tangent variables. Its material is on the given side in a fixed cylinder.
2. With $C=A\cap B$ and $D(X)$ the surface distance in $\bar S$ from $X$ to the seam, we have
\[
              \operatorname{dist}(X,\bar C)\ge c\,D(X)\quad (X\in S)
\]
for some fixed $c>0$. This condition automatically persists under arbitrary inward recesses from a fixed transverse reference. Indeed for the reference it holds near the seam by transversality to $B$ and off it by compactness.

Thus no uniform regularity of the moving inner graph is needed off the indicated patch. The admissible originals $A,B$ remain smooth with strictly positive radii individually. The ball in [inner-gap.md](inner-gap.md) is fixed and small enough to lie in the fixed chart region. Write
\[
             B_N=\left(\sum_{\delta N\le l\le N} b_l^2\right)^{1/2},
                \qquad 0<\delta<1
\]
using the **actual** $U_C$, not a solution on the outer body.

There are positive constants $h_*,C_*,\mu,N_*$ depending only on the fixed bounds and data such that for every such pair and $N\ge N_*$,
\[
 \sqrt N\le L\le h_* N,\quad B_N\le e^{-L}
       \quad\Longrightarrow\quad
 \|F_A-F_C\|_\infty+\|F_B-F_C\|_\infty
             \le C_* (N/L^2)^\mu .                                  \tag{98}
\]
In particular a fixed positive true asymmetry of the FF4 column forces $B_N\ge e^{-K\sqrt N}$ with **uniform** $K,N_0$ even for a changing geometry. The radiation condition enters (98) through both uniform estimates and an exact Green identity. This implication does not assert that a small far field makes a high band small.

## 1. Uniform bounds

For any of these bodies $C$ and the smooth $A,B$, the zero extension of the true total has uniformly bounded $H^1$ norm on a fixed enclosing ball and its distributional pressure has uniformly bounded total variation. We give details to make the independence from the moving slopes explicit. For smooth radial bodies take $u=v+\chi p$ where $\chi$ cuts off to zero through an enclosing annulus, equals one on the ball, and $v$ is the physical scattered wave. Then $u$ is outgoing with zero wall trace and $f=(\Delta+1)u$ supported in that annulus with fixed bound. For $T$ beyond the annulus use $M u=x\cdot\nabla u+(1-i\max(|x|,T))u$. Integration of the divergence of
\[
          2\Re(\overline{Mu}\nabla u)+x(|u|^2-|\nabla u|^2)
\]
over the exterior gives
\[
 \int_{G\cap B_T}(|\nabla u|^2+|u|^2)
 +\int_{|x|>T}|\nabla u-i\hat x u|^2
 +\int_{\partial D} x\cdot\nu_D\,|\partial_{\nu_D}u|^2
      =-2\Re\int_{G}\overline{Mu}\,f .
\]
Here $D$ is the body, $G$ its own exterior and $\nu_D$ points out of the body. The formula follows by the product rule on both sides of $|x|=T$ with continuous flux there, the zero Dirichlet trace and vanishing outer flux by the outgoing expansion. All terms on the left are nonnegative. Cauchy–Schwarz bounds the first and last by a fixed constant, also for any unit plane in this calculation. In particular the pressure on the fixed smooth face $S$ of $A$ has bounded $L^2$ norm since $x\cdot\nu_A$ there is bounded below by a fixed positive number, including up to the seam.

Pass to any positive Lipschitz radial $C$ by uniform smooth radial approximation with positive radii. Zero extensions are weakly precompact locally in $H^1$, zero on interior compacts in the limit, and solve the prescribed equation away from the limiting obstacle by interior testing. The Lipschitz trace is zero, and exterior outgoing representation on a fixed enclosing sphere passes by interior smooth convergence in its annulus. Uniqueness identifies the limit. For real and imaginary parts of the zero extended total, the four positive parts of both signs satisfy $(\Delta+1)w\ge0$ as in §5 of inner-gap.md. Their masses on a fixed ball are uniformly bounded by testing with a smooth nonnegative cutoff equal to one on the ball and using the $L^2$ bound. Taking differences gives uniform pressure variation. Also $\Delta_{x,t}(e^t w(x))\ge0$. The submean inequality and the same $L^2$ bound give a uniform pointwise bound for $U_C$ at all fluid points in a fixed ball. In particular no derivative bound on the variable seams was used.

## 2. Transfer to a fixed patch

Put $h=L/N$. In §§1–4 of inner-gap.md the trace norms on the fixed tangent sphere are bounded uniformly by the trace theorem for zero extensions. In §2 the only solution norm is the local $H^1$ bound. The fixed analytic chart, the quadratic graph bound and the choice of material side give all the fixed geometric constants, including the clearance on the two truncated strips. Thus the proof there yields
\[
 |U_C(X(s,t))|\le e^{-c_4 L},
 \qquad |s|\le\gamma h,\qquad \lambda h/4\le t\le\lambda h/2.          \tag{99}
\]
To see explicitly why one may keep $h_*$ positive, the errors relative to $eN$ in (93) are bounded by $C(h+\log N/(\gamma L))$ for fixed strip constants. In (95) the real upper error is bounded by $C(h+\log N/L)$. First reserve half the strict exponent margin in the concentric-sphere step, choose $\lambda,\gamma$ using that margin and an upper bound for complex growth valid for $h\le h_0$ small, then choose $h_*$ sufficiently small and $N_*$ sufficiently large to absorb both errors. The same argument in (96) works with the small uniform upper error in place of $o(1)$.

For **real** $|\zeta|\le c_0$, with $c_0>0$ sufficiently small, now take the single holomorphic family
\[
            f_\zeta(t)=U_C(X(\zeta t^4,t)).
\]
As in §5 of inner-gap.md continue using the compact pressure layer, for $\Re t>M_1|t|^2$ with $M_1$ fixed large. Indeed $X(\zeta t^4,t)=P+t\nu_B(P)+O(|t|^2)$ uniformly. The singular-circle estimate gives squared complex distance of modulus at least $c_5^2|t|^4$. Thus $|t^2 f_\zeta(t)|\le C_1$ uniformly by §1 here. On the interval of (99), $\zeta t^4$ lies inside its real strip. Apply the slit argument there to $t^2 f_\zeta(t)/C_1$ with $w=1/t-M_1$. At positive $w$ in a fixed compact interval of positive length the lower bound for $B_h(w)$ is uniform, at least $c_6 h$. Decrease $h_*$ once if needed. Varying $\zeta$ fills an open patch $V$ with compact closure in $S$ and we obtain
\[
              \sup_V |U_C|\le C_2 e^{-c_7 L^2/N}.                    \tag{100}
\]
The fourth power avoids any dependence on the order of tangential differentiation. In particular the patch does not shrink with $N$.

## 3. Propagation up to the seam and the far field

Write $J=L^2/N\ge1$. For $0<r<r_*$ small there are uniform positive constants with
\[
          \sup_{D(X)\ge r}|U_C(X)|\le C_3 \exp(-c_8 J r^\tau).         \tag{101}
\]
Here is the propagation argument. The normalized analytic surface trace, divided by a fixed constant, is holomorphic of modulus at most one on complex chart balls of radii $a_1\min(D(X),1)$ about the real coordinates of $X$. To obtain this bound use the clearance, the uniform interior supremum in §1 and a concentric interior ball of comparable radius. On scaling to a unit ball the equation has bounded constant lower-order coefficient. The harmonic lift using $e^t$ in the original coordinates and the Poisson formula in the scaled ball give a bounded holomorphic extension on a smaller complex ball (the complex Poisson denominator is separated from zero). Compose with fixed analytic charts of the compact surface with boundary. Their first derivatives are uniformly bounded on smaller complex sets and surface and coordinate distances are uniformly comparable locally.

On such a ball, smallness $\epsilon\le1$ on a concentric real ball of a sufficiently small fixed relative radius propagates to a real ball of four times that radius as $\epsilon^\theta$, for a fixed $0<\theta<1$. Restrict to complex lines in real directions. On the disk of eight times the small radius slit along the central real diameter segment of the small ball, the harmonic measure of the slit is bounded below at every point in the concentric disk of four times the small radius. For example use a Green potential of uniform arclength on the middle half of the slit, divided by its finite maximum there. It is positive with positive infimum on the smaller closed disk and vanishes on the outer circle. Apply the maximum principle to the logarithm. This also works for fixed larger ratios, with a correspondingly smaller initial radius, as necessary for surface and coordinate distances. Equivalently we can use intrinsic surface balls of radii $b\min(D(X),1)$ and their doubles, with fixed $b>0$ sufficiently small.

Starting inside $V$, finitely many steps cover a fixed compact interior and the start of the boundary collar. Indeed one can join a finite net there by finitely many interior paths using connectedness, reduce $b$ to fit the initial patch and use positive clearance along these paths. In the smooth normal collar one can then walk down a fixed inward normal by multiplying its distance by $1-b/4$ at each step, using a shorter final step if necessary. Each new small ball fits in the preceding double. It takes at most $C_4+C_5\log(1/r)$ steps to reach any point with $D\ge r$. Iterating the resulting powers of $\theta$ in (100), normalizing with a sufficiently large fixed constant at the start, proves (101).

On $G_A$ the outgoing difference $U_C-U_A$ has Dirichlet trace zero on the inner part of $\partial A$ and $U_C$ on $S$. The seam has surface measure zero. The standard bilinear Green formula with the total for test direction $-\omega$ on **the same body** gives
\[
               F_C(\omega)-F_A(\omega)
                    =\int_S U_C(x)\,q_A(x;-\omega)\,dS_x .
\]
Indeed for an outgoing $z$ its FF4 is the integral of $z\partial_{\nu_A}p_{-\omega}-p_{-\omega}\partial_{\nu_A}z$ on the wall by exterior representation. Adding the scattered part of the test field changes the integral by zero by the common outgoing condition. This proof holds with weak traces by Green's identity in a bounded exterior annulus. The test solutions are a representation of the solution operator and use no additional observed data. Their pressures have the uniform bound in §1. The surface area of $D<r$ is $O(r)$, where §1 bounds $U_C$. Thus
\[
 \|F_C-F_A\|_\infty\le C_6\big(\sqrt r+\exp(-c_8 Jr^\tau)\big).
\]
Use $r=(r_*/2)J^{-1/(2\tau)}$. By rotation the other discrepancy has exactly the same norm. This proves (98), for example with $\mu=1/(4\tau)$.

## Consequence and limitation

A sequence paying one such band with $L/\sqrt N\to\infty$ pays the entire true odd far field in the limit, including low modes. It must still give a **legal limit** to be a counterexample. Conversely a family with fixed positive lower bound on the odd far field cannot even pay a single sufficiently high band past the uniform threshold. To see this choose $K$ sufficiently large in (98) with $L=K\sqrt N$ and then $N_0$ so this choice is in range for all $N\ge N_0$. No compactness of all the inner graphs has been assumed. The result neither proves a positive lower bound for every family nor prescribes an inner graph attaining a small band. In particular it gives no automatic control when the inner graph is allowed to approach an interior part of $S$.
