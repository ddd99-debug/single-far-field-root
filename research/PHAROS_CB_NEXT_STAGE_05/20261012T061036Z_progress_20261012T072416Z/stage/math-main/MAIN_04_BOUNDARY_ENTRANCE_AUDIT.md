# Independent boundary-entrance source and hypothesis audit

Main, stage05, 2026-10-12. This audits the new carrying external input in max2 round24; it does not turn that author's theorem into an accepted fact. Acquired, read and accepted remain distinct.

## Carrying standard theorem and source location

Costabel–Dauge–Nicaise, *Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains*, February2010, [author PDF](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf), Theorem2.7.1(i), printed pp104–107. On an analytic boundary portion, an analytic elliptic second-order system with admissible covering boundary conditions satisfies local factorial Sobolev estimates. In the homogeneous Dirichlet specialization used here, for nested bounded local pieces Omega_i=U_i intersect Omega with closure(U_1) contained in U_2 and the actual boundary portion in the analytic patch, every H2 solution of Lu=0 with zero trace obeys

    |u|_(H^s(Omega_1)) <= s! A^(s+1) ||u||_(H^1(Omega_2)), s>=2.

A is independent of s and u. The analytic class in §1.1.b, printed pp26–27, identifies such factorial bounds with convergent boundary Taylor series agreeing with u on the fluid side. Definitions2.2.20 and2.2.31 specify admissibility and covering. The theorem's proof uses local flattened estimates and finite covering; it does not require a boundary condition on artificial localization faces.

## Application checked independently

For the exact model only, each own wall is an analytic embedded sheet: its parameterization is a polynomial in t with analytic periodic theta dependence, and at t=0 the circle tangent and transverse ray tangent are independent. Shrink the collar to preserve rank and the specified one-sided own-fluid chart. General smooth CB walls do not acquire this property.

Take scalar L=-Delta-k² in Cartesian coordinates, or its two decoupled real components. Its principal symbol is |xi|² (times the identity), and its coefficients are analytic. At a boundary point choose orthonormal tangent and inward-normal coordinates before analytic flattening. The decaying principal normal solutions are C exp(-|xi'|t); Dirichlet trace maps this space bijectively to C. Thus the covering condition holds. Analytic invertible flattening preserves ellipticity and covering. The zero own-wall trace is analytic, and the original smooth sound-soft field is locally H2 up to that wall. Use bounded local own-fluid pieces, with the smaller chart compactly inside the larger. No radiation property is imposed on a germ inside material.

Apply the theorem separately to U_1 at its own wall and U_2 at its own wall. The continued PDE holds because its analytic left-hand side vanishes on an open own-fluid subset. Equality on the designated exposed common sector then makes the two analytic germs identical. This equality uses the true unbounded common component E; it cannot be inferred on a hidden common component. Local extensions along the circle agree on own-fluid overlaps and hence agree as germs. A finite cover gives a common positive complex neighborhood of the compact circle, and therefore a smaller angular strip and transverse polydisc.

The multiplier sqrt(1-kappa X), the inverse first-wall coordinate maps and their branches are fixed near X=Y=0. They preserve this germ. Cauchy estimates after strict losses give a finite weighted Taylor/Fourier norm. The actual full wall/PDE coefficients then fall under native c3b12's recurrence, including the zero-below-n and strict-slope conditions when those ACTUAL conditions hold. This proves no entrance for an arbitrary field after deleting its lower degrees; n must match the actual vanishing/slope hypotheses. It proves no convergence for independently supplied formal seeds.

The radius in a fixed local boundary estimate depends on geometry/operator and localization, while the size depends on the field. For the claim that a given actual germ enters some analytic kernel, only existence of positive radii is needed. Do not replace this by an unproved uniform bound for all formal seed arrays.

## Honest main reading

Main read the complete displayed Theorem2.7.1 and its proof through the end, both in the primary PDF web extraction and local `workers/max2/downloads/CDN2010_smooth.txt` lines5440–5625; §1.1.b definition and boundary Taylor interpretation; Definition2.2.31 and its principal covering condition. Main did not freshly read all §2.6 local estimate proofs or the whole book. Worker max2's separate ledger records its fuller §2.6 reading and PDF SHA256768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c. That reading is the worker's, not inherited main reading. The full original PDF is available at the recorded worker download path and should accompany the final external-source audit by reference/hash.

Main also read Ma–Qian–Wu–Zhang, arXiv2211.06836v2, Definitions4.4–4.5/Theorem4.6 and application4.7 in the official HTML. That restates Morrey and is not the final carrying source. Morrey1958's primary proof was not obtained/read here. The unrelated Maxwell proof in Melenk–Sauter was not read or used by main. No theorem is considered a new native fact because an external source was retrieved.

The entrance is a conditional local interface in the whole X candidate. It neither supplies a short-arc lower bound nor an original-plane-wave contradiction. MAIN03 and the candidate's subsequent recurrence target precisely that missing common-space property.
