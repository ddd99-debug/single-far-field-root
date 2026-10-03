# Fixed-wall source-center countertest

AUTHOR_RESEARCH, not the stage's terminal bridge. This is a complete physical
test of a restricted shortcut: keeping the two actual walls fixed while using
the source center as a continuous passage parameter. It gives no obstruction
to a changing-geometry zero-control set and no new positive-t state. No new
certificate, finite-mode approximation, or accepted verdict is used.

## Exact class

Normalize k=1, d=e3, with x=Oy/k restoring the fixed original k,d. Fix two
distinct smooth bounded materials A,B with closure(A) contained in B, connected
exterior of A, and the complete two sound-soft walls. The shell Omega=B\closure(A)
is bounded. The argument applies to the selected centered axisymmetric SC class,
but does not need a reduction of all CB/SC to that class. Let P_A be the complete
outgoing Dirichlet operator. For every source below U=g+P_A[-g|A] is its actual
total field; no field is evaluated inside A.

Use the exact T008 seed constants a,H0(a),H3(a) and

 q_z=e^(i chi-iz)[-i H0(a) j0(|y+ze3|)
                 -i zeta H3(a) j3(|y+ze3|) P3((y3+z)/|y+ze3|)],
 g=(1-t)q_z+t exp(iy3), 0<=t<1, z real, zeta=u+iv.

All source parameters are finite and real except the stated zeta. No c_j or
other load is present. u,v,chi may vary within their lawful task ranges. This
test does not assert the old inverse for varying v.

## Claim, including its limited consequence

Let m be the complex dimension of the Dirichlet eigenspace at eigenvalue 1
on Omega. Among all these exact fixed-wall states U|B=0 there are at most m
distinct real values of z. In particular a continuous fixed-wall exact-state
curve with t<1 has constant z. This is not a statement that t,u,v,chi are constant,
nor that a moving-wall curve has constant z, nor that any t=1 pair is impossible.

## Full proof

First, the space V of entire Helmholtz incidents f whose actual total field
T_A f=f+P_A[-f|A] vanishes on B is a complex vector space. Restriction

       V -> ker(-Delta_Omega-1), f -> (T_A f)|Omega

is injective. Indeed, if the restriction is zero, unique continuation for the
constant-coefficient Helmholtz equation makes T_A f zero on the connected
exterior of A. Hence f is outgoing outside a large ball. An entire Helmholtz
solution which is outgoing there is zero: expand it on concentric spheres in
regular spherical harmonics j_l(r)Y_lm. Regularity at the origin eliminates y_l;
the incoming part of each nonzero j_l coefficient violates the Sommerfeld
condition, so every coefficient vanishes. This argument also proves the
required outgoing-entire uniqueness without assigning outgoingness to U.

The eigenspace has finite dimension. One elementary bound suffices. Enclose
Omega in a cube (-R,R)^3 and extend its H0^1 functions by zero. The sine basis
of that cube diagonalizes the energy with eigenvalues
pi^2(n1^2+n2^2+n3^2)/(4R^2), n_i>=1. There are finitely many <=1. If the
eigenspace dimension exceeded their number, a nonzero linear combination
would be orthogonal to all those modes. Parseval for its gradient would give
integral|grad f|^2>integral|f|^2, contrary to the weak eigenfunction equation.
Thus dim_C V<=m<infinity. This is a full shell-space argument, not a truncation
of the physical outgoing response.

Second, incidents of the displayed form at distinct real centers are linearly
independent, regardless of the allowed t_j<1,u_j,v_j,chi_j. The exact identity

 j_l(|y|)P_l(y3/|y|)=(4pi i^l)^(-1)
                    integral_S2 exp(iy.omega)P_l(omega3) dS_omega

gives q_z the smooth Herglotz density

 d_z(mu)=exp(i chi-iz)/(4pi) exp(iz mu)
                  [-i H0(a)+zeta H3(a)P3(mu)].                 (1)

The original plane contributes precisely t delta_e3. Suppose a finite sum
sum_j a_j g_j is identically zero for distinct z_j. Restriction to y=r e3
is the Fourier transform of the finite measure

 (sum_j a_j t_j)delta_1+2pi sum_j a_j(1-t_j)d_(z_j)(mu)dmu

on [-1,1]. All of its moments vanish by differentiating at r=0. Polynomial
approximation of continuous functions implies the measure is zero. Its atom
and absolutely continuous part therefore vanish separately. In particular

 sum_j A_j exp(iz_j mu)[-i H0(a)+zeta_j H3(a)P3(mu)]=0,
 A_j=a_j(1-t_j)exp(i chi_j-iz_j)/(4pi),                         (2)

on [-1,1], hence as an entire function of mu. For a selected index j apply
product_(l!=j)(partial_mu-i z_l)^4. It kills every l!=j summand. On the jth
summand it becomes exp(iz_j mu) times the action on a degree<=3 polynomial
of product_(l!=j)(partial_mu+i(z_j-z_l))^4. Each factor is invertible on that
finite polynomial space: it is a nonzero scalar plus a nilpotent derivative.
The polynomial being acted upon is nonzero, since H0(a) is nonzero and P3 is
nonconstant (also when zeta_j=0 the constant remains nonzero). Consequently
A_j=0. Since t_j<1, a_j=0. This proves the claimed independence with every
angular order retained by (1).

Choosing one exact fixed-wall state at each of m+1 distinct centers would now
produce m+1 independent vectors in V, a contradiction. Thus the set of centers
is finite. Its continuous image from an interval is connected and therefore
a singleton. QED within this restricted fixed-wall class.

## Actual use and remaining arrow

The exact t=0 seed supplies a nonempty example of the class at z=0. Old SECTION
supplies other actual pairs locally, but this argument supplies neither a new
pair nor a bound uniform along a changing pair. At t=1 the q_z term vanishes,
so the independence argument intentionally fails; z is then irrelevant to the
incident. No lower bound on real geometric speed follows as t approaches 1.

This blocks a continuous *fixed-wall* source-center bypass, including flat
parameterizations which evade a first derivative test. It leaves open the
task's real question: a protected attained zero-control set with moving real
walls, complete tail/core compatibility, and useful cumulative geometric and
analytic-width bounds beyond the old section. The finite eigenspace and its
source embedding change with those walls. Finiteness at each fixed geometry
cannot be promoted to a uniform source-specific motion or cost estimate.

No claim of worldwide novelty or new general CB/SC exclusion is made. This
record is an author derivation, not independently audited or service submitted.
