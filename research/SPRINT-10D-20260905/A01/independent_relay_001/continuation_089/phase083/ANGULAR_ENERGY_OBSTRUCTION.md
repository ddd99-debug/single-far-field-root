# Complete angular-energy obstruction at the finite decreasing departure

Status: AUTHOR_RESEARCH pending independent audit and fresh submission.
Original problem UNRESOLVED. The radial Poincare and positive-weight
identities are classical methods, not priority claims. The new carrying
input proposed here is their exact application to the complete current
physical pair after a finite real correction beyond the old width test.

## Exact pair and statement

Use normalized y=k O^T x with Oe3=d; k,d and the coefficient-one incident
plane remain fixed in physical coordinates. Set c_plus=2e3,c_minus=-2e3.
For mu=omega3 let r_j(mu)=6+sum_(l=0)^8 beta_jl B_l^8((mu+1)/2).
The obstacles are the complete radial solids about their own centers.
The following strings are exact rational numbers:

    beta_plus=[-0.10847225390155567,1.8,1.0625338804389408,
               -0.2,-0.2,-0.2,-0.2,-0.2,1.0000000000000004]
    beta_minus=[-0.2,0.6459301464936247,-0.2,-0.2,-0.2,
                -0.2,-0.2,1.8,1.8].

Let Omega=D_plus minus closure(D_minus). For every complex v in H01(Omega),

    integral_Omega |grad v|² > (1001/1000) integral_Omega |v|²

when v is nonzero. In particular the COMPLETE Dirichlet spectrum is above
frequency one. The two actual original-unit-plane far fields cannot agree.
In physical coordinates the spectral bound is (1001/1000)k².

Both directed origin-ray widths exceed pi: the positive axial difference is
8000000000000001/2500000000000000 and the negative axial difference is
390847225390155567/10^17. Thus the old maximum-width<=pi test does not
establish this exclusion. The new angular term does. This does not rule out
the whole broad beta box, arbitrary further controls, or original obstacles
outside this specified geometry. A decreasing nonzero far-field residual
is completely consistent with this exclusion.

## 1. Whole geometry and true origin rays

All coefficients lie in[-1/5,9/5]. Bernstein positivity gives
29/5<=r<=39/5 and |r'(mu)|<=8. The radial surfaces are analytic embedded
spheres. Each contains B_(19/5)(0) and is contained in B_(49/5)(0).
For its center c e3, c=plus/minus2, a nonunit outward normal is

    n=omega-(r'/r)(e3-mu omega).

At x=c e3+r omega,

    x dot n=r+c mu-c r'(1-mu²)/r >=r-2-16/r>=151/145>0.

Every origin ray starts inside and ends outside; each wall crossing is
strictly outward. A second crossing would require an intervening inward
crossing, so each origin ray meets the wall exactly once. Let rho_j(eta)
be that unique radius, with eta now the ORIGIN direction's e3 coordinate.
The bodies and their union are origin-radial. Their individual and common
exteriors have radial access to infinity and are connected. The notation
eta and local mu is distinguished in the exact root calculation below.

The complete coefficient box preserves fixed exclusive closed balls
P_j=B_(1/4)(plus/minus7.5e3): own-center distance is at most23/4,
while opposite-center distance is at least37/4. Thus own clearance is at
least1/20 and opposite clearance at least29/20. In particular Omega is
nonempty. Smooth one-sided walls and distinctness do not depend on a
zero residual or on any numerical fit.

## 2. Radial and angular energy retained together

Put L(omega)=(rho_plus-rho_minus)_+. Initially take v smooth and compactly
supported in Omega, extend it by zero, and let w(r,omega)=r v(r,omega).
No obstacle field is being continued through a solid: w here is just a
Sobolev test function. Integration by parts along each ray, with both
endpoint values zero, gives

    integral r² |partial_r v|² dr=integral |partial_r w|² dr.

The cross term from partial_r(w/r) cancels the |w|²/r² term exactly.
The full three-dimensional energy is therefore

    integral_Omega |grad v|²
     =integral[|partial_r w|²+r^(-2)|grad_S w|²] dr dS.

On each nonempty interval of length L(omega), the one-dimensional
Dirichlet sine-series inequality yields

    integral |partial_r w|² dr >=pi²/L(omega)² integral |w|² dr.

Every point has r< R=49/5, and the angular energy is nonnegative. Hence
we may FIRST replace its coefficient r^(-2) by the constant R^(-2).
This ordering matters because the next angular potential can be negative.

For any positive smooth phi on the whole sphere and any complex smooth a,
integration by parts proves the exact identity

    integral_S |grad_S a|²
     =integral_S phi² |grad_S(a/phi)|²
       +integral_S (-Delta_S phi/phi)|a|².

Apply this at each r to the zero extension of w, and choose
phi(omega)=exp(2 eta), eta=omega3. Direct differentiation gives

    -Delta_S phi/phi=4 eta²+4 eta-4.

Combining the preceding NONNEGATIVE-energy comparison and this identity,

    integral_Omega |grad v|²
     >=integral_Omega [pi²/L(eta)²
             +(4 eta²+4 eta-4)/(49/5)²] |v|².

Values where L=0 do not contain Omega and impose no condition. Smooth
compactly supported approximation extends the eventual uniform lower
bound to every v in H01(Omega), including rough intersection seams.
No finite spherical modes or eigenvalue approximations enter this argument.

## 3. Complete exact inequality for this geometry

The producer `escape_angular_certificate.py` encloses origin-ray roots by
integer intervals with common denominator2^100. For s>0 and origin cosine
eta, set

    q=sqrt(s²+4-2c s eta), local_mu=(s eta-c)/q,
    F(s,eta)=q-r(local_mu), c=plus/minus2.

By section1 the unique true root is rho_j(eta). F<0 is the actual inside
side and F>0 the outside side. The exact code encloses q by integer square
root and r by all eight de Casteljau stages. It also intersects q with the
proved geometric bounds s-2<=q<=s+2 and r with[29/5,39/5]. These are valid
REAL geometry bounds, not assumptions about complex continuation.

On an angular cell I, the lower radial bracket is retained only when the
ENTIRE interval evaluation F(s,I) is strictly negative; the upper bracket
is retained only when the ENTIRE evaluation is strictly positive. The
initial brackets3 and10 are justified analytically by distance bounds5<29/5
and8>39/5, and are checked by the clipped intervals. The two35-step searches
need no monotonicity of interval overestimation: every finally retained
endpoint is tested with its required sign. Unique true ray crossing makes
these signs sufficient to enclose every root for every eta in the cell.

Consequently L on I is at most rho_plus.upper-rho_minus.lower. The code
uses the exact minimum of4 eta²+4 eta-4 on I (vertex eta=-1/2 included).
It computes a strict rational LOWER bound for pi from

    pi=16 atan(1/5)-4 atan(1/239),

using16 and15 alternating terms respectively. The first truncated atan
is a lower bound, the second an upper bound. The identity follows by the
tangent addition formula and the angle range0<4atan(1/5)-atan(1/239)<pi/2.

Adaptive dyadic subdivision terminates with13 closed cells whose interiors
are disjoint and whose union is[-1,1]. `ESCAPE_ANGULAR_CERTIFICATE.json`
contains EVERY bracket, cell and rational lower bound. On every cell with
positive width upper bound it checks exactly

    pi_lower² / width_upper²
      + min_I(4 eta²+4 eta-4)/(2401/25) >1001/1000.

No floating point enters these tests. Cells of nonpositive width upper
bound contain no Omega. The actual return reports13 covered cells,
0 unresolved cells and complete=true. The smallest margin is positive;
the producer's exact rational comparisons, not printed decimals, carry it.
The preliminary broad-cell interval failures and their repairs remain
in v0/v1 source and logs; neither failed version produced a theorem claim.

This proves the strict energy bound in the statement. Compactness of H01
in L2 for this bounded open set follows by zero extension to a containing
box and its sine-series tail bound, if a spectral formulation is desired.
The contradiction below needs only the proved energy inequality.

## 4. Return to the unchanged complete physical pair

Assume for contradiction that these two actual original-unit-plane far
fields agree. Their outgoing difference has zero full far field and hence
vanishes outside a sphere by its complete spherical Hankel expansion.
Interior analytic continuation makes U_plus=U_minus on the connected
common exterior, whose radial accessibility was proved in section1.

The ACTUAL U_minus is defined on all of Omega. Its trace is zero on the
whole boundary of Omega: on its own wall by sound softness; on the exposed
plus wall by equality from the common exterior and the plus zero wall;
on intersections by continuity. No opposite field is read in its solid.

Smoothness up to the original minus wall allows U_minus, multiplied by a
large smooth cutoff, to be extended by zero across its OWN solid as a
Lipschitz function. Its whole boundary trace on Omega is zero, so its size
there is bounded by a constant times distance to the complement. Cutting
off an epsilon boundary layer changes the H1 norm by a quantity tending
to zero: the derivative O(epsilon^-1) is canceled by this distance bound,
and the measure of the interior layer tends to zero. Subsequent interior
mollification proves U_minus|Omega belongs to H01(Omega), without assuming
finitely many intersection pieces, a Lipschitz seam or a classical defect
normal. Both actual phases and every old wall are retained.

Testing its genuine Helmholtz equation with its conjugate gives

    integral_Omega |grad U_minus|²=integral_Omega |U_minus|².

The strict energy bound forces U_minus=0 on nonempty Omega. Unique
continuation on its connected true exterior then forces it identically
zero, contradicting U_minus=exp(iy3)+outgoing at infinity. Thus the complete
physical far fields differ. This argument is a STATIC restriction on this
specified pair, not a repairability, continuation-path or arbitrary-class
reduction assumption. All individual scattering problems retain the
nonhomogeneous unit incident sphere data.

## Reproduction, scope and first original gap

Run `escape_angular_certificate.py` with the existing installed interpreter.
It reads only the exact frozen root ESCAPE_CORRECTION geometry and writes
its exact certificate. The finite-wave response is independently bounded
by A2; no response approximation is a premise of the spectral exclusion.

This result demonstrates an actual failure of the proposed inference
"cross both pi-width tests while decreasing the physical residual, hence
the endpoint has escaped thin-defect obstructions." The stronger angular
energy remains an obstruction here. It does NOT prove that passing this
new sufficient test, or increasing the width further, yields matching.
First original open arrow: enough actual full-field correction to a
distinct legal zero endpoint, or an all-original-class impossibility proof.
