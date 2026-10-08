# D2/003 — explicit remainder parametrization and source-profile check

AUTHOR supplement, not independent verification. It supplies an unambiguous compact definition of the universal remainder constant in D2_001 and records a sharper actual source shape. It changes no main statement and supplies no target attenuation.

## 1. A nonsingular compact definition of C_E

In D2_001 section 3 put

    e=(b_i+b_l)/(nh), t0=b_i/(b_i+b_l),
    v=t0 xi-(1-t0)eta, A=k(b_i+b_l), s=sign(i-l),
    T=|s d+e v|,
    Q=(|v|²-(d·v)²)/(T+1+s e d·v).

Then q=e²Q and kLq=AeQ. The braced-factor error in (3.2), divided by e, is

    H(e,A,t0,xi,eta,s)
       =exp(iA s d·v) [T^(-1)exp(iAeQ)-1]/e.          (1.1)

At e=0 define it by its integral Taylor extension. On

    0<=e<=1/pi, 0<=A<=1, 0<=t0<=1, xi,eta in S²,

T is at least 1-1/pi and the denominator of Q is at least 2(1-1/pi)>1. Thus H and its separate first surface derivatives extend smoothly on a compact parameter set, including e=0 and t0=0,1. Rotation invariance lets d be fixed; s has only two values. Let M_H be the maximum of |H| and the lengths of those first derivatives on this set. It is finite by these displayed elementary formulas, independently of N,k,D and the radius ratio.

The exact remainder kernel is

    E_il = sqrt(b_i b_l)(b_i+b_l)/(4pi h²n²) H.

Equation (2.1) of D2_001 therefore gives

    ||E_il||_(X->Y)
       <=2sqrt(2) M_H sqrt(b_i b_l)(b_i+b_l)/(h²n²)
       <=4sqrt(2) M_H beta_*²/n².

So C_E=4sqrt(2)M_H is a specific adequate choice in (3.3); allowing the extra factor 1+a_* only enlarges the bound. This does not require evaluating a numerical maximum or a scan. Finiteness follows from the displayed compact smooth formula; a conservative numerical constant could be derived later by elementary derivative inequalities if one were needed for a concrete geometry certificate.

## 2. The actual paired source is more structured than a norm bound

Let F=F_1-F_2 be the complete original-plane far-field residual. On genuine common remote fluid, W=U_1-U_2=s_1-s_2 is outgoing. Its complete fixed-background far expansion and first physical derivatives imply

    W(-r_i d-b_i xi)
      =exp(ikr_i)exp(ia_i xi·d) F(-d)/(4pi r_i)
             +e_i(xi),
    ||e_i||_Y<=C_pair/r_i².                            (2.1)

To verify the pullback estimate, expand |r_i d+b_i xi|=r_i+b_i xi·d+O(b_i²/r_i), its reciprocal, and its unit direction. Phase error is O(kb_i²/r_i); the direction error is O(b_i/r_i). A first xi derivative brings only the bounded kb_i or b_i/r_i factors. The remaining radial far expansion is O(r_i^(-2)) with its fixed spatial derivatives. D2_001 (2.1) or the smooth H¹ upper bound gives the Y estimate. All constants are those of the two actual fields and fixed k,b_*. No theorem turns them into a multiple of ||F||_L2 without a further estimate.

Since (-1)^i exp(ikr_i)=exp(ikR), the EXACT paired source difference has the expansion

    (g_1-g_2)_i
       =exp(ikR) F(-d)/(4pi) [sqrt(b_i)/r_i] exp(ia_i xi·d)
                    +rho_i,
    ||rho||_l²Y<=C_pair sqrt(T_N),
    T_N=sum_i b_i/r_i^4<=b_*/(3hR³).                   (2.2)

For b_i=m r_i/N, T_N<=(m/(2NhR²)). The incident part of each individual g_j is the opposite phase profile exp(-ia_i xi·d) in D2_002 (1.1); the paired incident terms cancel exactly. These profiles contain their complete harmonic expansions.

Equation (2.2) does not eliminate (B_1-B_2)v_2 or evaluate the complete output. Even F(-d)=0 makes only this leading source term zero; it does not identify the full two Green response operators. This sharper genuine source record may be used by M at the remaining source-specific interface.

The xi derivatives here act on a sphere of bounded physical radius and do not have the growing angular factor of D006's theta remainder. No uniform strong theta estimate is inferred. D006_ERRATUM001 remains in force.

## 3. Scope of the self-check and targeted method predecessor

The author rechecked phase signs, reciprocal versus Hermitian pairing, trace norm conversion, variable-radius symmetrization, the imaginary diagonal, finite-N surjectivity, both old-wall responses, the physical source growth, and the isolated-response residual. This is author checking only. No nonauthor context or verifier has been called.

Lead reported the public abstract/search metadata for Challa–Sini, arXiv:1308.3228, as a predecessor for full small-obstacle Foldy–Lax estimates with count/separation smallness. This leaf has not read that paper's proof, has not imported its theorem, and has not compared assumptions theorem by theorem. The lead's stated public request/return location is T033/public_local_only/search003*.json; this leaf did not open those records. This information does not justify either a novelty claim or a claim that the present structured estimate is already contained in that paper. The task is the requested bounded mechanism test.
