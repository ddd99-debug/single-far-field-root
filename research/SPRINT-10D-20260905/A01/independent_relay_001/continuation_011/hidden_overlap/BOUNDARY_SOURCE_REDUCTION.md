# Exact unclosed physical boundary/source condition


Fix k>0, d in S^2 and p(x)=exp(ik d·x), with coefficient one. For the physical part let D_i be bounded open C-infinity one-sided obstacles, with connected exteriors G_i=R^3\closure(D_i). Their total fields U_i=p+u_i^s satisfy (Delta+k^2)U_i=0 on G_i, U_i=0 on all of boundary(D_i), and u_i^s is outgoing. Assume equal full complex far fields. Set

    G=G_1 intersection G_2,
    G_infinity=the unbounded component of G,
    H_all=G\G_infinity,
    O=G_1 union G_2=R^3\(closure(D_1) intersection closure(D_2)).

Rellich and interior unique continuation give U_1=U_2 on G_infinity. The additional proposed bridge is equality on every component of H_all, equivalently the existence of a single Helmholtz field on O whose restrictions are U_i.

The equivalence in the preceding sentence is elementary: equal functions on the entire overlap glue on an open cover; conversely any such glued function gives overlap equality. It is not an implication from equality on just one overlap component. Analytic unique continuation requires a connected domain on which the difference is already defined. Here U_1-U_2 is defined on G, whose connectedness is precisely what is unavailable.

This paper establishes a physical geometric consequence of the retained visible-contact theorem, an explicit counterexample to the bridge with exactly the full Dirichlet requirement removed, and exact formulas identifying the remaining boundary/source condition. It does not prove or refute the bridge with all original physical hypotheses retained.


## Boundary ownership and zero-extension formulas


Let H be any bounded component of G in the physical setup. Each of the following two types of open smooth boundary patches exists:

    Gamma_1 subset boundary(H) intersection boundary(D_1) intersection G_2,
    Gamma_2 subset boundary(H) intersection boundary(D_2) intersection G_1.       (3.1)

To see the second assertion first, H is a nonempty proper open subset of connected G_1. If boundary(H) avoided G_1, it would be both open and closed relative to G_1 and hence equal G_1, which is unbounded. Thus choose a in boundary(H) intersection G_1. Since H is a component of G, its boundary lies outside G; at this point a must belong to boundary(D_2). In a small ball contained in G_1, the local exterior of D_2 is a connected half-neighborhood and meets H. It lies wholly in H, giving an open patch Gamma_2. Interchange the indices to obtain Gamma_1.

Put Z=U_1-U_2 on H. On these patches its actual traces are

    Z|Gamma_1 = -U_2|Gamma_1,
    Z|Gamma_2 =  U_1|Gamma_2.                                  (3.2)

Only the field belonging to the boundary owner is prescribed to vanish. The other field is analytic across that patch, but that is not a zero-value assertion. At a contact belonging to both boundaries, the two zero traces do give a zero trace for Z from H; they do not supply (3.2)=0 on the exclusive patches.

Consequently the line “both fields satisfy Dirichlet conditions, so their difference is a Dirichlet eigenfunction on H” is unjustified. Even if an additional argument supplied Z in H^1_0(H), the equation (Delta+k^2)Z=0 would give Z=0 only with an appropriate nonresonance assertion or further information. Nonresonance of every hidden region is not an original hypothesis. Neither this latter observation nor (3.2) asserts that some physical pair actually realizes nonzero traces; they identify exactly what still has to be proved.

There is also a useful global distribution identity which keeps the full boundary condition visible. Extend U_i by zero into D_i, and denote this continuous extension by W_i. Let nu_i point from D_i into G_i and let

    mu_i=(partial_nu_i U_i) dS|boundary(D_i).

Then, in distributions on R^3,

    (Delta+k^2)W_i=mu_i,
    W_i=p-Phi_k*mu_i,
    W_1-W_2=-Phi_k*(mu_1-mu_2),                               (3.3)

where Phi_k=e^(ik|x|)/(4pi|x|) and (Delta+k^2)Phi_k=-delta_0.

For the first identity, test against compactly supported smooth phi and integrate by parts in G_i. Its boundary normal is -nu_i. The zero value of U_i leaves exactly integral phi partial_nu_i U_i. The boundary densities are smooth on compact smooth surfaces. The second identity follows because W_i-p+Phi_k*mu_i is a global distributional Helmholtz solution and is outgoing outside a containing ball. Elliptic regularity makes it a global classical solution. The imaginary part of Green's identity in a ball gives zero outward flux; the outgoing far-field flux is k times its squared far-field norm. Thus its far field is zero, Rellich makes it zero outside a ball, and unique continuation makes it zero everywhere. The third identity follows by subtraction.

Equal far fields say that the surface measure mu_1-mu_2 is nonradiating. They do not say its outgoing potential vanishes on every component away from its supporting surfaces. Equation (3.3), together with the vanishing of the individual W_i throughout D_i, is an exact formulation of the physical extra constraint. It cannot be replaced by arbitrary compact-source cancellation.

In fact, if a smooth total field U does not vanish on its obstacle boundary, its zero extension satisfies instead

    <(Delta+k^2)(1_G U),phi>
      = integral_boundaryD [phi partial_nu U-U partial_nu phi] dS.              (3.4)

There is then an additional normal-derivative distribution. This is precisely a condition violated by the counterexample below; one must not transfer it into the order-zero source class in (3.3).


The full physical gluing question is whether the particular measures in (3.3), with both individual zero extensions vanishing throughout their own obstacles, give zero difference potential on every hidden component. No such assertion is established by this reduction. The separate auxiliary countermodel violates those individual hypotheses and cannot decide it.
