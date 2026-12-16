# N147. The real exterior end of the stream transformation

Use the same coordinates and orientation as N145. This note retains the actual axial pressure and the two physical far-field determinations. For each obstacle \(D\) take the real stream \(h_D\) of the **whole** physical total \(U_D\) extended by zero in the material. Normalize \(h_D=0\) on the real axis; equivalently
\[
       h_D(x,z)=\int_0^x t\Im(\overline{U_D^0}(t,z)
                                         \partial_z U_D^0(t,z))\,dt.
\]
The full-plane exactness argument of N145 gives
\[
           (h_{D,x},h_{D,z})=x(j_z,-j_x),\qquad
                j=\Im(\overline{U_D^0}\nabla U_D^0),
\]
without phase or period hypotheses. In the material \(h_D\) has a constant \(c_D\), necessarily zero if the axis is met. Write \(h_0=kx^2/2\). If the two original data match, \(h_A=h_B\) in the exterior of \(B\), since the derivatives agree and the exterior meridian reaches the free axis. Moreover
\[
                             h_A=h_B+h                               \tag{1}
\]
on the whole meridian for the compact \(h\) of N145. In particular the shell current stream is \(h_A-c_B\) there.

For every sufficiently small positive \(\lambda\), put
\[
 P_D=1+\lambda h_D,\quad V_D=2\Delta\log P_D,\quad
 P_0=1+\lambda k x^2/2,\quad \chi=P_0^{-1},\quad
 V_0=2\Delta\log P_0,\quad Z_D=U_D^0/P_D .
\]
Here \(\Delta\) is the planar operator of N145. Then, with the actual pressure in the original orientation,
\[
  (\Delta_3+k^2+V_D) Z_D
                 =(1+\lambda c_D)^{-1} q_D\,dS_D,\qquad
                   Z_D-\chi p\in H^1(\mathbb R^3).                   \tag{2}
\]
The last membership uses the *whole three-dimensional norm*. The free transverse problem has an exact positive square-integrable zero mode \(\chi\), since \((\Delta_\perp+V_0)\chi=0\). It satisfies the nonnegative form identity
\[
 \int_{\mathbb R^2}(|\nabla f|^2-V_0|f|^2)
                  =\int_{\mathbb R^2}\chi^2|\nabla(f/\chi)|^2
\]
for compact smooth \(f\), by integration by parts. The total axial current across each transverse section, including all fluid intervals, is exactly
\[
                  2\pi\int_0^\infty x\,\Im(\bar Z_D Z_{D,z})\,dx
                  =2\pi/\lambda=k\|\chi\|_{L^2(\mathbb R^2)}^2 .       \tag{3}
\]

## Estimates and the original purity test

To separate what uses the absence of an added illumination, temporarily allow a smooth axial Herglotz correction in addition to \(p\). In the far region write \(r^2=x^2+z^2,\ \mu=z/r\) and
\[
 U_D=p+r^{-1}\sum_{\sigma=\pm1}\exp(i\sigma kr)a_\sigma(\mu)
                     +O(r^{-2}).
\]
The two radial symbols have smooth angular coefficients and the remainders can be differentiated in the radial symbol convention. This follows for the scattered layer by its compact representation and for the smooth Herglotz term by integration by parts in the cosine about the observation direction, with smooth circle averages. In particular \(a_+=F_D/(4\pi)\) and \(a_-=0\) in the prescribed pure problem. In the mixed test \(a_-=-2\pi h_{\rm in}(-\hat X)/(ik)\) if the angular integral uses unnormalized spherical area and density \(h_{\rm in}\).

Uniformly in angle one has
\[
               h_D-h_0=O(1),\qquad
               |\nabla(h_D-h_0)|\le Cx/r .                            \tag{4}
\]
Indeed \(-\partial_\mu h_D=r^2 j_r\) on large spheres, and the leading part is \(k r^2\mu\). The cross terms are the real parts of
\[
             kr(\sigma+\mu)e^{ikr(\sigma-\mu)}a_\sigma(\mu).
\]
Integration from \(\mu=1\) bounds them by a constant by a single angular integration by parts. The remaining terms are bounded and the derivative estimate is immediate from the current. This proves (4) and \(P_D\asymp_\lambda 1+x^2\) for sufficiently small \(\lambda>0\), using boundedness on the compact core. Equation (2) follows by (1) of N145 or directly by the product rule, and continuity with the actual conormal jump. Formula (3) is integration of \(h_{D,x}/P_D^2=\partial_x(h_D/P_D)\) from the free axis to infinity. This calculation does not assume positivity of the pointwise current.

For the three-dimensional estimate of the difference use
\[
 Z_D-\chi p=(U_D-p)/P_D-\lambda p(h_D-h_0)/(P_D P_0)
\]
in the exterior. The first term and its first derivatives are \(O_\lambda(1/(r(1+x^2)))\). For \(x\le r/2\), integrating the derivative in (4) horizontally from the free axis gives the sharper \(|h_D-h_0|\le C x^2/r\), since \(|z|\ge \sqrt3r/2\) on this range. For \(x>r/2\) use the first bound of (4). Thus the second term and its first derivatives also satisfy the preceding decay estimate. Its square is integrable for \(2\pi x\,dx\,dz\) outside a large ball. Inside, use continuity and the piecewise regularity of the actual fields. This proves (2).

The following more precise part of the potential distinguishes the pure experiment. At every fixed \( -1<\mu<1\),
\[
  r^2(V_D-V_0)
     =-8 k\sum_{\sigma=\pm1}\sigma
                \Im\!\big(e^{ikr(\sigma-\mu)}a_\sigma(\mu)\big)
                           +O_{\mu,\lambda}(1/r).                    \tag{5}
\]
Indeed \(\Delta h_D=j_z+2x\Im(\bar U_{D,x}U_{D,z})\) gives
\[
       \Delta h_D = k-2 k^2(1-\mu^2)
              \sum_\sigma \sigma\Im(e^{ikr(\sigma-\mu)}a_\sigma)
                      +O_\mu(1/r).
\]
The derivative-square term in \(2\Delta\log P_D\) differs from its free value by \(O_{\mu,\lambda}(r^{-3})\), by (4). This proves (5). At each \(\mu\ne0,\pm1\) the real oscillations have distinct nonzero absolute frequencies. The coefficient at \(-k(1+\mu)\) can be isolated by an ordinary long-interval exponential average. Its vanishing throughout these angles forces \(a_-=0\) everywhere by continuity. Thus within the stated class of illuminations this test recovers absence of the entire smooth correction, even for one supported away from both poles. The coefficient-one input was fixed separately; an arbitrary singular change at a pole is not being tested.

## A dual identity in the transformed representation

For \(\psi_\pm=\chi\exp(\pm ikz)\), the exact pressure satisfies
\[
 \frac1{1+\lambda c_D}\int_{\partial D}\bar\psi_\pm\,q_D\,dS
       =\lim_{T\to\infty}\int_{\mathbb R^3}
         \zeta(z/T)\bar\psi_\pm\,(V_D-V_0) Z_D\,dX,                    \tag{6}
\]
where \(\zeta\) is any smooth compactly supported real cutoff equal to 1 near 0. To prove it test the equation for \(Z_D-\chi p\) with \(\zeta(z/T)\bar\psi_\pm\), integrating on the full space. The test is in \(H^1\) for fixed \(T\) and can be approximated by compact transverse cutoffs; \(V_D\) is bounded by (4), the differentiated stream and boundedness on compact sets. The residual of the test under \(\Delta_3+k^2+V_0\) has \(L^2\) norm \(O_\lambda(T^{-1/2})\). Thus (2) removes this residual. This proves the limit, without interchanging a conditionally convergent integral and a spectral projection.

At a match subtraction leaves only compact differences by (1). In \(A\) both transformed fields vanish. In the shell the remaining source is exactly the one obtained from applying the free operator to the transformed compact state. Thus the sign of the transverse form does not supply a sign to the full three-dimensional equation at \(k^2>0\). In particular (2), (3), (4) and (6) also hold for a genuine smooth-correction double wall. Only the distinct oscillations in (5) have distinguished it here, and they cancel in the compact difference. These transformed real potentials are a calculation with the physical solution; allowing them as new media would change the uniqueness question.
