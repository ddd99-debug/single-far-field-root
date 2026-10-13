# R1 continuation01: complete real-Green reconstruction

This is exposed-source helper advice, not a verified fact. The old R1 body is
preserved. The direct human override and both requested control sources have
actually been read; the old absolute stop is superseded, with no replacement
wallclock. C1 native review is outside this continuation.

## First saved carrying formulas

Fix the original strict nested pair, shell Omega, unit plane p, and
L=Delta+k^2. Both nu_- and nu_+ point from their own material into fluid.
Put u=U_-|Omega, r=partial_nu+ u, T=partial_d-ik, e=p^2 conjugate(u)-u,
f=4ik p^2 conjugate(Tu), and kappa=p^2 conjugate(r)-r.
The shell outer normal equals nu_+ on the outer wall and -nu_- on the inner.
In the OPEN original inner exterior, extension by zero gives

    L(1_Omega e)=1_Omega f-kappa delta_Gamma+.

For the original outgoing Dirichlet Green kernel L_x G(x,y)=-delta_y,
write V=G*(1_Omega f), W=G*(kappa delta_Gamma+). Thus

    1_Omega e=W-V,     w=W|Gamma+=V|Gamma+.

With (a,b)=integral conjugate(a)b, the paired complete response is

    (V,f)-(W,f)=4k^2 ||u||^2,
    (W,f)=(w,kappa)=(S kappa,kappa).

Let H=Re G restricted to Gamma+ times Gamma+, and beta=Im(conjugate(p)r).
Since kappa=-2i p beta and beta is real, the same mixed work is

    Re (W,f)=4 integral integral H(x,z) cos(k d.(z-x)) beta(x)beta(z).

Its source mean is integral beta=-gamma ||F||^2, gamma=k/(16pi^2).
Reality and this nonzero mean do not give a sign for the real Helmholtz
quadratic. Complete proof, operator domains and comparison with A1/D1/D2
are being reconstructed below from the actual accepted source proofs.

The eventual consumer must control the COMPLETE difference

    integral integral_Omega H(x,y) Re(conjugate(f(y))f(x))
      -4 integral integral_Gamma+ H(x,z) cos(k d.(z-x)) beta(x)beta(z).

The exact identity makes it 4k^2 ||u||^2>0. A nonpositive upper bound would
exclude the original nested pair; it is not supplied by radiation positivity.
