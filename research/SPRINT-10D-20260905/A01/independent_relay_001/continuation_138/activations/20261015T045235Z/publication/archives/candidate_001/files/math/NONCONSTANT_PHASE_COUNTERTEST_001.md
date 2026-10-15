# Two independent axisymmetric solutions with two common closed walls

Status: AUTHOR_RESEARCH. This is an exact countertest to a proposed general PDE/symmetry lemma, not to T_sph. The incident field in the final interpretation is explicitly a finite Herglotz field, not the stipulated coefficient-one plane. It must not be substituted into the target.

## Claim being tested

Axisymmetry, nonconstant complex phase, smooth complete common zero walls and the three-dimensional Helmholtz equation alone do not exclude nested walls. Even two linearly independent real parts can share both walls.

## Construction

On the dimensionless shell beta<r<1, the radial Dirichlet operator for degree l, after multiplying the radial function by r, is

    L_l=-d^2/dr^2+l(l+1)/r^2

on H1_0(beta,1). Let lambda_7,1(beta) be its lowest eigenvalue for l=7. Let lambda_0,2(beta)=4 pi^2/(1-beta)^2 be the second degree-zero radial eigenvalue.

At beta=1/10, the Rayleigh quotient gives lambda_7,1>=56, since 56/r^2>=56 and the derivative energy is nonnegative. Meanwhile

    lambda_0,2=(400/81)pi^2 <4000/81<50<56.

At beta=9/10, the sine trial function on (beta,1) gives

    lambda_7,1 <= pi^2/(1-beta)^2+56/beta^2
                =100pi^2+5600/81 <400pi^2=lambda_0,2.

The last strict inequality follows already from pi^2>9 and 5600/81<70. Both eigenvalues are continuous in beta on [1/10,9/10]. For the first one, pull the quotient back by r=beta+(1-beta)s to the fixed interval (0,1); the coefficients vary uniformly and remain bounded and uniformly positive, so the min-max infimum is continuous by two-sided comparison of the quotients. Thus some beta_* strictly between 1/10 and 9/10 has

    lambda_*=lambda_7,1(beta_*)=lambda_0,2(beta_*).

The elementary one-dimensional Dirichlet minimizer exists by compactness, satisfies the regular ODE, and is nonzero. Fix any original positive k and set a=sqrt(lambda_*)/k, b=beta_* a. Rescaling gives degree-zero and degree-seven radial solutions f_0(r),f_7(r) of the three-dimensional Helmholtz radial equations at k, each zero at r=b,a. Take f_0 from the second radial eigenfunction and f_7 from the first. Both continue by their ODEs to every r>0.

Then

    W(r,mu)=f_0(r)+i f_7(r) P_7(mu)

solves the full three-dimensional Helmholtz equation, is axisymmetric, and vanishes on both complete spheres r=b,a. Its real and imaginary parts are linearly independent because they have different angular degrees. It has spatially nonconstant phase, not merely a constant multiple of a real solution.

## Optional scattering interpretation, with the changed illumination explicit

Every f_l with f_l(a)=0 is a nonzero real multiple of R_l(kr,ka). By choosing finite regular incident coefficients in degrees 0 and 7, one realizes W (up to the chosen scalar normalizations) as the total sound-soft field of B_a for a finite Herglotz incident wave. Since W also vanishes at b and its scattered part is outgoing, it is the total field of B_b for that same finite Herglotz illumination. Thus retaining outgoing terms and a genuine scattering interpretation alone does not repair the false general claim. The original plane excites all degrees with the fixed phase correlations, and this example does not satisfy those data.

## Consequence for C138

The failed implication is: two independent real axisymmetric Helmholtz solutions cannot share an inner and an outer closed zero wall. The construction refutes it exactly. A proof of T_sph must use the specified all-degree incident correlations, not merely nonconstant phase or a multiplicity-free assumption.

No floating-point eigenvalue, scan, or claimed numerical certificate is involved. The intermediate-value construction is an exact existence proof for this diagnostic example.
