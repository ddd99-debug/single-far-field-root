# C006 — an actual original-plane field fails the complete internal-sphere tail

AUTHOR_RESEARCH, exact analytic source-support test. This is an attained one-wall example disproving a blanket representation/repair assumption for the full-source generator C004. It is NOT a same-data pair, an expansion of an old sphere uniqueness theorem, or a terminal geometry exclusion.

## Fixed original plane and finite legal geometry

Keep any original k>0 and d in S². Choose a real unit e perpendicular to d and set

    rho=pi/(4k), c=pi e/(2k), a=pi/k,
    A={x:|x-c|<a}, Sigma={x:|x|=rho}.

The full material A is a smooth ball with connected exterior and is strictly radial about zero:

    a_A(omega)=c.omega+sqrt(a²-|c|²+(c.omega)²)>0.

Its minimum radial radius is a-|c|=pi/(2k)=2rho. Thus Sigma has positive clearance rho from the entire material boundary. The center c is outside the closed source ball: |c|=2rho. All sizes are fixed finite. The original incident is unchanged; p(c+x)=exp(ik d.x), since d.c=0. No phase is retuned.

## Actual complete field, with a justified auxiliary continuation

Let r=|x-c|, theta=(x-c)/r. The complete actual scattered field of A is

    s_A(x)=-4pi sum_lm i^l Y_lm(d)
                   [j_l(pi)/h_l^(1)(pi)] h_l^(1)(kr)Y_lm(theta). (6.1)

All degrees and m are kept. The incident plane has the matching regular expansion. Each complete spherical coefficient therefore vanishes on r=a, h_l^(1)(pi) is nonzero, and the scattered part is outgoing. Exterior uniqueness identifies the complete series with the actual scatter on G_A.

For completeness, the precise tail argument is as follows. Put D_l=(2l-1)!!, D_0=1. From the power series and finite Hankel polynomial one has, for t>0,

    |j_l(t)| <= t^l/(2l+1)!! exp(t²/[2(2l+3)]),
    D_l t^(-l-1) <= |h_l^(1)(t)| <= D_l t^(-l-1)e^t.    (6.2)

The first bound follows by replacing every next denominator factor in the j_l series by 2l+3. Reverse the finite polynomial

    h_l^(1)(t)=(-i)^(l+1)e^(it)/t
                sum_{m=0}^l (l+m)!/[m!(l-m)!](i/(2t))^m.

The reversed coefficient of t^j relative to the leading singular term is at most t^j/j!, proving the upper bound. For the lower bound, the exact squared modulus is

    |h_l^(1)(t)|²=sum_{m=0}^l
      (2m)!(l+m)!/[2^(2m)(m!)²(l-m)!] t^(-2m-2).

All terms are nonnegative and the last is D_l² t^(-2l-2). This identity follows either by multiplying the finite polynomial or from the scalar radial ODE for j_l²+y_l²: its successive coefficients obey

    s_(m+1)=[(2m+1)(l-m)(l+m+1)/(2(m+1))]s_m, s_0=1.

These derivations are the source/tail calculation in the read C098 p002_PROOF §1 and §6A, with K replaced algebraically by pi; the K40 numerical sign certificate is not imported. The finite formulas follow from j0=sin(t)/t, h0=-i e^(it)/t and the spherical order recurrence. Source identifiers for the same printed formulas: paper_id=DLMF-Ch10, equation_ids=10.53.1, 10.49.1/10.49.6, 10.49.17/10.49.18; arXiv not applicable. Their proof and real-positive convention are supplied here.

By (6.2) and the real harmonic addition theorem, on each compact punctured annulus about c the degree-l term of (6.1) is bounded by a constant times

    (2l+1) pi^(2l+1)/[(2l+1)!! (k r)^(l+1)].             (6.3)

The ratio of these majorants tends to zero. Differentiation on a slightly smaller annulus adds only polynomial factors in l and fixed powers of its positive minimum r. Thus the complete series converges with all derivatives on every punctured compact set and defines an explicit analytic Helmholtz field on R³\{c}. This is a PROVED mathematical continuation of this specific complete formula; it is not a presumed continuation of an unknown obstacle field through material.

## A genuine singularity cannot be carried by the smaller source sphere

The l=1 sector is nonzero because j_1(pi)=1/pi and h_1^(1)(pi)=(pi+i)/pi². At least one real harmonic Y_1m(d) is nonzero, since sum_m Y_1m(d)²=3/(4pi). Its exact projection in (6.1) is a nonzero constant times h_1^(1)(kr), which has leading term -i/(k²r²) at r=0. Therefore the complete field (6.1) has no regular Helmholtz extension through c. High degrees cannot cancel this projection, by angular orthogonality. This is a necessary projection of a proved complete field, not a finite-mode approximation.

Suppose some L² density sigma on Sigma generated that actual scattered field outside A. Its outgoing potential w=Sscript_Sigma sigma is analytic in the exterior of the closed source ball, including a full neighborhood of c. Formula (6.1) and w agree in G_A, an open subset of

    O=R³\(closed B_rho(0) union {c}).

This O is connected: the exterior of a ball is path connected and removing one interior point of that three-dimensional open set leaves it path connected. Both explicit potentials solve Helmholtz on O, so their equality continues through O. It would make (6.1) regular near c, contrary to its l=1 projection. Thus NO such density exists.

The same proof rules out any finite-order source distribution supported on Sigma, including combined single/double layers: every such potential is analytic near c. It does not rule out moving the source support so that it contains c, or choosing a genuinely different generator.

## Consequence at ALL weighted moments, not a finite failure

At k rho=pi/4<1, the alternating power series for j_l has decreasing terms with first ratio at most 1/6, so j_l(pi/4)>0 for EVERY l. There is no single-layer resonance to blame. Let (f_A)_lm be the actual full farfield coefficients about the ORIGINAL center zero, with every m retained. C004's exact range equivalence therefore implies

    sum_lm |(f_A)_lm/j_l(pi/4)|² = infinity.              (6.4)

This is an exact complete-tail source-cost obstruction for an attained original-plane response. Every finite coefficient correction is formally possible because these j_l are nonzero, but no L² limit represents the actual response on the chosen internal sphere. The contradiction above proves (6.4) without floating evaluation, scans or a guessed high-degree cutoff.

The transverse shift breaks axial symmetry about the zero-centered d axis: the actual farfield includes its full translation factor exp(-ik omega.c). No m=0 truncation is used in (6.4). Changing the source center changes the generator and its exact range, rather than providing a free physical load.

## Main-task implication and first open arrow

A complete internal-sphere field generator can have complex zeros and infinitely many coefficients while still failing to contain a legal actual one-wall response. Thus a claimed complete wall repair inside that generator must pay (4.2)-(4.5) or provide an actual singular-support theorem. The material's ball-like/radial topology and a positive source-to-wall clearance do not pay it.

This is a hostile test of the generator's automatic completeness, not a no-go theorem for the user’s arbitrary radial two-wall object. It does not produce a second zero wall or exclude one for this ball. The still-unpaid constructive arrow is a concrete complex-zero source and two full lawful walls whose actual source lies in the proposed range AND whose entire singular-moment vector equals the fixed plane target.

Reproduction: use the exact finite geometry; derive (6.1)-(6.3); inspect the exact l=1 projection; apply connected-domain uniqueness to the two explicitly defined potentials; then use C004's complete Parseval equivalence. No computation or numerical certificate is required.
