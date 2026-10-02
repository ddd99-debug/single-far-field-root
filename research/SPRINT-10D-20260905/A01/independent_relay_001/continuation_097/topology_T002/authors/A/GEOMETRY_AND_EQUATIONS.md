# C097 author A — early actual geometry and equations

Role A; branch `C097-A-real-nested-controls`; RH_MODE=RETHLAS_ONLY.
Requested model gpt-6-astra / ultra; effective backend UNKNOWN. No nested agents.
Same topology Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.

## Fixed source and real finite family

Fix the task's k>0 and d. Choose orthogonal coordinates with z=d.x; this rotates coordinates, not the incident field. For a real focal half-distance f>0 define prolate coordinates

    x_perp = f sqrt((xi^2-1)(1-eta^2)) (cos(phi),sin(phi)),
    z = f xi eta,        xi>1, -1<=eta<=1.

Let D_t be the open ellipsoid

    |x_perp|^2/[f^2(t^2-1)] + z^2/(f^2 t^2) < 1.

The material pair is D1=D_a, D2=D_b, with 1<a<b. These are finite smooth strictly convex balls; each entire boundary and own exterior is connected. There are no shared walls. Closure nesting is strict; the minimum Euclidean wall separation is f(b-a)>0 (support-function comparison, with equality on the axis). The point z=f(a+b)/2, x_perp=0 witnesses D1 != D2.

Concrete compact real control box: c=kf in [1,2], a in [2,3], b in [4,5]. Thus f, a, b are real geometry controls, wall separation >=1/k, and the outer material fits in B_(10/k). Subsequent finite real normal controls on both walls will use all real spherical harmonics of degrees 0 through 3; they are not free complex wall loads.

## Actual equation and full matching residual

The source is exactly p=exp(ikz)=exp(ic xi eta), coefficient one. The actual U_a=p+s_a is defined for xi>a, vanishes at xi=a, and s_a alone is outgoing. Strict nesting makes

    F(f,a,b)=U_a|_(xi=b)

an actual fluid trace. F=0 iff the two complete complex far fields agree. No field is evaluated inside its own material.

Rotational uniqueness makes U_a independent of phi. This is exact physical symmetry of this chosen family and incidence, not deletion of nonzero modes. The axisymmetric Helmholtz equation is

    d_xi[(xi^2-1)d_xi U] + d_eta[(1-eta^2)d_eta U]
       + c^2(xi^2-eta^2)U = 0.

Let A_c=-d_eta[(1-eta^2)d_eta]+c^2 eta^2 on regular axisymmetric functions on S^2. Choose real L2(-1,1)-orthonormal eigenfunctions S_n and eigenvalues lambda_n, in increasing order. Every n>=0 is retained. Projection gives the actual radial equation

    [(xi^2-1)v_n']' + (c^2 xi^2-lambda_n)v_n=0,
    v_n(a)=0,
    incident projection I_n(xi)=integral_(-1)^1 exp(ic xi eta) S_n(eta) d_eta.

## First nonautomatic calculation

For lambda_n>c^2 b^2, a radial function zero at a and b must vanish: multiplying the equation by its conjugate and integrating gives

    integral_a^b [(xi^2-1)|v_n'|^2 + (lambda_n-c^2 xi^2)|v_n|^2] d_xi=0.

The substantive remaining check is that the actual incident wave supplies a nonzero incoming component in such a channel. It cannot be replaced by a freely selected shell mode. Integration by parts in I_n at infinity suggests the exact incoming coefficient -S_n(-1)/(ic), which is nonzero by regular endpoint uniqueness. A full proof and an exact lower bound will be saved in PROOF.md.

This is an existence attack on this concrete finite family through its complete response compatibility. It is not a claim about arbitrary SC/CB pairs and does not use C096's shared-wall theorem. CB and SC remain unresolved.
