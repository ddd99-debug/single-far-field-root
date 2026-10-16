# A contracting swept-disk test for a Q apex with all contacts transverse

AUTHOR_RESEARCH. This is a new geometric argument, not covered by the native acceptance of review_001. It uses the actual D and the actual first empty disk. No genericity, regular-value choice, differentiability of a minimizing front, or independently loaded source is assumed. Coordinator011 and012 are preliminary inputs, not premises. No frozen bytes are changed.

## Proposed precise conclusion

Let Y_*=(z_*,b_*,i b_*) be the actual first-incidence point and B_* the unchanged full005 output ball. For every sufficiently small parameter neighborhood of (z_*,0), there is an apex Y_c on the SAME quartic Q, inside B_*, with the following properties. Writing R_c=Re Y_c, I_c=Im Y_c, B_c=|I_c|, e_c=I_c/B_c, its real planar disk

    E_c={v: e_c.(v-R_c)=0, |v-R_c|<=B_c}

has interior disjoint from closure(D), meets closure(D) on its circle, and EVERY contact v satisfies

    nu_D(v).(R_c-v)/B_c>0.                           (T1)

If the old disk already has no critical-plane contacts, Y_c=Y_* is allowed. Otherwise the construction below has z_c<z_* and a_c nonzero. This is an author proof candidate for the geometry only. Matching the full actual fields and using the disk in a forward source chain remain separate tasks.

## Exact dependencies and initial facts

The complete C143 packet005 proof, particularly its first-disk and strict-past-cone geometry, has been read. Its supplied disk E(z,0) is disjoint from closure(D) for rho<z<z_*. At z_* its open disk is disjoint from closure(D); all its contacts S with closure(D) are on its circle. S is nonempty and compact. These are actual first-incidence facts, not consequences of genericity. Complete002 supplies the finite first incidence in this strictly nested setting. The smooth embedded one-sided Gamma_D supplies the local material graphs used below. No field equation or assertion of T_QN is used in the geometric argument.

In the adapted real orthonormal coordinates,

    P(X)=X1^4+X1^2+X2^2+X3^2
                      +(X2^4+6 X2^2 X3^2+X3^4)/2-1,
    b(z)^4=(z^4+z^2-1)/2.

Set n=2z+4z^3, ell=2b+4b^3. Since z>b>0, n>ell>0. Indeed z^4-b^4=(z^4-z^2+1)/2>0.

## 1. The actual two-parameter disks and a uniform height estimate

Solve P(Y)=0 with

    Y(z,a)=(z+i beta(z,a), b(z), a+i t(z,a)),
    beta(z,0)=0, t(z,0)=b(z).

At a=0 the (t,beta) Jacobian of (Re P,Im P) is diag(-ell,n), so the real analytic implicit theorem gives this family on a rectangle near (z_*,0). Direct differentiation gives beta_a=-ell/n and t_a=0. Put

    R=Re Y, I=Im Y=(beta,0,t),
    F(z,a;v)=I.(R-v)=beta(z-x)+t(a-u),
    G(z,a;v)=|R-v|^2-|I|^2,
    E(z,a)={v real: F=0, G<=0}.

For an old circle point v=(x,s,0),

    F_a=b-(ell/n)(z-x)>=b(1-ell/n)>0.                (T2)

Choose a relatively compact neighborhood N of the WHOLE S and then a sufficiently small parameter rectangle. The bound F_a>=c>0 holds there. The equations F(z,H_z(v);v)=0 define a unique smooth H_z on N, with a uniform small range; shrink N if necessary. At every actual incidence in this neighborhood H_z(v)=a.

On F=0, a-u=-(beta/t)(z-x). Since beta(z,0)=0 identically in z, beta and beta_z are O(|a|). Consequently

    F_z=beta_z(z-x)+beta+t_z(a-u)=O(|a|),
    |partial_z H_z(v)|=|F_z/F_a|<=C |H_z(v)|.        (T3)

This estimate is for a fixed real source v. It is not an asserted derivative of an unknown minimizing front.

Define g_z(v)=G(z,H_z(v);v). At (z_*,v in S),

    grad_v H_z=I/F_a,
    grad_v g_z=2(v-R),

because G_a=0 on the old height-zero circle. These two nonzero vectors are orthogonal. They remain linearly independent near S after shrinking the rectangle and N. Thus (H_z,g_z,one tangential coordinate) are valid local coordinates there. Also a plane-critical point of Gamma_D is exactly a critical point of H_z restricted to Gamma_D, since grad H_z is proportional to I on its incidence plane.

All intersections of nearby E(z,a) with closure(D) are in N. To justify this localization, a contrary sequence of parameters tending to (z_*,0) and source points outside N has a convergent subsequence in the compact closure(D); its limit lies in E(z_*,0) intersect closure(D)=S, a contradiction. This is only localization of real geometric intersections, not arrival or boundedness of an analytically continued field.

## 2. The swept solid and its two endpoints

If every v in S is plane-regular, disk emptiness already implies(T1); the proof is in section4. Otherwise fix one plane-critical v0 in S. Choose sigma in {+1,-1} such that the material lies locally on the increasing side of

    h_z(v)=sigma H_z(v).

At v0, the tangent plane of Gamma_D is h_(z_*)=0. The material-side graph is C2 and has zero first derivative in the two tangent directions.

Fix M>C from(T3). Choose z_-<z_* sufficiently close that the entire construction stays in the above rectangle and Y stays inside B_*. For a small A0>0 define the explicitly prescribed function

    A(z)=A0 exp(-M(z-z_-)),  z_-<=z<=z_*,
    W_z=union_(0<=lambda<=A(z)) E(z,sigma lambda).   (T4)

Near all possible material contacts,

    W_z={0<=h_z<=A(z), g_z<=0}.                     (T5)

Choose A0 small enough that W_(z_-) is disjoint from closure(D). This is possible because E(z_-,0) is compact and disjoint from the compact closure(D), and the disks depend continuously on a. The same A0 can be decreased arbitrarily.

For EVERY sufficiently small A(z_*)>0, int W_(z_*) meets D. Here is the actual material test. At v0 choose a tangent vector w with dh(w)=0 and dg(w)<0; it exists by the independence above. Choose a vector m pointing into material with dh(m)>0. For small r>0, v0+r w+K r^2 m lies in D for a fixed sufficiently large K by the C2 graph. Its g value is negative and its h value is positive O(r^2); by choosing r sufficiently small it is strictly between0 and A(z_*). If needed increase K to make the leading h coefficient strictly positive. Thus the point is in D intersect int W_(z_*). This pays the endpoint for the chosen sign using the SAME material; no box-wide first-hit function is assumed.

The sets W_z are compact and continuously parameterized by a fixed compact disk times [0,1] (use lambda=A(z)theta and a smooth orthonormal frame for I-perpendicular). Therefore the set of z for which W_z meets closure(D) is closed. Its first point z_c satisfies

    z_-<z_c<z_*,
    W_z intersect closure(D)=empty for z<z_c.        (T6)

The strict upper inequality follows from the interior material intersection at z_*, which persists for nearby z. At z_c there is no point of D in int W_(z_c): such an intersection would likewise persist at smaller z. Every contact belongs to Gamma_D; an interior material point on a boundary face of W would have nearby interior W points still in D. The contact set is compact.

## 3. Excluding EVERY critical contact at this first swept-solid time

The bottom h=0 has no contact because z_c<z_* and E(z_c,0) is disjoint from closure(D). Suppose v is any plane-critical contact. If 0<h(v)<A(z_c), the local material normal changes h while a tangential radial move decreases g. This produces a point of D in int W_(z_c), a contradiction. Thus h(v)=A(z_c).

If the material is locally on the decreasing-h side at this v, the same inward radial move and a small material-side normal move give h<A and g<0, again a contradiction. Hence the only remaining possibility is material on the increasing-h side of the top face. This includes the corner g=0; a fixed source point alone is not sufficient there.

Let z_s=z_c-s. At the fixed v, h_(z_c)(v)=A(z_c)>0 and(T3) gives

    partial_z(h_z(v)-A(z)) at z_c
          >= (M-C) A(z_c)=gamma>0,
    h_(z_s)(v)-A(z_s)=-gamma_v s+O(s^2),
          gamma_v>=gamma.                           (T7)

At z_c choose w tangent to Gamma_D with dh(w)=0 and dg(w)=-1. Choose m into material with dh(m)>0. For a fixed L>0 and a sufficiently large fixed K>0, the C2 material graph gives

    v_s=v+L s w+K s^2 m in D,                       (T8)

for all sufficiently small positive s. Choose L large enough to dominate the O(s) change of g caused by z_s. Then

    g_(z_s)(v_s)<0,
    h_(z_s)(v_s)-A(z_s)=-gamma_v s+O(s^2)<0,
    h_(z_s)(v_s)>0.                                (T9)

The O(s) tangential displacement has NO first-order h cost precisely because the contact is critical. The necessary material normal displacement is O(s^2), and the change of dh with z contributes only O(s^2). Thus this argument retains the rim correction instead of silently keeping a source that has left the disk. Equations(T8)-(T9) put actual material inside W_(z_s), contradicting(T6).

This contradiction applies to any critical contact, without selecting a differentiable front or a unique minimizer. Therefore ALL contacts of W_(z_c) are plane-regular. They also all satisfy g=0: a regular contact in the interior g<0 could only touch the smooth top face, which would force its normal to be parallel to grad h; alternatively the local material tangent directions directly give an interior-W point. Either argument contradicts regularity or(T6).

## 4. Selecting one actual disk; all its contacts have the required sign

Pick any contact v_c and set a_c=H_(z_c)(v_c). It is nonzero and sigma a_c in (0,A(z_c)]. The whole E(z_c,a_c) is contained in W_(z_c). Its open disk is disjoint from closure(D): otherwise an interior-disk boundary contact that is plane-regular would yield actual material in that disk, hence in W, and openness of the material intersection would yield an interior-W point. A plane-critical contact was already excluded. The same reasoning excludes interior material points.

Every contact of this disk is a contact of W_(z_c), so all are regular and on its rim. Restrict Gamma_D to this plane. Its material-to-fluid normal in the plane is the nonzero planar projection of nu_D. Since the open disk is in fluid and touches the slice boundary at a closest point, that projection is a positive multiple of R_c-v. Thus nu_D(v).(R_c-v)/B_c>0, proving(T1) for EVERY simultaneous contact, even if the contact set is infinite.

The parameter rectangle can be taken inside any prescribed neighborhood of (z_*,0), then z_- and A0 chosen as above. The resulting apex is on Q by its defining IFT, and in the unchanged B_* by the initial choice. This conclusion uses no Sard theorem and no smoothness or continuity claim about a first-height minimum function.

## Status, hostile checks, and first continuing arrow

This is an AUTHOR_RESEARCH proof candidate, not an accepted extension of review_001. The critical old contact is used only to pay an interior material point at the right endpoint of the swept-solid construction. The top-face sign is deduced at the first swept-solid contact, not inherited from005's incoming circle sign. The rim displacement(T8) pays the source that a fixed-point argument would lose.

Coordinator011 supplied the Q family and uniform F_a observation; both were computed here. Coordinator012 highlighted the rim correction and suggested a nonsmooth front argument. The prescribed exponential barrier(T4) permits a direct first-contact proof without an assumed minimum-front derivative. Neither coordinator note is treated as accepted evidence.

The next mathematical arrow is to match the full actual U^+,U^- and original kernel roots at this Q apex through a common lower-imaginary-height source-gap corridor, then adapt the accepted reverse-strip proof to this real-rotated empty disk. This must be done explicitly: the frozen theorem's statement names the original first disk, so its verdict is not automatically widened to the new apex. After that, all original pieces, Cauchy rim completion and outer plane compensation must still be retained in a genuine forward source transition. No h=0 limit, uniform limit of collars, strict endpoint budget or T_QN exclusion follows from the geometry alone.

Reproduction: differentiate the displayed P and F; construct h,g local coordinates from(T2); check the material graph in(T8) and the two signs in(T9). These are exact finite-dimensional calculations with C2 remainders, not floating-point tests or parameter search.
