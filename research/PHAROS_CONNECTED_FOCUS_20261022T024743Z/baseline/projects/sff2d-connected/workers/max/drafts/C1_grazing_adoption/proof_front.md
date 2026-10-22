This proof has no fact-graph predecessors. All geometric, current and
residual inputs are proved inside this unit. The external canonical
formulas used below are from [NAA]: M. A. Nethercote, R. C. Assier and
I. D. Abrahams, Analytical methods for perfect wedge diffraction: a review,
arXiv:1905.10562v1 (2019), Wave Motion 93 (2020), 102479,
DOI 10.1016/j.wavemoti.2019.102479, Sections 1, 2.1, 5.1--5.2 and
Appendix A. That exact version is the sole version listed on the arXiv
page checked for this proof. Its source convention is expanded below.
Only exact one-vertex formulas are imported, not a finite-screen estimate
or a GTD/UTD approximation. [DLMF] denotes NIST Digital Library of
Mathematical Functions, the exact Bessel identities quoted where used.

1. The finite screen, common traces, and the actual inverse.

Traverse T from E_minus to E_plus. Its graph x1=f(x2) has successive
slopes -1,-tan(phi),1. Thus f is convex and Lipschitz with constant at
most one. It is an embedded arc. The two open graph sides connect around
its endpoints, so its complement is connected. In particular this finite
screen encloses no bounded fluid component. Its points lie at distances
between cR and CR from each fixed central ball, for all sufficiently
large R: the panel center is r u, the panel length is O(sqrt(R)), and
the two legs have positive first component and length at most R/16.
All constants in this paragraph are uniform on I_theta and the stated
length intervals. The three finite lengths tend to infinity.

The following finite-R argument supplies the meaning of the inverse;
none of its operator constants is claimed uniform in R. A common trace
in V_R has a global H^1 lift by its definition. Traces on the two sides
agree. For a solution with that trace, subtracting the lift leaves the
zero-trace Friedrichs form condition in the statement. The local sector
description of a polygonal arc has the same condition: extend by zero
across a zero face, use the half-plane trace criterion there, and near
vertices first truncate the function to be bounded, then use polar
cutoffs of arbitrarily small energy and smooth away from the faces.
Take a diagonal limit after removing the truncation. A point has zero H^1 capacity in two
dimensions, as is seen by the cutoff which is linear in log r on an
annulus; its squared gradient integral is 2pi/|log epsilon|. This does
not permit logarithmically singular solutions, whose gradient energy
is infinite. It supplies the density characterization of the form
condition at the finitely many endpoints and nodes.

For clarity one can obtain A_R by a compact perturbation of the modified
Helmholtz layer. Let A_i be the trace of (-Delta+1)^(-1) applied to
a source supported on T. The quotient Hilbert norm on V_R identifies
V_R' isometrically with the H^1-minimal lift through this Riesz map.
Equivalently, for q in V_R', solve

 integral (grad u.grad conjugate(v)+u conjugate(v))
                   =<q,Tr_T conjugate(v)> for all v in H^1(R^2).

The trace A_i q is the Riesz inverse on the trace quotient. Thus A_i is
an isomorphism V_R'->V_R. Complex conjugation in this energy argument
does not change the bilinear convention for the subsequent layer pairing.

A_R-A_i is compact in these spaces. Here is a local verification of
the smoothing needed for this assertion. A trace-dual source supported
on the compact T is an H^(-1)(R^2) distribution. At high Fourier
frequencies, the difference of the free multipliers
(|xi|^2-1)^(-1) and (|xi|^2+1)^(-1) is of order -4. It therefore maps
H^(-1) to H^3 locally after fixed cutoffs. Near the frequency circle
|xi|=1 the outgoing prescription is the distributional boundary value
(|xi|^2-1-i0)^(-1). The Fourier transform of a compactly supported
H^(-1) distribution is smooth, with every fixed derivative bounded on
compact frequency sets by its H^(-1) norm times a constant depending
on the source support. Pairing this smooth transform with the compact
frequency distribution gives a smooth kernel, with every fixed local
derivative bounded. Consequently the localized difference maps bounded
sets of V_R' to bounded sets of H^3 near T. A further cutoff and the
compact inclusion H^3 into H^1 on a bounded ball make its trace compact
in the quotient V_R. The same description, using the common logarithmic
singularity of the two kernels, gives S_T q in H^1_loc for every q.

It remains to check injectivity. If A_R q=0, u=S_T q has zero common
trace, finite local energy and is outgoing. Testing its weak equation
with a radial cutoff times conjugate(u) gives zero imaginary flux
through every sufficiently large circle. The inner faces contribute
zero because of the Friedrichs condition; the test follows by density
without a vertex boundary term. Outside such a circle u has a convergent
outgoing Fourier-Hankel expansion. Its flux is a positive constant times
the sum of the squared modal coefficients: this follows from
J_n Y_n'-J_n'Y_n=2/(pi r), angular orthogonality and passage from finite
partial sums in the circle energy norms. Zero flux therefore makes all
coefficients zero. The constant-coefficient Helmholtz equation makes u
real analytic in the complement (local separation in a disk retains
only the regular Bessel modes and their convergent power series);
continuation along its connected
complement gives u=0 there. Since u is H^1_loc, it is zero as a whole-plane
distribution. Finally (-Delta-1)S_T q=q as a supported distribution,
so q=0. Fredholm index zero now proves that A_R is an isomorphism.

It follows that D_T[f]=S_T A_R^(-1)f exists, has exactly the prescribed
common trace, and is the unique outgoing energy solution. The same
flux argument proves uniqueness without assuming a layer representation.
Symmetry Phi(x,y)=Phi(y,x), first for smooth sources and then by dual
continuity, implies the bilinear transpose symmetry of A_R and its inverse.
Thus

 D_T[-f](x)=-<A_R^(-1)Phi_x,f>.                         (P1)

No full resolvent smoothing of arbitrary domain indices has been used.
Only a localized difference of two free kernels gained extra regularity
in the compactness argument, not the full Helmholtz resolvent itself.

2. Canonical source and normal conventions, with complete primary residual.

In [NAA] the time factor is exp(-i omega t), the fluid region is
-a<vartheta<a, and its incident plane is exp[-is cos(vartheta-I)].
The total field obeys the finite-energy vertex branch and the outgoing
condition after its geometric waves are removed. For Dirichlet faces,
the exact residue-one spectral function and solution, equations
(2.13)--(2.14), are

 S(z)=nu cos(nu I)/(sin(nu z)-sin(nu I)), nu=pi/(2a),
 U=p(V)/(2pi i) integral_(gamma_++gamma_-)
                        exp(-is cos z)S(vartheta+z)dz.    (P2)

The Sommerfeld contours lie in the decay half-strips of exp(-is cos z),
pass on the incoming-residue side of the single pole at I, and deform
to the two outgoing steepest contours through -pi and pi. The equivalent
locally convergent formula from Appendix A is exactly the U_V series
in the statement. Its coefficient is 4nu and its radial phase coefficient
is exp(-i pi nu m/2). These conditions or that series specify the contour
solution without an arbitrary added incident component.

These formulas also show the locally convergent radial branch is the
Friedrichs branch, not a solution with an added singular vertex source.

The angular intervals in the statement have endpoints
pi/2+phi,7pi/4 at A and pi/4,3pi/2+phi at B. They are the exposed
sectors between their actual rays. In each case mu_V+I_V=pi, so the
unit-vertex solution has incident field p(x)/p(V), and the factor p(V)
in (P2) restores exactly p(x). Also |I_V|<pi-a_V, uniformly
away from equality in this compact parameter set. Both faces are strictly
illuminated. On each exposed side the residue is p minus its reflected
plane. Its derivative into that fluid side, namely in direction -N,
is -2i(e1.N)p. The other sector has zero total field. Therefore the
distributional normal-current source is positive j delta_ray, and the
layer representation has the sign U=p-Sj because (Delta+1)Phi=-delta.

For later use, here is the exact remainder estimate behind the primary
symbols, rather than only a far-field diffraction coefficient. Removing
the geometric residues in (P2) and setting
z=v+i log(sec v-tan v), -pi/2<v<pi/2, gives [NAA (5.1)--(5.5)]

 p(V)exp(is)/(2pi i) integral_(-pi/2)^(pi/2)
  exp[-s sin v tan v]
  [S(vartheta+pi+z)-S(vartheta-pi+z)](1-i sec v)dv.        (P3)

In a fixed neighborhood of either face the remaining spectral factors
and their angular derivatives are pole-free. Normal differentiation
introduces 1/s. On |v|<=s^(-2/5), expand the analytic factor and rescale
v=s^(-1/2)t; sin v tan v=v^2+O(v^4). Gaussian moment integrals bound
each Taylor remainder and its fixed s derivatives. On the complement,
sin v tan v>=c s^(-4/5); the exponential bounds the endpoint growth of
the spectral factor and sec v. Derivatives with respect to s insert
powers of sin v tan v, hence each costs precisely s^(-1). After removing
exp(is) this proves, for every fixed l,

 |b_V,v^(l)(s)|<=C_l s^(-3/2-l), s>=1.                 (P4)

The Bessel series at zero gives U_V=O(s^nu_V) and current
O(s^(nu_V-1)); consequently its defect is locally integrable and lies
in L^p near zero for some p>1. Each whole primary defect has bounded L^1
norm, uniformly in the fixed geometric parameters.

The exact source identity U_V=p-S_WV j_V holds on both sectors, using
zero extension on the complementary sector. One way to justify the
infinite-ray meaning is Green's formula on the wedge with inner radius
epsilon and outer radius H, or first at outgoing complex frequency.
At epsilon the finite-energy Bessel branch makes the Green term tend to
zero. At infinity the single incoming stationary ray has residue one;
the outgoing terms cancel in the Green difference. The pole part of
(P2) must be retained across a geometric transition. Equivalently use
the wedge point-source Green function below and send its source to
infinity in direction I, dividing by its free incident amplitude as
in [NAA Appendix A (A.10)]. This produces (P2), its currents and the
same whole-plane layer identity. For the ray tails in that passage the
combined phase speed is bounded below by 1+e1.v>0, where v is the
ray direction; its range here is a compact subset of (-1,1) after
taking e1.v. A cutoff at ray length H followed by integration in that
combined phase makes the discarded Green tails tend to zero. Thus the
identity is an Abel/improper identity of complete sources, not an identity
for a plane wave cut off on only part of an infinite boundary.

At a tip, [NAA Section 5.1, (5.8)--(5.13)] gives the exact Fresnel
solution in the statement after shifting its slit from angles +-pi
to 0,2pi. In its (X,Y) frame e1=c(-e_e)-beta(-N_e), so the incident
factor is p(E_e)exp[-i rho cos(omega-pi/4)], as required. The two
face values are zero. Direct differentiation using F'=C_F exp(iz^2)
gives the stated sum j_He of the two inward normal derivatives. The
identity F''=2izF' verifies the Helmholtz equation in parabolic
coordinates, and the difference of the two terms is O(sqrt(rho)) at
the tip. Its full incoming source has coefficient one, either by the
same contour residue or by the slit case of the preceding Green formula.
In particular U_He=p-S_He j_He as a complete ray identity.

The Fresnel tail, derived by integration by parts with an Abel factor,
is

 1-F(z)=-C_F exp(iz^2)/(2iz)+exp(iz^2)O(z^(-3)), z->+infinity,

with a differentiated asymptotic expansion to every fixed order. In
j_He-j0 the two s^(-1/2) terms cancel because
beta/sqrt(1-c)=sqrt(1+c). The remaining demodulated term and its lth
derivative have bounds C_l s^(-3/2-l). At zero it is O(s^(-1/2)).
This proves the asserted tip-defect estimates and its bounded whole-ray
L^1 norm. A full line has identity U_L=p-S_Lj0, verified by solving
the one-dimensional normal equation at tangential frequency e1.v:
on the shadow side the layer is p, and on the other side it is the
reflected plane. The sign agrees with the preceding current convention.

There is a crucial actual-geometry cancellation. Put
a=(eta+h)/sqrt(2), b0=(eta-h)/sqrt(2), both in (0,1).
Then t.e_minus=-a, t.e_plus=b0 and e_minus.e_plus=0.
At B, the opposite-leg vector is -D t+s e_minus, s>=0.
Since
 e_minus=(1/a)(-t)+(b0/a)e_plus,
it is in the positive cone between -t and e_plus, which is the
complementary zero sector of U_B. At A the opposite-leg vector is
D t+s e_plus, and
 e_plus=(1/b0)t+(a/b0)e_minus,
so it is in the zero sector of U_A. At the nodes the boundary value is
zero. Both legs also lie on the shadow side of the panel line, since
n.e_minus>0 and n.e_plus>0.

Add the four full canonical source identities at A,B,E_minus,E_plus
and subtract the three full-line identities. On each finite edge their
current is exactly j_* as defined in the statement. Beyond its finite
ends, the geometric line-current parts cancel. What remain are exactly
the two panel defect tails E_A,E_B and the four displayed tails e_far.
Counting the incoming coefficients gives 4-3=1. Consequently, as a
field identity wherever the layers are evaluated (in this line e_far
means its full potential before taking the trace),

 p+v_*=U_A+U_B+U_Hminus+U_Hplus
                  -U_L0-U_Lminus-U_Lplus+E_A+E_B+e_far.  (P5)

On the panel U_A,U_B,U_L0 vanish. On either leg its own node field,
tip field and line field vanish; the other node field and the panel
line field vanish by the proved zero-sector geometry. Taking common
traces in (P5) therefore gives

 (p+v_*)|T=h_minus+h_plus+e_far+e_cl.                    (P6)

These are legitimate common energy traces. The primary densities are
locally L^p for some p>1, hence define the common trace dual by the
one-dimensional H^(1/2) embeddings into each finite L^q. Their finite
layers are H^1_loc by part 1. The h_e are restrictions of the locally
finite-energy canonical fields with their zero face traces, and the
tail traces are proved H^1 below. The source definitions do not introduce
an independent value or point source at a node.

3. Exact two-face transfer and its full finite-regularity estimate.

The proof of the transfer estimate follows. Symbols and numbered
formulas (8)--(19) in this part are local to this part; they will not be
used to cite any other manuscript.
