# Mechanism U: finite-eigenspace repair, tested with the actual response

AUTHOR_RESEARCH, outside req1. This is a downstream correction to the scope of U_TRANSPORT, not a third mechanism. A first-order operator preserving ALL local Helmholtz functions is more restrictive than an operator preserving a particular finite chamber eigenspace. The classification alone cannot exclude the latter.

## Local finite-space actions really can be built

Let phi_1,...,phi_N be independent real Helmholtz solutions on a connected open chamber Omega. At each interior point x, some finite jet order m distinguishes all their linear combinations. Indeed the kernels of the increasing jet maps on R^N form a descending chain of finite-dimensional subspaces. If their intersection contained a nonzero vector, the corresponding analytic solution would have every derivative zero at x and therefore vanish identically, contrary to independence. The descending chain therefore reaches {0}.

The corresponding finite jet matrix has rank N near x. For any real matrix A, smooth coefficient functions q_alpha can consequently be solved locally so that
Q phi_j = sum_i A_ij phi_i, Q=sum_{|alpha|<=m} q_alpha partial^alpha.
For example a smooth right inverse of the full-rank jet matrix gives them. This is a finite-space action on actual chamber solutions, not a universal symmetry of the Helmholtz operator. It may use high order. No boundary-uniform order, coefficient bound, smooth extension across the whole wall, or homogeneous exterior transport follows from this local construction. In particular it cannot be discarded solely by the first-order Killing classification.

## Exact physical repair changes the chamber action

There is a particularly decisive test with a zeroth-order action; it needs no arbitrary abstract operator model and no assumed physical pair. Fix any actual nonempty D and its U=p+s_D. Choose a bounded open fluid region K with compact closure, and a smooth scalar b on G_D that equals c on a neighborhood of K and equals a different constant c_infinity outside a large ball. Let q=b U. Then
Hq=2 grad b dot grad U+(Delta b)U,
q|Gamma_D=0,
q=c_infinity p+c_infinity s_D far away.                    (J1)
If b is not constant, the displayed volume term cannot vanish everywhere. Otherwise q and c_infinity U have the same incidence, outgoing scattered part, zero whole old wall, and by forward uniqueness agree globally. Since U is nonzero on a dense subset of the connected exterior, b would equal c_infinity everywhere, contradicting b=c on K.

The outgoing correction retaining the WHOLE old wall is exactly
w=(c_infinity-b)U.
It is compactly supported, has zero old trace, and satisfies Hw=-Hq. Therefore q+w=c_infinity U is the unique corrected physical response. Inside K the correction is (c_infinity-c)U, so the action on the chamber field is changed from c to c_infinity. If a hypothetical second wall lies in that constant region and U vanishes on it, w also vanishes there, but it still changes the chamber action by that nonzero multiple. Keeping both complete zero walls does not preserve the originally selected matrix or annihilating polynomial under the repair.

For example choose c=0,c_infinity=1. The uncorrected Q kills U on K and is the identity at infinity. The apparently contradictory implication Q U=0 on K -> plane at infinity is zero fails because Hq is nonzero. Restoring the complete physical response gives U, which is nonzero on K. Neither dropping the source nor applying the pre-correction annihilator to the post-correction field is legitimate.

This example uses the same fixed unit-plane actual U throughout; q is only an intermediate inhomogeneous field with its full source written in(J1). The final corrected incidence is exactly unit when c_infinity=1. There is no external physical active source in the claimed original class, and no original pair is asserted. All old/common boundary components are included since U=0 on all of them.

## Consequence for the attempted general comparison argument

The local interpolation construction shows why universal symmetry classification is not a full no-go. The actual-field scalar repair shows exactly why arbitrary finite-space interpolation does not supply a global homogeneous action with the SAME chamber spectrum. A useful general-geometry proof would need an additional exact identity tying the repaired exterior operator to its original chamber action. No such identity has been established here. This is not an impossibility theorem for higher-order, nonlocal, or isolated field-specific mechanisms.

