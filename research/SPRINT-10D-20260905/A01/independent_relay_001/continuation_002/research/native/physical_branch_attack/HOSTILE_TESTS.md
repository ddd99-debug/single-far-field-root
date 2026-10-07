# Hostile tests for three-term rigidity and the scalar c

RH_MODE=RETHLAS_ONLY. These tests are exact. Their departures from the
original plane-wave obstacle problem are stated explicitly. They do not
replace the complete theorem in statement.md and blueprint.md.

## 1. Arbitrary c is compatible with local Dirichlet side switching

Fix k>0 and choose positive alpha,beta with alpha^2+beta^2=k^2. Define

    u(x,y,z)=sin(alpha*z)*exp(i*beta*x).

This is an analytic Helmholtz field, zero on z=0, with normal derivative
alpha*exp(i*beta*x) there. Its real and imaginary parts are linearly
independent on every three-dimensional open neighborhood meeting that
plane, so the example does not rely on a constant-phase field.

Choose any c in C minus {0,1} and set t=1/(1-c). Define

    W_0=u for z>0, and 0 for z<=0;
    W_1=c*u everywhere;
    W_2=t*c*u for z<0, and 0 for z>=0.

These are continuous local zero extensions for the two opposite
half-spaces D_0={z<0}, D_2={z>0}, and the empty D_1. The nonzero exterior
fields are analytic on their respective connected exteriors and have
zero Dirichlet traces on the indicated plane. Direct substitution gives

    W_2=(1-t)W_0+tW_1,

because (1-t)+t*c=0. In the plus half-space U_1=c*U_0. The third zero
extension has switched its zero side exactly as in the parent's local
three-collinear calculation.

Using the same normal e_z for both traces gives, with
A=alpha*exp(i*beta*x),

    W_0: w=0, p_+=A,   p_-=0;
    W_1: w=0, p_+=c*A, p_-=c*A;
    W_2: w=0, p_+=0,   p_-=t*c*A.

Thus each extension satisfies J*w=0 and J*p_+*p_-=0. The parameter c
can be nonreal, positive, negative, smaller than one in modulus, or
larger than one. For example c=i gives t=(1+i)/2, while c=2 gives t=-1.
The local trace conditions do not force c to be real or |c|=1.

The current J_current(u)=Im(conjugate(u)*grad u) is

    J_current(u)=beta*sin(alpha*z)^2*e_x.

It is nonzero away from the nodal planes, divergence-free, and tangent
to z=0. Scalar multiplication changes it by |c|^2, leaving the zero
normal flux intact. This directly confirms the failure of a local flux
normalization argument for c. No global optical Green calculation is
being claimed or repeated here.

Why it does not refute the new theorem: D_0 and D_2 are unbounded. In
the proof's G_1=R^3, the set
A=G_1 intersect (closure(D_0) union closure(D_2)) is all of R^3.
It is indeed open and closed; it does not miss infinity. Also the
fields are not three coefficient-one plane-wave scattering fields.
The new proof uses the missing boundedness precisely at that step.

## 2. A smooth bounded Dirichlet mode permits arbitrary scalar ratios

This is a local spectral test, not an exterior scattering example.
Let kappa be the unique solution of tan(kappa)=kappa in
(pi,3*pi/2). Existence follows from the endpoint signs, and uniqueness
from the strictly positive derivative of tan(s)-s on that interval.
Put R=kappa/k and

    j_0(s)=sin(s)/s, extended at zero;
    j_1(s)=sin(s)/s^2-cos(s)/s, extended at zero;
    h(r)=j_1(k*r)/r, extended smoothly at r=0;
    u(x,y,z)=h(r)*(x+i*y).

Since u=-(1/k)(partial_x+i*partial_y)j_0(k*r), and j_0(k*r) is an
entire real analytic Helmholtz field, u solves Helmholtz smoothly on
the whole ball. The equation tan(kappa)=kappa gives j_1(kappa)=0, so
u vanishes on the sphere r=R. Its real and imaginary parts are two
independent real Dirichlet eigenfunctions.

Its exact current is

    J_current(u)=h(r)^2*(-y,x,0).

The radial derivative contribution to conjugate(u)*grad u is real;
the displayed angular part is its imaginary part. It is divergence-free
and tangent to every centered sphere, and it vanishes on r=R. For any
nonzero complex c, the pair u,c*u obeys the same homogeneous equation,
Dirichlet boundary condition, and zero boundary flux. Thus real
coefficients and bounded Dirichlet geometry alone do not impose a
reality or modulus condition on c. An extra equality of L^2 norms
would force |c|=1, but no such cavity normalization is available in the
original problem.

The phase-independence and eigenvalue-multiplicity consequences of a
genuine physical hidden branch are known earlier relay work. They are
reused here only to select a hostile example with a genuinely complex
mode; they are not reported as new progress.

## 3. Why the same argument does not prove independence of four fields

With four terms, working in G_1 leaves three other zero extensions.
At a boundary of D_0 the relation only says that at least one of the
other two boundaries is present; it need not match a single fixed
boundary. Moreover a region where two of those extensions are zero
can still have cancellation between the remaining field and U_1.
The exact matching and opposite-side proof therefore no longer applies.

The following fully smooth bounded construction confirms this failure
for the general analytic-Dirichlet setting used by the proof. It changes
the incident wave from the original plane to an entire standing field.
All obstacle geometry, exterior connectedness, and the zero scattered
field condition are retained in that auxiliary problem.

Work first at k=1. Let the three centers be

    p_A=(-40,0,0), p_C=(0,0,0), p_B=(40,0,0),
    F(x)=sum_(q in {A,B,C}) j_0(|x-p_q|).

Each summand is entire and solves Helmholtz, hence so does the real
nonzero field F. Around each p_q consider the annulus
5*pi/6 <= r <= 7*pi/6. The center's own term j_0(r) is positive at
the inner radius, with value 3/(5*pi), and negative at the outer
radius, with value -3/(7*pi).

Because 7*pi/6<4, both other centers are at distance at least 36 from
this annulus. Their total contribution has modulus at most 2/36=1/18,
which is smaller than 3/(7*pi). Thus F has opposite signs on the two
annulus spheres in every radial direction.

There is also a uniform strict radial derivative bound. On the annulus,
cos r<=-sqrt(3)/2<-4/5, |sin r|<=1/2, r>=5/2 and r<4. Therefore

    j_0'(r)=(r*cos r-sin r)/r^2 <= -3/32.

For the other two terms, |j_0'(s)|<=1/s+1/s^2 with s>=36, so their
total radial derivative has modulus at most

    2*(1/36+1/36^2)=37/648.

It follows that the radial derivative of F is at most

    -3/32+37/648=-95/2592<0.

For each direction omega there is exactly one zero
r=rho_q(omega) in this annulus. The nonzero derivative and implicit
function theorem make rho_q a smooth function on S^2. Let A,C,B be
the corresponding open radial domains around the three centers. Their
boundaries are smooth embedded nodal spheres of F, their closures lie
in disjoint radius-4 balls, and each exterior is connected. Every union
of these domains also has connected exterior: a point in one of the
three ambient balls can move radially outward past its radial obstacle,
and outside those disjoint ambient balls it can connect to infinity.

Now use the four nonempty distinct obstacles

    C,  A union C,  B union C,  A union B union C.

For the changed entire incidence F, the total field outside each of
these obstacles is simply F and the scattered field is exactly zero.
This satisfies the outgoing condition for the scattered field and
gives equal zero far fields in that auxiliary incidence problem.
Let W_P denote the zero extension for obstacle P. Disjointness of
A,B,C gives the exact pointwise identity

    W_(A union C)+W_(B union C)
        -W_C-W_(A union B union C)=0.

The identity is checked on the four occupancy regions and at boundaries,
where F is zero. For arbitrary prescribed k>0 replace each coordinate
x by k*x and each center by p_q/k. All conclusions persist.

This example is not a counterexample to the original plane-wave
problem: F is an entire real standing-wave superposition, not the
coefficient-one exp(ik*x dot d). It shows exactly that the analytic,
Dirichlet, bounded, connected-exterior ingredients sufficient for the
three-term theorem do not by themselves imply arbitrary linear
independence. Additional original plane-wave information would be
needed to address four or more terms.

## 4. Assumption audit for the new proof

- Zero coefficients are handled separately in the theorem; the boundary
  and opposite-side lemmas explicitly require all three coefficients
  nonzero.
- If an obstacle is empty, its exterior is R^3 and the same open/closed
  argument applies. No nonexistent boundary patch is selected.
- Exact equality of the two boundaries within G_1 precedes the side
  argument. A general fat-Cantor intersection of smooth surfaces does
  not satisfy that equality and cannot be substituted for it.
- The relatively closed set uses obstacle closures. With open obstacles
  alone, a shared opposite-sided boundary would be missing, and the
  openness conclusion would be incorrectly stated.
- Individual exterior connectedness is used twice: to prohibit an open
  zero set of U_i, and to force the bounded relatively clopen set A to
  be empty. A disconnected exterior would leave a bounded component
  available for A and would invalidate that deduction.
- One-sidedness supplies two genuine open sides and ensures regular
  openness. Zero-thickness screens or edge cuts do not satisfy this
  hypothesis, so a screen-based continuation example cannot contradict
  the theorem.
- No pairwise common-exterior connectivity or everywhere nonzero normal
  derivative is used. The proof never differentiates a boundary trace.
