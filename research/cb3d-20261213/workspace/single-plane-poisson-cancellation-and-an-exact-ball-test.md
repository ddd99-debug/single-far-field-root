# A signed Poisson measure at a second wall and a true plane-wave amplitude test

## Statement

Fix \(k>0\), a unit \(d\), and the coefficient-one incident plane \(p_d(x)=e^{ikd\cdot x}\). For an original sound-soft reference \(A\), let \(P_A(x,y)=\partial_{\nu_y}G_A^+(x,y)\) be the radiating exterior Dirichlet Poisson kernel, with the normal pointing into the fluid. Put
\[
             M_A(x)=\int_{\partial A}|P_A(x,y)|\,dS_y,\qquad x\in G_A .
\]
Consider a distinct rival in the original class, using only the complete complex far field of this plane. At every exposed rival point \(x\in\partial B\cap\partial E\cap G_A\) one has \(M_A(x)\ge1\). In strict nesting use the inner body for \(A\). In a crossing either side may be used. On at least one exposed analytic face the strict inequality holds on an open dense subset. In fact a suitable nonempty disk strictly inside the other body's material contributes nonzero *signed phase cancellation* on an open dense set of that face. A disk on which \(p_d\) is constant supplies strict inequality at every exposed rival point. These statements allow hidden bounded common fluid.

At any exterior zero of the actual total at which \(M_A(x)=1\), the direction \(d\) is the sole incident direction for a zero there at that same wavenumber. In fact there is a constant \(c(x,A,k)>0\) for which
\[
 \Re\!\left(e^{-ik\omega\cdot x}U_A(x;\omega)\right)\ \ge\ c(x,A,k)|\omega-d|^2,
                 \qquad \omega\in S^2.                                      \tag{1}
\]
This implication uses only the one specified equality for its hypothesis.

The condition \(M_A(x)>1\) can hold on an entire enclosing sphere of a single legal obstacle already at \(ka=3\). For every specified \(k,d\), take \(A=B(0,a)\), \(a=3/k\). On the entire sphere of radius \(4/k\) one has \(M_A>\sqrt{11/10}\). For the *unchanged* incident direction \(d\), the outgoing scattered field \(s_A\) on the axial interval \(t=k|x|\in[24/5,49/10]\), \(x=td/k\), crosses \(|s_A|=1\) at precisely one point. The crossing is transverse, with \(\frac{d}{dt}|s_A|^2<-14/100\) on this interval. A two-dimensional analytic patch of the exact level \(|s_A|=1\) in the true fluid passes through the point, on which \(|U_A|>1/4\) after restricting the patch. Thus a legitimate physical plane yields an exterior unit-amplitude level patch with a nonzero phase error. Neither this patch nor the receiving sphere is a second sound-soft wall. The strict gain condition by itself does not rule out an enclosing rival.

## Proof

**The transfer row.** At an exposed rival point the prescribed total is zero by Rellich and the trace from \(E\). The boundary datum of the outgoing \(-s_A\) on \(\partial A\) is \(p_d\). The bilinear Green representation therefore gives a complex measure of mass one,
\[
 d\mu_x(y)=\overline{p_d(x)}\,P_A(x,y)p_d(y)\,dS_y,\qquad \int_{\partial A}d\mu_x=1.
\]
Its total variation is \(M_A(x)\). The nonnegative cancellation integral
\[
 M_A(x)-1=\int_{\partial A}
   \left(|P_A(x,y)|-\Re\{\overline{p_d(x)}\,P_A(x,y)p_d(y)\}\right)dS_y       \tag{2}
\]
vanishes precisely when \(\mu_x\) is a probability measure. Its support then contains the entire wall. If the Poisson kernel vanished on an open wall patch, the Dirichlet Green function with pole \(x\) would have zero Cauchy data there and vanish in the punctured exterior by continuation, contradicting its pole. Every such patch has strictly positive measure for \(|P_A(x,\cdot)|dS\).

Choose a smooth buried input disk \(Y\), separated from the actual exposed boundary \(\Sigma=\partial E\), as in the accompanying exposed-phase proof. If \(p_d\) varies on \(Y\), a smaller rectangle has \(p_d/\bar p_d\) as a regular one-dimensional phase coordinate. The entire transfer and trace-class proof there applies with \(p_d\) in place of \(q_A\): the only uses of the multiplier on the input rectangle are smooth nonvanishing and this regular coordinate. In particular on at least one exposed analytic rival face \(P\), the real outputs \(\Im(\overline{p_d(x)}K^+(p_d h)(x))\), for real smooth \(h\) supported on the rectangle, have infinite rank. At least one fixed \(h\) has output that does not vanish identically on \(P\). This analytic scalar has an open dense nonzero set in \(P\). At each such point the integrand in (2) is positive somewhere on \(Y\), by testing its imaginary part against \(h\); continuity in \(y\) then makes its integral there strictly positive. This proves the strict inequality independently of the outer geometry beyond the exposed entrance. If \(p_d\) is constant on all of \(Y\), phase collinearity of \(P_A(x,\cdot)p_d\) on \(Y\) is impossible at any \(x\in G_A\). It would make a fixed real quadrature of \(G_A^+(x,\cdot)\) have zero Cauchy data there. This would force the Green function to be real up to a constant phase throughout the punctured exterior. There it would be both incoming and outgoing outside a large sphere, hence zero by Rellich, contradicting the pole. This proves the stated alternative. Open dense strictness is about a physical face, not every pair of compact sets in the fluid.

At saturation \(\mu_x\) is positive and has full wall support. For every real unit \(\omega\),
\[
 e^{-ik\omega\cdot x}U_A(x;\omega)
       =1-\int_{\partial A}e^{ik(\omega-d)\cdot(y-x)}\,d\mu_x(y).
\]
If its real part vanishes, continuity and full support force \(k(\omega-d)\cdot(y-x)\in2\pi\mathbb Z\) throughout the connected wall. The wall of a nonempty bounded three-dimensional material cannot lie in a plane. Thus \(\omega=d\). The real matrix \(\int (y-x)(y-x)^{\mathsf T}d\mu_x\) is positive definite by the same support argument. The Taylor estimate for \(1-\cos s\) near zero gives (1) locally, and compactness of the complementary part of the sphere gives it globally. In particular an extra return direction or a zero without this quadratic directional separation needs strict variation excess in (2).

**Exact sphere calculation.** Set \(t=kr\), \(z=ka=3\), \(h_\ell=h_\ell^{(1)}\) and \(b_\ell(t)=e^{-it}h_\ell(t)\). At the downstream point the plane coefficient is \(e^{it}\). Separation on the actual Dirichlet ball, the plane expansion and outgoing uniqueness give its normalized scattered field
\[
 W(t)=e^{-it}s_A(td/k;d)
   =-\sum_{\ell=0}^\infty(2\ell+1)i^\ell
          \frac{j_\ell(3)}{h_\ell(3)}b_\ell(t).
\]
In particular \(e^{-it}U_A=1+W\). The normalized radial functions are finite Laurent polynomials,
\[
 b_\ell(t)=\sum_{m=0}^\ell i^{m-\ell-1}
     \frac{(\ell+m)!}{2^m m!(\ell-m)!}\, t^{-m-1}.
\]
For real argument \(j_\ell(3)/h_\ell(3)=(1+e^{-6i}\bar b_\ell(3)/b_\ell(3))/2\). The formulas and positivity of the coefficients in \(|h_\ell(t)|^2=\sum_{m=0}^\ell s_m(\ell+1/2)t^{-2m-2}\) are given by NIST DLMF, https://dlmf.nist.gov/10.49.E6 and https://dlmf.nist.gov/10.49.E18 . In particular \(|h_\ell(t)|\le |h_\ell(3)|\) for \(t\ge3\), and \(|h_{\ell-1}(t)|\le |h_\ell(t)|\) by the coefficient formula (10.49.17). For the derivative, \(h_\ell'=h_{\ell-1}-(\ell+1)h_\ell/t\) gives \(|b_\ell'|\le (\ell+3)|h_\ell(3)|\) for \(\ell\ge1\). The alternating power series of \(j_\ell(3)\) for \(\ell\ge19\) bounds its modulus by \(3^\ell/(2\ell+1)!!\). Consequently after \(\ell=18\) both the field and derivative tails are bounded by \((10/9)\,22\,3^{19}/37!!\). The successive majorant ratios \(3(\ell+4)/((2\ell+1)(\ell+3))\) are below \(1/10\) there. These estimates justify termwise differentiation on the interval.

The appended rational certificate supplies the finite arithmetic. It uses Gaussian rational polynomial coefficients, except for \(e^{-6i}\), for which the Maclaurin polynomial through degree 80 has error at most \(6^{81}/81!\) by the integral Taylor remainder on the real parameter. The triangle inequality bounds both resulting coefficient errors for \(t\ge3\) by this remainder times \(\sum_j(j+1)(|\Re B_j|+|\Im B_j|)3^{-j}\), with \(B_j\) the displayed phase coefficients. Combined with the tail the error is less than \(10^{-9}\). Evaluating the polynomial by rational upper and lower bounds on each power \(t^{-j}\) gives
\[
 |W(4)|^2>1.1,\quad |W(24/5)|^2>1.009,\quad |W(49/10)|^2<0.995.
\]
Subdividing \([24/5,49/10]\) into 100 equal closed intervals gives throughout
\(\Im W>0.27\) and \(\Re(\bar W W')<-0.07\). Each bound includes the infinite tail. The intermediate value theorem, strict radial derivative and the analytic implicit function theorem give the stated patch. At its center the imaginary part of \(e^{-it}U_A\) is greater than \(0.27\), and continuity gives the lower bound \(1/4\) on a smaller patch. Finally the row norm \(M_A\) on a centered sphere is rotationally invariant. It dominates the modulus for each physical Dirichlet input \(p_\omega\) of modulus one. Rotation of the value at \(4d/k\) proves the strict lower bound at *all* points on radius \(4/k\). Only the rotating-direction row-norm bound uses other directions; the crossing on the fixed ray and the exclusion of that patch use precisely the originally specified \(d\).

## History and scope

The complete fixed-parameter and simultaneous-all-experiment generic uniqueness proofs already exist. The C095 mixed-incidence two-wall fields and the actual torus feedback counterpairs with disconnected material do not answer the original connected single-plane question. The present calculation tests (2) at a true pure plane before attempting any positivity argument. It leaves open whether the correctly phased value \(s_A=-p_d\) can occur on an entire exposed rival wall.

