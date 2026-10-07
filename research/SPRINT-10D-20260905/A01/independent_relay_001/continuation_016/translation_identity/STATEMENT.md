# Exact coaxial outgoing-to-regular translation, k=1

Use standard Legendre polynomials P_n with P_n(1)=1, spherical Bessel
j_n, and outgoing spherical Hankel h_n=h_n^(1)=j_n+i y_n. Thus
h_0(r)=-i exp(i r)/r. All polar axes in this statement point along the
same fixed global +e_z direction.

Put the target center at zero and the source center at +R e_z. Let
a_i,a_j>0 and R>a_i+a_j. For x=r omega write mu=omega dot e_z,
rho=|x-R e_z|, and mu_s=(x_z-R)/rho. The unit source surface mode is

    f_m^+(x)=h_m(rho) P_m(mu_s)/h_m(a_j),      m>=0.

Its value on the source sphere is P_m(mu_s), so a source surface
Legendre coefficient b_m multiplies this function without any further
angular normalization factor. The denominator h_m(a_j) is nonzero.

Write

    P_m(t)=sum_{j=0}^{floor(m/2)} c_mj t^(m-2j),
    c_mj=(-1)^j (2m-2j)!/[2^m j!(m-j)!(m-2j)!],
    L_m(D)=sum_j c_mj (-1)^j D^(m-2j).

Then for every m>=0 and every 0<=r<R,

    f_m^+(r,mu)
      = sum_{l=0}^infinity (2l+1) j_l(r)
          [L_m(partial_R) h_l(R)/h_m(a_j)] P_l(mu).       (T1)

The series is absolutely and uniformly convergent on every compact
r<=a<R, mu in [-1,1]. For fixed m, all finitely many R derivatives
used to obtain (T1) can be interchanged with the full series. A radial
derivative can also be interchanged on compact positive-r intervals.
The center value at r=0 is interpreted by continuous extension.

In particular the target surface Legendre coefficient, with normalization
T_lm^+=(2l+1)/2 integral_{-1}^1 f_m^+(a_i,mu)P_l(mu)dmu, is exactly

    T_lm^+=(2l+1) j_l(a_i) L_m(partial_R)h_l(R)/h_m(a_j). (T2)

The coefficient of the outward radial derivative on that target sphere
is the same expression with j_l(a_i) replaced by j_l'(a_i).

For a source center at -R e_z, still keeping both local Legendre axes
along the same global +e_z direction, the corresponding coefficients are

    T_lm^-=(-1)^(l+m) T_lm^+,                           (T3)

with the identical parity rule for the radial derivative coefficients.

There is also a finite expression suitable for interval implementation.
With A_lq=(l+q)!/[2^q q!(l-q)!],

    h_l(R)=exp(iR) sum_{q=0}^l i^(q-l-1) A_lq R^(-q-1).

Applying L_m(partial_R) gives exp(iR) times a finite Laurent polynomial
with exact Gaussian-rational coefficients. The code constructs those
coefficients using Fraction arithmetic; its subsequent floating evaluations
are diagnostics, not certified interval evaluations.

These statements remove angular quadrature from each individual transfer
entry. They do not establish boundedness of an infinite matrix in a
chosen norm, a truncation-error certificate, invertibility of the full
two-ball scattering system, or existence of a physical zero circle.
The original fixed-plane inverse problem remains unresolved by this lemma.
