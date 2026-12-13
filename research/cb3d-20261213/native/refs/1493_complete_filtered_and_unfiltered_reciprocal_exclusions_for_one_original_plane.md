# Finite combinations of spatial translates cannot make a one-plane collision monotone

## Statement

Take any two distinct original CB obstacles \(A,B\), with arbitrary allowed topology and connected own exteriors, at the same \(k>0\). Let \(D=F_B-F_A\). Suppose their full complex far fields agree for the one prescribed unit plane \(e^{ikd\cdot x}\). For distinct real vectors \(b_\ell\) and nonzero coefficients \(c_\ell\) let
\[
       m(\theta)=\sum_{\ell=1}^q c_\ell e^{-ik\theta\cdot b_\ell},
       \quad q\ge1,\qquad T=M_m D,\quad M_mh=m h .
\]
Constant incident-plane translation phases may be absorbed in the coefficients. All measurements and candidate direct problems remain at the original frequency and incidence.

For **every** such finite spatial combination, including a single arbitrary translation, \(\operatorname{Ran}T\) and \(\operatorname{Ran}T^*\) are incomparable in angular \(L^2\). From any positive-area input aperture, ordinary densities can make either response tend to zero while the other tends in global angular \(L^2\) to a nonzero analytic pattern. On every positive-area aperture the numerical range of the compression of \(T\) contains an open disk about zero. Consequently finding even one choice of translations and coefficients whose weighted mismatch has a semidefinite rotated Hermitian part on a positive-area aperture, or admits a uniform bound in one direction by its adjoint response there, excludes a collision for the original plane. The inference uses only equality at that plane as its matching hypothesis.

More generally, let \(m\ne0\) be real analytic and complex valued on the real sphere. If a collision occurs, for each such multiplier that could make a rotated Hermitian part semidefinite on some positive-area aperture, necessarily
\[
                    m(-\theta)\overline{m(\theta)}
                    =\text{a nonzero real constant on }S^2.        \tag{1}
\]
Any two multipliers with this semidefinite property are constant multiples of one another. In fact, for every real-analytic \(m\) violating (1) both separated-response conclusions and the open-disk assertion above hold. Condition (1) is necessary; no sufficiency of (1) is assumed. A constant multiplier is separately excluded. The finite translation sum in the first paragraph satisfies (1) only when it is constant.

## Proof

We recall three ingredients proved in full in the attached reciprocal-response result. Write \(\mathcal W=\mathbb C\delta_d+\mathbb C\delta_{-d}+C^\infty(S^2)dS\). The scattering operators \(S_C=I+i\beta F_C\), \(\beta=k/(8\pi^2)\), are unitary, preserve \(\mathcal W\) with their inverses, and \(D^*=R D R\) for \(Rh(\theta)=\overline{h(-\theta)}\). The spaces
\[
              L=\ker D|_{\mathcal W},\qquad L_*=\ker D^*|_{\mathcal W}
\]
are finite dimensional by restriction of the matched total fields to a bounded comparison chamber. They have equal dimension since \(R L=L_*\). They include \(\delta_d\) in \(L\) and
\[
           h_0=R S_A\delta_d\in L,\qquad
           h_0=\delta_{-d}+\rho\,dS,\quad
           \rho=-i\beta\,\overline{F_A(-\,\cdot\,;d)} .
\]
In particular \(\rho\) is analytic and nonzero on some open patch: the original nonempty hard-wall obstacle cannot have zero scattered field for the nowhere-zero incident plane. Finally the earlier result handles every nonzero constant \(m\).

**An obstruction on the actual matching space.** Suppose \(M_{\bar m}L\subset L_*\). This would in particular be necessary if \(Th=0\Rightarrow T^*h=0\) on these angular measures, because \(T^*=D^*M_{\bar m}\). Since \(R L_*=L\), the antilinear map \(J=R M_{\bar m}\) sends \(L\) into itself. Its square is multiplication by \(w(\theta)=m(-\theta)\overline{m(\theta)}\). Thus all \(w^j h_0\) lie in the same finite-dimensional space. A nonzero scalar polynomial \(P\) annihilates this sequence in the sense \(P(w)h_0=0\). On an open set off the atom with \(\rho\ne0\), this forces \(P(w)=0\). Continuity gives a constant there, and real analyticity on the connected sphere gives constancy everywhere. It cannot be zero: the product of two non-identically-zero real-analytic functions on a connected analytic manifold cannot vanish identically. Also \(w(-\theta)=\overline{w(\theta)}\), so this constant is real. The argument did not assume invertibility of \(M_m\).

If (1) fails, choose \(h\in L\) with \(D^*(\bar m h)\ne0\). Then \(T h=0,\ T^*h\ne0\), with \(T^*h\) an analytic angular output. There is a reverse witness also. If \(m\) has no zeros on the real sphere, \(M_m\) is invertible on \(\mathcal W\) and one has on that space
\[
                  \ker T=L,\qquad \ker T^*=M_{1/\bar m}L_* .
\]
These two subspaces have equal finite dimensions but are unequal by the witness just found. A reverse witness exists in \(\mathcal W\).

If \(m\) has a zero at \(\theta_0\), use finite-order angular distributions supported at this one point. The space \(J_N\) of such point jets of order at most \(N\) has dimension \((N+1)(N+2)/2\). Multiplication by \(\bar m\) sends \(J_N\) into \(J_{N-1}\), by the Leibniz rule and \(\bar m(\theta_0)=0\). Hence its nullity is at least \(N+1\). For any fixed distinct pair the full nullspace of \(D\) on angular distributions has dimension no greater than the finite Dirichlet multiplicity in one nonempty comparison chamber: the same injection used for measures applies because even a finite-order angular distribution gives an entire Helmholtz incident wave with smooth wall traces, and the sphere-distribution Fourier transform is injective. Thus for large \(N\) there is \(\eta\in J_N\) with \(M_{\bar m}\eta=0\) and \(D\eta\ne0\). The analytic function \(D\eta\) cannot be killed by nonzero analytic \(m\). It follows that \(T^*\eta=0,\ T\eta\ne0\). This supplies the reverse witness also at real zeros of the filter.

**Passing to apertures.** Both \(T,T^*\) map \(L^2\) to analytic angular functions, and act on distributions by smooth kernels. A vector orthogonal to \((T,T^*)L^2(I)\) satisfies \(T^*v+Tw=0\) almost everywhere on the positive-area set \(I\), hence globally. This identity pairs with the witnesses just constructed even when they are point derivatives. Thus each pair of witness outputs is in the \(Y\oplus Y\) closure of outputs from \(I\). This gives the two limiting sequences and excludes the range inclusions by the Hilbert-space range theorem. Their nonzero analytic outputs remain nonzero on any positive-area observation aperture.

For fixed \(\alpha\) take \(H=\operatorname{Re}(e^{i\alpha}T)\). The first witness \(h\in L\) is a finite measure with \(Th=0,\ T^*h\ne0\), so \(\langle h,Hh\rangle=0,\ Hh\ne0\). Pair \(h\) with \(Hh\); the two-by-two form has zero first diagonal and nonzero off-diagonal, hence has both signs. Smooth approximation to the measure retains both strict signs. The range \(|H|^{1/2}Y\) is real analytic, which transfers these signs to every positive-area compression as in the attached proof. We record why its analytic estimate still holds for a general real-analytic \(m\). Both \(F_C\) and \(F_C^*\) extend their outputs holomorphically with an \(L^2\)-operator bound on every compact complex angular neighborhood. The multiplier \(m\) and its conjugate on the real sphere extend to a common fixed complex neighborhood of the compact sphere. Therefore \(H\) sends the \(L^2\) unit ball to functions bounded on such a neighborhood, with real spherical harmonic coefficients uniformly \(O(e^{-c l})\) for some \(c>0\). One elementary verification uses the analytic rotation fields \(X_j\) on the sphere, whose squares sum to its Laplacian. Cauchy's estimates on a tube shrinking by size \(C/N\) at each differentiation bound any \(N\)-fold rotation derivative by \((C_1N)^N\) times the tube supremum. Hence \(\|(-\Delta_{S^2})^r Hf\|_2\le (C_2 r)^{2r}\|f\|_2\); dividing by \([l(l+1)]^r\) and taking \(r\) a sufficiently small multiple of \(l\) gives the exponential bound. It also applies to \(|H|=H\operatorname{sgn}H\). The coefficient bound for \(|H|^{1/2}f\) follows by taking its square root as in the attached proof. An exponentially decaying harmonic series extends into a sufficiently small complex neighborhood, by the addition theorem and \(P_l(x)\le(x+\sqrt{x^2-1})^l\) for real \(x\ge1\). Thus \(\overline{|H|^{1/2}L^2(I)}=\overline{\operatorname{Ran}|H|^{1/2}}\). Both strict signs hold on \(I\); convexity of the numerical range gives the disk.

Conversely, suppose an aperture Hermitian part for some nonzero \(m\) is semidefinite. The same analytic density of the half range shows the Hermitian part is semidefinite on all \(Y\). For \(h\in L\) one has \(Th=0\) and \(\langle h,Hh\rangle=0\). A semidefinite smooth-kernel form extends the Cauchy–Schwarz inequality to this measure and every smooth test by approximating the measure in the weak topology with bounded total variation. Thus \(Hh=0\), giving \(T^*h=0\) and \(M_{\bar m}L\subset L_*\). The first argument proves (1). In particular \(m\) is nowhere zero, so equal finite dimension yields \(M_{\bar m}L=L_*\). If \(m_1,m_2\) both have this property, multiplication by \(\bar m_1/\bar m_2\) preserves \(L\). Acting again on \(h_0\), its powers in this finite-dimensional space show the ratio is constant on an open set and hence on the sphere. This proves uniqueness up to scalar of any proposed analytic multiplier making the comparison semidefinite.

Finally consider the stated finite translation array. Its antipodal product is
\[
      m(-\theta)\bar m(\theta)
                =\sum_{\ell,j} c_\ell\bar c_j
                   e^{ik\theta\cdot(b_\ell+b_j)} .
\]
Distinct exponential vectors give linearly independent angular functions on the real sphere at this \(k\): zero far field of the finite collection of distinct point sources would imply all its singularities vanish by Rellich and continuation. If the product is constant, after collecting equal sums only the zero-vector coefficient can survive. Expose the largest and the smallest \(b_\ell\) by a linear functional having distinct values on the list. The extreme sum \(2b_{\rm max}\) has just one pair of contributors and coefficient \(|c_{\rm max}|^2>0\); the same holds for \(2b_{\rm min}\). Both vectors must be zero. Thus the list only contains \(b=0\). That case is the nonzero constant already treated. This completes the assertions.

## Scope

The physical reason the displacement restriction sees a single plane is that time reversal supplies a matching measure with a nonzero smooth angular part. Its whole family of scalar multiples by a nonconstant analytic function cannot fit in the finite comparison-room eigenspace. An arbitrary original pair has no a priori positive comparison after spatial weighting. The results are exclusions applicable when such a property can be established from the candidates.


# Full unweighted reciprocal-response and aperture proof

# A single matched plane forces two-sided reciprocal mismatch on every angular aperture

## Statement

Let \(A\ne B\) be actual three-dimensional smooth sound-soft obstacles in the original CB class, with connected materials, entire smooth one-sided connected walls and connected own exteriors, any topology and possibly bounded common-fluid components. Fix \(k>0\) and a prescribed \(d\in S^2\). On \(Y=L^2(S^2,dS)\) write \(F_C\) for the true FF4 far-field operator, \(S_C=I+i\beta F_C\) for its unitary scattering operator (\(\beta=k/(8\pi^2)\)), and
\[
 D=F_B-F_A,\qquad (Rh)(\theta)=\overline{h(-\theta)}.
\]
Suppose just \(D\delta_d=0\), equality of the complete complex far fields of the unit plane at this one direction. No other incidence is assumed to match. Take \(m\) to be the Dirichlet multiplicity at \(k^2\) in any nonempty bounded component of an own exterior minus the closure of the unbounded common exterior. Such a component exists on at least one side.

1. For some \(1\le j\le m-1\), the finite angular measure \(\psi=S_A^j\delta_d=\delta_d+\text{smooth density}\) satisfies \(D^*\psi=0,\ D\psi\ne0\). Its reversed conjugate satisfies \(D R\psi=0,\ D^*R\psi\ne0\). One can interchange \(A,B\). For \(m=2\), \(j=1\) and \(\psi=\delta_d+i\beta F_A(\cdot;d)\,dS\) uses just the originally measured column.
2. Given **any** input aperture \(I\) of positive surface area, there are ordinary \(L^2\) densities \(h_n\) supported there with \(D^*h_n\to0\) and \(Dh_n\to D\psi\ne0\) in \(L^2(S^2)\). There is a second sequence on the same \(I\) for which \(Dh_n\to0\) and \(D^*h_n\) converges to a nonzero analytic pattern. On any positive-area output aperture a nonzero limiting pattern stays nonzero in restricted norm. Thus neither response can be uniformly bounded by a constant times the other, even with arbitrary positive-area apertures chosen separately. Globally the actual Hilbert-space ranges \(\operatorname{Ran}D\) and \(\operatorname{Ran}D^*\) are incomparable. No uniform bound on the incident powers of these sequences is asserted.
3. On **every** positive-area aperture \(I\), the numerical range of the compression \(D_I=\mathbf1_I D|_{L^2(I)}\) contains an open disk centered at zero. Thus for every real \(\alpha\), the real quadratic form \(\operatorname{Re}(e^{i\alpha}\langle h,Dh\rangle)\) has strictly positive and strictly negative values on \(L^2(I)\). In particular an operator-normal difference, one of the two Hilbert-space range inclusions, or a single semidefinite such form on one positive-area aperture suffices to exclude a distinct pair matching any one prescribed plane. In the range test and the aperture sign test the comparison is a property of the two candidate forward problems.

Conclusions 1–3, with \(\psi=S_A^j\mu\), hold also when the matching incidence is \(\mu=a\delta_d+h\,dS\), \(a\ne0\), \(h\) smooth; the formula involving the uncorrected measured column in the \(m=2\) case is for \(\mu=\delta_d\). This extension specifies one limitation of these necessary conditions for the original problem.

## Proof

We use inner products conjugate-linear in the first slot. The standard acoustic flux identity gives unitary \(S_A,S_B\), and reciprocity gives \(D^*=R D R\), \(S_C^*=R S_C R\). In the FF4 normalization the scattered coefficient is \(F_Ch/(4\pi)\) and the outgoing spherical coefficient of a Herglotz density is \(2\pi h/(ik)\); the flux normalization is precisely \(\beta\) above. These angular kernel identities act on finite measures by duality since \(F_C\) and its adjoint are smoothing.

We give the needed fixed-pair and single-body arguments. Let \(\mathcal N\) denote the complex space of matching finite incident measures. If \(E\) is the unbounded common fluid, actual matching totals coincide on \(E\) by Rellich. After interchanging indices, regular openness of the distinct bodies supplies a ball in one material outside the closure of the other, and hence a nonempty component \(W\) as in the statement. If \(W\) is on side \(C\), the true field \(U_C\) vanishes on \(\partial W\): it vanishes on its own wall, and at a point in \(G_C\cap\partial W\) it vanishes by continuation from \(E\) and the other complete wall. Indeed such a point lies on \(\partial E\), and any connected neighborhood contained in the open common fluid and meeting \(E\) would lie in \(E\). Truncating the real and imaginary parts away from zero gives compactly supported \(H^1\) approximations on \(W\); regularity up to the true smooth wall and the Sobolev chain rule give convergence to the actual restriction in \(H^1_0(W)\). The restriction is a Dirichlet \(k^2\) eigenfunction. If zero, continuation in \(G_C\) makes the whole incident wave outgoing outside a ball; an entire outgoing Helmholtz field is zero by flux and Rellich. Fourier uniqueness on finite angular measures gives zero incidence. Thus \(\dim_{\mathbb C}\mathcal N\le m\) even with hidden common fluid.

For an individual body a wave with one nonzero angular atom and a smooth angular density cannot have identically zero scattering. We recall the underlying complete-wall argument. For
\[
 u(x)=a e^{ikd\cdot x}+\int_{S^2}h(\omega)e^{ik\omega\cdot x}\,dS,\qquad a\ne0 ,
\]
suppose \(u=0\) on the complete boundary of a bounded nonempty open material. Write \(x=b+(s+it)d\), \(b\perp d\) real. As \(t\to-\infty\), the integral divided by the plane factor tends to zero uniformly in \(b,s\): take absolute values inside the integral and use \(e^{kt(1-\omega\cdot d)}\) and dominated convergence. Thus \(u\) has no zeros there. Apply the same argument reflected by holomorphic conjugation \(u^\#(z)=\overline{u(\bar z)}\) to exclude *common* zeros for \(t\to+\infty\). For bounded \(t\) and \(|b+sd|\to\infty\), the smooth angular integrals decay uniformly by the usual sphere Fourier decay, uniformly for the compact family of weighted smooth densities in \(t\). Common zeros above real \(b\) therefore stay in a compact set. Choose a transverse real affine line in \(d^\perp\) passing through the projection of an interior ball. For \(b\) on this line each fiber of common complex longitudinal zeros is finite, since an entire nonidentically-zero \(u(b+\cdot\, d)\) has isolated zeros. The set of real bases supporting common zeros is locally real analytic: around the finitely many common roots use small disjoint disks, Weierstrass preparation in the longitudinal variable, and the holomorphic resultant of the two prepared functions. Both functions are nonidentically zero on each such fiber by the preceding end bounds. Compactness excludes additional roots for nearby real bases. A finite union of the local zero sets is analytic. This projected set is bounded and closed, so it cannot contain an interval (in one real variable, an analytic subset with an interval is the whole connected line). But every longitudinal real line over an interval through the interior ball meets the complete wall. This contradiction proves the one-atom claim.

Let \(S=S_A\), \(F=F_A\) and \(h_0=\mu\) for either allowed matching incidence. The vectors \(h_j=S^j\mu\), \(j=0,1,\ldots\), are complex linearly independent. Otherwise their finite span up to a first dependence contains all subsequent iterates and is \(S\)-invariant. The smooth vector \(F\mu\) would lie in a finite cyclic subspace of the compact normal \(F\) (indeed the nonnegative powers of \(F\) follow from \(S=I+i\beta F\)). It is orthogonal to \(\ker F^*\), by distributional pairing. It is nonzero by the complete-wall argument. The compact normal spectral theorem expresses it as a sum of finitely many nonzero-eigenvalue components, whose eigenvectors are smooth. Dividing those components by the eigenvalues gives a smooth \(g\) with \(F\mu=Fg\), again contradicting the one-atom claim applied to \(\mu-g\,dS\).

The measure \(R S_A\mu=R S_B\mu\) also lies in \(\mathcal N\), since applying either \(S_C\) to it gives \(R\mu\). It has its sole atom at \(-d\), independent of any combination of the \(h_j\), whose singular parts are multiples of \(\delta_d\). Hence \(h_0,\ldots,h_{m-1}\) cannot all belong to \(\mathcal N\). At the first exit \(1\le j\le m-1\), \(h_j=S_A h_{j-1}=S_B h_{j-1}\) and \(D h_j\ne0\). Applying \(S_A^*,S_B^*\) gives \(D^*h_j=0\). Reversal gives the other two claims.

**Limited-aperture illumination.** Consider the bounded map \(h\mapsto (Dh,D^*h)\) from \(L^2(I)\) to \(Y\oplus Y\), using zero extension. A vector \((v,w)\) orthogonal to its range satisfies \(D^*v+Dw=0\) on \(I\) almost everywhere. Both terms are real analytic on the angular sphere; hence their sum vanishes globally by positivity of the aperture measure. Pairing the identity with any finite measure shows that \((D\psi,D^*\psi)\), and likewise the pair from \(R\psi\), lie in the closure of that range. This proves the asserted sequences on the whole output sphere. For an open input aperture one can in addition take smooth densities compactly supported there by ordinary \(L^2\) approximation. A nonzero analytic limiting output cannot vanish on a positive-area subset. A bounded range factorization \(\operatorname{Ran}D^*\subset\operatorname{Ran}D\) would give \(D^*=DC\) with \(C\) bounded by the Douglas range theorem, hence \(\|Dh\|\le\|C\|\|D^*h\|\); the opposite inclusion gives the reversed inequality. The constructed sequences rule out both. A direct proof of the factorization from inclusion takes the unique preimage orthogonal to \(\ker D\) of each \(D^*h\) and applies the closed graph theorem.

**Signs of the Hermitian parts.** For a fixed phase let \(H_\alpha=\operatorname{Re}(e^{i\alpha}D)\). On finite measures its sesquilinear form is well defined using the smooth kernel. With \(u=\psi\),
\[
 \langle u,H_\alpha u\rangle=0,\qquad
 v=H_\alpha u=\tfrac12 e^{i\alpha}D u\ne0,\qquad
 \langle v,H_\alpha u\rangle=\|v\|^2>0 .
\]
The two-by-two Hermitian form on \(u,v\) is indefinite (its determinant is strictly negative). Mollifying the atom in \(u\) preserves that property for sufficiently fine mollification by continuity of the kernel and bounded total variation. Hence \(H_\alpha\) has both signs on \(Y\).

We need the same result on every aperture with the **input and output tested by the same density**. Put \(H=H_\alpha\). Every element of \(\operatorname{Ran}|H|^{1/2}\) is real analytic. Here is a justification that avoids assuming this regularity of an arbitrary abstract square root. For a unit \(h\in Y\), the physical wall conormals for incidence \(h\) have uniformly bounded \(L^1\) norms on both fixed walls by elliptic regularity and the exterior Dirichlet estimate. The measured output of \(D\) is the sum of their signed surface Fourier transforms. In any enclosing ball, the plane expansion and the fixed-argument bound for \(j_l\) give
\[
 |\langle Y_{lm}, D h\rangle|
       \le C(1+l)^c B^l/(2l+1)!! ,
\]
uniformly in \(m,h\), for fixed finite \(B,C,c\). This follows directly from the spherical-harmonic plane coefficient \(4\pi(-i)^l j_l(k|x|)\overline{Y_{lm}(\widehat x)}\) up to conjugation and \(\sup|Y_{lm}|\le \sqrt{(2l+1)/(4\pi)}\). Reciprocity gives the same bound for \(D^*\) since \(R\) preserves the harmonic degree with conjugated orders. It therefore holds for \(H\) and for \( |H|=H\,\operatorname{sgn}H\). Thus \(\||H|^{1/2}Y_{lm}\|^2=\langle Y_{lm},|H|Y_{lm}\rangle\) obeys this bound. The coefficients of each \(|H|^{1/2}g\) consequently decay at least as fast as its square root, uniformly in \(m\). This implies even entire extension to the complex unit quadric: on any compact subset the continued harmonics grow at most exponentially in \(l\), by the complexified addition theorem \(\sum_m|Y_{lm}(\zeta)|^2=(2l+1)P_l(\zeta\cdot\bar\zeta)/(4\pi)\).

If \(g\) is orthogonal to \(|H|^{1/2}L^2(I)\), then \(|H|^{1/2}g\) vanishes almost everywhere on \(I\) and hence globally by this analyticity. Therefore
\[
 \overline{|H|^{1/2}L^2(I)}=\overline{\operatorname{Ran}|H|^{1/2}} .
\]
The sign of the quadratic value is that of \(\langle |H|^{1/2}h,(\operatorname{sgn}H)|H|^{1/2}h\rangle\). By the density just proved, each strict global sign is attained on \(L^2(I)\). This holds for every phase. The numerical range of \(D_I\), using unit vectors, is convex by Toeplitz–Hausdorff. If its closure failed to contain zero in its interior, planar separation would leave some rotated real part semidefinite. A convex subset of the plane contains the interior of its closure when that interior is nonempty. This proves the disk assertion and the aperture sign exclusion. Finally a normal \(D\) satisfies \(\|Dh\|=\|D^*h\|\) identically, already ruled out.

## Scope

The preceding repository argument on the physical commutator \([F_A,F_B]\) established independence of the iterates and that at least one commutator value is nonzero. The new conclusions concern the difference \(F_B-F_A\): incomparability of its two ranges, failure of reciprocal response bounds under arbitrary restricted illuminations, and both signs of every Hermitian part on every common aperture. Matching the prescribed column supplies these restrictions without assuming agreement at any second input. The existence or impossibility of a distinct unrestricted pair at the uncorrected plane remains the original question.
