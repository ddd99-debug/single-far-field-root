# Lead derivation: the remaining full second-order range condition

Phase 002; RH_MODE=RETHLAS_ONLY; author derivation, not independently verified. Original alternatives A and B are UNRESOLVED. The first-order candidate and exact arithmetic source are FIRST_ORDER_PROOF.md and certify_tail_core.py. The reused support's independently derived equations and actual diagnostics are in support_second_order/RESULT.md and HIGH_TAIL_ANALYSIS.md. This file adds the full homogeneous classification, smooth solvability of the paired second-order sectors, and explicit source-density reconstruction. These are conditional only on the displayed finite interval certificate and its analytic tail estimates, not on agreement between authors.

All coordinates here are k=1,d=e_z, with the exact scaling back given in FIRST_ORDER_PROOF.md. Write s=sqrt(1-mu^2), zeta=s e^(i phi), q0=j1(r)zeta, R=a,b, gamma_R=j1'(R). The actual scalar q_R=partial_r q0(R)=gamma_R zeta is distinguished from the incident field q0.

## 1. Exact shell spectrum and the self-phase homogeneous freedom

The condition Im[h_l(b)/h_l(a)]=0 is equivalent to a nonzero radial solution of the degree-l Helmholtz equation vanishing at a,b: the determinant j_l(a)y_l(b)-y_l(a)j_l(b) vanishes. The Wronskian j_l y_l'-j_l' y_l=r^-2, obtained from the radial ODE and the elementary l=0 functions/recurrence, ensures independence.

With u=r times the radial solution, the one-dimensional operator is

    -u''+l(l+1)u/r^2=u, u(a)=u(b)=0.

The function u1=r j1(r) has no zero inside (a,b) and solves this at l=1. The ground-state identity, first for compactly supported test functions and then by the Dirichlet H1 limit, is

    integral (|v'|^2+(2/r^2-1)|v|^2) dr
       =integral u1^2 |(v/u1)'|^2 dr >=0.

Thus the lowest eigenvalue for l=1 is 1, with simple eigenspace span(u1). For l>=2 the quadratic form adds the strictly positive potential [l(l+1)-2]/r^2; it has no eigenvalue 1. For l=0 the Dirichlet eigenvalues are n^2 pi^2/(b-a)^2. The certified brackets give pi<b-a<2pi, so none equals 1. Hence I_l=Im(t_l) vanishes exactly at l=1.

For a homogeneous first-order self-phase (azimuth 1) field, its amplitude is real at each wall. Expanding its inner trace in P_l^1 gives I_l times a real coefficient equal to zero. Therefore this sector is exactly

    Z_lambda=lambda h1(r)/h1(a) zeta, lambda real.

Its velocities are constant on each sphere: xi_a=-lambda/gamma_a, xi_b=-lambda t1/gamma_b, where t1=a^2 gamma_a/(b^2 gamma_b) is real.

## 2. All other smooth homogeneous sectors vanish

A real velocity Fourier order n>=1 couples the field sectors 1-n=-m and 1+n=m+2, m=n-1. Express the lower signed sector in the basis P_l^m exp(-i m phi), using positive m for the associated Legendre convention. There is then no factorial normalization from negative-order Ferrers functions. The wall amplitudes are conjugate, and the lower one must lie in s^(m+2) C-infinity[-1,1], not merely s^m C-infinity. This is exactly the smoothness of the real velocity of order n at the critical poles.

Define K_m(s^m h)=s^(m+2)h''. Every function in s^(m+2) C-infinity has this form, unique modulo span(s^m,s^m mu). We have K_m P_l^m=P_l^(m+2) and the exact same-order connection

    K_m P_l^m=-(l-m)(l-m-1)P_l^m
       +2(m+1) sum_(m<=j<l, l-j even)(2j+1)P_j^m.               (H1)

One direct all-order proof is to differentiate the m=0 polynomial identity after dividing by (-1)^m s^m. The auxiliary identity

    mu d^(m+1)P_l=(l-m)d^mP_l+sum_(j<l,l-j even)(2j+1)d^mP_j

is the m-th derivative of the Legendre identity mu P_l'=lP_l+sum(2j+1)P_j. At each derivative step the diagonal changes from -(l-m)(l-m-1) to -(l-m-1)(l-m-2), and the lower coefficient increases from 2(m+1) to 2(m+2). This establishes (H1) by induction, with vanishing degrees m,m+1 treated as gauge.

The homogeneous parity-tail equation is precisely equation (2) of FIRST_ORDER_PROOF.md with

    c_(j,m)=(j-m)(j-m-1)/[(m+1)(2j+1)], j>=m,

and zero forcing. It has 0<=c_(j,m)<=c_(j,0). For j>=64 its unweighted offdiagonal row norm is at most

    10j epsilon_j+10(j+6)epsilon_(j+2)<40000 epsilon_64<4e-96.

This includes any coupling from a tail row to the core. For each m=0,...,63 the complete directed interval computation in certify_tail_core.py checks every finite pivot for rows m,...,63. It bounds the finite inverse in the factorially weighted norm and then in the unweighted norm using max(w_2,...,w_65)/min(w_2,...,w_65). The actual maximum unweighted preconditioned core/tail perturbation is less than 1e-78. For m>=64 there is no finite core, and the displayed tail bound applies directly. Thus the normalized operator is invertible on bounded parity-tail sequences for every fixed m.

Smooth amplitudes give rapidly decaying fixed-m coefficients, hence bounded parity tails. The homogeneous solution is zero. The two antiderivative gauge degrees produce zero upper amplitude and consequently zero lower physical amplitude; they do not give extra velocities. Fourier decomposition of any smooth real velocity is legitimate and yields this conclusion separately for every n. Together with Section 1, the entire smooth affine family of first-order solutions is W*+Z_lambda, lambda real, where W* is the constructed representative. This uses no finite cutoff on allowable azimuthal orders.

## 3. Exact second-order equations and the one self-phase sequence

Let the boundary graphs and fields have jets

    r_R(t)=R+t v_R+0.5t^2 eta_R+o(t^2),
    U_t=q0+tW+0.5t^2 V+o(t^2),

with v_R,eta_R real and smooth, and incident path q0+t(p-q0). The second field V has zero incident part and must be outgoing. Direct differentiation gives

    V_R+2v_R W_r(R)+eta_R q_R-(2/R)v_R^2 q_R=0.               (C2)

For W*=-q0+A+B exp(2i phi), let f_R=A_R=conjugate(B_R)=s^2 g_R. The -q0 term in W_r can be absorbed into the real acceleration. The resulting forcing H=-2v(A'+B'e^(2i phi)) has only sectors -1,1,3:

    H_-1=2 f A'/(gamma s),
    H_1=2(conjugate(f)A'+fB')/(gamma s),
    H_3=2 conjugate(f)B'/(gamma s).                            (C3)

Set h_R=Im H_(R,1)=sum_(l>=1) h_(R,l)P_l^1. The exact coefficients are

    h_(R,l)=-(2l+1)/[2l(l+1)] integral_-1^1
              (1-mu^2)P_l'(mu) [h_R(mu)/s] dmu.              (C4)

Writing the inner self trace of V as sum (x_l+i h_(a,l))P_l^1, x_l real, outgoing propagation imposes

    I_l x_l=R_l:=h_(b,l)-Re(t_l)h_(a,l).                      (C5)

At l=1 the row vanishes exactly. Indeed Q_R=Im integral(conjugate(f_R)A'_R+f_R B'_R)dmu satisfies b^2 Q_b=a^2 Q_a by the imaginary part of the shell Green identity. Since h_(R,1)=-3Q_R/(2 gamma_R) and t1=a^2gamma_a/(b^2gamma_b), R_1=0. The support gives the same identity for arbitrary homogeneous first-order additions by using integral over the whole sphere of Im(conjugate(W)W_r).

At every l>=2 we therefore have the uniquely forced coefficient x_l=R_l/I_l. Smoothness is equivalent to rapid decay of this complete sequence (with the polynomial associated-Legendre normalization understood). A single enormous coefficient does not contradict smoothness.

The only homogeneous first-order freedom Z_lambda cannot change these higher self rows. Cross terms between Z_lambda (sector 1) and W* (sectors 0,1,2) in the quadratic forcing have sectors 0,2 or a phase-parallel real term. Its square has self-sector amplitude proportional to s, which is degree 1 only. Thus every lambda has exactly the same sequence x_l for l>=2.

## 4. The paired second-order equations are smoothly solvable

This subsection supplies an existence argument, not an inference from finite rows. Let

    C_R=H_(R,3)-conjugate(H_(R,-1))
       =2conjugate(f_R)[B'_R-conjugate(A'_R)]/(gamma_R s).

Choose e=V_(a,3) in s^3 C-infinity. Then the lower trace is z=V_(a,-1)=conjugate(e-C_a), and both complete wall realness conditions are equivalent to

    (T3-conjugate(T1))e=C_b-conjugate(T1)C_a.                  (C6)

Writing e=K_1 G and using (H1) yields the same normalized parity-tail operator already certified in Section 2 for m=1, with forcing obtained by projection of the right side divided by 4(2j+1), followed by differencing and division by its nonzero diagonal.

The forcing belongs to its bounded-sequence space. Here is also the decay argument needed for smooth physical reconstruction. The first-order certificate gives factorial coefficient bounds. For any fixed derivative, dividing off the explicit s^m factors leaves an entire function of mu with bound C(1+|mu|)^p exp(A|mu|) for finite C,p,A. This follows by the explicit Legendre polynomial coefficients and the factorial series, not by presuming analyticity of arbitrary obstacles. Products, angular derivatives, and the fixed-radius outgoing normal derivative preserve some finite exponential-type bound. Therefore C_R/s has such a bound.

Its fixed-order associated-Legendre coefficients decay at most C A_1^j/j! times a polynomial in j. To verify this assertion directly, use a Taylor polynomial of degree j-2 for C_R/s. The Cauchy coefficient estimate on circles of radius proportional to j bounds the uniform Taylor remainder on [-1,1] by C A_2^j/j!. Its projection against P_j' is unchanged by this polynomial, by associated-Legendre orthogonality. The norm factors are polynomial in j. The operator conjugate(T1) only adds fixed exponential and polynomial factors. Differencing and division by a diagonal of modulus at least rho^(j+1)/20 retain a factorial upper bound.

Invertibility in the unweighted bounded-sequence space follows from Section 2. If H is the resulting bounded solution, the individual tail rows give

    |H_(j+2)| <= |normalized forcing_j|
                 +[10j epsilon_j+10(j+6)epsilon_(j+2)]||H||.

The second summand decays faster than a single factorial. Thus H itself has a factorial upper bound with some finite exponential base. This proves smoothness of G,e,z, and convergence of their outgoing fields on r>=a exactly as in Lemma 4 of FIRST_ORDER_PROOF.md. Equation (C6) gives the full outer trace. Moreover e-H_3 lies in s^3 C-infinity, so z-H_-1 does too, by conjugation. This enforces the extra critical-pole jets rather than discarding them.

Consequently the paired sectors supply no additional missing range condition. For lambda!=0 the extra sectors 0,2 obey the same argument with m=0 and entire forcing. The self degree-one row remains the exact flux identity. For lambda=0 no such extra sectors are needed.

Subject to the explicit certificate, the complete second-order boundary/outgoing problem is therefore equivalent to rapid decay of the single exact sequence (R_l/I_l)_(l>=2). If that sequence is rapidly decaying, the self outgoing field and the paired fields reconstruct V. The quotient (V-H)/(gamma zeta) is real and smooth on both full spheres, defining the required real eta after restoring the absorbed terms. If it is not, no member of the entire first-order affine family can extend to these second-order jets along the specified incident path.

## 5. Interior source reproduction and far-field equations are retained

This is a direct calculation to avoid confusing boundary phase compatibility with the full physical source system. Let m_R(t,omega) be the material normal flux times the area Jacobian relative to the fixed radius-R sphere. Its base value is q_R. Denote rho_R=m_R'(0), sigma_R=m_R''(0); these density jets are not the velocity v_R.

For the radial graph above, the area Jacobian satisfies

    J'=2v/R,
    J''=2eta/R+2v^2/R^2+|grad_S v|^2/R^2.

Differentiating the normal and the gradient, using U0=0 and W=-v q on the sphere, gives

    q_normal'=W_r+v U0_rr,
    q_normal''=V_r+2v W_rr+eta U0_rr+v^2 U0_rrr
                   +q |grad_S v|^2/R^2.

The last term includes the normal's second derivative and twice the normal/gradient cross term; retaining only one gives the wrong sign. The radial Helmholtz equation gives U0_rr=-2q/R and

    U0_rrr=6q/R^2-q-Delta_S q/R^2.

Multiplying by J and collecting terms yields

    rho_R=W_r(R),
    sigma_R=V_r(R)+(1+Delta_Gamma)(v_R^2 q_R),                 (S1)

where Delta_Gamma=R^-2 Delta_S. For the second identity use W_rr+2W_r/R=-W-Delta_Gamma W and W=-vq; the product terms combine as Delta_S(v^2q). The eta terms cancel exactly. No actual nonlinear family is assumed by this algebra: these are the density jets dictated by a putative jet solution.

Let Phi(x,y)=e^(i|x-y|)/(4pi|x-y|), S density be its single layer, and D density its derivative in the outward y-normal, all on the radius-R sphere. The first interior reproduction equation is

    S rho+D(vq)=p-q0 throughout the ball.

It follows from S W_r-D W_R=p-q0 for the outgoing-plus-incident W. The second reproduction equation, with zero incident second derivative, is

    S sigma+D(2v rho+eta q)+ integral partial_(n_y)^2 Phi v^2q dS=0
       throughout the ball.                                 (S2)

Indeed, self-adjointness of Delta_Gamma and

    (Delta_Gamma,y+1)Phi+partial_(n_y)^2Phi+(2/R)partial_(n_y)Phi=0

away from x=y reduce the left side, after (S1), to

    S V_r+D[2v W_r+eta q-(2/R)v^2q]=S V_r-D V_R,

which vanishes in the whole ball for an outgoing V. Green's identity for the outgoing field also proves the equalities without requiring it to be regular inside the ball. Thus interior singularities of the reconstructed outgoing field are handled by the representation; an interior regularity assumption has not been inserted.

Outside the sphere the same expression S V_r-D V_R=-V. For either sphere it is the same common outgoing field. Taking its full far field gives the second derivative identity for all observation directions:

    integral e^(-i hatx dot y)
       [sigma-i(hatx dot n)(2v rho+eta q)-(hatx dot n)^2 v^2q]dS,

with the same common normalization. The analogous first expression is integral e^(-i hatx dot y)[rho-i(hatx dot n)vq]dS. Therefore a smooth solution of the remaining self sequence, together with the reconstructed paired fields, would supply BOTH full C2 interior reproduction equations and the complete far-field equality of second derivatives. It would still only give matching jets, not an exact nonlinear path or endpoint.

## 6. Nonlinear tests, failures and admissible repairs

The support's actual Decimal computations show rapidly increasing forced x_l through l=48, stable between cutoffs 64 and 80. These are diagnostics, not a proof of failure: the complete nonlinear omitted tail was not enclosed in those runs. A new bounded support task now attempts a directed-interval enclosure of an individual higher row using the lead's exact first-order tail certificate.

A rigorous necessary class is already visible. The fixed-argument expansions derived from the displayed Bessel series give

    I_l = a(ab)^l/[(2l-1)!!(2l+1)!!] [1+O(1/l)].              (N1)

If x_l is rapidly decreasing, then E(mu)=-sum_(l>=2) R_l P_l'(mu) extends to an entire function of order at most 1/2. Explicit Legendre coefficient bounds and (N1) bound it by a polynomial times sum [C(1+|mu|)]^l/(l!)^2, hence by a polynomial times exp(C sqrt(1+|mu|)). A lower bound showing order greater than 1/2 for this exact E would exclude the second derivative. Such a lower bound is not proved.

The tempting inference from first-order exponential type to nonzero nonlinear type fails. Products with opposite phases can cancel: e^(iLmu)e^(-iLmu)=1, and choosing A'=c f, B'=c conjugate(f), c real, makes the imaginary self forcing identically zero. This is an algebraic hostile test of that inference, not a physical replacement field. Actual Helmholtz Dirichlet-to-Neumann symbols must be retained in a valid lower bound.

Two exact product identities preserve those symbols. Define M=B-conjugate(A) and Z=Im(AB)/s^2. Both vanish on a,b, and

    L0 M=4B/(r^2 s^2),
    h_R=(2s/gamma_R)Im(g_R M'_R)=(2s/gamma_R)Z'_R,

where L0=partial_r^2+2partial_r/r+r^-2 partial_mu[(1-mu^2)partial_mu]+1. They reveal why ordinary positive energy is insufficient: the quantity is an imaginary cross product of variable complex phases. No sign follows from the zero walls.

Scalar reparametrization cannot repair the higher self rows. For q_t=q0+alpha(t)(p-q0), alpha'(0)=1, the second incident part is alpha''(0)(p-q0). Subtract alpha''(0)W from the second field and alpha''(0)v from acceleration. This returns exactly (C2), so the same sequence remains. More generally a second incident derivative in the real span of q0 and p only adds their known first-order response and a phase-parallel q0 mode, leaving the higher self obstruction unchanged. Allowing unrestricted new entire incidence at second order changes the range problem, but no mechanism has been established to remove that additional incidence at a pure-plane endpoint. It is not a completed repair.

## First unproved implication and reproducibility

The first open arrow for this exact physical continuation is:

    the exact nonlinear sequence (R_l/I_l)_(l>=2) is rapidly decreasing,
    or it fails rapid decay along a rigorously controlled infinite subsequence.

Everything after a positive answer would still require a nonlinear existence theorem and continuation to pure p. A negative answer would exclude this dipole-based C2 route only, not the original arbitrary smooth obstacle class. Reproduce the first-order interval bounds with certify_tail_core.py and the finite nonlinear diagnostics with the retained support scripts. The formula derivations above are independently reproducible by the displayed angular identities, radial ODE, and Green identities. Actual native searches for the second shape-density identity yielded no result used as a premise; the complete search output is saved in memory.
