# Independent physical time-reversal attempt

AUTHOR_RESEARCH. Original target UNRESOLVED. This is a test of an exact static data-amplification bridge, not authorization to replace the measured incident field.

## Candidate L

From equality for the original plane, use real coefficients, full far-field phase and time reversal to generate enough genuinely independent common-response incident fields to contradict finite dimensionality of an actual bounded zero chamber. The required nonautomatic arrow would be that the generated chamber responses exceed the span of the already known real and imaginary parts.

## Complete actual calculation

Let Phi(x)=exp(ik|x|)/(4pi|x|), L_Gamma q(x)=integral_Gamma Phi(x-y)q(y)dS_y and q=partial_nu U. The exact zero-extension source identity gives

    U=p_d-L_Gamma q in G_D,
    f(theta)=-integral_Gamma exp(-ik theta.y)q(y)dS_y.

All material walls are included. The kernel identity, obtained by rotating x-y to the north pole and integrating exp(ik theta.(x-y)) over the sphere, is

    Phi(x-y)-conj(Phi(x-y))
       = ik/(8pi^2) integral_S2 exp(ik theta.(x-y))dtheta.

Therefore the entire incident field

    h_f(x)=p_{-d}(x)-ik/(8pi^2)
                   integral_S2 exp(ik theta.x)conj(f(-theta))dtheta
          =conj(p_d)+(L_Gamma-conj(L_Gamma))conj(q)

depends only on the original known k,d,f. Its actual response for the SAME obstacle is exactly

    U[h_f]=h_f-L_Gamma conj(q)=conj(U[p_d]),

because this has zero whole physical trace and outgoing scattered part -L_Gamma conj(q). Direct exterior uniqueness identifies it. Its far field is conj(f(-theta)).

For a hypothetical same-data pair the same h_f hence gives equal far fields for both. This is an actual physical consequence retaining all background, hidden fluid, and full resonances. It does not use a second independent measurement.

## Hostile closure test

Conjugating again gives U[p_d] back. For every complex linear combination of the original and h_f incidences, actual linearity gives a corresponding combination of U and conj(U). Time reversal sends a U+b conj(U) to conj(b)U+conj(a)conj(U), so this two-dimensional complex span is closed under the operation. On each genuine bounded Dirichlet chamber the generated real solution space is exactly contained in span_R{Re U,Im U}.

No new third chamber eigenfunction is obtained, let alone an arbitrarily large family. The first unsupported arrow in candidate L is false for this specified generation procedure. The calculation does not rule out another way to produce further incidences, and it does not show a physical equal-data pair exists.

## Original plane-specific and general-incidence distinction

The original input gives the explicit antipodal unit plane p_{-d} in h_f. For a general entire incidence h, the same calculation gives conj(h) plus the far-field Herglotz correction. Thus the time-reversal mechanism is not a special rigidity of a single plane. It cannot be credited as an independent exploitation of grad p=ikd p or |p|=1.

## First unresolved physical arrow after this attempt

Find a phase-sensitive actual same-data restriction that is not already closure of U and conj(U), and prove it excludes or realizes a distinct admissible wall configuration with all retained background.
