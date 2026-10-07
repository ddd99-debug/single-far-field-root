# Exact physical construction and the remaining real shape equation

Status: complete author derivation of the stated auxiliary configuration and a conditional necessary variation equation. NOT_FRESH_VERIFIED. No original physical gap is claimed closed.

## 1. Parameters and the exact shared phase

Write c=2*pi and t=ab. The polynomial f(t)=2*t²+15*t+75-20*pi² is strictly increasing for t>=0, has f(0)<0, and has its unique positive root at the displayed t. The definition a=-pi+sqrt(pi²+t) gives a>0 and a(a+2*pi)=t. To see a<1, evaluate f(1+2*pi)=92+38*pi-12*pi²>0, for example using 3<pi<22/7. Thus t<1+2*pi and a<1.

The spherical outgoing functions have the exact expressions

    h_0(r)=-i*exp(ir)/r,
    h_3(r)=exp(ir)*P(r)/r^4,
    P(r)=(r^3-15*r)+i*(6*r^2-15).

They follow directly from h_(l+1)=(2*l+1)h_l/r-h_(l-1), starting from h_0 and h_1=-exp(ir)(1+i/r)/r. The real/imaginary parts are j_l and y_l. The spherical Wronskian is j_l*y_l'-j_l'*y_l=1/r². For these finite degrees it follows either by differentiation of the displayed elementary expressions or by the recurrence and the l=0 identity; no scattering inverse theorem enters.

Put A(r)=r³-15*r and B(r)=6*r²-15. Direct polynomial multiplication gives

    Im(P(a)*conj(P(b)))
      = B(a)*A(b)-A(a)*B(b)
      = 3*(b-a)*(2*a²*b²+25*a*b-5*a²-5*b²+75)
      = 3*(b-a)*(2*t²+15*t+75-5*(b-a)²)
      = 0.

The last equality is exactly the chosen quadratic and b-a=2*pi. Since exp(i(a-b))=1,

    phi_3(b)=Im(h_3(a)*conj(h_3(b)))=0.

Also phi_0(r)=-sin(r-a)/(a*r), so phi_0(a)=phi_0(b)=0. Every phi_l(a)=0 by definition. No division by a potentially zero oscillatory denominator has been used. The outgoing h_l has no positive real zero because its real and imaginary parts cannot vanish together by the Wronskian.

## 2. Complete physical solution and boundary conditions

The functions j_l(k|x|)Y_l(x/|x|) are entire regular Helmholtz solutions; the singular radial factors y_l and h_l are used only outside a ball containing the origin. Algebra gives

    phi_l(r) = (y_l(a)-i*j_l(a))*j_l(r) + i*j_l(a)*h_l(r).

Consequently U=v+s with precisely the functions in STATEMENT.md. Both v and s solve Helmholtz in each exterior, and v extends to all of R³. The finite outgoing combination s satisfies the Sommerfeld condition. The preceding identities make U vanish on the entire sphere of radius a/k and on the entire sphere of radius b/k. These are distinct bounded open balls with analytic boundaries and connected exteriors. Direct exterior Dirichlet uniqueness identifies s as the physical scattered solution for each ball and the same v.

The normalization h_l(kr)=(-i)^(l+1)*exp(ikr)/(k*r)+O(r^-2) gives the stated common F. It is nonzero because its degree-zero coefficient is j_0(a)/k=sin(a)/(k*a)>0, orthogonal to the degree-three part.

The Wronskian gives phi_l'(a)=-1/a². At the outer wall phi_0'(b)=-1/(a*b). The physical outward normal derivatives are therefore

    q_a=-k/a²*(Y0+i*epsilon*Y3),
    q_b=k*(-Y0/(a*b)+i*epsilon*phi_3'(b)*Y3).

Their real parts are nonzero constants, so neither density vanishes anywhere on its sphere. Moreover U has independent real and imaginary spatial parts: the angular degrees are different and phi_3 is not identically zero by its derivative at a. The complex field is not merely a constant phase times one real resonant mode.

On the annulus a/k<|x|<b/k, phi_0(k|x|)Y0 and the seven independent real functions phi_3(k|x|)Y_(3,m) are nonzero Dirichlet eigenfunctions at k². Angular orthogonality proves their independence. This proves multiplicity AT LEAST eight; no assertion that there are no additional accidental modes is needed.

The Rayleigh expansion of a Herglotz field, with Y3 real, supplies the smooth density

    g_aux=eta_0*Y0/(4*pi)-epsilon*eta_3*Y3/(4*pi).

Thus the incidence has only degrees 0 and 3. A coefficient-one plane wave has angular density delta_d, which is not L². Equivalently its spherical harmonic expansion is not restricted to those two degrees. The configuration satisfies the actual coupled obstacle equations, but its incidence excludes it as an original counterexample.

## 3. Necessary real two-wall variation equation

This paragraph is conditional on a differentiable family of common physical configurations, not an existence theorem for such a family. Let both spherical walls have real first-order normal velocities h_a,h_b. Let the entire incident field vary with derivative v', and suppose the common outgoing scattered field has an Eulerian derivative w in the fixed exterior of the inner sphere, extending with the differentiable boundary traces. The differentiated whole-boundary conditions are

    v' + w + q_a*h_a=0 on Sigma_a,
    v' + w + q_b*h_b=0 on Sigma_b.

Both velocities are real. This is the ordinary chain rule applied to the zero trace; no variation of the incident direction or frequency is silently being measured. We are examining a construction homotopy whose incidence may be auxiliary until it actually reaches the original fixed plane.

Let E be the outgoing Dirichlet propagation from Sigma_a to Sigma_b. It acts on spherical harmonics by h_l(b)/h_l(a). Since w is outgoing,

    f_inc - E(q_a*h_a) + q_b*h_b=0,
    f_inc = v'|Sigma_b - E(v'|Sigma_a).

Since q_b is nowhere zero, eliminating the real h_b yields the NECESSARY real equation

    A_epsilon h_a := Im(conj(q_b)*E(q_a*h_a))
                  = Im(conj(q_b)*f_inc),
    h_b = (E(q_a*h_a)-f_inc)/q_b real.

For a regular real h_a solving this exact equation, this formula does give the corresponding first-order real h_b and common outgoing w. That is only first-order compatibility, not a nonlinear realization.

Write Q=Y0, Z=Y3, alpha=-k/(a*b), beta=k*phi_3'(b), gamma=-k/a². The exact expansion of the real operator is

    A_epsilon = gamma*(alpha*Q²*Im(E)
        +epsilon*Q*(alpha*Re(E)*M_Z-beta*M_Z*Re(E))
        +epsilon²*beta*M_Z*Im(E)*M_Z),

where M_Z denotes multiplication by the real Z and Re/Im(E) act on real input functions. This explicitly retains the two different physical normal phases and full outgoing propagation. Replacing it by an arbitrary compact angular operator would erase the current construction question.

At epsilon=0 the equation reduces to a diagonal imaginary-propagation equation. Nonzero epsilon introduces the real-propagation terms coupling degrees by multiplication with a degree-three harmonic. It cannot be assumed that this compact equation is surjective, has a tame inverse in an analytic class, or permits continuation all the way to delta_d. The transition from a compatible formal derivative to actual smooth zero walls is precisely the unproved step.

## 4. Dependencies, checks and limits

Dependencies are the explicit finite-degree spherical Bessel identities, separation of variables, the Rayleigh expansion, and direct sound-soft exterior uniqueness. The variation paragraph assumes and displays the needed differentiability; it does not hide a claimed inverse-function theorem. The polynomial identity is reproducible by exact coefficient arithmetic in CHECK.py. Any displayed decimal parameters or complex residuals are diagnostic only; the proof uses the exact radical and polynomial cancellation.

No claim is made that the original target is easier because the base exists. The next meaningful test is the solvability and high-degree behavior of A_epsilon for a variation directed toward the prescribed single plane, including real velocities and all angular modes. If it fails, identify the exact obstruction; if it succeeds to first order, nonlinear continuation and control of the whole path still remain.
