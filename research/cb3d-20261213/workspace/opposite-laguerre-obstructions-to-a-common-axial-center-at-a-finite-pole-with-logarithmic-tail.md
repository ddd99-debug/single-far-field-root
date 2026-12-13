# Opposite Laguerre obstructions at a fixed projected center

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\), a real unit \(d\) and the coefficient-one incidence. Let \(C\) be any such solid and suppose the outgoing correction has an exterior continuation smooth to it. This includes an arbitrary original reference, whether convex or not. Write the correction using a compact smooth volume density on \(\bar C\) or the ordinary physical single layer for a realizer. In the first case use a smooth extension of the correction into the solid and apply \(-\Delta-k^2\), so the free outgoing potential is the extension by uniqueness. In either case let the signed pair be the unit incident planes and these potential integrals with conjugate densities and opposite exponential signs, using a common continuous root on the source. In particular the positive sign uses \(e^{ik r_q}/(4\pi r_q)\) and its incident plane is \(e^{ikd\cdot Z}\), \(r_q^2=(Z-q)^2\) with bilinear squares.

Choose orthonormal real axes with third axis \(d\), and set
\[
 a=Z_1-i Z_2,\quad c=Z_1+i Z_2,\quad
             a=t^2,\quad c=b-u^2,\quad Z_3=t u .                       \tag{1}
\]
In particular \(Z^2=t^2 b\). Let \(b\) vary in an open disk missing the projection \(q_1+iq_2\) of \(\bar C\). Use either continuous leading square root on the source wherever it exists, with the determination
\[
  r_q=t\sqrt{b-q_1-iq_2-2u q_3/t+
                   (q^2-(b-u^2)(q_1-iq_2))/t^2}.                   \tag{2}
\]
Suppose that on this determination, for all sufficiently large complex \(t\) on an \(h\)-fold cover, \(h\ge1\) and all \(b\) in an open subdisk, both signed totals vanish on
\[
               u=G(t^{-1/h},b),\qquad g(b)=G(0,b),                         \tag{3}
\]
where \(G\) is holomorphic through the zero parameter. Assume the leading coefficient satisfies
\[
                   g(b)^2=b-P,\qquad g(b)\ne0                         \tag{4}
\]
for a constant \(P\). For each sign \(\epsilon=\pm1\) put \(T=\epsilon ikt\) and take the nonnegative Laurent coefficient transform
\[
       F(\lambda,b,u)=\sum_{n\ge0} n!\,[T^n]S(T,b,u)\,\lambda^{-n-1},
\]
where \(S\) is the negative signed potential on the chosen determination. The scale and the function \(F\) are specific to the sign.

Then the two transforms cannot both have the following local form at their incident singularity. From large \(\lambda\) continue each along a path avoiding \(0,g(b)\) to a punctured neighborhood of \(g(b)\), with \(b\) in a common small open subdisk and \(u\) near \(g(b)\), using germs joint in the parameters with this margin along the paths. Near the terminal point require
\[
 \begin{split}
   p&=b-\lambda^2,\qquad r=u/\lambda,\qquad H=\lambda F,\\
   H(p,b,r)&=\sum_{n=1}^N\frac{H_n(b,r)}{(p-P)^n}
             +H_0(p,b,r)+H_{\log}(p,b,r)\log(p-P) .                 \tag{L}
 \end{split}
\]
All coefficients are holomorphic through \(p=P,\ r=1\) in the indicated variables, and \(N<\infty\) may depend on the sign, with zero permitted. It is enough to have the expression on an approaching sector with the specified log branch. The paths and log branches need not be the same for the two signs. Equivalently one can state this finite singular part condition in \(\lambda-g(b)\) with \(u\) as transverse coordinate, by analytic changes of variables and expansion of the finite polar part.

The theorem rules out the entire indicated singularity class at any such common center. No assumption of (L) is made for general original smooth bodies; more singular behavior and a leading coefficient identically zero are separate possibilities. The result is independent of any global line propagation criterion.

## Proof

### Transformation of the equation

For either sign \(\epsilon\), put \(T=\epsilon ikt\), write \(\gamma(T^{-1/h},b)=G(t^{-1/h},b)\) by this constant rescaling, and let \(S(T,b,u)\) be the negative of its potential term. For every relatively compact smaller parameter disk and each bounded \(u\)-disk it is holomorphic for all sufficiently large \(|T|\). Formula (2) gives
\[
                     |S|\le C_R e^{M|T|}\quad (|u|\le R)
\]
there with the **same** \(M\) for all finite \(R\) since the leading root does not depend on \(u\). All expansions below are at complex infinity in a full annulus. Write
\[
 S=\sum_{n\in\mathbb Z} c_n(b,u)T^n,\qquad
 F(\lambda,b,u)=\sum_{n\ge0} n!\,c_n(b,u)\lambda^{-n-1}.
\]
The coefficients are entire in \(u\) by the contour formula using successively larger circles, and \(F\) is holomorphic for \(|\lambda|>M+1\), entire in \(u\) there. Indeed choose radii \(n/M\) at large \(n\) with \(M>0\), and use Stirling's bound. Negative coefficients satisfy \(|c_{-n}|\le C_R A_R^n\) on compact sets by one fixed circle.

The equation \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2=0\), applied to the potential, gives
\[
             2(T\partial_T+1+u\partial_u)\partial_b S
                    +\partial_u^2 S-T^2 S=0 .
\]
For example \(2t^2\partial_a=t\partial_t-u\partial_u-2u^2\partial_b\) at fixed \(c,Z_3\) and \(t\partial_{Z_3}=\partial_u+2u\partial_b\) at fixed \(a,c\). On transforming this equation the operator on \(F\) is
\[
           -2\lambda\partial_\lambda\partial_b
            +2u\partial_u\partial_b+\partial_u^2-\partial_\lambda^2 .
\]
Its right side is \(c_{-1}/\lambda^2+c_{-2}/\lambda\), since these two terms also enter the nonnegative powers of \(T^2 S\). Set
\[
       p=b-\lambda^2,\qquad r=u/\lambda,\qquad
       H(p,b,r)=\lambda F(\lambda,b,u),\quad E=r\partial_r .
\]
All continuations use the continuously chosen \(\lambda\ne0\). Direct differentiation gives
\[
 4(b-p)H_{pb}+(2+4E)H_b+
        \frac{\partial_r^2-(E+1)(E+2)}{b-p}H=J,                        \tag{5}
\]
with \(J=\lambda(c_{-1}/\lambda^2+c_{-2}/\lambda)\) evaluated at \(u=\lambda r\). For example before multiplication by \(\lambda\), in \((\lambda,p,r)\) coordinates the operator is \((2\lambda\partial_\lambda+2)\partial_p-(\partial_\lambda-r\partial_r/\lambda)^2+\lambda^{-2}\partial_r^2\). In particular (5) has only the mixed second derivative in the two variables \(p,b\), and has polynomial coefficients of degree at most the order of differentiation in \(r\).


### A calculus on finite covers

For any Laurent germ \(L\) with the same type of bounds as \(S\) write \(L_m^*=\mathcal B[T^{-m}L]\), \(m\ge0\), where \(\mathcal B\) is the nonnegative coefficient transform above. With \(\ell_n=[T^n]L\), we have
\[
    \partial_\lambda L_m^*=-L_{m-1}^*+\ell_{m-1}/\lambda\quad (m\ge1).
\]
The last term accounts for the deleted constant coefficient. From a sufficiently large starting value of \(\lambda\), all \(L_m^*\) continue along every finite piecewise smooth continuation path for \(L_0^*\) off zero. On compact charts along the path with the corresponding parameter neighborhoods they satisfy
\[
                            |L_m^*|\le C A^m/m!.
\]
Indeed at the start use \(|\ell_j|\le C D^j/j!\) for \(j\ge0\), \(|\lambda|>D\), and \(n!/(n+m)!\le1/m!\) in the series. On the path, integrate the recurrence and sum using the binomial theorem, since \(j\) ordered integrations cost at most length to the power \(j\) divided by \(j!\). This also applies to the residues since \(|\ell_{l-1}|\le C D^{l-1}/(l-1)!\) and their contributions use \(m-l+1\) integrations for \(1\le l\le m\). In particular, restarting at \(\lambda_0\) anywhere on the path, the only part depending on the new values of \(L_0^*\) for \(m\ge1\) is
\[
       \frac{(-1)^m}{(m-1)!}\int_{\lambda_0}^\lambda
                          (\lambda-\mu)^{m-1} L_0^*(\mu)\,d\mu.       \tag{6}
\]
Here \(b,u\) are fixed and the starting point can depend holomorphically on \(b\). The known terms use only residues and earlier initial values multiplied by the corresponding divided powers. These estimates are locally uniform, also for any fixed finite number of derivatives on smaller charts.

Split any germ on the \(h\)-fold cover into
\[
                       \sum_{j=0}^{h-1} T^{-j/h} L_j(T)
\]
with integer Laurent germs \(L_j\), using the finite root-of-unity projection. For \(S\) only component zero is needed. Set
\[
 \eta(T,b)=\gamma(T^{-1/h},b)-g(b),\quad
 W(T,b,u)=S(T,b,u+\eta(T,b)).
\]
Both \(W\) and its components have the required bounds on every fixed \(u\)-disk, with a possible fixed increase of \(M\). Write \(F^j=\mathcal B[W_j]\). A continuation of \(F\) gives one of all \(F^j\) locally along paths off \(\lambda=0\) on common parameter neighborhoods. Indeed expand the shift in divided \(u\)-derivatives. In a given component each term uses
\[
                \frac{a(b)}{l!}\partial_u^l L_m^* ,
    \qquad l\le hm+h-1,\qquad |a|\le C^{m+1},
\]
because \(\eta\) starts at degree one in \(T^{-1/h}\), its powers have geometric coefficient bounds, and the input index lies in \(0,\ldots,h-1\). The transformation can be done termwise first at large \(\lambda\) by expanding at large \(T\) on circles and using the factorial estimates just proved for the resulting series. On continuation use the same factorial estimates, with Cauchy's bound for the divided derivatives on a **fixed** smaller \(u\)-disk. In particular the transformed components at \(u=g(b)\) are the transforms of the corresponding components of the exact incident trace.

### Singularity of the known trace

The value of \(W\) at \(u=g(b)\) is exactly
\[
                   e^{Tg(b)}\,e^{T\eta(T,b)}.
\]
The components of the second factor have subexponential growth, since \(T\eta=O(|T|^{1-1/h})\) (bounded when \(h=1\)). Write one component as \(L^++L^-\) in nonnegative and negative powers of \(T\). The nonnegative part is entire of exponential type zero by Laurent splitting at a large circle. Thus
\[
          \mathcal B[e^{Tg}L^+](\lambda)
                   =(\mathcal B L^+)(\lambda-g).
\]
This follows directly from the binomial series at infinity. The right side is holomorphic off \(g\) and cannot be holomorphic through \(g\) unless \(L^+\) is identically zero. The transform of \(e^{Tg} L^-\) is a sum with geometrically bounded coefficients of the primitives (6) and known terms for \(L=e^{Tg}\), \(m\ge1\), \(L_0^*=1/(\lambda-g)\). It continues along every path off \(0,g\). When \(g\ne0\) it grows at most logarithmically on a full slit neighborhood of \(g\) on any such branch. In fact use paths ending by one radial approach and a bounded angular turn there. The integral of \(1/|\mu-g|\) along these paths is \(O(1+|\log|\lambda-g||)\); bounded lengths give summability by the factorial kernels, and the initial and residue terms are regular there. These assertions hold with locally holomorphic dependence on \(b\) along paths avoiding the two exceptional values.


Now take the principal part \(F_{\rm pol}\) of \(F\) in \(\lambda-g\) at fixed \(b,u\), and write
\[
   e^{Tg}R(T,b,u)
    =\operatorname{Res}_{\lambda=g}\big[e^{T\lambda}F_{\rm pol}\big].
\]
Here the residue takes the coefficient of \((\lambda-g)^{-1}\). Thus \(R\) is a polynomial in \(T\) with holomorphic coefficients, zero when the principal part is absent. Its exponential multiple has transform exactly \(F_{\rm pol}\), by the exponential series. The transform of \(S-e^{Tg}R\) has at most logarithmic growth near \(g\), uniformly for \(u\) in a fixed smaller disk at the trace since \(g\) does not depend on \(u\). This remains true after the shift to the trace and splitting into components. Indeed at \(m=0\) use the logarithmic bound and Cauchy. For \(m\ge1\), using (6) on paths ending by a radial approach and bounded turn gives a bounded integral of \(1+|\log|\mu-g||\), so that the factorial tail still holds with changed constants (the kernel denominator \((m-1)!\) suffices). The finitely many path charts all have a fixed margin for divided derivatives, which costs at most geometric factors. The local representation (L) supplies the entire slit neighborhood by continuation from the terminal sector.

It follows that every component of
\[
                  R(T,b,g+\eta)-e^{T\eta}
\]
has **zero nonnegative Laurent part**. Indeed the transform after multiplication by \(e^{Tg}\) has at most logarithmic growth by the preceding paragraph and the vanishing trace. The negative part contributes at most logarithmically as just proved. For the nonnegative part its translated transform is single valued around \(g\), with the resulting logarithmic bound on a full slit and hence by continuity on every small circle. Its isolated singularity is removable, which kills that part. The subexponential bound used here holds also for the shifted \(R\), of at most polynomial growth.

Thus \(e^{T\eta}\) has at most polynomial growth on the entire finite cover. Since \(T\eta\) is meromorphic at its infinite end, it cannot have a pole there: rotation would give faster growth on some ray. Consequently \(V=T\eta\) is bounded, holomorphic in \(T^{-1/h}\) through its origin. For the two signs the limiting values of \(V\) are \(v(b)\) and \(-v(b)\), respectively, because \(T=\epsilon ikt\) and the underlying graph is identical. The component conclusion gives, in particular,
\[
              R(T,b,g+V/T)=e^V+o(1).                               \tag{7}
\]
This applies along the full cover at every fixed parameter.

### Polynomial transport and the leading equation

Take \(Q=1/(b-P)=1/g^2\). In (5) the right side is regular at \(p=P\) and derivatives of the logarithmic remainder give at most a simple pole outside the log term. Equating successively the coefficients of \((p-P)^{-n-1}\), \(n=N,\ldots,1\), gives
\[
              H_n(b,r)\ \text{polynomial in }Q
              \ \text{of degree at most }N-n                         \tag{8}
\]
with holomorphic coefficients in \(r\). To check this, put \(M_r=\partial_r^2-(E+1)(E+2)\), and use \(H_{N+1}=0\). The recursion is
\[
 4n(b-P)\partial_b H_n =
       (4(n+1)+2+4E)\partial_b H_{n+1}
        +\sum_{j=n+1}^N Q^{j-n} M_r H_j .
\]
It gives \(\partial_b H_N=0\). Inductively the right side has powers of \(Q\) from at least one to at most \(N-n\); after division by \(b-P\) and integration using \(\partial_b=-Q^2\partial_Q\) this gives (8).

Use independent variables \(L=Tg,\ Q,\ V=T(u-g)\) for a moment; \(V\) here is free, with (7) imposed later. In the residue use \(y=(\lambda-g)/g\). By (L)
\[
 R(T,b,g+V/T)=\operatorname{Res}_{y=0}
  \sum_{n=1}^N \frac{e^{Ly}Q^n}{[-y(2+y)]^n(1+y)}
             H_n\!\left(b,\frac{1+V/L}{1+y}\right).
\]
The right side has a convergent expansion at \(L=\infty\), with at most \(N-1\) positive degrees, uniformly for \(V\) in compact sets on smaller parameter charts. Each coefficient is a polynomial in \(V,Q\) divisible by \(Q\), by (8) and the finite residue calculation. By (7) it must have a nonzero highest term
\[
                         L^m A(Q,V),\qquad m\ge0.                    \tag{9}
\]
Here the integer \(m\) is chosen for the free expansion, before restricting to the trace.

The left side of the transformed field equation at fixed \((\lambda,b,u)\) applied to \(F_{\rm pol}\) has at most a simple pole at \(\lambda=g\). Indeed its action on the regular and logarithmic parts can give at most that order because in the coordinates \((\lambda-g,b,u)\) the coefficient of the pure second derivative in \(\lambda-g\) is \(2\lambda g'-1=(\lambda-g)/g\). All other terms have at most one such derivative. Apply the exponential residue to this equation; differentiation in \(b,u\) commutes with taking the contour integral using a fixed nearby circle, and \(\lambda\)-derivatives integrate by parts. Therefore
\[
 e^{-Tg}\big[2(T\partial_T+1+u\partial_u)\partial_b+
                 \partial_u^2-T^2\big](e^{Tg}R)
\]
is independent of \(T\) at fixed \(b,u\), so is bounded when \(u=g+V/T\) for bounded \(V\).

For clarity, the operators before removing the exponential are
\[
 \partial_b=-Q^2\partial_Q+\tfrac{QL}{2}(\partial_L-\partial_V),
 \quad T\partial_T+u\partial_u=L\partial_L+(2V+L)\partial_V,
 \quad \partial_u^2=L^2 Q\partial_V^2,\quad T^2=L^2 Q.
\]
After factoring out \(e^L\), replace \(\partial_L\) by \(1+\partial_L\). For every term the degree gain of two cancels identically by
\((1+\partial_V)(1-\partial_V)+\partial_V^2-1=0\).
The coefficient of \(2Q L^{m+1}\) must then vanish. It is
\[
         (m+1)A-A_V+V(A_V-A_{VV})-Q\partial_Q(A+A_V).
\]
Writing \(A=\sum_j Q^j A_j(V)\) we obtain
\[
             V A_j''+(j+1-V)A_j'+(j-m-1)A_j=0.                    \tag{10}
\]
For a nonzero polynomial solution the degree is \(n=j-m-1\ge0\) by its top power. Every root of every such polynomial is strictly positive real. Indeed the equation determines all coefficients from the constant term by
\[
        (l+1)(l+j+1)a_{l+1}=(l-n)a_l .
\]
Up to a constant the solution is \(V^{-j}e^V(d/dV)^n(e^{-V}V^{n+j})\) by the product rule. Integrating by parts \(n\) times on the positive half-line makes it orthogonal to all lower degree polynomials for weight \(V^j e^{-V}\), with vanishing boundary terms. After real normalization, fewer than \(n\) sign changes there would give a nonzero integral against the polynomial whose roots are precisely those sign changes. This proves the root assertion, including the constant case with no roots.

### Opposite signs

Write \((m_+,A_+),(m_-,A_-)\) for (9) on the two signs. For each sign of positive \(m\), (7) after division by \(L^m\) gives \(A_\pm(Q,\pm v)=0\). When \(m=0\) it gives \(A_\pm(Q,\pm v)=e^{\pm v}\).

If both orders are positive then the two polynomials \(A_+(Q,V)\) and \(A_-(Q,-V)\) have a common root over every \(Q\) in an open disk. Neither can have degree zero in \(V\), as a nonzero polynomial in \(Q\) cannot vanish on a disk. Their resultant in \(V\) therefore vanishes identically. They must have a common root for arbitrarily large positive \(Q\) avoiding the finitely many leading-coefficient zeros. In each polynomial the highest \(Q\)-power has also the full \(V\)-degree, by \(n=j-m-1\). Thus after division by that \(Q\)-power the roots stay bounded by the polynomial root bound. A subsequential limit is a root of both highest coefficients, impossible by the positive roots on one side and negative roots on the other.

If just one order is positive it makes \(v\) algebraic in \(Q\). If both are zero their product equation makes \(v\) algebraic as well, since \(A_+(Q,V)A_-(Q,-V)-1\) is a nonzero polynomial by divisibility by \(Q\). In either case at least one exponential \(e^{\pm v}\) is also algebraic in \(Q\). This forces \(v\) to be constant: otherwise \(Q\) is algebraic over the rational function field in \(v\), so an exponential of the nonconstant argument is algebraic in that argument on an open set. Clearing denominators and analytically continuing would give a nontrivial polynomial linear combination of distinct integer powers of the exponential identically zero on the plane, contradicted by the dominant term on a real ray. For constant \(v\) the equation of order zero is itself impossible by divisibility by \(Q\).

All cases contradict (7), proving the assertion.

