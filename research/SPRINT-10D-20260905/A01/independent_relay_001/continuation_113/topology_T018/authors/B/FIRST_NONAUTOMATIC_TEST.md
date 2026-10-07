# B first nonautomatic test — actual finite-source response and off-zero projection

AUTHOR calculation, not acceptance. C113 / c018_topology/T018. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; requested model gpt-6-astra, effort ultra, backend UNKNOWN. Same shared ACTUAL_TUBE_AND_SOURCE.md definition001; same C111 S*=S(tau/4), no substitute base. No descendant or mathematical service request. This is an early partial derivation; carrying original-source reading continues.

## 1. Exact finite source law before any new inverse

Write the uncentered entire sources as q0=e^(i chi)(m+zeta h), Q_j=e^(i chi)zeta r_j, zeta=u+i/10. Here m=-iH0(a)j0, h=-iH3(a)j3 P3 and r_j are exactly the fixed functions in the shared definition. For each actual A in U let V_A[f]=f+P_A[-Tr_A f], a COMPLEX-linear whole outgoing-response map. For a fixed A and B, each of its field, wall-trace and normal-trace evaluations obeys

    e^(-i chi)V_A[I]=(1-t)V_A[m]+(1-t)zeta V_A[h]
                 +zeta sum c_j V_A[r_j]+t e^(-i chi)V_A[p].       (1)

This uses five actual complete fields, NOT a five-mode approximation. Every one has the full angular spectrum. In particular all c_j DQ_j are retained. Moving A changes all five fields; moving B changes every evaluation and its normal. The true barycenter transformation is performed once afterward.

For two source/control points at the SAME geometry the exact difference is the linear combination of the five fixed response fields with coefficient differences

    -(t-t*),
    (1-t)(u-u*)-(t-t*)zeta*,
    zeta c1-zeta* c1*, zeta c2-zeta* c2*,
    t exp(-i chi)-t* exp(-i chi*).                       (2)

Thus any legitimate field/trace norm has a directly checkable upper bound by the sum of these five absolute coefficients times the corresponding actual response norms. This is not a full section derivative and assumes no new real inverse. The remaining problem is to pay those response norms and their GEOMETRY variations on the chosen complex domains.

## 2. The normalized u problem contains actual eta_A/t AND eta_B/t

At fixed geometry, division by zeta gives the exact diagnostic identity

    partial_u[e^(-i chi)Tr_B V_A[I]/zeta]/t
       =-[(1-t)Tr_B V_A[m]/t+e^(-i chi)Tr_B V_A[p]]/zeta^2. (3)

This is a complex field identity before any REAL projection; complex division must never be pulled through the real inverse. As in the fully read C112 B004, the outgoing comparison phi0(r)=-sin(r-a)/(ar) yields

    Tr_B V_A[m]/t=-(eta_B/t) sinc(eta_B)/[a(b+eta_B)]
       + E[(eta_A/t) sinc(eta_A)/[a(a+eta_A)]], E=Tr_B P_A. (4)

The uncentered source center is the origin; in the once-centered frame it is -z e3. Thus eta_i are source-centered radial deviations, not radii about the new barycenter. The comparison is legitimate only with this singular center inside A. Formula (4) retains every mode and both wall deviations. In a normed multiplier algebra, for e_i=||eta_i||<r_i (r_A=a,r_B=b), the scalar multiplier has bound

    ||sinc(eta_i)/[a(r_i+eta_i)]||
      <= sinh(e_i)/(a e_i(r_i-e_i)),

with its continuous value at e_i=0. A geometry tube independent of t gives eta_i/t costs of order rho_geometry/t in addition to the old eta_i*/t. It does not inherit the section-specific eta_i=t W_i law.

## 3. Off-zero residual times projection/normal variation

At a current actual state put F=e^(-i chi)Tr_B U, b=e^(-i chi)partial_n U and use the literal old real projection Rf=Re f-(u/v)Im f, Sf=Im f/v, v=1/10. Let b_R=Rb, m_b=Sb/b_R and J_b=S-m_b R. At fixed u, differentiation in a geometry direction gives

    D(J_b F)=J_b DF-[J_b Db/b_R] RF.                    (5)

The second term vanishes at the old exact zero and is present at off-zero candidates. For a genuine normal B variation h, holding A and the incident fixed, the actual field does not vary, and

    DF=b h,
    Db=e^(-i chi)[-h(H_B partial_n U+(Delta_B+1)Tr_B U)
                          -grad_B h . grad_B(Tr_B U)]. (6)

Hence J_b DF=0 but the final first-order term in h survives inside (5). A small C^0 residual does not control it on the same coefficient norm. A physical normal graph avoids tangential transport in DF but does NOT eliminate differentiation of the current normal in Db. Fixed-anchor projection removes this particular D J_b term only after proving the equivalent full recovery and weighted-flux constant; it is not silently substituted here.

For phase variation with geometry fixed, actual finite-source linearity gives F_chi=-it f_p and b_chi=-it b_p, where f_p=e^(-i chi)Tr_B V_A[p], b_p=e^(-i chi)partial_n V_A[p]. Therefore

    partial_chi(J_b F)=t[J_b(-i f_p)-(J_b(-i b_p)/b_R) RF]. (7)

The phase t factor survives off zero, WITH its residual term. It does not remove (3)–(4), geometric transports, or u-dependent normalizers.

## First open arrow and continuation

First open arrow: derive actual full-response/ordered-coefficient variation bounds for this SAME U, on paid analytic widths and including (5)–(6), sufficient for the old anchored full joint defect to be <1. No such inequality is yet asserted. The unchanged old domain is not shrunk; no new protected region, exact state, M3 or disappearance of (1-t)q is claimed.

Read basis at this checkpoint: full task/shared definition/boundary; full C112 A001/A003/A004, B001–B004, C001–C002, audit statement/bindings. Further mandatory A002/C003–C005 and exact old carrying scopes are being read. No old review verdict is used as a premise. Reproduction is substitution in the given source law, outgoing uniqueness for (4), and differentiation of the real projection and physical normal. No numerical claim or external theorem is imported.

## Append-only synchronization to shared definition002

The common geometry norm is henceforth on H_g=H_infinity-eta, not an assumed neighborhood beyond closed H_infinity. Hc and sigma(Q) are unchanged. The anchor has the required extension at this strictly interior annulus. All subsequent bounds use U002 with the declared epsilon_ang,delta<=eta/4 reserve. Earlier draft wording is retained as provenance, not as a carrying stronger regularity assumption. Formula(6) identifies a term; it does not alone prove unboundedness of every possible equivalent full joint formulation.
