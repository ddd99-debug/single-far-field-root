# Full pressure tests at any prescribed positive-clearance point

HM author companion to the dense perturbations (D1)–(D27). The conclusions concern the actual $\beta$ and the full input space of the **same** perturbed body as in the real shape derivative test. Part I gives a sparse explicit sequence of local adjoint rows whose separation exponent can be chosen before the perturbation. Part II for the algebraic option (D25) gives a different estimate valid at **every** sufficiently large input budget, using a finite recursion on the Taylor coefficients of a Helmholtz solution at a branched wall. This second argument does not assume a bound on the gaps in the sparse sequence.

## I. A prescribed fractional separation

### 1. Fixed local geometry and statement

Take an HM mirror geometry with the physical filled exterior $E$, true total $Z$, and a bounded connected Lipschitz chamber $Q_-$ as in the question. We need the following local assumptions. At a point $P'$ of the open smooth face $\Sigma$ in the negative half-space, a real ball of fixed radius meets only $\Sigma$ and its two sides $E,Q_-$. The point $P=MP'$ on $\partial A$ has a real analytic neighborhood before the perturbation, and the two bodies are disjoint from the other one's closed wall neighborhoods at those two points. More precisely $P\in G_{MA}$ and $P'\in G_A$, with the balls chosen strictly inside those respective open sets. In the smooth local option, the initial graph approximation in §4 of mirror-dense-law.md can be used first. Perform (D4) at $P$, with the indicated reflected choice for $J$ if required, and take the mirror as the second body. Thus $\Sigma$ near $P'$ is the reflection of the perturbed analytic patch. Assume the stated chamber geometry persists, as it does in the localized option off both rims and in the globally analytic option for the transverse plane intersections of §4 there. Use either (D3) or (D25).

Write $\mathcal T$ for the operator $T$ of (3) to distinguish it from the positive geometric parameter $T$. Let $U\Subset\Sigma$ be a small fixed measurement patch around $P'$ in the smooth interface, expressed for each body by the nearby patch. The measured-space statements below hold with $L^2(U)$ or the weak normal trace space $\mathcal Y_U=(\widetilde H^{1/2}(U))^*$, where zero extension to the chamber boundary defines the test space. The tests can be extended by zero as tests on the full face. Norms without a subscript for the input mean $L^2(I)$. For either Hilbert target, write $\mathcal T_U$ and $\beta_U$ for the restrictions.

For every prescribed $0<\gamma<1$, take the geometric parameter sufficiently small after choosing $\gamma$. Then at each resulting **fixed** body,
$$
                 \beta_U\notin
                       \operatorname{ran}(\mathcal T_U\mathcal T_U^*)^{\gamma/2}.
                                                                    \tag{D28}
$$
Here the adjoint and the fractional power use the chosen Hilbert structure. In particular $\mathcal T a=\beta$ fails for every disk input, regardless of a hidden return or the spectrum of the chambers. The threshold for $T$ may depend on $\gamma$. We do not claim all arbitrarily small $\gamma$ at one fixed analytic body.

We recall the estimate for the true impedance problem. On the space of $H^1(Q_-)$ functions with zero trace off $I$, the form is the positive gradient integral plus compact mass and boundary terms relative to the coercive positive-mass form. The imaginary part for zero input forces zero impedance-face trace, hence also zero normal derivative there. Cauchy uniqueness and connectedness give zero solution. Thus
$$
                         \|w_-[a]\|_{H^1(Q_-)}\le C\|a\|.
$$
The weak normal trace on $U$ follows by testing with trace liftings. Interior smooth-face Dirichlet estimates give the $L^2(U)$ bound since $U$ stays away from the other boundary pieces and the disk. The transpose convention for the scalar tests below is bilinear, or equivalently use conjugated tests for the Hilbert pairing linear in the data. Its norm is the supremum over the unit input ball. In (D28) we use the usual Hilbert adjoint after the dual identification.

### 2. Explicit local rows

Choose a cutoff $\zeta$ equal to one on a smaller ball about $P'$ and supported in the original ball, with its trace supported in $U$. Its derivatives are supported in an annulus separated from $P'$. The size of these balls is fixed before $T$. Denote the normal from $Q_-$ to $E$ at $P'$ by $n_0$ and put $C_*=P'+T n_0$. The perturbation fixes the point and its tangent plane, and smooth convergence gives a real clearance of at least $T/2$ in $E$ at $C_*$ for small $T$. With the outgoing free kernel $\Phi(X)=e^{ik|X|}/(4\pi|X|)$ use the rows
$$
     \psi_\alpha(Y)=\zeta(Y)
              \left.\frac{\partial_X^\alpha\Phi(X-Y)}{\alpha!}\right|_{X=C_*},
                               \qquad Y\in\Sigma.                    \tag{D29}
$$
Let $j=|\alpha|$. For some $r_0=c_0 T$ and $R_0>0$ independent of small $T$ as regards $c_0,R_0$, one has
$$
 \begin{aligned}
    \|\psi_\alpha\|_{\rm test}&\le C_T r_0^{-j},\\
    \|\mathcal T_U^*\psi_\alpha\|&\le C_T R_0^{-j},\\
    \left|\,\langle\beta_U,\psi_\alpha\rangle+
                       \partial^\alpha Z(C_*)/\alpha!\right|
                                  &\le C_T R_0^{-j}.                 \tag{D30}
 \end{aligned}
$$
Indeed the kernel and its first $Y$ derivatives are bounded on a complex polydisk of radius $c_0 T$ by separation, giving the first estimate by Cauchy bounds. Extend $w_-$ by zero on the exterior side in the ball, and $Z$ by zero on the chamber side. Indicate the extensions by tildes. Since their traces vanish, their distributional sources for $\Delta+k^2$ are respectively $-(\mathcal T a)\delta_\Sigma$ and $\beta\delta_\Sigma$ by integration by parts, with opposite outward normals. Multiplication by $\zeta$ adds the annular commutator
$$
                      D_\zeta v=2\nabla\zeta\cdot\nabla v+(\Delta\zeta)v .
$$
Convolve with $-\Phi$, since $(\Delta+k^2)\Phi=-\delta_0$. Near $C_*$ the extended chamber vanishes and the extended exterior equals $Z$. Thus
$$
 \begin{aligned}
   \Phi*(\zeta\mathcal T a\,\delta_\Sigma)&=\Phi*D_\zeta\widetilde w_-,\\
   \Phi*(\zeta\beta\,\delta_\Sigma)&=-Z-\Phi*D_\zeta\widetilde Z .
 \end{aligned}
$$
The two annular convolutions are holomorphic in $X$ on a common polydisk of radius $R_0$ independent of small $T$, with bounds $C_T\|a\|$ and $C_T$ by separation and the chamber estimate. Cauchy bounds give (D30).


### 3. The actual exterior solution cannot have the required radius

There is a fixed $C_1>1$ such that at $r=C_1 T$ infinitely many Taylor coefficients satisfy
$$
                              |\partial^\alpha Z(C_*)/\alpha!|>r^{-j}.    \tag{D31}
$$
Otherwise the Taylor series defines an analytic continuation on the whole polydisk of radius $r$. By the positive-clearance segment approaching $P'$ it agrees with the actual $Z$ on a neighboring exterior side, hence vanishes on the real interface there. It is nontrivial by continuation from the genuine exterior with its unit incident term.

Here we use only the zero trace for this continuation. Reflect it back to $P$ and write it in the $(s,q,\phi)$ coordinates (D8). For $|\phi|<cT$ the complex wall path and its terminal point lie in this polydisk with a neighborhood, using (D10) and choosing $C_1$ fixed sufficiently large. Indeed the Cartesian changes from $P'$ are $O(T)$ on this smaller angular disk. The continued solution vanishes at $s=m(q,\phi)$ along $0<q<T$ by the analytic identity from the initial germ. In case (D3) expand it in powers of $s-m_0(q,\phi)$ at the endpoint. The first coefficient not identically zero exists by nontriviality. After division by the corresponding power on a subarc with $A\ne0$, (D11) forces that coefficient to be smaller than every power of $T-q$, contradicting analyticity through $q=T$.

In case (D25) multiply by $\sqrt h$ and write $Y_i$ for the coefficients in $s-m_0$. The noncharacteristic graph Cauchy recursion of §2 of mirror-dense-algebraic.md gives
$$
       \operatorname{ord}_x Y_i\ge
                   \min(\operatorname{ord}_xY_0,\operatorname{ord}_xY_1)-(i-1)
                         \quad (i\ge1),\qquad x=T-q.
$$
At least one of $Y_0,Y_1$ is nonzero as a function by analytic Cauchy uniqueness. The finite minimum of the orders of $Y_0$ and $M_*Y_1$ cannot cancel since their finite orders are an integer and an integer plus $\sigma$, respectively. All terms of degree at least two in $M_*$ have strictly larger order than that minimum by the recursion and $\sigma>1$, on a subarc where the needed leading coefficients and $A$ are nonzero. The assertion follows by truncating the analytic series at sufficiently high finite order and bounding the tail. This contradiction proves (D31) in both cases. Although the ball in (D1) had fixed width for the full derivative test, this simpler zero-trace argument uses only a width of order $T$.

At each order $j$ take a maximizer of $|\langle\beta_U,\psi_\alpha\rangle|$ among $|\alpha|=j$ with fixed lexicographic tie breaking. Retain the orders for which this maximum exceeds $r^{-j}/2$. By (D30)–(D31) they are unbounded when $r<R_0$. On the rows $\Psi_j=r_0^j\psi_\alpha$ thus selected,
$$
     \|\Psi_j\|_{\rm test}\le C_T,\qquad
     |\langle\beta_U,\Psi_j\rangle|\ge\tfrac12(c_0/C_1)^j,\qquad
     \|\mathcal T_U^*\Psi_j\|\le C_T(c_0 T/R_0)^j .                    \tag{D32}
$$
If (D28) failed, the spectral theorem and Hölder's inequality applied to the positive operator $\mathcal T_U\mathcal T_U^*$ would give
$$
          |\langle\beta_U,\Psi\rangle|
               \le C\,\|\mathcal T_U^*\Psi\|^\gamma
                                           \|\Psi\|_{\rm test}^{1-\gamma}.
$$
Taking $T$ small enough that $(c_0T/R_0)^\gamma<c_0/C_1$ contradicts (D32). This proves (D28) by explicit tests supported away from both rims, using no chamber response on the positive side.

## II. Separation at every budget for (D25)

Keep one fixed body of the algebraic option, with $T$ sufficiently small compared to the annular width of Part I. For every budget $M_0\ge0$, either of the above target norms satisfies
$$
 \inf_{\|a\|\le M_0}\|\mathcal T_U a-\beta_U\|_{\rm target}
   \ \ge\ c\exp\big(-C\log(2+M_0)\log(2+\log(2+M_0))\big) .          \tag{D33}
$$
Constants in this part may depend on the chosen body. There is no dependence on a frequency truncation or on a hidden return condition.

### 4. A holomorphic field controlled by the pressure mismatch

Write $M=2+M_0$ and $\delta=\|\beta_U-\mathcal T_U a\|_{\rm target}$ for an admissible input. It suffices to consider $\delta$ smaller than a fixed positive constant. With the cutoff from §2 define
$$
     g=\zeta(\beta_U-\mathcal T_U a),\qquad
     Y=-\Phi*D_\zeta(\widetilde Z+\widetilde w_-) .
$$
On a fixed complex polydisk around $P'$ of radius independent of small $T$, $Y$ is holomorphic, solves the Helmholtz equation, and has norm at most $C M$. On its inner real part the convolution identity gives
$$
                     Y=\widetilde Z+\widetilde w_-+\Phi*(g\delta_\Sigma).
$$
In particular on a smaller real patch of the wall $Y$ has $L^2$ norm at most $C\delta$. For the weak target, $g\delta_\Sigma$ has $H^{-1}(\mathbb R^3)$ norm at most $C\delta$ by the trace bound for $H^1$ and the smooth compact cutoff. On the bounded region in question we can replace $\Phi$ in this convolution by a compactly supported smooth cutoff times $\Phi$ with cutoff one for all relevant differences of variables. Its Fourier transform is bounded by $C(1+|\xi|^2)^{-1}$. Indeed the kernel is integrable and applying $\Delta+k^2$ to it gives a point mass plus a smooth compactly supported remainder. Hence convolution maps $H^{-1}$ to $H^1$, giving the stated trace bound. The $L^2$ target gives the same conclusion by inclusion. At any fixed real exterior point in the smaller polydisk the layer has pointwise size at most $C\delta$ by separation from the wall. Fix such a point $X_0$ with $Z(X_0)\ne0$, possible by uniqueness and the incident wave. Thus for sufficiently small $\delta$,
$$
                              |Y(X_0)|\ge c>0 .                      \tag{D34}
$$

We record precisely the analytic propagation used below. A function holomorphic with bound $C M$ on a neighborhood of a fixed finite chain of overlapping coordinate disks propagates a bound $D$ on an initial open complex subdisk to a bound $C M^{1-\theta}D^\theta$ on any fixed smaller terminal disk, with $0<\theta<1$. Use the three-circles inequality between three concentric disks, in several variables by restricting to complex lines through the center and taking the suprema, then move the center in finitely many overlapping steps. For coordinate changes use smaller disks inside the overlap. The same holds starting from a real open rectangle if the function has the stated bound on its real restriction. In a product of complex disks with those real diameters, the harmonic measure of the diameter in each half-disk is bounded below on a smaller concentric disk. Apply the maximum principle to the logarithm of the modulus one variable at a time. If starting with an $L^2$ bound $\delta$ on a real two-dimensional rectangle and an analytic bound $CM$, first pass to a bound $C(M\delta)^{1/2}$ on a smaller real rectangle. Indeed the real Lipschitz constant is at most $CM$ by the Cauchy estimate, so a value of size $b$ keeps size at least $b/2$ on a real disk of radius $c b/M$ within the original rectangle. This proves all the propagation statements with constants and positive powers depending on the fixed chain, independent of $M$ and $\delta$.

### 5. Analytic trace through a finite ramification

Reflect $Y$ back to the patch of $A$ and multiply by $\sqrt h$ in the tube. In shifted coordinates write the result as
$$
          W(u,x,\phi),\qquad u=s-m_0(q,\phi),\qquad x=T-q .
$$
The analytic model is noncharacteristic, so $W$ satisfies the analytic equation of the form
$$
    W_{uu}=\sum_{\substack{r\le1\\r+j+l\le2}}
         c_{rjl}(u,x,\phi)\,\partial_u^r\partial_x^j\partial_\phi^l W.    \tag{D35}
$$
Here indices are nonnegative. This follows by changing variables in the equation $4W_{sq}=\mathcal P W$ before the shift, with the invertible transverse coefficient verified in §3 of the transfer file. The coefficients are fixed analytic functions on a small polydisk.

On the branch parameter $t=x^{1/16}$ the perturbed wall has the exact local equation
$$
           u=t^{97} B_*(t,\phi),\qquad x=t^{16},\qquad B_*(0,\phi)=A(\phi).
$$
Indeed the analytic implicit equation giving (D26) uses independent $x,x^{1/4},x^{97/16}$ and is zero in the shift variable when the last parameter is zero. Choose a real angle $\phi_*$ close to zero with $A(\phi_*)\ne0$ and a small complex angular disk about it on which $A$ is bounded away from zero. Take $\phi_*$ within the $O(T)$ patch as in §3. On a fixed, possibly small, polydisk in $t,\phi$ about $0,\phi_*$ we have
$$
   f(t,\phi)=W(t^{97}B_*(t,\phi),t^{16},\phi),\qquad
                   \|f\|_\infty\le D=C M^{1-\theta}\delta^\theta       \tag{D36}
$$
for a fixed $\theta>0$. To see this start with the real trace bound for $Y$ from §4 in real analytic surface charts. On the initial complex chart near $P$ use the invertible surface parameter $q=-F_T(z,\phi)-iz$. The formula for $m$ continues this trace along $0\le q<T$ on the subarc. Near the endpoint pass to $t$ on a nonempty overlap with the positive real branch. It now extends holomorphically through zero in $t$ by the just given formula. The entire chain maps inside the original holomorphy polydisk of $Y$ for $T$ sufficiently small, with the transverse coordinates of order $T$ as in §3, using smaller charts as necessary. Compactness gives a finite chain, including the terminal $t$ disk. Its analytic bounds before propagation are $C M$ by §4. Thus (D36) follows from the propagation just proved. No analytic continuation of the chamber field separately is assumed.


### 6. A finite recovery recursion with its cost

Write
$$
                       W=\sum_{a,b\ge0} W_{ab}(\phi)u^a x^b .
$$
We claim that for each integer $N\ge2$ and $a+b\le N$,
$$
                  \|W_{ab}\|_{\rm small\ angular\ disk}
                                   \le D (CN)^{C N}.                 \tag{D37}
$$
Take a disk on which (D35) and (D36) hold in fixed neighborhoods of zero for the corresponding variables, with $A$ bounded away from zero. The smaller terminal disk will be fixed independently of $N$. The recursion is triangular for the integer weight $\omega=2a+b$, at most $2N$.

For $a=0$ take the coefficient of $t^{16b}$ in (D36). It gives $W_{0b}$ with coefficient one. All other terms come from $W_{a'b'}$ with $a'\ge1$ and
$$
                          97a'+16b'+h=16b,\qquad h\ge0 .
$$
Their coefficient is $[t^h]B_*^{a'}$. The weight drop is $(97/16-2)a'+h/16>0$, and the total degree also drops. For $a=1$ use instead the coefficient of $t^{97+16b}$. There is no term with $a'=0$ since $97$ is not a multiple of $16$. The coefficient of $W_{1b}$ is $A(\phi)$, invertible on the disk. Every other term has $a'\ge1$ and satisfies
$$
                           97 a'+16b'+h=97+16 b.
$$
The weight drop is $(97/16-2)(a'-1)+h/16>0$ and the total degree drops. By Cauchy bounds the multiplier for each predecessor in either equation is bounded by $C^{1+a'+h}$, including any division by $A$. With $\omega'$ its weight this is at most $C_1^{\omega-\omega'}$ after increasing the constant. The inhomogeneous term from $f$ costs at most $D C_1^{1+\omega}$ by (D36).

For $a\ge2$ take the coefficient of $u^{a-2}x^b$ in (D35), dividing by $a(a-1)$. The coefficient of $u^i x^m$ in $c_{rjl}$ uses the predecessor
$$
               a'=a-2-i+r,\qquad b'=b-m+j .
$$
Only $0\le i\le a-2,\ 0\le m\le b$ occur. The total degree does not increase since $r+j\le2$, and the weight drop is $4+2i+m-2r-j\ge1$ by $r\le1$ and $r+j\le2$. Analytic coefficient bounds therefore cost at most $C_1^{\omega-\omega'}$. Factors from the derivatives in $u,x$ cost at most $C N^2$. Use angular disks shrinking linearly with the weight from the starting disk to a disk of half the radius at $2N$. The predecessor has a margin at least $c/N$, so its at most two angular derivatives cost at most $C N^2$. There are at most $C N^2$ summands in any equation, since each relevant coefficient index is bounded by a constant times $N$ and the derivative indices have fixed finite choices.

Thus each step uses only predecessors in the triangle $a'+b'\le N$ of strictly lower weight. Induction gives the bound $D(C_2 N)^{C_3(1+\omega)}$ by taking $C_2,C_3$ large enough to dominate $C_1^{\omega-\omega'}$ times the polynomial losses and the number of summands for every positive weight drop. This proves (D37). Using total degree alone without the extra weight on $a$ would not bound the number of successive derivative losses in this way.

### 7. Budget bound and a dual consequence

The full analytic bound for $W$ near the terminal point is $C M$. On a fixed smaller polydisk in $u,x,\phi$ its Taylor tail past total degree $N$ in $u,x$ is at most $C M e^{-cN}$ by geometric summation using the extra radius. The terms of degree at most $N$ are bounded by (D37), allowing a larger constant. This gives on an open complex set in the original Cartesian coordinates
$$
                      |Y|\le C\big(D(CN)^{C N}+ M e^{-cN}\big) .
$$
The transformation to these coordinates is locally analytic and invertible. Propagate this bound to $X_0$ along a fixed chain inside the original holomorphy polydisk of §4. By (D34) and the propagation estimate, for some $C_4>0$,
$$
                     D(CN)^{C N}+ M e^{-cN}\ge c_1 M^{-C_4}.
$$
Take $N=\lceil C_5\log M\rceil$ with $C_5$ sufficiently large so the second term is at most half the right side for $M\ge2$. Substituting (D36) and taking logarithms proves (D33), with constants adjusted for bounded budgets and the discarded large $\delta$ cases.

For a dual version at any $M_0\ge2$, the image of the closed input ball is closed and convex in the Hilbert target by weak compactness. Project $\beta_U$ onto it and normalize the nonzero residual to unit length. The resulting test $\psi$ satisfies
$$
       \Re\langle\beta_U,\psi\rangle\ge
                  \operatorname{dist}(\beta_U,\mathcal T_U\{\|a\|\le M_0\})
                               +M_0\|\mathcal T_U^*\psi\|
$$
by the supporting inequality for the projection and the Hilbert identification. Normalizing its response to one therefore gives a row with transpose norm at most $1/M_0$ and test norm at most the reciprocal of (D33). This last construction uses the operator and genuine data, whereas (D29)–(D32) are explicit kernel rows on possibly sparse orders. Both are tests of the first physical equation on a compact positive-clearance patch, independent of the behavior of the two crossing circles.

