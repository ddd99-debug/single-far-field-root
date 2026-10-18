# R007 C — route assessment after the source-theorem freeze

RH_MODE = RETHLAS_ONLY. AUTHOR_DERIVATION_PENDING_NONAUTHOR_REVIEW.
Problem cb2d/CB2D-R001-20261016; same native role C.

This note was written AFTER freezing SOURCE_THEOREM_FIRST_REPORT_003.md at
5925d338eba523ad6cf97834d11bb4e2275df3ffc461ee57edc66bcf4792e63a.
It is a new C-authored consequence, not an independently accepted part of that report and not a repair needed for A002's source-domain proof.

## 1. Question and answer at author level

Does the entire transition K between the two actual source splittings contain a new independent global compatibility condition?

The following calculation shows that, under A002's hypotheses and conventions, K is already fixed by the inner reference fields and the physical location of the outer source cut. Its reflected companion is fixed by the same construction. Thus entire extendibility and reflection of K should not be treated as additional freely testable equations after those data are already imposed.

This does not say the full two-wall source problem is tautological. The existence of the original outer ZERO WALL and its actual source remains the major hypothesis. The calculation distinguishes the information in that hypothesis from the normalization information in K.

## 2. Statement and hypotheses

Assume the original hypothetical strictly nested equal-data pair, original fixed k,d, unit p and actual full densities. Use A002's specified inner references X_{-,f},Y_{-,f}, their complete source logs and the jointly compatible refined covers. Let

\[
a=a_{+,*}\in\Gamma_+\subset G_-,
\qquad \bar a\in G_-^*,
\]

be the actual outer source cut. Use the inner lift matching the physical field at (a,bar a), and the outer endpoint-zero cut lifts for X_+ and Y_+.

For each phase define the entire one-variable functions

\[
g_f(z)=X_{-,f}(z,\bar a),\qquad
h_f(w)=-Y_{-,f}(a,w).                                  \tag{2.1}
\]

They are fixed by the original inner source and the specified coordinate paths. They are not arbitrarily chosen Cauchy data. The actual outer zero gives

\[
g_f(a)=h_f(\bar a),
\quad\hbox{because }U_{-,f}(a,\bar a)=X_{-,f}(a,\bar a)+Y_{-,f}(a,\bar a)=0.
                                                                  \tag{2.2}
\]

Define

\[
\begin{aligned}
\mathcal K_f(z,w)={}&g_f(a)J((z-a)(w-\bar a))\\
&+\int_a^z J((z-\zeta)(w-\bar a))g_f'(\zeta)\,d\zeta\\
&+\int_{\bar a}^w J((z-a)(w-\eta))h_f'(\eta)\,d\eta .
\end{aligned}                                                       \tag{2.3}
\]

Then the author's claim in this note is:
the actual entire transition K_f of A002 (6.2) equals \mathcal K_f.

## 3. Proof and exact cover matching

Because g_f,h_f are entire and J is entire, the integrals in (2.3) can be taken along straight segments. Their power series or compact-path parameterizations show joint entire dependence on (z,w). The equation tJ''+J'+kappa J=0 and endpoint differentiation give

\[
(\partial_z\partial_w+\kappa)\mathcal K_f=0.
\]

At w=bar a the first two terms sum to g_f(z); the last term is zero. At z=a the first and last terms sum to h_f(w), using (2.2). Thus its two characteristic data are exactly (2.1).

An entire homogeneous Helmholtz field with zero data on z=a and w=bar a is zero. Indeed expand at (a,bar a): its coefficients on the axes vanish, and
(m+1)(n+1)c_(m+1,n+1)=-kappa c_mn
then kills every coefficient. Entire identity continuation gives global uniqueness.

It remains to check the ACTUAL transition's data, rather than choose a convenient K. A002's cut endpoint construction gives

\[
X_{+,f}(z,\bar a)=0\quad\hbox{for all z},\qquad
Y_{+,f}(a,w)=0\quad\hbox{for all w},                     \tag{3.1}
\]

as one-sided limits on the designated outer-cut lifts. The first identity follows from the u->P zero characteristic datum before entire z extension, or from (2.2) of A002 with the zero-length w path; the second is its coordinate counterpart. The traces are uniform on compact subsets of the entire coordinate. On another cut-side label their determined entire period would have to be retained instead.

The relation X_- -X_+=K is initially valid in the common exterior, and K is entire. Approach bar a from G_+* on the cut lift. The inner X is holomorphic through bar a because bar a is strictly in G_-*. Taking the compact-uniform boundary limit yields

\[
K_f(z,\bar a)=X_{-,f}(z,\bar a)=g_f(z).
\]

Similarly approach a from G_+ and use Y_- -Y_+=-K. The inner Y is holomorphic through a, and (3.1) gives

\[
K_f(a,w)=-Y_{-,f}(a,w)=h_f(w).
\]

These are the SAME actual compatible lifts as (2.1), not a new choice of sheet to make a zero. Entire Goursat uniqueness now gives K_f=\mathcal K_f.

For a different prescribed refinement, the two characteristic data carry the corresponding entire period increments and the same construction transports them. One cannot keep (3.1) while changing its branch label without its period term.

## 4. Reflection of the reconstructed transition

Under the compatible phase/source-log conventions, A002 gives
X_{-,q}#=Y_{-,bar q} and Y_{-,q}#=X_{-,bar q}, where # exchanges coordinates before conjugation. Since (a,bar a) is physical, (2.1) gives

\[
g_{\bar q}(z)=-\overline{h_q(\bar z)},\qquad
h_{\bar q}(w)=-\overline{g_q(\bar w)}.                  \tag{4.1}
\]

The entire field -\mathcal K_q# solves the same PDE because kappa is real. Its horizontal and vertical characteristic data are exactly the right sides of (4.1). By the same entire uniqueness,

\[
\mathcal K_{\bar q}=-\mathcal K_q^\# .
\]

Thus in this anchored description the reflected-transition identity follows from the original inner-source reflection and the physical zero at the outer cut. It does not impose a new pointwise modulus-square condition on a mixed point.

The separate square-root growth also fits this construction. On each straight segment in the entire variable, g_f or h_f and their derivatives have the reference growth from A002, and J contributes at most another square-root exponential for a fixed value of the other coordinate. A polynomial prefactor absorbs segment length and derivative estimates. Consequently the growth class alone does not distinguish this particular K from other entire homogeneous fields.

## 5. Consequences for main's next test

Equation (2.3) is a concrete way to prevent treating K as an extra adjustable source field. For fixed inner source/cut/lifts and a specified actual outer cut a, there is at most one K with the required data. Its reflection law is then automatic. The full geometry of the rest of Gamma_+ does not appear as an independent parameter in this K construction; it remains in the requirement that an entire original outer zero wall through a and its actual q_+ exist.

This is NOT a construction of such a wall from one zero point. A pointwise zero does not produce a closed zero curve, a source realization, a proper projection, or an equality of outgoing data. All those original hypotheses remain. Nor is this a physical counterexample or an auxiliary illumination.

Main therefore has a concrete decision: before using “entire K plus reflection” as a further global constraint, substitute its actual characteristic reconstruction (2.3). Any putative new equation that then reduces to (2.2) has used only the existing physical zero at the cut. It should not be counted as a second wall exclusion.

The full source theorem does leave a substantive global restriction on any LOCAL endpoint candidate. The analytic coefficients in (4.5) must come from the same globally defined references whose transverse traces reconstruct the SAME actual density on the COMPLETE original wall. A specific test is:

1. Fix the original interior z0 and the original lifted w-source boundary, with its entire cut history.
2. From the prescribed reference X_f take the one-sided trace derivative
   2i bar(tau(u)) partial_w X_f(z0,bar gamma(u)).
3. Apply the fixed-geometry backwards Volterra inverse of A002 (2.5), including the entire remote arc to P, separately for q and bar q with their full phase coupling.
4. Require that this reconstructed full density agrees with the density used in the moving-endpoint history (4.5), including its cut closure and both original source realizations.

This is a SOURCE-CLASS test, not permission to replace q by a free analytic right side. If a proposed argument already begins with the actual q and both complete source equations, the agreement is an identity and cannot itself be presented as new progress. Its use is to reject local continuations or nonlinear endpoint solutions that implicitly vary the references or the density independently. It supplies no sign for the remaining nonlocal terms and no original-mu coverage theorem.

The precise added value of A002 is therefore that the remaining endpoint system has analytic reference functions of the field variables while retaining a specified, globally constrained transverse source trace. The continuation or incompatibility of that nonlinear system, including q=0, both Q=0 and the d/Delta-degenerate sectors, is still unpaid. No endpoint of the original S has been removed merely by continuing a reference component.

## 6. Scope, dependencies, and first unproved arrow

This note uses only the frozen final A002 source-domain conclusions, its cut endpoint normalization, the original physical outer zero and a directly checked entire Goursat formula. It does not use R1, a later author response, C001/C002, a new density, an auxiliary scattering wave, a spectral inverse or a global filling assumption.

All original regular/log source terms, actual integers and endpoints remain in g_f,h_f through X_-,Y_-; they have not been replaced by arbitrary entire functions. Both full walls, original p, q_-/q_+, phases and resonance spaces remain. The note is restricted to the hypothetical nested configuration; X2 and hidden-fluid coverage are not claimed.

First unproved arrow for the original goal:
the complete original fixed-source system excludes the same-S positive-original-mu mixed witness, with all contact and global end data retained.

The anchored-transition conclusion is new author work in this note, pending a DIFFERENT checker. C's frozen independent report does not accept it. Reproduce by checking the actual zero-trace source-cut lifts (3.1), taking limits of the genuine common-domain transition, verifying both characteristic data of (2.3), and reflecting the two data rather than conjugating a mixed-point value.

Terminal verdict: CHECKPOINT.

