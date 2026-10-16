# Full Jacobian, principal part, and the source-preserving gauge limit

AUTHOR_RESEARCH. These are checks on the actual construction in journal 010,
not separate formula-only deliverables. Coordinator notes 006 and 007 were
read completely. No frozen packet or old journal is changed.

## Ambient principal part with all source directions retained

Use the actual ambient scattered germ w=u_K-p from journal 010, the source
coordinates (xi=q,t,h), v=V(xi,t,h), and J_c=det(dV/d(xi,t,h)). Thus
the Euclidean volume pulls back to J_c dxi wedge dt wedge dh. This J_c
includes the inverse coordinate derivative; it is not an area factor that
may be dropped. Let R=v-y and Z=grad_v w. Their SOURCE coordinate components
are

    R^xi=2xi, R^t=R.e2, R^h=R.e3,
    Z^xi=2R.grad_v w, Z^t=grad_v w.e2, Z^h=grad_v w.e3.

In particular Z^t is an ambient Euclidean gradient component, generally
NOT the t derivative of the composed function w(V(xi,t,h)). The contractions
of the full volume are

    i_R Omega=J_c[2xi dt wedge dh-R^t dxi wedge dh+R^h dxi wedge dt],
    i_Z Omega=J_c[Z^xi dt wedge dh-Z^t dxi wedge dh+Z^h dxi wedge dt].

Put xi=zeta^2, dxi=2zeta d zeta. The scalar coefficients in the FULL form
alpha=w i_(grad Phi)Omega-Phi i_Z Omega are

    Phi=e^(sigma i kappa zeta)/(4pi zeta),
    grad Phi=e^(sigma i kappa zeta)(sigma i kappa zeta-1)
                                                   R/(4pi zeta^3).

Since exp(a)(a-1)=-1+O(a^2), the only singular terms of its pullback are

    zeta^-2 d zeta wedge beta0 + zeta^-1 gamma0,

where evaluation below is at xi=0:

    beta0=(J_c w/(2pi))[-R^h dt+R^t dh],
    gamma0=-(J_c/(4pi))[2w+Z^xi] dt wedge dh.

There is NO zeta^-1 d zeta residue. Every geometric and source coefficient
is holomorphic in zeta^2. The apparent zeta^-3 contribution to dt wedge dh
is reduced to zeta^-1 precisely by R^xi=2xi; the missing dxi Jacobian would
give the wrong conclusion.

Closedness gives gamma0=-d_(t,h) beta0. This can also be checked directly:
div R=3 and R^xi=2xi imply, at xi=0,

    partial_t(J_c R^t)+partial_h(J_c R^h)=J_c.

Adding derivatives of w gives d beta0=J_c(w+R.grad w)/(2pi) dt wedge dh,
which is exactly -gamma0. The singular part is therefore

    d(-zeta^-1 beta0).

After subtraction the two-form is holomorphic and closed on the full
product polydisk. Its radial contraction to the origin gives an ordinary
holomorphic primitive. Hence the FULL ambient Green form has a single-valued
meromorphic primitive with at most a simple pole. This agrees with journal
010's fixed-zeta fiber primitive and its zero exit period. The full-gradient
and double-layer terms are essential to this calculation.

The same formulas hold for the entire plane separately and for the actual
full sharp germ. They neither extend the source domain nor identify two
unmatched lifted patch boundaries. The original source patch can be merely
smooth: all analyticity used here belongs to the already paid ambient w.

## What the fixed complex-cycle tail does and does not pay

Coordinator note 006 is correct for a fixed compact complex cycle with paid
actual trace forms. If ||v||<=R and z>48 max(1,R), the usual h0 root obeys

    |h0^2-1|<=4R/z+R^2/z^2,
    |h0|>1/2, |z(h0-1)|<5R.

For either lifted sign, |Phi|<=C/z and ||grad_v Phi||<=C(5kappa+1)/z,
where C=exp(5kappa R)/(2pi). If the actual pulled-back value/conormal forms
have total variations M_F and M_G, the COMPLETE Green integral is bounded
by C[(5kappa+1)M_F+M_G]/z. This retains both layers and all components/sheets.
It would give the original two-phase contradiction on that continued
branch without identifying it with the physical branch.

The current q-preserving gauge does NOT construct such a uniformly bounded
cycle. If q_(Y(z))(V(z))=Q0 is fixed and ||Y(z)||<=13z/8, then

    z^2-|Q0| <=(13/4)z||V(z)||+||V(z)||^2.

Consequently

    liminf_(z->infinity) ||V(z)||/z >=(sqrt(233)-13)/8>0.

This follows by solving the displayed quadratic inequality. It is a
failure of extrapolating this artificial gauge, not a physical singularity
or impossibility theorem. In journal 010's particular e1 direction, the
real transverse source coordinates are frozen and the imaginary source
coordinate grows; it eventually leaves its paid ambient source ball.

Therefore neither uniform bounded-cycle transport nor a global reset is
claimed. A useful next step must control actual periods after finite
transport, or supply a genuinely new source-domain argument. Unknown
continued trace norms are not replaced by newly named constants.
