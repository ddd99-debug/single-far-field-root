# Uniform endpoint analysis after C_W

Status: author derivation, not a native fact. No downstream proof uses this as
an accepted predecessor. The proof is retained because it fixes the parameter
regime left over by the W5 construction.

Let D be strictly inside Omega, with the actual fixed-k,d coefficient-one
sources and pressure matrices of fact f6548348a72fbee7. Let
h_j(a)=max_cl(j) a.x for |a|=1.

If Delta P(tau,a)>0 for every tau>0 and every a, then Delta P(0,a)=0.
Indeed continuity gives Delta P(0,a)>=0 and Delta P(0,-a)>=0. The defining
integral gives Delta P(0,-a)=-Delta P(0,a), hence both are zero. Thus the zero
rows are already necessary for the unrestricted positive-weight family.

The historical fixed-direction large-weight argument can be uniformized over
both a and the phase vector. Strict containment gives a number delta>0 with
h_Omega(a)-h_D(a)>=delta for every a. On the compact set

E={(a,x): |a|=1, x in boundary(Omega), a.nu_Omega(x)<=1/2},

the height gap h_Omega(a)-a.x has a positive minimum eta. A zero gap would put
x on a supporting line with outward normal a, contradicting a.nu<=1/2.
Choose r>0 smaller than both eta/4 and delta/4. Fix a continuous cutoff
0<=chi<=1 on [0,infinity), equal to one near zero, positive below 1/2 and
zero above 1. Define

M(a)=int_boundary(Omega) chi((h_Omega(a)-a.x)/r) Q_Omega Q_Omega^T ds.

For every unit real phase b, b^T M(a)b>0: otherwise the phase b.Q vanishes
on a nonempty open boundary arc, so b.(Re U,Im U) has zero Cauchy data there.
Zero extension across that arc solves the homogeneous Helmholtz equation
distributionally and is analytic. Unique continuation gives zero in the
connected exterior. Along a line zeta d+R d_perp, choose zeta so that
b_1 cos(k zeta)+b_2 sin(k zeta) is nonzero; the scattered phase tends to zero,
contradicting that conclusion. This is an open-arc argument, not pointwise
nonvanishing of q.

M(a) depends continuously on a, since h_Omega is continuous and integration
is over a fixed compact smooth wall. Compactness in a and in unit b yields
M(a)>=m I_2 for some m>0. In the cutoff support, a.nu>1/2 and a.x>h_Omega-r.
Every negative outer contribution has height at most h_Omega-eta. The
absolute inner contribution is bounded by its full source L2 norm times
exp(2tau h_D). Thus, with a constant C independent of a,b,

b^T Delta P(tau,a)b
 >= (m/2) exp(2tau(h_Omega(a)-r))
       -C exp(2tau(h_Omega(a)-4r))

for every unit b. One object-dependent tau_* therefore works for every
direction and every phase. The estimate permits flat exposed points and all
pointwise source zeros. It gives no quantitative relation between tau_* and
the scale L of W5's obstacle family.

At zero weight, f6548348a72fbee7 gives Delta P=2tau K(a)+O(tau^2). Since the
walls are compact, the remainder is uniform in a. If K(a)>0 for all a,
compactness also gives a uniform small-weight interval of positivity.
Neither endpoint argument supplies the missing intermediate-weight sign.

The quantifier trap is elementary but relevant: f_L(sigma)=sigma(1-sigma/L)
(1-sigma/(2L)) tends to sigma uniformly with its derivative on every fixed
compact interval. It is positive for 0<sigma<L and for sigma>2L, but is
negative for L<sigma<2L. This is a scalar illustration of a limit inference,
not a model of a physical source. It proves that fixed-compact positivity
plus an unspecified eventual positive tail cannot justify global positivity.

The first missing actual-source arrow after W5 is a uniform control for
sigma=L tau tending to infinity with L, including the transition from
illuminated geometric optics to glancing and the shadow. Uniform source
errors on the real wall do not alone dominate exponentially weighted matrix
eigenvalues there. In particular no source-phase lower bound, full tail
estimate, or universal pressure separator has been proved in this note.
