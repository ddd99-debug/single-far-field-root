# Exact physical reduction for the shifted-curvature competitor

Research checkpoint, not an accepted exclusion. The edge compatibility and its sign are still being tested by the same author C. This file fixes the geometry and full physical implication independently of that calculation.

Fix the original k>0 and d. Choose an orthonormal frame e1,e2,e3 with e3=d and e1 perpendicular to d. Put w=omega.e1, v=omega.e2, z=omega.e3. For a>0, b0=-2/5 and 0<tau<=1/20, set

    rho_plus/minus(omega)
      =a[1 +/- w + w^2/2 + b0*w^2*(1-w^2) + tau*w^2*v*z],
    D_plus/minus={r omega: 0<=r<rho_plus/minus(omega)}.

The radial description includes the origin. These are polynomial smooth radial functions on S^2. Since w^2(1-w^2)<=1/4 and |v*z|<=(1-w^2)/2, both radii lie between (63/160)a and (401/160)a. In particular all dimensions are positive and finite. Radial contraction makes each material simply connected. Radial escape connects every exterior point to a large sphere. Each boundary is a smooth embedded sphere: the map omega -> rho(omega)omega is an immersion and injective, since its radial projection is the identity. Thus both materials are SC and CB. Their closures are nonnested: a e1 is inside D_plus and outside closure(D_minus), while -a e1 gives the reverse witness, because their radii at e1 are 5a/2 and a/2.

Let R be reflection across e1-perp. Then R D_plus=D_minus and p(Rx)=p(x). The actual sound-soft fields therefore satisfy

    U_minus(x)=U_plus(Rx),
    f_minus(theta)=f_plus(Rtheta).

This follows by changing variables in the complete exterior boundary value problem: all walls map, the original plane is unchanged, and the scattered remainder stays outgoing. Uniqueness identifies the transformed solution; no free phase or extra illumination is introduced.

The common fluid is exactly

    E={r omega: r>max(rho_plus(omega),rho_minus(omega))}.

It is connected by radial escape, hence is the unbounded common exterior. There are no hidden common-fluid components. The walls coincide only on the circle w=0,r=a, since rho_plus-rho_minus=2aw. That circle is accessible from E. At it, their outward normal directions are omega-e1 and omega+e1, respectively, so their normal angle is pi/2 everywhere. They share no relatively open wall patch. The old C033 rational-angle restriction permits this geometry; it does not exclude it.

If f_plus=f_minus, the actual fields agree on E by full Rellich and interior continuation. Hence every derivative of their smooth own-side extensions has the same boundary limit at the contact circle. Reflection covariance then makes every common boundary jet even in the coordinate X=(x.e1)/a. Their two actual zero traces supply both wall identities. This is the only route by which evenness is used; no reflected field is evaluated in a solid where it has not been defined.

Equivalently, equality on E allows U_plus and U_minus to glue on G_plus union G_minus. This open set is the exterior of closure(D_plus intersect D_minus). On the overlap the fields and all their derivatives agree, so their union is a genuine Helmholtz field without an inserted interface source. Its boundary is the radial minimum of the two profiles and has a corner at the contact circle. The intersection material is therefore NOT a smooth admissible replacement obstacle, and this gluing is not a reduction of the original CB/SC class. The glued field is useful solely to check domain bookkeeping. Individual own-side smoothness and the common boundary jets suffice for the edge calculation.

For an artificial sphere Sigma_R0 with R0>(401/160)a, each original field satisfies the complete condition

    (partial_r-Lambda_out)U_j=(partial_r-Lambda_out)p.

The whole outgoing DtN acts on the whole trace. Its inhomogeneous term has not been set to zero. In particular, a contradiction from the genuine common boundary jets would exclude the complete actual same-data response, at every interior resonance and with every angular mode retained. It would not follow merely from a failed finite-order numerical match. Conversely, satisfying a finite set of jet equations would not establish a global physical solution.

First unproved arrow at this checkpoint: prove the all-leading-order curved-wall compatibility and an obstruction for its nonzero smooth periodic coefficient. The proposed shifted profile is a test, not a matched base or an accepted theorem. No claim of worldwide novelty is made.
