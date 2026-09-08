# Scope and purpose

This is an exact auxiliary seed for the next construction attempt. It supplies two concentric admissible obstacles and a common total field with independent real and imaginary parts. Its incident field is a finite spherical superposition, not the terminal plane wave. It therefore does not resolve B.

# proposition prop:explicit-double-degree-shell

## statement

Define positive numbers
\[
P=\frac{-15+\sqrt{160\pi^2-375}}4,\qquad
a=-\pi+\sqrt{\pi^2+P},\qquad b=a+2\pi.
\]
For the unit-wavenumber annulus \(a<r<b\), the Dirichlet eigenvalue 1 has radial modes of both spherical degrees 0 and 3. Thus its multiplicity is at least eight.

For any fixed \(k>0\), the annulus \(a/k<r<b/k\) has Dirichlet eigenvalue \(k^2\) of multiplicity at least eight. A finite spherical incident field gives exactly identical physical scattered far fields for its two bounding balls, with a common total field having independent real and imaginary parts.

## proof

The number \(P\) is positive because \(\pi>3\) implies \(160\pi^2-375>225\). It obeys
\[
2P^2+15P+75-20\pi^2=0.
\]
The definitions give \(a>0\), \(b-a=2\pi\), and \(ab=P\). Degree 0 has a nonzero radial solution proportional to \(\sin(r-a)/r\), vanishing at both endpoints.

The degree-3 spherical Bessel functions have the explicit form
\[
j_3(s)=\frac{A(s)\sin s-B(s)\cos s}{s},\qquad
y_3(s)=\frac{-A(s)\cos s-B(s)\sin s}{s},
\]
where \(A(s)=(15-6s^2)/s^3\) and \(B(s)=(15-s^2)/s^2\). These follow from the ordinary spherical Bessel recurrence. Because \(b-a=2\pi\), the trigonometric factors at the two endpoints agree. Therefore the determinant
\(j_3(a)y_3(b)-j_3(b)y_3(a)\)
vanishes precisely when \(A(a)B(b)-A(b)B(a)=0\).

Direct polynomial expansion gives
\[
A(a)B(b)-A(b)B(a)
=\frac{3(b-a)}{a^3b^3}
\left(75-5(a^2+b^2)+25ab+2a^2b^2\right).
\]
Using \(a^2+b^2=(b-a)^2+2ab\), the factor in parentheses becomes
\[
2P^2+15P+75-5(2\pi)^2=0.
\]
Thus
\[
f_\ell(s)=j_\ell(s)y_\ell(a)-y_\ell(s)j_\ell(a),
\qquad \ell=0,3,
\]
vanishes at \(s=a,b\). Neither radial solution is zero, by the Bessel Wronskian. Multiplying \(f_3\) by the seven independent real spherical harmonics of degree 3, and taking the independent degree-0 radial function, produces at least eight independent Dirichlet eigenfunctions. Scaling \(s=kr\) gives the stated eigenvalue \(k^2\).

To display a common physical total field, choose any nonzero real degree-3 harmonic \(Y_3\) and put
\[
U_0(x)=f_0(k|x|)+i f_3(k|x|)Y_3(\hat x),\qquad |x|>a/k.
\]
Its real and imaginary parts are independent, by their distinct angular degrees. It vanishes on both spheres. Using \(h_\ell^{(1)}=j_\ell+i y_\ell\), write
\[
f_\ell(s)=\big(y_\ell(a)-i j_\ell(a)\big)j_\ell(s)
+i j_\ell(a)h_\ell^{(1)}(s).
\]
This decomposes \(U_0\) into a smooth entire incident field made from degrees 0 and 3 and a finite outgoing field. The same decomposition is valid outside either ball, and the total trace is zero on either boundary, so exterior uniqueness gives the same physical scattered field for both obstacles. The balls are bounded, distinct and real analytic with connected exteriors. The only terminal condition not met by this pair is the prescribed coefficient-one plane-wave illumination. ∎

# First unresolved continuation step

For this seed, the two boundary normal derivatives have the form
\[
g_a(\theta)=c_a+i d_aY_3(\theta),\qquad
g_b(\theta)=c_b+i d_bY_3(\theta),
\]
with real constants. A real radial displacement of either boundary imposes a first-order trace variation that is a real multiple of the corresponding \(g\). An outgoing perturbation propagates from the inner sphere to the outer sphere through an analytic smoothing operator. After eliminating the outer real displacement, the remaining equation is a compact real operator equation for the inner displacement.

The unproved next implication is solvability of that equation, and then the nonlinear equations, in a convergent function space for the exact plane-wave incoming term. A formal inverse or an implicit-function assertion is not justified: compactness prevents a bounded inverse between the same infinite-dimensional Sobolev spaces, and the relative boundary phases coincide along the nodal curves of \(Y_3\). The earlier real radial seed failed precisely through an outgoing-mode convergence obstruction.

More explicitly, in normalized coordinates let \(\mathcal P\) map outgoing Dirichlet values at radius \(a\) to values at radius \(b\). Its degree-\(\ell\) multiplier is \(h_\ell^{(1)}(b)/h_\ell^{(1)}(a)\). For an incident perturbation \(q\) and real inner displacement \(h\), the first-order outer value is
\[
q_b-\mathcal Pq_a-\mathcal P(g_a h).
\]
It is a real multiple of \(g_b\) exactly when
\[
\operatorname{Im}\!\left(\overline{g_b}\,\mathcal P(g_a h)\right)
=\operatorname{Im}\!\left(\overline{g_b}\,(q_b-\mathcal Pq_a)\right). \tag{L}
\]
Since \(c_b\ne0\), \(g_b\) never vanishes and this condition is equivalent to the existence of a real outer displacement.

Writing \(\mathcal P=D_R+iD_I\), where the two operators have real diagonal spherical multipliers, the left side of (L) is
\[
c_a c_bD_Ih+d_a d_bY_3D_I(Y_3h)
+c_b d_aD_R(Y_3h)-c_a d_bY_3D_Rh.
\]
This is an exact linearization, not a finite-mode truncation. It isolates the range question for the entire incoming perturbation \(q=p_d-q_0\), where \(q_0\) is the auxiliary incident field of the seed. Compactness refutes an unrestricted bounded-inverse claim on one Sobolev space, but does not decide whether this particular right side lies in the range.

This is a concrete next seed and a precise range/convergence problem, not a completed deformation. Any continuation argument must retain the original incident field and show that no unwanted finite spherical incident component remains.
