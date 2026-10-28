# W9 coordinator entry calibration (AUTHOR_RESEARCH, not a new estimate)

This note is an author-side check, not an independent review or a premise
supplied by TASK. All quantities belong to the original endpoint u1.

On physical supp W, the transported cavity modes vanish. If the actual
retained root map has singular values in [1/2,3/2], the H1 change of variables
cost is at most 27/2: the gradient term has factor (3/2)^3*2^2, and the mass
term has smaller factor (3/2)^3. Thus BE009 (4.2), at its actually established
source range, gives the diagnostic inequality

    E_W^2 <= (27/2) sum_j ||w_j-phi_j||_H1^2
          <= (81/2) C_w^2 (h^(3/2)+|u1|)^2.

The fixed-moment derivative gives |g_*|_F <= c_W E_W^2, because
|B'_W(w_i,w_j)| <= c_W e_i e_j and
(sum_ij e_i^2 e_j^2)^(1/2)=sum_i e_i^2. A previously proved bound for the
ACTUAL M_* inverse then prices xi_*. This is a control price; it is not a
price for the complete response and not class B. It does not silently add
a new small-h predicate to the original selector.

At the complete weak-operator level, with fixed outer plane loading and
V_*=W+sum xi_alpha X_alpha, the signs are checked by differentiating
Bcal U=L_p: U'_E=-Bcal^-1 Bcal'[V_*] U. The outer total-field derivative is
-V0 in the observation, hence

    D_comp=O Bcal^-1 Bcal'[V_*] U - V0.

This equivalent interface is not new progress. In the normalized loaded
equation, cancellation of Re dot Zhat leaves

    dot gamma=Zhat^-1(dot bhat+i k dot Ghat gamma).

The complete outgoing lift, background and reference derivatives remain.
No norm inequality for their correlated sum has yet been certified here.

Potentially sharper localization of E_W via old weighted tube estimates
requires actual support coverage: supp W is not necessarily confined to
the old terminal receiver cuts. It is invalid to apply the receiver-only
exp(-mu/h) bound to that whole support without a proof. No such stronger
estimate is asserted in this note.

The final packet will follow the complete author computations and finite
self-check; this working note does not preselect classification or verdict.
