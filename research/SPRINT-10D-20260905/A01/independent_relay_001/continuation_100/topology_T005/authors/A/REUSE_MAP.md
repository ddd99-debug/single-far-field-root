# Reconstruction of the C095 inverse and SECTION boundary

AUTHOR A. This reconstructs the analytic dependency chain from the exact staged v003 sources. The task's N/R/J/K shorthand is resolved below by the manuscript's actual labels, rather than assigning undocumented historical label meanings. Complete central.tex, infinite_inverse.tex and analytic_foundations.tex were read; the physical, compact-return, parameter-order and editorial-scope files were also read. Hashes and read scope are in READ_HASHES.json.

The old manuscript remains an internally nonformal reviewed multicomponent candidate. This note is neither a new acceptance of that candidate nor a replay of its finite certificate. New author countertests use the exact seed/forward formulas and separately derived all-mode bounds; they do not require the old compatibility determinant signs or rational finite preconditioner.

## 1. Exact all-mode seed, matrix and infinite inverse

Source: infinite_inverse.tex, an:seed-data through an:controls. The normalized seed is U0=e^{iχ}(φ0+ζφ3P3), ζ=u+i/10, with the exact a,b in the task. The regular/outgoing decomposition follows from φ_l=−iH_l(a)j_l+i j_l(a)H_l. The degree-three resonance is the exact quadratic identity in ab; Wronskians fix the normal factors γ(1+ζP3), B=α+βζP3. The imaginary part vP3 followed by the nonzero constant term excludes their real zeros at the seed. This is not an original-plane field.

The full plane mismatch is f_l=(2l+1)i^l[j_l(b)−E_lj_l(a)]. Outgoing continuation from the inner sphere has every multiplier E_l, not a Dirichlet shell inverse. Let M=P3 multiplication, e_r=ReE, e_i=ImE. Expansion of the actual REAL outer velocity condition gives

    A=αe_i+v(αe_rM−βMe_r)
       +u(αe_iM+βMe_i)+(u²+v²)βMe_iM,
    r(g)=γ^(-1)[α Im g+uβM Im g−vβM Re g].

The two plane forcing columns are f and −if. Multiplication by P3 has only displacements ±1,±3 with the exact rational coefficients printed in the source. They are nonnegative, at most one, have column sum one, and M_(n+3,n)≥5/16. All intermediate degrees in Me_iM are retained. Row zero cancels because αE0=βE3=−b^(-2), e_i vanishes in degrees 0,3, and f0=f3=0.

Normalize shifted row n+3 by D_n=A_(n+3,n)(0) for n<32, and by A_(n+3,n)(u) in the tail. The exact tail proof uses the recurrence

    R_(l+1)=1−x²/[(2l+1)(2l−1)R_l],

the regular entire series and Wronskians. With the frozen finite radial seeds it gives, for l≥32, y_l comparable to −(2l−1)!!x^(−l−1), real transfer ratios in [.096,.105], ReE_l≥.2 Q^(l+1), |E_l|≤6Q^(l+1), and |ImE_l|/ReE_l<10^(−18). Thus

    |D_n|≥vβ ReE_n M_(n+3,n)(1−1.001·10^(−18)).

The normalized matrix has diagonal one, complete tail off-diagonal row sum <.035965<.04, columns n−3 through n+9 only, and backward mass ≤20ρ_n with ρ_n=16·7^(2n+1)/[(2n+1)!!(2n−1)!!]. The full normalized plane forcing is bounded by G_n=20000·70^n/(2n−1)!!. This is an all-tail estimate, including backward coupling; a finite head cannot substitute for it.

The manuscript's explicitly scoped finite-certificate premise is a rational preconditioner R on the first 32 columns, including every head-to-tail column through 40, with P=diag(R,I),

    ||I−P B||_(∞→∞)<.288140, ||P||<5.623,

uniformly on u∈[.08,.09]. Therefore the infinite inverse has bound 5.623/(1−.288140) and is the full Neumann series Σ(I−PB)^jP. At u=0 the stated pair is .035965 and 1.591. Invertibility of the finite head of PB ensures P itself is invertible, so this is two-sided. These decimal rational bounds come from the old directed certificate specification, not from a new run by this author. Exact source/JSON bytes of that old certificate were not executed here, and no old verdict is invoked as a premise.

High-row solutions define the exact remaining two coordinates C_(rj)=(Ah^(j)−r^(j))_r, r=1,2. The old endpoint determinant signs use complete residuals of vectors supported through 200, checked through row203 and with analytic tail G204; they are not finite-mode determinant signs. They are relevant to the OLD local winding conclusion only and are not used in AUTHOR A's new countertests.

For compatible parameters the tail inequality H_n≤G_n+20ρ_n||h||∞+.04H_n gives factorial coefficient decay and entire inner velocity. The outer quotient h_b=−F/B is entire because B#F=BF# holds as an entire identity and B,B# have no common zero. Hence zeros of B cancel with full multiplicity. This exact compatible-seed argument must not be replaced by pointwise real-axis division or by a new-basepoint assertion.

## 2. Hilbert completion and the real controls

Source: an:hilbert-inverse, an:controls. In P_l coefficients the actual Hilbert weight is e^{σn}(n+1)^(−1/4), since p*=1/4 in the orthonormal Y_l0 basis. Conjugating the matrix by this weight makes forward exponential shifts no larger than one; backward shifts cost at most e^{3σ} but have superfactorially small coefficients. On a sufficiently late tail the absolute row sum is <.1 and column sum <1.2; Schur gives norm <sqrt(.12)<1/2. Solve this Hilbert tail with the already determined finite head. Positive σ embeds the Hilbert solution into bounded sequences, where uniqueness identifies it with the actual l-infinity solution. Thus the proof establishes Hilbert surjectivity and boundedness, not just a formal transfer of an l-infinity inverse.

Since |D_n| is comparable to Q^(n+1), division of shifted row n+3 changes angular width by exactly log(1/Q). The seed isomorphism is

    (h,d1,d2) ↦ P_(≥1)(Ah−d1P1−d2P2),
    A_σ^(1/4)×R² → P_(≥1)A_(σ+log(1/Q))^(1/4).

The REAL coefficient controls are the specific complex regular fields

    Q_j=e^{iχ}γζ j_j(r)P_j/[αv(j_j(b)−E_jj_j(a))], j=1,2.

Their scalar forcing is exactly P_j, and compatibility columns are −e_j. Nonzero denominators follow from the explicit degree-one and degree-two radial determinants (or the finite certificate), not an arbitrary choice of two complex controls. The original u,χ variation keeps v=.1 and keeps these source fields bounded on every fixed complex compact. Letting v→0 does not preserve that bound, as the new main proof shows.

## 3. Actual-source and forward exterior foundations

Source: analytic_foundations.tex, an:radial-asymptotics, an:cfie, an:source, an:trial, an:variational. The radial entire series proves the uniform fixed-compact asymptotics of j_l,y_l,H_l'/H_l. The finite Hankel polynomial proves convergence and radiation of the complete exterior series, including all fixed derivatives outside a larger sphere.

For radial graphs near a sphere, the combined field T_r=1/2+K_r−iV_r has weakly singular kernel differences bounded by Cε/|θ−ω|. Removing a diagonal strip gives an operator-norm approximation by holomorphic kernels; Schur estimates give norm smallness. At the sphere the eigenvalue i a²H_l(a)[j_l'(a)−ij_l(a)] is nonzero and tends to1/2. The actual inverse therefore follows by a Neumann series. Real parameters give the full outgoing exterior solution by jumps, radiation, flux and exterior uniqueness. No complex obstacle is called physical.

Complex rotations of the ACTUAL density give outgoing coefficient decay

    |c_l|≤C M(l+1)^4(Ae^(−η))^l/(2l+1)!!,

where 0<η<L is a fixed ellipse margin and M bounds the actual entire input on a larger complex ball. This continues the same field to |x|>Ae^(−η), including poles. It does not authorize continuation to an excluded inner annulus boundary with one uniform parameter. The radial trial map uses invariant Joukowski coordinates and canceled pole singularities. Its two full first velocities are represented by a complete Laurent series; no finite Fourier cutoff appears.

The exterior conormal uses a fixed truncated annulus, an actual pulled-back volume form and the WHOLE spherical outgoing DtN at its enclosing sphere. Its multipliers are kH_l'(kR)/H_l(kR), with positive imaginary part. Fredholm/coercive comparison, the full radiation identity and radial ODE uniqueness prove the inverse. The conormal is defined in the reference surface measure and equals actual area density times the physical DtN. This normalization is essential later.

## 4. Exact-width K transfer and its denominators

Source: an:meridian-factors, an:gauge, an:propagation. For one real-symmetric holomorphic meridian map Φ and r=e^s,

    M=[Φ(w+)−Φ(w−)]/(w+−w−), J=Φ'(w+)Φ'(w−),
    Z=[Φ(w+)+Φ(w−)]/2, X_r=(rMθ1,rMθ2,Z).

The regular gauge y=e^(s/2)sqrt(M)u gives

    y_ss−(N+1/2)²y+[k²e^(2s)J+K]y=0,
    K=(J/M²−1)/[4(1−μ²)].

At the poles K=−r² Schwarzian(Φ)/6, so the apparent denominator is removable; sqrt(M),Φ' and the normal factors nevertheless require their stated complex nonzero margins. The true exterior outer condition is

    y_s=[1/2+M_s/(2M)+M1^(−1/2)Λ_X M1^(−1/2)]y.

Both multiplier order and actual area normalization are retained. The Green kernels from the radial Wronskians are bounded by C(l+1)^(-1)e^{−(l+1/2)|s−s'|}, with boundary lift D_l bounded by Ce^{−(l+1/2)(s−s0)}. In the norm sup_s||y(s)||_(σ+s−s0,1/4), the forward weight cancels the radial decay EXACTLY; it does not give two extra derivatives. The reverse propagation is decaying. The full equation

    y=Dg−G(V_Φy)+Z[(B_Φ−B0)y(0)]

has perturbation norm Cε<1/2. The complete solution glued to the actual exterior has matching physical Cauchy traces and no surface source. It gives

    K_(Φ,Q)=Q^(−N)M1^(1/2)E_(Φ,Q)Q^(−1/2)MQ^(−1/2)

as an isomorphism on A_σ^(1/4), within the stated small forward geometry neighborhood. Its spherical diagonal Q^(−l−1/2)H_l(kb)/H_l(kbQ) tends to Q^(1/2); finitely many low values have a positive minimum on the compact modulus/radial set. The complex disk for Q must avoid their Hankel zeros. This is a forward transfer isomorphism, not the REAL wall inverse.

## 5. Correct rotation orders, normal factors and real J projection

Source: an:rotation, an:leibniz, an:normal-bounds, an:real-inverse; editorial_scope.tex. The exact rotation norm is P_l(cosh2τ) comparable to e^{2τl}/sqrt(l+1). The conormal bound at polynomial orders r=0,4 is

    Λ_X−Λ_b:A_τ^(r+1/4)→A_τ^(r−3/4), norm≤C_r ε.

The proof differentiates A(z)f_z with the FULL Leibniz sum Σ binomial(r,j)(∂^(r−j)A)(∂^j f_z). Input derivatives are indispensable. Finite rotated derivatives in a twelve-derivative annular geometry norm control operator derivatives H^(1/2)→H^(−1/2); they do not give the false stronger undifferentiated-input signature. Fixed pole disks and finite derivative bounds control the terminal widths without a shrinking spare margin.

Running the Green construction at orders 1/4 and 1/4+4, then taking one radial derivative, controls actual c_a at width σ and c_b at width H=σ+log(1/Q), both at order1/4+3. Multipliers are bounded and close to the seed. Define

    Rf=(ζf#−barζ f)/(ζ−barζ), Sf=(f−f#)/(ζ−barζ),
    b_R=R c_b, b_S=S c_b,
    J_b f=Sf−(b_S/b_R)Rf.

The critical denominator is b_R on the WHOLE complex ellipse, close to the constant α≠0. Individual c_a,c_b zeros are never divided out. This proof is local in the actual input and geometry and cannot be reset by renaming a new basepoint. Fixing v=.1 also keeps ζ−barζ away from zero.

For A_*=(vα/γ)J_b E(c_a·), G_j=(vα/γ)J_bF_j, the real map P_(≥1)(A_*h−Σd_jG_j) is a small bounded perturbation of the full seed Hilbert isomorphism. Its variable target is identified by D_n(Q)=(Q/Qbar)^(n+1)D_n(u), not by falsely comparing Q^n and Qbar^n in one unchanged exponential norm. The normalized spherical multiplier derivative is ∂_Qlog[Q^(−l)H_l(b)/H_l(bQ)]=1/Q+O(1/l); finite low values are uniformly nonzero. All source controls and normal multipliers must remain close in the correct spaces for the Neumann argument.

## 6. Complete correction, flux, conformal realization and losses

Source: an:projected-correction through an:complex-Q. Solve the real projected equation, then set

    h_b=−R[F+Σd_jF_j−E(c_a h_a)]/b_R.

The full linearized residual is ζc_* for a real constant. The actual shell flux after the nonlinear update bounds c_* by its full quadratic remainder because the scalar integral at the seed is −4πb²vα≠0. This is used AFTER the projected equations and actual update, never as a replacement for the full field. It degenerates if v→0.

The two normal velocities are realized by ONE meridian increment. With g_b=h_b/sqrt(J1), g_a=h_a/(Qsqrt(JQ)), real even Fourier coefficients B_n,A_n give

    dQ=Q(A0−B0), f0=B0,
    f_n=2(B_n−Q^n A_n)/(1−Q^(2n)),
    f_(−n)=2(Q^n A_n−Q^(2n)B_n)/(1−Q^(2n)),
    Ξ=wΦ'f.

The denominator lower bound is 1−Q_max²; it is not uniform as Q→1. The analytic width H must exceed log(1/Q)+σ_*; Q→0 destroys that margin at fixed H. The exact normal identities include the moving inner modulus. Real translation Ξ=1 is admitted and no centering constraint occurs.

For e=||F||_(H,1/4), strip estimates cost δ^(−j−2), Fourier reconstruction costs δ^(−3), and twelve Cauchy derivatives cost twelve further powers:

    ||Ξ||_(12,H−3δ)≤Cδ^(−15)e,
    |dQ|+|d|≤Ce,
    tangential residual ≤Cδ^(−10)e².

The complex parameter disk has radius proportional to δ/B_* where B_*≤Cδ^(−15)e. For e≤cδ^16 it contains the full unit update. Cauchy coefficient estimates give a second-order cost δ^(−32)e²; after all transports and the flux constant the conservative full estimate is

    e_new≤Cδ^(−40)e² at width H−8δ.

Constants depend on the fixed twelve-derivative neighborhood, actual forward inverse, compact positive width and Q intervals, b_R and flux separation, finite controls and the central complex source compact. They are not geometry-independent constants. Individual small estimates do not establish a global path budget.

## 7. SECTION iteration and its exact radius

Source: an:local-input-bounds, an:iteration, an:loop-proof; central.tex. X_L is the real Banach space of complex regular coefficients Σa_lψ_l with norm Σ|a_l|L^l. It bounds all required source derivatives on fixed complex balls with 3M<L. Conversely a bounded holomorphic regular input on a larger ball controls X_(2L); the tail is ≤2^(−N−1)||g||_(2L). No division by a real Bessel zero or evaluation at infinity is involved.

Fix widths, compact modulus interval and geometry neighborhood FIRST, then choose L for every rotated central embedding. Start the physical iteration at the round walls with e0≤C||g−q0||_L. At every step compute the actual outgoing inner field, solve the FULL real projected map, realize the full Laurent correction and add the two REAL finite source controls. λ and Q_j(λ) stay fixed during this individual Newton iteration.

Let δ_n=δ0·2^(−n−1), H_(n+1)=H_n−8δ_n. With A_*=Cδ0^(−40)2^80 and w_n=A_*2^(40n)e_n, one gets w_(n+1)≤w_n². If A_*e0<1/2,

    e_n≤A_*^(-1)2^(−40n)(A_*e0)^(2^n).

Therefore Σδ_n^(−15)e_n and Σe_n converge. Initial smallness makes their sums fit inside the geometry, source, modulus and complex-denominator margins and closes e_n≤cδ_n^16 at every step. H∞=H0−8δ0 must remain >max_I log(1/Q)+σ_*. The limit has actual analytic embedded ball-like walls, positive separation and the complete inner/outer zero traces. Actual forward inverses give outgoing convergence and fixed-enclosing-sphere Cauchy continuity. Uniform convergence of the selected iteration gives a CONTINUOUS section for the full input ball, not arbitrary global differentiable selections of its roots.

For g=(1−t)q0+tp the first correction is tC(u)(cosχ,sinχ)+O(t²); every later control is O(t²). The fixed certificate's opposite signs give boundary windings at sufficiently small t. No source-radius bound or shape/inverse bound is proved up to t=1. Our exact lower tail distance and phase countertests address concrete attempts to extend that neighborhood; they do not invalidate this local construction.

## 8. Why the physical return is a different topology

Source: physical_realization.tex, compact_return.tex, parameter_order.tex. The old proof fixes a finite number of genuine separated coaxial solid tori with positive tube radii, then one large FINITE separation R. It uses their complete interacting axisymmetric scattering operator to approximate qλ−p on a central complex compact, and a physical outgoing feedback bounded by C(M+|c|)/R. Only the true outgoing w and finite regular controls are evaluated remotely, never arbitrary local g.

The common map T(v,λ) has bounded X_(2L) image and norm≤ρ/2. The coefficient loops have a positive boundary margin. One joint finite-dimensional homotopy avoids BOTH portions of the product boundary; its degree is outer winding minus inner winding=−2. The complete coefficient tail makes the roots precompact and yields v=T(v,λ), c=0. The final actual field p+w+S_C[p+w] vanishes on all old and new walls in both own exteriors.

The resulting materials are A∪C and B∪C. They are multicomponent and contain solid-torus components. Neither this physical input realization nor compact degree is a topology-preserving CB/SC return. Joining components changes the physical boundary/source domain and can invoke old shared-wall obstructions. No such connector is used by this author, and no torus-operator proof is imported into the new analytic countertests.

## 9. Reuse and first unsupported extension

The exact seed, complete outgoing propagation, source-space algebra and bounded local forward perturbations are reused within their stated scope. The old real inverse, control winding and SECTION are local results with their exact finite-certificate and analytic hypotheses. The all-mode phase-loss proof, early-plane perturbation test, source-center asymptotic and physical centering range check are new role derivations in separate files, with historical provenance explicitly stated.

No claim is made that this role independently certified every old finite datum or rebuilt its separated-torus machinery. No newly found carrying error in the corrected C095 local chain is asserted. The first unsupported extension is controlled actual centered real range and geometry/width cost outside that fixed neighborhood. An arbitrary source/basepoint reset, a frozen cokernel dimension, or a symmetry quotient alone does not supply it.
