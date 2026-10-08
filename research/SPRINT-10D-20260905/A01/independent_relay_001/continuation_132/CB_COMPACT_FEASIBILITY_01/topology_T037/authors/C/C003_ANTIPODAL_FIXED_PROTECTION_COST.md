# C003 — quantitative fixed-protection obstruction to the standard antipodal route

AUTHOR_RESEARCH, not a full-data exclusion. This is a finite sampling consequence of Borsuk-Ulam applied to the ACTUAL J037 graph geometry; no surrogate forward matrix or freely chosen density enters.

## Statement

Take a fixed spherical reference and lawful axisymmetric radial graphs D_h,D_-h. Suppose a continuous odd parameterization h:S^m -> C^1(S2;R) is proposed for a Borsuk-Ulam zero argument, meaning h(-z)=-h(z). Write h_z(theta), 0<=theta<=pi, for physical radial heights. Suppose for EVERY z

 d_H(closure D_(h_z),closure D_(-h_z))>=delta>0,
 sup_theta |partial_theta h_z|<=L,

with the same delta,L. Then

 m < J, where J=ceil(4pi L/delta)+1.

For L=0 use J=1. In particular, there cannot be such odd protected parameter spheres of arbitrarily increasing dimension under ONE fixed derivative bound.

## Proof tied to the actual walls

For positive radial solid graphs, matching each radial segment to the other shows d_H(closure D_h,closure D_-h)<=2||h||_infty. Hence every parameter has ||h_z||_infty>=delta/2. Choose J equally spaced points in [0,pi]; their spacing is <=delta/(4L) for L>0. If |h_z(theta_*)|>=delta/2, the nearest sample differs by at most L times that spacing, so some sampled value has modulus at least delta/4. Thus the continuous odd evaluation map

 E(z)=(h_z(theta_1),...,h_z(theta_J)) in R^J

never vanishes. Borsuk-Ulam says a continuous odd map from S^m to R^J must vanish whenever m>=J. This contradiction proves the bound. L=0 reduces to the nonzero constant value and the same one-coordinate argument.

## Exact implication for full physical output projections

For axisymmetric actual original-plane responses, the full Pi_N output has 2(N+1) possibly nonzero real coordinates; all m!=0 coordinates vanish by PHYSICAL rotational covariance. The standard odd-map existence proof chooses a parameter sphere of dimension m>=2(N+1). To carry uniform positive Hausdorff difference by the above parameterization it therefore MUST have

 ceil(4pi L/delta)+1>2(N+1).

For fixed positive delta and fixed L this fails at a finite N. Equivalently the derivative bound must grow at least linearly in N up to the explicit ceiling slack, or the non-diagonal witness must shrink. A common C-infinity compact family has a common C1 bound, so it cannot pay this parameter-sphere construction for arbitrarily large N.

This does not say that finite physical projection zeroes fail to exist: odd topology can provide them in each unprotected family. It also does not show that EVERY sequence of zeroes escapes protection. A different existence argument might produce protected zeroes without embedding increasingly high-dimensional odd spheres into the protected set. The failed implication is precisely 'standard odd-map dimensional existence automatically supplies zeroes within the same fixed non-diagonal compact K'. No general CB/SC nonexistence follows.

## Scope and reproducibility

The arbitrary-common-reference version would require its own graph-to-Hausdorff constants; none is asserted here. The direct sphere-reference version is one of the task's allowed radial classes. Verify the two actual solid sets, the common physical height norm, the one-dimensional angular derivative bound and the fixed sample map. The Borsuk-Ulam fact is used only as the standard topological method under hostile test, not as an imported new scattering result.
