# Transmitting the exterior plane condition across the buried overlap

HM author proof. We give a local hypothesis on a single strip of the true wall and then impose it in the resonant bay with a wide hidden opening. It forces a zero derivative on the *whole* hidden aperture under the hypothesis of a true return. The physical pressure in this construction requires a strictly positive pairing with that derivative. The rest of the returning chamber may fold backwards, exceed the wavelength in all directions and have arbitrary spectrum.

This obstruction concerns simultaneous solution of the two equations (4). We do not prove that a general negative solution with merely an impedance input on the aperture admits the continuation used below. In particular we draw no separate range conclusion for $T$ here.

## 1. Physical statement

Use the coordinates and notation of [rooms-bay.md](rooms-bay.md), with $M(x,y,z)=(-x,y,z)$, $B=MA$ and the coefficient-one incident plane $e^{ikz}$. Let $Q_-$ have the exposed face $\Sigma$, true wall $\Gamma_-$ and connected aperture $I$ of the question. Assume it is Lipschitz and piecewise smooth, with $n$ its outward normal. Suppose $n_x\ge0$ on the regular part of $\Gamma_-$. The physical envelope solution $Z=U_O[p]$ has pressure $\beta=\partial_n Z$ on $\Sigma$. Suppose a smooth compactly supported stencil $0\le\pi_0\le1$ on the open face, equal to one on its portion with $n_x<0$, satisfies
\[
       B_0=\int_\Sigma \pi_0(-x)n_x|\beta|^2\,dS>0.                \tag{L1}
\]
Here $\pi_0(-x)$ means the product of $\pi_0$ and $-x$. We use $Z$ only for the envelope solution. The long coordinate of the wall strip below is denoted by $v$.

Assume a strip as in §2 on the physical wall of $A$, joining a plane patch of $E$ to one of $I$. **Then the complete complex far fields differ.** No further condition on the positive chamber is used, provided the body remains legal and the interfaces, exposure, strip and hidden aperture have the stated properties.

In fact by covariance, Rellich and unique continuation, equality implies $U_A(X)=U_A(MX)$ in $E$ and the common field is $Z$ there. The derivative $\partial_x U_A$ vanishes on the exterior plane patch. By §§2–5 this derivative then vanishes on a nonempty relatively open subset of $I$. The aperture is in the open own fluid. Real analyticity and connectedness give
\[
                      h_I=\partial_x U_A|_I=0 .                   \tag{L2}
\]
In particular both physical branches would agree in the hidden component meeting $I$, by their zero difference and zero derivative on the plane and continuation. This conclusion is obtained only after crossing the strip.

On $Q_-$ write $w=U_A$, $g_I=w|_I$. The field is smooth on its own fluid side up to the actual wall. It vanishes on $\Sigma,\Gamma_-$ and has derivative $\beta$ on the former. Use
\[
 \mathcal J=2\operatorname{Re}(\bar w_x\nabla w)
              -e_x(|\nabla w|^2-k^2|w|^2).
\]
Its divergence is zero and $\mathcal J\cdot n=n_x|\partial_nw|^2$ on zero faces. Integration of $\operatorname{div}((-x)\mathcal J)$ and Green's formula give
\[
 \operatorname{Re}\int_I h_I\bar g_I
    =2\|w_x\|_{L^2(Q_-)}^2+
         \int_{\Sigma\cup\Gamma_-}(-x)n_x|\partial_nw|^2
    \ge 2\|w_x\|_{L^2(Q_-)}^2+B_0.                                \tag{L3}
\]
There is no flux term on the aperture in the weighted divergence. The pairings there come from the unweighted energy. Smoothness of the true field allows these identities directly. This is the zero-cut case of the sign calculation in [rooms-overhang.md](rooms-overhang.md), and contradicts (L2). We will obtain (L1) using the actual incident plane, without selecting either room's Cauchy data.

### A quantitative pressure separation after the strip test

When $h_I=0$, all possible lower restrictions belong to the single negative mixed eigenspace. This entire space has a uniform pressure separation on the stencil. Put $m_\pm=(\pi_0(-x)n_x)_\pm$, with the two parts nonnegative. For any such lower mode with conormal $q$ on the stencil,
\[
            \|\sqrt{m_+} q\|_2 \le \|\sqrt{m_-} q\|_2 .
\]
For a mode not known to arise as a smooth physical field, the inequality follows from the one-sided variation for (P9) in [rooms-overhang.md](rooms-overhang.md) on the negative room. Specifically take $l=(1-\pi_0)(-x)$ with the stencil extended near its compact support off the true wall. Use a compact cutoff equal to one on the closed room for the map coefficient if necessary. The inward map $X\mapsto X-t l(X)e_x$ fixes the aperture and the lower endpoints of almost all fibers. The transported mode belongs to the same mixed form space. For small positive $t$ the energy difference is at least minus $k^2$ times the squared $L^2$ change by the mixed equation. The latter squared change is $O(t^2)$, by integrating the derivative under the maps, extending across the aperture by reflection and by zero through the zero faces. Thus $\int_{Q_-}\mathcal J\cdot\nabla l\ge0$ by the first variation. The full weight $-x$ gives $-2\|w_x\|^2$ since the mixed energy is zero. Their difference localizes to the stencil, where the mode is smooth and the divergence formula gives the signed pressure bound. This uses the graph and compact-stencil geometry in the constructed bodies.

For example, on the subspace of vectors $\sqrt{m_-}q$ define $D(\sqrt{m_-}q)=\sqrt{m_+}q$ and extend by zero on the orthogonal complement. This is a well-defined contraction by the inequality applied to all linear combinations and the finite dimensionality. The functional
\[
    q\longmapsto \left\langle
        \sqrt{m_+}q-D(\sqrt{m_-}q),\sqrt{m_+}\beta\right\rangle
\]
with the first slot linear annihilates the entire mixed pressure space. Its real part at $\beta$ is at least
$\|\sqrt{m_+}\beta\|_2(\|\sqrt{m_+}\beta\|_2-\|\sqrt{m_-}\beta\|_2)>0$.
This tests only the lower space selected by the true return and strip argument. It is not an annihilator of the unrestricted $T$.

## 2. A sufficient strip condition

Take a similarity preserving the two sides of the plane, using $X=x/\delta$, with $Y,v$ orthonormal in-plane coordinates at the same scale and with arbitrary in-plane origin. We require $k\delta\le1$. In this chart the true wall is
\[
 X=\Phi(Y,v),\qquad |Y|,|v|<4L ,
\]
with the full open strip $-4L<X-\Phi(Y,v)<0$ on the own fluid side. On the surface the solution has zero value. Both are statements about a single patch and its open lower collar. Write
\[
             P(Y)=\tfrac12(Y^2-1)+\tfrac1{10}(Y^2-1)^2 .
\]

Fix a finite bound $K\ge100$. The following assertion holds for sufficiently large $L=L(K)$ and sufficiently small $\eta>0$. The constants can be chosen before selecting a physical member.

* For real $|Y|\le4L$ the graph has a holomorphic extension in $|v|<8L$, smooth in $Y$ there, with $|\Phi_Y|+|\Phi_v|\le K$. On smaller closed sets we require bounded derivatives of each fixed order for the individual graph.
* It is jointly holomorphic on a neighborhood of $|\operatorname{Re}Y|\le1.70$, $|\operatorname{Im}Y|\le0.60$, $|v|\le 7L$, with $|\Phi-P|\le\eta$ there.
* For real $|v|<1$, on $X=0$ near $Y=1.005$ one is in $E$ and near $Y=-1.005$ in $I$. These can equivalently be required on sufficiently small open neighborhoods of the two centers at $v=0$.

**Strip assertion.** If a smooth own-fluid Helmholtz solution, smooth up to this Dirichlet patch, has $\partial_X U=0$ on the indicated exterior plane neighborhood, its derivative vanishes also on a nonempty open plane patch in $I$.

A fixed longitudinal analytic width is important. Local analytic boundary regularity without a radius estimate does not give this assertion. We prove the needed estimate, retaining three spatial variables.

## 3. Null coordinates through the wall

We construct coordinates $s,t,v$ that leave $v$ unchanged and send the real wall to $t=0$. For the unperturbed surface use
\[
                Y+iX=\psi(s+it),\qquad \psi(w)=w+iP(w).
\]
We will use $|s|\le1.01$ and $|t|\le T=0.55$. On this rectangle
\[
 \operatorname{Re}\psi'(s+it)=1-(0.6+1.2s^2)t+0.4t^3>0.06.
\]
The minimum for $t\ge0$ occurs at the outer values of $|s|,t$, and for $t\le0$ the expression is at least one. Integration along segments gives injectivity. These inequalities with a slightly reduced lower bound hold on a slightly larger closed rectangle. The signs of $X-P(Y)$ and $t$ coincide. Indeed $X$ increases with $t$ and $Y=s(1-(0.6+0.4s^2)t+0.4t^3)$ decreases in absolute value as $t$ increases, except at $s=0$. Also $|Y|<1.55$. At $t=T$ the value of $X$ is positive for every $s$, since
\[
         X(s,T)=T-0.4-0.3T^2+0.1T^4+(0.3-0.6T^2)s^2+0.1s^4>0 .
\]
At $t=-T$ it is strictly negative throughout, using $P(s)\le P(1.01)$ and the lower bound one on $\partial_t X$ there and up to $t=0$.

Here is the perturbation of these coordinates. Use bilinear complex dot products. At $(\Phi(a,b),a,b)$ take the two null covectors
\[
 \mathcal P_\pm=(p_\pm,1-p_\pm\Phi_a,-p_\pm\Phi_b),\qquad
 p_\pm=\frac{\Phi_a\pm i\sqrt{1+\Phi_b^2}}
                   {1+\Phi_a^2+\Phi_b^2}.
\]
The square root is close to one. Put $a_\pm=s\pm it$ and solve for $X,Y,b_+,b_-$ from
\[
 \begin{split}
 Y&=a_\pm+(X-\Phi(a_\pm,b_\pm))(1/p_\pm-\Phi_a(a_\pm,b_\pm)),\\
 v&=b_\pm-(X-\Phi(a_\pm,b_\pm))\Phi_b(a_\pm,b_\pm).
 \end{split}                                                     \tag{L4}
\]
For $\Phi=P$ the two factors in the first line are $\mp i$ in the position $1/p_\pm-\Phi_a$, and $b_\pm=v$. The two first equations are the independent equations for $Y\pm iX$.

We need the chart for complex $s+i\sigma$ in place of $s$, with $s,\sigma,t$ real and
\[
         |s|\le1.01,\qquad |\sigma|+|t|\le T,\qquad |v|\le6L.     \tag{L5}
\]
Indeed the two parameters $a_\pm$ stay in the same complex rectangle. The derivatives of $\psi$ and its conjugate polynomial are bounded away from zero there, so $1+P'(a_\pm)^2$ is bounded away from zero. Cauchy estimates on slightly larger sets and the assumed closeness give the same nonvanishing for the perturbed denominators. At the model the Jacobian for the four unknowns in (L4) has an inverse of bounded norm. Thus there is a unique small perturbation of the model solution, holomorphic on a neighborhood of (L5), uniformly close with any fixed finite number of derivatives as $\eta\to0$. Explicitly, one can subtract the model solution, including $v$ in the last two coordinates, and use the model inverse for a contraction in a fixed small ball. This gives a uniform choice for large $L$ and compatibility on all overlaps. The coordinate Jacobian in $s,t,v$ also stays invertible, because the model determinant up to sign is the product of the two nonzero meridian derivatives.

For real arguments the chart is real by uniqueness. At $t=0$ it is precisely $(X,Y,v)=(\Phi(s,v),s,v)$. The $t$ sign test, the upper and lower endpoint signs for $X$, and $\partial_t X>0$ persist. For the first sign test use the strictly positive derivative of $X-\Phi(Y,v)$ at zero and the strict signs away from zero. Injectivity on the real rectangle at each real $v$ follows from the uniform lower Lipschitz bound at the model and $C^1$ closeness.

The construction makes $s\pm it$ null functions in physical coordinates. In fact (L4) is the equation
\[
       (X,Y,v)=(\Phi(a,b),a,b)+\lambda\mathcal P_\pm
\]
with $\lambda=(X-\Phi)/p_\pm$. The dot product of $\mathcal P_\pm$ with the differential of the right side is $da$, since $\mathcal P_\pm^2=0$ and $\mathcal P_\pm\cdot d\mathcal P_\pm=0$. Thus $\nabla(s\pm it)=\mathcal P_\pm$. This gives $\nabla s\cdot\nabla t=0$ and $\nabla s\cdot\nabla s=\nabla t\cdot\nabla t$, and their common square stays nonzero also on (L5) by the model bound.

Writing $u$ for the pullback of $U$ to the real lower collar, the physical equation divided by that common square is
\[
 u_{ss}+u_{tt}+A u_{sv}+B u_{tv}+C u_{vv}
                  +D u_s+E_1 u_t+F u_v+G u=0.                  \tag{L6}
\]
Here the coefficients of the mixed terms are twice the respective gradient dot products divided by the common square. The other second order coefficient uses $\nabla v\cdot\nabla v=1$, the first order terms are the coordinate Laplacians divided by the square, and $G$ comes from $(k\delta)^2$. All coefficients are holomorphic and bounded by a fixed number on (L5), independently of large $L$ and sufficiently small $\eta$. This is why the coordinate equations matter. A straight graph flattening in general leaves meridian second derivatives in the error.

## 4. Analytic estimates in the long coordinate

For the real $s,t$ of §3 with $-T\le t\le0$ the function $u(s,t,v)$ and all its fixed-order $s,t$ derivatives extend holomorphically in $v$ to $|v|<c L$, with $c>0$ depending only on the coefficient bounds below. Norms on smaller closed sets may depend on the physical solution and on the individual smooth graph. No smallness of those norms is needed.

First use real coordinates $(\xi,\rho,v)=(X-\Phi(Y,v),Y,v)$ on the large half box. We adjust this parametrization so that on the small rectangle it uses exactly the chart of §3 at each $v$. Let
\[
 H_\Phi(s,t,v)=(X(s,t,v)-\Phi(Y(s,t,v),v),Y(s,t,v)),
 \qquad H_0(s,t)=H_P(s,t).
\]
On a slightly enlarged real $s,t$ rectangle these are defined also for complex $|v|\le 5L$. For the composition with $\Phi$ use the real model bound $|Y|<1.55$ and the small complex perturbation. In the large flattened box precompose its map to physical space by the following near-identity change of $(\xi,\rho)$, leaving $v$ fixed:
\[
          \operatorname{Id}+
              \chi\, (H_\Phi-H_0)\circ H_0^{-1}.
\]
Here $\chi$ is one on the $H_0$ image of the small rectangle and supported in the image of a slightly larger one. Both images include a collar on either side of $t=0$. The displacement in the first component vanishes at $\xi=0$. The real map is a diffeomorphism preserving the half box by the small $C^1$ bound and compact support in these two coordinates. Its derivatives of order one are bounded also in complex $v$ and its Jacobian stays near one there. Throughout the cutoff support the perturbed second coordinate remains in the joint holomorphic rectangle even at complex $v$, so composing the original graph shear with this change is legitimate there. Outside the support the second coordinate stays real. This device avoids composing a merely $H^1$ analytic family with complex spatial displacements.

The solution $V$ pulled back by this combined map satisfies
\[
          \operatorname{div}(a\nabla V)+b V=0,\qquad V|_{\xi=0}=0
\]
on the half box. The coefficients are $a=|\det D\Psi|D\Psi^{-1}D\Psi^{-\top}$ and $b=(k\delta)^2|\det D\Psi|$ for the combined real map $\Psi$, with the sign of the determinant fixed when extended holomorphically. The ellipticity and boundedness on the real box are uniform. On the real half box of size $3L$ the coefficients have
\[
       |\partial_v^j a|+|\partial_v^j b|\le C j! L^{-j}.          \tag{L7}
\]
Here and below a half box of size $r$ has $-r<\xi<0$ and $|\rho|,|v|<r$. The estimate follows by Cauchy on the $v$ disks, using the first derivative bound $K$ for the large graph shear. Take the cutoff and perturbation threshold fixed as in §3. Constants depend on $K$ but may be chosen independently of $L$.

Here is the differentiation argument. For a fixed integer $m\ge L$ take $r_j=3L-jL/m$, $0\le j\le m$, and $N_j=\|\partial_v^j V\|_{H^1(r_j)}$. A cutoff equal to one on the $j$-th box, supported up to the flat face in the previous one with gradient at most $C m/L$, gives for $j\ge1$
\[
        N_j\le C (m/L)N_{j-1}+
                         C\sum_{i=1}^j (m/L)^i N_{j-i}.          \tag{L8}
\]
Indeed, for the differentiated equation test against the conjugate of $\partial_v^jV$ times the cutoff squared, taking real parts. This derivative still has zero trace on the flat face. Absorb a fixed fraction of its cutoff gradient squared by ellipticity. The cutoff and mass terms then cost at most a constant times $(1+m/L)\|\partial_v^j V\|_{L^2(r_{j-1})}$ after taking square roots, and the divergence and scalar sources cost their $L^2$ norms. The first norm is at most $N_{j-1}$ and the commutators use $\binom ji i!\le m^i$ in (L7). This proves (L8).

A geometric majorant yields $N_m\le N_0(C_1m/L)^m$ by induction. The finitely many orders $m<L$ can be absorbed in the solution-dependent prefactor. Since $m!\ge(m/e)^m$, the series
\[
                 V_\zeta=\sum_{m\ge0}\frac{\zeta^m}{m!}\partial_v^mV
\]
is holomorphic in $H^1(2L)$ on $|\zeta|<2c L$ for some fixed small $c>0$. It coincides with real translation on the smaller half box of size $3L/2$ for real small $\zeta$ by the integral Taylor remainder and the same bounds. Hence it solves the Dirichlet equation with coefficients $a(\xi,\rho,v+\zeta),b(\xi,\rho,v+\zeta)$ on that smaller box for complex $\zeta$ by holomorphy. Reducing $c$ makes the complex coefficient matrix uniformly accretive, by (L7).

On the box of size $L$ this family is locally bounded in every $H^j$ including up to the flat face. To recall the estimate, tangential difference quotients of the equation, tested as in (L8) on nested smaller boxes, control every finite set of tangential derivatives in $H^1$ using the smooth coefficient bounds of the individual family. Each time the coefficient differences are bounded by the next tangential derivative and the unknown quotient in $L^2$ by the previous gradient. The equation solved for the second $\xi$ derivative then controls the remaining derivatives by induction in the number of normal derivatives, since $a_{\xi\xi}$ has positive real part. These finite bounds are uniform on closed smaller $\zeta$ disks. Cauchy's formula in $H^1$, the higher bounds and Sobolev embedding consequently give holomorphic dependence with all fixed-order spatial derivatives on smaller sets. Equivalently one can approximate point evaluations of derivatives by smooth local averages and take locally uniform limits. Evaluating at real $v=0$, at $(\xi,\rho)=H_0(s,t)$, gives precisely the claimed analytic extension in the long coordinate.

## 5. Two wave equations and the plane path

The next argument supplies continuation to the full depth $T$ in §3. An angle expansion or a finite-mode computation is unnecessary. In (L6) evaluate the coefficients at $s+i\sigma,t,v$ and use the expression
\[
 {\cal F}=-iA r_v+B q_v+C b_v-iD r+E_1 q+F b+G w .
\]
The state $W=(w,r,q,b)$ is to represent a function and its $\sigma,t,v$ derivatives, respectively. For fixed real $s$ solve first in
\[
                  t\le0,\qquad |\sigma|+|t|\le T .
\]
Use $\sigma$ as time, in both signs from zero, and impose
\[
 \begin{split}
  w_\sigma&=r, & b_\sigma&=r_v,\\
  r_\sigma&=q_t+{\cal F}, & q_\sigma&=r_t,\\
  W|_{\sigma=0}&=(u,i u_s,u_t,u_v),&
           r|_{t=0}&=0 .
 \end{split}                                                      \tag{L9}
\]
The initial data are holomorphic in $|v|<c L$ and smooth in $s,t$ with the same holomorphic dependence. The boundary condition keeps $w=0$ there.

For precision we give the existence and compatibility details. The two fields $r\pm q$ obey scalar unit-speed transport with the same source $\mathcal F$. At $t=0$ one is minus the other. Follow characteristics back to the initial interval, reflecting once if needed. They stay in the indicated triangle. Thus the free evolution $S$ is bounded in sup norm, and for a source the Duhamel integral costs at most a constant times its time-integrated sup norm. The free action on $w,b$ is the identity. The sources in the four equations constitute a matrix operator $\mathcal B$ of order at most one in $v$ with uniformly bounded coefficients. Between disks with radii differing by $h>0$ its norm costs at most $C_2(1+1/h)$ by the Cauchy inequality.

Start on a disk of radius $cL/2$. To bound the term with $n$ successive integrals use $n$ equal radius losses for a total loss $H=cL/8$. After absorbing numerical free transport bounds its norm is at most the initial norm times
\[
                   C_3 \frac{[C_3 T(1+n/H)]^n}{n!}.             \tag{L10}
\]
Indeed the ordered integration simplex has volume $|\sigma|^n/n!$. Choose $L$ large enough that $e C_3 T/H<1/4$, taking $C_3$ large enough for either wave equation of this section. This proves convergence and uniqueness on smaller disks. For uniqueness iterate the integral equation for the difference with zero data and use (L10) with a further loss $H$. Initial derivatives are bounded on closed smaller disks. Differentiating in a parameter $s$ a fixed number of times changes the majorant by at most a polynomial in $n$ times a fixed constant, using coefficient derivatives on (L5) and the smooth initial bounds. The same bounds apply on the negative-time triangle using the reversed transport.

We include a check of regularity at the reflected characteristics. The compatibility of every finite order at the corner follows because the formal initial $\sigma$ derivatives of $W$ are $(i\partial_s)^j W|_{\sigma=0}$. For $j=1$ this is (L6) and the definitions. Higher orders follow by differentiation because the coefficients depend on $s+i\sigma$. Every such derivative of $r$ vanishes at $t=0$. For a direct characteristic proof, begin Picard iteration with the time Taylor polynomial to any fixed order $m$ from these data. Every iterate keeps those initial derivatives through order $m$. For one time derivative the differentiated transport formula is the transport of the initial derivative plus the integral of the differentiated source. On a ray with a reflection, differentiating the two pieces of the integral yields the reflected source at initial time together with the derivative of the reflected initial data. These give the reflected initial time derivative by the transport equations. The two expressions across the corner ray agree because the initial time derivative of $r$ vanishes at $t=0$. Equivalently, changing the integral variable to elapsed time gives
\[
 \partial_\sigma W^{j+1}
   = S(\sigma) W_1+
        \int_0^\sigma S(\lambda)
             \partial_\sigma(\mathcal B W^j)(\sigma-\lambda)\,d\lambda ,
\]
where $W_1$ is the compatible first initial derivative. This formula for positive time follows on each side by the two characteristic translations and the reflection sign. It extends continuously by that compatibility, and the negative-time formula follows by reversal.

Repeat for the remaining derivatives through order $m$. Their integral systems converge by the same bound, as a product of $n$ first-order operators now has at most a fixed number of differentiated factors per term and a polynomial number of terms. The estimate also shows independence of the starting Taylor polynomial by applying the iterated integral bound to the difference of starting functions. This proves smooth dependence in $\sigma,s$ on smaller disks. Then $r_t=q_\sigma$, $q_t=r_\sigma-\mathcal F$, first in distributions and then continuously, give the spatial derivatives. Integration gives $w_t=q$ and $w_v=b$ from their initial identities. Higher derivatives follow from the equations. In particular the two time directions give one smooth field at zero.

The operator $\partial_\sigma-i\partial_s$ commutes with the first order system and its boundary condition. Its application to $W$ gives zero initial data, hence zero by the integral uniqueness, first on a smaller disk and then on the disk of definition by holomorphy.

Use these data at $t=0$ to solve on $t\ge0$, $|\sigma|+t\le T$ by treating **$t$ as time**, with no reflecting boundary:
\[
 \begin{split}
  w_t&=q, & b_t&=q_v,\\
  q_t&=r_\sigma-\mathcal F, & r_t&=q_\sigma .
 \end{split}                                                      \tag{L11}
\]
The initial state is the entire value of (L9) on $t=0$, including its determined $q$. In particular $w=r=b=0$ initially. The same characteristic estimate with the next loss $H$ gives a smooth solution on a disk of radius at least $2H$. Here spatial $\sigma$ derivatives use the ordinary translations with no reflection. Again $\partial_\sigma-i\partial_s$ gives zero by the initial identity and uniqueness. The definitions $w_\sigma=r$ and $w_v=b$ follow by integration from $t=0$.

Consequently $w(s,0,t,v)$ on the upper side satisfies (L6), since differentiation in $\sigma$ equals $i\partial_s$. Both value and $t$ derivative agree with the real solution at $t=0$. Inverting the real chart gives a weak solution across the wall and thus a real analytic Helmholtz continuation. One may check the gluing in coordinates directly since all first derivatives agree and the chart is regular. We use this extension only on this single strip.

For fixed small real $v$, the plane $X=0$ is represented throughout $|s|<1.01$ by a single $t=t_0(s,v)\in(-T,T)$ by the signs and strict derivative in §3. It gives a connected open plane strip as $s,v$ vary. In particular the image covers both indicated plane centers. Indeed at the model the zero crossings at $s=\pm1$ give $Y=\pm1$, and $Y$ along $X=0$ increases with derivative
\[
                   \frac{|\psi'(s+it_0)|^2}
                        {\operatorname{Re}\psi'(s+it_0)}.
\]
For $1\le|s|\le1.01$ we have $t_0\le0$, so this derivative is at least one. Strict coverage and the same side signs persist under small perturbations. Both ends at $Y=\pm1.005$ lie on the original $t<0$ side. Thus the derivative $\partial_X U$ of this one continued solution on the plane is zero near the exterior end, then throughout this plane strip by real analyticity. Near the inner end it is the actual physical derivative. This proves the strip assertion and completes (L2)–(L3). There is no identification of remote continuations of the same germ around a hole.

### Reverse propagation and a single real projection

The same plane path works in reverse. If $\operatorname{Re}(\eta\partial_x U_A)=0$ on any open patch of the connected aperture for a fixed nonzero complex $\eta$, then this identity holds on the inner plane end, across the continued plane strip and near its exterior end. This uses real analyticity of the single real projection. On that exterior patch the real part of $\eta (U_A-U_B)$ and its normal derivative are zero by the reflection relation. Hence this real Helmholtz solution vanishes in $E$ by Cauchy uniqueness. The complex difference is outgoing because the prescribed incident plane is even. An outgoing field which is purely imaginary after a constant rotation vanishes in the exterior. Indeed its FF4 leading term at any fixed direction would otherwise have nonzero real part along a sequence of radii where the phase cancels the fixed argument, impossible by the remainder estimate. Rellich then applies. Conversely a match gives (L2), hence every such projection vanishes on $I$. Thus on this strip class the single-projection test can also be placed in the hidden aperture. With (L1) it cannot vanish there.

## 6. Putting the strip on the actual visible bay

We construct legal finite examples satisfying the strip condition, (L1), the mirror and the half-turn relation. We will allow a hidden aperture containing a disk of fixed radius independent of the little bay size $a$, and an overhang admitting many negative energy directions. The small width used for the analytic calculation is the distance between two short arcs of the **overlap boundaries**. It is not a bound on the opening or on the depth of the hidden return.

Use §§2–6 of [rooms-bay.md](rooms-bay.md) with their original dimensions and notation. Denote the small real fitting parameter there by $\tau$ instead of $t$. Choose first a small fixed $0<b<1/100$. The small box size $a$ is chosen much smaller than $b$, with (B3), and then the disk radius $\varepsilon$ and the tuned frequency $k=k_\varepsilon$ as in (B7)–(B10). These choices precede the fit. We require (B10) also with the compact stencil multiplied by $-x$. Indeed the same normalized $H^1$ convergence (B9) makes the weighted volume functional tend to
\[
         a\int_{\partial C\cap\{x=-a\}}\theta\,|\partial_n\phi|^2>0,
\]
since all other faces are away from the support. Both strict signs can therefore be required for one positive $\varepsilon$. The exact plane used for this conclusion is $e^{ik_\varepsilon z}$. In particular the choices of $a,\varepsilon$ can make $kb$ arbitrarily large.

Keep the rounded footprint $P_\tau$ and the rounded region $U_\tau$ with the narrow visible indentation from §5 of the bay proof. Write $\delta=\tau^6$. Replace the hidden disk by a smoothly rounded rectangle
\[
                 (-b,b)\times(-14+2\delta,-14+2b)
\]
in the $(y,z)$ plane. Round within $b/8$ of the corners, retaining the full middle half of each straight side and reflection $J$. For small $\tau$ it lies inside $U_\tau$. Its bottom is near the bottom of $U_\tau$, whose straight part there lies on $z=-14$. Use the same signed-distance collars as in the bay proof, making them sufficiently thin also compared with $\delta$. Replace the plateau value on this aperture by $b/16$. The plateaux elsewhere, the fold and the exposed passage are as before. All these changes precede analytic fitting.

For $K=100$ fix $L$ sufficiently large for §§2–5. Work near the center of the bottom edges with
\[
 X=x/\delta,\qquad Y=(-z-14+\delta)/\delta,\qquad v=y/\delta .
\]
The two contours are $Y=1$ and $Y=-1$ there. Let $P_0=P$ for $|Y|\le 2.5$, smoothly blended to $1$ for $|Y|\ge3$, using a convex cutoff with derivative at most $4$. Thus $|P_0'|<70$, and the only zeros are $\pm1$, with slopes $\pm1$. Set $f=\delta P_0(Y)$, $g=6$ in the box $|Y|,|v|<24L$. Blend back to the previous lower sheet by a smooth convex cutoff outside this box and inside $|Y|,|v|<32L$. Use even cutoffs in $v$. For small $\tau$ this whole construction lies on the straight parts and away from the fold because $L\delta=o(\tau)$. The signs agree in the interpolation, and the gradients agree at both contours. This gives a smooth initial graph with the signs, slopes and fold of the bay proof. We can take $\tau$ so small that $k\delta<1$.

### 6.1 Analytic fitting with the exact crossing slopes

We give the details because real smooth approximation with no complex control would not justify §2. Use the real smooth center $c_0=(g+f)/2$ and squared half-width $d_0=((g-f)/2)^2$ through the fold, extended to a box with $c_0>0$, $d_0<0$ outside the footprint as in the bay proof. Put $D_0=c_0^2-d_0$. In this subsection $D_0$ denotes this function, not the earlier rectangular housing. Form the smooth function
\[
             H_0=\frac{4c_0^2-|\nabla D_0|^2}{D_0} .
\]
The gradient here and in the fit is with respect to physical $y,z$. The numerator vanishes on each of the two regular zero curves of $D_0=gf$, by the exact slopes, so the quotient is smooth there by division by a local coordinate. Take compactly supported smooth extensions equal to $c_0,D_0,H_0$ on the box. Approximate these three jointly by real analytic functions $c,D,H$ preserving $J$ by Gaussian convolution. Use
\[
    d_1=c^2-D,\qquad
    W=\frac{2c}{\sqrt{(\partial_yD)^2+(\partial_zD)^2+D H}},
    \qquad f_1=W(c-\sqrt{d_1}),\qquad g_1=W(c+\sqrt{d_1}).         \tag{L12}
\]
On the real box the denominator tends smoothly to $2c_0>0$. The new footprint is $d_1>0$ in the box. The regular fold and both regular zero curves are small smooth displacements of the old ones by the implicit function theorem and compact signs off their collars. As $f_1=W D/(c+\sqrt{d_1})$, its gradient has norm exactly one on both curves. The joined surface is the regular analytic surface $(x/W-c)^2=d_1$.

Here is the simultaneous approximation in the complex strip. Fix $\tau$ first and take Gaussian width $h$ in both scaled variables $Y,v$, with kernel proportional to $\exp(-((\Delta Y)^2+(\Delta v)^2)/h^2)$. In the $24L$ box the initial three functions depend only on real $Y$. For $|Y|\le 2.5$ they are
\[
 \frac{6+\delta P}{2},\qquad 6\delta P,\qquad
         \frac{(6+\delta P)^2-36(P')^2}{6\delta P}.
\]
The singularities at $\pm1$ are removable, and the other roots of $P$ are $\pm2i$. These expressions are holomorphic across the strip needed below.

For real $|Y|\le4L,\ |v|\le8L$ with $v$ complex, and also for $|\operatorname{Re}Y|\le1.70,\ |\operatorname{Im}Y|\le0.60,\ |v|\le8L$, convolution may first replace the three data by bounded functions of real $Y$ alone agreeing on $|Y|<24L$. Use a smooth compact cutoff in $Y$ beyond this interval. The error tends to zero exponentially in $1/h^2$. Indeed outside the $24L$ box the real-part displacement in at least one variable is at least $16L$, whereas the squared imaginary displacements sum to at most $(8L)^2+0.60^2$. All fixed derivatives preserve the exponential decay with a slight loss.

For data depending on $Y$ alone the $v$ Gaussian integrates to one also at complex $v$, by the identity theorem. At real $Y$ this gives ordinary smooth approximation. At complex $Y$ in the smaller rectangle, the contribution of $|Y'|\ge2.5$ tends to zero since $2.5-1.70>0.60$. For the intervening interval shift integration to $\operatorname{Im}Y$ using the displayed holomorphic functions. The two side segments have the same strict exponential bound. The shifted Gaussian gives convergence to the holomorphic values there, with every fixed derivative by the same reasoning or by slightly enlarging the rectangle. In physical derivatives factors of $\delta^{-1}$ are fixed in this limit.

In (L12) the two relevant roots in this local approximation have nonzero model arguments with square roots $6+\delta P_0$ and $(6-\delta P_0)/2$ respectively, using $P$ at complex $Y$. Thus they have consistent holomorphic choices close to the model values on these sets. The scaled lower graph $\Phi=f_1/\delta$ has all the bounds of §2 for sufficiently small $h$ at fixed $\tau$. Its real collar is on the own fluid side because this remains a two-sheet body there. We can also take all the real fitting errors and shifts as small as required in §5 of the bay proof and $o(\delta)$ as $\tau$ decreases. This last diagonal choice preserves the two open plane ends in §2.

### 6.2 Physical limit and topology

The new changes of the visible front are confined, before approximation, to a shrinking neighborhood of the bottom perimeter. The hidden disk replacement, its collars away from the exterior and the changed buried lower graph inside the outer zero contour do not affect the filled envelope, whose fibers there are $(-g,g)$. Hence properties 1–3 of §6 of the bay proof hold unchanged. In detail, compacts of the limiting open fluid and of the solid interior avoid the bottom perimeter, and the open screen disk and all closed screen subpatches used there are at the opposite end of the housing. The bottom changes inside the housing keep $g=6$ before fitting. The new strip reaches outside the bottom line by $O(L\delta)=o(\tau)$ and the only change there tends uniformly into the shrinking exterior collar. Thus (B12), with the same outgoing sphere operator and compact stencil, gives (L1) on each sufficiently accurate **finite** fit. This takes $\tau\downarrow0$ at the already fixed $a,\varepsilon,k_\varepsilon$. In particular the sign is not an assertion for the screen alone.

The actual stencil can be taken to be the restriction of $\sigma\zeta+\theta$ of (B2) with $0\le\zeta\le1$. The back has $x=-g_1<-4$. Every other smooth negative exposed point has $n_x\ge0$. The part near the visible bay meets only the exposed left face, away from the buried annulus. On the genuine negative wall the normal from the room points up the graph, so $n_x>0$. These signs give exactly the comparison used in (L3).

The material, the joined real analytic wall and its exterior are connected for the same fiber and fold reasons as in §5 of the bay proof. The hidden fluid is the connected doubled positive cavity over the rounded rectangle. Its aperture contains a disk of radius $b/2$ after a sufficiently small fit, and its volume is bounded below by a fixed positive multiple of $b^3$. The material difference has a fixed positive lower bound by integration over a compact rectangle in the overlap away from all altered pieces. An axial symmetry on a wall patch is impossible for this fitted body. Indeed the box with side lengths $6.5,10,14$ in the bay proof has simple normalized centered second moments. The additional volume error is $O(b^2)$ in a fixed bounded set. Choose $b$ small first so simplicity persists with the earlier errors $O(a^2+\tau)+o(1)$. On a connected analytic wall tangency to an affine rotation field on an open patch would propagate over the wall, forcing a repeated eigenvalue. The same argument excludes an open plane on that wall by analytic continuation of a plane equation.

## 7. Wide reverse wall and an optional exact return

### 7.1 The unrestricted part of the return

Keep the fitted aperture, the entire negative room and the strip. Away from the strip the positive graph can be replaced by a connected chamber with a smooth disk wall, still over the interior of the aperture where modified and below the upper back. All its reflected points are then in the negative own fluid. The filled obstacle and the entire measured pressure remain fixed. More generally the conclusion of §1 holds for any changes preserving its assumptions.

For an explicit large reverse wall restore a plateau of height $b/16$ in an interior disk about $(y,z)=(0,-14+b)$ by a positive smooth interpolation. Put $r=b/40$. Excise a bulb of radius $r$ centered at $(b/16+5r,0,-14+b)$, attached through a neck of radius $r/8$ to the plateau. Use the meridian rounding in §4 of [rooms-overhang.md](rooms-overhang.md). The sphere of radius $2r$ about this center stays in material except in a cap contained in the ball of radius $r/3$ about its lower pole. The bulb contains the ball of radius $0.8r$ and retains a lower reverse patch with $n_x<0$ and projected diameter at least $r/4$. The resulting material has no direction of interval sections. In any direction the orthogonal projection of the exceptional cap lies in a disk of radius $r/3$, which cannot cover the projection of the open core. Choose a line through the core with projection outside that smaller disk. Both points of the line on the $2r$ sphere are in the material.

The new wall is smooth, embedded, one-sided, connected and obtained by a disk replacement with one passage. Material around the passage connects to the surrounding solid. The new fluid connects through the passage to the original cavity and hence to the own exterior. The reflected positive fluid remains wholly inside the negative room, as the entire insertion projects inside $I$ and stays far below $g_1$. Thus the only bounded common fluid component is still the doubled chamber. The wall retains the same graph near the outer and inner crossings and along the entire strip. Small smooth symmetric perturbations of the bulb and passage preserving the clearances are harmless. In particular the buried wall need not retain a circular piece.

The diameter of the reverse patch, the width and depth of the main bulb, its neck, and the opening radius can all exceed arbitrarily many wavelengths by choosing $kb$ large at the start. For every fixed integer $N$ the positive chamber can contain $N$ independent negative directions of the form
\[
        \int_{Q_+}(|\nabla v_1|^2-k^2|v_1|^2)
                         +c_1\int_I |v_1|^2
\]
for every real $c_1$. For instance use first Dirichlet modes of disjoint cubes of side $2\pi/k$ inside the bulb, extended by zero. Their level is $3k^2/4$. Symmetric pairs or centered cubes can also give $J$-even directions. Thus there need not be a shortage of negative directions or a small reverse patch. The earlier effective thickness and small-cover conditions are unnecessary for this argument.

A different spectral choice, starting from this same construction through §7.1, realizes three simultaneous double levels including an even hidden resonance. See [rooms-bridge-spectrum.md](rooms-bridge-spectrum.md).

### 7.2 An assembled double level if desired

We give the selection because the sign contradiction can coexist with an exact two-phase fixed space on the very same geometry. This example adds a small side resonator to the preceding large chamber. Its auxiliary connection may be narrow. The wide main opening, large neck and bulb of §7.1 are unchanged. The strip argument of §§1–5 itself needs no auxiliary connection.

First ensure $k^2$ is not a Dirichlet level of the current assembled room by a sufficiently small outward deformation on an unused positive wall patch with its $J$ image. In a strictly increasing family made this way each indexed eigenvalue is strictly decreasing. Indeed if the $j$-th eigenvalue stayed the same between two nested members, a nonzero combination of the first $j$ smaller-domain modes extended by zero could be chosen orthogonal to all larger-domain modes strictly below that value. Its Rayleigh quotient would give equality, making it an eigenfunction on the connected larger domain vanishing on an added open set, impossible. Thus at most countably many parameters are forbidden for a prescribed level. Keep a separate plateau near $(0,-14+b/2)$ at $x=b/16$ for what follows.

Set $\rho=9/10$ and $\ell=\pi\sqrt{5+\rho^{-2}}/k$, much smaller than $b$. Take the disjoint box with $b/16+\ell<x<b/16+2\ell$, centered transversely at $(0,-14+b/2)$ with $y,z$ side lengths $\rho\ell,\ell$. The box is in material above the reserved plateau. Its level $k^2$ has only the modes $211,112$ in $x,y,z$ order. Indeed for $n_y\ge2$ the remaining sum of squares would be at most $5-3/\rho^2<2$. Both modes are $J$-even.

Approximate the box from inside by smooth rounded boxes, retaining any prescribed compact face patches away from corners. For example, with the six affine face functions negative inside, convolve their maximum in spatial variables with a smooth symmetric nonnegative mollifier of small radius. The result is convex, coincides with the affine face function on the prescribed patches, and its zero level is regular because its minimum is strictly negative. The negative sets give the required rounded boxes. Connect their bottom centers through a straight circular neck of radius tending to zero from the plateau. Round both joins within shrinking neighborhoods by smooth meridian turns as in §7.1. The entire attachment stays above a compact subset of $I$ and in the space below the back. It is another disk replacement with one passage and keeps the clearances at the main bulb.

On zero extensions in a fixed ambient box the inverse Dirichlet Laplacians of the assembled rooms converge in norm to that of the disjoint union of the preceding room and the added box. To see this, compact subsets of either limiting component are eventually included. Away from the closed components the only possible limiting protrusion is the center segment of the narrow neck, a null set. For bounded weakly converging right sides the energy estimate and compact embedding therefore give strongly $L^2$ convergent subsequences of extended solutions, vanishing almost everywhere outside the closed components. The components have Lipschitz boundary and positive separation, so their limit belongs to the direct sum of the two Dirichlet form spaces by the zero-trace characterization. Testing on compact interior functions identifies it uniquely. Compactness of the limiting inverse now gives norm convergence by contradiction. The same argument works after smooth ambient diffeomorphisms converging smoothly to one fixed diffeomorphism.

Apply the three-control argument of [rooms-bay-double.md](rooms-bay-double.md) §4 to the upper face of the added box. In detail, on $y=0$ the ratio of the two outward mode derivatives is a fixed nonzero multiple of the ratio of the second $z$ sine to the first. Choose three distinct ratios away from the edges and disjoint nonnegative $J$-even unit-integral bumps around them, sufficiently small. Their integrals against $(q_1^2,q_1q_2,q_2^2)$ are independent by the Vandermonde determinant and continuity. Here $q_j$ are the normal derivatives of real orthonormal box modes $\phi_j$. Use these bumps as $x$ motions near the face, cut off in $x$ away from it. For small parameters $\alpha\in\mathbb R^3$ the motions are smooth diffeomorphisms. They leave the plateaux, the entire strip, the negative room and the visible pressure fixed.

For the extended inverse $K_\alpha$ let $\Pi_\alpha$ project on a small isolated cluster around $k^{-2}$ of rank two. The three real entries of
\[
       \big\langle (K_\alpha-k^{-2})\Pi_\alpha\phi_i,
                                      \Pi_\alpha\phi_j\big\rangle
\]
give a continuous symmetric matrix map. At the disconnected limit its derivative at zero is $k^{-4}\int b_1 q_i q_j$ for upper normal speed $b_1$, by (D1)–(D2) of that proof. Only the box component moves. The derivative is invertible by construction. On a fixed sufficiently small closed parameter ball the finite maps converge uniformly, by the compactness of the parameter ball, the converging-diffeomorphism version of norm convergence and the contour formula for the projection. As in §4 there, subtracting the map multiplied by the inverse limiting derivative from the identity gives a self-map of that ball. Brouwer gives zero matrix for all sufficiently accurate finite fittings. The projected vectors form a basis of the cluster and are $J$-even, so the entire eigenspace at $k^2$ is exactly two-dimensional over the reals with that parity.

### 7.3 Keeping the actual hidden branches distinct

For this optional example we can ensure also that the doubled hidden chamber $H$ has no Dirichlet level at $k^2$. At the finite tuned member choose an unused open patch of $\Gamma_-$, in the overlap away from either contour and from the strip. On this patch the normal derivatives of the two real room modes have nonconstant ratio on a smaller open set where the first is nonzero. Otherwise boundary Cauchy uniqueness would force dependence. Three symmetric real normal motions there and on the reflected $J$ patches again give an invertible pressure-product matrix. These are small changes on the buried negative graph. They preserve $n_x>0$, the filled envelope and $H$.

Now make a small monotone outward motion of the positive wall on another free patch away from the strip, with its $J$ image. Compensate by the three buried negative motions to hold the assembled double level by the implicit function theorem. For completeness the spectral matrix can be made $C^1$ here by pulling both forms back to the fixed finite domain, using the square root of the Jacobian in the $L^2$ identification. The inverse then depends $C^1$ in norm because the form coefficients depend smoothly in the sup norm with uniform coercivity, and the inverse identity differentiates the variational solution map. The same holds for the contour projection. At a double level the projected matrix differential is again (D2). Indeed the extra changes of basis in a unitary pullback cancel in the first variation of the compression of $K-k^{-2}$, which is zero on that eigenspace. The fixed extended modes are $H^1$ and differentiable in $L^2$ under the smooth flows. The moving patches are smooth interior pieces of the wall, exactly the hypotheses of the derivation of (D2).

In this family the hidden domains increase strictly under the positive motion alone, because the compensating negative changes lie outside them. Choose a parameter avoiding the countable exceptional set by the strict monotonicity proof of §7.2. The two real quadratures of each actual field are independent in $H$, by propagation of any zero linear combination to its plane plus a decaying outgoing field at infinity. A common nonzero real combination would be a Dirichlet mode on $H$ because each wall portion is a genuine wall of one of the two fields and the common combination inherits both zero traces. The bounded hidden domain is Lipschitz with the transverse edge, so this is impossible. All four real quadratures are thus independent for the actual incident plane.

### 7.4 What the tuning gives for (4)

Every assembled Dirichlet mode is smooth near the aperture including its rim, since there $Q$ itself has a smooth genuine wall. Its negative restriction supplies an $L^2(I)$ impedance input $(\partial_x-i)w$. By equality of the two values and the opposite normal derivatives its positive input is $-C_- a$ and its output $-a$. Conversely these two identities glue the mode. The mixed problems have zero homogeneous kernel by their imaginary-part identity and continuation from the open aperture, and existence by compact perturbation of the coercive gradient-plus-mass form. Thus $\ker(C_+ C_--1)$ at the tuned member has complex dimension two and is $J$-even.

If any input in this space gave $Ta=\beta$ on the full face, its mode and $Z$ would glue through every interior point of $\Sigma$ by the two Cauchy traces. This is a weak Helmholtz solution on the true exterior of $A$ with zero trace on the whole own wall and the actual outgoing condition. The outer edge lies on the physical wall and cannot add a source in this open exterior. The zero trace holds almost everywhere on the smooth wall by the face conditions. Consequently the solution is $U_A$, and reflection gives a match, already contradicted by §§1–5. In particular the outgoing pressure fails on this entire two-dimensional fixed space. On this finite member it is even separated in $L^2$ on some compact subregion of $\Sigma$ from the traces of all those modes. Otherwise for a nested compact exhaustion each restriction would be exactly attained by finite dimensionality. The resulting nested nonempty affine solution sets in a fixed finite-dimensional space would stabilize, giving equality on the entire open face.

The actual lower range question with arbitrary $a$ remains independent here. Arbitrary return-wall changes need not preserve the tuned levels or four independent hidden quadratures. They preserve the impossibility of a match as long as the physical strip, aperture, visible pressure and lower sign hypotheses remain. In particular a geometry with only the negative-side part of this strip and no controlled real continuation of the graph across the inner crossing is outside this proof.

### 7.5 Scope and scale

Before any optional tuning and after it the symmetric constructions have $JA=A$, $MA=MJA$. If the prescribed scale is $k_{\rm phys}$ and direction $d$, take $P_1e_3=d$ with $P_1$ orthogonal and the bodies multiplied by $k_\varepsilon/k_{\rm phys}$ and rotated by $P_1$. The plane pulls back exactly to $e^{ik_\varepsilon z}$, and the FF4 amplitude is multiplied by the same positive length factor with observation direction pulled back by $P_1^\top$. The sign in (L1) acquires just this positive length factor. No estimate of the analytic radius of an arbitrary smooth wall, nor any extension theorem for all real analytic collars, is inferred. The argument imposes a strip condition on the *geometry* and derives continuation for the actual solution there. It is silent for a general legal pair and it supplies no exact counterexample.

## 8. A genuine analytic reverse chamber

We finally remove a potential artifact of the construction. Attaching a smooth bulb to an already analytic graph changes the graph away from the strip. One could ask whether the new wall is already inconsistent with the analytic continuation of its own strip. We can make the **entire physical wall real analytic, including the overhang**, keeping both seam slopes exactly one, keeping the physical pressure sign and retaining the strip bounds. In this last fitting the outer pressure is allowed to change and its sign is checked anew. The more stringent simultaneous spectral tuning can also be made with this final analytic fit, as shown in §7 of [rooms-bridge-spectrum.md](rooms-bridge-spectrum.md).

### 8.1 Why the issue arises

Suppose a match on the strip class has $Q_+\subset M Q_-$ and the open returning wall is contained in $M Q_-$. The positive solution has to be
\[
                   w_+(X)=w_-(MX)\quad\text{in }Q_+ .             \tag{L13}
\]
Indeed (L2) gives equality of the value and same-direction derivative on the aperture. Use Cauchy uniqueness on its interior and connectedness. The reflected lower field is analytic through every interior returning wall point and vanishes there.

If there is a proposed connected analytic continuation surface $S\subset M Q_-$ of the local returning wall patch, this reflected field vanishes on $S$ as well by the identity theorem. Two smooth zero surfaces of a nonzero analytic Helmholtz solution cannot bifurcate after coinciding on an open patch. To verify the assertion at a first divergence point, take smooth local graphs $t=f_1(u), f_2(u)$ in Cartesian coordinates. All jets of $d=f_2-f_1$ vanish at that point. On the open set $d\ne0$ approaching it, the field $v_1$ has
\[
                 \int_0^1 \partial_t v_1(f_1+\theta d,u)\,d\theta=0 .
\]
This smooth function has zero infinite jet at the point by continuity of every derivative. As $d$ is flat there, $\partial_t v_1$ restricted to the first graph has zero infinite jet too. The value is zero there, so in flattened coordinates the equation, solved for the second transverse derivative, gives zero full jet by induction. This contradicts analyticity and nontriviality. In particular if both connected surfaces are relatively closed in $M Q_-$, coincidence propagates along both by taking limits of points of local coincidence and using this argument. This gives a shape constraint independently of the sign. In the compact alteration of an analytic graph its unaltered analytic continuation could already preclude the bulb.

### 8.2 Fitting the whole surface

Keep the analytic initial fit from §6.1 with strict margins in §2, for instance first imposing the holomorphic error less than $\eta/4$. Write
\[
            L_0(x,u)=(x/W(u)-c(u))^2-d_1(u)
\]
on a box including the fitted wall and some exterior margin. Here the functions are those of (L12). This defining function is negative in the material. All alterations for the large overhang of §7.1 are separated from the strip in the projected plane by at least a fixed positive multiple of $b$, also for the small smooth motions used on unused patches if chosen there. The same separation holds for the added aperture lobes in the simultaneous tuning. We take $\tau$ small enough that the chart size $L\delta$ is arbitrarily small compared to that separation.

Let $L_*$ be a smooth defining function of the altered legal body agreeing with $L_0$ away from an enlarged region of the alterations, still separated from the strip. Choose it regular on the whole zero surface, negative inside and positive outside. To construct it, use the oriented signed distance in a narrow smooth tubular neighborhood of the new surface, extended by constants of the same signs past a smaller collar via a smooth monotone saturation. Blend with $L_0$ by a cutoff in a region where the two surfaces and their material sides agree. On the common surface there both gradients are positive multiples of the same normal. Retain $J$ by symmetry. On the plane define
\[
  D_*(u)=L_*(0,u),\qquad A_*(u)=\partial_x L_*(0,u),\qquad
  H_*(u)=\frac{A_*^2-|\nabla D_*|^2}{D_*}.
\]

At either regular crossing $D_*=0$ the exact slope condition is $|\nabla D_*|^2=A_*^2>0$, so division gives a smooth function. For the initial fit the corresponding quotient is precisely the analytic $H$ of (L12), by its definition of $W$. Thus $H_*-H$ as well as $L_*-L_0$ can be extended smoothly with compact support away from the projected strip, using cutoffs beyond the box if necessary.

Add Gaussian convolutions of these respective **differences** to $H$ and $L_0$, obtaining real analytic $H_\nu,L_\nu$ at small physical width $\nu>0$. Put $D_\nu=L_\nu(0,u)$, $A_\nu=\partial_x L_\nu(0,u)$ and
\[
 R_\nu(u)=
     \left(\frac{A_\nu^2+D_\nu^2}
      {(\partial_y D_\nu)^2+(\partial_z D_\nu)^2+D_\nu H_\nu+D_\nu^2}
          \right)^{1/2},\qquad
               L^{\rm new}(x,u)=L_\nu(x/R_\nu(u),u).              \tag{L14}
\]
Use a slightly larger box for the preliminary functions if needed. Both scalar expressions in the ratio tend smoothly on the real box to the same strictly positive $A_*^2+D_*^2$. Use the positive root. Thus $L^{\rm new}\to L_*$ smoothly, and at its plane crossings $|\nabla D_\nu|=|A_\nu|/R_\nu$. This corrects the slopes on both closed curves exactly.

On the complex sets of §2 the new errors are exponentially small in $1/\nu^2$. More explicitly the $u$ imaginary parts are bounded by $9L\delta$, and one can take $|x|\le C\delta$ for a fixed sufficiently large $C$ around the small root in the strip. The Euclidean distance of the real projected points from the supports of the two differences exceeds twice the combined imaginary size, by the earlier choice of $\tau$. In the modulus of the Gaussian the negative real squared distance dominates the positive imaginary squared length. This proves the claim for every fixed derivative as well, since $\delta$ is fixed here. The unaltered analytic expressions in (L14) agree in numerator and denominator, and are bounded away from zero also on these complex sets. Indeed the model before §6.1 fitting gives $A_0=-(6+\delta P_0)$ and $D_0=6\delta P_0$ with $P$ at complex $Y$. The chosen fit and its first derivatives can be taken arbitrarily close there, including on the real $Y$ strip with complex $v$, by the estimates in §6.1. Hence $R_\nu$ has the holomorphic choice near one. The lower root of $L_0$ on those sets is simple with derivative bounded away from zero. A small circle in $x$ about that root, of radius a fixed sufficiently small multiple of $\delta$, isolates it uniformly. The holomorphic implicit function theorem or the root contour formula now gives a lower root of (L14) arbitrarily close in the strip norms, including first derivatives, to the previous fitted one. The estimates in §6.1 can use slightly enlarged rectangles to provide the derivative margins. This retains all requirements of §2.

### 8.3 Stability of the actual experiment

The two mirrored zero surfaces are related to the old pair by a common smooth near-identity diffeomorphism preserving the plane and both symmetries. Here are details. Interpolate between $L_*$ and $L^{\rm new}$ and use the reflected function for the other material. Nonvanishing of the gradients at each surface and independence of the two gradients at both crossing curves persist by compactness. Near a joint zero solve simultaneously
\[
                   \nabla L_i\cdot V=-\partial_\lambda L_i
\]
for the moving velocity, for the two interpolated functions indexed by $i$, with interpolation parameter $\lambda$. Use the smooth right inverse of the two-row matrix of gradients. Near a surface away from the other solve its one equation on a neighborhood missing the other surface. Patch by a smooth partition and take zero away from the surfaces, with support in the interior of the box. On each wall every participating vector satisfies the required equation. Average over $M,J$, which preserve the system including the exchange of the two equations. Its flow is the desired diffeomorphism, tending smoothly to the identity. This construction is uniform for compact smooth families of these alterations with the fixed strip separation and the regular crossings. Local constructions and partitions may also be taken in the parameters.

Consequently the wall, material and exterior connectedness, the bounded component and its aperture and the wall decomposition all persist. For a fixed finite altered member $n_x$ on the closed negative true graph stays strictly positive by compactness. Its graph may be steep, so the precision is selected at that member. The reverse patch and the large chamber clearances persist with slightly reduced margins. The same moment argument as in §6.2 applies because the new modifications are over planar area $O(b^2)$ in the bounded housing. In particular the resulting analytic wall has no open rotational patch. A nonempty open plane patch is likewise excluded by connected real analyticity.

The common diffeomorphism sends the unbounded exterior of the filled envelope to the new exterior. Pulling the truncated outgoing form (B4) of [rooms-bay.md](rooms-bay.md) back to the old space changes its operator norm by $o(1)$, since the deformation is $C^1$ small and fixed near the truncation sphere. The prescribed plane and sphere right side are unchanged. Bounded invertibility and the inverse identity give $H^1$ convergence of the physical solutions after pullback. Use the fixed spatial cutoff $(-x)(\sigma\zeta+\theta)$ of §6 in the compact volume formula (B2). Its support on the exterior wall remains away from the seams, and the changed integral converges by this $H^1$ convergence and change of variables. It stays strictly positive. All negative-facing exposed points are still where $\sigma\zeta=1$, since the fold and back have a strict margin below $-4$ and the remaining compact front has a positive normal component away from that region. This proves (L1) again with the *new* true pressure. There is no inference of equality of old and new Cauchy data.

We have thus removed the reliance on a nonanalytic departure from a prescribed graph. The whole analytic reverse chamber is itself the continuation of the strip wall. We still need the quantitative strip condition. This argument gives no comparable plane path across an arbitrary analytic overlap.

## 9. A caustic at which the derivative need not transmit

A larger class obtained by dropping the quantitative hypothesis in §2 has a concrete local failure. In the same coordinates replace $P$ by the parabola $P_*(Y)=(Y^2-1)/2$, with the same two crossing slopes. In the whole own fluid $X<P_*(Y)$ put
\[
 \xi=\sqrt{\sqrt{X^2+Y^2}-X},\qquad \zeta=Y/\xi,\qquad
 X=(\zeta^2-\xi^2)/2,\qquad Y=\xi\zeta .
\]
The fluid is $\xi>1$, the boundary is $\xi=1$, and the two-dimensional metric is $(\xi^2+\zeta^2)(d\xi^2+d\zeta^2)$. For every positive $\kappa$ the field
\[
                 U=e^{i\kappa v}(\xi-1)(\zeta-1)
\]
is a genuine smooth local solution of $(\Delta+\kappa^2)U=0$ with zero Dirichlet data, since the product is harmonic in $\xi,\zeta$. On the artificial exposed sheet $\zeta=1,\xi>1$ it vanishes as well. But
\[
       U_X=e^{i\kappa v}\frac{\xi-\zeta}{\xi^2+\zeta^2}
\]
vanishes on $X=0,\ Y>1$ and equals $e^{i\kappa v}/\xi$ on $X=0,\ Y<-1$. The two real quadratures are independent on every open subset. The wall and the one-sided field are analytic at both crossings and the long coordinate is entire. The obstruction is in between. The map $\psi(w)=w+i(w^2-1)/2$ has a critical point at $w=i$ with image zero, precisely at the center of the desired plane path. The lower-side continuation along the two portions of this path need not give a single analytic field there. This unbounded local construction does not have an outgoing scattered part, is not the plane experiment and makes no assertion that its outer germ can be produced by any legal finite body.

For comparison the sufficient geometric calculation does operate arbitrarily close to that quadratic model, with constants allowed to deteriorate. Put $P_\lambda=P_*+\lambda(Y^2-1)^2$ for sufficiently small $\lambda>0$ and $T=1-\sqrt{\lambda}$. On $|s|\le1.01$, $|t|\le T$,
\[
  \operatorname{Re}(1+iP_\lambda'(s+it))
     =1-(1-4\lambda+12\lambda s^2)t+4\lambda t^3
                 \ge \sqrt{\lambda}-C\lambda>0 .
\]
At $t=T$, the constant coefficient of $X(s,T)$ in $s$ is
$-(1-T)^2/2+\lambda(1+T^2)^2>0$, the quadratic coefficient is
$1/2-2\lambda-6\lambda T^2>0$, and the quartic one is $\lambda$. At $-T$ the height is strictly negative. The absolute value of $Y=s(1-(1-4\lambda+4\lambda s^2)t+4\lambda t^3)$ decreases with $t$ for $s\ne0$ and remains below $2.1$. The same sign comparison with the actual graph holds as in §3. The estimates of §§3–5 thus apply to the strip hypothesis with this model and the larger complex rectangle $|\operatorname{Re}Y|\le2.2$, $|\operatorname{Im}Y|\le1.1$, taking $K$ large enough for the real extension and then $L$ large and $\eta$ small for the chosen $\lambda$. For instance the model can be joined smoothly to a constant outside $|Y|\le4$ along the real line without changing it on the smaller rectangle. This comparison concerns the local strip assertion. No passage to the singular limiting value $\lambda=0$ is justified.
