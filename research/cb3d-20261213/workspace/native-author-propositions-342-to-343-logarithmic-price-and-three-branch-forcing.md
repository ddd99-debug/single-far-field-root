# Proposition 342. The unique radial cancellation and the line measure with a logarithmic factor

## statement

Use any real circle coordinates \(Z=X+iV,\ R=|V|>0\), either original or after a real inversion in its chart. On a single ordinary contact in these coordinates use \(L,\lambda,C\) in the coordinate geometry, as in Proposition 341. In the flux of \(d^cp\wedge dd^c f(R)\) take \(p\) vanishing on the face with \(dp=-g\,ds\) there, \(s\) the local clearance and \(g>0\). With the positive counting orientation the signed density is
\[
         g R^2 L\left(\frac{f'(R)}R+
                 \left(f''(R)+\frac{f'(R)}R\right)|C|^2\right)
                                                dS_y\,d\theta .      \tag{342.1}
\]
Consequently the unique radial choices with no angular slope dependence on an interval of radii are \(f(R)=a\log R+b\) there. They give \(a g L\,dS_y\,d\theta\). The form \(dd^c\log R\) itself is invariant under the real inversions above, away from their poles. It has Hermitian signature \((2,1)\).

There is a literal signed-factor identity on every regular complex surface in Proposition 340, using its inverted coordinates. As currents with locally finite measure coefficients on the surface,
\[
    dd^c (R^2/2)\wedge dd^c\log R
                       =(dd^c R)^2 .                        \tag{342.2}
\]
In particular the full real term on the right is retained, and the left side is nonnegative. An arbitrary positive first factor cannot replace \(dd^c(R^2/2)\).

## proof

Use the Hermitian quadratic evaluation \(\mathcal H_\omega(T)=\omega(T,iT)\) for a real \((1,1)\)-form. For a function of the imaginary norm this is just the sum of the real Hessian evaluations of \(f(|V|)\) on the real and imaginary parts of the complex vector \(T\). Write \(w=V/R\). For \(T=e-Cm\) as in Proposition 341 one has
\[
    |\operatorname{proj}_{w^\perp}T|^2=1+|C|^2,\qquad |w\cdot T|^2=|C|^2 .
\]
The two Hessian eigenvalues are \(f'/R\) in \(w^\perp\), \(f''\) along \(w\). Multiplication by the area \(R^2 L\) from the two frame directions in the kernel of \(\alpha\), and by \(g\) from the last direction, proves (342.1), with sign fixed by \(f(R)=R\). Solving \((Rf')'=0\) gives the assertion. Since inversion sends \(R\) to \(R/|Q_c|\) and \(\log|Q_c|\) is pluriharmonic, the logarithmic form is invariant. Its quadratic evaluation is
\[
          R^{-2}\big(|T|^2-2|w\cdot T|^2\big).
\]

For (342.2) regularize by \(r=(R^2+\epsilon^2)^{1/2}\). Then
\[
 dd^c(r^2/2)=r\,dd^c r+dr\wedge d^cr,\qquad
 dd^c\log r=r^{-1}dd^c r-r^{-2}dr\wedge d^cr .
\]
The cross terms in their product cancel, leaving \((dd^c r)^2\). To pass to the limit, observe that \(dd^c(r^2/2)\) is fixed smooth, \(\log r\) converges in local \(L^1\) since \(R\) is comparable to transverse distance near the regular real locus by Proposition 340, and the squares converge by the same proposition. This gives the positive measure with its full real term. On a complex plane containing \(w\), a positive rank-one first factor supported in the other complex coordinate gives negative product by the negative eigenvalue along \(w\).

# Proposition 343. Three physical contact branches force the signed logarithmic form even for a geometry-dependent local choice

## statement

For the one prescribed plane there are a fixed auxiliary solid and a family of true physical sheets of the kind in Proposition 339, with a triple terminal \(Z_*\) of the auxiliary solid. Consider **any** smooth real ambient \((1,1)\)-form \(\Omega_0\) near this terminal, fixed across the physical family. It may depend on the entire auxiliary geometry and need not be closed. Take \(p=-s/(\delta+s)\) on the open side as in Proposition 340.

Suppose on each nearby single-contact face, at each fixed target, the limiting density of \(d^cp\wedge\Omega_0\) against \(dS_y\,d\theta\) on the available simple physical sheets is independent of their complex slope \(C\) in (342.1). Then \(\Omega_0(Z_*)\) is a real multiple of \(dd^c\log|\Im Z|\) there. If in addition the singular part of \(dd^cp\wedge\Omega_0\) at nearby transverse interior switches must have one fixed weak sign on all these physical sheets, that multiple is zero. In particular the nontrivial logarithmic replacement fails on actual sheets even away from its real singularity.

Here independence is for fixed position, including fixed circle and frame, while the physical zero graph varies. Neither a sign depending on that graph nor a degeneration of the chosen form to zero at all triple terminals is excluded.

## proof

Use the scaled graph construction of Proposition 339. At \(Z_*=i e_3\) the characteristic circle is the horizontal unit circle. Choose three distinct horizontal unit vectors \(u_1,u_2,u_3\), with \(u_1=e_2,\ u_2=-e_2\), and \(u_3\) close to \(u_1\) but distinct. Take small disjoint spherical tips external to the unit ball at \(y_j=-u_j\), pointing toward the origin with normals \(u_j\). All have positive curvature and give strictly quadratic minima with
\[
                     m_j=u_j+i e_3,\qquad \lambda_j=1 .
\]
The three complex rows \(m_j\) are independent since the three points on the unit circle are noncollinear. In particular the signed minimum functions \(s_1,s_2,s_3\) have independent real differentials \(\Re(m_j\cdot dZ)\). There are no further contacts in the construction below.

Join the three balls to the same type of depressed base as before, keeping all attachments strictly outside the closed unit ball and smoothing away from the tips. One may run short arcs radially out from their backs then pass around the ball above the depressed base to separate attaching disks, avoiding the other tips and each other by small perturbations and taking thin tubes. This again gives a connected ball-like auxiliary solid with the full required smooth boundary and exterior. The margin construction outside the depression keeps all the physical continuations defined on this auxiliary exterior. Near \(Z_*\) and for every plane sufficiently near \(dY=0\) use the small polynomial graph interpolants of Proposition 339 through the target with the prescribed tangent plane. For this configuration use the path
\[
            (t X_0,G(t X_0,t S_0),t S_0),\qquad 0\le t\le1.
\]
In the limiting flat case at \(Z_*\) the circles grow concentrically to radius one, and each minimum has derivative \(-1\) at the endpoint. For all sufficiently close data, compact separation before the last short interval and negative derivatives throughout that interval give free paths when the three terminal heights are nonnegative. The physical sheets on these paths are the true ones by the analytic construction. The derivative ratio and tangent Hessian tests in Proposition 339 may still be imposed. In particular simple contacts are available in an open set of tangent planes at each single face, because all \(u_j\cdot e_2\) are nonzero and the planes vary near \(dY=0\).

For fixed contact with null vector \(m=n+i v\) and real unit circle tangent \(e\), the relevant Hermitian expression is
\[
               \mathcal H_{\Omega_0}(e-Cm)
\]
times the fixed positive factor \(gR^2 L\), by the two horizontal derivatives in Proposition 341. The number \(C=N\cdot e/(N\cdot m)\) ranges over an open subset of the complex plane as the complex normal \(N\) varies over an open set of simple planes, since \(e,m\) are independent. Independence of \(C\) forces
\[
             B(m,\bar m)=0,\qquad B(m,\bar e)=0
\]
for the Hermitian form \(B\) with \(B(T,\bar T)=\mathcal H_{\Omega_0}(T)\). Each single-contact face approaches \(Z_*\), by the independence of the three clearance differentials. Thus these equations hold there for every \(m_j\). The vectors \(m_j,e_j\) span the bilinear orthogonal complement of \(m_j\). Hence
\[
                 B(m_j,\bar T)=b_j\,\overline{m_j\cdot T}.
\]
For \(j\ne l\), \(m_j\cdot m_l=u_j\cdot u_l-1\) is nonzero real. Hermitian symmetry forces \(b_j=\bar b_l\) for every such pair. Three indices imply a single real value. The independence of the three rows now gives
\[
             B(T,\bar T)= b\big(|T|^2-2|e_3\cdot T|^2\big)
\]
by testing the first entry on the basis \(m_j\). This proves the first claim.

Use the interior switches \(s_1=s_2>0,\ s_3>s_1\) tending to \(Z_*\), again available by independence. For \(f=s_2-s_1\) the sole singular part of \(dd^cp\) there is a positive multiple of \(\delta_0(f)\,df\wedge d^cf\), by differentiating the maximum of the two smooth potentials. Thus the tested sign is that of \(B\) on the complex line in the test tangent plane killed by \(a_2-a_1\), where \(a_i=ds_i+i d^cs_i\). At \(Z_*\), \(\ker(a_2-a_1)\) is \(dY=0\). There the displayed form for \(b\ne0\) has both signs. Choose, for example, lines in directions \(e_3\) and \(e_1+\epsilon e_3\) for \(0<\epsilon<1\); neither is killed by \(a_1\). Each line is the intersection with a complex test plane arbitrarily close to \(dY=0\) but distinct from it, on which \(a_1,a_2\) are independent. These strict signs and transversality persist at the nearby interior switches, where both planes are available on the indicated genuine physical fields. The conclusion \(b=0\) follows.

The common auxiliary solid here need not be the wall of any realizer and the different test planes need not occur for the same measured column. This is an obstruction to a form estimate with the specified uniformity.
