# E1 — weighted relative-field and antisymmetric mixed interface pairing

Status: exploratory candidate, no native submission. Absolute stop 2026-10-13T03:33:50.871359Z. First formula saved at the first derivation point, 2026-10-13T03:13:17Z (tool clock immediately after save).

Let W_j=1_{G_j}U_j be the zero extension through its own Dirichlet wall, H_0=W_1-W_2, L=Delta+k^2, and mu=q_1 delta_{Gamma_1}-q_2 delta_{Gamma_2}, with material-outward normal. The accepted compact-relative entrance gives H_0 in H^1_c and LH_0=mu. For every smooth compactly supported scalar a,

    integral_{Gamma_1} a p q_1 - integral_{Gamma_2} a p q_2
      = - integral_{R^3} grad a . (p grad H_0-H_0 grad p).       (E1.1)

Indeed div(p grad H_0-H_0 grad p)=p LH_0 because Lp=0. The formula is bilinear (no complex conjugation), distributional, and contains the original fixed p. The common exterior contributes zero because H_0=0 there; this is not a recovered positive collar term.

A more genuinely mixed candidate, now being checked, is

    integral_{Gamma_1} a W_2 q_1 - integral_{Gamma_2} a W_1 q_2
      = - integral_H grad a . (U_2 grad U_1-U_1 grad U_2),       (E1.2)

where H=(G_1 intersect G_2) minus closure(E). Its interface derivation uses

a) div(W_2 grad W_1-W_1 grad W_2)=W_2 q_1 delta_{Gamma_1}-W_1 q_2 delta_{Gamma_2};
b) the current vanishes on both difference-material regions and on E, but NOT on H.

There is no assumption U_1=U_2 on H. Interface products use continuous zero extensions, hence are unambiguous even where walls coincide. A complete source-preserving sesquilinear variant and all corresponding interface traces remain under derivation.

First unpaid arrow: neither (E1.1) nor (E1.2) gives a sign or an upper bound for the actual source pairing. In particular they do not yet give the independent inequality needed to contradict Fgap>0.

## 2. Complete scalar-weight mixed Green identities (derived)

For every real a in C_c^infinity(R^3), define K=conjugate(W_2) grad W_1-W_1 grad conjugate(W_2). The source equations and cancellation of the two cross-gradient terms give

    div K=conjugate(W_2)q_1 delta_{Gamma_1}
                         -W_1 conjugate(q_2)delta_{Gamma_2}.   (E1.3)

All products on the right use continuous wall traces of the other zero extension. They therefore make sense on arbitrary wall intersections, including shared patches and tangencies; the product is zero at a shared Dirichlet wall. Thus

    integral_{Gamma_1} a conjugate(W_2)q_1
       -integral_{Gamma_2} a W_1 conjugate(q_2)
       =-2i integral_E grad a.j_U
        -integral_H grad a.(conjugate(U_2)grad U_1
                                  -U_1 grad conjugate(U_2)).  (E1.4)

Here j_U=Im(conjugate(U)grad U). The material-difference contributions are zero because one of the zero-extended factors vanishes there. The E contribution is retained exactly, not relabeled as a positive energy. For a cutoff equal to one on an enclosing ball, its whole outer flux is zero by the physical current conservation. Accordingly the unweighted mixed source pairing is zero, not Fgap.

Adding, rather than subtracting, the two weak equations gives the full weighted mixed Helmholtz energy:

    2 integral a [grad W_1.grad conjugate(W_2)-k^2 W_1 conjugate(W_2)]
      = integral (Delta a) W_1 conjugate(W_2)
       -integral_{Gamma_1} a conjugate(W_2)q_1
       -integral_{Gamma_2} a W_1 conjugate(q_2).               (E1.5)

Proof: test LW_1=q_1 delta_{Gamma_1} by a conjugate(W_2), and L conjugate(W_2)=conjugate(q_2)delta_{Gamma_2} by a W_1. These compact H^1 tests are legitimate by smooth approximation, local Lipschitz bounds, and continuity of smooth-wall trace. The two gradient-a terms add to grad a.grad(W_1 conjugate(W_2)); integrate this product by parts. Equation (E1.5) includes common E, the full hidden-fluid product, every original wall, and no integral over an omitted region.

In particular neither mixed energy nor mixed phase-current has a definite sign. A complete source-preserving longitudinal mixed stress is being derived next; its interface cannot be replaced by diagonal |q_j|^2 without paying cross derivatives.
