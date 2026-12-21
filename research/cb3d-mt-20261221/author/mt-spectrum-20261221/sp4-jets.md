# Common-point spherical line jets under a transverse displacement

This is a local author result for the many-line variant. It computes exact finite residuals for **complex** readings. The common-point and single secondary intersection calculations work at every wave number. The extra two-line pair calculation in §5 uses the static equation only. All finite ranks count complex rows. Local formal solvability alone does not assert that a physical plane-wave experiment achieves the readings.

## 1. Sphere, lines and the finite count

Translate the common point \(P\) to zero. In the mirror plane \(M=\{x=0\}\) take \(t\) in the direction of the unshifted center and \(s\) the perpendicular coordinate. Fix \(R>0\). Displace the center from \((0,0,R)\) to \((\varepsilon,0,R)\) in the coordinates \((x,s,t)\), and change the radius to \((R^2+\varepsilon^2)^{1/2}\). Put
\[
    \theta=\arctan(\varepsilon/R),\quad R_\theta=R\sec\theta,
    \qquad a+iw=e^{-i\theta}(t+ix).
\]
The sphere has equation \(x^2+s^2+t^2=2R(t+x\tan\theta)\); its whole intersection with \(M\) is fixed. Let the \(m\ge1\) lines be
\[
 L_i:\quad x=0,\ s=\lambda_i t,\qquad
        \lambda_i\ne0,\quad \lambda_i^2\ne\lambda_j^2\ (i\ne j).
\]
Distinct near slopes of one sign away from zero suffice. Their second sphere intersections \(Q_i\) have \(t=2R/(1+\lambda_i^2)\). We use these formulas for lines; the oriented exposed ray may point toward negative \(t\). If applying the \(Q_i\) conditions to readings known on a ray only, one must have a continuation or propagation result reaching that point.

Assume the wall is this sphere on neighborhoods of the marked points. Let \(u\) be a smooth exterior Helmholtz solution there with zero wall trace, \(q=\partial_\nu u\) for the normal out of the material, and use the genuine local continuation across the spherical patches when evaluating inward. The Cauchy jet computations can equivalently be made from the fluid side. Write
\[
 y_{n,i}=[t^n]\,\partial_x u(0,\lambda_i t,t),\quad
 J_n=\{(p(\lambda_i))_{i=1}^m:\deg p\le n\},\quad j_n=\min(m,n+1).
\]
Every such jet satisfies \(y_n\in J_n\) independently of the PDE, with \(\dim J_n=j_n\). In orders \(0\le n\le2m-2\) put
\[
       r_n=\lfloor(n+1)/2\rfloor,\qquad d_n=j_n-r_n.
\]
At the centered sphere the odd-in-\(x\) pressure offers exactly \(r_n\) independent principal columns in order \(n\); its lower-order effects are removed by the explicit triangular procedure in §3. Beyond the common-point identities \(y_n\in J_n\), the extra missing rows total
\[
           \sum_{n=0}^{2m-2} d_n=\frac{m(m+1)}2 .                \tag{J1}
\]
Indeed the raw deficit from \(m\) rows per order is \(m^2\), and \(m(m-1)/2\) of it is the universal common-point deficit. No count at spatial infinity is included here. All (J1) rows have a well-defined normalization by **one** factor of \(\sin\theta\), with full joint rank on even pressure jets at zero. The conditions \(q(Q_i)=0\) contribute another \(m\) rows when the secondary intersections are reached. No extra order-by-order jet rank loss occurs above \(2m-2\), even at rational small nonzero tilts.

## 2. The pressure-to-reading diagonal in every degree

Use \((w,s)\) as tangential coordinates at \(P\), with wall \(a=g_\theta(w,s)=R_\theta-\sqrt{R_\theta^2-w^2-s^2}\). The fluid is \(a<g_\theta\). The pressure in these coordinates will be denoted \(q_\theta(w,s)\). Taylor coefficients of the field through degree \(n+1\) are linear functions of its pressure jet through degree \(n\), with coefficients analytic in \(\theta\). Indeed in \(a-g_\theta,w,s\) solve the Helmholtz equation recursively for successive normal derivatives; the coefficient of the second normal derivative is \(1+|\nabla g_\theta|^2\), and the zero trace prescribes the first normal derivative from the pressure by the factor \(-1/\sqrt{1+|\nabla g_\theta|^2}\). The recursion also proves triangularity by degree. Equivalently, if the pressure vanishes through order \(n-1\), the field vanishes through degree \(n\): any earlier first nonzero homogeneous term would be harmonic with both zero trace and zero normal derivative on \(a=0\), hence zero. The contribution of the pressure's homogeneous part of degree \(n\) to degree \(N=n+1\) of the field is therefore exactly the homogeneous harmonic polynomial \(V_N\) with
\[
          V_N(0,w,s)=0,\qquad -\partial_a V_N(0,w,s)=q_n(w,s).
\]
This correspondence is bijective by the finite odd Cauchy recursion for harmonic polynomials.

For \(1\le\ell\le N\), define \(A_\ell(a,w)\) to be \(\Re(a+iw)^\ell\) for \(\ell\) odd, \(\Im(a+iw)^\ell\) for \(\ell\) even, using real polynomials and then allowing complex coefficients. A basis of the above harmonic polynomials is
\[
 \begin{split}
 H_{N\ell}&=A_\ell(a,w)
      \sum_{j=0}^{\lfloor(N-\ell)/2\rfloor} c_j
                     (a^2+w^2)^j s^{N-\ell-2j},\\
 c_0&=1,\qquad
 4(j+1)(\ell+j+1)c_{j+1}
       =-(N-\ell-2j)(N-\ell-2j-1)c_j .                          \tag{J2}
 \end{split}
\]
The recursion follows by applying the Laplacian in the transverse polar plane and in \(s\). All the polynomials are odd in \(a\). Their pressure data have distinct lowest powers \(w^{\ell-1}\) with nonzero coefficient times \(s^{N-\ell}\), proving independence and completeness. Odd \(\ell\) corresponds to **even** pressure in \(w\), and even \(\ell\) to odd pressure.

At \(x=0\), \(\partial_x(a^2+w^2)=0\), and direct differentiation gives the coefficient in each reading:
\[
 \begin{split}
    [t^n]\,\partial_x H_{N\ell}\big|_{L_i}
        &=\ell\,\mu_\ell(\theta)\,P_{N\ell}(\lambda_i),\\
    \mu_\ell(\theta)&=
       \begin{cases}\sin(\ell\theta),&\ell\text{ odd},\\
                     \cos(\ell\theta),&\ell\text{ even},\end{cases}
    \qquad
    P_{N\ell}(v)=\sum_j c_j v^{N-\ell-2j}.                        \tag{J3}
 \end{split}
\]
In particular the unweighted polynomials are monic of degrees \(N-\ell\), with lower terms of the same parity only. For \(N\le2m-1\) and \(|\theta|<\pi/(4m)\), every even-\(\ell\) multiplier is nonzero. The odd-\(\ell\) multipliers divided by \(\sin\theta\) extend with value \(\ell\) and are nonzero throughout that range. The even-\(\ell\) evaluation columns have rank \(r_n\) already on the first \(r_n\) lines: by descending to monomials this is the square Vandermonde in their \(\lambda_i^2\), with a nonzero extra factor \(\lambda_i\) on each row when \(N\) is odd. Adding the normalized odd-\(\ell\) columns spans \(J_n\) by ordinary polynomial interpolation.

For every \(N\ge2m\) the principal map from **all** pressure coefficients of degree \(n\) to the \(m\) line readings is onto for the same tilt range. Keep only the last \(2m\) consecutive indices \(\ell=N-2m+1,\ldots,N\). For \(0<|\theta|<\pi/(4m)\) at most one of their multipliers vanishes. Two distinct zero indices of the same parity would require \(|(\ell-\ell')\theta|\ge\pi\); indices of opposite parity would require at least \(\pi/2\). Both are impossible. Thus one parity survives with all its \(m\) columns. These are triangular combinations of \(1,v^2,\ldots,v^{2m-2}\), or \(v,v^3,\ldots,v^{2m-1}\); the same Vandermonde test gives rank \(m\). At \(\theta=0\) use all \(m\) even indices of that block. This proves the high-order claim by triangular induction in any finite truncation, also for formal infinite jets. It makes no assertion about convergence of a freely constructed infinite series or uniform high-order inverse bounds.

## 3. Exact elimination of the centered odd rows

Use only degrees \(0,\ldots,2m-2\) here. Write \(J=\bigoplus_n J_n\). Split the pressure polynomial in the \((w,s)\) chart into its odd and even parts in \(w\), denoted \(q_o,q_e\). Let \(S_o(\theta),S_e(\theta)\) be the full triangular pressure-to-reading matrices of §2, including curvature, wave number, and all lower triangular entries. Thus
\[
              y=S_o(\theta)q_o+S_e(\theta)q_e\in J .             \tag{J4}
\]
The matrix \(S_o\) is even analytic in \(\theta\), \(S_e\) odd analytic. Indeed changing \((\theta,x)\) to \((-\theta,-x)\) fixes \(a\) and changes the sign of \(w\); the radius is even and \(\partial_x\) changes sign. This argument uses the prescribed **local Cauchy jets** at the two tilts, without any symmetry assumption on the global family. Consequently \(\bar S_e=S_e/\sin\theta\) extends analytically to zero.

Let \(A:J\to\bigoplus_n\mathbb C^{r_n}\) keep the first \(r_n\) readings in each order, and let \(E\) keep the next \(d_n\) readings. Then \((A,E)\) gives coordinates on \(J\). The square triangular matrix \(AS_o(\theta)\) is invertible throughout the tilt range by (J3). Put
\[
 \begin{split}
     \Pi_\theta&=I-S_o(\theta)(AS_o(\theta))^{-1} A,\\
     B_\theta&=E\Pi_\theta \bar S_e(\theta),\qquad
                E\Pi_\theta y=\sin\theta\, B_\theta q_e .        \tag{J5}
 \end{split}
\]
Here \(\Pi_\theta\) projects onto \(\ker A\) along the full centered-type odd columns at that tilt. Using the projection at the actual tilt removes every odd jet, including its lower-order coupling. For every \(0<|\theta|<\pi/(4m)\), \(y=0\) is exactly the pair of equations
\[
                        Ay=0,\qquad B_\theta q_e=0 .             \tag{J6}
\]
All coefficients in these equations extend smoothly to zero; no division of an unconstrained set of output functions at zero is needed. Explicitly the first equation is
\[
      q_o=-\sin\theta\,(AS_o(\theta))^{-1} A\bar S_e(\theta)q_e .
\]
The second equation has rank \(\sum d_n\) on even jets at zero and at every tilt in the range. In each order the diagonal block is the quotient of the normalized even-pressure columns of (J3) by the odd-pressure columns. It is onto by the last assertion for \(N\le2m-1\) in §2. Lower triangularity proves the full result. In particular, a finite complement can be selected by starting in each order with all even indices \(\ell\) of (J2) and adding odd indices successively when they increase the evaluation rank, stopping at \(j_n\). Use the pressure polynomials \(-\partial_a H_{N\ell}|_{a=0}\) from the added indices for the missing controls. The resulting square triangular matrix in the extra rows is invertible even at zero. This algorithm does not require a sign choice for the slopes.

For \(0\le n<m\) all \(N=n+1\) coefficients are visible at nonzero tilt. Hence line vanishing forces the **entire** pressure jet of orders \(0,\ldots,m-1\) at \(P\) to vanish. At orders \(m\) through \(2m-2\) the even pressure conditions are the indicated \(d_n\) combinations after accounting for previous orders; the odd coefficients are determined by the first equation of (J6). The normalized system at zero has the same low-order vanishing consequence. In particular the pressure value at \(P\) is already included in these rows.

There is a direct formula for the limiting even conditions. For a centered even local solution \(u_0\), keep its pressure jet fixed in moving \((w,s)\) coordinates. To first order the corresponding field jet is \(u_0(w,s,a)\), since the radius has zero first derivative at zero. Differentiating the \(x\)-derivative at \(x=0\) gives
\[
 B_0 q_e
       = E\Pi_0
         \left([t^n](\partial_t u_0-t\partial_x^2 u_0)
                                      (0,\lambda_i t,t)\right)_{n,i}. \tag{J7}
\]
Thus only jets of the actual centered solution are needed to check the limiting conditions. In particular the first reading is \(-q(P)\), with the chosen outward normal. The use of the rigid rotation in (J7) is a calculation of a local matrix derivative. It does not rotate the physical incident wave.

## 4. The other physical intersections

Every point of the sphere in \(M\) has \(\nu_x=-\sin\theta\). Thus the reading at every reached \(Q_i\) is exactly
\[
                  \partial_x u(Q_i)=-\sin\theta\,q(Q_i).         \tag{J8}
\]
The smooth normalized equation is \(q(Q_i)=0\). No tangency occurs along the line in the mirror at that intersection: \(x^2+s^2+t^2-2R(t+x\tan\theta)\) along \(L_i\) has derivative \(2R\) there. Its in-plane direction has a nonzero tangential component relative to the centered sphere as well, since \(\lambda_i\ne0\). In coordinates centered at \(Q_i\) with \(t'\) directed to the unshifted center and \(s'\) perpendicular in \(M\), the center displacement is still \(\varepsilon e_x\) and the single line has a finite nonzero slope. The calculation of §2 for \(m=1\) proves there is no further local jet loss in any higher order there.

For a smooth physical family with the exact spherical patches, (J5) and (J8) are identities of its own local readings. At a centered \(x\)-even base the odd perturbations of the field have zero entries in the extra even jet rows and in the pressure values at \(Q_i\); the even perturbations have zero line readings \(\partial_x u|_M\). This splitting applies, for example, to symmetric and antisymmetric remote normal velocities of a symmetric obstacle with an even incident plane, by uniqueness of the linearized exterior problems. Accordingly the normalized finite rows at zero can be paid in an even block if genuine independent even controls are available. To convert any such normalization into a full implicit-function argument, the remaining line operator and the finite supplement must be onto the actual residual space. The calculation here controls its local finite jet part.

## 5. Static two-line pairs

Only in this section take wave number zero. Use capital \((X,S,T)\) for the Kelvin variables obtained by inversion \(Y\mapsto Y/|Y|^2\) about \(P=0\), and define
\[
           v(Y)=|Y|^{-1}u(Y/|Y|^2),\qquad h=1/(2R).
\]
This field is harmonic, as follows by the identity \(\Delta_Y v=|Y|^{-5}(\Delta u)(Y/|Y|^2)\). The sphere becomes \(T+X\tan\theta=h\), and the mirror lines are unchanged. On \(X=0\), \(v_X=|Y|^{-3}u_x(Y/|Y|^2)\). Across a clear transformed spherical patch the continuation is odd reflection across the plane: both values and normal derivatives agree at the plane and the reflected function is harmonic across it. Use the following pair calculation only where that continuation relates the points and the short segments involved. For a fixed clear patch around a secondary intersection the condition holds for all slopes sufficiently near its slope, and small tilts.

For \(i\ne j\) orient the pair so
\[
  D=h\,\frac{\lambda_j-\lambda_i}{\lambda_i+\lambda_j}>0,\quad
  S=\frac{2h\lambda_i\lambda_j}{\lambda_i+\lambda_j},\qquad
  C_{ij}=(0,S,h+D),\quad C_{ji}=(0,S,h-D).
\]
Then \(C_{ij}\) is on \(L_i\), \(C_{ji}\) is on \(L_j\), and reflection at zero interchanges them. \(C_{ji}\) is strictly on the exterior side of the plane. All these exterior-side points are distinct for distinct unordered pairs: the point belongs to a unique line through zero among the original lines, and its reflected point also does. The fixed plane points for \(i=j\) are exactly the Kelvin images of \(Q_i\).

Let \(R_\theta^{\rm pl}\) denote plane reflection and put
\[
    Z=R_\theta^{\rm pl} C_{ij}
        =(-D\sin2\theta,S,h-D\cos2\theta),\qquad
    Z_\rho=Z+\rho(C_{ji}-Z).
\]
By odd reflection,
\(v_X(C_{ij})=-\cos2\theta\,v_X(Z)+\sin2\theta\,v_T(Z)\).
Since \(C_{ji}-Z=D\sin2\theta(1,0,-\tan\theta)\), we have the exact identity
\[
 \begin{split}
 \frac{v_X(C_{ij})+v_X(C_{ji})}{\sin2\theta}
   ={}& v_T(Z)+\tan\theta\,v_X(C_{ji})\\
      &+D\cos2\theta\int_0^1
             (v_{XX}-\tan\theta\,v_{XT})(Z_\rho)\,d\rho .          \tag{J9}
 \end{split}
\]
The right side is smooth for any smoothly varying such family, extending to
\[
                         (v_T+Dv_{XX})(C_{ji}) .                 \tag{J10}
\]
This is an even test of order at most two at one strict exterior point. It is independent of the common and secondary wall tests, as made precise in §6. Thus all \(\binom m2\) extra pair sums in this static setup have a single first-order normalization. The \(m\) fixed points were already handled in (J8). Counting only the common-point extra rows, secondary points and these pairs gives \(m(m+1)/2+m+\binom m2=m(m+1)\); the universal common-point identities and any independent identities at infinity are separate. No assertion that these exhaust a global annihilator is needed for this local calculation.

For positive wave number the transformed equation includes the potential \(k^2|Y|^{-4}\), which is not invariant under the shifted plane reflection. In particular neither (J9) nor its presumed constraint (J10) may be imposed on the positive-frequency problem by this argument.

## 6. Independence for auxiliary complex boundary data

Here is a finite supplement result that distinguishes local independence from real physical controllability. At the centered sphere suppose the true fixed body is mirror symmetric, with connected exterior and smooth wall, has the specified spherical patches, and contains no material at the strict exterior-side points used in §5 after inverse transformation. For positive frequency use only the rows (J5) at zero and the \(m\) rows (J8) after normalization. At zero frequency one may also include all (J10) under the stated static assumptions. Allow an auxiliary complex Dirichlet input on a nonempty open wall patch and its mirror, with closures disjoint from all marked wall points. Impose even symmetry on the input and the outgoing condition, or decay at zero, with zero incident field for this auxiliary map. The joint map to the listed normalized finite rows is onto over \(\mathbb C\).

To prove the span assertion first work with formal local solutions. Arbitrary even tangential pressure jets at \(P\) and arbitrary pressure values at the \(Q_i\) are attained locally, separately, by analytic Cauchy data on their spherical patches. One may use the analytic Cauchy theorem in the flattened coordinates of §2, whose normal second derivative coefficient is nonzero, with polynomial pressure data. Symmetry follows by local uniqueness or averaging. The rank in (J5) is full on the even pressure jets. At each distinct exterior-side point for (J10) a local static harmonic germ even in \(X\) can have nonzero test there, for example \(v=T\); Kelvin transformation transfers it back to the physical exterior. These local tests may be chosen independently in disjoint neighborhoods. This argument is only a local span test.

For the global boundary input assertion let a complex-linear combination \(F\) of the listed finite tests annihilate all those inputs. It is an even linear functional on field germs, because projection to the even part is used in (J5), the wall points in (J8) lie on the mirror at zero, and (J10) is even. Let \(G(X,Y)\) denote the outgoing or decaying Dirichlet Green function of the fixed exterior, with the usual complex-bilinear reciprocity \(G(X,Y)=G(Y,X)\), obtained from Green's identity and the common radiation condition. Put
\[
                    W(X)=F_Y[G(X,Y)]
\]
away from the finite set of test points. This uses boundary derivatives of a smooth kernel off the diagonal. It is even by invariance of the fixed exterior, has zero trace on the remote patch, and satisfies the homogeneous equation there. The Green representation of a field with the auxiliary boundary input gives zero pairing of its input with \(\partial_\nu W\) by the annihilation hypothesis, up to an immaterial common sign. The evenness of \(W\) allows arbitrary tests on the patch by symmetrization. Hence \(\partial_\nu W=0\) there too. Extending by zero locally through this patch and using unique continuation yields \(W=0\) throughout the connected exterior away from the finitely many interior test points; removing finitely many points preserves connectedness in the three-dimensional open exterior.

Now take a local homogeneous germ as above at just one marked point and multiply it by a smooth compact cutoff equal to one near that point and zero near every other one. At a wall point the germ has zero physical Dirichlet trace on its patch, so the cutoff field has zero global wall trace. Its inhomogeneous volume source is supported away from the tests. The Green volume representation, followed by \(F\), pairs this source with \(W=0\). Differentiation up to the boundary at the test points is allowed by separation of the supports and local boundary regularity. Thus \(F\) vanishes on every separately chosen local germ, proving all its coefficients vanish. Finite-dimensional duality proves onto-ness, and finitely many smooth auxiliary inputs can be selected for a basis.

The last argument allows arbitrary complex **Dirichlet** amplitudes on the patch. A physical normal variation gives a real scalar times the specified true pressure, so passing from this auxiliary statement to a real physical derivative requires an additional argument. Even when that derivative is onto, the base values and all remaining global line equations still have to be solved. None of those steps is replaced by the finite jet count.

## 7. A free leading pressure coefficient distinguishes all other slopes

Assume \(m\ge2\), so that \(m\le2m-2\). Use \(s\) as the tangent in \(M\) and \(w\) as the other pressure coordinate as before. The normalized extra pressure data at zero in (J5) may be prescribed to vanish **together with**
\[
               [s^m]q_m(0,s)=1,\qquad q_n=0\ \ (n<m).           \tag{J11}
\]
The scalar in (J11) is an independent even-pressure row, including in the auxiliary rank statement of §6.

Here is a construction proving this claim. Temporarily replace the line evaluations in §2 by the full homogeneous polynomials in \((s,t)\). For the pressure use \(q_e+\sin\theta\,b_o\), with \(b_o\) odd in \(w\). For nonzero tilt take the coefficients of \(\partial_x u|_M/\sin\theta\) through degree \(2m-2\). This linear map on the pair \((q_e,b_o)\) extends analytically to zero: it is the full-polynomial version of \(\bar S_e q_e+S_o b_o\). It is an isomorphism through those degrees. Indeed the order-\(n\) diagonal columns in (J3) are now the full polynomials \(t^nP_{N\ell}(s/t)\), with nonzero factors \(\ell\sin(\ell\theta)/\sin\theta\) for odd \(\ell\) and \(\ell\cos(\ell\theta)\) for even \(\ell\). These form a triangular basis by their distinct highest powers of \(s\). The same reasoning handles all lower triangular curvature and Helmholtz terms by induction.

Prescribe the normalized polynomial through order \(2m-2\) to be exactly
\[
                         -\prod_{i=1}^m (s-\lambda_i t),          \tag{J12}
\]
with no other homogeneous terms in this finite range. The inverse just constructed gives \(q_e,b_o\) analytic in the tilt and zero in orders below \(m\). At degree \(m\), evaluation at \(x=t=0\) of the differentiated leading harmonic gives
\[
         [\partial_x V_{m+1}]_{x=t=0}
                 =-\sin\theta\, q_m(0,s),
\]
since \(\partial_w V_{m+1}\) vanishes on \(a=0\). This proves (J11), including by the normalized extension to zero. All line evaluations of (J12) are zero, so (J5) gives \(B_\theta q_e=0\) through the full range, including at zero. At \(\theta=0\) the actual centered pressure used here is just \(q_e\); \(b_o\) records the odd coefficient that can be supplied to first order in the tilt. In particular the order-\(m\) polynomial of the rigid-rotation term \(\partial_t u_0-t\partial_x^2 u_0\) in (J7) for this centered solution is the **even part in \(t\)** of (J12). The odd part is supplied by \(S_o(0)b_o\). The unprojected rigid-rotation term alone could not in general equal (J12). Since (J11) is nonzero on this kernel of the extra pressure rows, its independence follows. The disjoint-point argument of §6 still applies.

The payoff for a genuine tilted solution requires only its line zeros and a nonzero value of the coefficient in (J11), for example retained by continuity from 1. Suppose the \(m\) complex readings vanish along the selected rays in an analytic spherical neighborhood, and \(0<|\theta|<\pi/(4m)\). The field extends analytically there across the clear spherical patch. Along each line the identity theorem gives vanishing on both sides. The analytic function \(\partial_x u(0,s,t)\) is divisible by each \(s-\lambda_i t\), and successively by their product: after division by the first factor the quotient still vanishes on each remaining line away from the common point and hence on that line. Analytic division here follows simply by Taylor expansion in the corresponding linear coordinate. By (J6) the pressure orders below \(m\) vanish. Thus
\[
      \partial_x u(0,s,t)
             = H(s,t)\prod_{i=1}^m(s-\lambda_i t),\qquad
      H(0,0)=-\sin\theta\,[s^m]q_m(0,s).                          \tag{J13}
\]
A nonzero \(H(0,0)\) excludes every other line simultaneously in a punctured neighborhood, wherever those points are physical. If its real part is nonzero, the same holds for the real reading there. The neighborhood may depend on the final tilted solution. No uniform quantitative continuation radius in the tilt is asserted.

## 8. Unit-radius moving-center convention

For the geometry \(O_\epsilon=-n\cos\epsilon-e_x\sin\epsilon\), radius 1, \(P=0\), \(e_i=n\cos\theta_i+n^\perp\sin\theta_i\) in \(M\), take \(t=-n\cdot X\), \(s=-n^\perp\cdot X\) and \(\lambda_i=\tan\theta_i\). This is the preceding frame with the signed tilt \(\theta=-\epsilon\). Equivalently dilate the physical coordinates by \(1/\cos\epsilon\) to fix the secondary intersections, giving center \((-\,\tan\epsilon,0,1)\), radius \(\sec\epsilon\), and wave number multiplied by \(\cos\epsilon\). This change of wave number in the rescaled equation and the scale factors on the jets are even in \(\epsilon\); they do not contribute to the first normalized derivative. One may instead work in the unscaled coordinates and evaluate at the moving secondary intersections \(t=2\cos\epsilon/(1+\lambda_i^2)\). All joint rank calculations remain valid because only the analytic lower triangular coefficients and nonzero scale factors change. For the physical sign convention, \(\nu_x=+\sin\epsilon\) at the mirror and (J13) reads \(H(0,0)=\sin\epsilon\,[s^m]q_m(0,s)\). With normalization by **positive** \(\sin\epsilon\) the target (J12) has the positive product sign. If \(\epsilon=\eta^2\), the physical first-order factor in \(\epsilon\) is quadratic in \(\eta\); use the regular pressure formulas, without differentiating a singular quotient in \(\eta\).
