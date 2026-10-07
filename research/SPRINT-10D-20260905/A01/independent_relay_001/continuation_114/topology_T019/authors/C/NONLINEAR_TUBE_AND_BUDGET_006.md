# Actual finite trial, changed geometry, and original budgets

## Exact nonlinear residual when geometry changes

Use uncentered current geometry X with the actual same complete solver W_X; all physical traces are in its own fluid. Define

    Fstar_X=exp(-i chi*)Tr_(B_X)W_X[I*]/zeta*,
    f_X=exp(-i chi*)Tr_(B_X)W_X[p]/zeta*,
    g_X=(1-t0)Tr_(B_X)W_X[h]/zeta*,
    rj_X=Tr_(B_X)W_X[r_j].

At fixed original source representation, direct incident linearity gives the EXACT finite identity

    Fbar_X(t,u,chi,c)=beta Fstar_X
        +[t exp(-i(chi-chi*))-beta t0] f_X
        +beta(u-u*)g_X+(zeta/zeta*)sum c_j rj_X.     (C6.1)

At X=X*, Fstar_X*=0; at changed X it generally is not. In particular every derivative and Hessian of Fstar_X remains. This identity shows explicitly where freezing the anchor field on new walls would lose a leading term. Center the actual fields/sources after solving using the unique true barycenter; alternatively use consistently translated sources from the start and retain their derivative terms. No inner or outer material is evaluated through its solid.

## What the first cyclic trial costs

The identified tangent is beta ell x0. Restore both physical real walls and sources with

    H_A=h_A/beta, H_B=h_B/beta,
    du=eta_u/beta, dchi=(t0/t)eta_chi, dc=eta_c.

Here beta=1/(1+ell) and t=(t0+ell)/(1+ell). In particular for this trial the wall and u increments before finite-chart reconstruction are ell times their x0 components; the phase increment is beta ell (t0/t)x0,chi. Bounds on an identified vector do not pay these individual input changes automatically. For the partial second trial y in C4.5, the displayed 1/t0 phase entry restores to a contribution beta ell^2 (1-t0)chi'/t, not to zero. The actual source norm pays it and all mixed terms.

On a lawful fixed complex source compact, its actual first variation includes

    (1-t)exp(i chi)[du h+i dchi(m+zeta h)]
      +exp(i chi)zeta sum dc_j r_j+s(partial3-i)I,

where s is the recovered center speed and the source derivative terms proportional to current c return when c!=0. A finite source change pays the entire exponential/u product, not just this differential. At t=1 the auxiliary term vanishes and the source-parameter freedom collapses; ell=1 is only t=(1+t0)/2 and does not address that endpoint.

## Curved/segmented old-graph predictor tested

Suppose a proposed predictor takes the actual geometry, u and chi from an already existing old exact state S(s), but inserts a different original incidence parameter t with c=0. By the same whole-field linearity, with fixed denominator zeta* it has

    Fbar=(t-s)/(1-s) * exp(-i chi(s))Tr_(B(s))W_(A(s))[p]/zeta*. (C6.2)

This includes every mode. Thus merely piecing together old states with a relabeled t does not create a new exact state. At the states where the old transverse inverse holds the same argument as C005 proves the displayed plane trace nonzero. For fixed s the real phase optimization cannot reduce its norm below this amplitude mismatch. This tests an actual proposed segmented route; it does not forbid genuine new wall/parameter corrections.

A predictor obtained from finitely many old graph jets is also only a candidate. Its residual is computed with C6.1 and its actual re-solved fields. C4.4-C4.9 show why the required next cyclic coefficient is not the old Taylor coefficient. No path outside the old coverage has been shown to meet the coupled defect/remainder bound.

## Width, geometry and field accounts that remain active

The initial available width is the retained original Hinf. The C114 geometry and operator widths are Hg=Hinf-eta and Hc=Hinf-4eta, with eta=(Hinf-Dmax-sigma_min)/16. For actual nonlinear increments indexed by j,n, the old construction, if its OTHER hypotheses have been established, charges an additional 8 delta_(j,n). A finite collection of new segments still requires

    8 sum_(j,n) delta_(j,n) < Hc-Dmax-sigma_min.

No segment or recentering resets this reserve. The normal-to-meridian construction charges delta^-15 at twelve derivatives; the old full residual/constant-mode iteration uses delta^-40 and its actual e<=c delta^16 hypothesis. These exponents are source statements at their OLD uniform neighborhood. This role has not substituted them as paid constants on a new domain.

The cumulative actual embedding displacement must remain below the existing embedding/reach margins; the SUM of displacements of both walls must remain below their actual gap. The recovered center plus inner-wall displacement must retain source/generating-region clearance. Each current normal/area multiplier, its complex nonzero branch, the common fluid collar and the complete forward inverse must stay in its proved domain. Finite path length alone pays none of these without the corresponding margin comparisons.

The forward field estimate is on a fixed pulled-back TRUNCATED exterior, with the full outgoing spherical DtN and the correct incident right-hand side. The outgoing scattered field is not placed in unweighted global H1. Its restriction beyond B is compared with B's separate complete response only after the entire B trace is zero. At a nonzero residual no same-data assertion is made.

## Outcome

No curved or segmented tube has been certified outside the old sufficient coverage. No numerical radius, inverse norm, full source-specific defect ratio or nonlinear contraction constant was invented. The exact attempts C4.1-C4.13 and C6.1-C6.2 leave the actual K0/H0 correction-and-remainder estimate unpaid. New exact states: 0; new protected segments: 0; t=1/2 reached by this role: no; original p endpoint: no.
