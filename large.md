# Exact optimality for every sufficiently large number of qubits

Use the [coordinates and criterion](sectors.md) of Yu, [#13275](https://github.com/OpenRSI-Foundation/physics-commons/issues/13275). The protocol below turns equal small masses into a test with explicit limiting moments. We call these sites dust and use a distinguished site called the sink to balance the remaining mass. Variables $T,U$ are formal. A pass branch with ordinary outcomes $y_i$ contributes its vacuum probability times $\prod_i(1+Ty_i+Uy_i^2)$. Replace a burned one-factor by $\mu U$ for burn mass $\mu$. Thus the $G_{k,i}$ of Yu's Eq. (2) are $\binom{2k-2i}{k-i}[T^{2k-2i}U^i]$ of our polynomial. All coefficientwise limits are taken at fixed degree. No infinite-round instrument is used.

## Finite prescription

At rest the finished coordinates have sum zero and the remaining target for $e_2$ is $K=1+\sum_{\rm finished}y_i^2/2$. Suppose there are $m'$ identical fresh sites of mass $a$, total $D=m'a\le1$, and an optional fresh sink of mass $Y\le K-D$. A zero sink can be omitted. For $D=0$, burn the sink if present. Otherwise, gamble the sink to $Y_*=K-D+a$ or zero by the mean-preserving diagonal split, the upper outcome having probability $Y/Y_*$. For an absent sink take the lower outcome surely. On the lower outcome use one dust site as the next sink and recurse at $(D-a,a;K)$. On the upper outcome launch one dust site fully with either sign, then fly along the remaining dust, leaving the sink for last.

In flight let $s\ne0$ be the sum of finished coordinates and $D,Y$ the remaining dust and sink. Then $e_2=1-D-Y$. Put $K=s^2+D+Y$. Finishing one dust site adds $a/s$ with probability $p=s^2/(s^2+a)$, or $-s$ with probability $q=1-p$. In the first case continue with $D-a$ and $s+a/s$. In the second case return to rest at $(D-a,Y;K)$, where **$K$ is unchanged**. At $D=0$ apply the same rule with $Y$ in place of $a$ if positive and terminate, passing on the first outcome. If $Y=0$ pass directly. These are balanced moves, as the mass other than the launching site is exactly the rest target. Each recursion consumes a dust site.

One may also start by fully launching a selected site of mass $X\ge a$ against $D=1-Y$ and sink $Y$, hence starting in flight at $s=\pm\sqrt X$. For entry at rest take $(D,Y;K)=(1-Y,Y;1)$ with $0\le Y\le1$. For example one may prepare $m=\lceil\kappa\rceil$ equal sites of mass $a=1/m$ by reducing their original masses $1/\kappa$, leaving $n-m$ sites for initial gambles. Burns prior to any launch contribute only to $U$.

## Explicit potentials

For a fixed $K,D$ define $W=K+D$, $h_0=\log(W/K)$, $H=D/K-h_0$ and
$$
 A(D,K)=H(1+KT^2)+U\int_0^D e^{U(D-t)}\left(1-2\log \frac{W}{W-t}\right)dt .
$$
Use the rest potential $R(D,Y;K)=A(D,K)+Y\partial_D A(D,K)$ with the derivative at fixed $K$. Write
$$
 L=(1+UK)h_0-UD,\quad h=h_0+\frac YW,\quad
 B=\frac1K-Uh,\quad O=L+Y\frac{1-UD}W .
$$
With $K=s^2+D+Y$, use the flight potential
$$
 F(s,D,Y)=R(D,Y;K)+s^2 B+sT O.
$$
The boundary values $R(0,Y;K)=UY$ and $F(s,0,Y)=(s^2+sTY+UY^2)/(s^2+Y)$ are exact. Moreover $F(0,D,Y)=R(D,Y;D+Y)$ whenever $D+Y>0$.

For $\partial_-=\partial_D-\partial_K$ acting on independent $D,K$ at fixed $Y$, direct differentiation at fixed $W$ gives
$$
 (\partial_--U) A=\frac{D}{K^2}+U(1-D/K-h_0)+T^2 L .
$$
Indeed $\partial_- H=D/K^2$, $\partial_-(KH)=h_0$ and the derivative of the integral adds its upper endpoint and $U$ times itself. Applying $1+Y\partial_D$ gives
$$
 (\partial_--U) R=B-s^2 \partial_- B+T^2 O,\qquad
 \partial_- O=B,\qquad \partial_-B=1/K^2-U/K.
$$
Thus the partial derivatives of the composed $F(s,D,Y)$ at fixed $Y$ satisfy
$$
 F_D=\frac{F_s+TF}s+\frac{(1-sT+s^2U)R-F}{s^2}.
$$
For example $(\partial_D-s^{-1}\partial_s)F=\partial_-R-2B+s^2\partial_-B+T(s\partial_-O-O/s)$, yielding the display. This is a verification identity, requiring no uniqueness theorem for a singular PDE.

## Error for finite trees

Let $m$ be the initial number of dust sites in this part of the tree, with $ma\le 1$. Truncate the formal series at any fixed degree, and use any coefficient norm. Throughout a path prior to the terminal sink $1\le K\le 1+X+2ma$, since a successful dust step increases $K$ by $a+a^2/s^2\le2a$, a dust launch by $a$, and failure leaves it fixed. All derivatives needed below are bounded uniformly on the resulting compact domain, including $s=0$ where the formulas for the potentials are regular.

At rest the lower move produces
$R(D-a,a;K)=A(D,K)+O(a^2)$. The upper move produces the signed average of $(1+sT+aU)F(s,D-a,Y_*)$ with $s=\pm\sqrt a$, which is $R(D-a,Y_*;K)+O(a)$ by smoothness and sign symmetry. Since $Y_*\ge a$, the affine and Taylor identities more precisely give
$$
 R(D-a,Y_*;K)=A(D,K)+(Y_*-a) A_D(D,K)+O(a^2+aY_*) .
$$
Thus the weighted error of the rest move is $O(a^2+a\,Y/Y_*)$.

In flight the discrete expectation of the potentials including this site's factor is
$$
 p(1+Ta/s+Ua^2/s^2)F(s+a/s,D-a,Y)
 +q(1-sT+s^2U)R(D-a,Y;K).
$$
Subtract $F(s,D,Y)$. Its Taylor terms $pa[-F_D+(F_s+TF)/s]+q[(1-sT+s^2U)R-F]$ cancel exactly by the PDE since $pa/s^2=q$. The remaining norm is $O(a^2+a q)$ by bounded second derivatives and $p a^2/s^2=aq$. The terminal moves have zero error.

Errors accumulate with bounded prefix polynomials. Indeed before the last sink, $\sum y_i=s$ and $\sum y_i^2=s^2+2(D+Y-1)$ in flight or $2(K-1)$ at rest. Hence all power sums at fixed degree are bounded in absolute value, including $\sum y_i$ by its actual sum. Coefficients of the product are bounded by expanding the formal logarithm into power sums and exponentiating to fixed degree. Terminal one-leaves and the final sink need no prefix estimate after termination.

Every full dust launch starting at $|s|=\sqrt a$ survives the remaining ordinary dust with conditional probability at least $1/\sqrt{1+3m}$. Indeed each success increases $s^2$ by at most $3a$ and the success probabilities telescope to $|s_{\rm initial}/s_{\rm final}|$. Reaching the final sink terminates the protocol. Thus the expected number of launches is at most $1+\sqrt{1+3m}$, also allowing the initial selected site, and failures are no more numerous. Summing the local bounds, $aY/Y_*$ and $aq$ are charged in expectation only to launches and failures respectively. The total error is $O(ma^2+a\sqrt{1+m})=O(\sqrt a)$. This establishes the limit via explicit finite balanced protocols.

## Sector formulas

For fixed $X\ge0$, $Y=1-D$ the sign-averaged initial launch gives
$$
 P_X=(1+XU)\big(R+XB\big)+XT^2 O,\qquad K=1+X .
$$
For $X=0$ this means entry at rest with $K=1$ and sink $Y$, possibly zero. The vacuum value is
$$
 1-\frac{Y}{1+X+D}-\log\frac{1+X+D}{1+X}.
$$
Since $R$ has only a pure $T^2$ term besides the series in $U$, and $O$ is affine in $U$, the only possible powers involving $T$ are $T^2,T^2U$. In particular $[T^4]P_X=0$. Consequently every sector at weight $k\ge3$ has common limiting value
$$
 2^{-k/2}k!\big(a_k+Y\partial_D a_k+X(a_{k-1}+Y\partial_D a_{k-1})\big),\quad
 a_j=\frac1{(j-1)!}\int_0^D (D-t)^{j-1}\left(1-2\log\frac{W}{W-t}\right)dt
$$
where $D$ derivatives hold $K$ fixed. Indeed for fixed $k$ the [projector formula](sectors.md) gives $\kappa^kc_i=O(1)$ and $c_k=1/\binom nk$.

All off-diagonal terms therefore tend to zero in weights $k\ge3$ while the diagonal coefficient scales as $\kappa^k/\binom nk\to k!2^{-k/2}$.

## Preparing the initial masses

Use $H_b=29$ units per unit mass, $M=41$ groups of dust and at most two distinguished sites with masses in $\{0,1,\ldots,58\}/H_b$. A zero denotes absence. For each sufficiently large $n$ we can take $q=\lceil\kappa/H_b\rceil$ sites per group and burn them down to $a=1/(H_bq)$, burning any remaining sites completely. Indeed $Mq/n\to41/(29\sqrt2)<1$. All burns before the first launch add only a term proportional to $U$ on pass, irrelevant to the vacuum value, fourth elementary moment and weights at least two.

The [integer certificate](lottery.py) specifies a protocol using a table indexed by the two integer masses with $m$ unused groups. A record $(a_0,b_0,c_0)$ in units $10^{-12}$ means that **one and the same** sequence of protocols from that state has limiting vacuum pass at least $a_0$ in those units and all limiting sector values of weights 3 through 11 at most $b_0$. The third entry is a simultaneous upper bound for weights 5 through 11 from the diagonal effect at entry, with a known finite-size prefactor as detailed in the [explicit bound](threshold.md). The limiting fourth elementary moment is zero. Every update uses the old records as immutable finite constructions. They can be expanded into a tree by keeping the history of the updates.

1. Initially the zero record is possible by stopping. A record from a smaller number of groups can also be used by burning extra groups. The two indices are exchangeable.
2. With one index empty, consume one group to generate a site of mass $j/H_b$. Independently split each dust site from $a$ to $j/H_b$ or zero, stopping at first success and burning the rest. The success probability is $1-(1-1/(jq))^q\ge1-\exp(-1/j)$. Thin the success by shared randomness, burning an unwanted site, to the rational probability
$$
 p_j=\frac1j-\frac1{2j^2}+\frac1{6j^3}-\frac1{24j^4}.
$$
The alternating series gives $0<p_j\le1-\exp(-1/j)$. This produces the update in the first loop of each positive $m$, using only the preceding layer. In particular its probabilities are independent of $n$.
3. When $m\le H_b$, a distinguished site of mass $Y=(H_b-m)/H_b$ can be used as sink with $D=m/H_b$. The other mass $X$ is launched if positive, with the remaining sites exactly as in the finite prescription above. When $X=0$, enter at rest. The subroutine `launch` bounds these limiting values.
4. Either distinguished mass may be decreased by burning, or split between two grid masses with its original mean. These are the row-copy and interpolation steps. The hull and the score $1000a_0-246b_0$ select which legal options to try and keep. No optimality of the selection is assumed. The interpolation between two records rounds the first entry down and both others up. All operations involve finitely many steps at fixed grid size.

To check the bounds in `launch`, write $t=D/W\le1/2$. For the vacuum subtract an upper bound on $-\log(1-t)$, using 20 terms plus $2^{-20}/21$. For $k\ge2$,
$$
 k!a_k=D^k\left(1-2\sum_{b\ge1}\frac{(b-1)!\,k!}{(b+k)!}t^b\right),
 \qquad k!\partial_D a_k=D^{k-1}(k-2t).
$$
Expand the logarithm in the integral and integrate the monomials to get the first equality. Differentiating with $D\partial_D t=t(1-t)$ cancels all terms beyond the first power. Truncating the series in the first identity gives an upper bound. These formulas yield `v[k]`, an upper bound on $k![U^k]R$ at $T=0$. Thus the maximum of $(v[k]+kXv[k-1])/(\sqrt2)^k$ suffices for $3\le k\le11$. The numerators bound nonnegative sector values up to positive factors. The rational denominator base used in the code is strictly below $\sqrt2$.

Running the certificate from two absent sites gives
$$
 A_\infty\ge 0.415352508954>\sqrt2-1,\qquad
 \max_{3\le k\le11,\,j}\lim_{n\to\infty}\lambda_{kj}\le0.411869250858 .
$$
No interchange of a growing maximum and a limit is needed. There are finitely many possible initial masses. The convergence proof applies to each of them, and all pre-launch mixing probabilities in the table are fixed.

## All higher weights

As in Yu §6, before its first launch every branch is diagonal. The subsequent pass effect is bounded by the effect at that node. Pre-launch passes contribute only at weight one. Conditional on such a launch, its mass is at most 2, and the other $n-1$ masses sum to one. This includes first launches that occur after initially entering at rest. The permutation average of the diagonal bound in weight $k$ is $\kappa^k e_k(\text{masses})/\binom nk$. At fixed sum the elementary symmetric polynomials of the other masses are maximized when they are equal, by pairwise averaging. With $r_n=\kappa/(n-1)$ we get
$$
 \lambda_{kj}\le r_n^{k-1}\big(r_n+2k\kappa/n\big).
$$
The probabilities on vacuum of reaching a first launch sum to at most one. For $n\ge13$ the displayed bound decreases for $k\ge12$ since its ratio is at most $r_n(1+1/k)<1$. At $k=12$ its limit is $25/64$. This proves a strict margin for all high sectors simultaneously for sufficiently large $n$.

## Exact correction at weight two

The fourth elementary moment of the prepared protocol tends to zero. To cancel its finite-size residual, use two auxiliary tests whose moments have opposite signs uniformly away from zero. Divide the $n$ sites into four groups as equal in size as possible. In each group independently gamble one fresh site at a time to the desired mass or zero until first success. The desired masses in order are
$$
 x=c=1/4,\qquad d=e=3/8.
$$
Burn surplus sites and stop if any group failed. The probability of preparing all four masses tends to $\prod_{b\in(x,c,d,e)}(1-e^{-\sqrt2/(4b)})>0$, counting repetitions. Here the exponential uses Euler's number.

Launch $x$ fully and process $c,d,e$ in order. With $S_2=\sqrt x+c/\sqrt x$, $S_3=S_2+d/S_2$ and $S_4=S_3+e/S_3$, stopping on failure gives conditional fourth moment
$$
 Q_+=\frac{cde\sqrt x}{S_2 S_3 S_4}>0
$$
by multiplying the four coordinates and the telescoping success probability. In the second test, only upon failure at $c$, gamble $e$ up to $1+x$ or down to zero. On success launch $d$ and process the new mass $1+x$, otherwise stop. This is balanced because the first pair sums to zero and has $e_2=-x$. Acceptance on retry contributes $-x(1+x)$ times its probability, giving
$$
 Q_-=Q_+-\frac{cxde}{(x+c)(1+x+d)}<0 .
$$
Here $S_2=1$, $S_3=11/8$, $S_4=145/88$, so $S_3S_4>1+x+d$. A forced-one outcome never contributes to $[T^4]$.

Write $Q_n$ for the original residual. If nonzero, use the auxiliary test of opposite sign with probability $|Q_n|/(|Q_n|+|Q_{\rm aux,n}|)$, using its **unconditional** fourth moment. Otherwise no correction is needed. This is an exact finite-tree prescription. All these coefficients can be calculated from the specified trees. The mixing probability is $o(1)$ and each test is a positive contraction. The strict vacuum and high-sector inequalities therefore persist uniformly, including after this correction. The [exact criterion](sectors.md) now gives a finite protocol attaining $1-\beta_n$ for **every sufficiently large $n$**.

## Consequences for all sizes

In particular the optimal gap tends to $2-\sqrt2$. For any fixed $n\ge3$, choose $m$ large enough that the theorem applies to $nm$. Each laboratory can implement the isometry $|0\rangle\mapsto |0\rangle^{\otimes m}$, $|1\rangle\mapsto |W_m\rangle$ locally. The tensor product sends $W_n$ to $W_{nm}$ and sends its orthogonal complement into the orthogonal complement of $W_{nm}$. Simulating the larger test inside these laboratories is finite LOCC for the original parties. Its compressed pass effect has gap at least $1-\beta_{nm}>2-\sqrt2$. Thus the strict lower bound holds for every $n\ge3$. The [quantitative error estimate](threshold.md) shows that $nm\ge10^{14}$ suffices here. This compression alone gives no exact equality claim for smaller sizes.
