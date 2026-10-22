Fix k>0 and d in S^2, and put p(x)=exp(ik d dot x). Let D be a bounded C-infinity one-sided open obstacle with connected exterior G=R^3\closure(D). Let U=p+u^s be its physical sound-soft total field, where u^s is outgoing. The argument only uses the exterior PDE, connectedness, and this incident/outgoing decomposition.

Let Omega be a nonempty bounded open subset of G that is invariant under every rotation about the axis

    A={a+t e:t in R},       e in S^2.

Assume U restricted to Omega belongs to H^1_0(Omega). In the usual application with smooth boundary and closure(Omega) contained in G, vanishing of U on the whole boundary supplies this condition. The H^1_0 condition is the actual hypothesis used; no boundary regularity of Omega is needed in the proof.

Let E be the complex Dirichlet eigenspace at eigenvalue k^2:

    E={v in H^1_0(Omega):
          integral grad v dot conjugate(grad psi)
             =k^2 integral v conjugate(psi)
          for all psi in H^1_0(Omega)}.

For m in Z, let E_m be its rotational character subspace, with convention

    v(a+R_t(x-a))=exp(imt) v(x).

Then the following necessary conditions hold:

1. The axis is parallel or antiparallel to d.
2. The axisymmetric subspace satisfies dim_C E_0>=2.
3. More generally, every azimuthal subspace in which the restriction U|Omega has a nonzero component has complex dimension at least two.

In particular, if e is not parallel to d, no such Omega exists. If e is parallel to d, it is already enough to assume dim_C E_0<=1 to obtain impossibility; no simplicity assumption on the other m subspaces is needed. The initially proposed assumption dim_C E_m<=1 for every m is therefore more restrictive than necessary.

The standard plus/minus m doublet consists of two different character subspaces. A one-dimensional E_m and one-dimensional E_-m do not provide the required two-dimensional meridional space within either character.

These are obstructions to a bounded rotationally invariant zero-boundary domain wholly in the physical exterior. They do not prove obstacle uniqueness or exclude arbitrary nonrotational closed nodal domains.