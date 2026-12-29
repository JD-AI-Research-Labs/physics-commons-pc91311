# Verifying W states at the separable limit

Partial solution to [Physics Commons PC-91311](https://openrsi.foundation/openrsi-physics/commons/p/PC-091311/). The parties use finite-round local operations and classical communication (LOCC) on one copy with perfect completeness. The gap is one minus the largest eigenvalue of the pass effect on the orthogonal complement of the target.

**Result.** Write $s_n=\sqrt{2n/(n-1)}$. We obtain
$$
 \nu_{\rm LOCC}(n)=\frac{s_n}{1+s_n}\quad
 \text{for }13\le n\le42\text{ and for every } n\ge10^{14}.
$$
The value is attained in both ranges. In particular
$$
 \lim_{n\to\infty}\nu_{\rm LOCC}(n)=2-\sqrt2,\qquad
 \nu_{\rm LOCC}(n)>2-\sqrt2\quad\text{for each }n\ge3 .
$$

[Huai-Ming Yu's earlier result](https://github.com/OpenRSI-Foundation/physics-commons/issues/13275) gives equality for 3 through 12, a uniform lower bound of 0.555, and the balanced-measurement framework. Together the exact ranges now cover 3 through 42 and all sufficiently large sizes. **Whether equality holds throughout the intervening range remains open here.** The explicit cutoff is deliberately conservative.

## How the proof works

1. [Criterion](sectors.md). Permutation and phase averaging reduce the spectral test to one scalar per symmetry sector. At weight two only one fourth elementary moment needs to vanish.
2. [Large systems](large.md). After a failed measurement one distinguished site can change its mass, allowing the other sites to start another round. Two generating functions track all pass moments of this procedure. In the limit each fixed weight from three onward is scalar. A finite table prepares suitable initial masses, and a small auxiliary mixture cancels the fourth moment exactly. The last section gives the lower bound for every size by splitting each qubit into virtual qubits within its own laboratory.
3. [Size estimate](threshold.md). Pairing the two orientations of a measurement sequence cancels the largest local error after weighting by its prefix. This gives an explicit sufficient size for the theorem.
4. [Finite systems](finite.md). A paired local measurement and two adaptive policies per size achieve equality directly. Integer intervals enclose the sector values, and the mixing probability is defined by the exact values.

## Reproduction

Use an unmodified Python 3.11 standard library with assertions enabled. From the repository root run

~~~sh
python3.11 -IB lottery.py
python3.11 -IBu certify.py
python3.11 -IB controls.py
~~~

The [lottery certificate](lottery.py) prints four integers. In order they are a lower bound for the limiting vacuum value, an upper bound for limiting weights 3–11, a separate diagonal bound for weights 5–11 before its finite normalization factor, and their common denominator.

~~~text
415352508954 411869250858 366748284316 1000000000000
~~~

The [finite checker](certify.py) reads all 30 gzip-compressed ASCII files in the policies directory, each containing two measurement policies. For a short check pass a single file as argument, for example

~~~sh
python3.11 -IB certify.py policies/13.txt.gz
~~~

The full run visits 4,581,414 listed states. Its smallest certified excess of vacuum pass over the target is at least 0.00010999, and its smallest margin over weights three and higher is at least 0.00156314. The [negative controls](controls.py) exercise nine invalid inputs. These programs certify finite inequalities. The local measurement identities, limiting argument and error estimates require mathematical review.

See the [work record](log.md) for sources, scope, AI use and limitations, and the [license](LICENSE.md) for reuse.
