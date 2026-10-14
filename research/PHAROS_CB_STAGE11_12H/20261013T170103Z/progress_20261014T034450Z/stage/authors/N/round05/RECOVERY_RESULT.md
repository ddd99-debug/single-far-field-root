# N05 same-stage recovery: phase-fiber transport and its actual return

Execution backend: PHAROS. AUTHOR_UNVERIFIED. Native submissions: ZERO.
This is the continuation of N05, not a new stage, physical construction,
independent review, or accepted fact. General N/X/CB/SC remain OPEN.

The complete continuing proof is DERIVATION.md, Sections 1--16. The
complete interrupted version, including its final outer-trace correction
and logical test, is preserved as DERIVATION_INTERRUPTED_20261013.md.
The recovery addition is Sections 11--16. Source14/N37, Main15, and N04
remain author sources, never graph predecessors.

## Precise new scope and objects

Retain the original strictly nested CB pair, complete shell Omega,
fixed k,d and coefficient-one p=exp(ikd.x), and hypothetical matching
complete FF4 data. Set U=U_-|Omega, rho=|U|, beta=Im(dU/U),
a=rho|beta|^2, dA_x=a dx. Let E be the ENTIRE complex Dirichlet
Helmholtz eigenspace of Omega. Let T_phase be the closed space of
measurable functions of arg U in L^2(A_x). All phase values are circle
values; no global argument is assumed.

The full manuscript reconstructs the positive gap and canonical choice

    e_* in E minimizing ||(I-P_T)(p-e_*)||_A,
    g=p-e_*, phi=P_Tg, psi=g-phi(arg U),
    F(h)=int psi a conjugate(h), delta2=F(p)=||psi||_A^2>0.

F is the fixed FULL H^1(Omega) functional given by this volume density.
It annihilates E and every bounded phase pullback. No substitute load
is used in the recovery argument.

Let R=(-Delta_D,Omega)^-1, P_0(x,y) the positive complete Laplace Poisson
kernel, and n the shell-outward normal. For a zero-wall solution
Lw=-F define c_w=-partial_n w, so c_w=q_w on Gamma_- and -r_w on
Gamma_+. No kernel component of w is discarded.

## Integrated recovery conclusion

1. Coarea gives the actual conditional cancellation

       int_{arg U=t} psi rho|beta|dH^2=0 a.e. t.

   The entire canonical coefficient has extra regularity. If N_g is
   the phase pushforward of g a dx and W_g is the full nodal/two-wall
   measure in (11.7a), then

       (1+partial_t^2)N_g=-W_g,
       N_g=n_g(t)dt, phi=n_g/a_T in W^(1,infinity)(S^1),
       (a_T^2 phi')'=-a_T[W_g-phi W_phase+k^2phi M_phase].

   The numerator and denominator have derivatives of bounded variation.
   The j=+1,-1 compatibility conditions remain. In W_g, g is retained
   on both sides of every regular nodal sheet and the ACTUAL p occurs
   on both original walls.

2. The forced conormal is an L-infinity density, despite F not being
   presumed L^2. The explicit positive envelope is

       C_rho=k^2[-partial_n Rrho]-|partial_n U|>=0,
       C_F(y)=int P_0(x,y)psi(x)a(x)dx,
       |C_F(y)|<=||psi||_infty C_rho(y),
       c_w=C_F+k^2[-partial_n Rw].

   Its proof retains nu_int=a dx+2|a_R|H^2|R_nod, with
   Rnu_int=k^2Rrho-rho. It does not replace nu_int by the volume part.
   Thus bounded phase boundary tests are justified by literal integrals.

3. Let P_A(t,y) be the a-weighted conditional mean of P_0(.,y) on
   the COMPLETE phase fiber. Then the density formula is

       c_w(y)=int psi a[P_0(x,y)-P_A(arg U(x),y)]dx
                                      +k^2int P_0(x,y)w(x)dx.

   This holds on BOTH original walls. The conditional mean is removed;
   the within-fiber covariance survives. The full pushed phase return,
   with separate tags for q=0 and r=0, is

       R_w=int psi a[K_x-K_A(arg U)]dx+k^2int w K_x dx.

   K_x is the pushforward of the complete two-wall harmonic measure,
   and K_A its conditional average over a phase fiber. No critical wall
   set is silently assigned zero forced conormal. The harmonic lift
   of the actual test exp(i arg U) on the two regular walls is NOT a
   volume phase pullback; (14.9) proves this from actual wall phase
   variation and the harmonic identity Delta|H|^2=2|grad H|^2.

4. The actual original-plane consumer is fully evaluated. Its harmonic
   lift is H_p=p-k^2Rp. The exact source equation w=RF+k^2Rw implies
   F(Rp)=(w,H_p). Consequently

       centered Poisson work =delta2-k^2F(Rp),
       full k^2w correction =k^2F(Rp),
       <q_w,p_->-<r_w,p_+>=delta2.

   Substituting the canonical Lipschitz phi itself as the dual phase
   test gives the same exact value, including its physical-wall
   residuals p-phi(arg q), p-phi(arg(-r)) and critical-tag terms.

5. When DF=0, choose the particular w=v_F|Omega furnished by the full
   nonradiating classification in Section 9.1. Then r_w=0 on the entire
   outer wall, q_w=t_F is the actual inner forced conormal, and

       C_F+k^2[-partial_n Rw]=0 on ALL Gamma_+,
       <t_F,p_->=delta2>0.

   Arbitrary zero-wall solutions need not have r_w=0; their complete E
   freedom is preserved. When DF!=0 the actual outgoing solution has
   nonzero outer trace in general and retains instead

       delta2=<t_F,p_->+i[k/(8pi^2)](A_F,F_far).

   No radiating solution has been relabeled a zero-wall solution.

## What this settles and what remains

The additional phase-fiber structure has been transferred through an
explicit kernel, with full functional domains, both walls, all phase
fibers, interior sheets and critical wall sets. This implementation
returns an exact retained term; it supplies no opposite bound for the
same positive inner response. It is not a logical proof that every
possible use of the extra phase structure must fail.

The new author results are the mixed angular equation and Lipschitz
canonical coefficient, bounded complete forced conormal, full centered
Poisson/coarea identity, and actual phase-test consumer. The earlier
angular Gram/gap, source bridge, high-mode attenuation and radial zero
images are preserved and not counted again as new recovery work.

Three-line chain:

    original two-wall unit-plane field
      -> actual canonical phase-fiber cancellation and full Poisson return
      -> delta2-k^2F(Rp)+k^2F(Rp)=delta2, not a source contradiction.

First unpaid arrow: an independent restriction on the SAME centered
Poisson covariance and full k^2Rw response, together with the entire
outer cancellation, that makes the actual original-plane inner pairing
nonpositive or otherwise contradicts its value delta2. The general
radiating branch also retains the entire FF4 cross term above.

Route worth continuing: UNCERTAIN for such a new source restriction;
NO for automatic phase-to-conormal annihilation or dropping the k^2w
term. No original pair was excluded. No verifier, helper, mathematical
computation, new external result, extra measurement or physical
counterpair was used. This local return does not stop Stage11.
