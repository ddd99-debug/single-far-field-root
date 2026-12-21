# A transverse criterion on the entire circle

## 1. Statement

Use the true physical coordinates of **arc-design** before any displacement, in units \(k=1\). Thus \(M\) changes the sign of \(x\), \(p=e^{iz}\), \(z+i y=\rho e^{i\theta}\), and
\[
    t=\rho-b,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2 .
\]
Consider one smooth legal material with own fluid \(a>H(u,\theta)\) in a tube around the entire circle, \(H(0,\theta)=H_u(0,\theta)=0\). The radial opening through \(\theta=0,\ x=0,\ t>0\) for small \(t\) is in the unbounded common exterior. Write \(U_A\) for the actual sound-soft total field and \(V=\Re(\eta U_A)\) with **one fixed unit** \(\eta\). Assume
\[
  \partial_t^j\partial_x V(0,0,\theta)=0
            \quad(j\ge0,\ \theta\in\mathbb R/(2\pi\mathbb Z)) .   \tag{TR1}
\]
The arguments displayed for \(V\) are \(x,t,\theta\). No derivative in a rotating phase is required. All complex mirror jets in **circle-return** imply (TR1).

A cap at scale \(s\) with accuracy index \(N\ge1\) is a graph \(a=q(u,\theta)\), real for real \(u\), smooth and periodic in real \(\theta\), holomorphic in \(|u|<4s\), with
\[
 \begin{split}
    &\sup_{|u|<4s,\theta}\sum_{d=0}^2|\partial_\theta^d q(u,\theta)|
                                                   \le B_qs^2,\\
    &\sup_{|u|\le s,\theta,\ u\ {\rm real}}|H(u,\theta)-q(u,\theta)|
                                                   \le B_q e^{-N}.
 \end{split}                                                       \tag{TR2}
\]
The same holomorphy applies to the indicated angular derivatives. In particular their higher angular norms need not be bounded uniformly. A chain with start \(s_0\) uses such caps at
\[
  s_{i+1}\le s_i/2,\qquad N_i\ge N_0+i,\quad i\ge0 .
\]
The examples below have increasing accuracy indices. Define the effective index and total cost by
\[
   K=\inf_{i\ge0}\frac{N_i}{1+\log(s_0/s_{i+1})},\qquad
   \mathscr B=\sum_{\rm starts} s_0^2 K.                          \tag{TR3}
\]
Use any finite or countable collection of chains with starts decreasing by factors at least two, all sufficiently small. A chain may be a tail of another chain. Apart from the start separation the chains need no consistency.

There are constants \(C,c>0\) such that
\[
 \boxed{\displaystyle
     \mathcal E^2=\|F_A-F_A\circ M\|_{L^2(S^2)}^2
                       \le C\exp(-c\mathscr B).}                  \tag{TR4}
\]
Constants and the cutoff for \(s_0\) can use the tube bounds, \(b,B_q\), a \(C^2\) bound for \(H\), a \(C^3\) bound for the physical \(V\) up to its own wall, and the common exterior path and field priors specified in §6. No prescribed nonzero phase reading, no angular analyticity of \(H\), and no a priori radial bounds between the selected scales appear in (TR2). In particular \(\mathscr B=\infty\) forces the actual complete complex far-field equality. This implication by itself asserts neither equality nor a bound on \(\mathscr B\) for an arbitrary smooth material. **sp16-transverse-cost** gives ways of verifying the hypotheses.

## 2. The cap solution and its conormal

At one scale \(s\), extend \(V\) across its own wall with a bounded \(C^2\) norm and residual
\[
    |(\Delta+1)\widetilde V|\le C(H-a)_+
\]
near the wall. For \(a<H\), take a linear combination of \(V(H+j(H-a),u,\theta)\) for \(j=1,2,3\) with coefficients \(c_j\) satisfying \(\sum c_j(-j)^d=1\) for \(d=0,1,2\). In flattened coordinates the two-jets match. The residual estimate follows by one-sided third derivative bounds. In using these bounds the fixed smooth chart may include its \(C^3\) norm. Alternatively, with only \(C^2\) chart control, the terms with \(H''\) in the residual are sums of bounded second derivatives of the graph times first derivatives of \(V\) evaluated at reflected points. Their coefficients cancel at the foot point, and subtracting the foot values costs \(O(H-a)\). All remaining terms have the same Lipschitz bound in \(a\) at fixed \(u,\theta\).

In \(|u|<s,\ q(u,\theta)<a<s\) solve the homogeneous Helmholtz equation for \(V_s\) with Dirichlet data \(\widetilde V(a,u,\theta)-\widetilde V(q(u,\theta),u,\theta)\). In particular the data on the cap are zero. The thin \(a\)-interval gives coercivity by the one-dimensional Dirichlet Poincaré inequality with bounded cylindrical Jacobian ratios. The weak maximum principle follows by testing positive parts and the same coercivity. The graph error and \(2-a^2/s^2\), a positive barrier with \(-(\Delta+1)(2-a^2/s^2)\ge c/s^2\), give
\[
          |V_s-\widetilde V|\le C e^{-N}.                         \tag{TR5}
\]
Here the estimate on \(\widetilde V(q,\cdot)\) uses \(V(H,\cdot)=0\).

Scale \(A=a/s,\ U=u/s\), put \(\psi(U,\theta)=q(sU,\theta)/s\), and set \(T_s=\sqrt\rho\,V_s\). Before flattening its equation is
\[
 [\partial_A^2+\partial_U^2+
        s^2(1+\rho^{-2}(1/4+\partial_\theta^2))] T_s=0,
                 \qquad \rho=b+s(A+U)/\sqrt2.                    \tag{TR6}
\]
After putting \(Y=A-\psi\), the gradient for the principal form is
\[
  (\partial_Y,\ \partial_U-\psi_U\partial_Y,\
                    s\partial_\theta-s\psi_\theta\partial_Y)
\]
with diagonal coefficients \(1,1,\rho^{-2}\), Jacobian one. Write \(D_s=(\partial_Y,\partial_U,s\partial_\theta)\). On \(0\le Y<1/2,\ |U|<1/2\) the principal matrix is an \(O(s)\) perturbation of \({\rm diag}(1,1,b^{-2})\), also in first \(D_s\) derivatives. In the nondivergence equation every coefficient has \(l\)-th \(U\) derivative bounded by \(C^{l+1}l!\), by (TR2) and Cauchy's estimate. The lower order coefficients are bounded uniformly. All integrations below use \(dY\,dU\,d\theta\).

Here are details of the uniform estimate at \(Y=0\). For a compactly supported cutoff times a function with zero trace there, Plancherel after odd extension in \(Y\) bounds \(\|D_s^2 f\|_2\) by a constant times the \(L^2\) norm of the constant diagonal operator applied to \(f\). The Fourier frequencies in the last slot are \(s\ell\), \(\ell\in\mathbb Z\). Absorb the small principal perturbation, and control first derivatives by \(\epsilon\|D_s^2 f\|_2+C_\epsilon\|f\|_2\). Smoothness on this local patch for each fixed \(s>0\) follows from ordinary local Dirichlet regularity, or by difference quotients in \(U,\theta\) in the divergence equation followed by solving for \(\partial_Y^2\). No uniform high regularity is invoked there. A cutoff energy test in the divergence equation and (TR5) bound the first derivatives locally. Thus for some \(R_0<1/2\)
\[
 A_k(R)=\sum_{d=0}^2\|D_s^d\partial_U^k T_s\|_{L^2(0<Y<R,\, |U|<R,\,S^1)},
                   \qquad A_0(R_0)\le C .
\]
All traces \(\partial_U^k T_s\) vanish at \(Y=0\). Apply the same estimate to a cutoff of \(\partial_U^k T_s\) on \(R<R'<R_0\) and write \(d=R'-R\). The differentiated coefficients and cutoff give, for \(k\ge2\),
\[
 A_k(R)\le C\left(d^{-1} A_{k-1}(R')+d^{-2}A_{k-2}(R')
       +\sum_{l=1}^k {k\choose l} C^{l}l! A_{k-l}(R')\right).
\]
For \(k=1\), on a slightly larger \(R_0\) patch the \(H^2\) bound for \(T_s\) is available by shrinking \(R_0\) once. Use a fixed gap there to bound \(A_1(R_0)\). For \(k\ge2\) take \(d=(R_0-R)/(k+1)\). Substitution proves \(A_k(R)\le C_0 B^k k!(R_0-R)^{-k}\) by induction. Indeed the change of radii costs at most \((1+1/k)^k\), and the two cutoff terms cost a constant times \(B^{-1}+B^{-2}\) of the proposed bound. The commutator costs \(C\sum_{l\ge1}(C/B)^l\). Choose \(B\) large.

Consequently
\[
    Q(U,\theta)=(1+\psi_U^2+s^2\rho^{-2}\psi_\theta^2)
                          \partial_Y T_s(0,U,\theta)              \tag{TR7}
\]
is holomorphic in \(|U|<c_0\) with values in \(L^2(S^1)\), norm at most \(C\). Indeed take the trace in \(Y\), then the one-dimensional Sobolev estimate in \(U\) with one more derivative, absorbing \(k+1\) in an exponential. Taylor's integral formula yields the asserted holomorphy. This argument does not differentiate \(\theta\) to growing order.

## 3. Continuation after angular integration

Extend \(T_s\) by zero through its cap. On a small fixed real meridian disk its angular Fourier coefficient \(T_{s,\ell}\), with convention \((2\pi)^{-1}\int e^{-i\ell\theta}\cdot\,d\theta\), has distributional equation
\[
 (\partial_A^2+\partial_U^2+q_\ell)T_{s,\ell}
   =\operatorname{avg}_{\theta} e^{-i\ell\theta}
                 Q(U,\theta)\delta(A-\psi(U,\theta)),
    \qquad q_\ell=s^2(1+(1/4-\ell^2)/\rho^2).                  \tag{TR8}
\]
Indeed the distributional source is the upward conormal times the graph measure over \(U,\theta\), yielding exactly (TR7) since the flattened tangential derivatives vanish there. The coefficient \(\rho\) in (TR6) is independent of \(\theta\). All angular fluxes in (TR8) have thus been retained.

For clarity we construct the two-dimensional kernel for the **source** variable. Use \(z'=U+iA,\ w'=U-iA\) and parameters \(\zeta=U_0+iA_0,\ \xi=U_0-iA_0\) for the observation. The variables in each complex pair are independent after complexification. On small fixed concentric bidisks the potential is holomorphic with norm \(O(s^2(1+|\ell|)^2)\). Let \(I\) denote successive integrations from \(\zeta\) to \(z'\) and from \(\xi\) to \(w'\) along segments. The solution
\[
                 B=1-I(q_\ell B)/4
\]
is holomorphic in all four arguments and bounded by \(C\exp(Cs|\ell|)\). In fact the iterate at depth \(j\) is bounded by \((C s(1+|\ell|))^{2j}/(j!)^2\). The restrictions to \(z'=\zeta\) and \(w'=\xi\) are one. Hence
\[
      R=\frac1\pi\left(\frac{B_{z'}}{w'-\xi}
                         +\frac{B_{w'}}{z'-\zeta}\right)
\]
is holomorphic and has the same type of bound on smaller bidisks by Cauchy. The kernel
\[
  \mathcal K=\frac{B}{4\pi}\big(\log(z'-\zeta)+\log(w'-\xi)\big)+E,
              \qquad E=-I(R+q_\ell E)/4                          \tag{TR9}
\]
has analytic factors \(B,E\) bounded by \(C\exp(Cs|\ell|)\), using the same iteration. For real source and observation the sum of logarithms is the real log of the squared distance. The kernel has source operator \(4\partial_{z'}\partial_{w'}+q_\ell\) equal to the unit delta. The log term gives that delta with coefficient \(B(\zeta,\xi)=1\) plus \(R\) by differentiation off the diagonal and the local log flux. The correction cancels \(R\).

Multiply (TR8) by a fixed smooth meridian cutoff equal to one near zero and recover the cutoff solution by pairing its source with (TR9). This follows by integration by parts for real observations on the fluid side separated from the graph. The derivatives in the cutoff commutator can be moved onto the kernel and cutoff, so (TR5) suffices there. This part is holomorphic in the observation on a smaller bidisk with bound \(C\exp(Cs|\ell|)\), since source and observation stay separated and a local analytic branch of the log of squared distance agrees with its real value. The same holds for the part of the graph source outside \(|U|\le h\), taking \(h<c_0/4\) fixed so that the cutoff is one on that inner graph. For the separated graph terms a uniform conormal bound on the local patch follows from §2, taking the cutoff inside the corresponding trace patch.

For the remaining graph integral, \(z'=U+i\psi(U,\theta)\), \(w'=U-i\psi(U,\theta)\). The integrand apart from the logs is holomorphic in \(U\) after angular integration by (TR7) and bounded multiplier holomorphy. Start with real \(A_0\) near \(h/32,\ |U_0|<h/64\), and small enough \(s\) that \(|\psi|\le h/1000\) in the required disk. Split the logs into lower and upper half-plane branches. Move the \(U\)-integral for \(\log(z'-\zeta)\) from \([-h,h]\) to the broken line with the same endpoints and long horizontal edge at imaginary part \(-h/3\). For \(\log(w'-\xi)\) use \(+h/3\). The initial signs of the imaginary parts are preserved throughout these respective homotopies. The \(L^2_\theta\) conormal can be paired with the holomorphic multipliers on each contour, so ordinary Cauchy deformation applies to the resulting scalar integral. On the deformed contours the arguments stay uniformly away from zero for complex \(|A_0|,|U_0|<h/12\). The logarithm branches continued from the starting values are bounded uniformly there, for instance by expanding around the starting values on the long and short edges separately. The term \(E\) needs no deformation.

We have proved a continuation with bound
\[
 \sup_{|a|,|u|<c_1s} |T_{s,\ell}(a,u)|\le C e^{Cs|\ell|}.         \tag{TR10}
\]
Here the Fourier mode in unscaled physical coordinates denotes the analytic function agreeing with the positive-side solution. Equality extends from the starting observations to the connected real region above all cap graphs inside this bidisk by real analyticity of interior solutions, reducing \(c_1\) if necessary. In particular the positive diagonal \(a=u=t/\sqrt2\) for \(C s^2<t<c_1 s\) lies there. The analytic function need not coincide below the graph with the zero extension used for the calculation.

## 4. Telescoping a transverse row

For each chain and each \(\ell\) put
\[
   d_i(t)=e^{-|\ell|}
        \partial_x \left(T_{s_i,\ell}/\sqrt{\rho}\right)(0,t),
 \qquad
   d(t)=e^{-|\ell|}\operatorname{avg}_{\theta}
                           e^{-i\ell\theta}\partial_x V(0,t,\theta).
\]
In this notation \(\partial_x\) is taken at fixed \(t\), equal to \((\partial_u-\partial_a)/\sqrt2\). By (TR10) and Cauchy, \(d_i\) is holomorphic on \(|t|<c_2 s_i\) with norm at most \(C/s_i\), uniformly in \(\ell\), taking all starts suitably small. We may suppose \(K\) exceeds a sufficiently large fixed constant, treating bounded \(K\) by the uniform physical estimate of §5. For \(t\) in \([\gamma s_{i+1},2\gamma s_{i+1}]\) with fixed small \(\gamma\), the original wall lies well below the observation, whereas a cap satisfying (TR2) alone might have a vertical offset \(O(s_i^2)\). We therefore distinguish two cases when comparing successive caps.

* If \(s_0\ge e^{-N_0/K_*}\) for a sufficiently large constant \(K_*\) and \(K\ge K_*\), then
\[
           \log(1/s_{i+1})\le N_0/K_*+N_i/K\le 2N_i/K_*.
\]
By (TR2), \(q_i\) and \(q_{i+1}\) on the relevant real intervals are bounded above by \(C u^2+B_q e^{-N_i}\). This places real balls of radius \(c s_{i+1}\) around those observations in all three fluids by taking \(K_*\) and then the fixed lower cutoff for \(N_0\) large. For agreement with the continuation in (TR10), use the connected upper region of the cap. Along the positive diagonal all the way from these \(t\)'s to the starting positive patch the same inequality \(q_i\le C u^2+B_qe^{-N_i}\) applies. By (TR5) and the interior gradient estimate,
\[
 \sup_{[\gamma s_{i+1},2\gamma s_{i+1}]}
       (|d_i-d|+|d_{i+1}-d|)\le C s_{i+1}^{-1} e^{-N_i}.         \tag{TR11}
\]
* If \(\log(1/s_0)>N_0/K_*\), we discard the start. Its \(s_0^2K\) is at most \(K_*s_0^2\log(1/s_0)\), summable over the allowed starts. Bounded \(K\) also costs a bounded total. All such omissions are absorbed in \(C\) in (TR4).

We recall the elementary interpolation used next. If a holomorphic function on \(|z|<1\) is bounded by \(B\), and by \(B\epsilon\) on \([\gamma',2\gamma']\) for a sufficiently small fixed \(\gamma'>0\), its supremum on \(|z|\le\gamma'\) is bounded by \(CB\epsilon^\alpha\) with \(\alpha>0\) fixed. For a degree \(l\) polynomial, interpolation at \(l+1\) equally spaced points of the interval costs at most \(C_1^l\) there, since the denominators are \((\gamma'/l)^l j!(l-j)!\) and the numerators at most \((3\gamma')^l\). Apply this to the Taylor truncation, whose tail on \(|z|\le 2\gamma'\) is \(O(B(2\gamma')^{l+1})\). Choose \(2C_1\gamma'<1/2\), then \(l\) proportional to \(\log(1/\epsilon)\) with a small constant. This proves the claim, with trivial adjustment at bounded \(\log(1/\epsilon)\).

Apply the claim at \(c_2s_{i+1}\) with \(\gamma\) chosen accordingly. Thus
\[
 \sup_{|t|\le c_3s_{i+1}} |d_i(t)-d_{i+1}(t)|
                       \le C s_{i+1}^{-1} e^{-cN_i}.             \tag{TR12}
\]
For each \(0\le j\le\varepsilon K\), using \(s_0/s_{i+1}\le e^{N_i/K}\), the coefficient differences of degree \(j\) at zero satisfy
\[
   |[t^j](d_i-d_{i+1})|
       \le C s_0^{-1}(c_3s_0)^{-j}e^{-cN_i/2},                  \tag{TR13}
\]
by decreasing \(\varepsilon\) and increasing \(K_*\). Their sum converges with \(e^{-c'N_0}\) in place of \(e^{-cN_i/2}\).

The limits of these coefficients through degree \(k=\lfloor\varepsilon K\rfloor-1\) are zero. To see the necessary uniformity, write \(d_i=d_0-\sum_{h<i}(d_h-d_{h+1})\). On \(|t|\le c_3s_i/2\) the geometric remainders of the terms after degree \(k\) are bounded by
\[
    C s_0^{-1}\left(\frac{|t|}{c_3s_0}\right)^{k+1}
      \left(1+\sum_{h<i} e^{-cN_h/2}\right)
\]
by (TR12) with the same conversion as in (TR13) at \(j=k+1\), decreasing \(c_3\) within the \(d_0\) radius. At \(t=c_3s_i/4\) the error \(d_i-d\) is \(O(s_i^{-1}e^{-N_i})\) by the interior estimate as in (TR11). This is \(o(s_i^k)\), since \(\log(s_0/s_i)\le N_i/K\) and \(s_0\) is now fixed. The tails of (TR13) beyond \(i-1\) are also \(o(s_i^k)\) after multiplication by the corresponding powers of \(t\). Indeed \(N_h\ge K\log(s_0/s_i)\) for \(h\ge i\), and the remaining half exponent is summable. Decrease \(\varepsilon\) once for this comparison. By (TR1) the smooth true \(d\) is \(o(t^k)\). Hence the limiting polynomial of degree at most \(k\) is \(o(t^k)\) along this positive sequence, which forces all its coefficients to vanish.

Now (TR13) bounds the first \(k+1\) coefficients of \(d_0\), and its analytic norm bounds the tail. Thus
\[
           \sup_{|t|\le c_4s_0}|d_0(t)|
                            \le C s_0^{-1}e^{-cK}                \tag{TR14}
\]
for a fixed \(0<c_4<c_3/2\). The argument needed no uniform bound on the high derivatives of the actual field. The loss in (TR3) accounts for arbitrarily large gaps between neighboring scales.

## 5. Boundary windows in the physical half-plane

For \(\Re w>0\) take the principal square root and write
\[
  \tau=(D_1+\sqrt w)^{-1},\qquad
  f_\ell(w)=\operatorname{avg}_\theta e^{-i\ell\theta}
                          \partial_x V(0,\tau,\theta).           \tag{TR15}
\]
Here and below the continuation in \(\tau\) is that of the actual field. Take \(D_1\) large and fixed. At fixed \(\theta\) write \(e_\rho,e_\theta\) for the orthonormal polar frame in the \(y,z\) plane, and \(\tau=\tau_1+i\tau_2\). The disk centered at \((b+\tau_1)e_\rho\), perpendicular to \(e_\rho\) with radius \(|\tau_2|\), has \(t\ge\tau_1\). On it
\[
      a\ge (\tau_1-|\tau_2|)/\sqrt2
              \ge D_1|\tau|^2/\sqrt2,\qquad |u|\le C|\tau|.
\]
Thus it is in the true fluid with clearance \(c|\tau|^2\) by the uniform quadratic bound on \(H\). For \(G=\partial_x V\), put
\[
  Y_\omega=(b+\tau_1)e_\rho+\tau_2(\omega_1 e_x+\omega_2 e_\theta).
\]
The holomorphic value used in (TR15) is
\[
  \partial_{\tau_2}\!\left[\tau_2\operatorname{avg}_{S^2}
                e^{\tau_2\omega_3}G(Y_\omega)\right]
  +i\tau_2\operatorname{avg}_{S^2}
                e^{\tau_2\omega_3}\partial_{e_\rho}G(Y_\omega).
                                                                    \tag{TR16}
\]
This is (AC4) of **sp12-center-v2** with the corresponding frame. The ordinary wave formula in the two transverse directions and one auxiliary direction with exponential factor gives the imaginary-time Cauchy data by \((\Delta+1)G=0\). Equivalently expand the spherical average at zero to obtain the holomorphic Taylor series, and continue the Cauchy–Riemann identity by real analyticity on the disks down to \(\tau_2=0\). This proves bounded holomorphy in (TR15), uniformly over all \(\ell\), up to finite boundary values by the same clearance. Only fixed low field derivatives enter.

Choose a fixed large \(A_*>0\) so that on a window
\[
                 w=iv,\qquad A_*/s_0^2\le v\le 2A_*/s_0^2       \tag{TR17}
\]
we have \(|\tau|\le c_4s_0/2\) and the disks are strictly within the cap coordinate box. Also \(|\tau|\ge c s_0\) for all small enough starts. They lie in the cap fluid for \(s=s_0\) as well, since we kept only starts with \(e^{-N_0}\le s_0^{K_*}\). This applies also to the subdisks as \(\tau_2\) goes to zero with \(\tau_1\) fixed. The angular average of the continued cap derivative, damped by \(e^{-|\ell|}\), equals \(d_0(\tau)\) by agreement on a real interval and analytic continuation on those subdisks. The difference between the two real solutions on the disks with collars of radius \(c s_0^2\) is \(O(e^{-N_0})\) by (TR5). The first two interior derivative estimates and (TR16) cost at most \(C s_0^{-4}\). It follows from (TR14) that
\[
          |e^{-|\ell|} f_\ell(iv)|\le C s_0^{-4} e^{-cK}
                                            \quad\text{on (TR17)}. \tag{TR18}
\]

The windows are disjoint, and their harmonic measures at \(|w-1|\le1/4\) are comparable to \(s_0^2\), by the half-plane Poisson kernel. The maximum principle for \(\log|e^{-|\ell|}f_\ell|\), using any finite number of windows, gives
\[
                   |f_\ell(w)|\le C e^{|\ell|-c\mathscr B}
                         \qquad (|w-1|\le1/4).                    \tag{TR19}
\]
Indeed use the uniform upper bound on the complement and (TR18) on the windows. The costs \(\sum s_0^2(1+\log(1/s_0))\) are bounded. The principle follows, for example, by the disk submean inequality after mapping the chosen point to zero and taking the boundary limit with the uniform upper bound. Take increasing finite subsums for an infinite family.

## 6. Removal of the damping and the outgoing estimate

At \(t_*=(D_1+1)^{-1}\) the real circle in the mirror plane has a uniform neighborhood in the fluid. The local Helmholtz interior estimate gives a holomorphic extension of \(\partial_x V\) with bounded norm for \(|t-t_*|\le d_*,\ |\Im\theta|\le d_*\) for some \(d_*>0\). One direct proof uses the harmonic lift \(e^v\partial_x V\) and the Poisson formula on real four-dimensional balls of fixed radius there. The Poisson kernel denominator is nonzero on a fixed smaller complex ball and the polar substitution is uniformly analytic. Shrink \(d_*\) so that \(|(1/t-D_1)^2-1|\le1/4\). Fourier contour translation then gives \(|f_\ell|\le C e^{-d_*|\ell|/2}\) on this smaller complex \(t\)-disk. The geometric interpolation of this bound with (TR19), using a sufficiently small fixed positive power of (TR19), gives
\[
              |f_\ell|\le C e^{-c\mathscr B-c'|\ell|},\qquad c'>0.
\]
The series now yields a bound \(C e^{-c\mathscr B}\) for \(\partial_x V\) in a fixed complex neighborhood in the mirror plane of \(Y_0=(b+t_*)e_z\). The Cartesian tangential coordinates there are analytic polar substitutions in either direction.

For completeness take \(r>0\) sufficiently small for the latter neighborhood and the Cauchy formula below. Suppose an enclosing sphere of radius \(R\) has chains of length at most \(J\) from \(Y_0\) ending within \(r/2\) of each point, with steps at most \(r/2\) and balls of radius \(4r\) in the unbounded common exterior. Fix a bound on \(|\mathcal W|=|\eta(U_A-U_A\circ M)|\) on all these balls. Such priors are available on each fixed exposed geometry by connectedness and compactness, as in **sp12-farfield**. Uniform estimates for families require common priors.

The real difference \(V_\Delta=\Re\mathcal W\) has mirror Cauchy data \(0,2G\), where \(G=\partial_x V\) on the mirror. Its value for real \((x,y,z)\) near \(Y_0\) is
\[
       2x\,\operatorname{avg}_{S^2}
                     G(y+i x\omega_1,z+i x\omega_2)\cos(x\omega_3).
\]
Indeed the coefficient after factoring \(2x\) at degree \(2j\) is \((-1)^j(\partial_y^2+\partial_z^2+1)^jG/(2j+1)!\) by the spherical moments. Hence \(V_\Delta=O(e^{-c\mathscr B})\) on the starting ball of radius \(r\). By the homogeneous harmonic expansion of \(e^v V_\Delta\), the root mean square on spheres of radii \(r,2r,4r\) satisfies geometric interpolation. The mean value estimate on balls of radius \(r/2\) then bounds the supremum on the next ball of radius \(r\) by \(C\) times the square root of that on the previous ball. After at most \(J\) steps, \(V_\Delta,\partial_\nu V_\Delta\) on the sphere are \(O(e^{-c2^{-J}\mathscr B})\), using the fixed interior gradient estimate. The imaginary component \(J_\Delta\) and its gradient are bounded by the path priors. The coefficient-one incidence cancels under the reflection, and the outgoing flux identity gives
\[
 \frac{\mathcal E^2}{16\pi^2}
   =\int_{|X|=R}(V_\Delta\partial_\nu J_\Delta-
                                  J_\Delta\partial_\nu V_\Delta)\,dS
\]
with far-field convention \(e^{i|X|}/(4\pi|X|)\). This follows by the conserved imaginary Green flux from that sphere to infinity. The estimates prove (TR4).
