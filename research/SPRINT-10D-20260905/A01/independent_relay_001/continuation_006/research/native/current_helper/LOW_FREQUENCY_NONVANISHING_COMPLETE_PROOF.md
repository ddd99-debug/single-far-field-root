# Small physical obstacles: backflow without any total-field zero or phase period

RH_MODE=RETHLAS_ONLY. Complete author-side candidate, not a verifier verdict. All old candidates and sources remain preserved. The only frequency variation below is an auxiliary proof parameter; the last theorem returns exactly to the originally prescribed k,d and coefficient-one plane by explicit scaling and rotation.

## Dependency boundary

We use the following standard foundational tools with their ordinary exact meanings: the three-dimensional Sobolev inequality ||u||_6<=C||grad u||_2 for compactly supported smooth u; the trace/right-inverse theorem for H^1 on a smooth surface; Lax–Milgram for bounded coercive forms on a Hilbert space; the Schur kernel test; density of smooth functions in surface Sobolev spaces; the distributional identity -Delta(1/(4 pi |x|))=delta_0; Weyl's lemma and the harmonic mean-value property; and the strong minimum principle for nonnegative superharmonic functions. The surface trace theorem is specified and reduced to its flat Fourier calculation below. We also use the actual smooth exterior sound-soft scattering solution and its uniqueness as specified by the original problem. No low-frequency inverse, radiation-bound theorem, single-layer invertibility theorem, or layer-jump formula is imported without proof.

The searched Colton MSRI survey was inspected after parent authorization. Its cited single-layer inverses do not prove the exact low-frequency operator norm needed here, so that survey is not a carrying premise. The static inverse and the uniform frequency perturbation are proved directly below. No other searched paper theorem is imported.

Fix a nonempty bounded smooth obstacle D in R^3 with connected exterior G, write Gamma=partial D, and fix 0<alpha only if needed for interpreting classical smoothness; all operator estimates below use Sobolev spaces and do not need a Holder-space inverse. The parameter in this proof is the real wavenumber kappa>=0. All constants may depend on D, but not on the unit direction d or on sufficiently small kappa.

# lemma lem:static_energy_inverse

## statement

The Newton single-layer trace

    V_0:H^{-1/2}(Gamma)->H^{1/2}(Gamma),
    V_0 sigma = trace_Gamma S_0 sigma,
    S_0 sigma(x)=<sigma(y), 1/(4 pi |x-y|)>,       x notin Gamma,

is a bounded isomorphism. Its inverse norm is finite. The potential is understood by distributional duality off Gamma and by its homogeneous H^1 representative for the trace.

## proof

Let Hdot^1(R^3) be the completion of C_c^infinity in the norm ||grad u||_2. The Sobolev inequality identifies it with a subspace of L^6. If N is a fixed bounded neighborhood of Gamma, Holder's inequality gives ||u||_{L^2(N)}<=C_N||u||_6, so local H^1 norms are bounded by the homogeneous norm.

The trace map gamma:Hdot^1(R^3)->H^{1/2}(Gamma) is bounded and has a bounded right inverse E with compactly supported range. Here is the precise standard trace input. On a compact smooth surface, restriction from H^1 of a fixed tubular neighborhood is bounded onto H^{1/2}; a bounded extension of any H^{1/2} surface value can be chosen in that neighborhood and cut off in a larger bounded neighborhood. For the flat version, Fourier transform in the tangential variables and Cauchy–Schwarz in the normal Fourier variable bound the trace by the H^1 norm. A right inverse is given by the multiplier exp(-|t|sqrt(1+|xi|^2)) times the boundary Fourier transform, whose H^1 norm is bounded by the H^{1/2} norm by direct integration in t. Smooth flattening charts, a finite partition of unity and cutoffs give the stated compact-surface version. The preceding local H^1 estimate then gives bounded gamma on Hdot^1; the compactly supported extension lies in Hdot^1 with its claimed norm.

For sigma in X=H^{-1/2}(Gamma), Lax–Milgram on Hdot^1 gives a unique W_sigma such that

    integral grad W_sigma dot conjugate(grad v)
       = <sigma, conjugate(gamma v)>             for every v in Hdot^1.

Thus ||grad W_sigma||_2<=C||sigma||_X. Conversely, apply this identity with v=E f and take the supremum over ||f||_{H^{1/2}}<=1 to obtain

    ||sigma||_X<=C_E ||grad W_sigma||_2.                         (L1)

Set V sigma=gamma W_sigma. The identity with v=W_sigma and polarization show that V is bounded, self-adjoint and coercive in the dual pairing:

    <sigma, conjugate(V sigma)>=||grad W_sigma||_2^2
                                 >=C_E^{-2}||sigma||_X^2.        (L2)

Lax–Milgram on X, whose dual is H^{1/2}(Gamma), proves that V:X->H^{1/2}(Gamma) is onto and has a bounded inverse; coercivity gives injectivity.

It remains to identify V with the claimed layer, rather than silently replacing the operator. For smooth sigma, the Newton potential S_0 sigma is bounded near Gamma, because the kernel |x-y|^{-1} is uniformly integrable over a compact smooth two-dimensional surface, and is O(|x|^{-1}) at infinity. Thus S_0 sigma belongs to L^6(R^3). Distributional differentiation of the fundamental solution gives -Delta S_0 sigma=sigma delta_Gamma. The defining variational identity gives the identical distributional equation for W_sigma. Their difference is an entire distributionally harmonic L^6 function. Weyl's lemma makes it smooth, and the mean-value inequality gives, for every x and arbitrarily large R,

    |W_sigma(x)-S_0 sigma(x)|
       <= |B_R|^{-1/6} ||W_sigma-S_0 sigma||_6 ->0.

Hence the two potentials agree. For general sigma in X, approximate by smooth densities. The variational solutions converge in Hdot^1 and locally in L^6. Off Gamma, the Newton kernel and each fixed derivative are smooth functions of y, so the duality potentials converge smoothly on compact sets separated from Gamma. This identifies W_sigma=S_0 sigma off Gamma and proves the asserted trace interpretation. No jump formula is used. QED.

# lemma lem:uniform_low_frequency_perturbation

## statement

For small real kappa>=0, define

    Phi_kappa(x,y)=exp(i kappa |x-y|)/(4 pi |x-y|),
    V_kappa sigma=trace_Gamma S_kappa sigma,
    S_kappa sigma(x)=<sigma(y),Phi_kappa(x,y)>.

Then

    ||V_kappa-V_0||_{H^{-1/2}->H^{1/2}}<=C kappa.                 (L3)

The trace is well defined through H^1_loc potentials on either side of Gamma. Consequently V_kappa is invertible for 0<=kappa<kappa_1, for some kappa_1>0, and ||V_kappa^{-1}||<=2||V_0^{-1}|| on this interval after decreasing kappa_1.

## proof

For 0<=kappa<=1 and x,y on a fixed bounded neighborhood of Gamma, put r=|x-y| and

    K_kappa(x,y)=Phi_kappa(x,y)-Phi_0(x,y)
               =i kappa/(4 pi)+R_kappa(x,y).

The exact Taylor remainder and radial differentiation give

    |R_kappa|<=C kappa^2 r,
    |D R_kappa|<=C kappa^2,
    |D^2 R_kappa|<=C kappa^2/r,                 x!=y.            (L4)

One way to verify all three is to write

    R_kappa=-(kappa^2 r)/(4 pi) integral_0^1 (1-s) exp(i s kappa r) ds.

Its radial first and second derivatives have bounds C kappa^2 and C kappa^2 respectively on a fixed bounded r interval; the Cartesian second derivative additionally has the usual radial-first-derivative/r term. Tangential derivatives along Gamma obey the same estimates, with bounded curvature terms multiplying lower derivatives.

On a compact smooth surface,

    sup_{x in Gamma} integral_Gamma |x-y|^{-1} dS_y < infinity,

and the same estimate holds with x,y interchanged. Local graph charts reduce the near-diagonal integral to integral_0^a r^{-1} r dr; the remaining compact separated portion is harmless. Thus the kernel and its first tangential derivatives and mixed x,y derivatives through order two in (L4) satisfy the Schur bounds needed for L^2 operators, with total bound C kappa (the constant i kappa term only affects order zero).

To record the negative-order domain carefully, every sigma in H^{-1}(Gamma) can be written

    sigma=f_0+div_Gamma F,
    ||f_0||_2+||F||_2<=C||sigma||_{H^{-1}}.                     (L5)

Indeed solve (I-Delta_Gamma)v=sigma weakly in H^1(Gamma), put f_0=v and F=-grad_Gamma v, and use Lax–Milgram on this compact surface. Integration by parts in y writes the K_kappa potential as its kernel acting on f_0 minus its y gradient acting on F. The Schur estimates for these kernels and their first x derivatives give

    ||K_kappa sigma||_{H^1(Gamma)}<=C kappa||sigma||_{H^{-1}(Gamma)}.

The continuous embeddings H^{-1/2} into H^{-1} and H^1 into H^{1/2} give (L3).

We also justify the trace of the off-surface potential. For (L5), the order-zero potential kernels are bounded on each bounded spatial set. Their spatial gradients involve at worst C kappa^2/|x-y|. This is a bounded operator from L^2(Gamma) to L^2 of a fixed bounded volume by the two-space Schur test: both sup_x integral_Gamma |x-y|^{-1} dS_y and sup_y integral_volume |x-y|^{-1} dx are finite. Therefore K_kappa:H^{-1}(Gamma)->H^1_loc(R^3) is bounded. Approximate sigma by smooth densities. For those densities the trace of the remainder potential is its surface integral by direct continuity. Passing to the H^1_loc potential limit and the H^1(Gamma) surface-operator limit identifies their traces in H^{1/2}. Adding S_0 from the preceding lemma proves the claimed definition of V_kappa.

Finally factor V_kappa=V_0(I+V_0^{-1}(V_kappa-V_0)). Choose kappa_1<=1 so that C||V_0^{-1}||kappa_1<1/2. The convergent Neumann series gives invertibility and the stated uniform inverse bound. QED.

# lemma lem:uniform_physical_far_bound

## statement

For every d in S^2 and 0<kappa<kappa_1, the physical scattered field satisfies

    |u_kappa^s(x)|<=C_far/|x|               for |x|>=2R_D+1,    (L6)

where D is contained in B_{R_D}, and C_far is independent of kappa and d on this interval.

## proof

The boundary traces of p_kappa,d=exp(i kappa x dot d) are uniformly bounded in H^{1/2}(Gamma), as follows already from their uniformly bounded H^1(Gamma) norm for kappa<=1. Set

    sigma_kappa,d=-V_kappa^{-1}(p_kappa,d|Gamma).

The preceding inverse estimate gives ||sigma_kappa,d||_{H^{-1/2}}<=M uniformly. The potential S_kappa sigma has the required negative incident trace, solves Helmholtz off Gamma, and is outgoing. To check the last assertion even for these distributional densities, expand the outgoing kernel at infinity with its y derivatives on compact Gamma: its leading term is exp(i kappa |x|)/(4 pi |x|) exp(-i kappa xhat dot y), with differentiated remainder O(|x|^{-2}). Pairing with the fixed-order boundary distribution proves the far-field expansion and Sommerfeld condition. The smooth Dirichlet datum and elliptic boundary regularity give the ordinary smooth exterior solution. Physical exterior uniqueness identifies it with u_kappa^s.

For |x|>=2R_D+1 and y in Gamma, |x-y|>=|x|/2. The kernel and its first y tangential derivatives are bounded by C/|x| uniformly for 0<=kappa<=1, since

    |Phi_kappa|=1/(4 pi |x-y|),
    |grad_y Phi_kappa|<=(kappa/|x-y|+|x-y|^{-2})/(4 pi).

Thus ||Phi_kappa(x,.)||_{H^{1/2}(Gamma)}<=C/|x|, using its H^1 norm as an upper bound. Sobolev duality with the uniformly bounded density gives (L6). QED.

# lemma lem:global_nonvanishing_and_phase

## statement

There is kappa_*(D)>0 such that for all 0<kappa<kappa_*(D) and every d in S^2, the actual total field U_kappa,d is nowhere zero in G and has a smooth globally single-valued real phase. No simple-connectivity assumption on G is needed.

## proof

Choose a fixed R>2R_D+1 with C_far/R<1/4 and set L=R+1. Decrease the frequency bound so that kappa<kappa_1 and kappa L<1/4. On |x|>=R, the far bound yields |u_kappa^s|<1/4, so |U_kappa,d|>3/4 there.

On the sphere |x|=L,

    Re U_kappa,d>=cos(kappa x dot d)-|u_kappa^s|
                  >=1-(1/4)^2/2-1/4=23/32>0.                  (L7)

Let Omega=B_L\closure(D) and v=Re U_kappa,d. It solves (Delta+kappa^2)v=0 in Omega, has zero trace on Gamma and strictly positive trace on partial B_L. Its negative part v_-=max(-v,0) belongs to H_0^1(Omega). Testing the weak equation by v_- gives

    integral_Omega |grad v_-|^2=kappa^2 integral_Omega v_-^2.   (L8)

Extend v_- by zero to the enclosing cube (-L,L)^3. The elementary one-dimensional estimate |f(t)|^2<=2L integral_{-L}^L |f'(s)|^2, integrated once more in t and then in the other two coordinates, gives

    integral_Omega v_-^2<=4L^2 integral_Omega |grad v_-|^2.

Because 4kappa^2 L^2<1, (L8) forces v_-=0. Hence v>=0. Now Delta v=-kappa^2 v<=0. If v vanished at an interior point, the strong minimum principle would make it zero in an open set. Real analytic continuation in connected G would make v identically zero there, contradicting (L7). Therefore v>0 throughout Omega. This proves nonvanishing in B_L\closure(D); the far modulus bound covers the rest of G. The argument required no small-frequency C^1 convergence or Hopf-derivative limit.

For the global phase, on G intersect B_L define theta_in=Arg U with the principal argument on the right half-plane. On |x|>R define

    w(x)=exp(-i kappa x dot d)u_kappa^s(x),
    theta_out=kappa x dot d+Arg(1+w(x)).

Since |w|<1/4, 1+w stays in the right half-plane, and these formulas are smooth and exponentiate to U/|U|. On the overlap R<|x|<L,

    |theta_out|<1/4+arctan(1/3)<7/12<pi/2.

Both theta_out and theta_in lie in (-pi/2,pi/2) there and have the same exponential, so they agree exactly. They therefore patch to a smooth real phase on all of G. QED.

# theorem thm:fixed_plane_backflow_without_zeros_or_phase_periods

## statement

For every originally prescribed k>0 and d in S^2, some sufficiently small rotated scaled copy D_{a,d} of the explicit cup in CUP_BACKFLOW_COMPLETE_PROOF.md is an admissible bounded one-sided smooth obstacle with connected exterior whose actual coefficient-one total field for exp(ik x dot d):

1. is nowhere zero in its entire exterior;
2. has a global smooth real phase, and hence zero phase period on every closed exterior loop;
3. has strictly positive and strictly negative incident-direction current inside every correspondingly scaled open mouth slab.

Thus exact physical backflow does not imply either a total-field zero, a bounded complex nonzero component, or a nonzero phase period.

## proof

Let D be the cup with r<4, -sqrt(16-r^2)<z<sqrt(16-r^2)-6eta(r^2), with the explicit smooth eta from the cup proof. That proof gives admissibility and the exact all-frequency backflow by zero aperture flux. For clarity, the carrying local geometry is that the cylinder r<2,-3<z<t has side and bottom inside material, while r<1,0<z<1 lies in the fluid. Its zero-extended physical current is continuous and distributionally divergence free, because U=0 on the whole material boundary. Consequently the current's z-component has zero integral on each aperture disk. A single sign on an open mouth slab would force current zero on an open fluid set, and analyticity on connected G would contradict j_z->kappa at infinity. Both signs therefore occur in every such slab for every kappa>0.

Choose any 0<kappa<kappa_*(D) from the preceding lemma and put a=kappa/k. Choose R_d in SO(3) with R_d e_3=d. Define

    D_{a,d}=a R_d D,
    U_{a,d}(x)=U_{kappa,e_3}(R_d^{-1}x/a).

The incident term becomes exp(i kappa (R_d^{-1}x/a) dot e_3)=exp(ik x dot d), with coefficient exactly one. Scaling of the Laplacian gives (Delta_x+k^2)U_{a,d}=0. The complete Dirichlet trace is zero on the scaled rotated boundary. The outgoing asymptotic exp(i kappa r_y)/r_y becomes a exp(ik r_x)/r_x; equivalently the Sommerfeld residual transforms by a^{-1}. Thus the scattered part remains outgoing at the required k. Exterior uniqueness identifies this formula with the actual prescribed physical solution.

Nonvanishing and the global phase transfer by composition. The current transforms as

    j_{a,d}(x)=a^{-1}R_d j_{kappa,e_3}(R_d^{-1}x/a),

so its dot product with d has precisely the signs of a^{-1}j_{kappa,e_3} dot e_3. The cup's exact backflow therefore persists. Since the entire exterior is connected, unbounded, and nonzero, its complex nonzero set has exactly that one component and no bounded component. The global phase makes every closed-loop phase period zero. QED.

## Scope and reproducibility

The cup geometry and all-frequency backflow proof are supplied completely in CUP_BACKFLOW_COMPLETE_PROOF.md; an end-to-end verifier packet must include that complete file as well as this one. The general low-frequency lemmas above prove their own layer inversion, perturbation and global bound. They are not claimed on the basis of a cited survey statement. The frequency threshold is existential but mathematically specified by finite fixed operator/geometry constants and strict inequalities; no floating or sampled assertion enters.

The first remaining original-goal arrow is unchanged: exclusion of ambiguity-producing bounded complex nonzero components with nonzero phase period for arbitrary unscaled admissible physical scatterers. This theorem proves that backflow alone is insufficient to enforce that topology. It does not claim unrestricted inverse uniqueness or produce distinct equal-far-field obstacles.
