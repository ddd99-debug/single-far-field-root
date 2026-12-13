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
