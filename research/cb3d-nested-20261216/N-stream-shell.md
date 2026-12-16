# N145. A compact change of potential, its boundary operator and the original shell

In this note \(x=\rho\ge0,\ z=d\cdot X\), the axial differential operator is
\[
             L=\partial_x^2+x^{-1}\partial_x+\partial_z^2+k^2.
\]
Use \(\Delta=\partial_x^2+\partial_z^2\) for the **flat** meridian Laplacian. There is no change to the question, which has zero additional potential. A parameter is used for an exact auxiliary calculation. The resulting identities include actual conormals and full-shell testing at parameter zero.

Suppose there is a matched axial pair. Let \(u,v\) be the real and imaginary parts of the actual total in the shell, \(U=u+iv\). They are equations at the same \(k\), not two prescribed incidences. Use the frozen geometry, rotation and continuation to identify those same functions outside \(B\). Let \(q=u_{\nu_B}+iv_{\nu_B}\) on \(B\), where \(\nu_B\) points out of the material. First work with the compact shell functions \(u,v\) extended by zero on both sides when constructing their current.

For any two solutions \(f,g\), introduce the bilinear stream with derivatives
\[
    \nabla \omega(f,g)=x J(f\nabla g-g\nabla f),\qquad J(a,b)=(b,-a).
\]
The form is closed by the weighted equations. For compact \(u,v\) both traces are zero, so this form continues by zero across both complete walls and is still closed distributionally. There is a real single-valued \(h=\omega(u,v)\), normalized zero outside \(B\) on the meridian. It vanishes on the entire free axis by continuity and the factor \(x\); use the distributionally closed continuation to all the positive half-plane, rather than asserting vanishing periods for arbitrary exterior data. Its value in \(A\) is a constant \(h_A\), zero if \(A\) meets the axis. At either wall, \(\nabla h=0\). In fact both \(u,v\) have a common defining function as factor, so the two terms in \(u\nabla v-v\nabla u\) have difference vanishing at least quadratically there. In particular \(h\) is \(C^2\) across the walls. Near a regular portion of the axis in the fluid it is even and smooth in signed radius, since \(u,v\) are. All wall integrations below are in the meridian with the factor \(x\), equivalent to three dimensions after multiplication by \(2\pi\).

## The transformed solutions

For a smooth axial solution \(Lw=0\) in the shell, with zero trace on \(A\), define
\[
       \alpha=\omega(u,w),\quad \gamma=\omega(v,w),\quad
       D(w)=u\gamma-v\alpha .
\]
Choose zero stream values on \(A\). The streams exist on the full shell: their forms can be extended by zero inside \(A\), and their circulation on the remaining circuit if \(B\) is toroidal is zero. In detail, in the open positive half-plane the positive meridian of \(B\) is simply connected, a disk when \(B\) misses the axis and the interior of the positive half of a signed disk otherwise. On this meridian the continued forms are distributionally closed since both traces vanish on \(A\). Their potentials are constant on the connected positive meridian of \(A\). The same reasoning applies when \(A\) meets the axis. On any free axis intervals the potentials can have constant values, with smooth even extensions there.

The following identities use the original \(L\):
\[
 \begin{split}
  \nabla D&=\gamma\nabla u-\alpha\nabla v-w\nabla h,\\
  LD&=-2w\,\Delta h,\\
  2\nabla D\cdot\nabla h&=D\,(\Delta h-h_x/x)-2w|\nabla h|^2 .         \tag{1}
 \end{split}
\]
Indeed \(\Delta h=h_x/x+2x[u,v]\), where \([u,v]=u_x v_z-u_z v_x\). The first identity follows by expanding the streams. In the divergence of the first two terms the extra derivative contribution is
\(\nabla u\cdot\nabla\gamma-\nabla v\cdot\nabla\alpha
=\nabla w\cdot\nabla h-2xw[u,v]\). This gives the second identity. The last follows by taking the scalar product with \(\nabla h\), since \(\nabla u\cdot\nabla h=xu[u,v]\) and \(\nabla v\cdot\nabla h=xv[u,v]\).

Let \(P=1+\lambda h>0\), for instance for all sufficiently small real parameters. Put
\[
 V_\lambda=2\Delta\log P,\qquad T_\lambda w=w+\lambda D(w)/P .
\]
Then
\[
                      (L+V_\lambda)T_\lambda w=0.                    \tag{2}
\]
Direct verification uses \(L(w)=0\), (1), and
\[
  (L+V_\lambda)(D/P)
      =-\tfrac{2w}P\Delta h+\tfrac{2\lambda w}{P^2}|\nabla h|^2 .
\]
Thus no two-dimensional unweighted field equation is substituted at any point. The potential is zero in each material and exterior component off the shell where \(h\) is constant, with a bounded continuous continuation through the walls. The streams for \(w=u,v\) give, with the specified normalization,
\[
             T_\lambda u=\frac{1+\lambda h_A}{1+\lambda h}\,u,\qquad
             T_\lambda v=\frac{1+\lambda h_A}{1+\lambda h}\,v.
\]
Indeed \(\omega(u,v)\) normalized on \(A\) equals \(h-h_A\). In particular if \(U\) is the physical solution and one uses \(U/P\) in the shell and the unchanged \(U\) outside \(B\), the two values and first derivatives match across \(B\), because \(h=0,\nabla h=0\) there. This is an exact solution for an auxiliary potential supported in the shell in the exterior of the original \(A\), with the same plane and radiation and the same far field, for each such \(\lambda\). Its inner conormal is divided by \(1+\lambda h_A\). This does not assert another homogeneous medium realization. The current \(h\) cannot be constant in the shell for the actual plane: otherwise on a small nonzero patch the phase of \(U\) would be constant, so unique continuation makes a real linear combination of the two entries vanish throughout the exterior of \(A\), impossible on the real axial end. Also \(\Delta h\not\equiv0\) by the zero Cauchy data on \(B\).

## Exact wall relation for all test solutions

\(T_\lambda w\) has the same Dirichlet traces as \(w\). Its inner conormal in the normalization above does not change, because \(\alpha=\gamma=0\) there. Its outer conormal changes by precisely
\[
           \lambda (u_{\nu_B}\gamma-v_{\nu_B}\alpha).                 \tag{3}
\]
In particular this applies to the **entire** axial Dirichlet eigenspace, with no condition on its dimension. For a shell eigenfunction the two outer stream values are constants, and (3) lies in the span of the two physical conormals. Constants can be nonzero when the meridian shell has two closed boundary circles. It is not legitimate to set both end normalizations to zero independently.

For general \(w\) let \(f\) denote its outer trace. For the tangent \(\tau=(\nu_z,-\nu_x)\), arc length oriented by \(\tau\), and \(q_1=\Re q,\ q_2=\Im q\),
\[
            \partial_\tau\alpha=-x q_1 f,\qquad
            \partial_\tau\gamma=-x q_2 f .
\]
Every such trace is orthogonal in the bilinear sense to every shell conormal, by Green's formula, including on toroidal walls. For an arbitrary starting point \(o_B\) on the generating arc or circle, (3) divided by \(\lambda\) therefore has the expression
\[
 \begin{split}
     q_1(s)\gamma(o_B)-q_2(s)\alpha(o_B)
       + \int_{o_B}^s x(t)
       [q_2(s)q_1(t)-q_1(s)q_2(t)] f(t)\,dt .                          \tag{4}
 \end{split}
\]
At a pole take the one-sided value. On an interval one can choose an endpoint as start. The two constants in (4) disappear only after testing with an admissible trace or passing to the quotient by the conormals.

For another axial solution \(Lg=0\) with \(g=0\) on \(A\), test the second equation of (1) against \(g\). From \(D=0\) on both walls and (4) one obtains the exact equality
\[
 \begin{split}
 -2\int_{\Omega^{\rm mer}} x\,g w\,\Delta h\,dx\,dz
   =\int_{t<s} x(s)x(t)\,g(s)
       [q_2(s)q_1(t)-q_1(s)q_2(t)] f(t)\,dt\,ds .                     \tag{5}
 \end{split}
\]
Use the wall with the selected start and the order along it. On a circle the value is independent of that start, by the same orthogonality. Green's formula uses regularity at the axis, so axial segments supply no extra term. By the vanishing full products of the two conormal moments, (5) is symmetric in the traces of \(g,w\); equivalently symmetrize the kernel with half the order sign. Changing either test by an arbitrary shell eigenfunction leaves the expression unchanged. The volume integrand must retain the **flat** \(\Delta h\), including the \(h_x/x\) term in its expression. There is no derivative of a singular phase in these formulas.

## Countertest

This construction preserves the original physical fields at parameter zero, including the pressure used in (4), but (1)–(5) hold for every pair of real shell eigenfunctions. If the physical input were a genuinely mixed matching illumination, the same continuation of \(U/P\) would work for that changed illumination, including for R998. A conclusion from the shell shear alone would therefore be false. Additional information at the pure end is needed. A nonzero auxiliary \(V_\lambda\) is not a legal counterexample to the original claim.
