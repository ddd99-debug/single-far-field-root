# NRM55-3. All inverse heat resonances with the actual pure end included

Use one complete actual axial body and $H=U-p$, $s=\bar p H=w-1=h e^{i\psi}$. Work on the full exterior meridian $W$ with physical coordinates $\rho,z$, $J=\det D_{(\rho,z)}w$. All integrals below omit the azimuthal $2\pi$; $F=4\pi f(1)=-\int_{\partial D}\bar p\,q\,dS$ is the forward coefficient including that full azimuthal integral. For an integer $m$, $|m|\ge2$, define
\[
 \begin{split}
 A_m(\nu)&=\int_W \rho\,h^{-\nu} e^{-im\psi}
                 (|\nabla h|^2-k\rho J)\,d\rho dz,\\
 B_m(\nu)&=\int_W \rho\,h^{-\nu} e^{-im\psi}
                 (h^2|\nabla\psi|^2-k\rho J)\,d\rho dz .
 \end{split}                                                         \tag{1}
\]
These are the **raw inverse stress** moments. In particular the angular period compensation of NFA53-1 has not been inserted in their definition. They converge on a left half-plane and have meromorphic continuation to all $\nu$. The full physical wall and pure end give
\[
 \boxed{\quad \nu(\nu-1)A_m(\nu)-(\nu-m^2)B_m(\nu)
                =\frac{(-1)^m}{2\pi}
                      (\nu\Re F-im\Im F).\quad}                      \tag{2}
\]
At $\nu=N=m^2$ the transverse moment has at most a simple pole and $A_m$ is regular. More explicitly
\[
 A_m(N)=\frac{\displaystyle
        \frac{(-1)^m}{2\pi}(N\Re F-im\Im F)
                +\mathfrak R_m^{\,\rm compact}+\mathfrak R_m^{\,\rm forward}}
                {N(N-1)} .                                          \tag{3}
\]
Here $\mathfrak R_m^{\,\rm compact}$ is the local residue of the $B_m$ integrand at the finitely many exceptional compact zeros of the actual $H$ as in NTC54-6. Ordinary common zero arcs have zero resonant residue. The remaining term is a finite Taylor computation entirely at the forward angular end, given in (6) below. No high-order real directions or compact pressure values need to be discarded to take this continuation.

## 1. The load on the complete genuine wall

Write $a=2-\nu$, $g=\log h$ away from the zeros, and use the weighted integration symbol
\[
                  [Y]=\int_W \rho\,h^a e^{-im\psi}Y\,d\rho dz.
\]
Put $X=[|\nabla g|^2]$, $Y=[|\nabla\psi|^2]$, $C=[\nabla g\cdot\nabla\psi]$, $T=[\psi_z]$, $V=[g_z]$. Initially take $\Re a$ sufficiently large, for example $>8$. The demodulated equation is $\Delta_\rho s+2ik s_z=0$ with $\Delta_\rho=\partial_{\rho\rho}+\rho^{-1}\partial_\rho+\partial_{zz}$. Logarithmic differentiation off zero yields
\[
 \Delta_\rho g=|\nabla\psi|^2-|\nabla g|^2+2k\psi_z,\qquad
 \Delta_\rho\psi=-2\nabla g\cdot\nabla\psi-2k g_z.
\]
The resulting divergence identities can be integrated over all of $W$. Indeed the weighted one-forms with one logarithmic derivative are smooth enough across zeros by the large power: for example $h^a e^{-im\psi}d\psi=h^{a-2} e^{-im\psi}\Im(\bar s\,ds)$ and one derivative gives coefficients bounded by powers $O(h^{\Re a-2})$ with smooth bounded jets on compact sets. The same cutoff or continuous-extension argument applies to the two-form calculation below. At infinity $h+|\nabla s|\le C/R$ suffices to make the boundary terms vanish; at the axis the regular weighted terms vanish. There is no choice of a global phase.

On the wall $s=-1$, the outward normal of the exterior is $-\nu_D$, and the conormal derivatives of $g,\psi$ are respectively $\Re(\bar p q)$ and $\Im(\bar p q)$. The divergence with $z$-component $h^a e^{-im\psi}$ has zero total wall flux because this factor is constant on the complete wall and the axial normal integrates to zero. Hence
\[
 \begin{split}
 (a-1)X+Y-im C+2kT &= (-1)^{m+1}\Re F/(2\pi)=:P_1,\\
 (a-2)C-im Y-2kV &= (-1)^{m+1}\Im F/(2\pi)=:P_2,\\
                 aV-im T &=0 .
 \end{split}
\]
Also $J\,d\rho\wedge dz=h\,dh\wedge d\psi$. The form $d(h^a e^{-im\psi}d\psi)$ is $a h^{a-1} e^{-im\psi}dh\wedge d\psi$. Multiply by $\rho^2$ and integrate by parts; the wall derivative along the wall is zero. This gives
\[
                      A_m=X+2kT/a,\qquad B_m=Y+2kT/a .
\]
Eliminating $C,V$ from the three identities gives $(a-1)(a-2)A_m+(a-2+m^2)B_m=(a-2)P_1+imP_2$. This proves (2) on the initial half-plane.

## 2. Compact portion and absence of nonforward end poles

The true $H$ is zero-free outside a fixed large sphere by NRM55-1, using the known bounded-zero-piece fact R533 or the direct axial proof there and the perturbed root analysis. On the compact portion every zero stays away from the complete physical wall. The local signed charts of NTC54-6 §§2–3 therefore apply with $c=1$ and give the compact meromorphic continuation, with only simple possible poles at $m^2$. Smooth radial partitions may be used in the zero-free transition region.

Use $v=1/R$, $x=1-\cos\vartheta$, $\tau=x(2-x)$, and write the analytic outgoing profile of NRM55-1 now as $Q(v,x)$ by composition with $\mu=1-x$. Set $a_0=|Q|$, $\chi=\arg Q$, so $h=v a_0$ and $\psi=kx/v+\chi$. Subscripts of $a_0$ or $\chi$ here mean ordinary derivatives at the original fixed angular or radial coordinate. The tail integrals have the form
\[
        \int_0^{v_0}v^{-\nu-2}\int_0^2 e^{-imkx/v}
                    G(v,x;\nu)\,dx\,dv .                            \tag{4}
\]
Indeed the absolute meridian volume including $\rho$ is $v^{-4}dv\,dx$, and
\[
 \begin{split}
 J_0&=\rho J/v^2
       =\tau a_0\{(a_0+v(a_0)_v)(k+v\chi_x)
                     +(a_0)_x(kx-v^2\chi_v)\},\\
 G_n&=a_0^{-\nu}e^{-im\chi}
        \{v^2[(a_0+v(a_0)_v)^2+\tau((a_0)_x)^2]-k J_0\},\\
 G_l&=a_0^{-\nu}e^{-im\chi}
        \{a_0^2[(kx-v^2\chi_v)^2+\tau(k+v\chi_x)^2]-k J_0\}.
 \end{split}                                                         \tag{5}
\]
Take $G_n,G_l$ for $A_m,B_m$ respectively. For the orientation in (5), $\det D_{(\rho,z)}(R,x)=-\sqrt\tau/R$, so $\rho J=-\tau h(h_R\psi_x-h_x\psi_R)$.

Split off a smooth angular cutoff equal to one near $x=0$ and supported where the limiting $Q$ has no zero and the shear of NRM55-2 is the identity. For the rest use the sheared angle $\Theta(v,\theta)$ there. The oscillatory phase becomes $-mk(1-\cos\Theta)/v$. With $D_v=v\partial_v$ now at fixed $\theta$, its derivative has modulus bounded below by $c/v$ away from the forward cutoff. Its reciprocal and every fixed number of its $D_v$ derivatives are $O(v)$, by smooth dependence of the shear on $v$ down to zero.

For each compact set of complex $\nu$, the amplitude including the angular Jacobian in (4), after pulling back and taking **any** number of $D_v$ derivatives, is bounded by $C_j v^{-M}$ with one power $M$ independent of the number of derivatives. To see this, $Q$ has a finite-power lower bound and its positive logarithmic derivatives in $D_v$ are bounded by NRM55-2. Thus inverse powers of $|Q|$, the phase factor and $|Q|^{-\nu}$ retain their original power bounds under these derivatives. The first ordinary derivatives $Q_v,Q_x$ are analytic up to $v=0$ in the original coordinates; their pullbacks and $D_v$ derivatives are bounded. Express $(a_0)_v,(a_0)_x,\chi_v,\chi_x$ through these and the fixed inverse powers of $|Q|$. This proves the assertion for (5). The angular change of measure is $\sin\Theta\,\partial_\theta\Theta\,d\theta$, with bounded derivatives; no angular division at the backward pole is necessary.

In the measure $dv/v$ integrate by parts in $D_v$ against the oscillatory factor. Each operation divides by the phase derivative before differentiating the amplitude and gains a power $v$ by the estimates just proved. The identity initially holds in the region of absolute convergence sufficiently far to the left. Using sufficiently many steps for each compact $\nu$ set gives a holomorphic continuation there, since the upper boundary terms are entire and the remaining integral converges locally uniformly. The continuations agree by the identity theorem, using connected half-planes. This proves that **every nonforward angular part of the pure end is entire** in (1), including all the actual Hermite and backward Laguerre zeros of the far amplitude. A positive lower bound on that limiting amplitude was not assumed.

## 3. Exact forward term

Near $x=0$ the functions $G_n,G_l$ are analytic in $(v,x)$ and entire in $\nu$ because $Q(0,0)\ne0$. Use repeated integration by parts in $x$ in (4) with the forward cutoff. The lower endpoint terms are
\[
        \sum_{j=0}^{L-1}\left(\frac{v}{imk}\right)^{j+1}
                          \partial_x^j G(v,0;\nu)
\]
and the remainder is $O(v^L)$ uniformly on compact $\nu$ sets. The upper endpoint terms vanish. Then Taylor expansion in $v$ continues (4) meromorphically, with at most simple poles at the nonnegative integers. In particular
\[
 \boxed{\qquad
   \mathfrak R_m^{\,\rm forward}
      =-\sum_{j=0}^{N}
        \frac{\partial_v^{N-j}\partial_x^j G_l(0,0;N)}
                    {(N-j)!(imk)^{j+1}},\qquad N=m^2 .
 \qquad}                                                            \tag{6}
\]
The sign is the residue of the integral of $v^{N-\nu-1}$ at $\nu=N$. The compact-source recurrence determines every derivative in (6) from a finite set of genuine forward derivatives of the measured pattern. In particular no unknown nonforward near-zero limit enters that formula.

All steps are identities in the continued parameter, so (2) gives (3) using the compact simple-pole result and (6). Upon subtraction for two bodies with the same column, the forward term and the full complex wall load in (3) coincide. Only the compact residues survive, agreeing with NTC54-6. A smooth mixed incoming coefficient would add another oscillatory radial phase to $Q$ and invalidate the uniform logarithmic derivative and analytic forward expansion used in §§2–3. Thus the present absolute formula contains real pure-end information, but it does not establish a contradiction from equality of the two walls.