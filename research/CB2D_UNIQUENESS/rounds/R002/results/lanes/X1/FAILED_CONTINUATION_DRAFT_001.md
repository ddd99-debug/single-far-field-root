# X1: failed complete-graph continuation draft and exact endpoint stress test

RH_MODE=RETHLAS_ONLY. Round R002. Author X1. No whole-target verifier.
Status: incomplete author proof attempt; no X2 exclusion is claimed.

## Target, hypotheses, dependencies

The intended theorem is X2: no distinct nonnested pair in the original CB2D class can have the same complete far field for the same preselected unit plane wave. The original fields U_j=p+s_j are used only in their own connected exteriors. Equality U_1=U_2 is initially available only in their common unbounded exterior E.

The full required input and exact reading hashes are in READING_LOG.json. We use R001 B/BOUNDARY_JET_PROOF_001 §§1–8, ROOT_TWO_PHASE_CONTACT_001 with ROOT_ERRATA_001, C/EXPOSED_GEOMETRY_DRAFT §§3–8, and C/ACTIVE_FILLED_CELLS §§1–8 as scoped dependencies. No conclusion of a theorem-search hit is imported. The global source formula uses the normalization in the authoritative input, not an additional incident field.

## Proposed proof, preserved in full

1. Equality of the far fields gives U_1=U_2 on E. The exposed switch set X is finite and transverse; the filled envelope is a finite piecewise smooth Jordan curve, with all hidden common-fluid components retained in the complete Q_j.
2. At x in X, let the E sector have opening alpha in (0,pi). Each actual U_j is smooth from its fluid side. Their derivatives of every order agree at x, since the derivatives agree in E and have one-sided continuous limits.
3. The local fields therefore glue on the union of the two local fluid sides. In tangent coordinates the union has opening 2pi-alpha. This is a genuine Helmholtz solution on that curvilinear sector. It vanishes on the two exposed half-arcs, which are real analytic away from the vertex because each lies in the other field's true interior fluid.
4. **Proposed but unpaid:** matching full jets and the two zero half-arcs force a real-analytic Helmholtz germ in a full neighborhood of x. Such a germ would also identify the continued fields in the omitted material-intersection sector.
5. **Further unpaid:** continue these germs around both complete original walls, prove every endpoint remains legal, identify any resulting branch on hidden overlap components by a justified continuation path, and remove all remaining singularities. Finite connectivity of the exposed graph alone does not perform any of these operations.
6. If a single entire Helmholtz field U were eventually obtained, with U-p outgoing in the full plane, then entire outgoing uniqueness would yield U=p. A nonempty original zero wall would then contradict |p|=1.

Steps 1–3 and the conditional last step are justified. Step 4 is the first unsupported implication. Even proving step 4 alone would not pay step 5. In particular, equality of the two fields on a disconnected hidden overlap is never inferred from equality on E. A circuit in the real exposed graph is not asserted to be a radial deck loop in a complexification.

## Exact countertest to the weaker jet-only implication

This construction refutes the statement that a solution of the constant-coefficient Helmholtz equation on a sector of opening greater than pi, smooth to its vertex with a nonzero finite leading jet, must continue analytically through the vertex. It does **not** refute step 4 with every two-wall/two-phase hypothesis included.

Fix any k>0. Put

S={z=re^{i theta}:0<r<r_0, |theta|<3pi/4},  F(z)=exp(-z^{-1/2}),

using the branch with |arg z|<3pi/4. Since cos(theta/2) is uniformly positive on the closed sector, F and every derivative decay faster than every power of r as r tends to zero. Thus F extends as a C-infinity function, flat at the vertex. Define the radial holomorphic primitives

I^0F=F,  I^{n+1}F(z)=integral_0^z I^nF(zeta) dzeta,

along the straight radial segment in S. They satisfy d(I^{n+1}F)/dz=I^nF, and

|I^nF(z)| <= r^n sup_{0<=t<=1}|F(tz)|/n!.

Define

V(z,bar z)=sum_{n=0}^infinity [(-k^2/4)^n bar z^n I^nF(z)/n!].       (1)

The series and every derivative converge uniformly on compact sub-sectors up to the vertex. Flatness follows termwise using the preceding bound, with arbitrary powers of r for F and its derivatives. In Wirtinger coordinates,

partial_z partial_barz V = -(k^2/4) V,

so (Delta+k^2)V=0 on S. Along positive real r, F(tr)<=F(r), hence

|V(r)-F(r)| <= F(r) sum_{n>=1}(k^2 r^2/4)^n/(n!)^2.

For sufficiently small r the last sum is less than 1/2. Therefore V(r) is nonzero, although all jets of V at zero vanish. An analytic extension across zero would have zero Taylor series and would be identically zero near zero, a contradiction.

To obtain a nonzero finite leading jet, set

A(x,y)=sin(kx)+i sin(ky),  T=A+V.

Then T solves the same equation on S and has exactly the full Taylor jet of A at zero. Its real phases are locally independent because their first-order jets kx and ky are independent. If T extended analytically through zero, subtracting the entire A would analytically extend V, which is impossible.

Choose overlapping angular half-sectors S_1=(-pi/4,3pi/4) and S_2=(-3pi/4,pi/4). Their union is S and their intersection has opening pi/2. The restrictions of T give two actual constant-coefficient germs on these sectors, equal on the overlap and with identical full finite-order jets at the vertex. They still do not extend across the omitted sector. This stress test does not impose zero trace on the entire lines bounding the two half-sectors, so it is not a local scattering configuration, an X2 counterexample, or an original physical counterexample.

## What remains after the countertest

The two original zero-wall conditions, beyond mere matching jets, would have to supply the missing endpoint rigidity. The test explicitly leaves that stronger question unresolved. No claim that the stronger question is false is made. A later route must either prove that rigidity with the full common-zero hypotheses, or bypass endpoint continuation with a source-specific global identity.

## Reproducibility and limitations

Check the bound for the repeated radial primitives; differentiate (1) and shift the summation index; compare V with F on the positive ray; and use analytic Taylor uniqueness. This is an exact convergent-series construction with no numerical computation. It is independent of spectral truncation or physical matching optimization. All singular, tangential, and hidden cases in the original problem remain governed by the full R001 reduction; none is eliminated by this failed draft.
