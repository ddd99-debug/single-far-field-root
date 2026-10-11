# Main12 — full-shell positive-part source and the remaining signed volume term

2026-10-11 19:18UTC. Personal high-level derivation, UNVERIFIED advice.
This accompanies existing N23; it is not a second assignment or submission.
Fixed original unit plane, actual nested pair and complete physical source
are retained. No new field is asserted to be a physical incident or density.

## Objects and the conditional distributional input

Use the actual notation of ccec61f8b1a236b2: U=p-L_minus q,
p=exp(ik d.x), Psi=(L_minus q)/p=a+i b on the complete shell Omega.
Set h=a-1, A={h>0}, and T=h_+, extended by zero outside Omega.
Both original walls have h=b=0. The real equations are

    Delta h=2k D b,       Delta b=-2k D h,       D=d.grad.

The exact measure construction, including possible degenerate levels, is
allocated to N23. Assume for the following architecture check that it proves

    Delta T=2k 1_A D b+mu,    mu>=0,

as a distribution on R^3. At a regular internal level h=0 the measure has
density |grad h|, while at a physical wall its extension contribution is
-partial_nu T>=0, with nu outward from Omega. Both walls must be included.
The measure is supported on the zero set of T, hence T mu=0 under the
trace interpretation. This last property and the full positive measure,
not merely its regular-level formula, require the worker's complete proof.

## The characteristic sphere identity is not an additional source condition

The compact test z=pT has source

    (Delta+k^2)z=p[mu+2k 1_A D b+2ik D T].                 (1)

Use the unnormalized Fourier transform hat f(xi)=int exp(-i xi.x)f(x)dx,
also for compact distributions. If theta is unit and xi=k(theta-d),

    |xi|^2+2k d.xi=0.

The complete source's characteristic transform is therefore

    muhat(xi)+2k hat(1_A D b)(xi)-2k(d.xi)That(xi)
      =[-|xi|^2-2k d.xi]That(xi)=0.                     (2)

This follows identically from the distribution defining mu. It does not
give muhat=0 on the characteristic sphere. In particular, at theta=d,

    mu(R^3)=-2k int_A D b.                             (3)

The right side is nonpositive before the minus sign, as a consequence of
mu>=0; there is no contradictory sign. Since b=0 on both physical walls,
integrating D b over A transfers to its INTERNAL level interface, where
b need not vanish. Setting that trace to zero would silently add a new
condition. Nonzero mu, when established, sharpens the strict sign but
does not remove this interface term.

## Energy makes the same unpaid transfer visible

Because T is real and compactly supported,

    int (|grad(pT)|^2-k^2|pT|^2)=int |grad T|^2.

Pair (1) with bar(z). The measure term is zero because T mu=0;
int T D T=0; the remaining real term gives

    -int |grad T|^2=2k int T 1_A D b
                      =-2k int b D T.                 (4)

Thus the positive Dirichlet energy is carried entirely by the actual
phase drift. Formula(4) is the already known negative I_C mechanism at
the whole-shell level, not a new physical inequality. Rewriting it as
a nonradiating compact source cannot reverse its sign.

## What would make this route genuinely new

One needs a source-sensitive estimate for the actual q-dependent
1_A D b, with the original outgoing representation and both walls,
which is independent of (1)--(4) and contradicts (3) or (4). A general
positive-measure spectral representation does not do this: the measure
here is only one summand of a complex characteristic-null source.
Removing the other summands requires a separately proved transfer.
The abstract sphere representation4438 is therefore not a premise that
turns mu into an annihilated positive measure in the physical shell.

The useful N23 work is the full regularity/measure construction and an
actual-source estimate attempt, including the explicit kernel and all
internal/wall terms. This note does not prejudge that attempt. It rules
out counting the bare compact-source Fourier identity as extra evidence.
No general N, SP/TW, CB or SC statement is obtained here.
