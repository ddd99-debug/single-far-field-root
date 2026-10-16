# Author hostile checks and correction, C143

This record preserves the earlier derivations. It is not independent review.
The local construct-counterexamples skill is applied to the proposed stronger
claims below; direct-proving is used to screen both routes without helpers.

## Exact correction to journal 002: translated far-field normalization

The displayed sentence after (SR5) in journal 002 omitted the observation
translation phase. For the standard convention measured about the physical
origin, the CORRECT formula is

    F_norm(theta)=a^(-1) exp(ik (O theta-d).c) F_phys(O theta).

Indeed |c+a r O theta|=a r+(O theta).c+O(r^-1). Equivalently,
gamma_norm(v)dS_v=a^(-1)exp(-ik d.c)gamma_phys(s)dS_s and
v=O^T(s-c)/a give the same formula directly from the source Fourier transform.
The omission affects no normalized derivation of (SR1)-(SR5). The final proof
must use the corrected transformation. In physical coordinates it yields

    E_phys(x)=2exp(ik d.x)+(ik/(2pi)) integral_S2
                            F_phys(omega)exp(ik omega.x) domega.

No additional phase or incidence is selected. The original journal is kept
unchanged so this author error remains inspectable.

## Counterchecks of the return route

1. **Wrong proposed implication:** equal far fields imply a second zero wall
   is fixed by analytic monodromy. **Counterevidence:** the known reference
   quartic is itself a full physical zero wall, and the derived return has
   trace E, proved nonzero on every open reference patch. Thus zero walls
   need not survive this loop. This kills that attempted final arrow without
   producing a nonuniqueness example.

2. **Wrong proposed implication:** no Dirichlet eigenvalue hypothesis is
   needed to deduce E|partial D!=0 by interior uniqueness. At an interior
   eigenvalue, a nonzero entire Helmholtz field can vanish on a closed wall:
   sin(kappa r)/r, with its removable center value, vanishes at a sphere
   kappa r=pi. This is NOT the actual E of this quartic and is NOT a
   counterexample to its nonvanishing theorem. It refutes the generic
   interior-uniqueness step without nonresonance. The quartic theorem instead
   uses the actual entire source field and the exact escape curve, at every
   kappa>0.

3. **Wrong proposed implication:** every real-source integral has two global
   branches. Only paths on which the FIXED real source cycle avoids kernel
   incidence have a sourcewise square-root continuation; connectedness makes
   its return sign constant in the source variable. Cycle changes can add
   further periods. The explicit loop is safe because a uniform gap is
   proved. No classification of arbitrary period monodromy is claimed.

4. **Wrong proposed implication:** nonzero target chi allows arbitrary local
   source-cycle surgery. The source-incidence note was read in full. Real
   two-cycle/divisor intersection indices can obstruct such small surgery.
   Complex source critical points with Y!=v obey Y-v=lambda grad P(v) and
   chi(v)=0. This is distinct from chi(Y), and the diagonal Y=v is separate.
   The return loop uses neither a surgery nor a claim about these loci.

5. **Wrong proposed implication:** the quotient pole is a physical field
   singularity. In u^L/P=E/P-A, E and u^L are regular at a paid collar point;
   only division by the old zero wall produces the pole. This is loss of
   divisibility on the returned branch, not a located singularity of u^L.

6. **Scale/sign test:** Phi_+(-r)=-Phi_-(r), and the source derivative is
   transformed as a derivative of the entire kernel, not just its exponent.
   Therefore s^L=+S_-gamma, u^L=p+S_-gamma, and
   E=u+u^L=2p-(S_+-S_-)gamma. Flipping only the exponent gives a false sign.

## Direct screening of the two active plans

Plan A: continue the actual A0 along the finite quartic escape path using
the coordinate recurrence. The recurrence is exact, but its tangential data
remain two-variable data. Cauchy-Kowalevski permits arbitrary analytic A0
locally; no closed actual-data transport follows. The source-incidence
geometry prevents asserting that a small collar deformation always repairs
the real cycle. Status: no nonlocal continuation theorem paid.

Plan B: compute a legitimate full-field period/return and connect its defect
to actual walls. The explicit loop, quantitative transverse tube, entire
defect, all-kappa quartic trace nonvanishing, and competitor trace law are
derived. The last uniqueness arrow is false if it assumes all walls must be
return-preserved; see countercheck 1. Status: a complete intermediate
candidate is available, while the original-branch zero-wall exclusion is open.

The common obstacle is control of ORIGINAL physical-branch additional walls,
not a missing formal recurrence or a vanishing target principal symbol.

## Resource record

The native memory and arXiv tool refusals are preserved without retries in
logs/TOOL_REFUSALS.json. System python resolves to the Windows app alias and
the copied supplied algebra script returned exit code 1 without output; no
installation was attempted. Download of the analytic-boundary source first
failed with an authentication error, then the required escalation was
rejected by the user. No retry or alternate download was attempted. The
source's already accessible web text was read, but there is no archived
primary PDF/extracted-text pair. The core return theorem does not depend on
the analytic-collar supplement. No native memory initialization or external
download success is claimed.
