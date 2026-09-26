# C083 R3 — Capped material separators retain a genuine Cauchy response

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author-side bounded support result; no verifier call. The original alternatives A/B remain unresolved.

## 1. Objects, exposure, and exact scope

The physical input is a **hypothetical** distinct admissible same-data pair at the original fixed k>0, d, and coefficient-one plane wave. Its actual total fields U1,U2 are defined on their true connected exteriors. On a bounded connected common-fluid component H, put delta=U1-U2. Equality on H is not assumed. Neither zero Dirichlet data, an eigenfunction interpretation, nor radiation is imposed on delta.

The argument below first studies a finite piece M of prospective new material lying in that common fluid. Its two genuine material faces are denoted Gamma1,Gamma2, with branch U1 installed beside Gamma1 and branch U2 beside Gamma2. Artificial caps Sigma cut the finite piece from the remainder of an attached separator. These caps lie inside the prospective material; they are **not** extra sound-soft faces. Consequently both actual branch Cauchy traces on Sigma must be retained. No flux equality is imposed between Gamma1 and Gamma2.

The explicit half-shell below is an **auxiliary exact Helmholtz model**, not either actual physical field. Its geometry is a finite separator segment, not a complete admissible obstacle. The later proof explains why it cannot be a bounded-obstacle physical field even locally. It tests precisely whether a cap-free resonance obstruction can be applied to an attached separator.

Exposure order: original input and assignment; native memory initialization; own INITIAL_JUDGMENT; COMMON_INPUT/current USER_ATTACHMENT and C082_SCOPE; then only the carrying A4_FOLLOWTHROUGH_REPAIRED_2, whose Sections 5–6 supply the already-known distinction between true wall and fluid seam. No current other-author draft was read. The lead subsequently communicated that an attached separator is the geometrically relevant case; the capped construction below had already been derived and communicated independently.

## 2. Definitions and elementary identity

Let M be a bounded connected domain with finitely many smooth boundary faces meeting along edges of surface measure zero. The original U1,U2,delta solve the equation on a neighborhood of its closure. For interior realizing functions and tests, C2 up to the boundary and the equation inside M suffice; weaker trace versions are not claimed. Decompose its boundary, up to edges, as

    boundary M = Gamma1 disjoint-union Gamma2 disjoint-union Sigma.

Use the single outward normal n of M on every face. Write L=Delta+k^2. Let C_k(M) be the set of complete trace pairs (v|boundary M, partial_n v|boundary M) for C2-up-to-boundary solutions Lv=0 inside M. This is a **relation**, not an assumed single-valued Dirichlet-to-Neumann operator. Let E_k(M) be the set of such solutions vanishing on the whole boundary. No extension through the boundary is required of an element of E_k(M).

For Lu=Lv=0, direct integration of div(u grad(conj v)-conj v grad u) gives

    integral_boundary M (u partial_n(conj v)-conj v partial_n u)=0.       (2.1)

Edges contribute no additional surface terms. This calculation is the only integration theorem used in the main capped argument. Complex conjugation can be omitted consistently to obtain the bilinear version.

## 3. Complete capped compatibility statement

### Statement

Let U1,U2 be any two solutions through M, set delta=U1-U2, and impose only

    U1=0 on Gamma1,                 U2=0 on Gamma2.                    (3.1)

Set

    g=delta|boundary M,             h=partial_n delta|boundary M,
    a=U1|Sigma,                     b=partial_n U1|Sigma,
    q=partial_n U1 on Gamma1,       q=partial_n U2 on Gamma2.           (3.2)

All of these are actual traces when the hypothetical physical pair and a proposed separator are used. In particular q is the chosen branch's physical face-normal response, not an independently selectable density.

The exact complete Cauchy test is (t,r) in C_k(M), where

    t = 0 on Gamma1; g on Gamma2; a on Sigma,
    r = q on Gamma1; q+h on Gamma2; b on Sigma.                        (3.3)

The second branch has the complete pair (t-g,r-h). Thus (3.3), together with the given homogeneous delta, is necessary and sufficient for an **interior two-branch realization with all the specified traces**. Sufficiency here is only an interior realization; it says nothing about matching the original exterior response or completing an admissible obstacle.

For every homogeneous test phi which vanishes on Gamma1 and Gamma2, the following two equations are necessary:

    integral_Gamma2 g partial_n(conj phi)
      + integral_Sigma [a partial_n(conj phi)-conj phi b] = 0;          (3.4)

    -integral_Gamma1 g partial_n(conj phi)
      + integral_Sigma [(a-g) partial_n(conj phi)
                        -conj phi (b-h)] = 0.                        (3.5)

These hold also at internal Dirichlet resonances. If phi belongs to E_k(M), its value on Sigma is zero, but its normal trace there is not deleted.

### Proof

On Gamma1 the first branch vanishes and its normal derivative is q. On Gamma2 the second branch vanishes, so the first has value delta and normal derivative q+h. On Sigma its complete traces are a,b by definition. This proves (3.3). Conversely, take a solution v with pair (t,r), set U1=v and U2=v-delta, and check each of the three pieces of (3.1)–(3.3). This establishes the interior equivalence without any spectral invertibility assumption.

Apply (2.1) first to U1,phi. Its Gamma1 term vanishes, its Gamma2 term is g partial_n(conj phi), and its Sigma term is exactly the term displayed in (3.4). Applying (2.1) to U2,phi gives (3.5), because U2=-g on Gamma1 and U2 has traces a-g,b-h on Sigma. Subtraction recovers the full Green identity for delta. It does not justify deleting either cap term. This proves all claims.

### Corollary: the strictly cap-free spectral test

Only if Sigma is empty, every phi in E_k(M) satisfies separately

    integral_Gamma1 g partial_n(conj phi)=0,
    integral_Gamma2 g partial_n(conj phi)=0.                           (3.6)

The full-boundary compatibility of g alone is weaker than (3.6). This is a statement about a closed separator with both fields defined through it. It is not asserted to hold for every attached separator or every hypothetical physical pair.

## 4. Exact resonant ambiguity and its physical limitation

### Statement and proof

In the cap-free setting, suppose at least one two-branch realization (U1,U2) with fixed delta and (3.1) exists. Then every other such realization has exactly the form

    (U1+phi,U2+phi),             phi in E_k(M).                       (4.1)

Indeed equality of the two differences means that both increments are a common function phi. It solves Helmholtz. On Gamma1 it vanishes because both first branches vanish; on Gamma2 it vanishes because both second branches vanish. These faces cover the boundary. The converse is immediate. The selected normal source changes by partial_n phi over the **whole** boundary, independently of the face labeling. Thus no arbitrary independent normal loading survives even in this interior problem.

With caps present and their complete Cauchy traces fixed, the increment instead satisfies phi=partial_n phi=0 on Sigma, as well as the physical-face conditions. In particular an interior eigenfunction cannot be added while ignoring its nonzero cap data. If Sigma contains a nonempty open smooth patch and the solutions extend through it in the connected common-fluid domain, the usual local zero-extension and Helmholtz unique-continuation argument makes the increment zero. This is exactly the already-used Cauchy uniqueness mechanism from carrying A4, Section 5, now applied to an artificial cap; it is not a new physical wall condition.

For a smooth closed M the apparent cap-free eigenfunction freedom also has a precise source meaning. Define

    Phi_k(x,y)=exp(ik|x-y|)/(4 pi |x-y|),
    S_k eta(x)=integral_boundary M Phi_k(x,y) eta(y) dS_y.

For phi in E_k(M),

    S_k(partial_n phi)(x)=phi(x) inside M,
    S_k(partial_n phi)(x)=0 outside closure M.                        (4.2)

To prove (4.2), use L_y Phi_k(x,y)=-delta_x(y) in Green's identity. Since phi vanishes on the boundary, the boundary term is S_k(partial_n phi). It equals phi(x) when x is inside M and zero when x is outside. The fundamental-solution identity itself follows by the radial Helmholtz calculation off x and the limiting flux -1 of the 1/(4 pi r) singularity. Thus no boundary-integral theorem is being used as a black box.

Consequently adding partial_n phi to a wall density in a representation W=p-S_k q, while keeping every other source fixed, changes that represented field by -phi 1_M. It preserves its exterior and far field but destroys the required zero extension inside material unless phi=0. Moreover the exterior normal derivative remains unchanged, so the modified density is no longer the physical normal derivative. This is an integral-representation ambiguity, **not** free physical loading. The argument imposes no equality of derivatives across true material and does not exclude coordinated changes of the full geometry and other sources.

## 5. Closed-shell hostile test: complete difference data can still fail

Fix any original k>0 and any a>0. Set b=a+pi/k and let M_full={a<r<b}. Define

    phi(r)=sin(k(r-a))/r,
    delta(r)=cos(k(r-a))/r.                                         (5.1)

For any radial f=w/r, (Delta+k^2)f=(w''+k^2 w)/r, so both fields solve Helmholtz on a neighborhood of the shell. The complete difference traces, with the outward normal of the shell, are

    g(a)=1/a,       h(a)=1/a^2,
    g(b)=-1/b,      h(b)=1/b^2.                                    (5.2)

The test phi vanishes on both boundary spheres and has

    partial_n phi(a)=-k/a,      partial_n phi(b)=-k/b.                (5.3)

Its face pairings with g are exactly -4 pi k and +4 pi k. Their sum vanishes, as demanded by delta's actual homogeneous equation. Each individual pairing is nonzero. Therefore no two Helmholtz fields on the full shell, radial or nonradial, can have difference (5.1), first branch zero on the inner sphere, and second branch zero on the outer sphere. Adding any common eigenfunction cannot repair the failure, because it changes neither g nor these pairings.

This is an exact counterexample to the proposed implication “a legitimate complete Cauchy pair for delta suffices for opposite zero faces.” It is not an original obstacle counterexample: a shell with both complementary regions retained already fails connected exterior, and no plane-wave field has been constructed.

For comparison, in the resonant radial sector delta=D sin(k(r-a))/r is feasible. All radial pairs are

    U1=A phi,                 U2=(A-D) phi,
    q_a=-k A/a,               q_b=-k(A-D)/b.                        (5.4)

The full difference normals determine D, and the selected face sources obey

    a q_a - b q_b = -k D.                                         (5.5)

There is one common radial parameter A, not two independent fluxes. General common nonradial eigenfunctions may also be present; none is silently excluded. In the nonresonant radial case theta=k(b-a), sin(theta)!=0, if delta=(C cos(k(r-a))+D sin(k(r-a)))/r, the radial solution has A=D+C cot(theta), and

    a q_a/k = -D-C cot(theta),       b q_b/k=C/sin(theta).            (5.6)

Thus the incompatible C component cannot be repaired by bounded radial loading as theta approaches pi. These radial statements are diagnostic identities only, not a claim about the full Dirichlet spectrum of an arbitrary shell.

## 6. Exact capped repair with all values and normal data retained

### Construction

Keep k,a,b as in Section 5. Let M_plus={a<r<b, x3>0}. Its physical face pieces are the inner and outer hemispheres, and its artificial cap Sigma is the equatorial annulus. Its circular edges are truncation edges, not asserted smooth physical boundary joins. The inherited radial width is resonant for the full shell; no assertion that k^2 is a Dirichlet eigenvalue of M_plus is made.

Put z=x3/r and

    Y(z)=-log(1+z),
    I=integral_a^b sin^2(k(t-a))/t^2 dt >0,
    c=k/I,
    w(r)=-(c/k) integral_a^r
                    sin(k(r-t)) sin(k(t-a))/t^2 dt,
    A(r)=w(r)/r.                                                    (6.1)

All these definitions are exact. On a neighborhood of the closed northern half-shell z>-1. Define

    U1=A+c phi Y,                  U2=U1-delta,                     (6.2)

where phi,delta are (5.1).

### Helmholtz and zero-face verification

The spherical Laplacian on a zonal function is

    Delta_S2 Y = (1-z^2)Y''-2zY' = 1.                               (6.3)

This follows from Y'=-1/(1+z), Y''=1/(1+z)^2. Differentiating the Volterra integral gives

    w(a)=w'(a)=0,
    w''+k^2 w=-c sin(k(r-a))/r^2.                                  (6.4)

The radial Helmholtz contribution of A is therefore -c sin(k(r-a))/r^3, while the angular contribution of c phi Y is +c sin(k(r-a))/r^3. Its radial contribution vanishes. This proves LU1=LU2=0 exactly.

At r=b, sin(k(b-t))=sin(k(t-a)). Consequently

    w(b)=-(c/k)I=-1.                                              (6.5)

On the inner face U1=0, while on the outer face U1=-1/b=delta, so U2=0. The two actual face-normal derivatives in this auxiliary model are

    q_a(omega)=-c k Y(omega)/a,
    q_b(omega)=w'(b)/b-c k Y(omega)/b.                             (6.6)

They are not equated or discarded.

### Complete cap data and exact moment cancellation

On Sigma, Y=0 and its outward angular normal derivative is 1. The outward Euclidean normal of M_plus on the cap is -e3. Since partial_n r=0 there,

    U1|Sigma=A(r),             partial_n U1|Sigma=c phi(r)/r,
    U2|Sigma=A(r)-delta(r),    partial_n U2|Sigma=c phi(r)/r,
    g|Sigma=delta(r),          h|Sigma=0.                          (6.7)

Thus every value and normal trace is explicitly fixed; no cap loading is free. Also partial_n phi=0 on Sigma. Since its area element is r dr dvarphi, each of the two cap symplectic terms in (3.4)–(3.5) is

    -integral_Sigma phi c phi/r dS
      =-2 pi c integral_a^b phi(r)^2 dr
      =-2 pi c I=-2 pi k.                                        (6.8)

On the outer hemisphere, integral_Gamma2 g partial_n phi=+2 pi k. On the inner hemisphere, integral_Gamma1 g partial_n phi=-2 pi k, so the leading term in (3.5) is +2 pi k. Both equations therefore hold exactly. The same delta that was impossible for the cap-free shell is realized once the complete caps are retained. This is a direct hostile test against treating (3.6) as an intrinsic obstruction for an attached separator.

### Why this exact repair is not a physical realization

The separator segment is not a complete smooth obstacle. More decisively, Y has a logarithmic singularity along the entire negative x3-axis. Away from the origin and that ray, (6.2) defines a single analytic continuation for all r>0. At arbitrarily large radii with sin(k(r-a))!=0, its coefficient c phi is nonzero and U1,U2 diverge as the negative axis is approached. A total field for a bounded smooth obstacle is smooth near every sufficiently distant point, so it cannot have this continuation.

For completeness, if such a physical field agreed with (6.2) on an exterior open subset, unique continuation would propagate the equality in the true exterior with the negative ray removed to a far exterior region. That region is path connected: polygonal exterior paths can be detoured in small balls around intersections with a ray, which has codimension two. At a sufficiently distant negative-axis point, smoothness of the physical field contradicts the logarithmic divergence. Hence these local branches cannot secretly be the original physical fields restricted to a pocket. No outgoing or plane-wave claim is made for them.

## 7. What changed, rejected extensions, and first real gap

The new finite-separator information is twofold. The actual full capped response (3.3)–(3.5) specifies where an additional compatibility condition must enter, and the exact construction (6.1)–(6.8) proves that dropping those cap terms creates a false obstruction. Interior resonance does not authorize arbitrary wall loading: the cap-free ambiguity is precisely a common eigenfunction, and its nonradiating layer density fails physical zero extension.

Rejected extension 1: apply the cap-free facewise spectral obstruction to every separator. The half-shell is an exact counterexample to that step.

Rejected extension 2: repair arbitrary difference data by common eigenfield loading. The closed-shell cosine example disproves this; its incompatible face values are unchanged.

Rejected extension 3: regard a common eigenfield's nonradiating surface density as an actual physical response variation. Equation (4.2) shows the resulting nonzero material field.

Rejected extension 4: promote the capped local repair to a physical obstacle pair. The complete geometry, unit plane incidence, outgoing scattered field, and globally smooth continuation are absent; the latter is explicitly impossible for this formula.

Exactly one first open arrow remains: **from an arbitrary hypothetical actual same-data pair, obtain or exclude a complete attached separator whose full cap Cauchy data equal the restrictions of those actual fields and whose finished zero wall has the required smoothness and connected exterior.** The equations here are necessary for such a choice, and the interior relation is sufficient only at its expressly stated interior level. They neither supply the complete wall nor prove that every pair admits such a choice.

## 8. Dependencies and reproducibility

New proofs depend only on direct Green integration, the displayed radial/spherical Laplacian calculations, and the explicitly stated Cauchy uniqueness fact already used in the carrying A4 proof. No retrieved paper theorem is imported. Native theorem searches were actually run and preserved; their elastic/Maxwell/Steklov returns did not carry this scalar claim. A web fallback was read for background only.

Run shell_exact_test.py with the authorized installed interpreter. It uses only the Python standard library, exact Fraction arithmetic, and symbolic polynomial coefficients for the algebraic parts; the proof above supplies the general integral identities. Its successful log is an exact algebra replay, not a scattering computation or a validated numerical certificate. The attempted SymPy import failed and is preserved in FAILED_ATTEMPTS.md; nothing was installed.

No independent review or verifier acceptance is claimed by this author packet.
