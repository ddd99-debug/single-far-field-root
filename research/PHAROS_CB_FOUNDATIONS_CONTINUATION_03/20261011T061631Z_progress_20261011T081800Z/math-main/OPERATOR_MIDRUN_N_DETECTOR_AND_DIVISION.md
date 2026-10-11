# Operator midrun N derivation: detector correction and actual-source divisibility

Status: UNVERIFIED OPERATOR DERIVATION, not a native fact or a fresh independent reconstruction. Same stage20261011T061631Z and unchanged14:21:05.888300UTC stop. This note implements the user's fixed midrun TASK7d5e738b2fe59ca655973968dc236578ed979fed after the07:28 frozen mathematics was uploaded and individually read back at payload e5d27592265eafc335f7ef8bd4f23740dc52fa4a.

## 1. The natural detector's zero-limit expectation is withdrawn

The entire actual-source formula was checked against frozen round5 CONJUGATION_AND_SOURCE_AUDIT equations(10)-(13), not inferred merely from the reported detector sequence. Under a hypothetical original strict CB match, use the original complete unit-plane total field, FF4 s(R omega)=exp(ikR)F(omega)/(4piR)+O(R^-2), and c_k=k/(16pi^2). The author derivation gives, for every sphere polynomial f,

    L_v(f)=integral f dmu-M f(d),  dmu=c_k |F|^2 d omega,
    M=mu(S^2)>0.

The nonzero continuous F follows from outgoing uniqueness: F=0 would give s=0 in the connected exterior, whereas the nonvanishing plane cannot have zero trace on the original nonempty wall. This is still conditional on the hypothetical pair, not a construction.

For s_0=(1+d.omega)/2, P_N=s_0^N, we have 0<=P_N<=1 and P_N->0 except at one measure-zero point. Dominated convergence therefore gives

    L_v(P_N)=integral P_N dmu-M -> -M.

Also

    D_L=integral (1-d.omega)dmu,
    0<D_L<2M,
    L_v(P_N)<=integral s_0 dmu-M=-D_L/2,
    -M<-D_L/2.

Both strict inequalities use a nonzero continuous density on a sphere open set, not an arbitrary measure which might be an atom at either pole. For f>=0 with f(d)=0 the same formula gives L_v(f)>=0. Thus natural conditional positivity and the nonzero negative detector limit are compatible.

CORRECTION: the old wording 'desired producer L_v(P_N)->0' is no longer an unpaid estimate for THIS physical functional. It contradicts its exact already-derived representation when M>0. The same conjugation/radiation identities cannot pay it. Do not delete the atom, shift the functional, or keep the old consumer after changing the definition. A new functional needs a new exact definition, physical premise, positivity proof and consumer. A new geometric restriction must add information beyond this representation. General N remains open and active.

Frozen round5 text is preserved; this dated correction supersedes that particular exploratory expectation without altering any accepted fact. C020 is still used only in its radial-ball scope; the broader elementary decomposition was separately derived.

## 2. Actual cross-wall domain, existing symmetries and the precise scope

Use the round6 candidate's actual Green function L_z G(z,x)=-delta_x in G_-, zero COMPLETE inner Dirichlet trace and outgoing FF4 convention. For real h,

    w_h(x)=v_h(x)=-integral_Gamma- h(y) q(y) P(x,y)dS_y,
    P(x,y)=partial_nu_y G(x,y), x in Gamma+.
    A h=Im(conjugate(r)w_h), B(h,g)=w_h+gr.

Positive separation makes P smooth on the product of the two complete walls. Hence V, and A after multiplication by smooth r, are bounded between any two finite-order Sobolev spaces and compact on ordinary fixed finite-order scales. The L2 real adjoints are exactly the author's A*f=-Im(q partial_nu W_f) and B*lambda=(-Re(q partial_nu Z_lambda),Re(r conjugate(lambda))); W_f has zero inner trace, is outgoing, and has the complete outer jump -f conjugate(r). General Sobolev Riesz adjoints require their Riesz identifications. Distributional transposes retain critical-zero distributions.

Even ker A*=R1 would only prove closure Ran A=1-perp. This infinite-dimensional hyperplane cannot be the closed surjective range of a compact L2 operator: a bounded inverse on the orthogonal complement of its kernel would make the unit ball of the hyperplane compact. No exact lifting, ordinary bounded right inverse or implicit function theorem follows.

The three translations are not the full symmetry accounting. For the rigid rotations R_t about the axis through0 parallel to d, write a=c d and b(x)=a cross x. Since R_t d=d, the ORIGINAL plane is unchanged and

    U_t(x)=U(R_t^{-1}x), v=-b.grad U,
    h=b.nu_-, g=b.nu_+, B(h,g)=0,
    F_t(omega)=F(R_t^{-1}omega),
    dot F=-(a cross omega).grad_S F.

The derivative is outgoing because b.grad p=0. Rotations about parallel displaced axes differ by a translation velocity, already retained. A stabilizer can make this normal velocity zero; no independence or exhaustiveness of the four generators is asserted.

C015/M90 PartB section8 already proves fixed-F single-obstacle shape-derivative injectivity by Rellich, hq=0 and density of q!=0. It is inherited, not new progress. A symmetry of pair equality may change F; isolated equal-F pairs remain consistent with this old injectivity and C023's finite fibers.

## 3. Transverse zeros are paid; a genuine degenerate stratum has exact source moments

The ordinary rank-two zero is already paid in round6: in local coordinates r=x+iy, w=u+iv, the phase equation xv-yu=0 implies u=x a by Hadamard division and v=y a by continuity, so w=r a with real smooth a. This is not the remaining gap.

Here is a complete conditional stratum criterion in the ACTUAL boundary-control range. It introduces no genericity assumption on the whole physical trace and constructs no obstacle. Suppose on an actual outer-wall chart with real coordinates (x,y),

    r(x,y)=x^a psi(x,y), a a positive integer, psi smooth complex and nowhere zero.

Let h be a real smooth velocity on the full ORIGINAL inner wall, w_h its actual outgoing response, and assume A h=0. Since x!=0 is dense,

    beta_h=w_h/psi is real and smooth on the whole chart.

A real smooth g with w_h+g r=0 exists on this chart if and only if

    partial_x^j beta_h(0,y)=0 for j=0,...,a-1 and all y.        (N1)

Proof: if beta_h=-x^a g the jets vanish. Conversely repeated one-variable Hadamard division, with y as a parameter, gives
beta_h=x^a c, with
c(x,y)=1/(a-1)! integral_0^1 (1-t)^(a-1) partial_x^a beta_h(tx,y) dt.
This is smooth real and g=-c. The formula proves regularity at x=0 and uniqueness on a dense set.

Crucially these are not conditions on an arbitrary w. Substituting the actual full-wall Green representation yields the exact physical linear constraints

    integral_Gamma- h(z) q(z)
      partial_x^j [P((x,y),z)/psi(x,y)]_(x=0) dS_z=0,
      j=0,...,a-1, for every y.                             (N2)

Differentiation under the integral is legitimate by the fixed positive wall separation. Under Ah=0 each displayed expression is real; its imaginary part already vanishes. These are continuous whole-inner-wall control functionals indexed by the degenerate stratum. They are not automatically finite in total number or consequences of the phase equation.

The same repeated division proves the normal-crossing chart version r=x^a y^b psi, psi!=0: beta_h must have its x-jets througha-1 vanish on x=0 and its y-jets throughb-1 vanish on y=0. Divide by x^a first; the y-conditions hold offx=0 for the quotient and hence everywhere by continuity, then divide by y^b. The converse is immediate. This covers only charts admitting the displayed factorization, not all analytic germs or all physical zeros.

Strict N's full outer-wall analyticity follows from historical C055 S(B), proof sections2-6: the actual U_- exists analytically on a full neighborhood of Gamma+ and vanishes there; the critical smooth analytic-root theorem gives analytic wall charts. Thus r and w_h are analytic there. This supports further analysis of actual common analytic factors, but no general factor decomposition or analytic/smooth division theorem is imported without proof. The above elementary chart criterion only needs smooth factors and is independently proved.

FIRST UNPAID divisibility arrow: show that actual h in ker A forces (N2) on EVERY actual degenerate component, or derive a different complete characterization which handles the remaining analytic germs. Neither the original phase equation nor the local Helmholtz equation alone has paid it.

## 4. The global original-pair question is kept separate

Round6 has derived for complex lambda in the FULL L2 kernel of B*,

    k ||F_Zlambda||^2/(16pi^2)=Im integral_Gamma+ lambda Z_lambda.

Zero-backscatter and the two unweighted whole-wall identities do not remove this weighted quantity. Classifying the nonradiating part in the ENTIRE shell eigenspace leaves possible radiating annihilators. Constant adjoint and second-order constant pairing are whole-shell flux identities; they do not supply a new signed obstacle.

A positive answer to 'does every full adjoint annihilator have zero radiation?' would at most give finite-dimensional information about the range closure. The fixed original-pair exclusion remains a separate necessary consumer. This note does not make a derivative-rigidity-to-uniqueness inference. The next source-specific work must explain whether (N2), the weighted radiation condition or another genuinely additional complete-wall restriction constrains the hypothetical pair itself, rather than only a selected velocity.

## Actual status

No new native acceptance is claimed for this note or the N author proposition. The latter is in its separately assigned native review round; use actual receipt. Native X fact9186596065d1c965 is unrelated to accepting this N note. All N/X/CB/SC remain OPEN.
