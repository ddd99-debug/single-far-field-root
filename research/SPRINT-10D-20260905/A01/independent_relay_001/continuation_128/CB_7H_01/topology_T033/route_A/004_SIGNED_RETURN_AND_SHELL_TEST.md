# A004 — signed return mass and full-shell countertest

AUTHOR_RESEARCH. Two attempts to strengthen A003 without replacing Q by a
positive kernel. Neither attempt currently excludes the variable phase lock.

## 1. Exact source-weighted signed return, with its scope visible

Suppose actual stationarity holds and, for this subsection ONLY, that the
whole B source admits b_B=beta_B bar(q_B) with bounded real beta_B. This
global representation is an additional regularity/domain condition: it
does not follow at normal zeros simply by dividing. On a nonzero-q_A patch
put b_A=beta_A bar(q_A) and define the actual complex weight

    w_x(y)=Q(x,y)bar(q_B(y))/bar(q_A(x)),
    v_x=Re w_x, t_x=Im w_x, r_x=1-2c beta_A(x).

The full joint-source equations give FOUR real equations:

    integral v_x=r_x, integral beta_B v_x=beta_A(x),
    integral t_x=0,   integral beta_B t_x=0.              (4.1)

In particular integral (beta_B-beta_A(x))v_x=2c beta_A(x)^2.
This has a nonnegative right side, but v_x is a genuinely signed physical
return weight, not a probability density.

Let m=essinf beta_B, M=esssup beta_B and Delta=M-m. For F!=0, a legitimate
global representation cannot have Delta=0, by the actual source-domain
argument. Put N_x=integral (v_x)_- and P_x=integral (v_x)_+. Then

    P_x-N_x=r_x,
    m r_x-Delta N_x <= beta_A(x) <= M r_x+Delta N_x.

Consequently

 N_x >= max(0,-r_x, [m r_x-beta_A(x)]/Delta,
                         [beta_A(x)-M r_x]/Delta).       (4.2)

There is also the directly available upper bound

 N_x <= (L_x-r_x)/2,
 L_x=integral |Q(x,y)||q_B(y)|dS_y / |q_A(x)|.            (4.3)

This is an explicit necessary negative-return-mass budget with both
actual source phases. It is useful as a test at a genuinely specified
pair; neither side is a universal constant. The imaginary constraints
in (4.1) remain, and cannot be dropped when checking a candidate.

The phase polar constrains grad beta_j relative to grad arg(q_j) on each
wall. It supplies no upper bound on N_x or L_x and no ordering between
beta_B(y) and beta_A(x). The radiation congruence Q K_B Q*=K_A controls a
different Hilbert form and does not bound these pointwise signed masses.
Thus a proposed inference from the derivative signs to violation of (4.2)
is unproved. A free signed kernel would not refute it physically; no such
kernel is used as a constructed physical counterexample.

If normal zeros prevent the global beta_B representation, return to A003's
undivided D. In particular one cannot silently discard a possible b_B on
the zero set of q_B or presume that set has measure zero.

## 2. A different full-shell real/imaginary energy test

Let u=U_A in the connected shell Omega=B minus closure(A), and f=u|B.
Write Lambda_B=L_B+iK_B, with L_B,K_B real symmetric. Define

    g=partial_nuB u,
    r=g-L_B f=q_B+iK_B f.                               (4.4)

The pair (f,g) belongs to the COMPLETE real shell Cauchy relation with
u=0 on A. At a shell eigenfrequency this is a relation, not an assumed
single-valued DtN. All resonant kernel components of u and g remain.
Green's identity has zero imaginary interior energy and zero A value,
so

    Im integral bar(f)g=0,
    Im integral bar(f)r=0.                              (4.5)

The actual B adjoint gives K_B f=-ic beta_B q_B where the beta expression
is legitimate. Before dividing, B stationarity is exactly

    Re[ r overline(K_B f) ]=0.                          (4.6)

Indeed q_B=r-iK_B f, and the second term contributes a purely imaginary
product. Equations (4.4)-(4.6) retain the actual inner field and the actual
outer normal; r is not a freely chosen two-phase source or eigenfield.

On a region where beta_B is nonzero, (4.4) and the stationary equation give

    r=i tau K_B f, tau=1+1/(c beta_B).                   (4.7)

If this equation is meaningful globally with integrable products, (4.5)
therefore requires Re integral bar(f) tau K_B f=0. It is tempting to infer
a sign from tau and K_B positive. The actual expression is the quadratic
form of (M_tau K_B+K_B M_tau)/2. Neither positivity of K_B nor a sign of
tau alone proves positivity of this anticommutator; they do not commute.
The missing object is the actual full radiation-weighted multiplier
commutator. No finite-dimensional matrix is substituted for the physical
operator to claim a physical counterexample.

There is a genuine conditional norm estimate, with no false uniform
coercivity. For a real constant tau_0 and a legitimate global tau,

 |tau_0| c||F||^2
       <= ||tau-tau_0||_Linfinity ||f||_L2 ||K_B f||_L2.  (4.8)

This follows by subtracting tau_0 in the exact zero quadratic form and
using integral bar(f)K_B f=c||F||^2. Thus a sufficiently small ACTUAL
variation relative to these full norms would be excluded. No uniform
upper bound for the actual ratio ||f||||K_B f||/(c||F||^2) has been
established; positivity of the smoothing K_B alone does not supply one.
No small-F stability, near-constant source neighborhood, or geometric
correction follows. The surviving derivative lock does not pay (4.8)'s
variation estimate or permit division at beta zeros.

## Boundary reached

The finite whole-source Hermitian test reduces to an optical identity.
The ordinary source determinant provides a quantitative restriction, and
the signed-return and full-shell tests locate the additional quantities
that would have to be controlled. None has supplied the required sign
under the actual variable phase lock. This is missing evidence, not a
proof that a physical stationary pair exists or that this research route
is impossible.

Unique first open arrow: control the actual Q-weighted cancellation of
A003's determinant using the same geometry/sources and the two phase locks.
Equations (4.2)-(4.8) are concrete tests of that arrow, not alternate targets.

Reproduction: substitute A001 and M006 into (4.1) and (4.4), split the real
weight into positive/negative parts, and use whole-shell Green's identity.
No shell inverse, spectral truncation, pole omission or public proof upload.

Local terminal verdict: CHECKPOINT.
