# Actual focal-density test on J034/v1

AUTHOR_RESEARCH, not a review or CB result. This follows M's steering to test actual continuation/inverse-density hypotheses. M001_COMPLETE_RADIAL_PHASE_SCREEN and M002_FOCAL_TYPE_HYPOTHESIS_TO_TEST were read FULL after M explicitly shared them. No other current author work was read. Notation is that of INTERFACE_001; c=2, t1=5/4, t2=3 throughout.

## Concrete conclusions and remaining boundary

For the ACTUAL residual of this pair, both weighted adjoint normals A_j=M_j a_j have entire continuation and exact exponential type c in the two imaginary directions. Their inverse finite-Fourier densities are nonzero and extend to entire functions. Thus the sphere's order-at-most-one-half bound is false for these actual adjoint numerators, not merely for a one-mode example.

The actual correction E_j=Q_j^*-Q_j(-z), Q_j=M_j q_j, also has an entire continuation and a finite-Fourier representation by an analytic focal-interval density. Its nonvanishing or exact endpoint orders are not needed for the assertion here.

The actual Q_j has an entire continuation, but its inverse finite-Fourier coefficients grow exponentially. In particular Q_j is NOT the Fourier transform of an L2 density, or of any finite-order distribution, supported on the focal interval [-c,c]. This does not refute M's larger-support possibility: a distribution on a strictly larger interval could have just such coefficients. A global real-axis polynomial bound and the exact larger support of Q_j are NOT established here. Applying a real-support convolution theorem to Q_j at that point would be the first unsupported substitution. No positive a(h), useful efficiency, nonlinear budget, or stationary-pair exclusion is claimed.

## 1. Finite Fourier normalization, with no black-box spheroidal asymptotic

Define K_c f(z)=int_-1^1 exp(i c z u) f(u)du. For every regular angular eigenfunction S_n,

    K_c S_n(z)=kappa_n S_n(z),
    kappa_n=I_n(1)/S_n(1), kappa_n!=0,
    conjugate(kappa_n)=epsilon_n kappa_n.                    (1)

To reconstruct (1), project the entire plane as in the full T025 proof: I_n solves the radial equation and is regular at xi=1. The angular equation continued across xi=1 is that same radial equation, with S_n(1)!=0. Hence I_n=kappa_n S_n there; the analytic left side continues S_n to the entire plane. If kappa_n=0, I_n is identically zero, contradicting its nonzero incoming coefficient -S_n(-1)/(i c). Conjugation and parity give the last equality. In particular

    |S_n(z)| <= sqrt(2) exp(c |Im z|)/|kappa_n|.             (2)

These statements are derived with integral_-1^1 |S_n|^2=1, not DLMF's other normalization.

Let B_n be the logarithmic coefficient H_n(xi)=B_n log(xi-1)+O(1). The full T025 Wronskian proof gives B_n!=0. Direct comparison of the Wronskian at 1 and infinity gives

    kappa_n B_n=-epsilon_n.                               (3)

Indeed P(I_n H_n'-I_n' H_n)=-2 epsilon_n S_n(1), whereas its value at 1 is 2 kappa_n S_n(1) B_n. This also checks the source sign.

For each fixed t>1 the earlier fixed-body DtN bound and regular radial estimate imply

    |1/(kappa_n H_n(t))| <= C_t (1+n)^2 exp(C_t n).         (4)

For clarity, no large-degree special-function formula is used: I_n=kappa_n S_n and the exact Q identity give

    Q_tn/kappa_n=S_n'(t)-S_n(t) H_n'(t)/H_n(t),             (5)
    Q_tn=2 epsilon_n S_n(1)/(P(t) H_n(t)).

The regular solution S_n(t)/S_n(1) and its derivative are at most C(1+n)exp(Cn), and |H_n'/H_n|<=C(1+n) is the fixed-body DtN estimate reconstructed in T025 Section4. Divide (5) by 2 epsilon_n S_n(1)/P(t) to obtain (4). Thus the potentially tiny kappa_n is explicitly paid.

## 2. Actual focal source, not an arbitrary testing density

The full T025 Sections4–5 and endpoint supplement reconstruct the own-exterior identity

    s_j(y)=int_-c^c rho_j(t) exp(i|y-t e3|)/|y-t e3| dt,
    rho_j(c u)=sum_n d_jn S_n(u),
    d_jn=B_n I_n(tj)/H_n(tj),
    |d_jn|<=C_L exp(-L n) for every L>0.                   (6)

This statement uses the exact whole-wall outgoing solution and is not an assigned interior load. All n occur. The proof obtains the arbitrary-exponential bound by choosing a fixed comparison point X before n, comparing the regular radial equation with a Legendre polynomial, and then using the physical DtN estimate and Wronskian; the logarithmic line-source limit, including both endpoints, identifies the wall trace. Those complete arguments were read; the old injectivity verdict is not a premise.

Put d_n=d_1n-d_2n. With the present project far-field convention, (6) and (1) give

    R_n=4 pi c epsilon_n kappa_n d_n,
    g_n=conjugate(R_n)=4 pi c kappa_n conjugate(d_n).        (7)

In particular no independent source coefficients were introduced. R is nonzero for this actual pair: if it vanished, the common explicit radial solution would have zero traces at t1 and t2. Choose n with lambda_n>c^2 t2^2. Its shell integral of P|v'|^2+(lambda_n-c^2 xi^2)|v|^2 forces v=0, incompatible with its fixed nonzero incoming plane coefficient. This is only a reconstructed old confocal fact used to identify a nonzero source; it is not a new route or conclusion.

## 3. The actual adjoint inverse density exists and is analytic

Let A_j(z)=M_j a_j=sum_n A_jn S_n(z). The complete reciprocity/plane transform already gives A_jn=4 pi g_n/[P(tj)H_n(tj)]. Define

    beta_jn = A_jn/kappa_n
             =16 pi^2 c conjugate(d_n)/[P(tj)H_n(tj)],
    b_j(u)=sum_n beta_jn S_n(u).                           (8)

Equation (4) and (6) show that sum |beta_jn/kappa_n| is finite, with any fixed polynomial n weights. By (2), the series for b_j converges normally on every complex compact set, and

    |b_j(z)| <= C_j exp(c |Im z|).

Thus b_j is entire, not merely a formal sequence or a distribution. On [-1,1] it is L2 and analytic through both endpoints. Interchanging the normally convergent series in the finite integral yields

    A_j(z)=int_-1^1 exp(i c z u)b_j(u)du.                  (9)

One can instead first establish (9) on the real interval in L2 using completeness and then continue the entire right side. This avoids assuming normal convergence of the original A_j series before its coefficient weights have been proved.

b_j is nonzero because R!=0, kappa_n!=0 and H_n(tj)!=0 for every n. A nonzero entire function cannot vanish to infinite order at either endpoint. Let r_- be the finite vanishing order of b_j at -1. Taylor expansion at -1, with an exponentially negligible complementary interval, proves directly

    A_j(i tau)=exp(c tau) b_j^(r_-)(-1)/(c tau)^(r_-+1)
                  [1+O(tau^-1)]  as tau->+infinity.        (10)

At +1 the corresponding formula for A_j(-i tau) has coefficient (-1)^r_+ b_j^(r_+)(1). The factorial from the Taylor coefficient cancels the Laplace moment factorial. The global upper bound in (9) is C exp(c |Im z|). Therefore BOTH imaginary indicators equal c and the entire order is exactly 1. This is an actual-R disproof of the attempted old order-1/2 substitution on J034/v1. It is not a disproof of nonstationarity or of a possible useful shape direction.

## 4. The actual outgoing correction has a focal analytic density

Since S_n is real and has parity epsilon_n, the correction coefficient is

    E_jn=conjugate(Q_jn)-epsilon_n Q_jn
         =(2 i c epsilon_n/P(tj)) I_n(tj)/|H_n(tj)|^2.

Using I_n=kappa_n S_n, put

    e_jn=E_jn/kappa_n
        =(2 i c epsilon_n/P(tj)) S_n(tj)/|H_n(tj)|^2.       (11)

The coefficient series e_j(u)=sum e_jn S_n(u) is entire. To check the division required by (2), bound

    |e_jn/kappa_n|
       <= C |S_n(tj)| |1/(kappa_n H_n(tj))| |1/H_n(tj)|.

Here |S_n(tj)| grows at most exponentially with a polynomial factor; (4) has that same bound; and 1/H_n(tj) decays faster than every exponential. The last fact follows, without an asymptotic guess, from Q=I'-I H'/H and the same comparison argument used in T025: I and I' decay faster than every exponential at fixed t, uniformly on a fixed compact t interval, while H'/H has a polynomial bound. Since S_n(1) has a polynomial lower bound (indeed the elementary bound below suffices for all large n), solve Q=2 epsilon S_n(1)/(P H). Thus sum |e_jn/kappa_n|<infinity, normally on every complex compact after (2).

Consequently

    E_j(z)=int_-1^1 exp(i c z u)e_j(u)du,                 (12)

with e_j entire. In particular E_j is of exponential type at most c and has polynomial decay on the real axis from integration by parts. Neither exact type nor a signed endpoint coefficient is asserted for E_j without establishing its nonzero density.

## 5. Q_j is entire, but its focal inverse fails

First, actual entire continuation of Q_j follows from its inverse-radial coefficient decay and the exponential-in-n bound for S_n on each fixed complex compact. The latter may be reconstructed without dividing by kappa_n: solve the analytic angular ODE along finitely many fixed complex paths avoiding +/-1 from a fixed interior interval. Polynomial real interior Cauchy data and the rescaled first-order system (S,S'/(1+n)) give C_K(1+n)^p exp(C_K n). Near +/-1 use a small fixed circular contour avoiding the singular point; each S_n is entire by (1), so the maximum modulus principle controls its interior. This covers each prescribed compact set. The arbitrary-exponential decay of 1/H then gives normal convergence of Q_j. This proves continuation, not a global exponential-type or real-axis growth estimate.

Now reconstruct a sign-strengthened fixed-body DtN estimate. For the actual outgoing Dirichlet map Lambda on any fixed smooth wall, its quadratic form satisfies

    Re <Lambda f,f> <= -c0 ||f||_H^{1/2}^2+C0 ||f||_L2^2. (13)

Here is the needed proof at the standard trace/compactness level of the full T025 forward construction. Truncate at a fixed sphere and denote the bounded outgoing solution map by P_f. Green's identity gives the inner-wall pairing as -||grad u||^2+||u||^2 plus the bounded outer DtN pairing. The trace inequality bounds ||f||_H^{1/2}^2 by C(||grad u||^2+||u||^2). The maps f->u in volume L2 and f->outer trace in H^{1/2} are compact from the inner H^{1/2} space: Rellich for the former, interior regularity in a collar separated from the inner wall for the latter. For either compact map K and every epsilon>0,

    ||Kf||^2 <= epsilon ||f||_H^{1/2}^2+C_epsilon ||f||_L2^2.

To see this, a contradicting H^{1/2}-normalized sequence would tend to zero in boundary L2, converge weakly to zero in H^{1/2}, and hence converge strongly to zero under K. Inserting these inequalities and absorbing a sufficiently small epsilon proves (13). No unknown real shape inverse or numerical coercivity constant is used.

Take f=S_n on the prolate wall. Smooth parametrization and metric norm equivalence give ||f||_H^{1/2}^2>=c(1+n), ||f||_L2^2<=C. The exact pairing is 2 pi c P(t) H_n'(t)/H_n(t). Thus

    Re[H_n'(t)/H_n(t)] <= -c_t n+C_t.                    (14)

For all sufficiently large n, the regular radial solution S_n(t)>0 and S_n'(t)>0. We also need a lower bound at the endpoint, not an assumed asymptotic. For lambda_n>c^2, set p=1-u^2, w=lambda_n-c^2 u^2 and

    J(u)=S_n(u)^2+[p/w] S_n'(u)^2.

The angular ODE gives J'(u)=2u[lambda_n+c^2-2c^2u^2] S_n'(u)^2/w^2>=0 on [0,1]. Its endpoint value is S_n(1)^2. Parity and L2 normalization imply S_n(1)>=1/sqrt(2).

For m=floor(n/2) and sufficiently large n, lambda_n-c^2 t^2>=m(m+1). Positive-kernel radial Volterra comparison therefore gives

    S_n(t)>=S_n(1) P_m(t)
           >=[1/(3 sqrt(2))](t+(1/2)sqrt(t^2-1))^floor(n/2).

Combining this with (5),(14) yields, for some positive constants depending on the fixed wall,

    Re[Q_tn/kappa_n] >= c_t n exp(gamma_t n), gamma_t>0.   (15)

This is an actual coefficient statement, including the original incoming plane; it is not a one-mode replacement source. If Q_t were K_c b with b in L2(-1,1), its angular coefficients would be kappa_n b_n, contradicting (15). More generally, a distribution of finite order supported on [-1,1] has pairings with S_n bounded polynomially in n, since every fixed C^r([-1,1]) norm of S_n has a polynomial bound from the angular equation/elliptic estimates. It cannot yield (15). Thus even a distributional focal-interval inverse is excluded.

This failure does not prohibit a real distribution supported on [-t,t] or another larger interval. Establishing that stronger representation requires additional bounds not supplied by (15). Entire continuation alone does not do so.

## 6. Exact boundary of the proposed support argument

Stationarity would indeed continue as Q_j A_j+Q_j^* A_j^*=0, because Sections3–5 justify entire continuation and the real metric factor is positive. Algebraic reflection elimination is legitimate. Products of A_j and E_j are transforms of actual compact interval convolutions by (9),(12). But replacing Q_j with a Fourier transform of a larger real compactly supported distribution is still unpaid: neither a global polynomial real-axis bound nor exact endpoint support was derived.

Accordingly I do NOT apply Titchmarsh, subtract exponential types, or assert that a nonzero convolution bracket has full support. Exact zero/cancellation possibilities for its analytic densities also need proof. The first failed substitution is the attempted focal-interval inverse for Q_j, refuted by (15); the proposed larger-support replacement is the first open hypothesis. This is a concrete researched mechanism boundary, not a conditional proof of nonstationarity.

## Dependencies, source checks, and reproduction

Carrying local sources: full T025/review_packet005/PROOF_A.md Sections1–5 and ENDPOINT_DETAIL_A.md for the fixed-body map, regular/outgoing ODEs, arbitrary-exponential physical focal source and endpoint trace. All scalar sign, normalization, actual-source Fourier, endpoint Laplace and compactness arguments needed beyond that source are written above. T033/PROOF_S_SOURCE_CHAIN is used only to identify the precise order comparison being tested; its conclusions are not imported to a spheroid. M001/M002 are shared questions and consistency checks, not proof premises.

Public technical lookup asked only about standard prolate angular/radial integral normalization, not this private pair. NIST DLMF 30.11, 30.13, 30.6 and the 30.4/30.15 search results were read through web tools. Their conventions were not substituted into (1)–(15); the proof reconstructs the required identities. Attempted local downloads of three DLMF HTML pages failed with the socket-permission error recorded separately; no local download is claimed, no retry or alternate download channel was used, and no external paper is a carrying dependency.

Reproduce analytically by checking the two Wronskians, applying K_c to the stated coefficients, and checking (13)–(15). There are no floating scattering outputs, numerical bounds, mode truncations, Lean steps or proof-service results. Quantitative c_t in (14) has not been evaluated; it is used only for the qualitative exponential lower bound refuting a function-space membership, not for a useful descent estimate.
