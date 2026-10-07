# C097 Role C — proof of the scoped crossing-angle exclusion

This is a complete author-side proof candidate of C-angle and C-SE in STATEMENT.md. It is not a verified proof of the original full CB/SC targets. No author-side review or verifier call has been made. Field values below are always taken in the field's own physical fluid or as its one-sided boundary traces.

# Lemma C1: complete far-field equality and its locality

## statement

Under the fixed physical hypotheses in STATEMENT.md, equal complete complex far fields imply U1=U2 on Ginf, the unbounded common-fluid component. No equality on a bounded common-fluid component follows without another argument.

## proof

Outside a ball containing both materials, w=s1-s2 solves Helmholtz and is outgoing. In the complete orthonormal spherical harmonic basis Y_lm, its coefficient at radius r is c_lm*h_l^(1)(kr). The outgoing radial asymptotic h_l^(1)(kr)=(-i)^(l+1)*exp(ikr)/(kr)+O(r^-2) identifies the corresponding far-field coefficient as 4*pi*(-i)^(l+1)*c_lm/k. Equal full far fields therefore set every c_lm to zero, for every l>=0 and -l<=m<=l. Completeness gives w=0 outside that ball. Interior unique continuation for the constant-coefficient Helmholtz equation extends equality throughout the connected component Ginf. This is the actual all-mode argument of C096 Lemma4.1, without truncation or changed incidence.

# Lemma C2: smooth-wall infinite-order continuation

## statement

Let U be C-infinity up to a smooth boundary patch, solve (Delta+k^2)U=0 on one side, and have zero trace on that patch. If every tangential derivative of its one-sided normal derivative is zero at a point x0, then U vanishes locally on its physical side. In particular, a nontrivial actual scattering field with connected own exterior cannot have a zero ambient one-sided jet of every order at a boundary point.

## dependencies

This is C096 Lemma6.1 in the exact repaired proof, whose full argument is reproduced here. Imported theorem: **Garofalo–Lin strong unique continuation**. Let O be a connected open subset of R^n, n>=3, and A a real symmetric matrix with Lipschitz entries, uniformly elliptic: there exist 0<lambda<1 and L<infinity with lambda*|xi|^2 <= xi.A(x)xi <= lambda^-1*|xi|^2 and |A(x)-A(y)|<=L|x-y|. If a real w in H1_loc(O) weakly solves div(A grad w)=0 and, at some X0, integral over B_r(X0) of |w|^2 is O(r^N) for every N as r tends to zero, then w is identically zero. Source: paper_id=DOI:10.1512/iumj.1986.35.35015, theorem_id=Theorem1.2(i), arXiv id=not applicable; Garofalo and Lin, Indiana Univ. Math. J.35 (1986),245–268. The statement, coefficient assumptions, and the proof on pp.256–257 reducing infinite-order vanishing to their doubling theorem were read in the local downloaded source. The doubled-frequency estimate is an imported analytic theorem, not re-established here.

## proof

Use normal coordinates Phi(y,t)=b(y)+t*nu(y), t>=0 on the fluid side. Put v=U composed with Phi. The Euclidean metric is block diagonal, ds^2=G_ab(y,t)dy_a dy_b+dt^2, with J=sqrt(det G)>0. The equation is

    dt(J*dt v)+dy_a(J*G^ab*dy_b v)+k^2*J*v=0.

All tangential derivatives of v(y,0)=0 vanish. All tangential derivatives of dt v vanish at x0 by hypothesis. Solve the equation for dt^2 v and differentiate: induction on the number of normal derivatives shows that every mixed derivative of v at (x0,0) vanishes. Each right-hand term contains fewer normal derivatives than the term being solved for.

Introduce a fourth variable z and W(y,t,z)=exp(k*z)*v(y,t). Then W solves the potential-free divergence equation with

    A4=diag(J*G^-1,J,J),
    div4(A4 grad4 W)=0.

The last entry gives dz(J*dz W)=k^2*J*W. Oddly reflect W in t and evenly reflect every displayed block of A4, using |t|. On a small full coordinate ball the resulting matrix is real, symmetric, Lipschitz and uniformly elliptic. There are no mixed t-tangential coefficients. Zero trace gives an H1 odd extension. The normal conormal is even, so weak integration by parts across t=0 has no surface source. The flat jet gives pointwise decay of every power and hence infinite-order L2 vanishing. Apply the imported theorem separately to the real and imaginary parts in dimension four. This yields local vanishing on the original physical side.

This reflection is in auxiliary coordinates for a continuation proof. It never treats the physical field as an actual Helmholtz solution inside material. Smooth boundary regularity for U follows by local flattening, zero-Dirichlet elliptic regularity and bootstrapping, as in the frozen C096 proof. A completely flat ambient one-sided jet implies a flat tangential jet of the normal derivative by the chain rule, so the same conclusion applies.

For an actual field, local zero propagates through its connected own exterior by interior continuation. It would give U=p+s=0 near infinity, impossible because |p|=1 while s=O(1/r). Thus an actual field has a finite nonzero Taylor jet at every boundary point.

# Lemma C3: the first physical Taylor term has two zero planes

## statement

Assume equal far fields and let x0 be an accessible transverse crossing. The first nonzero ambient one-sided Taylor term P_N of U1 at x0 is a nonzero homogeneous harmonic polynomial vanishing on both tangent planes T_x0 Gamma1 and T_x0 Gamma2.

## proof

Use signed smooth defining coordinates f1,f2 near x0, with Gj={fj>0}. Transversality makes (f1,f2,z) a smooth local coordinate system. In a sufficiently small coordinate box the common sector {f1>0,f2>0} is connected and, by accessibility, belongs to Ginf. The wall half-sheet {f2=0,f1>0} is approached through that sector. Lemma C1 and the zero trace of U2 imply

    U1=0 on Gamma2 intersect G1 in this box.

The evaluation is on Gamma2 outside D1, where U1 exists; U2 enters only by its exterior boundary limit. The complete zero trace on Gamma1 is part of its own scattering problem. No trace is imported from a hidden fluid component.

By smooth boundary regularity, U1 has all one-sided derivatives at x0 and a Taylor expansion from closure(G1). Such Taylor statements follow in a smooth boundary chart and by the chain rule; a smooth extension may be used purely to name the derivatives, but no PDE or field value in material is used. Lemma C2 and nontriviality give a least degree N with nonzero homogeneous Taylor polynomial P_N. N>=1 because the boundary value is zero.

For every compact set of vectors v in the interior exterior tangent half-space, x0+t*v is in G1 for sufficiently small positive t. Taylor expansion with derivatives gives

    t^-N U1(x0+t*v) -> P_N(v)

in C2 on such compact sets (degrees N=1 are automatically harmonic). Scaling the PDE gives Delta_v(t^-N U1(x0+t*v))+k^2*t^2*(t^-N U1(x0+t*v))=0. Thus Delta P_N=0 on the open half-space and, being a polynomial identity, everywhere.

For every tangent vector v in T_x0 Gamma1, a smooth boundary curve x(t)=x0+t*v+O(t^2) lies on Gamma1, so zero trace and the first-nonzero Taylor expansion give P_N(v)=0. The same argument on the exterior half-sheet of Gamma2 applies to all v in the open half of T_x0 Gamma2 satisfying df1(x0)v>0. The restriction of P_N to this second plane is a polynomial zero on an open subset, hence zero on the whole plane. This last continuation is only a polynomial identity, not continuation of U1 through D1.

# Lemma C4: harmonic-polynomial angle arithmetic

## statement

Let P be a nonzero homogeneous complex harmonic polynomial on R3 which vanishes on two distinct planes through the origin. Then their unoriented angle alpha is a rational multiple of pi.

## proof

Take their intersection as the z-axis, and write

    P(x,y,z)=sum_{j=0}^N z^j Q_j(x,y),

where Q_j is homogeneous of degree N-j. Let m be the largest index with Q_m nonzero. The coefficient of z^m in Delta P is

    Delta_xy Q_m + (m+2)(m+1) Q_(m+2)=Delta_xy Q_m.

It is zero. Thus Q_m is a nonzero two-dimensional homogeneous harmonic polynomial. On either plane P is identically zero, so comparison as a polynomial in z says that each Q_j, in particular Q_m, vanishes on the associated line in the xy-plane. Its degree n=N-m cannot be zero, since a nonzero constant does not vanish on a line.

For n>=1, polar coordinates and Delta_xy Q_m=0 give Q_m=r^n q(theta), with q''+n^2 q=0. Hence Q_m=r^n(A cos(n theta)+B sin(n theta)) for complex constants A,B. Choose the first line at theta=0. Its zero condition gives A=0 and B nonzero. On a second line at angle alpha, sin(n alpha)=0. Therefore n*alpha is in pi*Z. This proves alpha/pi rational, with no missing z-dependent modes.

The angle between outward normals is beta, whereas the unoriented plane angle is alpha=min(beta,pi-beta). Replacing an angle by its supplement or changing a normal's sign preserves rationality after division by pi. The proof does not identify these conventions silently.

# Lemma C5: geometry and connected varying-angle arc

## statement

For the exact pair C-SE, both obstacles are legal SC materials, the pair is nonnested with no shared open wall, common fluid has no hidden component, and one connected transverse intersection arc has nonconstant normal angle.

## proof

D1 is a round ball. D2 is the image of that ball by diag(2,1/2,3/2), an invertible positive linear map. Consequently both closures are smoothly embedded closed balls; the materials and full boundaries are connected and the materials are simply connected. Each own exterior is connected by radial escape. Neither material contains the other: (3*a/2,0,0) belongs to D2 and is exterior to closure(D1), while (0,3*a/4,0) belongs to D1 and is exterior to closure(D2).

Put A=diag(1/4,4,4/9). At any common boundary point, |x|^2=x.Ax=a^2. Parallel normals would imply Ax=lambda*x. The two displayed identities force lambda=1, but 1 is not an eigenvalue of A. Thus every crossing is transverse. In particular there is no shared open wall.

In each direction theta, the radial material endpoints are a and a/sqrt(theta.Atheta). Thus

    G1 intersection G2 = {r theta: r>max(a,a/sqrt(theta.Atheta))}.

Every point escapes along its own outward ray; points can be joined on a sphere of radius R>2a. This proves the whole common fluid is connected and unbounded. There is no omitted hidden chamber. It also verifies accessibility at every crossing.

An explicit connected arc of their intersection is, for 0<=t<=pi/2,

    x1(t)=a*sqrt(4/5)*cos(t),
    x2(t)=a*sqrt((1/5)*cos(t)^2+(5/32)*sin(t)^2),
    x3(t)=a*sqrt(27/32)*sin(t).

The square root for x2 is positive throughout. Direct substitution gives |x(t)|^2=x(t).A*x(t)=a^2. The velocity does not vanish: in the interior x1'<0 and x3'>0; at the two endpoints at least one of these derivatives remains nonzero. Thus this is one smooth connected crossing arc, not two unrelated points or different fluid branches.

The actual outward normals are nu1=x/a and nu2=Ax/|Ax|. Therefore

    cos(beta(t))=a/|Ax(t)|,
    |Ax(t)|^2/a^2=(13/4)*cos(t)^2+(8/3)*sin(t)^2.

At t=0, cos(beta)=2/sqrt(13); at t=pi/2, cos(beta)=sqrt(3/8). They are distinct since 13/4 differs from 8/3. Both values lie strictly between 0 and 1; along this arc beta is acute, so beta equals the unoriented angle alpha. It varies continuously over a nondegenerate interval. In particular that interval contains a value with beta/pi irrational. No claim that either exact endpoint itself is irrational is needed.

# Final scoped theorem: C-angle and C-SE

## statement

Fix k>0,d in S2 and the coefficient-one p(x)=exp(i*k*d.x). Let D1,D2 be nonempty bounded smooth one-sided C-infinity materials with connected own exteriors, and let Uj=p+sj be their actual sound-soft fields with zero values on every material wall and sj alone outgoing. If their complete complex far fields agree, every accessible transverse crossing has normal angle beta with beta/pi rational, and beta is constant on each connected accessible smooth crossing arc. Hence a nonconstant such angle excludes equal data. In particular, for every a>0 the two nonnested SC materials

    D1={x: x1^2+x2^2+x3^2<a^2},
    D2={x: x1^2/4+4*x2^2+4*x3^2/9<a^2}

have unequal complete far fields for this original k,d,p.

## proof

Equal data give Lemma C1. At every accessible transverse crossing, Lemmas C2 and C3 supply a nonzero homogeneous harmonic Taylor polynomial on the two tangent planes. Lemma C4 forces alpha/pi, equivalently beta/pi, to be rational. Normals vary smoothly on a smooth crossing arc, so beta is continuous there. Its image from a connected arc is connected, while a connected subset of the rational multiples of pi has only one point. Thus beta is constant.

For the explicit pair all hypotheses hold by Lemma C5, but the normal angle varies on the exhibited connected accessible arc. This contradiction proves unequal complete far fields. It excludes this finite family at every k>0 and every incidence direction; no field symmetry, smallness, simple eigenvalue, thin limit, finite-mode approximation, or free wall load enters.

## Scope, first open arrow, and reproducibility

This does not settle all SC or CB. It says nothing by itself about constant rational-angle crossings, hidden crossings, tangencies, or separated boundaries. The explicit local field Im((x+i*y)^n)*exp(i*k*z), n>=2, satisfies Helmholtz and has rational-angle zero planes; thus local jets alone cannot exclude that remaining case. It is not an actual finite-scatterer field p+outgoing.

First open arrow: add an actual global original-plane constraint or matching construction for nonnested geometries that pass the constant-rational-angle test. No such arrow is claimed here.

All finite geometry arithmetic was reproduced by geometry_check.ps1; its successful exact-rational log is evidence/geometry_check.json. The Python equivalent is retained but its attempted execution produced no output, so it is not the executed evidence. The actual all-mode sphere response, affine outer load, and full bounded-domain kernels are documented in ORIGINAL_PLANE_MATCHING.md. Dependency statements, applicability and provenance are in DEPENDENCY_SCOPE.md. No computation is used as a replacement for the analytic proof.
