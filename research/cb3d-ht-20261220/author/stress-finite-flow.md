# Local test of the angular-current argument at a fixed crossing

**Scope.** Author countertest for the half-turn experiment in the three-dimensional one-plane problem. This is independent of the proposed finite-mode elimination step. It takes no step from a finite truncation to a full infinite series. The independent physical angular phase test is in pressure-azimuth.md.

## 1. A local version with no angular degree assumption

Let \(R(x,y,z)=(-x,-y,z)\). Suppose two real analytic real-valued solutions \(X,Y\) of the same Helmholtz equation are defined near a noncentral point of the rotation axis. Suppose both vanish on two transverse smooth surface germs exchanged by \(R\) there. Use ordinary spherical coordinates \(r,\omega\) about the centre of the rotation, taking the centre to be any specified point on the axis distinct from the crossing. Assume
\[
 X\partial_rY-Y\partial_r X=0,\qquad
 X(r,R\omega)Y(r,\omega)-Y(r,R\omega)X(r,\omega)=0.                 \tag{F1}
\]
Then the two real solutions are linearly dependent on a neighborhood. In particular one cannot have independent real solutions with \(P(\omega)Y=Q(\omega)X\) for a nontrivial real analytic angular pair defining an \(R\)-invariant ratio. This includes two even real spherical harmonics of the same degree. The two identities are meant before division by nodal factors.

Local graph coordinates are automatic here. If a unit normal to the first surface at the point is \(\nu=(\nu_\perp,\nu_z)\), transversality means \(\nu\) and \(R\nu\) are not parallel. Hence \(\nu_z\ne0\) and \(\nu_\perp\ne0\). The radial direction is vertical up to sign. Thus write the two walls as \(r=a(\omega)\), \(r=b(\omega)=a(R\omega)\) locally, and \(h=(b-a)/2\). Transversality gives \(dh\ne0\) there. No global radial graph, global seam, or order of the common zeros is assumed.

The same conclusion holds with the first identity in (F1) replaced by \(X\partial_zY-Y\partial_zX=0\) and the second imposed at points related by \(R\). In that case use \(z\) as the longitudinal coordinate and \((x,y)\) as transverse coordinates. This version includes a crossing at the chosen origin. We prove the spherical version and explain the change below.

## 2. Transport, including multiple zeros

Work on a product of a radial interval with a connected angular chart around the fixed direction. Assume independence. Choose a fixed section \(r_0\) with \(x=X(r_0,\cdot)\) nontrivial and put \(y=Y(r_0,\cdot)\). The first identity of (F1) gives
\[
                    xY-yX=0                                      \tag{F2}
\]
by constancy of the quotient near \(r_0\) at each direction with \(x\ne0\), then analytic continuation. In particular \(x,y\) are independent. Write \(\nabla,\operatorname{div}\) for the intrinsic angular operators and set
\[
       J=x\nabla y-y\nabla x,\qquad J_r=X\nabla Y-Y\nabla X .
\]
Here the subscript on \(J_r\) labels a sphere. The equation gives
\[
 \operatorname{div} J_r
    =-\partial_r\{r^2(X\partial_r Y-Y\partial_r X)\}=0 .            \tag{F3}
\]
In particular \(J=J_{r_0}\) has zero divergence. On \(x\ne0\), put \(f=X/x\). Then \(J_r=f^2J\), so \(J\cdot\nabla(f^2)=0\) at every radius. Written directly in terms of \(X\), the transport equation wherever \(x\ne0\) is \(J\cdot\nabla X=(J\cdot\nabla x)X/x\). It would be incorrect to drop the zeroth-order term for a general reference section.

Take a short integral curve of \(J\) in \(x\ne0\). For each \(r\) the entire radial profile of \(f^2\) is the same at every point of that curve, and it equals one at \(r_0\). Its radial zero set is discrete on the interval by analyticity. Each of the continuous functions \(a,b\) along the curve lies in this discrete set and is therefore constant. This proves \(J\cdot\nabla a=J\cdot\nabla b=0\) there, and then everywhere by continuity since \(x\ne0\) is dense. The proof makes no division by a wall derivative.

On a smaller chart the levels of \(h\) are connected segments. Use the intrinsic rotation by a right angle, denoted by \(*\), with an orientation preserved by \(R\). Tangency and \(dh\ne0\) give \(J=\lambda\,{*}\nabla h\). Since \(\operatorname{div}({*}\nabla h)=0\), (F3) makes \(\lambda\) constant on each segment. Thus \(\lambda=\lambda(h)\) is smooth for both small signs. To take the same chart invariant under \(R\), use \(h\) and a transverse linear coordinate odd under \(R\) in the local horizontal projection about the pole, restricting both to symmetric intervals.

If \(x,y\) are even then \(\lambda(-s)=-\lambda(s)\). Under only (F1), one still has
\[
                       \lambda(-s)\lambda(s)\le0                  \tag{F4}
\]
for all small \(s\). Indeed on the dense set \(x(\omega)x(R\omega)\ne0\) the scalar \(y/x\) is invariant, so that
\[
 J(R\omega)=\frac{x(R\omega)^2}{x(\omega)^2}\,R J(\omega).
\]
But \(({*}\nabla h)(R\omega)=-R({*}\nabla h)(\omega)\). Use continuity to pass to all \(s\). In particular \(\lambda(0)=0\) and a nonzero leading Taylor term of even order is impossible.

## 3. Testing common angular zeros of arbitrary order

In coordinates with first variable \(h\), restrict to a short open segment of \(h=0\) where
\[
                  x=h^n A,\qquad y=h^m B,\qquad A B\ne0
\]
with \(n,m\ge0\) fixed and \(A,B\) smooth. For existence, take the smallest order of a transverse derivative not identically zero on the initial segment, shrink where its value is nonzero, and repeat for the second function. A nontrivial analytic function cannot be flat along an open smooth segment, since otherwise every mixed derivative in those smooth coordinates vanishes at each point, and hence so does its analytic germ. Smooth division by \(h\) follows by integration of the transverse derivative.

If \(n\ne m\), then the leading term of \(J\) is
\[
        (m-n)h^{m+n-1}AB\nabla h .
\]
It violates \(J\cdot\nabla h=0\). This already handles the case \(n+m=1\), in which taking a divergence of the leading term alone would give no contradiction. Thus \(n=m\), and
\[
                   J=h^{2n}A^2\nabla(B/A).
\]
The trace of \(B/A\) cannot be constant on the segment. Otherwise \(y-cx\), for that constant \(c\), has strictly higher order on some smaller segment unless identically zero, and the same unequal-order test applies since this real change leaves \(J\) fixed. Identical vanishing would contradict independence. At a point of nonzero tangential derivative of \(B/A\), the leading term of \(\lambda(h)\) has exactly order \(2n\), contrary to (F4). This proves the assertion even when both angular profiles vanish along the whole fixed crossing curve.

For the axial version, the transverse section is an ordinary Cartesian disk, with the unchanged half-turn orientation. In (F3) replace the right side by \(-\partial_z(X\partial_zY-Y\partial_z X)\). All remaining arguments are identical.

## 4. Limits and physical input

The physical total \(U=e^{ikd\cdot x}+v\) with the genuine outgoing correction satisfies
\[
 \Im(\bar U\partial_r U)=k d\cdot\omega+O(r^{-1}),\qquad
 \Im(\bar U\partial_d U)=k+O(r^{-1})
\]
uniformly at infinity. Each left side is real analytic in its own open fluid (away from the origin for the radial one). The first identity of (F1), applied to \(\Re U,\Im U\), cannot hold on an open subset of a connected own fluid. Nor can the axial version. A local zero on a wall or its seam does not supply such an identity. This marks the missing implication if one attempts to apply this angular-current argument directly to the physical plane. In a finite elimination giving auxiliary independent real fields, one needs (F1) for those actual auxiliary fields and the two complete local zero surfaces. No claim of such an elimination is made here.

The fixed direction makes the same connected level family carry both signs of \(h\). On separate exchanged components the signs could be compared only between two different functions of \(h\). In addition, absence of a distinguished parity of the ratio would remove (F4). This test does not rule out an unrelated pair of real chamber eigenfunctions.
