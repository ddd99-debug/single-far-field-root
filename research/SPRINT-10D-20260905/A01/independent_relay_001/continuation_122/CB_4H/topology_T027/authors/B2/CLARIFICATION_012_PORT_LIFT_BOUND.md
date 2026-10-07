# Clarification of 005's nonzero-port comparison estimate

004 and 005 remain unchanged as requested. This supplies the norm detail omitted between the zero-boundary estimate F3 and the following comparison-with-a-port-lift sentence. It changes neither constant nor geometry and does not create a full feedback gain.

The displayed 4053/36864 form bound in 005 was proved for TWO zero-total-boundary arguments. A comparison solution u0 with nonzero endpoint values is zero on the lateral wall but need not obey the axial Dirichlet Poincare inequality. That particular inequality must not be applied to u0.

The stated comparison conclusion nevertheless has a valid direct bound. Let v have zero total boundary. For u0, use the transverse disk inequality ||u0||_2 <=(1/2)||grad_perp u0||_2; the unit disk is contained in the side-2 square whose first Dirichlet eigenvalue is pi^2/2>4. For v, use ||v||_2 <=2/(pi a0) E0(v)^(1/2). With delta a<1/128 and a0>=1/2,

    (a^2-a0^2)/a0 <=2 delta a+(delta a)^2/a0
                      <=129/8192.

The mass difference pairing is therefore at most [129/(8192 pi)] E0(u0)^(1/2)E0(v)^(1/2), less than (43/8192) times that product. The gradient difference still has bound 393/4096 without requiring endpoint zero values on u0. Together they give

    |(A-A0)(u0,v)| <=(829/8192) E0(u0)^(1/2)E0(v)^(1/2)
                    <(1/8) E0(u0)^(1/2)E0(v)^(1/2).

The difference between the two solutions with the SAME pulled endpoint values has zero total boundary. Testing its difference equation and using F3 gives exactly the comparison estimate stated in 005. Actual port Jacobians, edge norms and the two exterior loads remain separate and unchanged. This is a proof-detail repair, not an inherited acceptance; any assessment of that sentence should bind this clarification together with 005.
