# A fully specified prior budget for the joint pressure and return test

HM author consequence of k-weak.md. This concerns one fixed legal graph configuration, with a budget covering every possible true return at that negative geometry, irrespective of the positive graph's height, slope or higher derivatives. Use the chamber definitions of ports.md at $k=1$. We use a larger space to run the bounded test and recover the physical input regularity at its zero. The enlargement alone does not suffice for the first equation.

## 1. A fixed number before inversion

On $I$ define
$$
  m(a)=\sup_{0<|E|\le |I|}\frac{\int_E|a|}{\sqrt{|E|}},\qquad
  \Lambda(v)=\int_0^\infty|\{u\in I:|v(u)|>\lambda\}|^{1/2}\,d\lambda ,
$$
where the supremum is over measurable sets. These are normalizations of $L^{2,\infty}$ and $L^{2,1}$. Use (L5) of k-weak.md for each of the two actual real quadratures labeled $\theta=1,i$ (take $\Re(\theta\,\cdot)$). Put
$$
 K_\theta=4(C_{H,\theta}/2+d_* C_{L,\theta}^2),\qquad
 M_*=\sum_{\theta=1,i}
              \left(2\sqrt{K_\theta}+\sqrt{L E_{0,\theta}}\right).    \tag{J5}
$$
The symbols $C_H,C_L,d_*$ refer to k-weak.md, and $L,E_0$ to k-dyadic.md §1. If the prerequisite signs fail, no match is possible. Otherwise every true input $a=h-i g$ has $m(a)\le M_*$. Indeed the distribution bound $K_\theta/\lambda^2$ for $|h_\theta|$ integrates on any subset to at most $2\sqrt{K_\theta|E|}$. For $g_\theta$ use the $L^2$ bound there. These constants require no inversion of $T$ and no knowledge of the chamber mode.

For clarity an explicit choice is
$$
 \begin{split}
 C_L&=\sqrt{C_2}\big(\|\chi\|_\infty+
                   2\sqrt5\|\nabla\chi\|_\infty+\|\Delta\chi\|_\infty\big),\\
 N_*&= C_S|\operatorname{supp}\chi|^{1/3} C_L,\\
 C_H&=3\|\eta'\|_\infty N_*^2+2 N_* C_L .
 \end{split}
$$
Here $C_S$ is any valid three-dimensional Sobolev constant $\|v\|_6\le C_S\|\nabla v\|_2$ for compactly supported functions. The cutoffs, with $0\le\eta\le1$, are from k-weak.md §2. The formula follows by using the same upper bound on the two weighted Rellich integrals. Both gradient norms there are at most $N_*$. For instance $C_S=4$ suffices. For a smooth compactly supported $F$ bound $|F|$ by the full line integral of $|\partial_j F|$ separately in each coordinate. Integrate the geometric mean of these three bounds raised to the power $3/2$ and use Cauchy–Schwarz successively, obtaining $\int|F|^{3/2}\le\prod_j\|\partial_j F\|_1^{1/2}$. Take $F=|v|^4$ and apply Cauchy–Schwarz once more.

## 2. Support function and compact sets

For $v\in L^3(I)$,
$$
              \sup_{m(a)\le1}\Re\langle a,v\rangle=\Lambda(v).
$$
The upper estimate is layer cake. For a simple absolute value with successive levels in decreasing order and cumulative areas $s_j$, take the phase of $v$ on each level and magnitude $(\sqrt{s_j}-\sqrt{s_{j-1}})/(s_j-s_{j-1})$ there, ignoring empty levels. This profile has $m\le1$ by decreasing slopes and the concavity of the square root, and gives equality by summation. For general $v$ use increasing simple approximations from below of $|v|$ with the original phase. The result follows by monotone convergence. It also gives continuity of $\Lambda$ in $L^3$ since the $m$-ball is bounded in $L^{3/2}$ by its weak distribution bound. The ball $m(a)\le M$ is convex and weakly compact in $L^{3/2}$, as the defining absolute-value integral inequalities are weakly closed by duality against bounded functions.

Let
$$
      \mathcal B a=(Ta,(C_+C_--1)a),\qquad
      Y=L^2(\Sigma)\oplus L^2(I).
$$
This defines a compact map from $L^{3/2}(I)$ to $Y$. Indeed the mixed forms in ports.md accept these inputs by the planar $L^3$ trace bound. The same coercive-plus-compact proof gives bounded $H^1$ solutions. Each $C_\pm-1$ is compact into $L^2$ by trace compactness, and $T$ is compact by the same cutoff and conormal argument away from $I$. Since $L^2(I)\subset L^{3/2}(I)$ the product minus identity is compact into $L^2(I)$ as claimed. Thus the image of an $m$-ball is compact and convex in $Y$. By duality $\mathcal B^*(\psi,\zeta)$ belongs to $L^3(I)$, and by agreement on $L^2$ inputs it equals
$$
            T^*\psi+(C_-^* C_+^*-1)\zeta .
$$
The individual identity terms are canceled before applying the $L^3$ estimate.

## 3. The exact bounded test

For $M\ge0$ define
$$
 \begin{split}
 d_M&=\min_{m(a)\le M}\big(\|\beta-Ta\|_2^2+
                                      \|(C_+C_--1)a\|_2^2\big)^{1/2}\\
    &=\max_{\|\psi\|_2^2+\|\zeta\|_2^2\le1}
      \left[
         \Re\langle\beta,\psi\rangle
               - M\Lambda\!\left(T^*\psi+(C_-^*C_+^*-1)\zeta\right)
      \right].                                                       \tag{J6}
 \end{split}
$$
Indeed let $y_0$ be a closest point in the compact convex image of the ball to $(\beta,0)$. If the distance is positive, the unit residual supports the set at $y_0$ by the Hilbert projection inequality; its support value is exactly the $M\Lambda$ term. The opposite inequality follows by testing any member of the ball. At distance zero the zero test suffices. The minimum is unchanged if one takes the infimum over original $L^2$ inputs with the same $m$ budget: truncate the pointwise magnitudes, preserving the constraint and converging in $L^{3/2}$.

For the **single known number** in (J5),
$$
 \boxed{\qquad d_{M_*}=0
      \quad\Longleftrightarrow\quad
        \text{the actual mirror far fields coincide}.\qquad}           \tag{J7}
$$
The forward physical construction of the mode and the budget gave necessity. For sufficiency there is an attaining $a\in L^{3/2}$ with both equations exact by compactness. Each mixed solution is $H^1$. The output identities and inputs $a,-C_-a$ give common values and common $+x$ derivatives in the weak sense on $I$ by the same algebra as in ports.md. The identities hold for this larger space by the variational traces. Thus the two parts glue to a weak Helmholtz mode in $H_0^1(Q)$. Near $\bar I$ this is an ordinary smooth Dirichlet solution at the genuine smooth wall, with no internal screen. It follows that both aperture traces are smooth up to the rim and **the attaining input itself is in $L^2$**. The first equation on $\Sigma$ then gives the original physical match by ports.md. A zero from the pressure-only version of (J6) need not justify that regularity step, as the operator test in k-fourier.md illustrates.

Lastly take any nested sequence of finite-dimensional test subspaces with dense union in $Y$, for instance the spans of any full orthonormal basis. The corresponding maxima on the right of (J6) increase to $d_M$ by continuity of $\mathcal B^*$ into $L^3$ and of $\Lambda$. Consequently failure at $M_*$ always has a finite strict witness in such a sequence using the exact operators and the prior number. Passing a particular finite set is insufficient. The same statements hold in the $J$-even spaces by averaging or restricting throughout. No nonsymmetric graph is thereby declared symmetric.
