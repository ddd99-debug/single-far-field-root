# All-degree stream average and boundary-collar reduction

RH_MODE: RETHLAS_ONLY. Visibility: history-aware, restricted to the coordinator's explicit C138 task/source/research packet. Status: author research; no new service verification or acceptance is claimed.

## Frozen target and scope

The target remains: for every k>0, d in S2, a>0 and c in R3, the sound-soft ball B_a(c) and any smooth bounded legal CB obstacle D with connected own exterior, c in D and closure(D) compactly contained in B_a(c), cannot have equal complete complex far field for the original incident exp(ik d dot x), with coefficient one. No radial-graph, convexity, analyticity, low-frequency or simple-spectrum hypothesis is added.

This note establishes exact identities and an all-A **angularly averaged boundary-collar sign** for the complete sphere continuation. It does not establish the required pointwise nonzero stream, an all-interior average sign, absence of a common-zero wall, or the frozen target. Isolated zeros of the field would not refute that target.

The authorized subsequent axial-coefficient calculation is saved separately in `AXIAL_COEFFICIENT_ESTIMATE_001.md`; the final lane index and exact status are in `FINAL_REPORT.md`.

## Dependencies and their actual scope

1. `data/c138.refs/C059_P.md`, sections 1, 2 and 6: the spherical radial equation, finite Hankel formula, Wronskian, coefficient-one sphere expansion and convergence with all finite derivatives on compact punctured annuli. The complete proof, statement, acceptance, dependencies and three request/response/final bindings were read. The S/P hashes in the supplied request/response bindings are respectively `2817cfe8f1eae4928b4462a44939ce5a32795bda9532db29654f3c8bdef8780a` and `21aded9459babc1f89dfe2ec16436cddbfc14f5b497980458fa635b9c4bdff93`. The old acceptance is confined to its S(A)-(D), and expressly excludes arbitrary nonconcentric zero walls.
2. `results/c138/RADIAL_PHASE_DERIVATION_001.md` and `STREAM_PAIRING_001.md`: the exact normalized modal notation and weighted three-dimensional stream. The identities used here are derived again below.
3. `AXIAL_CURRENT_COUNTERTEST_001.md`, `STREAM_TERM_COUNTERTEST_001.md` and `COORDINATOR_SCOPE_TEST_001.md`: directed countertests and limitations only. In particular, the exact sign change of the individual (0,1) contribution is retained.

No new external theorem is used. The native memory and theorem-retrieval refusals reported in the task packet were not retried or bypassed. Ordinary mathematical file persistence is used in this authorized helper output directory. No verifier, formalization, Git mutation, configuration change, floating-point scattering calculation or parameter search was performed.

## Definitions and the full stream identity

Let A=ka, t=kr, mu=(x-c) dot d/r, h_l=j_l+i y_l, and

    lambda_l=l(l+1),
    R_l(t,A)=j_l(t)y_l(A)-j_l(A)y_l(t),
    C_l(A)=(2l+1)i^(l+1)/h_l(A),
    V(t,mu)=sum_{l>=0} C_l R_l P_l(mu).

The omitted physical factor exp(ik d dot c) is constant of modulus one and has no effect on the current. The C059 convergence estimates justify products, all derivatives used below, and termwise integration on every compact interval t>0 and the entire real angular interval [-1,1]. No finite modal field replaces V.

The stream is normalized by

    S_mu=-t^2 Im(conj(V)V_t),
    S_t=(1-mu^2) Im(conj(V)V_mu),
    S(A,mu)=0.

Compatibility follows from

    (t^2 V_t)_t + ((1-mu^2)V_mu)_mu + t^2 V=0.

This is the three-dimensional axisymmetric equation. At either axis S_t=0 by smoothness, so the normalization implies S(t,1)=S(t,-1)=0.

For l<m put b_lm=Im(conj(C_l)C_m), W_lm=R_l R_m'-R_m R_l'. The real radial equation gives

    (t^2 W_lm)'=(lambda_m-lambda_l)R_l R_m,
    t^2 W_lm=(lambda_m-lambda_l) integral_A^t R_l(s,A)R_m(s,A) ds.       (1)

Using the real Legendre equation, or integrating S_t directly from A, gives the exact full-pair formula

    S(t,mu)=(1-mu^2) sum_{l<m} b_lm
      (P_l P_m'-P_l'P_m)(mu) integral_A^t R_l R_m ds.                  (2)

## Lemma 1: the angular average keeps exactly all adjacent pairs

### Statement

Define M(t)=integral_{-1}^1 S(t,mu)dmu. Then

    M(t)=4 sum_{l>=0} [(l+1)^2 b_(l,l+1)/((2l+1)(2l+3))]
                         integral_A^t R_l R_(l+1) ds                 (3)

and equivalently

    M(t)=2t^2 sum_{l>=0} [(l+1)b_(l,l+1)/((2l+1)(2l+3))] W_(l,l+1). (4)

All modes are present. Nonadjacent pairs vanish under this particular angular integration; they have not been discarded pointwise.

### Proof

The Legendre identities

    (1-mu^2)P_m'=m(P_(m-1)-mu P_m),
    mu P_m=((m+1)P_(m+1)+m P_(m-1))/(2m+1),
    integral_{-1}^1 P_l P_m=2 delta_lm/(2l+1)

show that for l<m

    integral_{-1}^1 (1-mu^2)(P_l P_m'-P_l'P_m)dmu
       = 0,                                             m>l+1,
       = 4(l+1)^2/((2l+1)(2l+3)),                       m=l+1.       (5)

In the adjacent case the two terms before subtraction are respectively
2(l+1)(l+2)/((2l+1)(2l+3)) and -2l(l+1)/((2l+1)(2l+3)). Inserting (5) in (2) proves (3). Equation (1), with lambda_(l+1)-lambda_l=2(l+1), proves (4). Uniform absolute convergence inherited from V and its angular derivative justifies the integrations and the collapsed infinite sum.

## Lemma 2: every adjacent phase coefficient is positive, at every A

### Statement

Let D_l(A)=|h_l(A)|^2 and K_l(A)=Re(h_l(A)conj(h_(l+1)(A))). Then

    b_(l,l+1)=(2l+1)(2l+3) K_l/(D_l D_(l+1))>0.                    (6)

More explicitly, with

    a_lm=(2m)!(l+m)!/[4^m(m!)^2(l-m)!],     0<=m<=l,

one has the finite exact identities

    D_l(A)=sum_{m=0}^l a_lm A^(-2m-2),
    K_l(A)=sum_{m=0}^l (l+m+1)a_lm A^(-2m-3).                      (7)

### Proof

The finite Hankel formula implies that |A h_l(A)|^2 is a polynomial in A^-1. Its coefficients are real, and conjugating the polynomial at real A shows that it is even; its constant coefficient is one. To compute them without a sign assumption, set u=A h_l(A), L=l(l+1) and w=|u|^2. The radial ODE becomes u''+(1-L/A^2)u=0. Differentiating w three times gives

    w'''+4(1-L/A^2)w'+4L w/A^3=0.

Writing w=sum_m a_m A^-2m yields, for m>=1,

    a_m=[(2m-1)(L-m(m-1))/(2m)] a_(m-1),  a_0=1.                 (8)

This recurrence gives exactly a_lm in (7), positive for 0<=m<=l, and zero at m=l+1. It therefore determines the whole finite polynomial, rather than an asymptotic truncation.

The radial derivative identity h_l'=l h_l/A-h_(l+1) gives

    K_l=(l/A)D_l-D_l'/2,

which is the second formula in (7) and is strictly positive. Finally

    conj(C_l)C_(l+1)
      =(2l+1)(2l+3) i/[conj(h_l)h_(l+1)],

so its imaginary part is the positive real part in (6). This completes the all-degree, all-A proof.

Combining Lemmas 1 and 2 gives

    M(t)=4 sum_{l>=0} (l+1)^2 K_l/(D_l D_(l+1))
                              integral_A^t R_l R_(l+1) ds.          (9)

The weights in (9) are positive. The integrals need not be negative; that remaining issue is not hidden by the reformulation.

## Proposition: all-A negative averaged stream immediately inside the sphere

### Statement

For every fixed A>0 define

    F(A)=sum_{l>=0} (l+1)^2 K_l(A)/(D_l(A)D_(l+1)(A)).             (10)

This converges, is strictly positive, and satisfies

    F(A)>=A^3/(A^2+1)>0.                                         (11)

As h tends to zero from above,

    M(A-h)=-4F(A)h^3/(3A^4)+O_A(h^4).                            (12)

Consequently there exists epsilon(A)>0 such that M(t)<0 for A-epsilon(A)<t<A. This is an averaged boundary-collar assertion; it has no uniform-in-A or pointwise-in-mu conclusion.

### Proof

Let q(mu)=V_t(A,mu)=-A^-2 sum_l C_l P_l(mu), using the exact Wronskian normalization R_l'(A,A)=-A^-2. The complete series for q and q_mu converges uniformly. Equation (5) gives

    integral_{-1}^1 (1-mu^2) Im(conj(q)q_mu)dmu=4F(A)/A^4.        (13)

This both establishes convergence of (10) and identifies the sum; alternatively C059's factorial derivative envelope bounds it absolutely. Each term is strictly positive by Lemma 2. Since D_0=A^-2, D_1=A^-2+A^-4 and K_0=A^-3, its l=0 term is A^3/(A^2+1), proving (11).

Taylor expansion of the full analytic field through the boundary, uniformly with the angular derivatives used here, gives

    V(A-h,mu)=-h q(mu)+O_A(h^2),
    V_mu(A-h,mu)=-h q_mu(mu)+O_A(h^2).

Therefore

    S(A-h,mu)=-(h^3/3)(1-mu^2) Im(conj(q)q_mu)+O_A(h^4),          (14)

uniformly for -1<=mu<=1. Integrating (14) and using (13) gives (12). Strict positivity of F(A) makes its cubic coefficient strictly negative, so the asserted epsilon(A) exists. No finite-mode Taylor remainder is substituted for the full remainder.

## Two exact diagnostic interfaces for the missing pointwise sign

Equation (14) shows that if the *complete* boundary phase current Im(conj(q)q_mu) were negative at one interior mu, then S would be positive immediately inward there. Its positive angular average (13) does not exclude such a point. Conversely, pointwise positive boundary phase current would control only a boundary collar unless an additional propagation argument were proved.

For any fixed t>0, axis smoothness and S_mu give

    S(t,mu)=t^2(1-mu) Im(conj(V(t,1))V_t(t,1))+O_t((1-mu)^2),
                         as mu tends to 1,

    S(t,mu)=-t^2(1+mu) Im(conj(V(t,-1))V_t(t,-1))+O_t((1+mu)^2),
                         as mu tends to -1.                         (15)

Thus a positive north-axis radial current, or a negative south-axis radial current, would give a positive stream near that axis and refute global negativity. This statement needs no field zero. If an axial current is zero, the displayed first-order term is inconclusive; no transversality assumption is inserted.

## Failed routes and exact limitations

* Adjacent-phase positivity does not imply termwise stream negativity. The already supplied fixed A=5pi/4 countertest has W_01>0 for sufficiently small t and W_01<0 near A. By (6), its coefficient is positive, so its contribution also changes sign. All other adjacent pairs in (9), as well as all nonadjacent pairs pointwise in (2), remain present.
* A positive angular average of the boundary phase current does not give a pointwise positive current. Equation (13) cannot be strengthened by deleting the nonadjacent pairs before angular integration.
* An averaged stream sign alone does not exclude a nonradial smooth zero-wall component. Such a component need not lie on one sphere t=constant, and no radial-graph assumption is permitted.
* The strict averaged boundary collar in (12) does not address a wall lying deeper inside the ball.
* Axisymmetry and the weighted Helmholtz equation alone are insufficient, as the constant-phase radial countertest in the supplied research note already shows.
* A high-degree or near-center heuristic cannot justify dominance over all low modes on the entire punctured ball. No such heuristic is used as a proof here.

## First open arrow

For the complete specified modal field and every A>0, prove that the stream zero set S=0 has no off-axis component that can carry an enclosing common-zero wall of Re(V) and Im(V); the proposed sufficient route S(t,mu) != 0 for every 0<t<A and -1<mu<1 remains unproved. The present all-degree average identity and boundary-collar sign do not close this arrow.

For the weaker averaged-sign question alone, the precise unproved all-coefficient inequality is

    sum_{l>=0} (l+1)^2 K_l(A)/(D_l(A)D_(l+1)(A))
              integral_t^A R_l(s,A)R_(l+1)(s,A)ds > 0,
                                      A>0, 0<t<A.                  (16)

This is equivalent to M(t)<0 by (9). The stronger pointwise-in-radius sum obtained by removing the integral would suffice, but is also unproved. Neither inequality follows from positivity of K_l or from the collar result.

One exact phase constraint, insufficient by itself for (16), can be recorded without deleting any modes. Choose continuous radial phases theta_l with

    theta_l'(s)=1/(s^2 D_l(s)),
    beta_l(t,A)=integral_t^A 1/(s^2 D_l(s))ds.

Then

    R_l(t,A)=sqrt(D_l(t)D_l(A)) sin beta_l(t,A),
    A-t=beta_0>beta_1>beta_2>...>0,   beta_l ->0.

Indeed the positive polynomial coefficients in Lemma 2 give D_(l+1)(s)>D_l(s) for s>0, while the final polynomial coefficient bounds the phase integral by a factorially decaying quantity as l tends to infinity. Moreover

    h_l(s)conj(h_(l+1)(s))=K_l(s)+i/s^2,
    phi_l(s)=arg(K_l(s)+i/s^2) in (0,pi/2),
    beta_l-beta_(l+1)=phi_l(A)-phi_l(t) in (0,pi/2).

The imaginary-product identity follows directly from h_(l+1)=l h_l/s-h_l' and the radial Wronskian. Its phase derivative is theta_l'-theta_(l+1)'>0. These relations constrain the signs of radial factors to oscillatory blocks; they do not control the complete weighted sum (16).

## Reproducibility and review status

The displayed proofs can be checked from the exact radial equation, finite Hankel formula and three displayed Legendre identities. `check_identities.py` contains a separate exact rational algebra checker for the angular moments and finite Hankel identities; its finite checks are not the proof of their all-degree versions. The local `python` invocation returned exit 1 without output and `py` was unavailable; these launch outcomes are recorded in `python_launch_attempts.json` rather than described as successful execution.

The equivalent `check_identities.js` was actually evaluated in the existing functions JavaScript runtime, using BigInt integers and reduced rational pairs. All 136 angular pair checks through degree 16, 17 complete Hankel modulus checks and 17 adjacent Hankel real-product checks passed. The exact source and returned output are in `check_identities.js`, `identity_checks.json` and `identity_checks.log`. These are finite algebra identity checks, not scattering samples, not a parameter search, and not a substitute for the all-degree proof.

To reproduce in a JavaScript environment, load the complete `check_identities.js` and evaluate `runStreamIdentityChecks()`. With an available Node installation the following command prints the report (Node itself was not used for the recorded execution):

```text
node -e "const fs=require('fs'); eval(fs.readFileSync('results/c138/helper_stream/check_identities.js','utf8')); console.log(JSON.stringify(runStreamIdentityChecks(),null,2));"
```

No new acceptance is claimed. Independent service review is still required before any author statement here is promoted. Nothing is published as `blueprint_verified.md`.

Terminal verdict: CHECKPOINT
