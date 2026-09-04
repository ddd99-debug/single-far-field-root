# Prior-art delta

## Search scope

The targeted comparison covered four narrow interfaces: analytic domain
perturbation of multiple Dirichlet eigenvalues, matrix-valued Hadamard
derivatives, accidental multiple-eigenvalue sets, and shape dependence of
sound-soft exterior scattering.  Sources are used only for the claims
their stated hypotheses support; none is substituted for the explicit
calculations in this record.

## Spectral perturbation sources

1. M. Teytel, [How rare are multiple
   eigenvalues?](https://doi.org/10.1002/%28SICI%291097-0312%28199908%2952%3A8%3C917%3A%3AAID-CPA1%3E3.0.CO%3B2-S),
   Communications on Pure and Applied Mathematics 52 (1999), 917--934.
   Under a strong-Arnold-type transversality hypothesis, it describes the
   codimension of multiple spectra for differentiable self-adjoint
   discrete-spectrum families and includes domain Laplacians.  It does not
   verify that hypothesis for the three toroidal controls, pin a doublet
   to a prescribed \(k^2\), leave a symmetry-breaking tangent, or transport
   a scattering trace margin.  Accordingly, it supports only the context
   rejected as Plan C.

2. P. D. Lamberti and M. Lanza de Cristoforis, [An analyticity result for
   the dependence of multiple eigenvalues and eigenspaces of the Laplace
   operator upon perturbation of the
   domain](https://doi.org/10.1017/S0017089502010157), Glasgow Mathematical
   Journal 44 (2002), 29--43.  Its stated analytic dependence is on the set
   of perturbations that already preserve multiplicity.  Using that result
   to create the multiplicity-preserving set here would be circular.  Our
   fixed-contour projection is analytic in an ambient neighborhood, and
   the exact scalar-matrix locus is instead produced by the explicit IFT.

3. T. Suzuki and T. Tsuchiya, [Hadamard variation of eigenvalues with
   respect to general domain
   perturbations](https://arxiv.org/abs/2309.00273), arXiv:2309.00273
   (2023).  It rigorously characterizes derivatives of multiple
   eigenvalues through associated finite-dimensional eigenvalue problems.
   This supports the legitimacy of a matrix-valued Hadamard reduction, but
   it does not contain the toroidal angular matrix (H.9), its positive
   meridional factor, or the four-parameter exact closure.

4. D. Buoso and P. D. Lamberti, [Eigenvalues of polyharmonic operators on
   variable domains](https://doi.org/10.1051/cocv/2013054), ESAIM: COCV 19
   (2013), 1225--1235.  It establishes analytic dependence of symmetric
   eigenvalue functions and Hadamard-type differentials for a broad
   variable-domain class.  Symmetric functions are useful around a
   multiple cluster, but they do not remove the singularity of a
   discriminant-based IFT at a scalar \(2\times2\) matrix.  The present
   proof instead solves all three matrix entries.

## Scattering shape-dependence sources

5. A. Kirsch, [The domain derivative and two applications in inverse
   scattering theory](https://doi.org/10.1088/0266-5611/9/1/005), Inverse
   Problems 9 (1993), 81--96.  It proves existence and characterization of
   the domain derivative of the far-field pattern for Dirichlet obstacle
   scattering.  Its truncated-domain method is compatible with (C.7), but
   a far-field derivative alone is not the asserted
   \(H^{1/2}\)-continuity of the moving-wall physical Neumann trace.

6. R. Djellouli, C. Farhat, J. Mandel, and P. Vaněk, [Continuous Fréchet
   differentiability with respect to a Lipschitz domain and a stability
   estimate for direct acoustic scattering
   problems](https://doi.org/10.1093/imamat/63.1.51), IMA Journal of
   Applied Mathematics 63 (1999), 51--69.  This gives continuous
   Fréchet differentiability of scattered fields and far fields for
   Lipschitz deformations.  The present proof requires and supplies the
   more specifically instantiated smooth-boundary \(H^2\) solution and
   \(H^{1/2}\) normal-trace dependence.

7. J. Dölz and F. Henríquez, [Parametric Shape Holomorphy of Boundary
   Integral Operators with
   Applications](https://doi.org/10.1137/23M1576451), SIAM Journal on
   Mathematical Analysis 56 (2024), 6731--6767.  It proves parametric
   holomorphy of boundary integral operators and solution maps and treats
   sound-soft Helmholtz scattering as a concrete application.  This is
   strong independent support for analytic scattering dependence on
   parametrized boundaries.  It does not couple that dependence to an
   exact prescribed double Dirichlet shell eigenvalue or to the toroidal
   coefficient-one trace-space margin.

## Load-bearing theorem cards

The seven papers above are comparison context. The following cards are the
complete register of external theorems used in the new MATH-005 proof and
of the imported `UCP-SELF-001` component reused inside the six repairs.
The already owner-accepted predecessor identities are not new theorem
instantiations: they remain frozen at the dependency boundary in
MASTER_DERIVATION.md, without re-proof here. Every analytic-inverse
assertion not listed here is proved by an explicit Neumann series in the
derivation.

### FORM-REP-001

~~~text
PRIMARY_SOURCE = T. Kato, Perturbation Theory for Linear Operators, 2nd ed., Springer, Chapter VI, Section 2.
THEOREM_NUMBER = Chapter VI, Section 2.1, Theorems 2.1 (first representation theorem) and 2.6 (symmetric-form self-adjointness).
EXACT_HYPOTHESES = Theorem 2.1 assumes a densely defined closed sectorial form and produces its unique associated m-sectorial operator. Theorem 2.6 assumes the form is densely defined, symmetric, closed, and bounded below.
EXPLICIT_INSTANTIATION = The Hilbert space is L2(A_epsilon,r dr dz); C_c^\infty is dense; (B.2a)--(B.2b) and weighted norm equivalence prove closedness; the form is symmetric and nonnegative.
EXACT_CONCLUSION_USED = Theorem 2.1 gives the unique associated operator; Theorem 2.6 makes it self-adjoint with the same nonnegative lower bound. Its differential expression and domain are identified separately.
~~~

### DIR-H2-001

~~~text
PRIMARY_SOURCE = L. C. Evans, Partial Differential Equations, 2nd ed., AMS Graduate Studies in Mathematics 19.
THEOREM_NUMBER = Section 6.3.2, Theorem 4 (boundary H2 regularity).
EXACT_HYPOTHESES = The domain is bounded with C2 boundary; the leading coefficients are C1 up to the boundary and uniformly elliptic; lower-order coefficients are bounded; u in H_0^1 is a weak Dirichlet solution Lu=f with f in L2.
EXPLICIT_INSTANTIATION = A_epsilon and every Omega_p are bounded C-infinity domains; r is bounded below by m_epsilon; all coefficients in (B.2c) and (H.1d) are smooth and uniformly elliptic for small p; the operator right side is in L2.
EXACT_CONCLUSION_USED = The weak solution is H2 with a global estimate. Together with direct substitution, this gives the exact H2 intersect H_0^1 domains and the contour H2 resolver bound.
~~~

### COMPACT-001

~~~text
PRIMARY_SOURCE = W. McLean, Strongly Elliptic Systems and Boundary Integral Equations, Cambridge University Press, 2000.
THEOREM_NUMBER = Theorem 3.27(ii).
EXACT_HYPOTHESES = Omega is bounded and open and -infinity<s<t<infinity.
EXPLICIT_INSTANTIATION = Use t=1 and s=0 on A_epsilon, Omega_p, and G_0; restrict to the relevant closed H1 subspaces. Weighted and unweighted meridian L2 norms are equivalent.
EXACT_CONCLUSION_USED = H1 embeds compactly into L2, giving compact Dirichlet resolvents and compactness of J:V->V* in the transparent Fredholm proof.
~~~

### MINMAX-001

~~~text
PRIMARY_SOURCE = M. Reed and B. Simon, Methods of Modern Mathematical Physics IV: Analysis of Operators, Academic Press.
THEOREM_NUMBER = Theorem XIII.1 (quadratic-form min--max principle).
EXACT_HYPOTHESES = A is self-adjoint and bounded below with closed form q; variational levels below the essential spectrum enumerate discrete eigenvalues with multiplicity.
EXPLICIT_INSTANTIATION = Every L_(ell,epsilon) is nonnegative self-adjoint with compact resolvent and common form domain H_0^1(A_epsilon); hence the essential spectrum is empty.
EXACT_CONCLUSION_USED = The same subspaces may be used to derive (B.3b)--(B.3c), angular-potential ordering, and exclusion of every j>=2 sector.
~~~

### PRINCIPAL-001

~~~text
PRIMARY_SOURCE = L. C. Evans, Partial Differential Equations, 2nd ed., AMS Graduate Studies in Mathematics 19.
THEOREM_NUMBER = Section 6.5.2, Theorem 3 (principal eigenvalue for general elliptic operators).
EXACT_HYPOTHESES = U is bounded, connected, and smooth; L=-a^(ij)D_ij+b^iD_i+c has smooth real coefficients; (a^(ij)) is symmetric and uniformly elliptic; c>=0; and the boundary condition is homogeneous Dirichlet.
EXPLICIT_INSTANTIATION = On the fixed connected annulus A take a=I,b=0,c=0. Multiplication by r^(1/2) turns L_ell into -Delta+V_ell on the connected meridian annulus, V_ell=(ell^2-1/4)r^(-2). Choose C>||(V_ell)_-||_infinity and apply the theorem with a=I,b=0,c=V_ell+C>=0; subtracting the scalar shift C changes every eigenvalue by -C but leaves eigenfunctions and eigenspace dimensions unchanged.
EXACT_CONCLUSION_USED = The first eigenvalue is simple and has a strictly positive eigenfunction; in particular lambda_2(A)>lambda_1(A) and every meridian ground eigenspace is one-dimensional.
~~~

### RIESZ-001

~~~text
PRIMARY_SOURCE = T. Kato, Perturbation Theory for Linear Operators, 2nd ed., Springer, Chapter VII, Section 1.
THEOREM_NUMBER = Theorem 1.7 (separated spectrum and analytic spectral subspaces).
EXACT_HYPOTHESES = A holomorphic family of closed operators near the base parameter and a closed contour in the base resolvent separating the base spectrum.
EXPLICIT_INSTANTIATION = Complexify the finite p-parameter in (H.1f); the domain D=H2 intersect H_0^1 is common; gamma encloses only k^2; (H.1g) independently keeps gamma in the resolvent.
EXACT_CONCLUSION_USED = The contour integral is the spectral projection onto the enclosed cluster. Its stronger B(L2,H2) analyticity is derived directly in (H.1g), not attributed to Kato.
~~~

### ANALYTIC-IFT-001

~~~text
PRIMARY_SOURCE = S. G. Krantz and H. R. Parks, A Primer of Real Analytic Functions, 2nd ed., Birkhauser, 2002.
THEOREM_NUMBER = Theorem 2.3.5 (real-analytic implicit-function theorem).
EXACT_HYPOTHESES = F is real analytic near (x_0,y_0), F(x_0,y_0)=0, and the derivative with respect to y is invertible.
EXPLICIT_INSTANTIATION = x=t in R, y=(a_0,a_c,a_s) in R3, and F is the three independent entries of M(t,a)-k^2 I; (H.12) is its invertible y-derivative.
EXACT_CONCLUSION_USED = A unique local real-analytic a(t), with a(0)=0, solves the exact scalar-matrix equation.
~~~

### DLMF-SQUARE-001

~~~text
PRIMARY_SOURCE = F. W. J. Olver et al. (eds.), NIST Digital Library of Mathematical Functions, Section 10.49(iv), https://dlmf.nist.gov/10.49.E17 and https://dlmf.nist.gov/10.49.E18.
THEOREM_NUMBER = Equations 10.49.17--10.49.18.
EXACT_HYPOTHESES = n is a nonnegative integer, z is nonzero, and s_q(n+1/2)=(2q)!(n+q)!/[2^(2q)(q!)^2(n-q)!] for 0<=q<=n.
EXPLICIT_INSTANTIATION = n=ell in N_0 and z=kR>0; every s_q(ell+1/2) is strictly positive.
EXACT_CONCLUSION_USED = |h_ell^(1)(z)|^2 is a finite sum of strictly positive multiples of z^(-2q-2); hence no mode denominator vanishes and differentiation gives Re(lambda_ell)<0, including every low mode.
~~~

### DLMF-WRONSKIAN-001

~~~text
PRIMARY_SOURCE = F. W. J. Olver et al. (eds.), NIST Digital Library of Mathematical Functions, Section 10.50, https://dlmf.nist.gov/10.50.E1.
THEOREM_NUMBER = Equation 10.50.1.
EXACT_HYPOTHESES = n is a nonnegative integer, z is nonzero, and j_n,y_n are spherical Bessel functions in the displayed Wronskian order.
EXPLICIT_INSTANTIATION = n=ell, real z=kR>0, and h_ell^(1)=j_ell+i y_ell.
EXACT_CONCLUSION_USED = Im(lambda_ell)=k/[z^2|h_ell^(1)(z)|^2]>0, which gives the exact outgoing flux sign and triviality of the transparent variational kernel.
~~~

### DLMF-ORDER-001

~~~text
PRIMARY_SOURCE = F. W. J. Olver et al. (eds.), NIST Digital Library of Mathematical Functions, Sections 10.19(i) and 10.51(i), https://dlmf.nist.gov/10.19.E2 and https://dlmf.nist.gov/10.51.E2.
THEOREM_NUMBER = Equations 10.19.2 and 10.51.2.
EXACT_HYPOTHESES = In 10.19.2, nu tends to positive infinity with fixed nonzero z; in 10.51.2, f_n is j_n,y_n,h_n^(1), or h_n^(2), with n>=0.
EXPLICIT_INSTANTIATION = nu=ell+1/2, z=kR>0, h_ell^(1)=(pi/(2z))^(1/2)H_(ell+1/2)^(1), and use the derivative recurrence for h_ell^(1).
EXACT_CONCLUSION_USED = lambda_ell/[-(ell+1)/R] tends to one; after absorbing finitely many modes, |lambda_ell|<=C(1+ell) and Lambda_R:H^s(S_R)->H^(s-1)(S_R) for s=1/2,3/2.
~~~

### DLMF-OUTGOING-001

~~~text
PRIMARY_SOURCE = F. W. J. Olver et al. (eds.), NIST Digital Library of Mathematical Functions, Section 10.52(ii), https://dlmf.nist.gov/10.52.E4.
THEOREM_NUMBER = Equation 10.52.4.
EXACT_HYPOTHESES = The spherical-Hankel order n is a fixed nonnegative integer and z tends to positive infinity on the positive real ray.
EXPLICIT_INSTANTIATION = n=ell and z=kr in every finite spherical truncation. The positive finite-sum identity also gives (r/R)|h_ell^(1)(kr)/h_ell^(1)(kR)|<=1 uniformly in ell and r>=R, providing an ell2 dominator.
EXACT_CONCLUSION_USED = h_ell^(1)(kr) is asymptotic to i^(-ell-1)e^(ikr)/(kr); dominated convergence gives r e^(-ikr)W_phi(r,.) -> W_phi^infinity in L2(S2), and Parseval passes Im<Lambda_R phi,phi>=k||W_phi^infinity||^2 to H^(1/2) data.
~~~

### SPHERE-DTN-001

~~~text
PRIMARY_SOURCE = B. Gräßle and S. A. Sauter, Dirichlet-to-Neumann operator for the Helmholtz problem with general wavenumbers on the n-sphere, arXiv:2503.18837v3 (2026), https://arxiv.org/abs/2503.18837.
THEOREM_NUMBER = Proposition 3.2, Theorem 3.4, equations 4.12--4.13, and Theorem 4.1.
EXACT_HYPOTHESES = Proposition 3.2 and Theorem 3.4 concern the exterior B_R^+ in dimension n>=2, s in C_(>=0) minus {0}, and boundary datum in H^(1/2)(S_R); IC_s^Green is lim_(r->infinity) r^((n-1)/2)(partial_r u+s u)=0 uniformly, and Proposition 3.2 also gives IC_s^strong. Equations 4.12--4.13 and Theorem 4.1 use m in N_0, nu in (1/2)N_0, s in C_(>=0), with the stated (m,nu)!=(0,0) qualifications for the bounds.
EXPLICIT_INSTANTIATION = Take n=3, nu=(n-2)/2=1/2, m=ell, sphere S_R, and s=-ik in C_(>=0) minus {0}, k>0. Then -Delta+s^2=0 is Delta+k^2=0, IC_Green is r(partial_r u-iku)->0, and IC_strong is u=O(r^-1), partial_r u-iku=O(r^-2). The defining modified-Bessel coefficient f_(ell,1/2)^(1)(-ikr), via equation (4.6) and the K-to-Hankel identity used in the paper, is a nonzero r-independent (possibly ell-dependent) constant multiple of h_ell^(1)(kr); its quotient and logarithmic derivative therefore cancel that factor and give exactly (C.6a)--(C.6b). DLMF-SQUARE-001 separately verifies every finite low mode and denominator.
EXACT_CONCLUSION_USED = The modal series defines the outgoing H1_loc exterior solution and the sphere DtN map H^(1/2)->H^(-1/2); its coefficient representation and order-one bounds agree with (C.6a)--(C.6f).
~~~

### LAX-MILGRAM-001

~~~text
PRIMARY_SOURCE = W. McLean, Strongly Elliptic Systems and Boundary Integral Equations, Cambridge University Press, 2000.
THEOREM_NUMBER = Lemma 2.32 (complex Lax--Milgram).
EXACT_HYPOTHESES = V is a complex Hilbert space and A in L(V,V*) satisfies Re<Au,u>>=c||u||_V^2 for some c>0.
EXPLICIT_INSTANTIATION = V={u in H1(G_0):gamma_(Gamma_0)u=0}; B is induced by b=a+(k^2+1)(.,.)_(L2), and (C.7b) gives Re b(u,u)>=||u||_(H1)^2.
EXACT_CONCLUSION_USED = B:V->V* is an isomorphism.
~~~

### FREDHOLM-001

~~~text
PRIMARY_SOURCE = W. McLean, Strongly Elliptic Systems and Boundary Integral Equations, Cambridge University Press, 2000.
THEOREM_NUMBER = Theorem 2.33.
EXACT_HYPOTHESES = A=A_0+K:V->V*, where A_0 is positive and bounded below and K is compact.
EXPLICIT_INSTANTIATION = A_0=B from LAX-MILGRAM-001 and K=-(k^2+1)J, with J compact by COMPACT-001.
EXACT_CONCLUSION_USED = The transparent variational operator A is Fredholm of index zero; the explicit kernel argument following (C.7b) therefore makes it bijective.
~~~

### RELLICH-EXT-001

~~~text
PRIMARY_SOURCE = D. Colton and R. Kress, Inverse Acoustic and Electromagnetic Scattering Theory, 4th ed., Applied Mathematical Sciences 93, Springer, 2019, DOI 10.1007/978-3-030-30351-8.
THEOREM_NUMBER = Theorem 2.13 (Rellich theorem).
EXACT_HYPOTHESES = A radiating solution of (Delta+k^2)u=0 with k>0 in the connected exterior of a bounded obstacle and a vanishing far-field pattern.
EXPLICIT_INSTANTIATION = Glue a transparent variational-kernel element in G_0 to W_phi outside S_R; matching value and +partial_r removes the interface source, while (C.7d) gives zero far field.
EXACT_CONCLUSION_USED = The whole glued field vanishes in the connected physical exterior, so the variational kernel is trivial.
~~~

### FULL-TRACE-001

~~~text
PRIMARY_SOURCE = P. Grisvard, Elliptic Problems in Nonsmooth Domains, Pitman Advanced Publishing Program, 1985.
THEOREM_NUMBER = Theorem 1.5.1.2.
EXACT_HYPOTHESES = Omega is bounded with C^(k,1) boundary, 1<p<infinity, k is an integer >=0, 0<=l<=k, s<=k+1, and s-1/p=l+alpha with 0<alpha<1. The theorem concerns (gamma_0,...,gamma_l):W^(s,p)(Omega)->product_(j=0)^l W^(s-j-1/p,p)(Gamma).
EXPLICIT_INSTANTIATION = First take Omega=G_0, p=2, s=1, k=l=0, alpha=1/2 for the H1 value trace on S_R. Next take Omega=G_0, p=2, s=2, k=1, l=1, alpha=1/2; prescribe value zero on Gamma_0 and S_R, outward normal derivative zero on Gamma_0, and g on S_R. Finally take the fixed smooth shell Omega_0 with the latter indices and restrict the first-derivative trace to Gamma_+^0.
EXACT_CONCLUSION_USED = The full normal-jet trace map is bounded, onto, and has a continuous right inverse. On G_0 its l=0 case gives the bounded H1->H^(1/2)(S_R) trace in (C.7a), while its l=1 case makes (gamma,partial_(n_G)):H2->H^(3/2) x H^(1/2) onto with bounded right inverse, producing E_g. On Omega_0, its first-derivative component is bounded H2->H^(1/2)(Gamma_+^0), supplying the eigentrace map in (C.1c)--(C.1d).
~~~

### INTERIOR-H2-001

~~~text
PRIMARY_SOURCE = W. McLean, Strongly Elliptic Systems and Boundary Integral Equations, Cambridge University Press, 2000.
THEOREM_NUMBER = Theorem 4.16.
EXACT_HYPOTHESES = Omega_1 compactly contained in Omega_2; P is strongly elliptic on Omega_2; r>=0 is an integer; u in H1 and Pu=f in H^r; coefficients are C^(r,1).
EXPLICIT_INSTANTIATION = On balls crossing S_R after trace-and-normal matching, P=-(Delta+k^2), r=0, and the glued distributional right side is L2.
EXACT_CONCLUSION_USED = The glued field, hence its interior restriction, is H2 in a collar crossing S_R.
~~~

### BOUNDARY-H2-001

~~~text
PRIMARY_SOURCE = W. McLean, Strongly Elliptic Systems and Boundary Integral Equations, Cambridge University Press, 2000.
THEOREM_NUMBER = Theorem 4.18(i).
EXACT_HYPOTHESES = Let G_1,G_2 be open subsets of R^d with closure(G_1) contained in G_2, both meeting Gamma=boundary Omega; put Omega_i=G_i intersect Omega and Gamma_2=G_2 intersect Gamma. For an integer r>=0, Gamma_2 is C^(r+1,1), P is strongly elliptic on Omega_2 with coefficients in C^(r,1)(closure Omega_2), u is in H1(Omega_2), f is in H^r(Omega_2), Pu=f, and in part (i) gamma u is in H^(r+3/2)(Gamma_2).
EXPLICIT_INSTANTIATION = Choose nested patches G_1 compactly contained in G_2 around each point of the smooth inner wall Gamma_0; set Omega=G_0, P=-(Delta+k^2), and r=0. Its coefficients are C^(0,1), its principal part is strongly elliptic, the right side is L2, and the zero Dirichlet trace belongs to H^(3/2)(Gamma_2).
EXACT_CONCLUSION_USED = The variational solution is locally H2 up to Gamma_0; a finite cover with INTERIOR-H2-001 yields H2(G_0).
~~~

### OPEN-MAP-001

~~~text
PRIMARY_SOURCE = W. McLean, Strongly Elliptic Systems and Boundary Integral Equations, Cambridge University Press, 2000.
THEOREM_NUMBER = Theorem 2.1 (open mapping theorem).
EXACT_HYPOTHESES = X,Y are Banach spaces and a bounded linear map X->Y is onto; if it is also one-to-one, its inverse is everywhere defined.
EXPLICIT_INSTANTIATION = X={u in H2(G_0):gamma_(Gamma_0)u=0}, Y=L2(G_0) x H^(1/2)(S_R), and mathscr L_0 is the bounded bijection proved in (C.8a)--(C.8b).
EXACT_CONCLUSION_USED = mathscr L_0^(-1) belongs to B(Y,X), which starts the explicit analytic Neumann-series inversion.
~~~

### SOBOLEV-OPS-001

~~~text
PRIMARY_SOURCE = W. McLean, Strongly Elliptic Systems and Boundary Integral Equations, Cambridge University Press, 2000.
THEOREM_NUMBER = Theorems 3.20 and 3.23.
EXACT_HYPOTHESES = In Theorem 3.20, phi belongs to C_c^r(R^d), r is a positive integer, and |s|<=r; multiplication by phi is bounded on H^s(Omega) and tilde-H^s(Omega), with the displayed W^(r,infinity) bound. In Theorem 3.23, kappa:R^d->R^d is bijective, r is a positive integer, every D^alpha kappa and D^alpha kappa^(-1) for |alpha|<=r-1 exists and is uniformly Lipschitz, and 1-r<s<r; composition with kappa is an H^s(R^d) isomorphism.
EXPLICIT_INSTANTIATION = Extend every collar map to a global ambient bijection equal to the identity off a compact collar. For the bulk pullbacks take r=3,s=2; after localization in the fixed finite smooth boundary atlases take r=2,s=1/2. The required derivatives of each map and inverse are uniformly Lipschitz, and cutoffs and all Jacobian, normalized inverse-transpose, and surface-cofactor multipliers have the stated compact support and bounded derivatives. Their finite-parameter analyticity follows separately from their explicit coefficient power series.
EXACT_CONCLUSION_USED = The two theorems supply the bounded multiplication and pullback isomorphisms that preserve the bulk H2/H1 domains and the boundary H^(1/2) spaces. Combined with the explicit locally convergent coefficient series, these operations make the eigentrace and physical normal-trace operator families real analytic into H^(1/2).
~~~

### UCP-IMPORTED-001

~~~text
PRIMARY_SOURCE = rounds/R000/p0_g001/account_B_candidate/G001_UCP_COMPONENT.md.
THEOREM_NUMBER = UCP-SELF-001, supported there by AN-SELF-001 and accepted in G-001--G-004.
EXACT_HYPOTHESES = A connected open set; a complex H1_loc distributional solution of (Delta+k^2)u=0; vanishing on a nonempty open subset.
EXPLICIT_INSTANTIATION = In (B.12), zero Dirichlet and an assumed zero Neumann trace make phi_c's zero extension H1_loc and distributionally Helmholtz across Gamma_+^0. In (B.15), the same construction applies to the physical total field. In (C.2)--(C.4), it applies to a linear combination of shell eigenfunctions across Gamma_+(t).
EXACT_CONCLUSION_USED = In (B.12), the shell eigenfunction would vanish, contradicting normalization and proving C_+>0. In (B.15), the total field would vanish throughout the connected physical exterior, contradicting its coefficient-one plane wave plus outgoing remainder. In (C.2)--(C.4), the eigenfunction vanishes throughout the connected shell, proving trace-column independence. All three invoke the accepted dependency without re-proving G-001--G-004.
~~~

## Exact delta

The targeted primary sources support the individual analytic-perturbation,
finite-dimensional derivative, and scattering-dependence tools.  No source
located in this targeted search subsumes their conjunction here:

\[
\begin{gathered}
\text{fixed \(k^2\) exact multiplicity two}
+\text{ explicit three-control surjectivity}\\
+\text{ a Feshbach-invisible symmetry-breaking tangent}
+\text{ trivial common stabilizer}\\
+\text{ a uniform corrected coefficient-one trace margin}.
\end{gathered}
\]

The new scoped contribution is therefore the explicit synthesis and proof
of that local symmetry-neutral PRE-N2 noncollision family.  This delta is
not a claim of an exhaustive survey and is not a claim that OPEN-18.2 has
been settled for all pairs.
