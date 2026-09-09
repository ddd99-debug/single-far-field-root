# Single-atom polynomial graph-trace obstructions

RH_MODE=RETHLAS_ONLY. Requested inherited model gpt-6-astra / ultra;
effective backend UNVERIFIED. Bounded author support only; no native
verifier was called. All earlier namespaces are frozen.

Fix k>0. Let P be a complex polynomial in (x,y,z), and put

    W(x,y,z)=exp(ikz)P(x,y,z),
    L_k P=(partial_x^2+partial_y^2+partial_z^2)P+2ik partial_z P.

This is the single spectral atom at the strictly positive normal carrier
k e_z, with finite tangential distribution derivatives. All polynomial
amplitudes considered below satisfy L_k P=0.

The complete supporting proof establishes the following exact scoped
statements.

1. Every polynomial solution is uniquely determined by Q(x,y)=P(x,y,0):
   P=exp(iz[sqrt(k^2+Delta_(x,y))-k])Q, where both series terminate on
   polynomials. Its z^m coefficient has transverse degree at most
   deg(Q)-2m.
2. If P has total degree at most four, it cannot have a regular real
   analytic zero graph z=f(x,y) with f(0)=0, grad f(0)=0 and P_z(0)!=0.
   More generally, any amplitude affine in z is excluded at such a point,
   with no bound on its transverse degree.
3. For arbitrary amplitude degree, if f is a real polynomial of degree
   d>=2 whose leading homogeneous part is positive or negative definite,
   P(x,y,f(x,y))=0 on any nonempty open real set forces P=0. This assertion
   does not require a regular zero or a critical point.
4. For arbitrary amplitude degree, the same conclusion holds for every
   real polynomial cylindrical graph z=g(x) with deg(g)>=2, after any
   transverse rotation and translation. A constant horizontal graph is
   also injective. Thus it covers all such graphs having a critical point.

The exact computation separately tests four fixed real graph divisors at
k=1, with polynomial quotient degree at most six. In every case the real
linear map Q -> L_1(FQ) has rank 168 on 168 columns. These finite ranks are
not assertions for arbitrary quotient degree. The four divisors are

    z-x^2+y^2,
    z-x^2,
    (1+x)z-x^2-y^2,
    z-x^3-y^3.

Two hundred exact rational polynomial identities also check the finite
propagator, weighted leading equations, and quartic elimination used in
the analytic derivation. No approximate residual or floating scan is used.

The general single-atom problem for arbitrary-degree polynomial amplitude
and arbitrary regular real analytic critical graph remains unresolved.
In particular this packet does not classify higher-degree real algebraic
graph factors with indefinite leading geometry. It does not prove (LG)
for arbitrary finite-order strict-cap distributions, a complete bounded
zero wall, or either alternative of the original fixed-plane problem.
