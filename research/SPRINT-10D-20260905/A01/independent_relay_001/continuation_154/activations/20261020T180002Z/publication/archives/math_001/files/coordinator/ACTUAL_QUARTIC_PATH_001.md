# C154 coordinator candidate: actual source escape on a conjugate-coordinate path

AUTHOR_RESEARCH, not accepted. Same fixed physical k,d,K,rho. This is a
delta_d-specific alternative to A154; it does not prove no atoms for arbitrary
measure illumination. It might give a genuinely new explicit ratio range.

Put q²=(sqrt(3)-1)/2, so (q,q,0) lies on the actual outer quartic wall.
For x>=q choose the continuous real root y>=0 of

    2(x^4-6x²y²+y^4)+2(x²-y²)-1=0,
    y²=(6x²+1-sqrt(32x^4+8x²+3))/2.

Then z(x)=(x+i y,x-i y,0) is on the full complex quartic,
y(q)=0, y<x, and y/x tends to sqrt(2)-1. Its complex squared radius
z.z=2(x²-y²) is positive and grows quadratically.

For a real actual source point xi=(xi1,xi2,xi3) on rho partial K:

    (z-xi).(z-xi)
      =2(x²-y²)-2x(xi1+xi2)+|xi|² -2 i y(xi1-xi2).

If y>0 the imaginary part vanishes only when xi1=xi2. On that plane,
|xi1|<=rho q, and the real part is

    2(x-xi1)² + xi3² - 2 y².

Thus the actual strict inequality

    inf_{x>=q}(x-y(x)) > rho q

places every source radicand off (-infinity,0] along the entire path. At x=q
all radicands are positive because the inner and outer bodies are disjoint.
Compactness of the source surface gives an open complex neighborhood locally
along the path; the same principal outgoing sqrt is retained throughout.
No source is moved; no source contour or compensation is deleted.

The actual external representation is p(z)-S_{partial(rho K)} gamma(z).
Here gamma is the true inner-wall normal derivative for the fixed unit plane
wave, not a chosen source. Along the path, R² has positive quadratic leading
term, R~sqrt(2(x²-y²)), Im R stays bounded uniformly in real xi, and |R|~x.
At fixed k and rho the actual source integral is therefore O(x^-1), with its
finite full L1 density norm retained (no effective numerical bound is needed
to contradict exponential growth at infinity).

Hypothetical collision makes this actual field zero on real partial K.
At the starting point the holomorphic source representation vanishes on
the complexification of a real-analytic open wall patch. The path stays in
the regular complex quartic (the first two coordinates have positive real
part, so not all polynomial gradients vanish). Covering the path by legal
source neighborhoods should propagate the zero of the restriction to the
complex surface. This precise connected-surface argument must be proved;
mere values at the curve start would not suffice.

For original d, choose a signed/permuted coordinate pair and the sign of y
so that d dot Im z <0. This is possible for every nonzero d: at least one
of d_i+d_j, d_i-d_j is nonzero. The actual K and rho K have these symmetries,
but the incident wave is NOT replaced: the path is chosen for the same d.
Then |p(z)|=exp(k |d_i +/- d_j| y) grows exponentially, contradicting the
complete source O(x^-1) representation on a zero path.

## Outstanding quantitative algebra and actual scope

Need a rigorous explicit lower bound, or exact algebraic minimum, of x-y.
A numerical value is not a certificate and no parameter scan is authorized.
Writing u=x+y,v=x-y gives the exact wall equation

    -u^4/2+3u²v²-v^4/2+2uv-1=0.

A stationary minimum v>0 obeys u³=3uv²+v. With w=u/v>1 this gives
v²=1/[w(w²-3)], w>sqrt(3), and

    2w^6-15w^4+24w²+1=0.

Check this algebra independently; not yet accepted. A simple rigorous lower
bound giving rho beyond the old rho0=sqrt(2)/(5 r*) is enough for a new
physical exclusion. Do not enlarge to arbitrary rho, all nested D, or CB.

Also compare against the actual C143/C152 small-support proofs to confirm
that this whole-path source avoidance range is not merely an old instance.
The distinguishing information is the exact symmetry-plane source bound
xi1=xi2 => |xi1|<=rho q, rather than a spherical enclosing-source norm.

Please reconstruct and attack this candidate independently as the author,
including branch cuts, regular complex-surface propagation, density norms,
the original direction, and the entire open ratio range. If valid, freeze
a complete new scoped theorem for independent native review.
