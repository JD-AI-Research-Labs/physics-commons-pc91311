# Tests at the separable bound

This section gives the normalization and the checks used in both constructions. The upper bound, balanced measurements, sector formula, sum rule and mixing criterion are due to Huai-Ming Yu. See the [proposal](https://github.com/hmyuuu/OP/blob/cbc13b03d4958652dfe936d3f12700e00d7151db/proposals/op-0061-w-state-locc-verification/proposal.md) and [#13275, §§2–6](https://github.com/hmyuuu/OP/blob/0954b272282a5aa8e2ef44981d71edcdbc440c52/problems/pc-091311-w-state-locc-verification/proof.md). We include derivations for clarity. Our uses of the criterion concern $n\ge13$.

## Local outcomes

Set $\kappa=\sqrt{\binom n2}$, $\delta=1/\kappa$, $s_n=n/\kappa$, $\beta_n=1/(1+s_n)$. Let $e_j$ denote the elementary symmetric polynomial of degree $j$. For a product vector with local factors $(1,\sqrt\kappa\,y_i)$, write $S=\sum y_i$ and $P=\sum |y_i|^2$. The inequality
$$
 |S|^2-P\le 2|e_2|\le 1+|e_2|^2
$$
follows by expanding $S^2$. The left side times $\kappa/(n-1)$ is its squared overlap with $W_n$ minus its mean squared overlap per dimension in the orthogonal part of weight one. The two squares on the right are the vacuum and symmetric weight-two overlaps. This homogeneous inequality extends to factors with a zero first entry by continuity. Summing over product terms of any separable pass effect fixing $W_n$, and bounding all orthogonal averages by its second eigenvalue, gives $1-\lambda_2\le s_n\lambda_2$. Here $2\kappa/(n-1)=s_n$. In particular no LOCC gap exceeds $1-\beta_n$.

Start every site with mass $\delta$, meaning its accumulated effect is $\mathrm{diag}(1,\kappa\delta)=I$. At any invertible current effect $E$, a decomposition $E=\sum E_j$ into positive effects is a local measurement. With accumulated Kraus operator $\sqrt E$, use operators $\sqrt{E_j}E^{-1/2}$. The scalar weights of branches normalized to local top-left entries one are probabilities on vacuum. We only need real effects in the unaveraged tree.

* A fresh site of mass $d$ can change to diagonal masses with mean $d$, or can finish with coordinates $y$ with mean zero and second moment $d$. Its finished vector has local entries $(1,\sqrt\kappa\, y)$. A site of mass zero is finished at zero.
* A burn of $h\le d$ leaves mass $d-h$ on the vacuum branch. The other outcome has local effect $\kappa h |1\rangle\langle1|$. Use burns only when the finished sites sum to zero and the rest are diagonal. On the latter outcome, measure all other fresh sites in Z and accept only all zeros. Stopping at such a node means measuring all fresh sites in Z, accepting exactly one excitation among them. This is equivalent to burning them all in turn.
* Ordinary pass leaves have $e_2(y)=1$. A pass leaf with one forced excitation has sum zero on the other sites. Reject leaves have either $\sum y_i=0$ or at least two forced excitations. These properties will follow from the explicit rules. Every reject annihilates $W_n$, so completeness gives perfect acceptance.

Average over a uniform permutation and a common phase $\mathrm{diag}(1,\zeta)$ at each site, with $\zeta$ uniform over the $(n+1)$st roots of unity. Both randomizations preserve the target projector and are local with shared randomness.

## Sector calculation

The phase average separates the excitation weights $k$. The permutation action on $k$-subsets has multiplicity-free components $[n-j,j]$ for $0\le j\le\min(k,n-k)$. One way to see the required scalar test is to use the incidence raising operator $L$ (add one unused element in all ways) and its adjoint $L^*$. On weight $b$ one has $[L^*,L]=(n-2b)I$. For each $j$ the nonzero vector consisting of $j$ disjoint normalized antisymmetric pairs and zeros elsewhere is killed by $L^*$. Raising it $k-j$ times gives, up to normalization, those pairs times the uniform Dicke vector on the other $n-2j$ sites. The commutator gives distinct eigenvalues $(k-j)(n-j-k+1)$ of $LL^*$ on these vectors. There are exactly $\min(k,n-k)+1$ orbits of ordered pairs of $k$-subsets, determined by intersection. Thus the commutant has that dimension and is spanned by powers of $LL^*$. Each indicated vector therefore samples one scalar $\lambda_{kj}$, and the list is exhaustive.

Form the pass polynomial $P(T,U)$ by summing
$$
 w\prod_i(1+Ty_i+Uy_i^2)
$$
over ordinary pass leaves with vacuum weight $w$. For a forced excitation replace its factor by $hU$, where $w$ is the vacuum weight just before the burn of mass $h$ and the remaining unfinished sites contribute factors one. In particular $A=P(0,0)$ is the vacuum pass probability. Put
$$
 G_{k,i}=\binom{2k-2i}{k-i}[T^{2k-2i}U^i]P.
$$
This records the sum of entries for ordered $k$-subsets with intersection size $i$, divided by $\kappa^k$. Each common site contributes a square and the singly occurring sites split equally between the two subsets. Hence with $l=k-j$,
$$
 \lambda_{kj}=\kappa^k\sum_i c_i G_{k,i},\qquad
 c_i=\frac{\sum_{a+q=i}(-1)^{j-a}\binom ja\binom lq\binom{n-2j-l}{l-q}}
 {\binom nk\binom ki\binom{n-k}{k-i}} .
$$
Use only feasible intersections and take out-of-range binomials as zero. Indeed $a$ counts agreeing choices in the antisymmetric pairs, $q$ counts common Dicke sites, and the denominator counts ordered pairs in the orbit. Normalization cancels the number of choices of the first subset in the sampling vector. In particular $c_k=1/\binom nk$. For fixed $k$ all $\kappa^k c_i$ stay bounded as $n$ grows, since each summand is $O(n^{a-j})$.

## Exact criterion

For the pass leaves above, $\lambda_{00}=\lambda_{20}=A$, $\lambda_{10}=1$, and $\lambda_{11}=1-s_n A$. In fact the upper-bound inequalities are equalities leaf by leaf, including on the forced-one leaves. The same relation for the last two sectors also follows from the sector formula.

If $[T^4]P=0$, then $\lambda_{21}=\lambda_{22}=\lambda_{20}$. To check this, work before phase averaging. Completeness between vacuum and each four-site subset gives opposite sums of weighted $e_4$ on pass and reject. Forced excitations do not contribute. For an ordinary reject with $z_i=\sqrt\kappa\,y_i$, $p_j=\sum_i z_i^j$, the sector formula with $p_1=0$ gives, per unit weight,
$$
 \lambda_{20}=\frac{p_2^2}{2n(n-1)},\quad
 \lambda_{21}=\frac{np_4-p_2^2}{n(n-1)(n-2)},\quad
 \lambda_{22}=\frac{(n^2-3n+3)p_2^2-n(n-1)p_4}{n(n-1)(n-2)(n-3)}.
$$
These satisfy $(n-1)\lambda_{21}+(n-3)\lambda_{22}=2(n-2)\lambda_{20}$ and $\lambda_{21}-\lambda_{20}=-4e_4(z)/((n-1)(n-2))$ by Newton's identities. A reject with two forced excitations contributes equally in all three sectors after permutation averaging, and more than two gives zero. The sum rule also holds for the identity and hence for the pass effect. This proves the claim. Alternatively it suffices to equalize $\lambda_{21}$ and $\lambda_{22}$ directly.

Finally if $A\ge\beta_n$, the weight-two values agree, and all scalars for $k\ge3$ are at most $A$, use this protocol with probability $\beta_n/A$. Otherwise use the Z test that accepts exactly one excitation. The Z test has eigenvalue one on weight one and zero elsewhere. Now every orthogonal sector has value at most $\beta_n$, with equality on vacuum. This realizes the separable optimum with a finite LOCC test.
