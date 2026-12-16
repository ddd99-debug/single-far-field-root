# NFL34-2. A joint two-variable continuation and a single-focus angular residue

Use NFL34-1 with $\sigma=+1$, $x=r+(X\cdot d-c)$, $v=r-(X\cdot d-c)$, $\mu=(2\pi)^{-1}(x,v)_*(q_D\,dS)$, and $p=e^{ikc}e^{ik(x-v)/2}$. Keep the same fixed axis, real focus $cd$ off the wall, and $k>0$. Use a bilinear transform. For $\Im z,\Im w>0$ put
\[
 B_z(x)=\frac{\exp\{ikx(1+z)/(2(1-z))\}}{1-z},\qquad
 T_D(z,w)=\int_0^\infty\!\!\int_0^\infty B_z(x)B_w(v)U_D^0(x,v)\,dx\,dv,
 \qquad M_D(z,w)=\int B_z(x)B_w(v)\,d\mu .
\]
Here $\Im[(1+z)/(1-z)]>0$, so ordinary integration suffices. The true compact oriented wall pressure in $M_D$ gives an analytic function on $(\mathbb C\setminus\{1\})^2$. Define
\[
             R_D(z,w)=\frac1{ik}\int_0^1 M_D(tz,tw)\,dt.          \tag{1}
\]
It is jointly holomorphic on $(\mathbb C\setminus[1,\infty))^2$. For the prescribed pure total,
\[
                  T_D(z,w)=-\frac{e^{ikc}}{k^2w}+R_D(z,w).        \tag{2}
\]
In particular a simple polar term, not a freely chosen radial integration constant, contains the pure incident field. The rest has the entire double array of Taylor coefficients
\[
 [z^j w^l]R_D=\frac1{ik(j+l+1)}
                     \int\phi_j(x)\phi_l(v)\,d\mu .                \tag{3}
\]
These satisfy $|[z^j w^l]R_D|\le C e^{C(\sqrt j+\sqrt l)}/(j+l+1)$ by compact support and the Laguerre series bound in NFL34-1.

## Derivation

For $s=U_D^0-p$, define $T_s$ by replacing the integrand $U_D^0$ by $s$. Equation (1) of NFL34-1 and direct differentiation give
\[
       A_x B_z=ik(z\partial_z+1/2)B_z,\qquad
       ik(z\partial_z+w\partial_w+1)T_s=M_D .                     \tag{4}
\]
Tests in the weak identity can be cut off through infinity, where the exponential decay beats the differentiated factors, and pass through both axial endpoints. Along $t\mapsto(tz,tw)$ the left side is $ik\,d[t T_s(tz,tw)]/dt$.

The outgoing prescription implies $T_s(tz,tw)=O_{z,w}(1)$ as $t\downarrow0$ for the fixed upper-half-plane pair. To check it, set $x=a u$, $v=(1-a)u$ with $0\le a\le1$. In the distant end the volume factor $u$ cancels the factor $u^{-1}$ of (5) in NFL34-1, leaving a bounded amplitude with $u$ derivative $O(u^{-2})$ uniformly in $a$. The phase there is
\[
              iku\left(\frac{a}{1-tz}+\frac{1-a}{1-tw}\right).
\]
The term in parentheses has positive imaginary part and real part bounded below by $1/2$ for small positive $t$. Integrate by parts once in $u$, then integrate over $a$. The compact part is bounded directly. Thus the integration constant of (4) is zero and $T_s=R_D$. The transform of the exact plane by two elementary integrals is $-e^{ikc}/(k^2 w)$, proving (2). Expanding the generating factors in (1) proves (3) without exchanging two undamped oscillatory integrals. This avoids an order-of-limits assumption at the joint spectral endpoint.

## Every finite zonal angular measure, including the poles

To test detection, allow an extra angular illumination given by a complex finite Borel measure $\nu$ of axial cosine $a\in[-1,1]$, with probability measure on each azimuthal ring. A smooth zonal density $h$ on the unit sphere has $d\nu=2\pi h(a)\,da$. For the actual mixed total the analog of (2) is
\[
 T_D(z,w)=-\frac{e^{ikc}}{k^2w}+R_D(z,w)
    -\frac{2}{k^2}\int_{-1}^1
       \frac{e^{ikca}}{(1-a)z+(1+a)w}\,d\nu(a).                    \tag{5}
\]
The pressure in $R_D$ is now the actual mixed pressure. The outgoing remainder proof is unchanged. For each averaged incident ring the field is $e^{ikca+ika(x-v)/2}J_0(k\sqrt{1-a^2}\sqrt{xv})$. Integrate first in $x$ with the Bessel Laplace formula of NFL34-1 and then in $v$. Explicitly the double kernel with factors $e^{-b x-d v}$ has integral $1/(bd+k^2(1-a^2)/4)$ for $\Re b,\Re d>0$. Taking
\[
 b=-\frac{ik}{2}\Big(\frac{1+z}{1-z}+a\Big),\qquad
 d=-\frac{ik}{2}\Big(\frac{1+w}{1-w}-a\Big)
\]
and including the generating prefactors gives the last term in (5). There is no singularity on the integration interval in the stated upper domain, even at the poles.

Consequently the slope residue, after subtracting only the specified plane, determines the entire extra angular measure at **one** real focus:
\[
 \lim_{\epsilon\downarrow0}
   i\epsilon\,\left[T_D(i\epsilon,i\epsilon t)
                 +\frac{e^{ikc}}{i\epsilon k^2t}\right]
       =-\frac{2}{k^2}\int_{-1}^1
            \frac{e^{ikca}}{(1-a)+(1+a)t}\,d\nu(a),\qquad t>0.   \tag{6}
\]
Indeed derivatives in $t$ at $t=1$ give all polynomial moments in $1+a$ of $e^{ikca}\nu$. Compact-interval polynomial density identifies this measure and the nonzero phase recovers $\nu$. Thus any open range of positive slopes suffices by analyticity. This includes off-axis belts, smooth densities touching either pole, pole atoms and arbitrary finite sums or finite measures of rings. It complements the one-sign fixed-coefficient and moving-focus tests of N48 and the two fixed-slice high-order tests of NFL34-1.

## The two physical bodies

If a strict pair matches then the compact difference $U_A^0-U_B^0$ equals the physical shell field. Its transform is entire in the two Laplace frequencies (away from the coordinate poles in the present variables). In particular it has no slope residue and is exactly $R_A-R_B$ on the joint cut domain. This is automatic also for the compact zero extension of an arbitrary Dirichlet shell eigenmode with **both** conormals, by (4). The genuine mixed double wall R998 has a nonzero extra residue by (6) on each single total, with exactly zero contribution to their difference. Thus all terms in (3) and even analytic continuation of the compact discrepancy fail by themselves to force the absent residue. Individual wall traces, or another independent physical relation, must still be used.
