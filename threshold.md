# An explicit sufficient size

We give a conservative bound for [the large-size theorem](large.md). For **every** $n\ge10^{14}$ the specified preparation, correction and Z mixture attain the optimum. No claim of sharpness is made for this cutoff.

Use $a=1/(29\lceil\kappa/29\rceil)\le1.42/n$, so $a<1/100$. There are enough sites since $41(\kappa/29+1)<n$. We first bound errors of the pass polynomial uniformly on $|T|\le1/2,\ |U|\le1/4$. We work conditionally on entry from the lottery, apart from the pre-entry burns that only contribute a pure $U$ term.

## A one-step estimate

Use the potentials from the large-size proof and write $C=T O$. View $R,C,B$ as functions of $D,W$ at fixed $Y$, with $K=W-D$. A dot denotes the $D$ derivative at fixed $W$, while a subscript $W$ holds $D$ fixed. Thus $F=R+sC+s^2 B$, and
$$
 \dot R=UR+B-(K-D-Y)\dot B+TC,\qquad \dot C=TB .
$$
These are algebraic identities also away from $s^2=K-D-Y$.

Before a terminal sink, $0\le D\le1$, $0\le Y\le5$, $1\le K\le5$, $|s|\le\sqrt5$. Indeed the first selected mass is at most 2, the total initial dust here is at most 1, each dust step increases $K$ by at most $2a$, and each new sink mass is at most the pre-launch $K$. At rest the same bounds hold if we first replace $Y$ by $Y_*=K-D+a$.

On the complex polydisk of radii $1/8$ around these real $D,W$ one has
$$
 |R|\le36,\qquad |C|\le6,\qquad |B|\le4.
$$
Here are details for checking the constants. On that disk $|D|\le9/8$, $|W|\ge7/8$, $3/4\le|K|\le21/4$. Write the logarithms as integrals of $D/(W-tD)$ over subintervals of $[0,1]$ to get modulus at most $3/2$. Integrate the defining integral of $A$ along a straight segment, with the exponential bounded by $4/3$. For the fixed-$K$ derivative use
$$
 A_D=\frac{D}{KW}(1+KT^2)+U\exp(UD)-2(\exp(UD)-1)/W .
$$
This follows by summing the differentiated moments, including the $j=1$ term. Substitution gives $|A|\le9$, $|A_D|\le5.1$ and the three stated bounds. Hence for a shift of size at most $a$ in each variable the first directional derivative for a unit max-norm direction is bounded by 8 times the corresponding bound. The remainder after the linear term is bounded by $70a^2$ times that bound. Apply the one-variable Cauchy estimate along the direction and use $64/(1-8a)\le70$.

In flight put $c=a/s$, let $y$ take values $c,-s$ as in the protocol, and set $Z=1+Ty+Uy^2$. Both continuations, including failure, have the form
$$
 Z[R'+(s+y)C'+(s+y)^2 B'],\qquad (D',W')=(D-a,W+cy).
$$
Indeed on failure $s+y=0$ and the rest potential applies. We have $sc=a$, $c^2\le a$ and $|cy|\le a$. The exact identities
$$
 \begin{aligned}
 \mathbb E Z&=1+aU,&
 \mathbb E(yZ)&=a[T+(c-s)U],\\
 \mathbb E[Z(s+y)]&=s+aT+acU,&
 \mathbb E[Z(s+y)^2]&=s^2+a+a(s+c)T+a(a+c^2)U
 \end{aligned}
$$
use $\mathbb E y=0$, $\mathbb E y^2=a$ and $y(s+y)=c(s+y)$.

Subtract $F$. Expanding the primed quantities, the terms
$$
 a(UR-\dot R +TC-s\dot C+(1+sT)B-s^2\dot B)
$$
sum to zero. The remaining one-step error is
$$
 ac(TR_W+UC+C_W+TB)+E,\qquad |E|\le6000a^2 .
$$
For transparency, the Taylor remainders cost at most
$70(36+6\sqrt5+20)\cdot1.06\,a^2<5200a^2$ since $\mathbb E|Z|\le1.06$. For the linearized expression use
$$
 (1+aU)(R-a\dot R)+ca[T+(c-s)U]R_W
 +(s+aT+acU)(C-a\dot C+c^2 C_W)
 +(s^2+a+a(s+c)T+a(a+c^2)U)(B-a\dot B+c^2 B_W).
$$
With $|c|\le0.1$, the remaining costs in the three groups are at most $216, 51, 180$ times $a^2$, respectively. The bracket multiplying $ac$ has modulus below 196.

At rest the lower branch gives $A(D-a,K)+a A_D(D-a,K)$, differing from $A(D,K)$ by at most $9\cdot70a^2$ by the same Cauchy estimate in direction $(1,1)$. For the upper branch evaluate $R,C,B$ at $Y_*$ and expand in direction $(-1,0)$. The sign average is
$$
 (1+aU)(R'+a B')+aT C',\qquad (D',W')=(D-a,W).
$$
Relative to $R$ at $Y_*$ the linear term is $a(UR-\dot R+B+TC)=-a^2\dot B$. The remainder and this term together cost at most $6000a^2$ by the same bounds. Affinity in $Y$ now gives this bound for the whole rest step. Terminal moves are exact.

## Summation and the finite sectors

Before each dust step let $y_i$ be the finished coordinates. Their sum is $s$ (zero at rest) and their squared sum is at most 8, since it is $2(K-1)-s^2$ in flight and $2(K-1)$ at rest. Factor $1+Ty+Uy^2=(1+u y)(1+v y)$. Then $|u|^2+|v|^2\le |T|^2+2|U|\le3/4$. From $|1+z|\le\exp(\Re z+|z|^2/2)$ the prefix product has modulus at most
$\exp(\sqrt5/2+3)<62$.

The $ac$ term changes sign under reversal of the current launch sign. Its bracket is unchanged. The two orientations have the same probabilities. The current block's successful coordinates all have the same sign and absolute sum $|s|$, while all earlier blocks have sum zero. Change the signs of the current factors one at a time. The preceding product bound still holds for the other factors since the absolute value of the remaining sum stays at most $|s|$. Thus the half-difference of the two prefix products is at most $62|T||s|$. In the signed expectation the $ac$ term costs at most $62\cdot98 a^2$ including the prefix. This argument pairs the two histories at the same step, without taking any absolute value of a signed sum too early.

Telescoping expectations through at most $1/a$ dust steps bounds the error relative to the entry potential by
$$
 62(6000+98)a < 550000/n .
$$
This bound survives the initial mixing. For a selected launch its factor is already included in the prefix, so no additional amplification occurs. The two-variable Cauchy estimate bounds each coefficient error of weighted degree $2k$ by $4^k 550000/n$.

For $k\le11$,
$$
 1\le \frac{\kappa^k}{\binom nk}\frac{2^{k/2}}{k!}
 =\frac{(1-1/n)^{k/2}}{\prod_{i=0}^{k-1}(1-i/n)}
 \le1+10^{-10}\quad (k\ge2).
$$
The lower bound follows from the $k-1$ factors with $i\ge1$ and the upper bound from $\prod(1-i/n)\ge1-55/n$. The orbit coefficients $|c_i|\le1/\binom nk$ are entries of a permutation-averaged rank-one projector of trace one, whose diagonal is constant. Thus for $k=3,4$ the sector error from coefficient errors is below
$$
 6.01\cdot99\cdot256\cdot550000/n<0.00084,
$$
using $\sum_{l=0}^4\binom{2l}l=99$. The limiting contributions are diagonal and change by at most a factor $1+10^{-10}$ from the displayed normalization. Hence the sectors are below $0.413$ before correction.

For $5\le k\le11$ use the diagonal effect at entry from the lottery even if $X=0$. The dust mass is $D$ and the two other masses are $X,Y$. Bounding the elementary coefficients of the dust by $D^j/j!$ gives the simultaneous upper bound
$$
 (1+10^{-10}) \max_{5\le k\le11}
 2^{-k/2}\left[D^k+k(X+Y)D^{k-1}+k(k-1)XYD^{k-2}\right].
$$
The third field in the lottery certificate averages an upper bound on this maximum before the factor $1+10^{-10}$. It gives $0.366748284316$. For $k\ge12$ the first-launch bound from the main proof is below $0.391$ by substituting $r_n\le0.707108$ and $\kappa/n<0.707107$ at 12 and using monotonicity.

## Correction cost

For the auxiliary tests each group succeeds with probability at least $1-\exp(-\lfloor n/4\rfloor/(\kappa b))$ for its prescribed mass $b$. This exceeds $0.75$ for $1/4$ and $0.60$ for $3/8$. Thus the unconditional absolute fourth moment of either test exceeds $0.0005$, using the two explicit values $9/1160$ and $-369/120640$. The original residual is at most $16\cdot550000/n$. Therefore the correction probability is below $0.00018$. All sector values change by at most that amount. The corrected vacuum pass is at least $0.415352508954-550000/n-0.00018>0.4151$, above both $\beta_n$ and every corrected weight at least three. This proves the claimed explicit range.
