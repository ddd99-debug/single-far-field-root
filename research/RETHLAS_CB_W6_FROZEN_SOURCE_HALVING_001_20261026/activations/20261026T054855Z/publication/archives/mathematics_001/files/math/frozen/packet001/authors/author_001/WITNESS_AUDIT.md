# W6 frozen-witness audit

Author-only finite package. RH_MODE = RETHLAS_ONLY. History visibility: the task, its bound local source packet, and this author's own workspace memory. No new model, verifier, native registration, Pharos process, or Goal was started. The explicit finite dispatch governs this assignment.

## 1. What is actually frozen

The record freezes an existentially selected physical instance, not a table of evaluated numerical parameters. This is stated explicitly in the original W1 parameter window embedded at W5 SUBMITTED_PROOF.md:3013–3070, especially 3015. The audit searched the bound source packet, not external paths named in its provenance metadata. Hashes and actual reading coverage are in SOURCE_READ_LEDGER.json.

| Object | Recorded construction | Numerical/algebraic witness available? |
|---|---|---|
| k,d,p | Arbitrary prescribed k>0, d in S²; p(x)=exp(ik d·x), coefficient one | Exact symbolic data; no evaluated k,d |
| B0 | Axis d, major radius 32/k, minor radius 8/k; exact torus parametrization | Explicit algebraic geometry in the fixed frame, conditional on k,d |
| q0,W0 | Actual full scattering conormal and its analytic collar continuation | Defined by the complete PDE; no evaluated field |
| theta_* | A phase point selected from a specified nonempty open set, avoiding finitely many antipodal zeros | Existential choice; no chosen coordinate |
| bump and f_N | Real odd two-lobe bump, then a finite symmetric Fourier cutoff satisfying response errors | Existential bump/cutoff; no N or coefficient array |
| delta | One positive gap satisfying the phase, response, collar and geometry predicates below | Existential choice; no numeric value or certified interval locating it |
| L,V0,eta | Complete fields on that same choice; eta>0 follows from the original pairing proof | Exact definitions and bounds; no evaluated Gram entries |
| n | First admissible finite even integer for the retained predicates | An exact selection rule, not an evaluated integer |
| routes, row perturbations, feedback | One finite admissible design with the specified clearances and contractions | Existence and formulas; no coordinate/row realization in the bound packet |
| h | First sufficiently small positive dyadic satisfying the full list | An exact selection rule, not an evaluated exponent |
| six roots | Unique root in the prescribed contraction ball for each point of the fixed path | Implicit exact branch; no evaluated root vector |
| B=B_a | Already executed W1 outer rule, a=(I,V0)_R/(4v0²) | Fixed through the actual I, not a fresh control |
| D_in | The actual retained source material at t0=3/5 after W4 | Fixed by the above instance; no separate mesh/geometry certificate |

Here the W6 notation t0=3/5 is the entrance parameter. AC6's unrelated step-size constant called t0=1/4 is not substituted for it. The field L_delta in AC6 is observed to obtain the vector L used here.

The absence of evaluated choices does not prevent universal deductions from their predicates. It does prevent claiming a numerical test on an instantiated body. No missing choice has been filled in during W6.

## 2. Exact macroscopic predicates

The original physics and norms are AC6:21–104. With e3=d,

    Y0(theta,phi)=((32/k+(8/k)cos theta)cos phi,
                  (32/k+(8/k)cos theta)sin phi,(8/k)sin theta),
    T=diag(-1,-1,1), q0=partial_nu U_B0,
    Y_delta=Y0-delta nu0,
    J_delta=(8/k-delta)(32/k+(8/k-delta)cos theta).

The normal is the material normal into fluid. P_delta,y is a Poisson column per unit physical area, so its integral uses dS, with J_delta only once in the coordinate quadrature.

1. **Phase point** (AC6:311–368): choose theta_* in

       {theta: Im(conj(q0(theta)) q0'(theta)) != 0}

   with q0(theta_*+pi) != 0. For the originally permitted small gaps this implies Im(conj(g_delta(theta_*))g_delta'(theta_*)) != 0 and g_delta(theta_*+pi) != 0. There is no maximization of an observation Gram or half-block margin.

2. **Profile** (AC6:576–612): put y=Y0(theta_*+pi,pi) and

       Z0=-J0(theta_*+pi) q0(y) Obs(P0,y-P0,Ty)/2,
       z0=||Z0||_X>0.

   Choose a disk O about y disjoint from TO with q0 nonzero there, and a nonnegative smooth beta supported in O with integral beta dS0=1. Set f_lob=-J0(beta-beta composed T)/2. The disk is small enough that its response differs from Z0 by at most z0/16 in Y. Choose a real symmetric rectangular Fourier cutoff, keeping only odd phi frequencies, so

       |Sigma| K0 Q0 ||f_N-f_lob||_infinity <= z0/16.

   Freeze f=f_N and every derivative norm F_j. Consequently V0=Obs E0(q0 f) is odd and ||V0-Z0||_Y<=z0/8. This is a response approximation to the odd point-pair field, not an even-energy selector.

3. **Gap** (AC6:614–631, 983–992): choose one delta so that

       ||delta^-1 L^- - Z0||_Y <= z0/8,

   together with the phase predicates, the pre-existing complete inverse/collar and geometric smallness conditions, 4delta<epsilon_available and delta<1/(2k). This yields G=(L^-,V0)_R>=47delta z0²/64>0 (the stated retained bound also uses delta z0²/2). Freeze L,ell,v0,eta,mu=eta/8 and all outer response reserves. No condition on A+/A-, on the sign of the even cross term, on eta<=1/2, or on the later half-block margin is imposed.

4. **Outer neighborhood** (AC6:633–832 and the W1 window): the full pulled outgoing inverse, collar regularity, shape derivatives, scalar conormal factors and physical area factors are fixed before the finite design. They supply finite constants and the original first-step reserve. They do not select an optimal even part of L.

## 3. Exact finite-source and h predicates

AC6:983–1093, AFFC:411–631, 763–1016, and the W1 window at W5:3013–3070 bind these to the same original witness. W4:45–92 and 500–552 binds their uniformity at the already frozen n,h.

The first admissible even n>=max(8,N_affc), s=2pi/n, must satisfy:

- the shifted n by n product quadrature, total real row perturbation at most s^8, required distinct directions and nonzero first/third coordinates;
- the one fixed nonzero horizontal feedback row, its contraction at most 1/4, and exactly n² routes/channels; physical feedback scale s³/k;
- full three-column radiation Gram >=lambda_min(G0)I/2 and 3/4<rho<5/4, linked original-plane load, positive strengths, invertible balancing determinant and contraction at most 1/4, protected source-zero margins;
- s<=1, max(1,C_R)s<=ell eta/32, max(1,C_R)s<=ell/64, S=s²ell<=e_*/8;
- the W1 optical addition (1+eta/16)S<=E_opt.

At that n, all rows, endpoints, directions, disjoint routes, route clearances and supports are frozen. The strength box keeps sigma_w in [1/2,5/2], sigma_+ and sigma_- in [1/2,3/2], and ordinary strengths in their original small interval about one. K_A is the originally bounded real symmetric target box. Its full Gram lower bound g_K>0 and the finite-endpoint separating reserve d_n>0 are retained. The latter compares with the old outer body and is not a second-half lower or upper bound for the changed B.

The first sufficiently small dyadic h=2^-N_h satisfies all of:

    h<h_geo, h max_Kbeta|beta|<=1/2, Delta_G(h)<=g_K/2;
    all full complementary-inverse and six-root thresholds on Kbeta x KA;
    mouths within fixed caps, feedback diameter<(s³/k)/8;
    Eplus(h)<=min(S eta/32,S/64,d_n/4);
    C_Psi E_q,1(h)<=lambda_min r_s/64, E_q,2(h)<=1;
    C_X E_q,1(h)/[min_t|B_t| min(1,s³/k)]
                     <min(j_* r0/32,j_*/32).

The actual radii are ell_p h(1+h beta_p)/k, with the prescribed rounded junctions and smoothing width h²/100 in dimensionless coordinates. All six equations Re Z=t_h² A, t_h=h³exp(-mu_ch/h), hold on the same unique branch |u_h|<=C_Ah³. The path uses beta_p(t)=beta_p(0)+mu_ch^-1 log sigma_p(t); the original two balancing variables x_+(t),x_-(t) and all linked coefficients change as specified, not freely.

These are value, geometry, complement, root and spatial-conormal controls. Their list contains no signed anchored secant estimate in X and no small parameter derivative estimate obtained by differentiating Eplus.

## 4. Status and the consequence of the audit

W4's fixed review accepts its scoped first-half result and applicability binding (fact bd62f7fad5a34b2f). It does not recertify every historical construction. W5's fixed review says accepted=false, verdict=wrong; it provides no partial accepted fact. The old native registration remains BLOCKED. This author's successful local memory calls do not change that status.

The most useful additional consequences of the existing selectors are derived, not assumed, in ACTUAL_COMPARISON.md: the odd-direction cosine is at least 31/32, and the even energy is a strictly positive quadratic with its actual signed cross term retained. Neither quantitatively controls the relative even energy enough to pay a half-block. The second attack therefore follows the complete loaded response, rather than stopping at the unevaluated eta.

No extra restriction such as A+>=3A-, eta<=1/2, a smaller h, or a different f_N can be imposed on this frozen member. Such a restriction would be a future initial-design selection, not W6.
