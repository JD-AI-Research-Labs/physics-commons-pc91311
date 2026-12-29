# Two-chunk policies with a paired local measurement

This construction uses the balanced leaf criterion and the permutation and phase averaging of Huai-Ming Yu, [#13275, sections 2–5](https://github.com/hmyuuu/OP/blob/0954b272282a5aa8e2ef44981d71edcdbc440c52/problems/pc-091311-w-state-locc-verification/proof.md). The first-launch bound below is from §6 there. Yu's numerical $n=12$ data include negative line steps of length one half. Here we derive a two-party rule for that choice and use newly generated policies. We give the local steps explicitly. All intervals are used only to certify the policy. Measurements use the indicated exact real numbers.

## Zero-sum nodes

Use $\kappa=\sqrt{n(n-1)/2}$ and $\delta=1/\kappa$. A finished party has a rank-one effect with amplitude ratio $\sqrt\kappa\,y$. At a node with sum of finished coordinates zero write $R=1+\sum y^2/2$. Active parties have diagonal effects with entries $(1,\kappa r c)$ up to positive scalar factors. Here $c$ is the listed mass, $r$ the common scale, and $R=r k$ with $k=1+\ell\Delta$. At the root $r=k=1$. During the next launch, coordinates are in units $\sqrt r$ until stated otherwise.

Local measurements split effects into positive weighted summands. In these units, use the coordinates $(b,d)$ of
$$
\begin{pmatrix}1&\sqrt{\kappa r}\,b\\ \sqrt{\kappa r}\,b&\kappa r d\end{pmatrix}.
$$
Any split preserving their two means is valid provided $d\ge b^2$ in every outcome. Conjugate the summands by the inverse square root of the current invertible local effect to obtain a POVM. Outcomes have their displayed weights on the vacuum input. Finishing means $d=b^2$. Burning mass $h$ decreases a fresh party's mass by $h$, with the additional effect $\kappa r h |1\rangle\langle1|$. On that branch measure the other fresh parties in Z and pass only if all give zero. Stopping at a zero-sum node means burning all remaining masses. The only possible pass effects then have exactly one forced $|1\rangle$ and the remaining coordinates sum to zero. On vacuum, burning follows the decreased-mass branch with certainty.

Each policy state is $(\ell,m,i,j)$, where $m$ masses equal $\delta$ and up to two chunks have indices $0\le i\le j$. Index zero is absent and $C_0=0$. For positive $a$ the mass is $C_a=\delta g^{a-1}$, with rational $g>1$. Start in $(0,n,0,0)$. Track the parties by their class and use any fixed order within an equal class. Sort indices again after each change. Each gzip-compressed text file contains two policy sections, each headed by `policy n Δ g label` (the last field is search metadata). Rows read `ℓ m i j actions`. Read the action string left to right with consecutive indices starting at $j$. A letter gives the action. An optional decimal integer immediately following the letter is its bit mask (default zero). A dot skips an index. Any unlisted state stops. For instance, `0 4 1 3 v.j5` specifies `v` at $(0,4,1,3)$ and `j` with mask five at $(0,4,1,5)$. The following actions are defined.

* `f` relabels a $\delta$ party as an index-one chunk if space is available. `b` burns a $\delta$ party.
* `I` or `J` burns chunk $i$ or $j$. `v` or `w` splits the corresponding chunk into index one higher with probability $1/g$ or mass zero otherwise.
* `d`, `i` or `j` selects a $\delta$ party, the first chunk or the second chunk for launch. Denote the selected mass by $x$. In the following, $m,i,j$ describe the **remaining** parties. For $D=k-C_i-C_j$ use $M=\lfloor D/\delta\rfloor$. Burn the surplus $m\delta-D$ so the remaining masses in order are
$$
D-M\delta,\quad \underbrace{\delta,\ldots,\delta}_{M},\quad C_i,\quad C_j,
$$
omitting absent chunks. The verifier requires $0<D-M\delta<\delta$ and $0\le M<m$. Launch $x$ by finishing it with coordinate $\sqrt x$ or $-\sqrt x$ equally likely. Reflect all subsequent coordinates in this block by the same sign. The formulas use the positive orientation.

## Continuing a launch

Let $S>0$ denote the sum of finished coordinates of this block alone. The elementary symmetric polynomial $e_2$ of the block equals the total mass removed from the ordered list by successful steps. At a node processing the list in order, use bit $a$ of the nonnegative integer mask for entry $a$, counting from zero at the least significant bit.

**Zero bit.** Finish mass $c$ with coordinate $c/S$ or $-S$, using the unique probabilities for zero mean. The second moment is $c$. The first outcome consumes the mass and increases $e_2$ by $c$. The second ends the block with total sum zero. If $q$ was $e_2$ just before this step, set
$$
 k'=k+S^2-q,\quad L=\lceil(k'-1)/\Delta\rceil,\quad \rho=k'/(1+L\Delta).
$$
Indeed the failed block has $e_2=q-S^2$ and increases $R$ by $r(S^2-q)$. Use the untouched suffix with all masses reduced by factor $\rho$ via burns of total mass $(1-\rho)$ times the sum of those suffix masses. Re-enter the policy at level $L$ with scale $r\rho$ and the suffix's counts and indices. The first, possibly fractional, party has already been processed. The verifier checks $L>\ell$ and $0<\rho<1$.

**One bit.** There must be a distinct last party of mass $f$ besides the current mass $c$. On the current party split to coordinate $c/S$ with probability $S^2/(S^2+2c)$ or to $b=-S/2$ otherwise. Both outcomes lie on the line $d=c+(c/S-S)b$, so the means are correct. The first finishes the party and continues with the remaining mask as usual. The second has $d=(c+S^2)/2>b^2$. It triggers the following paired measurement.

1. Put $h=(c+2f)/S$. Finish the last party with coordinate $y$ chosen from the roots of $Y^2-hY-f=0$ with zero mean. Its second moment is $f$. Denote the other root by $z$.
2. Finish the current party with coordinate $z$ with probability $(S/2+y)/(S+h)$ or $-S-y$ otherwise. Both roots exceed $-S/2$ since the quadratic there has value $S^2/4+c/2>0$ and its roots have opposite signs. Thus these are positive probabilities. The mean is $-S/2$. Its second moment is
$$
 (-S/2)(z-S-y)+z(S+y)=(S^2+c)/2,
$$
by $y+z=h$ and $yz=-f$. This is a valid local refinement.
3. On $z$, the pair increases $e_2$ by $S h-f=c+f$ and replaces $S$ by $S+h$. Both orders of the two roots give the same symmetric moments. Process the intervening parties using ordinary zero-bit steps only and stop on any failure, with no relaunch. On $-S-y$ the sum is zero, so stop immediately.

Exhausting the list successfully gives $e_2=k$ in block units. Combined with earlier zero-sum blocks, $e_2$ in original units is $1-R+rk=1$. Pass in this case. All other outcomes are determined by the burn and stop rules. In particular every reject has coordinate sum zero or at least two forced $|1\rangle$ factors and annihilates the target. The procedure is finite. Each level contains finitely many listed states. Relabelling consumes a $\delta$ party, a split either removes a chunk or increases its index, and a relaunch strictly increases the level. Every unlisted state stops.

## Moment check

Apply a uniform permutation and a uniform common phase from $n+1$ roots of unity. By Yu §4 evaluate the sector values using the pass polynomial in $v,u$ with one factor $1+vy+uy^2$ per finished coordinate, coefficient weights given by vacuum branch probabilities, and an additional factor $u h$ for a forced-one pass of burned mass $h$ in the current units. Opposite launch signs average to deletion of odd powers of $v$ at a block boundary. Rescaling after failure multiplies coefficients of $v^a u^b$ by $\rho^{a/2+b}$ in the next block. Thus the indicated state suffices for `replay`. Keeping weighted degree $a+2b\le10$ suffices for all sectors up through weight five, with the conversion $[s^p t^p]\,(s+t)^{2p}=\binom{2p}p$.

At higher weights, the pass effect below a first launch is bounded above by the diagonal effect present at that launch, including its branch weight. Before the first launch, burn passes have only one excitation. Hence on weight $k\ge6$ the normalized coefficient
$$
 \frac{[u^k]}{\binom nk}\ \mathbb{E}\left[\prod_{c\in\mathrm{first\ launch}} (1+\kappa c u)\right]
$$
bounds every sector after averaging, where the list includes the launched party. A branch without a first launch has contribution zero. These upper bounds use key $(k,-1)$ in the checker.

The checker computes dyadic interval enclosures by integer operations on endpoints in units $2^{-184}$. For the two policies $a,b$ put $x=\lambda^a_{22}-\lambda^a_{21}$ and $y=\lambda^b_{21}-\lambda^b_{22}$. Both are certified strictly positive. Use policy $a$ with probability $t=y/(x+y)$ and policy $b$ otherwise. This cancels the difference exactly. The mixed vacuum pass $A$ strictly exceeds $\beta=1/(1+\sqrt{2n/(n-1)})$ and exceeds every sector bound from weight three upwards. Yu's sum rule and mixing criterion therefore apply. Use the mixed policy with probability $\beta/A$ and the all-party Z test otherwise. This gives the separable upper bound as an attained finite LOCC gap.

The checker prints $n$, number of listed states in both policies, and lower bounds on the mixture weight $t$ of $a$, $A$, $A-\beta$ and the high-sector margin, with the last four fields multiplied by $10^8$ and rounded down.
