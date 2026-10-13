# Main15 — the actual phase-load bridge and its distorted wave

Stage11 personal derivation, AUTHOR_UNVERIFIED. This proposes the missing map between the historical phase-source construction and the new whole N source interface. It is not a new accepted fact or uniqueness result. The first calculation below is for smooth volume loads; extension to the actual singular phase densities must be paid, not presumed.

Keep the fixed original nested pair, shell Omega, k,d, entire q/r, FF4 and the notation of accepted2abf and N04. Pair volume and angular spaces linearly in the first argument, and boundary density/trace by <rho,h>=int rho bar h. Let K:H^(1/2)(Gamma_-)->H^1(Omega) send a full boundary trace to its actual OUTGOING exterior Dirichlet solution restricted to the shell. Thus P=trace_+ K. Define K^dagger f through <K^dagger f,h>_-=int_Omega f conjugate(Kh). Let W_f=Phi^+*1_Omega f, so L W_f=-f, retaining its fixed full-space volume extension.

## 1. Inhomogeneous replacement for q=P^dagger r

Suppose w is smooth on the closed shell, zero on BOTH complete walls, and Lw=-a f, with a real scalar. Put q=partial_nu- w and r=partial_nu+ w. Green against conjugate(Kh) gives

    <r,Ph>_+ - <q,h>_- = -a int_Omega f conjugate(Kh),
    q=P^dagger r+a K^dagger f.                         (15.1)

The full distributional representation is

    1_Omega w=a W_f+S_+^+ r-S_-^+ q.                  (15.2)

Both sides have L equal to -a f+q delta_- -r delta_+ and outgoing difference; there is no removal of either source or a resonant mode. On the whole outer wall, (15.2) yields

    Lambda_+ r-P Lambda_- q=-a W_f|Gamma_+.

With the actual Hilbert adjoint B*=J^(-1)(Lambda_+-P Lambda_- P^dagger), define

    D f=J^(-1)[P Lambda_- K^dagger f-W_f|Gamma_+].

Then the complete phase-to-source map is

    B* r=a D f.                                      (15.3)

This uses the full outgoing transfer and its full source, not an interior H^-1 norm alone.

## 2. Its adjoint is a whole distorted field

For a general outer density z, direct kernel interchange and the preceding duality give

    (z,D f)_J=int_Omega Z_z conjugate(f),
    Z_z=K Lambda_-^dagger P^dagger z-S_+^- z.          (15.4)

The two signs and outgoing/incoming kernels matter. In particular, for z=T* g=G_+^dagger g, accepted factorization G_-=G_+P gives

    P^dagger z=G_-^dagger g.

The full incoming-source identity gives Lambda_-^dagger G_-^dagger g=H_-g and S_+^-G_+^dagger g=Hg THROUGHOUT D_+. The latter is a full source identity; a trace equation alone would not justify it at resonance. Finally K(H_-g)=-s_-[g]. Therefore

    Z_(T*g)=-s_-[g]-Hg=-U_-[g] on the whole shell,
    T D f=-U_-^dagger f.                             (15.5)

Here U_-^dagger denotes the adjoint of the actual total-field restriction, not the adjoint of the free Herglotz map. For smooth g all operations have their ordinary Sobolev meaning. Extending evaluation to delta_d uses the smooth angular kernel and the exact physical total field, rather than an L2 approximation claimed to have bounded norm.

## 3. Consequence for the attempted positive phase separator

Under the hypothetical original match, U_-[delta_d]=e on Omega. A canonical volume load f annihilating the entire E consequently satisfies

    (T D f)(d)=-int_Omega f conjugate(e)=0.             (15.6)

The historical N37 separator instead has int f conjugate(p)=delta_A²>0. Equations(15.5)--(15.6) do not contradict that: since s_-=e-p,

    int f conjugate(s_-)=-delta_A².

The full scattered response is exactly the unpaid difference between the free and distorted tests. Thus the correct adjoint sends the incoming source T*delta_d to -e, not to -p. Replacing it by -p would falsely turn the phase gap into a uniqueness proof.

For odd phase modes |m|>=3, the historical candidate uses w_m=rho exp(im theta), a=m²-1, f_m=rho|grad theta|² exp(im theta), and actual transformed conormals q_m,r_m. If their full distributional identity and required functional domains are reconstructed, (15.1)--(15.5) apply with every phase mode and force

    q_m-P^dagger r_m=(m²-1)K^dagger f_m,
    B* r_m=(m²-1)D f_m.

Their positive phase Gram and small INTERIOR H^-1 norm are not immediately a bound for D. No range exclusion is asserted here. The next meaningful probe must retain the (m²-1) factor, the fixed global extension, all boundary/source terms and the full physical scattered column, and seek an additional actual restriction on that difference. N05 is asked to reconstruct this entire map and test that next arrow. This note does not use N37 or N04 as accepted predecessors.
