# Alternative source probe and its exact scope

Author: max. Execution backend PHAROS. General N, CB and SC remain OPEN.

## The positive scalar-weight attempt

Read Ikehata, "On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation", arXiv:1912.05139v1, all seven pages, especially Theorem 1.2, Proposition 1.1, Lemma 2.1 and its energy proof. The paper's known containing domain may be unbounded, and its positive real supersolution at k_0 requires k<=k_0. On a bounded open set a positive supersolution exists only when k^2<=lambda_1. These are explicit hypotheses, not payments supplied by CB.

The following calculation independently identifies why an unqualified scalar positive-weight adaptation cannot handle a resonant shell. If h is real C^2 in a neighborhood of closure(Omega), positive there, and (Delta+k^2)h<=0, then for every v in H_0^1(Omega)
 integral (|grad v|^2-k^2|v|^2)
 =integral h^2 |grad(v/h)|^2
  -integral h(Delta+k^2)h |v/h|^2.
For a shell eigenfield the left side is zero and both terms on the right are nonnegative. Thus v/h is constant; its zero boundary trace makes it zero. Therefore existence of this positive weight would remove the entire nonzero shell eigenspace, not select the physical coefficient vector. It is unavailable precisely in the nontrivial resonant case the task requires.

Trying the actual source p as a complex nonvanishing weight preserves phase but loses positivity. For phi=v/p,
 div(p^2 grad phi)=0,  phi|boundary Omega=0,
so
 integral p^2 |grad phi|^2=0.
The coefficient p^2 has varying complex phase. Replacing it by |p|^2 is invalid. In the equivalent gauge equation
 Delta phi+2ik d.grad phi=0,
the exact energy identity is
 ||grad phi||_2^2=2ik integral conjugate(phi) d.grad phi.
The right side is real but not of a coercive opposite sign. In fact for any shell eigenfield one has integral conjugate(v) d.grad v=0: test the Dirichlet equation against (d.x)v and use
 (Delta+k^2)((d.x)v)=2d.grad v.
It follows that integral conjugate(phi)d.grad phi=-ik||v||_2^2 and
 ||grad phi||_2^2=2k^2||v||_2^2.
Thus the source gauge is perfectly consistent with every shell eigenfield; it supplies no contradiction.

This is a failed adaptation of a precise mechanism, not an exclusion of all possible source-sensitive weights. A successful weight would have to use the full source condition to gain a sign that is not valid for all of E.

## An actual phase-sensitive adjoint separator under common symmetry

The completed candidate is SYMMETRY_SOURCE_STATEMENT.md with its full proof in SYMMETRY_SOURCE_PROOF.md. Its source map A=S_+N_+ is injective and equivariant under every actual common rigid symmetry of the two walls. If Av=p, the entire orbit representation of the fixed plane must embed in the complete complex shell eigenspace. Any finite combination of those symmetry actions that annihilates E but not p gives an explicit adjoint evaluation separator:
 lambda(f)=(sum_j c_j T_{R_j}f)(x_0).

This keeps phase, coefficient one and the whole interior source condition. It does not obtain extra measured columns: the orbit follows from an explicitly assumed geometric covariance. The available scope is common-axis rotation with oblique fixed d (infinite orbit) and finite-group shell-sector deficiencies, including missing parity under central inversion. Handles and full multiplicities are allowed within those scoped classes.

The mechanism is classical covariance plus Schiffer finite multiplicity. It is not advertised as new worldwide mathematics. It supplies an independently checkable scoped positive source restriction following the atom limitation, but it does not improve the universal N arrow. With trivial common symmetry, the orbit has one point; the representation condition then says only that E is nonzero. For an axial incident direction in an axisymmetric pair, the continuous rotational orbit also has one point. No symmetry or spectral-sector absence follows from CB.

## First remaining arrow

For an arbitrary original legal strict nesting pair, construct an independently justified linear functional lambda on interior Helmholtz fields with lambda(AE)=0 and lambda(p)!=0. The symmetry candidate constructs one only when its stated additional hypotheses hold. Choosing an orthogonal projection onto the complement of AE and then asserting its value on p is nonzero merely restates the original question.

The accepted abstract flux classification 4438cebb4584682f makes a different limitation precise: sign conditions and forward-detector boundedness do not create this source separator. Its drift example is a logical test in a polynomial algebra, not a new mode/radius/obstacle construction.

No numerical computation, new physical illumination, target counterexample search, topology repair or external contact occurred.

