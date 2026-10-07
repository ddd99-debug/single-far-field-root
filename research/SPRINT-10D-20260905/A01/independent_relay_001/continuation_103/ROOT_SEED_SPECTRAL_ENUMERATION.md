# Exact seed spectral enumeration for the physical reflection test

AUTHOR_RESEARCH / small exact algebra. This enumerates the axisymmetric seed
eigenspace only. It neither produces a fold nor an original-plane endpoint.
The actual full physical reflection argument remains the native authors' task.

For the seed a,b=a+2*pi, put T=ab and S=(b-a)^2. The old exact radius/pi
payload (not replayed) gives b<7 and 49/10<T<5. Equivalently the latter follows
from 157/50<pi<22/7 and 2T^2+15T+75=20*pi^2: the left hand side is increasing
at positive T and its values at 49/10 and 5 bracket 20*pi^2.

Write

 j_l(r)=[C_l(r)sin(r)+D_l(r)cos(r)]/r^(l+1),
 y_l(r)=[-C_l(r)cos(r)+D_l(r)sin(r)]/r^(l+1).

The integer polynomial recurrence is C_(l+1)=(2l+1)C_l-r^2 C_(l-1), and
the same for D; C_0=C_1=1, D_0=0, D_1=-r. Since a,b have the same sine
and cosine, the complete radial Dirichlet determinant is

 a^(l+1)b^(l+1) phi_l(b)=C_l(b)D_l(a)-D_l(b)C_l(a).

For l=1,...,6 divide by b-a, express the symmetric polynomial in T and S,
and substitute S=(2T^2+15T+75)/5. The resulting exact polynomials are:

 l=1: 1.
 l=2: 9+3T.
 l=3: 0.
 l=4: -4725-3150T-600T^2-32T^3.
 l=5: -382725-255150T-48195T^2-2457T^3-(9/5)T^4.
 l=6: -39293100-23856525T-3206385T^2+163863T^3
       +(189126/5)T^4+(5901/5)T^5.

The first two are positive, the fourth and fifth negative. For the sixth,
substitute T=49/10+x/10, 0<=x<=1; its degree-five Bernstein coefficients are

 -94378905147891/500000, -47300821820049/250000,
 -1896427242717/10000, -19007600241/100,
 -381006003/2, -190923600.

All are negative. Positivity of the Bernstein basis and its sum one prove
strict negativity throughout the interval. This is six fixed exact polynomial
identities, not a floating spectral solve or parameter scan. The attached
stdlib Fraction script also independently substitutes the T,S expression back
into its original a,b polynomial and asserts equality before producing output.

For l>=7, a radial Dirichlet eigenfunction has Rayleigh quotient

 [integral_a^b (r^2 |f'|^2+l(l+1)|f|^2)dr]
 /[integral_a^b r^2 |f|^2 dr] >= l(l+1)/b^2 >1,

using b<7. These degrees cannot have eigenvalue one; no angular tail is
omitted. Degree zero has phi_0(b)=sin(a-b)/(ab)=0 and degree three has the
exact displayed zero. For each degree the Dirichlet ODE at a and a fixed
initial derivative has a unique solution, so each resonant radial eigenspace
has dimension one. Separation of variables on the actual concentric shell
therefore gives the complete axisymmetric eigenvalue-one space

 span_R{phi_0(r), phi_3(r)P_3(mu)},

with one even and one odd mode under x3 reflection. The full three-dimensional
space instead has dimension eight (degree zero plus all seven degree-three
harmonics); it must NOT be called two-dimensional without the axial restriction.

The shell's compact Dirichlet resolvent supplies a positive spectral gap
around this isolated eigenvalue in the axisymmetric space. Persistence for
deformed reflection-symmetric walls requires the actual pulled-back forms,
spectral projection and parity restriction; the enumeration alone does not
establish a physical matching state, nor does it enforce eigenvalue one on
arbitrary deformations. C's complete reflection test must supply those uses.

Computation record: the first optional SymPy invocation returned exit 1,
ModuleNotFoundError (module absent); no installation was performed. A separate
Python stdlib Fraction implementation returned exit 0 with the literal JSON
saved as runtime/exact_seed_spectral_polynomials_fraction.stdout.json and an
empty stderr. Both original scripts and the failed-attempt facts are retained.
No certificate replay, floating scattering, optimization, continuation or scan
was performed. This is author exact arithmetic, not a fresh/verifier PASS.
