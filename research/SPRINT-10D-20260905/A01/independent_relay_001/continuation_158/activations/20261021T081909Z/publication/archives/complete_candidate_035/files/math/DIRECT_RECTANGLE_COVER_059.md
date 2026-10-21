# Direct whole-target rectangular coverage cross-check

This is an author-checked analytic implication. It checks the supplied
coordinator/RECTANGLE_COVER_SIMPLIFICATION_030.md without treating that note
or its arithmetic checks as an independently accepted physical certificate.
The original1122-leaf ledger and all its carried evidence scopes are retained.

## Statement and exact hypotheses

Use the original K, D_rho, unit incident wave in direction e1 and complete
complex far fields. Import exactly the C155 small-ratio exclusion through
rho_new>3/4, the all-ratio low-frequency exclusion through k_new>29/2, and
its collision necessary condition

    k^2 R^2 > pi^2/(1-rho)^2+6,  R^2=(sqrt21-3)/2.

Assume, for each c=11,...,16, a completed certificate supplies epsilon_c>0
such that

    Re U_K(r_*e2/rho;kappa)>=epsilon_c
    for all rho in[3/4,5/6] and kappa in[c-1/2,c+1/2].

Then the original A158 inequality holds for e1 at every0<rho<1,
0<k<=20. Signed coordinate covariance gives exactly the other five axes.
The hypothesis about completed positive certificates cannot be replaced by
candidate fits, partial surface data or positive finite-field observations.

## Proof

Since (23/5)^2>21, R^2<4/5. Thus k<=20 implies k^2R^2<320.
If33/40<=rho<1, then0<1-rho<=7/40. The already proved pi>157/50 gives

    pi^2/(1-rho)^2+6
      >(157/50)^2*(40/7)^2+6
      =401734/1225
      =320+9734/1225 >320.

This contradicts the carried necessary collision inequality. In particular
rho=33/40 and k=20 are included in this exclusion, with strict slack.
No new assertion about arbitrary shell eigenfunctions is used: the energy
condition is applied only under the assumed far-field collision.

The other two C155 exclusions imply that every possible remaining original
parameter lies in the closed rectangle

    [3/4,33/40] x [29/2,20].

This is a conservative enlargement: the actual surviving inequalities on
the first three sides are strict. On this rectangle, positivity and
monotonicity of multiplication give

    87/8=(3/4)(29/2)<=kappa=rho*k<=(33/40)20=33/2.

The six closed bands have successive common endpoints23/2,25/2,27/2,29/2,
31/2 and union[21/2,33/2]. Since87/8-21/2=3/8>0, that union contains the
entire needed product interval including its upper endpoint. Moreover
5/6-33/40=1/120>0, so every such rho is in every certificate's rho range.
The transfer theorem's frequency limit is respected because
50/3-33/2=1/6>0.

At each remaining original parameter, choose any band containing its
kappa. Its assumed positive physical observation and the exact scaling
identity give

    Re U_(rho K)(r_*e2;k,e1)
       =Re U_K(r_*e2/rho;rho*k,e1)>=epsilon_c>0.

The true outer trace is nonzero, so exterior uniqueness and Rellich exclude
equality of the full complex far fields. A shared band endpoint belongs to
both adjacent closed certificates; no gluing of their coefficients is
needed because both compare with the same unique physical solution.
Signed real coordinate permutations preserve K, the unit incident wave,
the outgoing condition and all observation directions, proving the six-axis
claim. The full pairing and complete shell trace-image consequences then
follow from PHYSICAL_CLOSURE_019.md.

## Scope and reproduction

This gives a direct global coverage proof in addition to the detailed
ledger. It does not promote an unpaid band or alter any original leaf.
The C157 physical-box theorem is unnecessary for this alternative implication;
its six original ledger responsibilities and full carrying proof remain
documented in their exact original scopes. The new proof still requires the
actual six complete physical certificates and the applied C155 proof.

scripts/direct_cover_059.py checks the rational comparisons, complete closed
band union and source binding. Its output is an arithmetic check of this
analytic argument, not a new numerical surface/observation certificate or
independent acceptance.
