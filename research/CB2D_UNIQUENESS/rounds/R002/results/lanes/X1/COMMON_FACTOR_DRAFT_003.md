# Common-factor endpoint test, with both real phases

Round R002, role X1, RH_MODE=RETHLAS_ONLY. This is a partial derivation and a failed construction, not an X2 proof or a physical counterexample. The positive-wavenumber two-complete-zero-arc endpoint question remains open.

## Setting and dependencies

At an exposed transverse switch, use the two actual fields only on their own fluid sides. Equality on the common unbounded exterior glues their germs on the union of those sides. Both original smooth walls have zero trace. The common exterior sector has opening alpha in (0,pi), while the union of the local fluid sides has opening 2pi-alpha. The R001 boundary-jet and two-phase-contact proofs give finite distinct orders m<n for a suitable real phase basis u,v. They do not give a full analytic germ at the vertex.

The derivations below use the equation L=Delta+k^2, k>0, smooth one-sided traces, and elementary differentiation. They do not assume either wall analytic at the vertex. In particular, a theorem about solutions in a full ball cannot be applied to fill the omitted sector.

## Lemma: regular common-zero arc identity

Let u,v be real C^3 Helmholtz solutions up to a smooth common zero arc. At a point where q_u=partial_nu u is nonzero, choose a defining function rho and write u=rho a and v=rho b. Hadamard division gives smooth a,b and a is nonzero near this point. Thus r=v/u=b/a has a smooth extension across the trace from the available side. Directly,

    div(u^2 grad r)=u Delta v-v Delta u=0.

Equivalently, away from u=0,

    u Delta r+2 grad u dot grad r=0.

Taking the trace on the regular arc gives partial_nu r=0. This equation is a consequence of the common Helmholtz equation; the cancellation of k^2 does not permit replacing u by an arbitrary harmonic function.

At the switch, grad u=0. The final trace equation becomes 0=0 and does not give a nondegenerate Cauchy condition there. The other nodal arcs of u need not be zeros of v, so r need not be bounded or even defined across all of them. The two original zero curves alone do not justify globally dividing by u.

## Conditional whole-cell rigidity, with its missing hypothesis explicit

Let G be a bounded connected Lipschitz cell, and let u,v be real Dirichlet Helmholtz solutions in G. Suppose, additionally, that r=v/u extends to an admissible weighted-energy function on all of G, that the weak identity div(u^2 grad r)=0 permits r itself as test function, and that no internal nodal-interface or boundary flux survives that test. Then

    integral_G u^2 |grad r|^2=0.

Hence r is constant on every component of {u!=0}. The assumption that the extension connects these constants across nodal interfaces, or equivalently that v=c u on one nonempty open component and unique continuation applies in connected G, gives v=c u throughout G. For the actual independent real phases this conclusion is impossible. Accordingly, any proposed application must establish the weighted test and all internal-interface behavior. Those hypotheses are not consequences of the two original wall traces. This is a conditional obstruction, not a new exclusion of actual cells.

## Failed construction: applying the elementary Helmholtz transmutation to a harmonic common factor

For a holomorphic polynomial f, put I f(z)=integral_0^z f(w)dw and

    T_k f(z,bar z)=sum_{j>=0} (-k^2/4)^j bar z^j I^j f(z)/j!.

The series converges on compact sets and satisfies 4 partial_z partial_barz T_k f=-k^2 T_k f. It has real coefficients in z,bar z whenever f has real coefficients, so its imaginary part vanishes on the real axis.

Take f(z)=z^2+a z^3 with real a!=0. At k=0, the two independent functions Im f and Im(f^2) share both nodal branches of Im f=0 near zero. At positive k, set u=Im T_k f and v=Im T_k(f^2). These remain exact Helmholtz solutions, but the second common curve is lost.

For the leading defect it is enough to write c=k^2/4. To first order in c, displacement of the zero curve of u contributes 2f times the displacement term. Consequently the trace of v on the perturbed zero curve has leading contribution

    -c Im[bar z (I(f^2)-2 f I f)].

Here

    I(f^2)-2 f I f=-(7/15)z^5-(5a/6)z^6-(5a^2/14)z^7.

On the branch Im f=0 tangent to the imaginary axis, x=(a/2)y^2+O(y^4). The displayed imaginary part is (a/10)y^7+O(y^9). Higher powers of c first affect higher total orders, so the exact leading trace for fixed k,a is

    v|_{u=0}=-(k^2 a/40)y^7+O(y^9).

For an independent exact arithmetic check at a=k=1, the actual u-zero branch begins

    x(y)=y^2/2-35 y^4/96+1561 y^6/2880+O(y^8),

and the v trace has coefficient -1/40 at y^7. The source is src/check_transmutation.js and the exact output is raw/check_transmutation_exact.json. This checks a formal Taylor coefficient by rational arithmetic, not a floating-point residual. The separately saved Python attempt was not executable in the available runtime and supplies no evidence.

Scope: this refutes the proposed preservation property of this particular transmutation. It does not refute an endpoint continuation theorem, does not exhibit a positive-k pair with both common zero curves, and does not rule out correcting the holomorphic input of v. The weaker sector-flat construction in FAILED_CONTINUATION_DRAFT_001.md retains jets but not the two zero-wall conditions and is not upgraded here.

## Literature diagnostic, not a theorem import

The native query search_004 returned Dong--Jeon--Vita, arXiv:2311.06846. The downloaded v2 is dated 8 March 2024 and numbers the relevant result Theorem 1.6. Its hypotheses are: two A-harmonic H^1 functions u,v on a full ball, A symmetric uniformly elliptic with the stated L^2 Dini-mean-oscillation derivative regularity, no critical zeros of u anywhere in that ball, and Z(u) contained in Z(v). Its conclusion is higher regularity of v/u across the regular zero set, with zero conormal derivative and local estimates. This is a regular-zero result for divergence-form equations.

The theorem statement and the complete bearing proof in section 4.3 were read in the locally extracted source. The proof first uses the nonzero gradient to make the hodograph (x',u(x)) a diffeomorphism; its Jacobian determinant is partial_n u bounded away from zero. The transformed equation has weight x_n^2 and a uniformly elliptic coefficient. Half-ball estimates and a gluing lemma then give regularity. At the X2 switch the hodograph is singular, the original domain is not a full ball, and Z(u) subset Z(v) is not known beyond the two wall arcs. These are concrete failures of applicability. Also the paper's A-harmonic equation has no k^2 term; a local reduction of Helmholtz to a weighted divergence equation would require its own positive auxiliary solution, and would not repair the three preceding failures.

Source: https://arxiv.org/html/2311.06846v2 . Local files downloads/2311.06846v2.html and .txt. No claim here relies on that theorem as a black box.

## First unpaid endpoint arrow

Two actual independent real Helmholtz phases, smooth up to both complete transverse original zero arcs on the union of their available fluid sides, imply a full analytic germ through the omitted material-intersection sector.

Neither the regular quotient identity nor the failed transmutation settles this arrow. A further global step from local germs to continuation around both complete original walls would still be needed if this arrow were proved.

## Reproduction

The symbolic computation is finite rational arithmetic: execute the saved JavaScript body using the same V8 environment, providing an output callback, and compare the resulting coefficient list with raw/check_transmutation_exact.json. Re-derive the quotient identity directly from v=ur. The source reading ranges and SHA256 are recorded separately in READING_LOG.json.
