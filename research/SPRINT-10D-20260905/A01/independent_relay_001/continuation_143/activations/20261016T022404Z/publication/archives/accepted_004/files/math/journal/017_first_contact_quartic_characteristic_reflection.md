# First contact and the opposite quartic characteristic: exact geometry

AUTHOR_RESEARCH after packet004; not independently reviewed. This is tied
to the SAME actual first source incidence of the original quartic zero
branch. It is not a new geometry family or a general source-cycle formula.
It tests a specific possible use of the JOINT zero-wall/source structure.
No analytic reflection or source-singularity theorem is assumed below.

## 1. Coordinates adapted to the supplied escape curve

Take Q=I; a signed permutation gives the identical calculation. Use the
real orthonormal coordinates

    X1=y1, X2=(y2-y3)/sqrt2, X3=(y2+y3)/sqrt2.

Write b=z L(z)>0. Then the SAME Y becomes

    Y=(z,b,i b),  b^4=(z^4+z^2-1)/2, z>rho,
    P(X)=X1^2+X2^2+X3^2+X1^4
                     +(X2^4+6X2^2X3^2+X3^4)/2-1.

The actual quartic normal is

    N=grad P(Y)=(n,m,i ell),
    n=2z+4z^3, m=2b-4b^3, ell=2b+4b^3,
    chi=N.N=n^2-32b^4=4(4-3z^2+4z^6)>0.                (G1)

The final equality follows by substituting b^4; it is the same supplied
noncharacteristic identity. The curve derivative obeys

    b'=n/(8b^3), N.Y'=0.                                (G2)

Real source incidence q_Y(v)=0 means EXACTLY

    v=(x,s,0), (x-z)^2+(s-b)^2=b^2,
    s>=0.                                               (G3)

If s=0 the source is v=(z,0,0), outside closure(K), since z>rho. For sources
inside K one therefore has s>0 and the rational parameter

    theta=(x-z)/s,
    x=z+2b theta/(1+theta^2), s=2b/(1+theta^2).           (G4)

This parameter is a real coordinate on the SAME incidence circle, not a
new angular source assumption on D.

## 2. The first-contact inequality is essential

Now assume closure(D) is contained in K and equal data, only for this
investigation of the strictly nested branch. Packet002 supplies the full
starting zero germ and forces a first incidence z_*. For ANY source v at
that first incidence, v belongs to K. It has X3=0, so q_(Y(z))(v) is real
for every real z>rho, and is strictly positive for rho<=z<z_*.
Consequently its derivative, with v held fixed, satisfies at z_*

    partial_z q_(Y(z))(v)=2(z-x)-2b's
                         =-2s(theta+b') <=0.

Thus every actual first-contact source in K has

    theta>=-b'=-n/(8b^3).                               (G5)

This does not require a nondegenerate fold, an isolated contact, or a
nonzero actual density. Omitting (G5) loses the conclusion below.

## 3. Exact opposite null direction and its real source

Set w=v-Y, so w.w=0. The two roots of the Helmholtz principal symbol with
the same restriction to the complex tangent plane of P=0 are w and

    w_ref=w-2(N.w)N/chi.                                (G6)

This is a purely algebraic orthogonal reflection of a covector, NOT a
claimed reflection law for the actual field. It preserves the bilinear
square and the tangent restriction. Here

    d=N.w=n(x-z)+m s+8b^4 is real.

Write w_ref=(X_ref,T_ref,-i b_ref). Then

    b_ref=b+2d ell/chi>0.                               (G7)

Indeed, if r_N=sqrt(n^2+m^2)>ell, the range of d on the circle is
b[ell-r_N,ell+r_N]. Hence b_ref>=b(r_N-ell)/(r_N+ell)>0.
The rescaled null direction (b/b_ref)w_ref therefore corresponds to a
REAL source on the SAME incidence circle:

    v_ref=Y+(b/b_ref)w_ref.                              (G8)

Thus the proposed shortcut that the reflected direction is never real is
FALSE for this actual quartic path. A stronger use of FIRST contact is
required. Scaling is positive, so (G2) also gives

    partial_z q_(Y(z))(v_ref)
        =(b/b_ref) partial_z q_(Y(z))(v).                (G9)

For the finite rational parameter, direct substitution into (G8) gives

    theta_ref=-(n theta+4b)/(8b^3 theta+n).              (G10)

One direct check is to put g=4b^3 theta^2+n theta+2b and d=s g. The ratio
for theta_ref has numerator chi theta-2ng and denominator chi+16b^3g.
They factor as -(n theta+4b)(n+8b^3theta) and (n+8b^3theta)^2.
At theta=-b' the image is the omitted circle point v_ref=(z,0,0).

The fixed parameters are

    theta_-=-b'-sqrt(chi)/(8b^3),
    theta_+=-b'+sqrt(chi)/(8b^3)
            =-4b/(n+sqrt(chi)).                         (G11)

theta_- is incompatible with (G5). The other fixed source will be shown
strictly outside K; therefore actual strictly nested first contacts are
also nonglancing with respect to the quartic: N.w !=0.

## 4. The outward fixed source and its entire forward arc are outside K

First, -1/2<theta_+<0. Here is an exact convenient bound, not a scan.
Set t=z^2 and L=b/z. We have t>61/100 because (61/100)^2+61/100<1,
and L<89/100 because L^4<=5/8<(89/100)^4. Therefore

    n-4b-2b^3
      =2z[1+2t-2L-tL^3]
      >2z[(1295031/1000000)(61/100)-78/100]
      =2z(996891/100000000)>0.

If 8b<=n then n+sqrt(chi)>8b immediately. Otherwise, squaring the two
positive quantities shows the same conclusion from
chi-(8b-n)^2=16b(n-4b-2b^3)>0. Hence
4b/(n+sqrt(chi))<1/2, as asserted.

For any real circle point put X=x-z. Direct expansion, using
X^2+s^2=2bs, gives the EXACT identity

    P(v)-d
      =X^2[(X+2z)^2+2z^2]+s^4/2+4b^3s-6b^4.           (G12)

At theta=theta_+ one has d=0 and s/b=2/(1+theta_+^2)>8/5.
The last three terms in (G12) consequently exceed

    b^4[(8/5)^4/2+4(8/5)-6]=(2298/625)b^4>0.

The first term is nonnegative. Thus P(v(theta_+))>0. For
theta_+<=theta<=0, both x and s increase with theta: x'>0 and s'>=0.
Also x>=z-b>0, since L<1. The real partial derivatives
P_x=2x+4x^3 and P_s=2s+2s^3 are positive. P(v(theta)) therefore increases
on that interval. For theta>=0, x>=z>rho already gives P(v)>0. We have proved

    theta>=theta_+  ==>  v(theta) is outside closure(K).  (G13)

No assertion was made about the other arc, which may contain actual
reference and competitor incidence points.

## 5. Consequence for EVERY strictly nested first-contact source

An actual first-contact v in K satisfies (G5) and cannot satisfy (G13).
Hence

    -b'<=theta<theta_+.                                 (G14)

If theta=-b', its reflected source is (z,0,0), outside K. Otherwise
put a=sqrt(chi)/(8b^3)>0. Equation (G10) yields

    (theta_ref+b')(theta+b')=a^2.

Since 0<theta+b'<a by (G14), theta_ref+b'>a, or theta_ref>theta_+.
Equation (G13) again gives

    P(v_ref)>0.                                         (G15)

Thus the opposite null direction associated with ANY actual first-contact
source of a strictly nested competitor corresponds to a real incidence
point STRICTLY OUTSIDE K. It is not on Gamma_D. All first-contact sources
are nonglancing relative to the quartic, and no two of them supply the
opposite pair (G6). Multiple or nonisolated first contacts are not excluded
by assumption; each obeys the same argument.

This is new geometry at the actual required first crossing. It is NOT a
proof that its physical field has a singularity, or that singularities can
be indexed only by these real source points. It is also not yet a new
competitor exclusion.

## 6. Precise analytic mechanism now being tested

Before z_* the actual u_D and u_D^sharp are holomorphic in full balls from
the compact-gap real-source formula, and their restrictions vanish on the
FULL two-variable quartic germ. Since P1(Y)!=0, local holomorphic division
u_D=P A is legitimate THERE. This uses interior analyticity in the actual
fluid and actual paid kernels, not an unpaid analytic-D boundary theorem.
No quotient, pole type or normal-data radius is asserted AT z_*.

For an analytic second-order operator, (G6) is the two-root principal-symbol
calculation for opposite normal characteristics at a noncharacteristic
zero wall. The tempting analytic step is that a genuine obstruction to
continuation of a solution with zero Dirichlet restriction must have both
characteristic contributions. If one could prove, for THIS actual Green
source germ, that any obstruction at z_* is exhausted by its actual real
first-contact sources, (G15) would rule out the opposite contribution and
force cancellation/removability at this crossing.

That analytic implication is NOT proved. A radial ODE, scalar zero trace,
formal pole ansatz or smooth source chart does not prove it. It requires a
precise theorem or direct argument on the same full germ, actual density,
source branches and transverse domain. Other complex source continuations
or intersecting singular components cannot silently be omitted. The primary
continuation screen012 was read; none of its literature results is imported.

First open arrow: the actual full two-variable quartic zero germ plus the
actual Green source at its first contact -> cancellation/removability when
the opposite characteristic has no actual source on Gamma_D, as proved
geometrically in (G15). This is now a concrete joint-source/zero-wall test;
it is stronger and more specific than requesting an unknown analytic norm.
