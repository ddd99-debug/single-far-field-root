# Separate physical-wall trace audit

max controlled round15, same original stage. AUTHOR / UNVERIFIED.
This elementary observation is separate from the frozen interior
classification candidate. It does not use that unverified candidate
as a premise and does not classify near-wall nodal measures.

Retain an original strictly nested equal-data CB pair at the one fixed
unit incident plane. Accepted ccec61f8b1a236b2 gives its actual total
field U, smooth on the closed shell Omega and zero on both complete
smooth walls Gamma_±, and the actual outgoing shape field v_h with
inner trace -hq, q=partial_nu- U. Put r=partial_nu+ U,
A h=Im(bar r v_h|Gamma_+), and Hcal=ker A in real L2(Gamma_-).
For smooth real h in Hcal, v_h is smooth on the closed shell and

 W_h=Im(bar U grad v_h-v_h grad bar U)=0
                                      on both complete walls.   (W1)

For general L2 h in Hcal, the same assertion and all fixed C^j source
bounds hold on a fixed two-sided outer collar, by separation and
accepted9777c4cd61c4e2fd. No analogous L2 bound near Gamma_- is used.

Let f be an arbitrary smooth real periodic phase test. Off U=0 put
omega=U/|U| and

 V_f=f(omega)W_h
       +f'(omega)Im(v_h bar omega)Im(bar omega grad U).   (W2)

In particular

 |V_f|<=C_f(|U||grad v_h|+|v_h||grad U|).                (W3)

This formula and its bound are direct algebra; the integrability or
distribution theorem for the interior is not a premise.

For each fixed smooth h in Hcal, V_f tends uniformly to0 as a point
of the shell approaches either entire physical wall. To verify this
at a noncritical point of that wall, use inward distance n and

 U=n a+O(n^2), a!=0, J=Im(bar U grad U)=O(n^2).

The latter bound follows by multiplying the expansions in the normal
and tangential directions; the leading normal product n|a|^2 is real.
Here B=Im(v_h/U)=O(1/n), hence BJ=O(n). By(W1), W_h=O(n).
Thus V_f=O(n), with no need to extend the wall phase relation into
an open collar. At a critical wall point grad U=0, (W3), smoothness
of v_h and continuity of U,grad U instead give V_f->0 from any
approach. Extending by0 on the wall gives continuity there. Compactness
of the physical wall turns these local statements into uniform decay.
No regularity of the interior zero boundary is used.

On Gamma_+ the decay is uniform on the L2 unit ball of Hcal. Here is
the explicit compactness argument with the source dependence retained.
Given eta>0, take a neighborhood of the compact critical wall set
on which |grad U|<eta. The fixed outer kernel bounds give
|V_f|<=C_f ||h|| (eta+|U|) there. In a sufficiently thin physical
collar |U|<=C n, so this bound is C_f ||h||(eta+n).
On the remaining compact wall set |a| has a positive lower bound.
The preceding regular expansion gives |V_f|<=C_(eta,f) ||h|| n,
uniformly on a finite cover. Sending n->0 and then eta->0 proves

 sup_(h in Hcal,||h||<=1)
 sup_(X in Omega,0<dist(X,Gamma_+)<sigma,U(X)!=0)
                      |V_f(X)| ->0.                    (W4)

The same argument at the inner wall is asserted only for each fixed
smooth h; it does not import L2-to-C1 boundary estimates there.

Let rho_sigma be a smooth cutoff of inward wall distance, zero below
sigma and one above2sigma, with |grad rho_sigma|<=C/sigma. The volume
of its support collar is at most C_Gamma sigma, by the smooth compact
physical tubular coordinates. For any bounded spatial test psi,
any nodal-complement component C, and any multiplier b with |b|<=1,

 |integral_(C cap collar) psi b V_f.grad rho_sigma|
    <=C_Gamma ||psi||_infinity
           sup_(0<dist(X,Gamma)<2sigma,U!=0)|V_f(X)| ->0. (W5)

This is an integrated flux proof because the physical wall has an
actual smooth tubular-volume bound. At Gamma_+ it is uniform on the
actual Hcal L2 source ball; at Gamma_- it is for the specified fixed
smooth h. Taking b=chi(|U|^2/epsilon^2) also makes the convergence
uniform in the amplitude cutoff epsilon. Both walls may be treated
in disjoint collars. Formula(W5) is independent of the choice of C.

The distinction from the interior singular-set problem is precise:
pointwise smallness alone did not justify a flux there, whereas the
fixed physical tubular-volume estimate now pays the derivative of
rho_sigma. This does not bound the absolute near-wall integral of
ell_f, the total variation of the amplitude-cutoff flux there, or the
total source-sheet area as compacts exhaust the inner wall. An identity
whose volume terms fail to be globally integrable cannot be integrated
over the whole shell using(W5) alone. In particular higher or critical
wall nodal branches are not deleted, and no real divisor source moment
is forced. General N/X/CB/SC remain OPEN.

No new external result is imported. No computation, physical example,
extra incident field, verifier call or helper is used.
