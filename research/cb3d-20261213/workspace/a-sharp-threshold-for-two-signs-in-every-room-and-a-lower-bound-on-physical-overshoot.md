# A sharp transverse threshold for two signs and a quantitative excess above unit scattered amplitude

## Statement

Let \(W\) be any nonempty bounded connected open set in \(\mathbb R^3\), without a boundary regularity hypothesis, and let \(0\ne U\in H^1_0(W;\mathbb C)\) satisfy \((\Delta+k^2)U=0\), \(k>0\). Choose any unit vector \(e\) and \(t>0\). Put
\[
   R=|U|,\quad M=\int_W R^2,\qquad
   \lambda_\perp=M^{-1}\int_W |\nabla R-e\partial_e R|^2,\qquad
   \delta=\frac{t^2+\lambda_\perp-k^2}{t^2}.
\]
One can replace \(\lambda_\perp\) by any smaller positive lower bound, in particular the Dirichlet ground energy of a bounded open set in \(e^\perp\) containing the projection of \(\bar W\). Whenever \(\delta>0\), for every real \(\gamma\) and for both signs,
\[
 \left\|\big(\Re(e^{-it e\cdot x-i\gamma}U)\big)_\pm\right\|_{L^2(W)}
       \ \ge\ 10^{-10}\delta^6
                      \left(\frac{t}{k+t}\right)^4 \sqrt{M}.         \tag{X1}
\]
Positive and negative parts are nonnegative here. The strict threshold is sharp for Dirichlet modes even at the first eigenvalue. The constants and powers in the lower bound are not claimed optimal. At or below the threshold, one sign for even a single such quadrature on the whole chamber is possible only if \(U\) is a constant complex multiple of a real mode.

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Suppose arbitrary distinct original solids \(A,B\) have the same one full complex column. Let \(E\) be the unbounded common exterior. On **every** nonempty component \(W\) of \(G_A\setminus\bar E\), take \(U=U_A|_W\); also allow the other side separately. The statements above apply, and in this case both signs occur for every \(t>0\), even below threshold. In particular at the incident modulation,
\[
  \left\|(|s_A|-1)_+\right\|_{L^2(W)}
     \ge \frac{10^{-10}}{16}
          \left(\frac{\lambda_\perp}{k^2}\right)^6
                              \|U_A\|_{L^2(W)},\qquad e=d.           \tag{X2}
\]
These requirements also apply independently on every bounded component of \(\{U_A\ne0\}\) in the true fluid. They use the prescribed unit amplitude. No equality of the two fields in a bounded component of common fluid is used.

For instance, for one reference \(A\) choose a ball \(H\) of radius \(L\) outside which \(|s_A|<1\). Write \(D\) for a disk of radius \(2L\) containing the projection of \(\bar H\) in \(d^\perp\), and \(\lambda_D\) for its ground energy. Put \(v=4\pi^4/(3k^3)\) and
\[
     m=\inf_{V\subset H\cap G_A,\ |V|\ge v}
                    \|U_A\|_{L^2(V)}
\]
over measurable sets, with empty infimum infinite. Then \(m>0\). Whenever
\[
      \|(|s_A|-1)_+\|_{L^2(G_A)}
               < \frac{10^{-10}}{16}(\lambda_D/k^2)^6 m ,            \tag{X3}
\]
there can be no rival having an open material point outside \(\bar A\). In particular unit scattered modulus as a global upper bound suffices for that conclusion. This test concerns the actual reference field for the one input and does not resolve arbitrary prescribed data or exclude all possible smaller rivals.

## Proof

Normalize \(M=1\). Write \(J=\Im(\bar U\nabla U)=R^2 b\), where \(b\) is the local phase gradient off the zeros and is set to zero on them. The solution is analytic in \(W\) and its zeros there have measure zero. The energy decomposition is
\[
           \int|\nabla R|^2+P=k^2,\qquad
              P=\int R^2|b|^2 .
\]
All integrals without domains are over \(W\). The current is divergence free including after zero extension. For example test the weak equation against \(U\) times an arbitrary real smooth compactly supported function on space and take the imaginary part. Thus \(\int J=0\), using linear functions cut off outside a containing ball. Slicing the zero extension of \(R\in H^1_0(W)\) into transverse planes gives the claimed lower bound on \(\lambda_\perp\) by the Dirichlet inequality, immediately by approximation from smooth compactly supported functions. In particular \(0<\lambda_\perp\le k^2\) and \(\delta\le1\).

Let
\[
         w=e^{-it e\cdot x-i\gamma}U=u+i v_1,\qquad
         \theta=\arg w,\quad \nabla\theta=b-t e,\quad S=k+t .
\]
The argument is circle valued, and all functions of it below are periodic. We have \(\|\nabla w\|_2\le S\). For every real Lipschitz periodic \(f\) we have
\[
                 \int R^2 b\cdot(b-t e) f'(\theta)=0 .              \tag{X4}
\]
Test the weak equation with \(U f(\theta)\) directly. This belongs to \(H^1_0\) since \(w\mapsto w f(\arg w)\) is globally Lipschitz and zero at the origin, and the modulation factors are smooth on the bounded set. Taking the imaginary part gives (X4). Lipschitz tests follow by the same chain rule or periodic smoothing. We need only piecewise smooth tests with finitely many break angles. On the preimage of any such angle the local gradient of \(\theta\) vanishes almost everywhere, so the value assigned to \(f'\) there is irrelevant in (X4).

Consequently the signed measure pushed to the circle by \(\theta\) from \(R^2 b\cdot(b-t e)\,dx\) is exactly \(P\) times uniform probability. Its total mass is \(P\) by \(\int J=0\) and all its nonconstant Fourier coefficients vanish by (X4). In particular a missing open interval of angles implies \(P=0\), hence constant phase on an open ball with \(U\ne0\) and one real mode up to a constant by analytic identity. One sign of \(u\) entails such a missing interval. This already treats the assertion about arbitrary \(t\) for nonreal modes.

### Small negative part controls the phase energy

Set \(\epsilon=\|u_-\|_2\le1\). The equations are
\[
  \Delta u=2t\partial_e v_1-(k^2-t^2)u,\qquad
  \Delta v_1=-2t\partial_e u-(k^2-t^2)v_1 .
\]
Both right sides have \(L^2\) norms at most \(3S^2\). Test the first with \(u_-\) to obtain
\[
                        \int|\nabla u_-|^2\le3S^2\epsilon .
\]
In the second test with \(v_1\) truncated between \(-u_-\) and \(u_-\). This is an \(H^1_0\) function of norm at most \(\epsilon\) in \(L^2\). On \(C=\{|v_1|<u_-\}\) its gradient is \(\nabla v_1\), and elsewhere its gradient has magnitude at most \(|\nabla u_-|\) almost everywhere. Thus
\[
           \int_C |\nabla v_1|^2
             \le 3S^2\epsilon+ S\|\nabla u_-\|_2
             \le5 S^2\sqrt\epsilon .
\]
This gives \(\int_C|\nabla w|^2\le8 S^2\sqrt\epsilon\) and \(\int_C R^2\le2\epsilon^2\). The angular interval of \(C\) has length \(\pi/2\). By the uniform signed measure above and \(R|\nabla\theta|\le|\nabla w|\),
\[
 \frac P4
       =\int_C R^2 b\cdot\nabla\theta
       \le \int_C |\nabla w|^2+
                t\left(\int_C R^2\int_C|\nabla w|^2\right)^{1/2},
      \qquad
                      P\le48 S^2\sqrt\epsilon .                     \tag{X5}
\]

### A longitudinal inequality with the actual transverse energy

Assume \(0<\delta\le1\). Put \(a=1-\delta/4,\ \beta=\pi/2+\pi\delta/16\) and use the odd periodic function on \([-\pi,\pi]\) given by
\[
         f(\theta)=a\tan(a\theta)\quad (|\theta|\le\beta),
\]
continued linearly to zero at \(\pm\pi\). We have \(\pi/2-a\beta\ge\pi\delta/16\), so \(|f|\le8/\delta,\ |f'|\le64/\delta^2\) and \(f'-f^2=a^2\) on the central interval, choosing the central derivative at the breaks. On its complement \(u_-\ge(\delta/8)R\), by the sine lower bound. Thus
\[
               \int (f'-f^2)R^2\ge a^2-8256\epsilon^2/\delta^4 .
\]
To check the longitudinal cost expand the nonnegative integral of
\((\partial_e R-t f(\theta)R)^2\). Integration by parts gives
\[
 \int |\partial_e R|^2
      \ge t^2\int(f'-f^2) R^2-t\int R^2 f' b\cdot e
      = t^2\int(f'-f^2)R^2-\int R^2 f' |b|^2.                      \tag{X6}
\]
The integration uses the zero extension of \(R^2 f(\theta)\), a \(W^{1,1}\) function by the product rule for \(R\) and the Lipschitz composition \(R f(\theta)\) of \(w\). The last equality is (X4). No single-valued phase on the chamber is required.

The left side is at most \(k^2-\lambda_\perp=t^2(1-\delta)\), also if using a lower bound instead of \(\lambda_\perp\). With \(a^2\ge1-\delta/2\), (X5)–(X6) imply
\[
           t^2\delta/2\le 8256 t^2\epsilon^2/\delta^4+
                              3072 S^2\sqrt\epsilon/\delta^2 .
\]
This is impossible for \(\epsilon<10^{-10}\delta^6(t/S)^4\), by substitution and \(\delta,t/S\le1\). Replacing \(\gamma\) by \(\gamma+\pi\) proves the other sign of (X1).

Sharpness of the threshold follows on the product of a smooth bounded connected transverse region with the interval \((-\pi/(2t),\pi/(2t))\), using the positive transverse first mode times \(\cos(t e\cdot x)\) with longitudinal origin at the midpoint. Then \(k^2=\lambda_\perp+t^2\) and the demodulated real part is nonnegative for \(\gamma=0\). This is an example about the mode inequality, not a scattering counterexample.

### Application to one plane

In a nonempty omitted component, both traces of the indicated physical field are zero in the sense needed for \(H^1_0\). Indeed on frontier points in the open own fluid the field is zero by equality from the unbounded joint exterior, the true trace on the other obstacle, and continuity. On the own wall this is its physical condition. The component is bounded and the restrictions are smooth up to the own wall with bounded gradients. Cut off the field at modulus below \(\rho\), with the Lipschitz cutoff equal to one above \(2\rho\) and of slope at most \(2/\rho\). The products have compact support in the component and converge in \(H^1\) by dominated convergence, so the assertion follows by interior smoothing. The same proof works on each bounded nonzero component of one physical field. No nonzero real linear combination of the two quadratures vanishes on a fluid open set since it would vanish in the connected own exterior, contrary to the unit plane and decay at infinity. Thus \(P>0\) in each case. Equation (X2) follows from (X1) since \(t=k\) gives \(\delta=\lambda_\perp/k^2\) and pointwise
\[
              |s_A|\ge 1-\Re(e^{-ik d\cdot x}U_A).
\]

Any protruding material point of a rival lies outside the closure of the unbounded joint exterior. A nonzero point in the open protrusion exists by interior continuation and cannot join infinity without crossing a zero of \(U_A\) on the relative frontier of that exterior. Its bounded nonzero component lies in \(H\) up to the sphere, since the entire outside has no zeros. The Faber–Krahn inequality with ball first eigenvalue \(\pi^2/r^2\) gives volume at least \(v\). The infimum \(m\) is positive since a nontrivial analytic function in the connected fluid has measure-zero zero locus, so on the finite-volume set \(H\cap G_A\) its sufficiently small sublevel sets have volume less than \(v/2\). Apply (X2) to this component to contradict (X3). This proves the physical claims.

