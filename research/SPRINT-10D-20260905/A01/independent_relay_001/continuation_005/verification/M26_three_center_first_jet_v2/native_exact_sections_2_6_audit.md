# Independent audit of Sections 2–6 and the rational certificate

Run: `20260908T172415Z_3cb625146bcf`.

RH_MODE: `AUDIT_RH`. Allowed mathematical history: the current task packet
only. This audit used no prior approval as a premise. The bounded role did
not modify canonical state, branches, Goal status, memory, or the final
verification JSON. Section 7 and external citations are handled by the
root and the separate reference review.

## Scope and hypotheses

The audited statements are the specified physical field for every fixed
`k > 0`, `d in S^2`; the local open projection of the zero/rank/modulus
first-jet relaxation; the local actual zero circle; and the exact failure
of physical phase transport on the feasible Nash branch. The audit also
checks the repaired Section 6 chain-rule statement. A unit `e` perpendicular
to `d` exists in real three-space. All local calculations are at positive
radial coordinate `rho = 3`, away from every center.

## Sequential findings

### Section 2: field, scaling, and first jet

Because `|d|=1`, `|e|=1`, and `d.e=0`, the physical distances at
`x*=3e/k` are exactly `(5/k,3/k,5/k)`. Distinct centers follow from
`k>0`. Writing `C_j=k*c_j`, the cancellation of the specified factors
`exp(-i R_j^0)` against the outgoing exponential at the base point gives

- `C_1 exp(5i)=C_3 exp(5i)=(-25+5i)/4`;
- `C_2 exp(3i)=(9-3i)/2`;
- outgoing base values `((-5+i)/4,(3-i)/2,(-5+i)/4)`.

These yield `U=0`. The outgoing radial derivative is exactly
`u'=(i-1/R)u`. Its values are `(-13i/10,5i/3,-13i/10)`. Combining them
with the distance gradients gives `(U_rho,U_z)=(8i/75,i)`. Therefore the
real differential has rank one, including in the full spatial coordinates
because the azimuthal component vanishes. The physical first derivatives
have the factor `k`. The incident plane solves the Helmholtz equation
because `d` is unit; every outgoing monopole solves it off its center.

### Section 3: algebraic relaxation

The actual ratios and their moduli agree with (3.1) and (3.2). Direct
exact calculation gives `B=(325/8,45/2,325/8)`. The real Cayley map has
unit modulus, is locally invertible at zero, and has derivative `2i`
there. Positive square roots and nonvanishing local denominators make
all the displayed real and imaginary functions Nash. The `G` expressions
are the actual derivatives divided by the plane when actual ratios are
inserted. For independent phase variables, their stipulated status as
formal first jets is consistently maintained. The one rank equation is
sufficient in this axially symmetric geometry, and `G_z=i` at the base
point implies nonzero `G_z` after shrinking the neighborhood.

### Section 4: Jacobian and open projection

The independent computation recovers every entry of

```
J_phi = [ -1/4          1/2    -1/4       ]
        [ -5/4          3/2    -5/4       ]
        [ -2509/3750    5/3    -3341/3750 ]
```

Its determinant is `-104/1875`; `J_t=2 J_phi` has determinant
`-832/1875`. The ordinary analytic implicit function theorem applies.
The stated Nash argument is locally valid: choose smaller semialgebraic
coordinate boxes inside the implicit-function neighborhoods, with the
graph inside the phase box. Its graph is then exactly the semialgebraic
zero set in the product box. Analyticity plus that graph property gives
Nash components. The map from physical space to `(rho,z)` is Nash near
the base point, so the feasible projection contains a full open spatial
neighborhood. Any forced local Nash hypersurface equation consequently
vanishes identically on that neighborhood. No identification of the
feasible and physical phase branches is made.

### Section 5: second derivative and exact local circle

The exact independent two-jet calculation gives the full complex
meridional Hessian

```
[ -3/5 - (4216/5625)i          0                  ]
[          0                   3/5+(4016/5625)i  ].
```

In particular its real part is the claimed diagonal matrix. The radial
second derivatives are `(5/4+27i/100,-3/2-11i/18,5/4+27i/100)`, verifying
the real values used in the derivation.

Since `Im U_z=1`, its zero equation gives the analytic graph
`z=psi(rho)`, with `psi(3)=0` and `psi'(3)=-8/75`. With
`T=(1,-8/75)`, the real restricted function
`h(rho)=Re U(rho,psi(rho))` has

```
h(3)=0, h'(3)=0, h''(3)=-5561/9375.
```

The acceleration term vanishes because `Re grad U=0`. Analyticity gives
`h(rho)=(rho-3)^2 q(rho)` with `q(3)=-5561/18750 != 0`. Shrinking the
interval makes `q` nonzero throughout it, so `(3,0)` is the only nearby
meridional common zero. Axial symmetry therefore makes the full local
common zero set exactly the circle `rho=3,z=0`, or its local arc in a
small ambient neighborhood. A two-dimensional embedded zero patch would
be locally open in the regular surface `Im U=0`, contradicting this
isolated meridional zero. The physical second derivative has factor
`k^2`; no frequency change occurs.

### Section 6: phase mismatch and corrected kernel claim

The physical ratio law is obtained by differentiating `R^{-1}` and the
relative exponential phase `R-R0-z`, giving exactly (6.1). The three
actual Cayley velocities on `T` are
`(233/750,83/150,99/250)`. The derivative of the actual rank residual is
`5561/9375`, the negative of the real second tangential derivative.
The equality of the ratio and unnormalized rank residuals holds on real
coordinates because the plane has unit modulus.

For an additional independent check, the Taylor-polynomial script forms
the algebraic amplitude-only branch in (3.3), evaluates its spatial
constraint derivative, and solves its own differentiated feasibility
equation. It obtains

```
D_x F[T] = (-1/5, 8/75, -91363/703125)
D_T t_alg = (-320147/312000, 83/150, 180209/104000).
```

Subtracting from the actual Cayley derivative gives precisely
`(5561/4160,0,-5561/4160)`, and multiplication by `J_t` gives
`(0,0,5561/9375)`. Thus this check does not assume (6.5) as its input.

For a differentiable feasible lift, differentiating `F(x,tau(x))=0`
gives `D_xF[T]+J D_T tau=0`. Subtracting it from the definition of the
prescribed physical derivative gives the exact identity
`D_T^phys F=J(p_T-D_T tau)`. Vanishing of that derivative implies only
membership in `ker J`; injectivity gives phase transport, and transport
gives derivative vanishing by the same identity. Injectivity is proved
for the displayed branch and is not asserted for arbitrary singular
branches. The V2 correction therefore resolves the stated logical issue.

## Computation and reproducibility

Both computations use only the already installed interpreter
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`
and the Python standard library. No floating-point claims are involved.

Run from the verification workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T172415Z_3cb625146bcf/supplied_check_three_center_certificate.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T172415Z_3cb625146bcf/independent_twojet_certificate.py'
```

Raw successful logs are `supplied_certificate_rerun.txt` and
`independent_twojet_rerun.txt`. The first file reproduces the supplied
certificate output exactly. The second independently constructs distance
and outgoing Taylor series as exact degree-two polynomials in two spatial
increments and three phase increments. Derivatives of these series give
all claimed two-jet and phase-Jacobian constants. The first implementation
attempt had a Python operator-dispatch TypeError, preserved as
`independent_twojet_certificate_development_v1.py` and
`independent_twojet_development_v1_failure.txt`; the correction wraps the
scalar imaginary unit in the polynomial class. This tooling error is
unrelated to the proof and is not a mathematical finding.

## Findings and first open arrow

Critical errors in the audited scope: none.

Gaps in the audited scope: none.

There is no first unsupported implication within Sections 2–6. The
explicitly unproved broader arrow remains extraction of a Nash surface
subpatch from an arbitrary smooth/C1 zero surface; this bounded audit
neither proves nor assumes that arrow. It does not decide the original
inverse-obstacle problem or claim global absence of other zero surfaces.
