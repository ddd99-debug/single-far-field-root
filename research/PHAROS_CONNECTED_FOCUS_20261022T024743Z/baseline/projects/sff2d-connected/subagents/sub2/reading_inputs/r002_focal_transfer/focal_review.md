# R002/L — separate bounded source/domain audit of M005

RH_MODE=RETHLAS_ONLY. This is the downstream audit requested after the independent FIRST_REPORT.md was frozen. It is not one of the two fresh full-chain reviews required for a complete N2/X2 candidate, and it does not replace a whole-problem verifier.

## Frozen object and finding

Starting file: M_ELLIPSE_FOCAL_RESTRICTION_005_START.md.
SHA-256: ef2c9d004dbfc2c79cf6b03dcce7fe2b817eb8a96a1cf9ec9dfbd0dcfd2bb96f.
Frozen at 2026-10-16T07:30:39.0199733Z before reading.
The exact downstream prompt and its hash are saved separately. The entire 88-line draft was read.

No false line was found in the stated focal restriction. In particular, one available branch value suffices to connect the full degree-two inverse image; the last-unit-circle-crossing construction keeps the other coordinate in its actual exterior; and the resulting large loop has product winding 2, contradicting the actual logarithmic lift.

An optional simpler verification of line 62 is provided below. It replaces a conformal-image explanation by an explicit ellipse inequality but does not repair a mathematical error.

## Exact statement

For any original preselected k>0 and d in S1, with coefficient-one incident plane p(x)=exp(ik d.x), let D_- be any original smooth Jordan material with cl(D_-) strictly inside the interior D_+ of a noncircular ellipse. If their complete complex far fields agree at that same k,d, both foci of the ellipse belong to cl(D_-).

The conclusion includes the possibility that either focus lies on the original inner boundary. It does not state that the focal segment lies in D_-, that D_- is convex or analytic, or that all nested elliptical pairs are excluded. No claim of novelty is made.

## Dependencies and visibility

The only analytical scattering dependency is the already fully read actual planar source construction in I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, plus the actual source/far-field pairing rederived in FIRST_REPORT.md. The entire inner density and prescribed incident plane are retained. The integer-Hankel logarithmic convention and source signs are unchanged.

The whole argument is on an explicit one-variable parameter domain. It does not need M004's determinant-properness lemma, a global irreducible analytic component, normalization, C138/C139's radial laws or any C142 field theorem. Native retrieval for the covering claim is saved in SEARCH_ELLIPSE_COVER_RETURN.json; none of the returned research theorems is used. The explicit proof below supplies the required covering fact.

All positions and orientations are allowed. After a rigid coordinate transformation x=c0+Qy, the incident wave is exactly exp(ik d.c0)exp(ik(Q^T d).y); the constant phase must be retained in the actual V, q and far field. M005 explicitly permits that retention, so no illumination is changed.

## Full reconstruction of the bearing steps

### 1. The actual quotient on the physical ellipse component

In the aligned centered coordinates let a>b>0, A=(a+b)/2, B=(a-b)/2, and c=2sqrt(AB)>0. Set
    z(zeta)=A zeta+B/zeta,
    w(zeta)=B zeta+A/zeta, zeta in C*.
For zeta=e^(it), z=a cos t+i b sin t and w=conjugate(z), so this is the original physical ellipse. Define
    O={zeta in C*: z(zeta) in G, w(zeta) in G*},
where G=C minus cl(D_-). Strict nesting puts a neighborhood of the entire unit circle inside O; hence that circle lies in one connected component O0.

Let v,h,v#,h# denote the compositions of the actual V,H,V#,H# with (z,w). Here the sharp functions are reflected before restriction. They are not obtained by conjugating a one-variable restricted function on an unrelated parameter line. Let
    P0=(z-a0)(w-conjugate(a0)), a0 in D_-.
P0 never vanishes on O0.

Equal data gives U_-=U_+ in the connected exterior of D_+, and the actual inner field is analytic across the whole outer ellipse. Thus U_-=0 on it. Also F is nonzero: otherwise its outgoing scattered field is zero and the unit plane would have to vanish on the original boundary. The exact actual-source pairing is
    integral_Gamma+ q_+ conjugate(H)ds=-||F||_2^2/(2pi)<0.
Consequently h is nonzero on some unit-circle arc.

On a complex neighborhood of that arc choose the actual physical logarithm L of P0. Holomorphic continuation from the real parameter arc gives
    v=hL/(4pi), v#=h#L/(4pi).
Hence vh#-v#h vanishes identically on connected O0. The meromorphic quotient R=4pi v/h satisfies exp R=P0 first near the arc, then throughout O0 minus the discrete zeros of h, since removing a closed discrete set from a connected planar domain leaves it path connected. Near a zero of h,
    R'=P0'/P0
on the punctured neighborhood. The right side is holomorphic, so R has no pole there. Thus R is holomorphic on all O0 and exp R=P0. Both phase identities persist by the determinant relation and holomorphic continuation.

It follows that every closed loop in O0 has
    (1/(2pi i)) integral dP0/P0=0.
This conclusion uses the actual exponential equation. It is not an inference from an arbitrary determinant component.

### 2. One exterior focus connects the degree-two preimage

Assume one focus lies in G. Since the focus is real in the aligned frame, it also lies in G*. Set
    f(zeta)=B zeta+A/zeta,
    Hbase=G* union {infinity},
    T=f^(-1)(Hbase)
on the Riemann sphere.

The map f has degree two. Its poles 0 and infinity are simple; its two finite critical points are +/-sqrt(A/B), since f'=B-A/zeta^2. The critical values are +/-2sqrt(AB)=+/-c. Both critical points are simple because f''=2A/zeta^3 does not vanish there. The value infinity is regular, with its two distinct preimages 0 and infinity.

Delete from Hbase whichever of +/-c it contains, obtaining a connected open surface B0. Deleting finitely many points preserves path connectedness: detour any compact path in local coordinate disks. Over B0, both inverse roots are locally holomorphic and the map is a two-sheeted unbranched covering. A local lift of any path cannot cease over an interior parameter time: the sphere map is proper and the target path stays in a compact subset without critical values, so a convergent lifted subsequence lies at a locally invertible point and extends the lift. Every component of f^(-1)(B0) therefore meets a fixed regular fiber.

There is at least one included critical value v_c. Choose a small circle about v_c contained in Hbase and enclosing no other critical value, and join it to the regular base point in B0. The two roots
    zeta=(w+/-sqrt(w^2-4AB))/(2B)
are exchanged by this loop because w^2-4AB has one simple zero inside the small circle. Thus the two points of the regular fiber lie in the same component of f^(-1)(B0). Every component meets that two-point fiber, so there is only one component. Restoring the critical preimages does not disconnect it, and these points lie in its closure. Hence T is connected.

This proof uses only one branch value. It is valid whether the other focus is in the material, on its boundary, or in its exterior. It does not assume a global finite covering for an arbitrary analytic curve; f is an explicit proper rational map on the compact sphere.

### 3. The last crossing pays both characteristic domains

The full unit circle belongs to T, and 0,infinity belong to T because f maps both to infinity. Removing those two points leaves a connected open Riemann surface. Since T contains a neighborhood of infinity, choose a finite continuous path in T minus {0,infinity} from a unit-circle point to a point of sufficiently large modulus.

The set of parameter times at which the path has modulus one is closed and nonempty. Its last time t_* exists. The remaining path has modulus strictly greater than one: otherwise continuity and its endpoint of modulus greater than one would force another crossing.

For zeta=r e^(it), r>1, write
    z(zeta)=(Ar+B/r)cos t+i(Ar-B/r)sin t.
Let a_r=Ar+B/r and b_r=Ar-B/r. Their derivatives are
    a_r'=A-B/r^2>0, b_r'=A+B/r^2>0,
and a_1=a, b_1=b. Hence a_r>a and b_r>b for every r>1. Therefore
    (Re z)^2/a^2+(Im z)^2/b^2
       =(a_r/a)^2 cos^2 t+(b_r/b)^2 sin^2 t>1.
This proves directly that z(zeta) is strictly outside the physical ellipse whenever |zeta|>1.

Strict nesting then gives z in G throughout the last path segment. Its w=f(zeta) coordinate remains in G* because the path lies in T and avoids the poles. At t_* both coordinates are the actual ellipse values, which are also in the respective exteriors. Consequently the whole last segment lies in O and begins on the unit circle, so it lies in O0.

Because A,B>0 and the inner material is bounded, both z(zeta) and w(zeta) tend uniformly to infinity as |zeta| tends to infinity. Thus an entire exterior disk {|zeta|>Rlarge} lies in O. Choose the path endpoint in that disk. The disk is connected and meets O0, so the whole disk lies in O0. This is the legal infinity access which the generic M004 argument did not supply.

### 4. The final winding is exactly two

On a sufficiently large positively oriented parameter circle,
    |B/zeta-a0|<|A zeta|,
    |A/zeta-conjugate(a0)|<|B zeta|.
The straight-line homotopies from z-a0 to A zeta and from w-conjugate(a0) to B zeta therefore avoid zero. Each factor has winding +1. Their product P0 has winding 2, contradicting its holomorphic logarithm on O0.

Thus no focus lies in G, and both foci lie in cl(D_-), exactly as stated.

## Scope and transfer records

| Item | Class | Paid here / limitation |
| --- | --- | --- |
| Actual planar source and reflected quotient | D1 already rederived in the first audit | Exact 2D constants, original q, unit plane and both characteristic variables; all sources retained. |
| Connected domain minus a discrete set; quotient pole removal | D0 | Applied on the explicit O0; no normalization needed. |
| Degree-two preimage connectivity | D0 direct elementary proof | Uses an included simple branch value, properness of the rational sphere map and its explicit roots. |
| Exterior ellipse image | D0 direct algebraic check | The displayed semiaxis inequality pays the second coordinate-domain obligation after the last crossing. |
| M004 global determinant normalization | NOT_USED | The new statement does not depend on its stronger component construction. |
| C138/C139 radial laws, C142 cut/ruling mechanism | D2/D3; NOT_USED | They supply no physical premise of the focal restriction. |
| Case with both foci in cl(D_-) | UNKNOWN for exclusion | The included-branch-value step fails; this is missing evidence for a stronger exclusion, not evidence of equal data. |
| General smooth/nonelliptic outer wall or nonnested pairs | UNKNOWN for exclusion | No finite-degree ellipse parametrization or legal infinity path is supplied. |

The method depends on B>0. For a circle B=0, f has degree one, the branch interchange disappears, and the large-parameter second coordinate does not tend to infinity. The proof correctly assumes a noncircular ellipse.

If both foci are in cl(D_-), the two branch values are excluded from Hbase. The proof no longer connects the sheets by monodromy. That is the exact boundary of this result. It does not authorize passage across a source boundary, even for an analytic inner wall.

## First open arrow and reproducibility

No unsupported implication was found inside the focal restriction itself. The first open arrow toward the original uniqueness target remains:

**The actual fixed-source two-wall geometry forces an incompatible source-boundary constraint or a controlled end in the cases not covered by the exterior-focus argument.**

Reproduce the explicit roots and their interchange, the last-crossing path, the strict ellipse inequality, and the two leading-term winding homotopies after rebuilding the actual source quotient. This is an exact proof audit; no numerical computation, finite-mode test or whole-target verification is involved.

Terminal verdict: CHECKPOINT

