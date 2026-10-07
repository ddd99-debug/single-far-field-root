# C011 — independent check of the actual A015 trial and B006 pairing

AUTHOR_RESEARCH, same finite role and SAME B=ball(7/k), original p, actual origin-enclosing A. A014/A015 and B006/B007 were read FULL after C010 was saved. C010's independently tested sequential projection remains an attempt record; the selected comparison below uses A015's fixed eta=k HALF-STEP pair exactly, with no new parameter or source.

## 1. The selected real trial and the off-zero cancellation

Use A015's definitions v=V_B|A, a=partial_nuA U_A, b=partial_nuB V_B, F=U_A|B, N=Lambda_B F, tilde_b=b+N, E=Tr_B P_A and G=G_B. Set

    h_A=-(1/2)Re(conj(a)v)/(|a|^2+k^2),
    h_B=-(1/2)Re(conj(b)F)/(|b|^2+k^2),
    r_A=v+2a h_A, r_B=F+2b h_B,
    e=(r_B-E r_A)/2, delta=f_A-f_B=GF.

Both speeds are real and smooth even at normal zeros. Since Ev=-F, independent substitution gives

    dot F=-F+e+h_B N,
    dot delta=-delta+G e.                               (C11.1)

The mixed product G(h_B Lambda_B F) has NOT vanished from the physics: it occurs in the moving trace and is subtracted by differentiating its outgoing continuation. A015 uses the OWN b, so this cancellation is exact. One must not add the mixed term a second time to its far-field defect. By contrast the trace-targeted trial in C010 has a different outer speed and retains that term in its far-field defect. These are two explicitly different trials on the same fields, not contradictory formulas.

The exact algebraic identities for r_A,r_B, including A015.5, check. Pointwise decrease of a boundary preimage is not a far-field contraction through the nonlocal complex map E. Every entire normal-zero defect remains.

## 2. Paid moving-wall size bound for THIS fixed trial

C010's all-degree sphere estimates give

    ||G phi||_L2(S2)<=||phi||_L2(B),
    ||Lambda_B F||_L2(B)<= (8k/7)||F||_L2(B)+||grad_B F||_L2(B).

Because |h_B|<=|F|/(4k), the selected trial satisfies the ACTUAL conditional quadratic bound

    ||h_B N||_L2(B), ||G(h_B N)||_L2(S2)
       <= ||F||_infty/(4k)
           [(8k/7)||F||_L2(B)+||grad_B F||_L2(B)].        (C11.2)

The commas mean each norm obeys the same upper bound. No lower bound on b was assumed. All surface-area factors were paid in C010. This bound depends on a STRONG norm of the actual trace, not merely ||delta|| or an internal source norm.

A015.12-A015.13 also check independently in its declared unit-sphere angular Sobolev norms. The complete DtN multiplier satisfies |lambda_l|<=k+(l+1)/R. The actual coefficient c_B=conj(b)/(|b|^2+k^2) is smooth with denominator at least k^2; all its fixed-order norms have factorial-series bounds from the actual b. Thus the stated quadratic Hs estimate with one derivative on F is valid with fixed constants depending on k,s and this sphere. It is conditional: no small actual H(s+1) trace has been established.

## 3. Complete NORMAL response and actual area factor

To check that the value calculation has not hidden a Cauchy defect, let W_t=U_(A_t)-U_(B_t) in the true common far exterior. On the moving B_t its value is F_t and its material-outward derivative is N_t=Lambda_(B_t) F_t. Pull both to the old B by the normal graph; dots here mean those material derivatives. No continuation of the CHANGED B field into A is used.

At the base, the Eulerian W derivative is outgoing and has boundary data dot F-h_B N. Therefore

    dot N=Lambda_B(dot F-h_B N)
             +h_B partial_nu^2 W-grad_B h_B.grad_B F.

Helmholtz on the actual sphere gives

    partial_nu^2 W=-(2/R)N-Delta_B F-k^2 F.

Substituting(C11.1) cancels the same Lambda_B(h_B N) term and yields

    dot N+N=Lambda_B e
         -h_B[(2/R)N+Delta_B F+k^2 F]
         -grad_B h_B.grad_B F.                          (C11.3)

The last term is the change of the NORMAL, dot nu_B=-grad_B h_B; the2/R term is actual curvature. Neither may be deleted at F!=0.

For the normal-density pullback, the area Jacobian has dot J_B=2h_B/R. Thus the corresponding exact expression is

    d/dt[J_B(t)N_t] at0+N
       =Lambda_B e-div_B(h_B grad_B F)-k^2 h_B F.        (C11.4)

Here the curvature term cancels the AREA variation; it does not disappear from the normal function(C11.3). These two quantities must not be conflated. On A the curvature is its own actual div_A nu_A and all actual normal variations remain.

For any fixed integer s>=3, the same known sphere coefficient and ordinary product bounds consequently give a conditional estimate of the form

    ||dot F+F-e||_Hs <= C_(s,k)||F||_H(s+1)^2,
    ||dot N+N||_H(s-1)
       <= C_(s,k)||e||_Hs+C'_(s,k)||F||_H(s+1)^2.        (C11.5)

Use declared pullback norms on the fixed sphere; radius factors are absorbed in these fixed constants. The first term of the second estimate costs the one derivative of Lambda_B, and the Laplace term costs two derivatives before measuring H(s-1). There is no inverse-Cauchy estimate. This pays the ordinary mixed and normal bookkeeping conditional on STRONG trace control; it does not bound e or the actual A-speed geometry cost, nor any finite-path remainder.

## 4. Exact actual signed energy test for A015

One can locate the missing source coherence more precisely than 'a norm is unknown'. Use REAL Hilbert inner products (u,w)_D=Re int_D u conj(w), with actual surface measure on a wall and angular measure at infinity. Let G_A=G E be the actual A-Dirichlet-to-far-field map, and define its fixed-domain radiation Gram operator Q_A=G_A*G_A; similarly Q_B=G*G. These are positive operators of the actual complete forward problems, not fabricated loads.

Define the real pointwise operators

    H_a u=a Re(conj(a)u)/(|a|^2+k^2),
    H_b u=b Re(conj(b)u)/(|b|^2+k^2).

They are nonnegative real self-adjoint contractions; normal zeros cause no division. The physical velocity fields are

    dot f_A=(1/2)G_A H_a v,
    dot f_B=(1/2)G H_b F,
    delta=-G_A v=G F.

Therefore the EXACT derivative of the complete far-field energy is

    (1/2)d/dt||delta||^2
      =-(1/2) C_actual,
    C_actual=(Q_A v,H_a v)_A+(Q_B F,H_b F)_B.            (C11.6)

Equivalently, put

    alpha_A=Re(conj(a)v), zeta_A=Re(conj(a)Q_A v),
    alpha_B=Re(conj(b)F), zeta_B=Re(conj(b)Q_B F).

Then

    C_actual=int_A alpha_A zeta_A/(|a|^2+k^2)
                  +int_B alpha_B zeta_B/(|b|^2+k^2).     (C11.7)

These are the SAME actual traces and actual radiation operators. On the current sphere, Q_B has the complete positive multiplier

    1/[k^2R^2 |h_l(7)|^2],

including every degree and degeneracy. Positivity of Q_A,Q_B and of H_a,H_b separately does not assert positivity of the paired products in(C11.6); they have not been shown to commute or to align on the actual v,F. No abstract bad matrix is substituted for these physical operators, and no negative actual value is claimed.

The old optical identities control integrals of Im(conj(a)v) and Im(conj(b)F), whereas(C11.7) needs the full radiative real correlations zeta_A,zeta_B. No positive lower bound for C_actual has been obtained. Thus even infinitesimal descent of the selected trial remains unproved. A positive C_actual would still be weaker than the strong defect/geometry and finite-remainder bounds needed for a controlled finite wall step.

This is the first unpaid actual scalar test of the selected trial, equivalent by(C11.1) to Re(delta,G e)<||delta||^2. It is not a new optical theorem or a proof that the trial fails.

## 5. B006 comparison on the SAME source

B006's full Green signs, J=kG*G normalization and off-zero transport check. Its constant inward infinitesimal outer velocity has a favorable signed mixed correlation at the fixed sphere because all Re(lambda_l)<=-1/R. This does not select a new radius. Its own complete source test then requires

    Im[conj(a)(V_B+H partial_R V_B)]=0 on ALL A,

with the full zero-normal/divisibility cases. The normal derivative of the parameterized sphere identity indeed gives P_B(bH)=-H partial_R V_B, so this particular continuation is explicitly paid. The scalar optical condition fixes or excludes H through Re(partial_R f_B,delta), but does not cancel the full pointwise function. B006 correctly stops there and does not claim a compatible real h_A has been found. Its signed favorable direction does not fill the missing coherent e estimate of A015.

## Bounded outcome

All off-zero value/normal/area terms of A015 have been retained. The mixed and normal corrections have honest conditional forward estimates. The actual unsigned coherent e and its strong geometry costs remain unbounded at the needed scale, and the exact energy correlation C_actual has no paid sign. No useful actual contraction, protected step, new wall, near-root or CB/SC terminal result is established. This is missing evidence, not a source-independent impossibility theorem.

No alternate source, radius scan, pointwise normal lower bound, hidden-fluid equality, truncated spectrum, numerical computation, helper or verifier was introduced. No further routine identity is proposed as a replacement for the missing actual gain.
