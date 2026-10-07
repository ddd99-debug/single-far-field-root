# C093 A3: independent initial derivation

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH, not nonauthor review. Requested model gpt-6-astra/ultra; effective backend UNKNOWN. Exact original target remains UNRESOLVED.

Exposure: exact original input, entire C093 USER_ATTACHMENT, BOUNDARY.json and COMMON_INPUT were read first. Then C084 Part II statement and complete proof with its stated source/topology foundations, C084 corrections, complete supplied Stefanov--Uhlmann 2004 obst.txt, and complete C081 Part C proof/foundations/corrections were read. No current peer draft was read. C080 req4 supplied here concerns E1--E3/F; the requested G001--G004 text has been requested from lead rather than inferred from a verdict.

## Independent candidate and first calculation

For an actual original obstacle let U=p+s, p=exp(ik d.x), q=partial_nu U, with nu from material to fluid. Fix a real constant vector a and set A_a=partial_a-ik(a.d). The exact unit plane gives A_a p=0, so v_a=A_a U=A_a s is outgoing on the WHOLE actual exterior. It retains every obstacle component and every background interaction. This fails for a general Herglotz incidence h: A_a h is generally a nonzero entire incident wave.

Put alpha=a.nu and a_T=a-alpha nu, and use H=div_Gamma nu. At the original smooth wall,

    v_a=alpha q,
    partial_nu v_a=a_T.grad_Gamma q-H alpha q-ik(a.d)q.             (1)

Indeed grad U=q nu, partial_nu^2 U=-Hq, and Hess U(nu,a_T)=a_T.grad_Gamma q; no extension through material is involved. If s=e^(ikr)f(theta)/(4pi r)+O(r^-2), then

    (v_a)^infinity=ik a.(theta-d) f(theta).                       (2)

The imaginary exterior Green identity, with inner domain normal -nu, now gives the exact identity

    integral_Gamma [(a.nu) Im(conj(q) a_T.grad_Gamma q)
         -k(a.d)(a.nu)|q|^2] dS
      = k^3/(16pi^2) integral_S2 [a.(theta-d)]^2 |f(theta)|^2 dtheta. (3)

The mean-curvature term in (1) is real after multiplication by conjugate(v_a), and thus drops from (3). The phase-current term in (3) does NOT drop. In particular no replacement of it by a positive normal-source density is justified.

Define J_Gamma=Im(conj(q)grad_Gamma q). Equation (3) is the equality of symmetric matrices

    sym integral_Gamma nu tensor (J_Gamma-k d |q|^2) dS
      = k^3/(16pi^2) integral_S2 (theta-d) tensor (theta-d)|f|^2 dtheta. (4)

Taking the trace uses nu.J_Gamma=0 and gives

    - integral_Gamma (nu.d)|q|^2 dS
      = k^2/(8pi^2) integral_S2 (1-theta.d)|f|^2 dtheta.            (5)

The signs are tied to the material-to-fluid normal and the stated f/(4pi) normalization. A complete proof and hostile test will accompany the final packet.

## Direct hypothetical-pair use and failure being tested

For a C084 one-active-filled-component same-data pair, (4) makes the complete active matrix equal for the two configurations. Every physical background wall outside that component has a collar in the common unbounded exterior, so both q and its tangential derivatives coincide and cancel. Background walls within the active component are retained, with their possibly distinct actual q; they cannot be canceled merely because their material sets coincide. This is a genuine quadratic wall constraint, not a source moment, but it has not been shown to separate configurations.

Candidate L was that a sign or strict ordering in this matrix could obstruct any distinct active configurations. A preliminary hostile test is exact translation covariance: D+t has q_t(x+t)=exp(ik d.t)q_D(x), hence exactly the SAME matrix (4), while its far field is exp(ik(d-theta).t)f_D(theta). Thus this matrix alone does not distinguish any two translates, even though their full complex data differ. All constant-coefficient annihilator energy pairings appear to retain intensity alone. This is a bridge failure, not a physical equal-data counterpair.

## Current first unsupported arrow

Derive a phase-sensitive, nonautomatic constraint on the full actual active wall system which strictly excludes or realizes the equal-data pair; the annihilator flux tensor alone does not provide it.
