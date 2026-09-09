# Composition of the actual analytic shell and the parameter Cauchy theorem

Status: complete bounded dependency/scope argument; no new native audit,
numerical replay, Git operation, publication or Goal action. The verdict
labels M58/M59 are identifiers, not premises. The complete mathematical
texts named in INPUT_BINDING.json were read; the argument below uses their
explicit statements and proofs. No gap was found in this composition.

## 1. Precisely the family being composed

Let a<b be the first two positive zeros of j_1, at frequency one. Write
Psi=theta_x+i theta_y and U_0=j_1(r)Psi. The M58 proof in
continuation_009/analytic_gauge_precheck/PROOF.md constructs the actual
analytic five-vector beta(t) and the graphs

    r_b=b+t f_b+t^2 g_b+t^3 h_b,
    r_a=a+t f_a+t^2 g_a+t^3 h_a+beta(t) dot q,
    beta(t)=O(t^4).

They are positive, smooth, strictly nested radial spheres for all small
real t. Their enclosed balls D_a(t),D_b(t) are distinct, have connected
individual exteriors, and their intervening annulus is connected. The
actual field U_t is smooth to both whole boundaries, solves Helmholtz,
vanishes there, and has two independent real components. No connectedness
of an arbitrary pair's common exterior is being assumed or deduced.

M58 sections 7–9 identify every physical Eulerian Taylor coefficient
with one fixed canonical sequence. Coefficients mean coefficients of
t^n, not unnormalized derivatives. In particular

    U_1=W_p-U_0=(p-U_0)+V_p,
    U_2=v_2+Z^s,       U_3=v_3+T^s,       p=exp(i x_z).

The complete direct third graph h_R is retained; it is not replaced by
the later quadratic-span correction. The total U_n, rather than its
incident component, has zero regular degree-one coefficient for n>=2.
The outer higher graph coefficients vanish only for n>=4.

The single-sequence issue is discharged by the explicit prefix recursion
in the complete M48 finite-order proof, sections 4–5, as recorded in
continuation_009/borel_actual_instance/PROOF.md sections 1–2. Its step
uses only the already fixed prefix and n, with no final truncation N.
M58 compares its analytic field with that very sequence by the
first-different-order uniqueness argument. We do not select unrelated
finite-N solutions, or take a Borel realization as an analytic one.

## 2. One common complex parameter disc really exists

M58 uses radial cutoffs which vanish on one nonempty middle annular band
I. Hence its reference map T_(t,beta(t)) is exactly the identity on I,
and its Jacobian is exactly one there. On the reference closed annulus
the material field is analytic in every fixed C^m norm. M58 section 3
obtains a common complex neighborhood from the coercive inverse and the
isolated L2 spectral contour; higher Sobolev regularity upgrades the
same inverse. It does not intersect infinitely many successively
smaller C^m parameter discs.

Choose a sphere S_c and a closed spherical collar within I, with room
for a radius c_+>c in the same middle band. Shrink the finite-dimensional
analytic neighborhood once to a complex disc

    Delta={t in C:|t|<delta},    delta>0,

whose closure lies in that neighborhood. Shrink again if necessary to
preserve nonzero radial radius and radial Jacobian throughout the
reference annulus, and positive strict nesting for its real parameters.
These are C^1 open conditions controlled by finitely many uniform
smallness requirements; they do not require an m-dependent shrinkage.
All later conclusions refer to this one chosen disc, not to the full
maximal continuation domain of the analytic germ.

The physical U_t on the fixed middle collar is now holomorphic on Delta
with values in every fixed C^m norm: there it is the material field
itself. The Helmholtz identity on that collar extends from real to
complex t by holomorphic identity. The Cauchy coefficients below are
therefore defined holomorphically on this same disc without evaluating
a merely smooth physical field at a complex spatial point.

This discharges M59 section 1 directly with rho_t(c,theta)=c,
m=M=c<c_+. The physical moving surfaces elsewhere are still the actual
M58 radial graphs. If one instead uses a moving reference sphere,
M59's cofactor pullback gives the same holomorphic coefficients: for
real t Green's identity makes the Cauchy flux independent of the
homologous sphere, and holomorphic identity then extends that equality
to Delta. Only the final exact Helmholtz field is used here, not the
off-constraint spectral-frame columns.

## 3. Coefficient identification, including all initial jets

Use a real orthonormal harmonic basis, with Y_00=1/sqrt(4 pi), and put
E_l=(2l+1)!! and D_l=(2l-1)!!, with E_0=D_0=1. To avoid confusing the
radial coefficient with the five-vector beta(t), denote the radial
irregular coefficient by b_lm(t). Define the bilinear pairing

    B_c(V,phi)=integral_Sc [V partial_nu phi-phi partial_nu V] dS,

where nu points outward from the ball. Then M59's exact formulas give

    alpha_lm=B_c(U_t,y_l Y_lm),
    b_lm=-B_c(U_t,j_l Y_lm),
    d_lm=-i b_lm=i B_c(U_t,j_l Y_lm),
    z_lm=alpha_lm+i b_lm=alpha_lm-d_lm.

Thus U=alpha j+b y=z j+d h, with h=j+i y. The sign is fixed by
j_l y_l'-j_l' y_l=c^(-2). In particular alpha is a total standing
coefficient and z is the incident coefficient; they are not exchanged.

Each pairing is a continuous linear functional on the fixed collar's
Cauchy data. Therefore

    [t^n]alpha_lm(t)=B_c(U_n,y_l Y_lm),
    [t^n]d_lm(t)=i B_c(U_n,j_l Y_lm).

Here [t^n]=(1/n!) partial_t^n at zero. The right sides are exactly the
canonical standing and outgoing coefficients, including n=0,1,2,3.
Consequently [t^n]z_lm is the coefficient of the fixed canonical incident
v_n, where v_0=U_0 and v_1=p-U_0. Equality uses the whole Eulerian jet
on the collar, not only the degree-one gauge.

The M48 proof uses an orthonormal complex harmonic basis. Changing to a
real orthonormal basis is unitary in each harmonic degree, so the degree
Euclidean coefficient norm is unchanged. Max-component bounds change by
at most sqrt(2l+1), a harmless polynomial factor. Likewise normalizing
by D_l instead of E_l changes a coefficient by 2l+1. These changes
preserve both geometric estimates and supergeometric root decay.

All finite initial orders meet M59's additional hypothesis. Explicitly:

- n=0 is a single regular degree-one mode, with zero outgoing part.
- n=1 has the entire plane-minus-U_0 incident and the actual canonical
  V_p. Its A1 inner-sphere coefficients divided by h_l(a) satisfy A2
  bounds by the nonvanishing Hankel lower bound. Hence its standing
  coefficients are geometric.
- n=2 and n=3 are the original complete radial interpolations, with
  geometric standing coefficients and factorial-square irregular
  coefficients. Their fixed real graphs are not reselected.
- At every n>=4 the same interpolation estimate is propagated by the
  fixed-prefix induction. Constants and finite azimuthal support may
  depend on n; that is sufficient here.

In formulas, for each n there are finite C_n,A_n,p_n with

    ||(alpha_(n,lm))_m||_2 <= C_n A_n^l (1+l)^p_n.

Since E_l grows faster than every fixed geometric sequence, this proves

    C_n(T):=sup_l T^l ||(alpha_(n,lm)/E_l)_m||_2 < infinity
                 for EVERY n>=0 and EVERY T>0.                 (F)

No finite initial coefficient is discarded by a limsup. This is the
extra condition which fails for a constant local distant-point-source
counterexample, and it holds for this actual family by its canonical
coefficients. No estimate uniform in n has been smuggled into (F).

## 4. Unconditional outgoing convergence on the common disc

On any compact K in Delta, the fixed-sphere Cauchy data are bounded.
The exact regular Bessel estimates in M59 section 3 therefore give

    max_m |d_lm(t)| <= C_K (1+l)^p c^l/E_l,       t in K,         (O)

after absorbing fixed c-dependent constants. Here c is the one fixed
middle radius, independent of K. The exponent p can be taken fixed;
changing fixed derivative orders only changes polynomial factors and
constants. Low degrees are finite terms and require no division by a
Bessel value.

Together with the finite Hankel bounds and their uniform large-radius
estimate, (O) proves that the actual outgoing series

    s_t=sum_lm d_lm(t) h_l(r)Y_lm(theta)

is holomorphic on Delta with values in smooth fields on every fixed
real exterior compact subset of r>c. It satisfies Sommerfeld radiation
and has a holomorphic C-infinity far field on Delta. Its Taylor series
in t is precisely the canonical outgoing series on these regions.
For every r'<delta, Cauchy's parameter estimate gives

    |d_(n,lm)| <= C_(r') (r')^(-n) (1+l)^p c^l/E_l.

The regular completion J_t=sum d_lm(t)j_lY_lm is jointly holomorphic
on Delta times C3, with a density holomorphic in every smooth Herglotz
norm. This follows from the extra E_l denominator of the solid regular
wave series; it is not an assertion about the actual incident v_t.

Thus the common parameter radius for the outgoing field in a fixed
spherical exterior, its far field, and J_t is no longer an open issue.
We do not replace r>c by all r>0: each individual canonical outgoing
jet exists on r>0, but M58+M59 do not give that stronger uniform-in-order
convergence statement. Extension down to the actual inner boundary in
the physical split below is supplied by the stated gluing argument
when the entire-incidence condition holds.

## 5. The exact remaining alternative for this particular family

Let

    A_l(t)=||(alpha_lm(t)/E_l)_m||_2,
    G_R={t in Delta intersect R: limsup_l A_l(t)^(1/l)=0}.

M59's irregular-test estimate gives A_l(t)<=C_K B_K^l(1+l)^p on each
parameter compact. The exact global-entire coefficient criterion and
the already entire J_t show that the same root condition can be imposed
on z_lm/E_l. For each real parameter, it is equivalent to existence of
the unique entire incident v_t and outgoing s_t whose sum restricts to
this particular U_t in the annulus.

When the condition holds, the entire standing field
A_t=sum alpha_lm j_lY_lm exists on C3 and v_t=A_t-J_t. The outgoing
series exists for r>c, overlapping the actual shell in the fixed middle
collar above c. There, angular ODE uniqueness gives v_t+s_t=U_t.
Defining s_t=U_t-v_t on the shell agrees on that open overlap. The
union with r>c is the whole exterior of D_a(t), since c lies strictly
between every inner and outer radial graph. Both complete zero traces
are retained. Exterior Dirichlet uniqueness then makes the same s_t
the scattered field for D_a(t) and D_b(t), for this determined v_t.
Their complete complex far fields are exactly equal for that auxiliary
illumination. This is a conditional physical consequence for each good
real parameter, not a proof that a nonzero parameter is good.

The proved positive-measure propagation lemma applies to the actual
holomorphic array alpha/E. It yields exactly this dichotomy:

1. If G_R has positive Lebesgue measure, every parameter in Delta has
   the coefficient root-decay property, uniformly on all parameter
   compacts. The incident v(t,x) then exists jointly holomorphically on
   Delta times C3, with all its Taylor coefficients equal to the fixed
   canonical v_n. In particular G_R=Delta intersect R.
2. Otherwise G_R has measure zero. It still contains t=0. Other
   measure-zero sets of good real parameters are not excluded by this
   conclusion; they need not be isolated by the argument.

The composition does not select either branch. A single complex
parameter in Delta failing the coefficient criterion would imply branch
2. A positive-measure set of good real parameters would imply branch 1.
Neither has been established here for this family. Non-Herglotz behavior
of the entire quadratic jet is not a failed entire coefficient criterion.

By (F), the mixed Taylor radii

    R(T)=1/limsup_n C_n(T)^(1/n)

have the exact interpretation asserted by M59. For this actual analytic
family the common global-entire radius satisfies

    inf_(T>0) R(T) is either 0 or at least delta.

Indeed any positive common radius gives a nonzero real interval of
good parameters by the power-series root test, hence branch 1; Cauchy's
formula on every parameter circle r'<delta then gives every R(T)>=delta.
Conversely branch 1 gives those bounds directly. All boundary radii in
this assertion are open-domain radii; no convergence at |t|=delta or
at a larger endpoint is asserted. The regular completion of the
outgoing series has radius at least delta in all global spatial norms,
so replacing alpha by z cannot change this question inside Delta.

## 6. Fixed-plane and provenance boundary

These conclusions concern the same actual canonical family, not an
arbitrary replacement load or a newly chosen formal sequence. They still
do not provide a coefficient-one-plane pair or unrestricted uniqueness.
There is no conclusion at t=1 and no unproved continuation of either
the graph family or its incident to that parameter.

As a simple normalization check, whenever a global incident exists its
value at the origin is z_00(t)/sqrt(4 pi)=t+O(t^2), because v_0(0)=0
and v_1(0)=1. On a sufficiently shrunken disc this excludes the exact
coefficient-one p, which has value one there. This observation alone
does not exclude planes of arbitrary amplitude and is not presented
as a new originality claim. The complete first-pass
research/native/first_pass/global_cauchy_attack.md already proves the
stronger local obstruction for all scalar single planes and the whole
nearby shell kernel, and hence local separation of the actual plane
far fields. That full source was read for this scope comparison.
Its conclusion is local to this graph neighborhood and does not prove
the original arbitrary-obstacle theorem.

Finally, the original M58 manuscript's statement that separate incident
and outgoing radii are not supplied by the shell theorem is a historical
boundary of that single theorem. In the present composition M59 closes
the outgoing/far-field/regular-completion radius on the specified common
exterior. The particular entire-incidence growth and any route outside
the already excluded local plane neighborhood remain unresolved.
