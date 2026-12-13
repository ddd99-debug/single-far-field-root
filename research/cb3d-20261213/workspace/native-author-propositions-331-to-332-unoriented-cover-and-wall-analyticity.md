# Proposition 331. Analytic dependence of a fixed differentiated contact integral in the elliptic Sobolev spaces

## statement

Use an ordinary single contact chart of Proposition 273, including its physical layer representation on the indicated lift and positive second variation. Use a smooth real wall parametrization \(X_0(x)\), \(x\) in a plane disk, with material normal \(\nu\) into the fluid. In a neighborhood of \(X_0\) vary \(X\) by a vector in \(H^{m+1/2}\) supported in a smaller fixed closed disk, leaving the rest of the wall fixed. Here \(m\) is an integer sufficiently large but **fixed**. For \(a\in S^1\) use
\[
 G=X'^t X',\quad \rho=(a^tG^{-1}a)^{1/2},\quad
 M=\rho\nu+i X'G^{-1}a,\qquad Z=X(x)+\lambda M(x,a).
\]
Thus \(M^2=0,\ M\cdot X'_j=i a_j\). Use compact angular subcharts and fixed small circles of \(\lambda\)'s, with the entire disks in the ordinary contact charts after the change of ruling variable by \(\rho\). Use either component basis of the true pair \(Y_X\) of plane totals and their reflected phases, or a constant nonsingular linear recombination on each chart. Assume \(Y_{X_0,1}\ne0\) on the contours. For a fixed real vector \(e\), the output
\[
 \int_{S^1} A(x,a)\frac1{2\pi i}
       \oint \left.D_e^m\!\left(\frac{Y_{X,2}}{Y_{X,1}}\right)\right|_{Z}
                     \,d\lambda\, da                                      \tag{331.1}
\]
depends real analytically on \(X\) with values in \(H^1\) of a smaller disk. The weight \(A\) is any fixed smooth weight localized to the charts. Finite sums are allowed. \(D_e\) acts on the Cartesian target with the line and frame fixed. For smooth walls take the limits from the open side. The assertion for finite regularity means the analytic extension of these integrals by the local layer formulas. It does not require the perturbed walls to admit any common roots.

## proof

**Dependence of the density.** Put \(s=m+1/2\). The pulled-back physical conormals times their area factors depend real analytically in \(H^{s-1}\) on the perturbation. Here are details to specify the derivative count. Extend the boundary displacement by a bounded linear lift into \(H^{m+1}\) in a fixed smooth collar, cut off before its outer edge. In flat coordinates use the tangential Fourier multiplier \(e^{-t\langle\xi\rangle}\) for inward collar parameter \(t\ge0\) on the fluid side; integration of the squared derivatives through order \(m+1\) costs the weight \(\langle\xi\rangle^{2m+1}\) on the trace. A smooth partition gives the lift. For small real data this is an ambient change of fluid coordinates, with the identity added. The transformed Helmholtz operator differs from the original by an analytic small bounded map \(H^{m+1}\to H^{m-1}\) supported in the collar, by the inverse matrix series and Sobolev multiplication in three dimensions. The transformed scattered trace is the analytic negative incident trace. The fixed outgoing or incoming exterior Dirichlet inverse, with forcing supported in the collar in \(H^{m-1}\) and trace in \(H^{m+1/2}\), is bounded into \(H^{m+1}\) on a larger bounded collar. This follows by sphere truncation with the exact radiation map, uniqueness and the compact perturbation of the harmonic form as in Proposition 323, followed by local Dirichlet regularity on the fixed smooth wall. Invert the small transformed perturbation by a Neumann series on the larger collar, continuing the correction by the fixed inverse. Gradient trace, normal and area multiplication give the assertion. For complexified parameters continue the two solves separately, using the two fixed incident signs and the bilinear metric formulas; no antiholomorphic dependence on the perturbation is required. This argument uses no interior nonresonance of the obstacle.

**The local kernel.** In source coordinates \(u=x+h\) put
\[
          Q=(Z-X(u))^2,\qquad
 \frac{Q}{2\lambda}=-i a\cdot h+
       \frac{|X(u)-X(x)|_{\rm bil}^2}{2\lambda}
        -M\cdot(X(u)-X(x)-X'h).                                        \tag{331.2}
\]
In particular the full linear term is unchanged even for complex perturbations. The remainder is \(O(|h|^2)\) with its scaled finite derivatives. At \(h/|h|\perp a\) the real quadratic coefficient is strictly positive by the ordinary clearance assumption. This persists on a fixed angular neighborhood and under small complex \(C^2\) perturbations. Off that neighborhood the linear imaginary part has modulus comparable to \(|h|\). Thus for small \(|h|\) the branch of the square root in (331.2) is defined by the right-hand convention near the perpendicular directions and continuation elsewhere. It varies holomorphically in the parameters. A fixed sign of the selected lift is included. The rest of the wall, separated by a fixed small chart cutoff, has \(Q\ne0\) uniformly and its continued kernels depend analytically in each fixed low norm. All statements here can be localized to small parameter charts with coherent signs.

For every fixed finite \(L\), an integral of the local kernel
\[
       \Phi_\pm(Q)=e^{\pm ik\sqrt Q}/(4\pi\sqrt Q)
\]
times a \(C^L\) amplitude, averaged in \(a\), has kernel of the form
\[
       |h|^{-1/2} B(x,h/|h|,|h|),
\]
with any prescribed fixed finite number of bounded derivatives of \(B\) if \(L\) and the fixed low regularity of \(X\) are sufficiently large. Smooth terms may also be left separate. To see this, separate the entire sine term and the cosine term times \(Q^{-1/2}\). Write \(h=r\theta\). At either angular zero of \(a\cdot\theta\) the angular derivative of \(Q/(2\lambda r)\) is bounded away from zero. Transfer each derivative of a negative power to the angular amplitude by integration by parts as in Proposition 273. At the end the inverse half power is integrable uniformly, since the imaginary part is a good real coordinate near zero, also for complex parameters. Uniform integrability and passage to \(r=0\) give the finite differentiated bounds, using the Taylor integral for the quadratic remainder in (331.2). This argument needs finitely many derivatives for a fixed output bound, independent of \(m\).

Such a localized averaged operator is bounded \(H^{-1/2}\to H^1\). For clarity, annuli \(|h|\asymp r\) give bounds \(C r^{3/2}(1+r|\xi|)^{-4}\) on its \(h\)-Fourier transform and through six fixed \(x\) derivatives by scaled integration by parts. Summing yields \(C\langle\xi\rangle^{-3/2}\); subsequent Fourier transformation in \(x\) with compact cutoffs gives the additional factor \(\langle\eta-\xi\rangle^{-6}\) on the frequency kernel. The weighted convolution estimate gives the stated mapping property. Amplitudes depending smoothly on \(u\) are covered by substituting \(u=x+h\). These bounds are uniform in a small complex ball of parameters. Holomorphy can be tested first on smooth input and output tests by integration for \(r>0\) and uniform integrability, then on the Sobolev spaces by density and the uniform norm bound. Equivalently, Cauchy estimates on complex parameter lines give the convergent operator series on a smaller ball.

**Fixed target derivatives.** Use the true single-layer representation of either total, with its corresponding incident term. In the near part, \(D_e^j\Phi_\pm(Q)\) is a finite sum of \(\Phi_\pm^{(i)}(Q)\) for \(i\le j\), times polynomials in the target-source displacement. In a sufficiently small chart
\[
             (a\cdot\partial_u)Q=-2i\lambda+O(|h|)
\]
is nonzero. Transfer the \(i\) differentiations onto the amplitudes by applying \(i\) times the rule
\[
             b\longmapsto -a\cdot\partial_u\big(b/((a\cdot\partial_u)Q)\big).
\]
This leaves the original single-layer kernel. For the smooth real problem perform the transfers first with a small target shift to the fluid side. The limit is the formula just given. Indeed at the unshifted point the imaginary part of \(Q/(2\lambda)\) is a source coordinate along \(a\) and the inverse half power is uniformly integrable under the shift. A shift by the normal gives a positive real first-order increment \(\rho\) in the normalized argument, preserving the branch near the crossing. Cutoff derivatives are away from the singularity. This also proves that the unaveraged values with \(j\le m/2\) have any desired fixed number \(L\) of derivatives in \((x,a,\lambda)\) for \(m\) sufficiently large. Each additional fixed differentiation costs at most one further such transfer and fixed derivatives of frame coefficients. The resulting source factors through these orders are continuous by Sobolev embedding. The bounds and analytic dependence hold in the same complex neighborhood, by (331.2) and the transfer formulas. In particular the inverse of the denominator in (331.1) is analytic in these low norms.

Expand the differentiated quotient by the product rule. In any term at most one field factor has more than \(m/2\) derivatives. If none does, the preceding low-norm assertion suffices. Otherwise keep all other factors, including the denominator powers, in the angular amplitude. On the remaining field of order \(j\le m\) perform the source transfers. Besides smooth functions of \(X(x),X'(x),X(u),X'(u)\), the terms have factors of the form
\[
  \partial_u^b q_X(u)\prod_\mu \partial_u^{r_\mu}X(u),
        \qquad b+\sum_\mu(r_\mu-1)\le j,\quad r_\mu\ge2 ,
\]
where \(q_X\) includes the chart area density. This count follows by differentiating the reciprocal of \((a\cdot\partial_u)Q\), which initially uses only first derivatives. At most one factor costs more than \(m/2\) in this count. Extract it as the input function of \(u\) to the averaged kernel. It belongs to \(H^{-1/2}\), since \(q_X\in H^{m-1/2}\) and \(X\in H^{m+1/2}\). All other factors are bounded in the required fixed \(C^L\) spaces for \(m\) large by two-dimensional Sobolev embedding. When no high factor occurs one may use a fixed smooth input cutoff. The contour integral has fixed finite length and uniform estimates. Choose the finitely many low norms needed for the \(H^{-1/2}\to H^1\) estimate first, then \(m\) large enough for all embeddings. No number of derivatives proportional to \(m\) is imposed on the low angular amplitudes. Each resulting term is analytic into \(H^1\) by the bounded operator estimate and analytic coefficient maps. This proves (331.1).

# Proposition 332. Local analyticity of the actual wall from a covering family of independent ordinary contacts

## statement

Assume the hypotheses of Proposition 274 at \(y_0\). Then the actual reference wall is **real analytic** near \(y_0\). It suffices that for every unoriented tangent line at \(y_0\) at least one of its unit vectors have a contact chart as in that proposition, with the common graph persisting in the open-side sense there. In particular the assertion applies at all the sufficiently close positive-offset feet of Proposition 271 on the indicated nonorthogonal subarcs with \(\tau\rho'\ne0\). This improves the conclusion of Proposition 275. The neighborhood sizes need not be uniform on approach to a seam.

## proof

Use a graph \(X_0(x)=(x,f(x))\), with the fixed vertical unit vector \(e\) pointing into the fluid and \(e\cdot\nu\) bounded below by a positive constant. Normalize tangent covectors by the frame of Proposition 331. Choose fixed, sufficiently small contour disks and angular subcharts about the prescribed contacts. Each has a component basis with the first field simple along the ruling there. In this basis write
\[
       R=\partial_\lambda Y(Z_*),\qquad
       \ell=R_1^{-1}(-R_2/R_1,1),
\]
at the unique common root inside the contour; thus \(\ell q\ne0\) for \(q=\partial_\nu Y\). Use finitely many smooth angular cutoffs supported in these charts, jointly nonzero at one or both orientations of each tangent line. Take (331.1) for each chart as a separate output \(F\), with spatial cutoff equal to one on a common smaller disk. These cutoffs are in parameter coordinates and remain fixed. Choose \(m\) as in Proposition 331 and \(s=m+1/2\).

At the true wall all these outputs vanish. Indeed for translations of the target by small positive multiples of \(e\), the contour ratio has no pole since the simple first zero remains a common zero. The direction \(e\) can be taken uniformly in the required cone by choosing the base disk small about the point with normal \(e\). Equivalently the normalized first variation of \(Q/(2\lambda)\) at the foot has real part \(\rho\nu\cdot e>0\). The pole cancellation holds on the open side by the common-graph hypothesis. Differentiation and passage to the limit from that side give precisely the contour identity of Proposition 274. It is unchanged by any small smooth reparametrization of the same real wall, since the identity holds separately on every nearby line, and the fixed circles still isolate the appropriate roots. In particular these values vanish before averaging in the angular parameters.

We detail the linearization in the vertical variation \(he\). For smooth \(h\) let \(\dot Y\) denote the Eulerian derivative, with the Cartesian argument fixed. It is the pair of radiating or incoming Dirichlet solutions with zero incident and trace
\[
                       -(\nu\cdot e) h q .
\]
This follows by differentiating the zero boundary value and using the fixed frequency and the unaltered incident at infinity. In each continued field the same derivative is evaluated on its actual marked lift: first differentiate at a small open-side target shift, where its path of continuation persists by compact clearance, then pass to the limit. The source transfer formulas in Proposition 331 justify this passage also for the shape derivative. More explicitly after the transfers the argument at zero shift has the fixed linear term in (331.2), so a parameter derivative of that argument is \(O(|h_{\rm sep}|^2)\) in source separation \(h_{\rm sep}\); at shift \(\delta e\) the additional terms are \(O(\delta)\). Relative to the argument these are uniformly bounded, since near the perpendicular directions the real part is bounded below by \(c(|h_{\rm sep}|^2+\delta)\) and off them the linear imaginary part dominates when \(\delta\) is smaller than a fixed multiple of \(|h_{\rm sep}|\), with the positive shift dominating the quadratic error otherwise. The remaining inverse half power is uniformly integrable in a source coordinate. Alternatively each differentiated kernel at the fixed smooth wall may be integrated by parts once more in that coordinate. These formulas give the derivative of the shifted integrals converging to the derivative of (331.1).

Motion of the evaluation point \(Z\) contributes only terms of order at most one in \(h\), multiplying fixed smooth field derivatives. Differentiating the quotient at a fixed target gives the linear expression
\[
     D_e^m\big(\dot Y_2/Y_1-Y_2\dot Y_1/Y_1^2\big).
\]
The two terms with \(m\) derivatives on \(\dot Y\) give the residue \(\ell D_e^m\dot Y(Z_*)\), by the simple common root. For all other terms the number of such derivatives is at most \(m-1\), with smooth coefficients on the contour. These are averaged operators on the real trace of \(D_e^j\dot Y\) as in Proposition 273, with an additional compact contour integration in the lower terms.

We give the leading symbol in orthonormal tangent coordinates at the point of computation. The normal derivative of a radiating or incoming Dirichlet solution on the real wall has leading trace symbol \(-|\xi|\) by the real single- and double-layer argument of Proposition 273. If \(w\) is one such solution, \(D_e w\) again solves the same equation with the same radiation sign. Hence repeated differentiation has trace symbol
\[
              (i e_{\rm tan}\cdot \xi-(\nu\cdot e)|\xi|)^j
\]
in degree \(j\), with error of order \(j-1\). To specify the error bounds, the real single layer is order \(-1\) with invertible leading scalar \(1/(2|\xi|)\), while the nonjump double layer is order \(-1\). Multiplying the boundary identity by a localized inverse principal symbol leaves an order-zero error from the trace and an order \(-1\) operator on the first normal derivative. The latter derivative maps \(H^r\) to \(H^{r-1}\) at \(r=1/2\) by weak normal trace and at the higher half integers by fixed-wall regularity. Cutoffs away from the evaluation disk give smooth kernels. This proves the required one-order remainder on each of the finitely many trace spaces used here by composition. The same reasoning applies to the two signs and to their constant linear combinations since the principal symbols coincide.

Now apply the averaged contact symbol (1) of Proposition 273. Conversion from \(a\) to \(v\) has smooth strictly positive angular Jacobian, and the ruling parameter in that formula is \(\rho\lambda_*\). The symbol of the real-graph linearization in each chart, up to a smooth nonzero factor including the root sign and that Jacobian, is
\[
       A(x,a)\,(\ell q)(\nu\cdot e)\,|\xi|^{-1/2}
                   (i e_{\rm tan}\cdot\xi-(\nu\cdot e)|\xi|)^m,
                  \qquad v(x,a)=-\hat\xi .                              \tag{332.1}
\]
All products at the root use its own component basis. In general coordinates \(\hat\xi\) uses the induced metric dual. The remainder, including the lower contour terms, maps \(H^{s-1}\to H^1\) locally. In detail the leading averaged operator has order \(-1/2\) on the differentiated trace. Its one-order error uses that trace in \(H^{-1/2}\) and the corresponding normal trace in \(H^{-3/2}\), as in Proposition 273. For the highest term these norms are controlled by the \(L^2\) collar norm of \(D_e^m\dot Y\), bounded by \(C\|h\|_{H^{m-1/2}}\) from ordinary Dirichlet regularity. All distant kernels are smooth at this fixed derivative order. Lower terms already have \(H^{1/2}\) trace at the same cost. Thus the estimates for smooth variations extend by continuity.

Write \(\mathcal L\) for this derivative on **real** graphs. Including the conjugates of the outputs adds the conjugate symbols at \(-\xi\). This is legitimate for real inputs and gives the same norm up to a constant. By the cover assumption at least one of the augmented symbols is nonzero at every nonzero covector in a fixed disk. In fact \(|\ell q|>0\) on each chosen chart and \(\nu\cdot e>0\). Local ellipticity therefore gives, for \(h\) supported in a smaller disk,
\[
      \|h\|_{H^s}\le C\big(\|\mathcal L h\|_{\oplus H^1}+\|h\|_{H^{s-1}}\big).
\]
For an explicit left parametrix multiply by the conjugate symbol row divided by the sum of squared moduli of (332.1) and the added symbols, cut off at small frequencies and localized inside the fixed disk. The order is \(-m+1/2\); the product and one-order error estimates follow by the frequency convolution argument of Proposition 273. All constants and cutoffs here can be fixed before further shrinking the support. On a sufficiently small closed disk \(K_0\) around the point the second term can be absorbed. Otherwise a sequence supported in disks shrinking to the point of unit \(H^s\) norm would have \(H^{s-1}\) norm bounded below, impossible by compactness and the zero \(L^2\) limit support. The derivative on the closed subspace of \(H^s\) supported in \(K_0\) is now injective with closed range. It has a bounded real left inverse \(J\) by Hilbert projection.

Finally let \(\psi\) be a fixed smooth cutoff supported in the interior of \(K_0\), equal to one near the center. For small \(\beta\in\mathbb R^2\) consider
\[
                  X_{\beta,h}(x)=(x+\psi(x)\beta,\ f(x)+h(x)).
\]
The equation \(J F(X_{\beta,h})=0\) is real analytic by Proposition 331, and its \(h\) derivative at \((0,0)\) is the identity. The analytic implicit function theorem yields a unique small solution analytic in \(\beta\). But
\[
                    h(x)=f(x+\psi(x)\beta)-f(x)
\]
is a small smooth solution by the reparametrization identity. Therefore it depends analytically on \(\beta\) in \(H^s\). Evaluation at the center is continuous there, proving real analyticity of \(f\) near that point. Applying Propositions 270–271 gives the asserted crossing application.

The use of a fixed high derivative is essential to this proof. Frame motion has order one, strictly below \(m-1/2\), and no uniform bound in \(m\) is invoked. Reference 1836 by itself gives an open family of good directions. It does not supply the unoriented cover in this statement.
