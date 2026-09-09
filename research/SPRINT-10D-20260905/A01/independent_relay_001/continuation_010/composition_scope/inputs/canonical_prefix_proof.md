# Canonical applicability of the complete Borel realization theorem

All coefficients are coefficients of t^n, without factorials. Parameter
derivatives at zero are therefore n! times these coefficients. The exact
canonical seed and all source bytes are those in STATEMENT.md and the
source binding. No native verdict is used as a premise.

## 1. A prefix-preserving recursion, rather than separate finite existences

The complete M48 finite-order companion supplies an explicit induction
operation in Sections 4--5. Its formula has no final-order parameter N.
We record that operation to define a single sequence by ordinary recursion.
First fix degrees zero through three exactly as in STATEMENT.md; the
quadratic and direct third proofs establish their whole trace equations.

Suppose coefficients through n-1 have already been fixed, where n>=4.
Put kappa_R=j_1'(R) and tau=y_1(b)/y_1(a), and define

    L_(R,n)=sum_(j=0)^(n-1) sum_(s=1)^(n-j)
       [partial_r^s U_j(R)/s!]
       sum_(k_1+...+k_s=n-j; 1<=k_i<=n-1)
                      product_(i=1)^s f_(R,k_i).                 (1)

Every sum in (1) is finite. It is the coefficient of t^n in the trace
of the finite field sum_(j<n)t^j U_j on the graph
r=R+sum_(j<n)t^j f_(R,j). Its lower trace coefficients vanish.
For fixed n this finite field is an actual Helmholtz field on r>0,
and the small moving shell is contained in a fixed annulus there.

The real current Im(conjugate(P_t) grad P_t) of that finite field has
zero divergence. Its trace first begins at order n. Thus the order-n
flux on the R-graph, with the outward-from-the-ball normal, is exactly

    -t^n R^2 kappa_R Im int_(S^2) conjugate(Psi)L_(R,n) dOmega.

Corrections of order t in normal, area or normal derivative first
contribute at order n+1. Equality of the two actual shell fluxes gives

    b^2 kappa_b Im int conjugate(Psi)L_(b,n)
      =a^2 kappa_a Im int conjugate(Psi)L_(a,n).                    (2)

The Wronskian gives tau=a^2 kappa_a/(b^2 kappa_b). Consequently, writing
the full degree-one projection as

    P_1(L_(b,n)-tau L_(a,n))
           =delta_+ Psi+delta_- conjugate(Psi)+delta_0 theta_z,

we have delta_+ real. There is no assumption that delta_0 vanishes.
Define the new real graph coefficients deterministically by

    f_(b,n)=0,
    f_(a,n)=1/(tau kappa_a) {
       delta_+ +(5/4)[delta_- conjugate(Psi)^2+conjugate(delta_-)Psi^2]
       +(5/2)[delta_0 theta_z conjugate(Psi)
                           +conjugate(delta_0)theta_z Psi] }.       (3)

The whole-sphere polynomial projections 4/5 and 2/5 in the complete
M48 proof show that (3) solves all three complex degree-one compatibility
equations. Reality follows from (2). No division by Psi occurs, so the
two poles are included. Set

    F_(R,n)=-L_(R,n)-kappa_R Psi f_(R,n).

Then P_1 F_(b,n)=tau P_1 F_(a,n). For every harmonic degree l!=1 and
every m define

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    alpha_(n,lm)=[F_(a,n,lm)y_l(b)-F_(b,n,lm)y_l(a)]/Delta_l,
    beta_(n,lm)=[j_l(a)F_(b,n,lm)-j_l(b)F_(a,n,lm)]/Delta_l.        (4)

For l=1 define alpha_(n,1m)=0 and
beta_(n,1m)=F_(a,n,1m)/y_1(a). All denominators are nonzero: the
complete all-degree argument proves Delta_0!=0 and Delta_l>0 for l>=2,
and the root Wronskian gives y_1(a)=-1/(a^2 kappa_a)!=0.

Finally define, using the whole convergent series,

    v_n=sum_(l,m)(alpha_(n,lm)+i beta_(n,lm))j_l(r)Y_lm,
    s_n=sum_(l,m)(-i beta_(n,lm))h_l(r)Y_lm,
    U_n=v_n+s_n=sum_(l,m)(alpha_(n,lm)j_l+beta_(n,lm)y_l)Y_lm.     (5)

These are uniquely specified by the already fixed prefix and (1)--(5).
Adding the degree-n graph term changes the degree-n trace only by
kappa_R Psi f_(R,n), and adding t^n U_n changes it only by U_n(R).
Their sum cancels F_(R,n); earlier coefficients are unchanged.

The induction operation maps every prefix satisfying the stated class
and trace invariants to one longer prefix with the same invariants.
Starting from the fixed seed and repeatedly applying this one operation
therefore defines a sequence for all integers n. Restricting that sequence
to order N gives the identical prefix for every later N. This is an
application of recursion on the natural numbers, not a compactness or
diagonal selection from unrelated finite-N existence statements. None
of the size constants or small physical intervals from the finite-N
theorem enter the definition.

## 2. The actual field classes and one common exterior

Here are the exact invariants propagated by the complete finite-order
proof. Each fixed order has finite azimuthal support. Every real graph
coefficient and each fixed positive-radius trace or radial derivative
has the angular form

    sum_(|m|<=M_n) exp(i m phi)(1-theta_z^2)^(|m|/2) A_m(theta_z),

where A_m is entire of finite exponential type. This class is an algebra,
is closed under conjugation and fixed polynomial factors, and is
equivalent in a fixed finite azimuthal band to the full harmonic estimate
|F_lm|<=C A^l/l!. Thus the finite products in (1) remain in the class.

At each order n, the all-degree determinant estimate in the companion
gives the actual bounds

    |alpha_(n,lm)|<=C_n A_n^l,
    |beta_(n,lm)|<=C_n A_n^l/(l!)^2.                               (6)

The constants may depend on n. This dependence is harmless for Borel
realization; its cutoffs are chosen using each coefficient's own finite
seminorms. There is no uniform-in-n or convergence assertion.

For completeness, the regular solid-harmonic/Bessel series and (6)
give normal convergence of v_n on every compact subset of C^3, with
all complex derivatives. In particular v_n is a global smooth
Helmholtz solution, and not merely a solution inside the two-sphere
shell. The exact identity (alpha+i beta)j-i beta(j+i y)=alpha j+beta y
explains the incident/outgoing split in (5).

The companion's finite Hankel polynomial proves, for positive real r,

    |h_l(r)|<=(2l-1)!! r^(-l-1) exp(r^2/(l+1)).                   (7)

Fixed radial derivatives have only finitely many shifts and polynomial
factors; angular derivatives likewise introduce polynomial factors on
the real sphere. Since (2l-1)!!/l!<=2^l, (6)--(7) give a summable
factorial majorant on every annulus 0<r0<=r<=M0 for every fixed spatial
derivative. Thus each s_n is an actual smooth Helmholtz field on all
r>0. At any fixed positive sphere its smooth outgoing series equals
the unique spherical outgoing Dirichlet extension, because its full
harmonic coefficients are exactly those of that extension. This proves
radiation and a smooth actual far field without interchanging an
infinite sum and a nonuniform large-radius limit.

The same invariant holds for all seed fields. U0 is one finite regular
mode. The canonical first solution has A1 coefficients X_l,Y_l on the
inner sphere. Dividing them by h_l(a), using
|h_l(a)|>=(2l-1)!!a^(-l-1) and (2l-1)!!>=l!, gives the A2 outgoing
bound, up to harmless fixed harmonic-normalization powers. Its incident
is p-U0, which is entire. M47 supplies (6) for Z=v2+Zs, and the
complete direct third proof supplies it for T=v3+Ts. Their graph
coefficients belong to the same real angular algebra.

Consequently the single predetermined choice r_*=a/2 works for every
s_n. Restrict the above fields to X={r>a/2}. For each n, all compact
smooth norms there and every fixed norm of its actual far field are
finite. No n-dependent collar boundary is chosen or intersected.

## 3. Exact discharge of the Borel hypotheses

The observation snapshot's formal-data items 1--5 now have the following
unconditional mathematical realizations from the complete canonical
proofs.

1. The plus-sign Funk--Hecke identity gives
   U0=E[Psi/(4pi i) dOmega]. It is entire, zero on both whole spheres,
   and its scattered part at the base is zero.
2. v1=p-U0 is retained exactly. All higher v_n are the entire fields
   just proved, including the original fixed v2, not a substituted
   second incident coefficient.
3. s1=V_p and all s_n are actual smooth radiating fields on the one
   X, with actual C-infinity far fields, by Section 2.
4. The initial graph coefficients are real analytic real functions,
   and (3) is a real whole-sphere polynomial at every later order.
5. The seed satisfies every trace coefficient through order three.
   Section 1's recursion cancels order n and retains all earlier
   orders. Any specified coefficient of the formal trace uses only
   a finite prefix, hence is exactly zero. This is precisely the
   formal chain-rule condition (H), with all angular modes and poles
   retained, and without assuming convergence of its formal series.

The direct third seed is intentionally kept as originally chosen:
its real correction includes the cubic interpolation shift. It is not
replaced by applying (3) at n=3, and none of its lower-order data is
altered. Similarly, the endpoint-preserving finite polynomials obtained
by adding -t^(N+1)sum_(j=2)^N v_j are not used as the formal sequence.
That N-dependent endpoint alteration would change a later coefficient
and cannot supply the coherent sequence required here.

## 4. One smooth family and its actual physical far fields

Apply the complete Borel theorem, in the exact observed version attached
to this packet, to the now constructed data. Its finite-regular-wave
approximation and dyadic flat interpolation lemmas apply to each v_n.
The simultaneous small cutoffs delta_n are chosen from finitely many
seminorm bounds for each n, with summable derivative estimates.
They give one smooth incident/outgoing/graph family with exactly these
jets. At every nonzero parameter there are only finitely many active
orders, and each active incident approximation is itself a finite
regular-wave sum. Thus pointwise Herglotz membership and actual
outgoingness are properties of the actual functions, not limits of
uncontrolled density or radiation conditions.

That theorem's graph lemma supplies one common parameter interval with
positive radii, strict nesting, connected exteriors and fixed collars
inside X. Its full chain-rule calculation makes both boundary residuals
flat in all fixed parameter and angular derivatives.

In fact there is a fixed neighborhood of the entire closed shell,
not only separate collars. Choose

    eta=min(a/8,(b-a)/8,1/8),
    O={x:a-2 eta<|x|<b+2 eta}.

Its closure is a compact subset of X. By the joint smoothness just
proved, U(t,x)=I(t,x)+S(t,x) is jointly smooth and solves the Helmholtz
equation on this one O, with U(0)=U0. Shrink the single parameter
interval once more so that both ||H_R(t)||_(C^0)<eta. Then every
closed moving shell {a+H_a(t,theta)<=r<=b+H_b(t,theta)} lies inside
O, while both complete boundary traces of U remain flat in all fixed
parameter and angular derivatives. This verifies the fixed-real-
neighborhood hypothesis of a shell-only spectral repair, if that
separate theorem is applied. It proves no extension property for any
subsequently repaired field.

The actual scattering step deserves an explicit distinction. Denote
the common approximate total field by I(t)+S(t), and let r_R(t) be
its pulled-back boundary residual. The unique outgoing correction
e_R(t) on the actual exterior has datum -r_R(t). Therefore

    I(t)+S(t)+e_R(t)

is the actual sound-soft total field. The common outgoing part S(t)
cancels in the contrast, leaving exactly

    L_a(t)[-r_a(t)]-L_b(t)[-r_b(t)],                               (8)

where L_R is the true outgoing Dirichlet-to-far-field map on the moving
graph. The Borel proof's direct-problem regularity lemma proves that
L_R(t) is C-infinity in operator norm from C^(1,alpha) to every fixed
far-field C^m. Its primary theorem applies to the reference balls,
fixed real k=1, smooth injective radial maps and a fixed outer annulus;
the exact source applicability is documented separately. There is no
restriction excluding the interior eigenfrequencies a,b.

For fixed q, differentiating (8) is a finite Leibniz sum. Every
derivative of L_R is locally bounded in the relevant operator norm,
and every derivative of r_R is flat. The continuous inclusion
C^2(S^2) into C^(1,alpha)(S^2) then gives the asserted estimate for
every fixed q,m,L. This proves actual complete far-field flatness,
not only a formal equality of Taylor coefficients.

The exact jets preserve I''(0)=2v2, H_R'(0)=f_R and H_R''(0)=2g_R.
All higher coefficients also refer to the one fixed recursion. Borel
realization does not assert convergence of that series. Smooth flat
contrast need not be zero at nonzero parameters, and the construction
does not keep the coefficient-one plane wave as its fixed incidence.
These logical boundaries are part of the conclusion.
