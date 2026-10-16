# R003/A: negative corner correspondence, full action variation, and the circuit obstruction

RH_MODE=RETHLAS_ONLY. This bounded author follow-up assumes the precise scoped proposition in `math/M_CORNER_ORIENTATION_005.md` for the attack. That proposition is an AUTHOR input under independent review, not a promoted premise. The same actual q, both original phases, fixed illumination and canonical component S are retained. No reviewer finding was read. Prior artifacts are unchanged.

## 1. New input and exact scope

M's proposed input gives, at almost every corner arrival for its angular measure, a noncharacteristic local graph and a negative source tangent correspondence lambda=du/dt<0. The actual local product domain is the connected Lipschitz epigraph

    x_normal > max(0,h(t)),

with smooth h. The actual two phases and B's action vanish on its fixed arriving sheet. The source-corner contact set E={t:h(t)=0} may be an arbitrary closed set. No interval of contacts, positive corner mass, global circle map, finite graph, proper projection, or closure of a boundary component is supplied.

The full new input was read, as were B/SOURCE_ACTION_002 and again the full N2b source identities. Exact paths, hashes and reading ranges are in runtime/A/READ_LEDGER.jsonl. The existing M004, complete source kernels and phase lift are reused only from the recorded prior full reads.

The conclusions below are:

1. An exact two-endpoint source relation at almost every good corner, valid even when E has no interval.
2. A complete calculation showing that negative lambda does NOT create a sign through differentiation of the full source action: all terms reduce to endpoint Wronskians and vanish at a common zero.
3. A conditional global circuit obstruction from the actual logarithmic sheet and the source equations. The implication that the actual arrival set contains such a circuit remains unpaid.

## 2. Fixed unwrapped source convention

Let gamma be the counterclockwise unit-speed parametrization of Gamma with perimeter L, extended periodically to R; extend q periodically too. Write tau(v)=gamma'(v). Choose local real source representatives t,u and one ACTUAL integer n. The unwrapped upper endpoint is

    v=t+n L.

It is fixed by the arriving logarithmic lift. It is not changed while differentiating in a local chart. All integrals below are oriented real integrals, including when v<u or the path makes many full turns.

Define, for arbitrary real v,u near the chosen lifts and for s along that unwrapped source path,

    r_s(v,u)=(gamma(v)-gamma(s))(conj(gamma(u))-conj(gamma(s))),
    J(r)=sum_{j>=0}(-k^2 r/4)^j/(j!)^2,
    A(v,u)=integral_u^v J(r_s(v,u))q(s)ds,
    B(v,u)=integral_u^v J(r_s(v,u))conj(q(s))ds.          (2.1)

These are smooth functions of the two real parameters, with all actual full turns retained. N2b gives on the corresponding actual corner sheet

    U=(i/2)A, U#=(i/2)B.

At an actual contact, therefore,

    A(v,u)=B(v,u)=0.                                   (2.2)

The original coefficient-one illumination has already been used in deriving these exact source formulas from the interior identity p=S q. No new illumination or density is selected here.

## 3. All first and mixed kernel derivatives

The scalar derivatives are

    partial_v r_s=tau(v)(conj(gamma(u))-conj(gamma(s))),
    partial_u r_s=conj(tau(u))(gamma(v)-gamma(s)),
    partial_v partial_u r_s=tau(v)conj(tau(u)).

Thus

    partial_v J(r_s)=tau(v)(conj(gamma(u))-conj(gamma(s)))J'(r_s),
    partial_u J(r_s)=conj(tau(u))(gamma(v)-gamma(s))J'(r_s),
    partial_v partial_u J(r_s)
       =tau(v)conj(tau(u))[J'(r_s)+r_s J''(r_s)].        (3.1)

The entire series for J proves, coefficient by coefficient,

    r J''(r)+J'(r)+(k^2/4)J(r)=0                       (3.2)

at every complex r, including r=0. In particular J(0)=1 and J'(0)=-k^2/4.

Both moving source endpoints must be differentiated. Equations (2.1) give

    A_v=q(v)+tau(v) integral_u^v
          (conj(gamma(u))-conj(gamma(s)))J'(r_s)q(s)ds,
    A_u=-q(u)+conj(tau(u)) integral_u^v
          (gamma(v)-gamma(s))J'(r_s)q(s)ds.             (3.3)

The analogous two formulas hold for B with q replaced by conj(q). The upper and lower endpoint kernels are both exactly one. None is set to zero merely because the final total fields vanish.

Differentiating A_v in u, the derivative of its lower endpoint has the factor conj(gamma(u))-conj(gamma(u))=0. The full remaining kernel derivative is (3.1). By (3.2),

    A_vu=-(k^2/4)tau(v)conj(tau(u)) A,
    B_vu=-(k^2/4)tau(v)conj(tau(u)) B.                  (3.4)

This calculation is valid for the entire unwrapped path, not just its final partial source arc. It is the precise Helmholtz cancellation needed below.

## 4. Differentiation on an arbitrary contact set

The real implicit graph of M's proposition gives a smooth projected source parameter u=u(t) near the contact, defined using the nearest source point of its image. At a contact this is the actual opposite source parameter and u'(t)=lambda<0. Away from E it is only a smooth projection; it is NOT declared an actual source correspondence.

Consider the smooth functions

    a(t)=A(t+n L,u(t)), b(t)=B(t+n L,u(t)).

They vanish for t in E. At every nonisolated point t0 of E, their derivatives vanish: take a sequence t_j in E distinct from t0, use the zero difference quotients, and then the existence of the ordinary derivative. This argument requires neither an interval nor positive arclength measure of E.

The isolated points of a closed subset of a real interval are countable. The source marginal has no atoms under M's input, so they carry zero arrival mass. A countable chart cover preserves this conclusion. Consequently the following relation holds at almost every good corner covered by the proposition:

    A_v+lambda A_u=0, B_v+lambda B_u=0.                 (4.1)

Substitute ALL terms in (3.3), and set

    D_s=J'(r_s)[tau(t)(conj(gamma(u))-conj(gamma(s)))
                    +lambda conj(tau(u))(gamma(t)-gamma(s))].

The complete two-phase relation is

    q(t)-lambda q(u)+integral_u^(t+n L) D_s q(s)ds=0,
    conj(q(t))-lambda conj(q(u))
                   +integral_u^(t+n L) D_s conj(q(s))ds=0.            (4.2)

Because lambda<0, its endpoint part is q(t)+|lambda|q(u). It is a sum of two complex densities, not a nonnegative scalar.

One small additional consequence of the REAL value of lambda is exact. Let Q=q(t)-lambda q(u), L_q=integral D_s q(s)ds, and L_bar=integral D_s conj(q(s))ds. Then Q=-L_q and conj(Q)=-L_bar imply

    L_bar=conj(L_q),
    integral_u^(t+n L) (D_s-conj(D_s))q(s)ds=0,         (4.3)

and the conjugate-density version. This is a source correlation along the actual unwrapped path; it is not the claim that D_s is real pointwise. The relation |Q|^2=|L_q|^2 obtained from (4.2) is an equality, not a coercive estimate.

The precise elementary positivity inference fails already algebraically: lambda=-1, q(t)=1 and q(u)=-1 give |q(t)-lambda q(u)|^2=0 while |q(t)|^2+lambda^2|q(u)|^2=2. This is only a diagnostic of the inference from a negative parameter derivative to a positive endpoint form. It does not assign these values to an actual scattering source or construct a physical counterexample.

## 5. Full source-action variation: no hidden endpoint or kernel term

B's source action, on the SAME unwrapped path, is

    C(v,u)=-(1/4) integral_u^v
       [ B(x,u) A_x(x,u)-A(x,u) B_x(x,u) ] dx.           (5.1)

At every actual corner arrival, C=-c_- for the same real constant c_- attached to S. The functions A(x,u),B(x,u) inside this integral are the cumulative potentials (2.1), not merely endpoint values plus a final sheet correction.

Write W(x,u)=B A_x-A B_x. The upper endpoint derivative is

    C_v=-(1/4)[B A_v-A B_v](v,u).                      (5.2)

For the lower endpoint derivative, Leibniz gives an endpoint term +(1/4)W(u,u) plus the integral of W_u. The endpoint term is zero because A(u,u)=B(u,u)=0. But the interior variation must still be computed:

    W_u=B_u A_x+B A_xu-A_u B_x-A B_xu.

By the FULL mixed derivative identities (3.4), the second and fourth terms cancel, leaving

    W_u=B_u A_x-A_u B_x.

A second application of (3.4) shows this is an exact x-derivative:

    partial_x(B_u A-A_u B)
       =B_xu A+B_u A_x-A_xu B-A_u B_x
       =B_u A_x-A_u B_x.

Therefore the complete lower-endpoint formula is

    C_u=-(1/4)[B_u A-A_u B](v,u).                      (5.3)

The lower value of the bracket vanishes because A=B=0 there, even though A_u(u,u)=-q(u) and B_u(u,u)=-conj(q(u)) need not vanish.

Along any smooth projected parameter u(t), with v=t+n L,

    dC/dt=-(1/4){ B A_v-A B_v
                         +lambda[B_u A-A_u B] }.       (5.4)

At a simultaneous endpoint zero A=B=0, this derivative is identically zero for EVERY real lambda. In fact both partial derivatives C_v,C_u vanish there separately. The negative orientation supplies no new signed term in this first variation. The local balance is exact because the nonlocal kernel terms satisfy (3.4); dropping them before differentiation would destroy the cancellation.

Thus the common action VALUE -c_- remains meaningful global component data, but differentiating it along the new corner correspondence does not produce a monotonicity or positivity law. This is a specific exhausted derivation from the new input, not a repetition of the mixed-collar forcing equation.

## 6. Reflection of the actual ordered pair and actual sheet

For P(t,u)=(gamma(t),conj(gamma(u))), physical reflection is

    j(P(t,u),R)=(P(u,t),conj(R)).

It exchanges the two endpoints. Under matching unwrapped choices, reversal of the source path changes n to -n after a common periodic shift. Since J has real coefficients,

    J(r_s(u,t))=conj(J(r_s(t,u))).

Reversing the oriented path gives the exact pair relations

    A_ref(u-n L,t)=-conj(B(t+n L,u)),
    B_ref(u-n L,t)=-conj(A(t+n L,u)).                  (6.1)

The displayed notation means the reflected cumulative integral has lower endpoint t and upper endpoint u-n L. Its kernel is evaluated at the REFLECTED ordered pair. It does not say B(t+n L,u)=conj(A(t+n L,u)).

On a smooth actual contact arc, or at a point where its projected local inverse is used for differentiating the zero jets, the reflected derivative is 1/lambda<0. Differentiating (6.1) with respect to that reflected source parameter conjugates the other zero equation and multiplies by -1/lambda. It gives no independent same-point norm. The relations (4.3) are consistent with this reflection, not a replacement for it.

For the action, B's global primitive gives C_ref=conj(C) after comparing the corresponding characteristic paths from the physical inner wall. At an arrival C=-c_- is already real, so reflection supplies the same real value. A naive same-path conjugation of the integrand in (5.1) would ignore the exchanged endpoint and characteristic direction; it is not the correct reflection law.

## 7. A conditional global circuit exclusion from the new orientation

### Precise statement

Suppose one can concatenate actual corner correspondences into a piecewise C1 BASE circuit

    s in [0,1] -> P(s)=(gamma(t(s)),conj(gamma(u(s)))),
    P(1)=P(0),

with continuous real source lifts t(s),u(s), t'(s)>0 and u'(s)<0 on its regular pieces. Suppose also that it carries a continuous FINITE actual R(s), with exp R(s)=(gamma(t(s))-a0)(conj(gamma(u(s)))-conj(a0)), and both complete actual source equations hold at every point of the circuit. Assume H or H# is nonzero at its returned base point.

Then such a circuit is impossible.

This is a CONDITIONAL circuit theorem. Existence of the circuit and continuation of the actual sheet through every exceptional endpoint are not consequences claimed from M's local proposition.

### Proof

Because both source projections return, there are integers m,n with

    t(1)-t(0)=m L, u(1)-u(0)=-n L.

The strict signs give m,n>=1. Gamma winds once counterclockwise around a0, so gamma(t)-a0 has winding m. Conjugating the opposite source coordinate reverses the winding -n of gamma(u)-a0; the second factor therefore has winding +n. The product has winding m+n>0. Every continuous logarithm along it consequently satisfies

    R(1)-R(0)=2pi i(m+n).                             (7.1)

At the returned base point, the actual single-valued source traces V,H,V#,H# are unchanged. Their full zero equations give

    4pi V=H R(0)=H R(1),
    4pi V#=H# R(0)=H# R(1).

If either H or H# is nonzero there, these force R(1)=R(0), contradicting (7.1).

If the putative circuit is already a closed path in the finite lifted arrival space, the simpler contradiction is that its continuous single-valued R has equal endpoint values while (7.1) is nonzero; the H condition is then unnecessary. For a merely closed base path the H condition explicitly prevents replacing its return by a different legal sheet. It is available at typical arrivals, but not automatically at every exceptional endpoint.

No coordinate projection was declared proper and no global finite degree was used in this proof. The finite winding integers come only from the assumed individual circuit. The new sign lambda<0 is exactly what makes the product winding a positive sum instead of a potentially cancelling difference.

## 8. Why the arrival measure and local epigraph do not yet produce that circuit

The attempted global closure stops at a specific new debt: continue and concatenate the local negative corner correspondences into a circuit while keeping the actual sheet finite and continuous through EVERY endpoint. The following possibilities are retained by the precise input.

- A contact set E={h=0} can end, accumulate, or have no interval. On neighboring pieces where h is positive or negative, the boundary of x_normal>max(0,h) is a MIXED face. The actual surface still exists there, but the two-source-parameter corner correspondence has stopped. The smooth projected u(t) away from E is not an actual corner zero map.
- Nonvanishing F_z,F_w and finite-sheet limits hold almost everywhere for the angular measure. Their exceptional null set may contain endpoints or junctions needed to close every candidate correspondence. Null arrival mass is not a removability or continuation theorem.
- Neither the corner source data nor the finite-sheet arriving set is assumed compact in the lifted sheet variable. An infinite sequence of local charts or source turns need not have a finite-sheet endpoint. This note does not duplicate M's separate harmonic-defect/tail calculation or claim that a moment estimate closes such an end.
- A countable cover by regular local epigraphs gives no finite graph, complete boundary loop, or globally defined circle map. The measure may have no corner mass at all; positive mass, if present, can be supported on contact subsets that are not arcs.
- The arrival probability measure is a measure of harmonic arrivals, not an oriented arclength current invariant under the local correspondence. Reflection invariance and upper domination of its marginals do not supply a transport identity involving lambda q(t)dt, or a rule for joining endpoints of local source arcs.

Consequently it is not legal to invoke a fixed-point theorem for an orientation-reversing circle map, or to sum local derivatives to obtain a winding count for the whole arrival set. The conditional exclusion in Section 7 is substantive, but the passage from the actual local measured correspondence to its hypotheses is the first unpaid global implication.

## 9. Failed derivations and exact terminal scope

The following attempted lines have been resolved or isolated precisely:

1. Differentiate a corner equation as if the lower source endpoint were fixed. This omits -lambda q(u) and the lambda part of D_s. Equation (4.2) is the corrected full formula.
2. Treat the contact set as a smooth arc. The derivative relation is instead justified at its nonisolated points by difference quotients; isolated points are countable and null. No interval follows.
3. Infer a positive endpoint quadratic form from lambda<0. The explicit two-complex-number diagnostic in Section 4 refutes that inference without constructing a physical example.
4. Differentiate the common action and retain only endpoint densities. The complete kernel identity (3.4) makes every interior action derivative an exact endpoint term, and (5.4) vanishes at a common zero. No monotone action law was obtained.
5. Use reflection as same-point conjugation. Equation (6.1) shows that reflection reverses the actual source path, exchanges the ordered pair, and changes the matching unwrapped turn.
6. Close every typical negative correspondence because the exceptional set is null. The specific endpoint mechanisms in Section 8 are unpaid. The valid conditional circuit obstruction does not remove them.

First open arrow for this attack: **the actual coupled arrival set yields a closed negative corner correspondence with a finite continuous actual sheet through every exceptional endpoint**. If that arrow were proved with a nonzero H or H# at the return, Section 7 would exclude it. The alternative proposed sign route has instead been reduced to the exact noncoercive relations (4.2)--(5.4); no original-source incompatibility is proved.

General N2, X2, and the original full target remain UNRESOLVED/NOT_COVERED. There is no physical counterexample construction, auxiliary illumination, parameter matching, or whole-target verifier call. All new identities and the circuit theorem remain author claims pending fresh review, and their use of M's corner proposition remains explicitly scoped.

## 10. Reproduction and source policy

Check N2b's full unwrapped arc formulas before any derivative. Differentiate both endpoint arguments and both moving limits to obtain (3.3); use the entire J series to prove (3.2). Reproduce the action cancellation through (3.4), including the lower value of each boundary bracket. Test reflection on the ordered pair and reversed actual path. Finally calculate the two integer windings of an explicitly ASSUMED circuit and compare its actual source values at the return.

Native precise requests and actual responses are preserved in runtime/A/search_008_* and search_009_*. They returned no applicable sign or closure theorem; no external result from them was imported. The public calculation is direct from the already read source identities and elementary winding. Full reasoning and failed lines are appended to native memory as R003/A.

Terminal verdict: CHECKPOINT.
