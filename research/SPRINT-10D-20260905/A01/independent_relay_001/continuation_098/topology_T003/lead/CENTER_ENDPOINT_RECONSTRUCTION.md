# Exact center endpoint estimate for the finite equatorial upper sum

This supplies the analytical meaning of the author's finite small-endpoint check; the finite inequality itself remains tied to its exact arithmetic output.

Let d_l=(2l-1)!!, with d_0=1. The exact finite Hankel formula, reversed from its leading term, is

    h_l(t)=-i e^(it) d_l t^(-l-1) P_l(t),
    P_l(t)=sum_(r=0)^l b_(l,r)(-it)^r,
    b_(l,r)=2^r l! (2l-r)!/[(l-r)! r! (2l)!].

For 0<=r<=l, b_(l,r)<=1/r!, because the ratio apart from1/r! is the product of 2(l-j)/(2l-j)<=1 over 0<=j<r. For l=0 the only term is1. Consequently |P_l-1|<=e^t-1, and on 0<t<=epsilon=1/10,

    |e^(it)P_l-1| <= t+e^t-1
                        <=1/10+1/9=19/90<1/4.

Here e^t<=1/(1-t)<=10/9 follows directly from its nonnegative power series. Taking the imaginary part of h_l gives the exact lower bound

    -y_l(t) > (3/4)d_l t^(-l-1).

The same polynomial bound yields |y_l(t)|<=|h_l(t)|<=e^t d_l t^(-l-1)<2d_l t^(-l-1). The j_l power series gives |j_l(t)|<=t^l/(2l+1)!! exp[t^2/(2(2l+3))]<2t^l/(2l+1)!!.

Write a_l,w_l,V as in EQUATOR_RECONSTRUCTION.md. For each low even l<=38, c_l<=1 and

    |a_l y_l(40)| <= 2l+1,
    |a_l j_l(40)| <= (2l+1)/2 <=2l+1.

Thus

    t^41 |a_l w_l(t)|
      <=2(2l+1) [epsilon^(l+41)/(2l+1)!!
                         + d_l epsilon^(40-l)].

If a_40<0 and j_40(40)>0, its upper estimate separates the negative singular contribution:

    t^41 a_40 w_40(t)
      <=2 |a_40 y_40(40)| epsilon^81/81!!
                    -(3/4)(-a_40)j_40(40)79!!.

Combining all these finite terms gives the exact constant tested by the program. Strict negativity proves

    t^41 sum_(even l<=40) a_l w_l(t)=t^40 V(t)<0

on the entire punctured interval (0,1/10]. No sampling or finite lower cutoff is used. The full infinite angular tail is separately nonpositive, so it only strengthens the sign. This proof does not call a highest finite multipole the asymptotic leading term of the full actual field.
