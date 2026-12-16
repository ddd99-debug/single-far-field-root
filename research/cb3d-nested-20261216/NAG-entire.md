# NAG-04. No common complex curve for the entire part of the two determinations

This is a restriction on the single prescribed unit plane problem. It does not prove that a physical second wall lifts to both determinations. The ordinary physical sheet alone is the unresolved case.

## Statement

Use axial coordinates with incidence axis parallel to the third coordinate axis, and remove the constant phase of the prescribed plane after translation. In signed radius and height put
\[
 a=\rho+iz,\qquad b=\rho-iz,\qquad
 x=(\rho,0,z)=((a+b)/2,0,(a-b)/(2i)).
\]
All dot products at complex arguments are bilinear. Let \(\lambda\) be a complex finite measure of compact support in real three-space, rotationally invariant about this axis. Put \(\lambda_+=\lambda,\lambda_-=\bar\lambda\), \(k>0\), and
\[
 H_\pm(a,b)=e^{\pm ikz}+
      \int \frac{\sin(k\sqrt{Q})}{\sqrt Q}\,d\lambda_\pm(y),
 \qquad Q=(x-y)\cdot(x-y).
\]
The sine quotient is entire in \(Q\) by its power series. The two entire functions \(H_+,H_-\) have **no common one-dimensional complex zero germ anywhere in \(\mathbb C^2\)**.

The statement includes smooth compact volume sources and smooth densities on compact walls. The point mass term in angular space is essential to the proof. Additional arbitrary smooth angular terms need not have the finite-source representation used below.

## Proof

If the function \(v\mapsto\int e^{-ikv\cdot y}d\lambda(y)\) vanishes identically on the real unit sphere, the first sine quotient integral vanishes identically. Indeed
\[
  \frac{\sin(k\sqrt{Q})}{\sqrt Q}
       =\frac{k}{4\pi}\int_{S^2} e^{ikv\cdot(x-y)}\,dS(v),
\]
first for real arguments by direct integration and then for complex arguments by entire continuation. In that case \(H_+\) is zero-free. Henceforth this transform is nonzero somewhere, as is its antipodal transform and each conjugated transform.

Let \(\mathcal C\) denote the one-dimensional part of the common zero set. It is a closed analytic subset by local finiteness of irreducible components and the preceding observation that neither function is identically zero. For the latter fact one can also restrict to the real end, where the integrals are \(O(1/|x|)\).

### Comparable moduli

We prove that there is no sequence in \(\mathcal C\) with \(|a|,|b|\to\infty\) and their ratio bounded above and below by positive constants. Locally choose \(\xi^2=ab\), and write
\[
    w=1/\xi,\quad u=a/\xi,\quad a=\xi u,\quad b=\xi/u,\qquad
    v(u)=\left(\frac{u+u^{-1}}2,0,\frac{u-u^{-1}}{2i}\right),
    \quad \mu(u)=v_3(u).
\]
This is an unramified local change in the region considered, with \(x=\xi v(u)\). An escaping sequence as above has after extraction \((w,u)\to(0,u_0)\) for \(0<|u_0|<\infty\). The use of \(u\) avoids any choice of a square root at \(\mu=\pm1\).

On a full bidisk centered at \((0,u_0)\) the function
\[
   R=(1-2w v(u)\cdot y+w^2 |y|^2)^{1/2}
\]
is analytic with \(R(0,u,y)=1\), uniformly for \(y\) in the support. Thus \(R^{-1}\) and \((R-1)/w\) are analytic there and bounded after shrinking. With \(s=e^{ik/w},\ t=e^{ik\mu(u)/w}\), the two zero equations for \(w\ne0\) are exactly
\[
      t=-w(sf+s^{-1}g),\qquad
      t^{-1}=-w(sh+s^{-1}j).
\]
Here \(f,g\) are the integrals against \(\lambda_+\) of
\[
   (2iR)^{-1}\exp(ik(R-1)/w),\qquad
   -(2iR)^{-1}\exp(-ik(R-1)/w)
\]
respectively, and \(h,j\) the same two integrals against \(\lambda_-\). Each is holomorphic through \(w=0\). Each of \(f(0,u),g(0,u),h(0,u),j(0,u)\) is nonzero as a germ in \(u\). In fact these functions extend to \(\mathbb C^\times\), and on the unit circle they run through the respective real meridian transforms up to nonzero factors. Rotation invariance and the nonvanishing assumption give the claim. This does not demand pointwise nonvanishing at \(u_0\).

Put \(r=s^2\). Multiplying the two equations yields
\[
  P(r)=w^2 fh\,r^2 - B r + w^2 gj=0,\qquad
             B=1-w^2(fj+gh).
\]
The discriminant is a unit near the center. Choose
\(L=B+\sqrt{B^2-4w^4 fhgj}\) with \(L(0,u)=2\). The two roots as meromorphic functions, and the resulting candidates for \(t^2\), are
\[
   r_1=\frac{L}{2w^2fh},\qquad r_2=\frac{2w^2gj}{L},
   \qquad T_i=w^2\frac{(r_i f+g)^2}{r_i}.
\]
These are nonzero meromorphic germs. At a generic \(u\) near \(u_0\), with the four limiting coefficients nonzero and \(\mu'(u)\ne0\), \(r_1\) is \(w^{-2}\) times a holomorphic unit and \(r_2\) is \(w^2\) times a holomorphic unit. Each \(T_i\) is a holomorphic unit there, with limits \(f(0,u)/h(0,u)\), \(g(0,u)/j(0,u)\), respectively.

For \(i=1,2\) form the meromorphic coefficient \(D_i\) of \(dw\wedge du\) in
\[
  \big(d\log r_i-2ik\,d(1/w)\big)
          \wedge
  \big(d\log T_i-2ik\,d(\mu(u)/w)\big).
\]
Here \(d\log F=dF/F\). Neither coefficient vanishes identically. At the above generic \(u\), the first form has \(dw\)-coefficient \(2ik w^{-2}+O(w^{-1})\) and \(du\)-coefficient \(O(1)\). The second has \(du\)-coefficient \(-2ik\mu'(u)w^{-1}+O(1)\) and \(dw\)-coefficient \(O(w^{-2})\). Thus
\[
     D_i=4 k^2\mu'(u) w^{-3}+O(w^{-2}).
\]
The two exceptional values of \(u\) where \(\mu'=0\) therefore cause no problem, even at the center of the bidisk.

Every common curve germ in this punctured chart lies in the zero locus of a single nonzero holomorphic germ \(D(w,u)\) through the center. Indeed include in \(D\) the product \(fhgj\), numerators and denominators of the nonzero meromorphic \(D_i\), and numerators and denominators of \(r_i,T_i\), taking holomorphic representatives in a small common bidisk. Off this exceptional locus, at a smooth point of a common curve a single root \(r_i\) is selected locally since the discriminant is nonzero. Along that branch \(r_i=e^{2ik/w}\) and \(T_i=e^{2ik\mu(u)/w}\), so both one-forms annihilate the nonzero tangent of the curve. They must have zero wedge, a contradiction. Smooth points are dense on reduced curves. The product construction includes curves lying entirely on a coefficient-zero locus and does not divide by an amplitude there.

If the proposed sequence existed, at least one of the finitely many one-dimensional analytic branches of \(D=0\) at the center, with \(w\) not identically zero, would contain an open germ of a common curve at \(w\ne0\) arbitrarily close to the center. To spell this out, take small representatives of the finitely many branches, which exhaust the zero set near the center. An open common curve germ in their union is contained in one branch after reduction to an irreducible germ. The one-dimensional normalization at the center parametrizes that branch by a disk, with \(w\) vanishing to a positive finite order at zero and nonzero off zero after shrinking. Equivalently this is the local plane analytic curve parametrization theorem. By identity on the punctured disk
\[
                 P\big(e^{2ik/w}\big)=0
\]
holds along that entire punctured parametrization. Its middle coefficient \(-B\) is a unit, regardless of any degeneracy of the other coefficients. This is impossible. If the quadratic coefficient vanishes identically, the exponential is bounded by the ratio of the constant and linear coefficients. Otherwise the ordinary bound on roots of a quadratic gives at most polynomial growth in the inverse disk parameter, since its leading coefficient has at most a finite-order zero. Yet \(2ik/w\) has a pole and along a suitable parameter ray its real part tends to \(+\infty\) at least as a positive power of the inverse parameter. This proves the claim in the comparable region.

### The remaining escape and the maximum principle

Put \(M=\max(|a|,|b|)\), \(m=\min(|a|,|b|)\). Uniformly over the compact source, \(|Q|\le C(1+M)(1+m)\). The power series or the integral of the cosine bounds the two sine quotient potentials by \(C\exp(C\sqrt{(1+M)(1+m)})\). At a common zero the two opposite plane magnitudes consequently give
\[
            |\Re(a-b)|\le C+C\sqrt{(1+M)(1+m)}.
\]
Every escaping sequence in \(\mathcal C\) must have \(m/M\to0\) by the preceding argument. Thus the larger coordinate has real part \(o(M)\), and
\[
            \Re(a^2+b^2)=-M^2+o(M^2)
\]
on every such sequence. If a closed irreducible common curve existed, this real part would attain a maximum on it. On its normalization the function is harmonic, hence constant by the maximum principle. This precludes escape, so the curve is compact. Each coordinate on the compact normalization is constant, impossible for a curve. This proves the theorem.

## Physical interpretation

For any axial true exterior field with outgoing part represented by a compact rotational source, a simultaneous sign flip of the continued cosine kernels changes the unweighted pair to its negative plus twice a pair of the above type. Indeed the Helmholtz kernels \(e^{ik\sqrt Q}/(4\pi\sqrt Q)\) and their conjugate real-space kernels split into a cosine term, odd under square-root sign change, and a sine quotient term, even under that change. The constant \(i/(4\pi)\) and the sign in the source representation may be absorbed into \(\lambda\). The incident terms persist unchanged. For a smooth axial obstacle one may take the actual boundary measure from the pressure. The representation of the entire sine quotient needs no choice of cuts or continuability of the obstacle field through the wall.

In particular in the two-sheeted continuation for an axis-touching core of R1860 or R2277 there is no common curve on which *both* determinations of both components vanish. This holds without naturality and without ordinary marks. More generally the assertion applies whenever the two determinations differ by this simultaneous sign flip. A real wall on which the entire pair vanishes is also excluded, since its real meridian arc supplies a nonisolated set of common complex zeros of entire functions. This last implication does not require an analytic wall. The exterior equation \(U=0\) on a second physical wall by itself does **not** supply the sign-flipped determination. No such implication has been used.
