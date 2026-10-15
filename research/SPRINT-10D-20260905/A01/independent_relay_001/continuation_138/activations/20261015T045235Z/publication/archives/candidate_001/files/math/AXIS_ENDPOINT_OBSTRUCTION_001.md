# Exact axis-endpoint conditions for a full smooth common-zero wall

Status: AUTHOR_RESEARCH. This supplies necessary jet conditions, not a proof that the actual field violates them at every interior endpoint.

## Statement

Use dimensionless coordinates z=k(x-c) dot d, rho=k|(x-c)-((x-c) dot d)d| and sigma=rho^2. Let V be the specified full sphere field after removal of its constant translation phase. On a positive-axis neighborhood avoiding the center define f(z)=V(0,z). Suppose a C-infinity rotation-invariant zero wall passes through the axis at z=b with 0<b<A. Then f has a finite odd zero order m=2p+1 at b, and

    f^(m+1)(b)/f^(m)(b) is real.                       (1)

More precisely, writing the smooth local wall graph as

    z=b+alpha sigma+O(sigma^2),

one must have

    alpha=f^(m+1)(b)/[4(p+1)^2 f^(m)(b)].              (2)

When m=1, a second necessary real quantity is

    beta={alpha[f'''(b)+f'(b)]/4
           -f''(b)alpha^2/2-[f''''(b)+2f''(b)]/64}/f'(b),               (3)

where z=b+alpha sigma+beta sigma^2+O(sigma^3). Neither f'(b)!=0 nor pointwise nonvanishing is assumed in (1)-(2).

## Dependencies and full-series interpretation

The C059 derivative-tail proof makes V real analytic on punctured Cartesian space. In particular the axis function is the locally convergent full series

    f(z)=sum_(l>=0) C_l(A) R_l(z,A),  z>0,

with all finite derivatives justified. It is not identically zero: continuation along the positive axis to large z gives exp(iz)+O(1/z). Thus any zero on the positive axis has finite order.

## Proof of the local representation

Rotation invariance and Cartesian analyticity give V=F(sigma,z), with F analytic near (0,b). Substitution into the three-dimensional equation gives

    4sigma F_sigmasigma+4F_sigma+F_zz+F=0.

If F=sum_n a_n(z)sigma^n, coefficient comparison yields

    a_(n+1)=-(a_n''+a_n)/[4(n+1)^2].

Therefore the actual Taylor expansion is

    F(sigma,z)=sum_(n>=0) (-sigma/4)^n/(n!)^2
                         (D_z^2+1)^n f(z).           (4)

This is an expansion of the already analytic full field, not a claim of convergence for arbitrary C-infinity axis data.

At an axis point of a smooth rotation-invariant surface, its tangent plane is invariant under all rotations about the axis. The only invariant two-dimensional tangent plane is the plane perpendicular to the axis. The implicit-function theorem consequently represents the surface as a smooth graph z=b+h(x_1,x_2), with h rotation invariant. Its Taylor expansion is a polynomial in sigma to each finite order, so h=alpha sigma+beta sigma^2+... with real coefficients. This uses only smoothness; analytic regularity of the wall is unnecessary for the finite-order conclusions.

Let m be the zero order of f. If m=2p is even, substitute z=b+O(sigma) into (4). The unique lowest-order nonzero term is

    (-1/4)^p f^(2p)(b) sigma^p/(p!)^2,

since all terms with fewer than p transverse differentiations contain additional powers of z-b, and all higher terms have higher powers of sigma. This contradicts a zero trace. Hence m is odd, m=2p+1.

For odd m, the coefficient of sigma^(p+1) is exactly

    (-1/4)^p f^(m)(b) alpha/(p!)^2
       +(-1/4)^(p+1) f^(m+1)(b)/((p+1)!)^2.

All lower derivatives that could arise from the +1 in (D_z^2+1)^n vanish at b. Setting this coefficient to zero proves (2), and the reality of alpha gives (1). For m=1, expanding (4) through sigma^2 gives

    f' beta+(f''/2)alpha^2-alpha(f'''+f')/4
                          +(f''''+2f'')/64=0,

which is (3).

## Check on the known outer sphere

At b=A the sphere is z=sqrt(A^2-sigma), so alpha=-1/(2A), beta=-1/(8A^3). The boundary equation gives f''(A)=-2f'(A)/A when f'(A)!=0, consistent with (2). This is a consistency check, not an assumption that other wall tips are simple.

## Relation to the full target and first unmet arrow

An enclosing D containing c must have a positive-axis first exit strictly below A. The whole-wall rotation proof applies there. Thus T_sph would follow if the actual full axial series had no interior zero satisfying these smooth-wall jet conditions (with all possible odd orders retained). No such all-A exclusion is proved here. Isolated axial complex zeros, even if found, would not themselves give a wall or refute T_sph.

The complementary task is to prove a spectral/phase inequality for these exact all-mode axial derivatives, or to identify an exact failure of this proposed sufficient exclusion. No samples, radial-graph assumption, or transverse-zero assumption can replace that step.
