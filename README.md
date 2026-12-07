# On the maximum Sombor coindex of a 2-tree

Du, You, Liu and Huang conjectured that the square of a path maximizes the Sombor coindex among 2-trees of a given order [1, Conjecture 3.1]. For every $n\geq 19$, moving one edge of the $n$-vertex squared path increases its coindex. We also show that the maximum is asymptotic to $(2+\sqrt 2)n^2$, whereas the coindex of the squared path is asymptotic to $2\sqrt 2\,n^2$.

A 2-tree is obtained from a single edge by repeatedly joining a new vertex to both ends of an existing edge. Write $d(u)$ for the degree of $u$ in $G$. Its Sombor coindex is

$$
C(G)=\sum_{\{u,v\}\notin E(G)}\sqrt{d(u)^2+d(v)^2},
$$

where the sum is over unordered pairs of distinct nonadjacent vertices. Reading [Figures 3 and 4](https://www.aimspress.com/aimspress-data/math/2023/8/PDF/math-08-08-967.pdf#page=11) in zigzag order gives the same description for even and odd $n$: the proposed graph is $H_n=P_n^2$, with $i$ and $j$ adjacent precisely when $1\leq |i-j|\leq 2$. The comparison below is with the graphs themselves. It does not address the separate claim about the minimum Sombor *index*.

## A one-edge counterexample

Delete the edge $\{1,2\}$ of $H_n$ and add $\{1,4\}$; call the result $G_n$. Both graphs have the same squared path on vertices $2,\ldots,n$. To complete $H_n$, attach vertex 1 to edge $\{2,3\}$; to complete $G_n$, attach it to $\{3,4\}$. In particular, $G_n$ is a 2-tree.

Let $D_n=C(G_n)-C(H_n)$. Only the degrees of vertices 2 and 4 change, from 3 to 2 and from 4 to 5, respectively. Vertex 2 retains its nonneighbors $5,\ldots,n$ and gains vertex 1. Vertex 4 retains its nonneighbors $7,\ldots,n$ and loses vertex 1. For $n\geq 9$, the first retained set contains $n-6$ vertices of degree 4, the second $n-8$; both also contain the last two vertices, of degrees 3 and 2. Summing the changes gives

$$
\begin{aligned}
D_n &= (n-8)c+\sqrt 2+\sqrt{29}+\sqrt{34}-15,\\
c &= 2\sqrt 5+\sqrt{41}-5-4\sqrt 2.
\end{aligned}
$$

At $n=19$ this gives

$$
D_{19}=22\sqrt 5+11\sqrt{41}+\sqrt{29}+\sqrt{34}-43\sqrt 2-70.
$$

Bounding each square root between consecutive millionths by integer squaring gives $32751<10^6 D_{19}<32829$. To see that the gain persists, put $f(x)=\sqrt{x^2+16}$. Then $c=[f(5)-f(4)]-[f(3)-f(2)]>0$ by strict convexity. Thus $C(G_n)>C(H_n)$ for every $n\geq 19$.

A different 18-vertex 2-tree exceeds $H_{18}$ in coindex by more than $0.2459$. Its attachment edges are listed in [verify.py](verify.py). We do not determine the least counterexample order.

## The asymptotic maximum

Let $M_n$ be the largest coindex of an $n$-vertex 2-tree. For $x,y\geq 2$, the function $x+y-\sqrt{x^2+y^2}$ increases in each coordinate, so its minimum is $4-2\sqrt 2$. This is the degree inequality underlying the general coindex bound in [2]. For $n\geq 3$ a 2-tree has minimum degree at least 2 and degree sum $4n-6$. Enlarging the sum to all unordered pairs gives

$$
M_n\leq (n-1)(4n-6)-(4-2\sqrt 2)\binom n2
       =(n-1)\bigl((2+\sqrt 2)n-6\bigr).
$$

For a lower bound, take an even $m\sim\sqrt n$ and start with $P_m^2$. Distribute $r=n-m$ new vertices as evenly as possible among the edges $\{1,2\},\{3,4\},\ldots,\{m-1,m\}$, joining each vertex to the ends of its assigned edge. The original vertices have total degree $4m-6+2r$ and maximum degree at most $\Delta=4+\lceil 2r/m\rceil$.

The new vertices are pairwise nonadjacent and contribute $\sqrt 2\,r(r-1)$ among themselves. For each new vertex, all but two original vertices are nonneighbors. Their degrees sum to at least $4m-6+2r-2\Delta$, and the weight of each such pair is at least the degree of its original vertex. It follows that

$$
M_n\geq \sqrt 2\,r(r-1)+r(4m-6+2r-2\Delta)
       =(2+\sqrt 2)n^2-O(n^{3/2}).
$$

Together the bounds give $M_n/n^2\to 2+\sqrt 2$. In $P_n^2$, all but $O(n)$ pairs are nonedges between vertices of degree 4, so $C(P_n^2)/n^2\to 2\sqrt 2$. This determines the leading term, not the maximizing graph at each order.

For a numerical example requiring no computation beyond counting pairs, take $m=8$ and put 100 new vertices on each of the four edges. The 400 new vertices contribute $159600\sqrt 2$ among themselves. Another $400\cdot6$ nonedges join a new vertex to an original vertex of degree at least 102, contributing at least $244800$ more. In contrast, $H_{408}$ has 82215 nonedges, each of weight at most $4\sqrt 2$. The gain is at least $244800-169260\sqrt 2>3000$, since $\sqrt 2<10/7$.

## Verification

Run `python3 verify.py` (Python 3.8 or later; no dependencies). It constructs the 18-, 19- and 408-vertex examples from their attachment edges, enumerates the nonedges and bounds each difference using integer square roots.

## References

1. Z. Du, L. You, H. Liu and Y. Huang, [The Sombor index and coindex of two-trees](https://doi.org/10.3934/math.2023967), *AIMS Mathematics* 8 (2023), 18982–18994.
2. C. Phanjoubam, S. M. Mawiong and A. M. Buhphang, [On Sombor coindex of graphs](https://doi.org/10.22049/CCO.2022.27751.1343), *Communications in Combinatorics and Optimization* 8 (2023), 513–529.
