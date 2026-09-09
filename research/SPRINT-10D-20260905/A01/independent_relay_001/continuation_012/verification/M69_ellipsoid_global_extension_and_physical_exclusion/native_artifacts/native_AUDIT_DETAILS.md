# Sequential mathematical audit

The entries below follow the supplied markdown. The final Section2 record resolves the earlier source check; there is no remaining conditional source item.

## 1. Statement and Section 1: hypotheses and quantifiers

A is diagonal with strictly positive entries, hence Omega_A is bounded, connected, smooth analytic, strictly convex with nonempty boundary. k is real positive; u is any complex weak H_0^1 solution. Q is real orthogonal, c is real; transformations preserve Delta. Physical field uses real unit d, the original positive k, connected open G, and containment of the entire compact closure of Omega in G. No spectral simplicity, distinct axes, separated representation, growth estimate, Herglotz density or full inverse uniqueness is assumed or concluded.

Critical errors: none. Gaps: none.

## 2. Section 2: smooth and analytic elliptic regularity

For -Delta-k^2 with trace boundary operator, ellipticity and the Dirichlet complementing condition depend on the principal symbol alone. The nonzero tangential frequency decaying solution Ce^{-|xi'|t} has zero trace only if C=0. The analytic ellipsoid defining function has nonzero gradient on the boundary. Resonance obstructs inversion, not a priori regularity of an existing homogeneous solution. Smooth bootstrap starts at H_0^1 with L^2 forcing k^2u, obtains H^2 and iterates. Exact external analytic estimate and definitions remain scheduled for independent reference checking.

Critical errors: none. Gaps: none.

## 3. Section 2: factorial bounds to an actual collar

Fixed-domain Sobolev embedding applied to D^alpha u uses H^{|alpha|+s}, fixed integer s>3/2. Polynomial factors (|alpha|+s)!/|alpha|! can be absorbed into an enlarged exponential constant, giving uniform sup derivative bounds C C_1^{|alpha|+1}|alpha|!. The multinomial identity bounds each Taylor homogeneous part by C(C_1|h|_1)^m. On convex Omega_A the boundary-to-interior segment stays in the closure, so Taylor's remainder tends to zero uniformly in a sufficiently small ball. The convergent boundary series equals u inside, solves L on the full ball by identity, and consistent analytic germs patch on small collar charts. Compact boundary yields a positive common width. This is extension to a neighborhood, not merely analyticity on the interior or arbitrary smooth jets.

Critical errors: none. Gaps: none.

## 4. Section 2: finite dimensionality

Testing the complex weak equation with u and taking the Hermitian pairing gives ||grad u||_2^2=k^2||u||_2^2. Any infinite-dimensional solution space has an L^2 orthonormal sequence (finite-step Gram-Schmidt stays within it). Its H_0^1 norms are bounded. Compact inclusion into L^2 contradicts pairwise distance sqrt(2). No assumption of a simple eigenvalue is used.

Critical errors: none. Gaps: none.

## 5. Section 3: rotation expansion and divergence (3.1)-(3.2)

Expanding each (x_i partial_j-x_j partial_i)^2 gives second derivatives x_i^2 partial_jj+x_j^2 partial_ii-2x_ix_j partial_ij and first derivatives -x_i partial_i-x_j partial_j. Summing in dimension three gives (r^2I-xx^T):Hess-2x.grad. Since sum_i partial_i(r^2 delta_ij-x_i x_j)=2x_j-4x_j=-2x_j, K=div(C grad).

Critical errors: none. Gaps: none.

## 6. Section 3: commutation (3.3)

[Delta,x_i partial_j]=2partial_ij cancels [Delta,x_j partial_i], hence every R_ij commutes with Delta, as does its square. Constant coefficient second derivatives commute with Delta, and k^2 commutes with K. Thus [L,K]=0 exactly.

Critical errors: none. Gaps: none.

## 7. Section 3: normal geometry (3.4)-(3.5)

On F=x^TA^-1x=1, m=|A^-1x|>0 and nu=A^-1x/m. Then x.nu=1/m and Mnu=(A-xx^T)A^-1x/m=0, so Cnu=r^2nu. For tangent v,w, v.D_w nu=v^TA^-1w/m because the normalization correction is parallel to nu. The second fundamental form convention is consistent with the outward sphere.

Critical errors: none. Gaps: none.

## 8. Section 3: zero-trace Hessian and (3.6)

Smooth zero trace gives grad u=q nu, for complex u by componentwise differentiation. A boundary curve with tangent v has normal acceleration -II(v,v); twice differentiating u along it gives Hess u(v,v)=q II(v,v). Polarization gives the bilinear formula. Delta u=0 on the boundary follows from Lu=0 and u=0, hence u_nunu=-q tr_T II. No division by the possibly zero q occurs.

Critical errors: none. Gaps: none.

## 9. Section 3: boundary trace cancellation (3.7)

Writing Ku=M:Hess u+r^2 Delta u-2x.grad u, the Laplacian term vanishes on the boundary. Symmetric M annihilating nu has only tangential components. Thus Ku=q(tr_T(M II)-2x.nu). In a tangent/normal orthonormal basis, tr_T(M II)=tr(MA^-1)/m=(3-x^TA^-1x)/m=2/m. This cancels 2x.nu. Consequently Ku has zero trace, is smooth up to the boundary, belongs to H_0^1, and satisfies LKu=0 by commutation.

Critical errors: none. Gaps: none.

## 10. Section 3: finite-dimensional self-adjoint diagonalization (3.8)-(3.9)

With real symmetric C and zero traces, both integration-by-parts boundary terms vanish, giving <Ku,v>=-integral C grad u.grad conjugate(v)=<u,Kv>. Since K maps the fixed finite-dimensional V_k to itself, the Hermitian spectral theorem yields an orthonormal eigenbasis with real mu. Each u is a finite sum. Positivity or ellipticity of K and simplicity of the Laplacian spectrum are not required.

Critical errors: none. Gaps: none.

## 11. Section 4: collar also satisfies K-mu

The local analytic extension of an eigenvector satisfies (K-mu)u=0 because this analytic expression vanishes on the interior open set. Therefore it satisfies (P-mu)u=0 wherever the collar is defined.

Critical errors: none. Gaps: none.

## 12. Section 4: P and global linear change (4.1)

Subtracting r^2L from K cancels r^2Delta, giving P=(A-xx^T):Hess-2x.grad-k^2r^2. Under x=A^{1/2}y, its second-derivative coefficient becomes I-yy^T and x.grad=y.grad, while r^2=rho^2 omega^TAomega. No assumption of unequal axes enters.

Critical errors: none. Gaps: none.

## 13. Section 4: radial equation and hyperbolicity (4.2)-(4.3)

For y=rho omega, yy^T:Hess=rho^2 partial_rhorho and Delta_y=partial_rhorho+2rho^-1 partial_rho+rho^-2 Delta_S. Thus P=(1-rho^2)(partial_rhorho+2rho^-1 partial_rho)+rho^-2Delta_S-k^2rho^2a. Dividing (P-mu)u=0 by 1-rho^2<0 gives exactly c=1/[rho^2(rho^2-1)]>0 and V=(k^2rho^2a+mu)/(rho^2-1). Principal eigenvalues are 1,1,1-rho^2; constant rho>1 slices are noncharacteristic.

Critical errors: none. Gaps: none.

## 14. Section 4: legitimate Cauchy slice

An open neighborhood of the compact ellipsoid boundary contains the images of [1,1+delta]xS^2 for some delta>0 by uniform continuity and compactness. A fixed rho_0 strictly between 1 and 1+delta supplies smooth two-sided Cauchy data. No Cauchy construction is attempted on the degenerate rho=1 slice.

Critical errors: none. Gaps: none.

## 15. Section 5: Galerkin finite systems

Spherical harmonic projections Pi_N are orthogonal for every spectral H^m norm and commute with Delta_S and Lambda^m. The projected equation is a finite-dimensional linear system with smooth coefficients on the whole compact time interval, so its solution exists on that entire interval for projected data.

Critical errors: none. Gaps: none.

## 16. Section 5: energy cancellation and uniform bound (5.2)

The spectral gradient term is sum_l lambda_l(1+lambda_l)^m |w_l|^2, so E_m is equivalent to ||w_N'||_{H^m}^2+||w_N||_{H^{m+1}}^2 with constants determined by positive min c and max c. Differentiation cancels the Laplacian terms exactly. Remaining terms are -2b||w_N'||^2+c'||(-Delta_S)^{1/2}Lambda^m w_N||^2+2Re<Lambda^m w_N,Lambda^m w_N'>-2Re<Lambda^m Pi_N(Vw_N),Lambda^m w_N'>. Integer-order multiplication by smooth V is H^m bounded, uniformly in time. Cauchy-Schwarz and 2ab<=a^2+b^2 give |E_m'|<=C E_m independent of N, without a sign condition on V.

Critical errors: none. Gaps: none.

## 17. Section 5: all time derivatives

Gronwall works in both time directions since the absolute derivative is bounded and t_0 is on the same compact interval. Smooth projected data bound all initial energies. The equation bounds w_N'' in H^q using uniform bounds on w_N in H^{q+2} and w_N' in H^q. Differentiating the finite system repeatedly and using smooth coefficient derivatives inductively bounds every time derivative in every fixed spatial Sobolev order, independently of N.

Critical errors: none. Gaps: none.

## 18. Section 5: compactness, limiting equation, data

Uniform bounds one order above any requested time and space derivative imply equicontinuity on compact I x S^2 via Sobolev embedding. Arzela-Ascoli and a countable diagonal extraction give convergence in each C^r. In Sobolev norms, Pi_N(Vw_N)-Vw splits into the contracted product difference and the vanishing spectral tail of Vw. Higher uniform norms also control tails uniformly in time. Thus the limit solves the equation and projected data converge to the prescribed smooth data.

Critical errors: none. Gaps: none.

## 19. Section 5: uniqueness, exhaustion, gluing

The same unprojected energy inequality applied to a smooth zero-data difference proves uniqueness on each finite strip. Nested compact strips with lower endpoint in the collar and upper endpoints tending to infinity agree by uniqueness. Matching both Cauchy data with the analytic collar identifies solutions on the overlap. Gluing is smooth at all real points, including rho=1 and the origin, because these are covered by the original smooth solution/collar. Constants need not be bounded as rho tends to infinity.

Critical errors: none. Gaps: none.

## 20. Section 6: exact commutator (6.1)-(6.2)

[L,r^2]f=4x.grad f+6f and [L,K]=0 give [L,P]=-(4E_x+6)L. Applying L to (P-mu)u=0 yields (P-mu-4E_x-6)(Lu)=0. This uses the constructed solution's full smoothness and proves a separate homogeneous evolution equation for the Helmholtz residual.

Critical errors: none. Gaps: none.

## 21. Section 6: residual equation (6.3) and zero data

E_x=rho partial_rho. Dividing by 1-rho^2 produces b_v=2/rho+4rho/(rho^2-1), the same positive c, and V_v=(k^2rho^2a+mu+6)/(rho^2-1). All are smooth and bounded on any compact strip. Since Lu vanishes on an open collar, both v and v_rho vanish at rho_0. Finite-strip uniqueness forces v=0 through every finite rho, so the global extension solves Helmholtz.

Critical errors: none. Gaps: none.

## 22. Section 6: all eigenspace elements

Each of the finitely many K eigenvectors extends; a finite linear combination extends the original arbitrary complex eigenfunction. The zero-dimensional eigenspace and zero solution are covered trivially. There is no unresolved infinite-series convergence or axis limit.

Critical errors: none. Gaps: none.

## 23. Section 6: analyticity, uniqueness, rigid motions

For any smooth Helmholtz solution f, e^{kt}f(x) is harmonic in four real variables because Delta_{x,t}(e^{kt}f)=e^{kt}(Delta_x f+k^2f)=0. Harmonic analyticity applies componentwise for complex f. Real analytic identity on connected R^3 proves uniqueness of two extensions equal on Omega_A. Positive axes are the only matrix restriction; exterior polar coordinates are used only for rho>1. Orthogonal transformations and translations commute with Delta and preserve smoothness and zero trace.

Critical errors: none. Gaps: none.

## 24. Section 7: restriction from whole-solid containment

Compact closure(Omega) contained in open G has a neighborhood contained in G. Interior Helmholtz regularity/analyticity therefore makes U smooth across the whole ellipsoid boundary and throughout its interior. Its zero trace gives U|Omega in H_0^1, and it solves the same Helmholtz equation. Surface-only containment would not justify this step.

Critical errors: none. Gaps: none.

## 25. Section 7: nonzero restriction and exterior identity

If U|Omega=0, analytic continuation on connected G gives U=0 in G; the outgoing scattered field is O(1/r), contradicting the unit modulus incident plane wave at infinity. The extension theorem applies to the nonzero eigenfunction without multiplicity restrictions. E-U solves Helmholtz on connected G and vanishes on Omega, hence E=U throughout G.

Critical errors: none. Gaps: none.

## 26. Section 7: global regular outgoing field

s_0=E-exp(ikd.x) is globally smooth and solves homogeneous Helmholtz since d is a real unit vector and k is the original real wavenumber. It agrees with the outgoing scattered field outside a ball because D is bounded and E=U on G. Thus it has the usual outgoing far-field expansion there.

Critical errors: none. Gaps: none.

## 27. Section 7: flux, far field, Rellich conclusion

Green's identity on a full ball has no inner boundary; the imaginary part of the flux integral is zero because k^2 is real. The outgoing expansion and its radial derivative yield limiting flux k||s_0^infinity||_2^2. k>0 forces zero far field. Pairing the exterior solution with each spherical harmonic gives a radial Helmholtz ODE; outgoingness removes the incoming Hankel coefficient. The outgoing Hankel leading coefficient is nonzero, so zero far field sets every remaining radial coefficient to zero. Completeness on each sphere and analytic continuation imply s_0=0 globally.

Critical errors: none. Gaps: none.

## 28. Section 7: contradiction and exact scope

Then E is the original plane wave, whose modulus is 1 at every real point; smooth extension and zero Dirichlet data give E=0 at each boundary point of the nonempty ellipsoid, a contradiction. No property of D besides the stated field setting, boundedness and connected G is used; its smooth one-sided assumption is sufficient and stronger than needed for this corollary. No connectedness of pairwise common exteriors or equality on hidden components is inferred.

Critical errors: none. Gaps: none.

## 29. Section 8: scope and nonpremise statements

The proof never derives the extension from a catalog, local analyticity alone, the lecture announcement, numerical spheroidal formulas or verifier consensus. Its operative dependencies are the analytic collar, K invariance, finite-dimensional spectral theorem, proved finite-strip evolution, residual equation and outgoing uniqueness. Claims about previous c006/M32 comparisons, author download/read timing and files not supplied here are provenance assertions, not mathematical premises; they are not independently established by this verification. Lecture and DLMF contextual statements will be checked against primary sources. The original full inverse-obstacle alternative is expressly left open.

Critical errors: none. Gaps: none.

## 30. Section 2 reference-dependent checks: final resolution

Both cited primary statements exist and apply with the exact scalar Dirichlet hypotheses; CDN estimate (2.68) retains the lower solution norm and permits resonance. Definitions support factorial control up to the closure and thus the actual collar. No remaining source-dependent mathematical arrow.

Critical errors: none. Gaps: none.

# Reference checks

## R1. Section 2, equation (2.1): Costabel-Dauge-Nicaise Theorem 2.7.1

[Primary source](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). Author PDF dated 8 February 2010; printed/PDF pp. 104-107, estimate (2.68).

Read the complete theorem and its proof. The estimate retains ||u||_{H^1}; it is not an invertibility estimate. For zero data, fixed domain and fixed -Delta-k^2 it gives |u|_{H^m} <= A^{m+1}m!||u||_{H^1}. Lower orders and the full norm follow by summation.

The existing weak Dirichlet solution bootstraps to H^2. Set N=1, Gamma=the full analytic ellipsoid boundary, interior operator -Delta-k^2, zero trace data and no first-order boundary condition. Spectral resonance does not violate any assumption.

Reading coverage: Full text extracted locally using installed Poppler; theorem p.105 and proof pp.106-107 also visually inspected.

Critical errors: none. Gaps: none.

## R2. Section 2: CDN definitions (1.16)-(1.19), 2.2.20, 2.2.31

[Primary source](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). Printed/PDF pp.26-27, 82, 87.

Read all listed definitions. Analyticity here includes uniform bounds up to the closure, not merely interior analyticity. For scalar trace choose N0=1, N1=0, Pi^D=I. The decaying principal solution is Ce^{-|xi'|t}; its trace maps C isomorphically to C.

This verifies the precise boundary class and complementing condition. Sobolev-to-sup factorial bounds support the proof's convergent boundary Taylor series and compact collar patching.

Reading coverage: Full relevant extracted definitions; analytic-class pages26-27 visually inspected.

Critical errors: none. Gaps: none.

## R3. Section 2: Nacinovich-Shlapunov-Tarkhanov Theorem 4.2

[Primary source](https://www.numdam.org/article/ASNSP_1998_4_26_2_207_0.pdf). Printed p.217; PDF page12; theorem and following explanation. Lemma4.4 is the separate nonzero analytic-data variant.

The symbol Delta in this theorem denotes a general determined strongly elliptic operator, not just the standard Laplacian and not a restriction to P*P. The next lemma specializes to P*P. Here choose -Delta_x-k^2, order2 and p=1, so the vanishing requirement is precisely zero trace. This is a local regularity theorem, not solvability of a resonant boundary problem.

The theorem and explanation explicitly give an actual neighborhood and convergent boundary Taylor series. The source attributes its proof to Morrey-Nirenberg. The submitted proof accurately uses CDN as its read primary proof and NST as corroboration, without claiming to have read the 1957 proof.

Reading coverage: Full theorem, explanation and adjacent context extracted and visually inspected on PDF page12.

Critical errors: none. Gaps: none.

## R4. Introduction and Section 8: Khavinson Seattle2019 announcement

[Primary source](https://www.math.ksu.edu/~pietro/Seattle19-Slides/Dima-Khavinson.pdf). PDF page17, handwritten page15.

The slide was independently downloaded and viewed. It displays the Dirichlet eigenvalue problem, asserts the all-eigenfunction ellipsoid result with exponential type, and attributes both unpublished results as described.

Verified only the existence/content of the disclosed announcement. It supplies no premise for the candidate proof, and its stronger growth assertion is not accepted as proved by this audit.

Reading coverage: Rendered original PDF page17 and visually read the entire slide.

Critical errors: none. Gaps: none.

## R5. Section 8: DLMF30.13 scope

[Primary source](https://dlmf.nist.gov/30.13). 30.13(i), (iv), (v), equations30.13.1 and30.13.7-16.

This is a contextual handbook reference, not an imported external-paper theorem. The coordinates are for prolate ellipsoids of revolution. The page also states global regularity for selected separated first-kind factors and gives radial-zero eigenvalue conditions.

The source does not address arbitrary triaxial ellipsoids. The proof correctly does not derive its all-eigenspace result from these formulas or assume separation completeness.

Reading coverage: Primary NIST page read in full in web tool.

Critical errors: none. Gaps: none.
