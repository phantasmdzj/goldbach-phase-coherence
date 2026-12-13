# A second moment at one modulus

This appendix supplies the arithmetic input to the [phase test](NOTE.md). Let $N>2$ be even, $L=\log N$, and let $\mathbb E$ average over all odd characters modulo $N$, with weight $2/\varphi(N)$. Write $\chi^*$ for the inducing primitive character. For a fixed, real, continuous, piecewise smooth function $a$ supported on a compact interval, define

$$
r_a(\chi)=\Re\sum_{n\ge1}\frac{\Lambda(n)}{\sqrt n}\chi^*(n)a(\log n-L).
$$

As $N$ tends to infinity through even integers,

$$
\mathbb E r_a^2=\left(\frac12\int_{\mathbb R} a(y)^2\,dy+o(1)\right)L.
\tag{M}
$$

The modulus is fixed inside each average. The error may depend on $a$. We use the prime number theorem, elementary character orthogonality and an upper-bound sieve. This step does not require GRH.

## 1. Orthogonality and the diagonal

Choose fixed $0<c_1<c_2$ so that only $n\in[c_1N,c_2N]$ contribute. Start with the character modulo $N$ itself in place of $\chi^*$. For units $x,y$ modulo $N$, orthogonality gives

$$
2\mathbb E\Re\chi(x)\Re\chi(y)
=[x\equiv y]-[x\equiv-y]+[xy\equiv1]-[xy\equiv-1],
$$

where brackets denote indicators modulo $N$. Nonunits contribute zero. The ordinary equality $x=y$ in the first term gives

$$
\frac12\sum_{(n,N)=1}\frac{\Lambda(n)^2}{n} a(\log(n/N))^2
=\left(\frac12\int a(y)^2\,dy+o(1)\right)L
$$

by the prime number theorem and partial summation, with $dy=dn/n$. Removing primes dividing $N$ costs $O(L^2/N)$ since $\sum_{p\mid N}\log p\le L$. Prime powers with exponent at least two give $O(\sqrt N L)$ possible coordinates. In any of the four congruences, fixing one unit leaves $O_{c_1,c_2}(1)$ choices for the other. With weights $O(L^2/N)$ per pair, all terms involving such powers are negligible.

It suffices to count $o(N/L)$ prime pairs on each remaining locus

$$
x\pm y=jN\quad (j\ne0),\qquad xy\equiv \pm1\pmod N.
$$

The integers $j$ are bounded in terms of $c_2$. We count pairs on the modular hyperbolas even when $x=y$. No assumption about cancellation between the four signs is needed.

## 2. A uniform rectangle estimate

Write $e_N(v)=\exp(2\pi i v/N)$ and $K(r,s)=\sum_{x\bmod N}^{*} e_N(rx+s/x)$ over units. Orthogonality in $r,s$ gives

$$
\sum_{r,s\bmod N}|K(r,s)|^4=N^2 E,
$$

where $E$ counts quadruples of units with equal sums and equal sums of inverses modulo $N$. For fixed common sum $b$, write the two pairs as $(x,b-x)$ and $(u,b-u)$. The inverse condition implies

$$
b(u-x)(b-u-x)\equiv0\pmod N.
$$

The map from $(x,u)$ to the two factors after $b$ has fibers of size at most two. Put $m=N/\gcd(b,N)$. There are at most $N^2\tau(m)/m$ pairs $(v,w)$ modulo $N$ with $m\mid vw$, by grouping $v$ according to $\gcd(v,m)$. Since $\sum_{b\bmod N}\gcd(b,N)\le N\tau(N)$, we obtain $E\le2N^2\tau(N)^2$.

The sum $K(r,s)$ is constant on the orbit $(tr,t^{-1}s)$ for units $t$. For $g=\gcd(r,s,N)$ the stabilizer is exactly $t\equiv1\bmod N/g$ and the orbit has size $\varphi(N/g)$. The fourth moment and the elementary divisor estimates give, away from the zero frequency pair,

$$
|K(r,s)|\le N^{3/4+o(1)}g^{1/4}.
$$

The same bound holds for the inverse multiplied by any unit, by a change of frequency. Normalized Fourier coefficients of an interval of at most $N$ consecutive integers have absolute value at most $1$ at zero and $O(1/|r|)$ at nonzero least absolute residues. Moreover

$$
\sum_{1\le r\le N/2}\frac{\gcd(r,N)^{1/4}}{r}
\ll \log(2N)\sum_{d\mid N}d^{-3/4}=N^{o(1)}.
$$

Fourier inversion, assigning the gcd weight to any nonzero frequency, thus gives the following for intervals $I,J$ of length at most $N$ and any unit $c$.

$$
\#\{(x,y)\in I\times J:xy\equiv c\pmod N\}
=\frac{\varphi(N)|I||J|}{N^2}+O(N^{3/4+o(1)}).
$$

Here $|I|,|J|$ count integers. In particular, in a full $N$ by $N$ box, additionally requiring $\alpha\mid x$ and $\beta\mid y$, with $\gcd(\alpha\beta,N)=1$, gives main term $\varphi(N)/(\alpha\beta)$ with the same error. Divide out $\alpha,\beta$, use the rectangle estimate with the new unit, and absorb the rounding of interval lengths.

## 3. Sieving both coordinates

Put $z=\exp(L^{3/4})$. Exclude from the sieving set the primes dividing $N$ or any of the finitely many nonzero $j$ in §1. For large $N$, every prime in our coordinate intervals exceeds $z$.

On a line, the event $p\mid xy$ excludes two distinct residues for $x\bmod p$. In the interval of admissible $x$ the count for an intersection indexed by squarefree $d$ has main density $\prod_{p\mid d}(2/p)$ and error $O(2^{\omega(d)})$.

For a hyperbola cover the coordinate region by a bounded number of full $N$ by $N$ boxes. In each, the unsieved count is $\varphi(N)$. Expand every event $p\mid xy$ as the indicator for $p\mid x$ plus that for $p\mid y$ minus that for both. Section 2 gives main density

$$
\prod_{p\mid d}(2/p-1/p^2)
$$

and error $O(3^{\omega(d)}N^{3/4+o(1)})$ per box, uniformly in the intersection.

Apply the upper Bonferroni inequality through the even order $R=2\lceil100\log L\rceil$. At most $(R+1)z^R=N^{o(1)}$ intersections occur. All accumulated counting errors are $O(N^{3/4+o(1)})$. If $\delta_p$ are the local densities, then $\sum\delta_p\le6\log L$ for all sufficiently large $N$, since

$$
\sum_{p\le z}1/p\le e\log\zeta(1+1/\log z)\le e\log(1+\log z).
$$

The absolute tail of the product expansion is bounded by $\sum_{r>R}(6\log L)^r/r!=O(L^{-5})$. Each retained factor $1-\delta_p$ is at most $(1-1/p)^2$. The product over all primes up to $z$ of $(1-1/p)^{-1}$ dominates the harmonic sum up to $z$. Restoring the omitted primes costs at most a fixed constant times $(N/\varphi(N))^2=(\log L)^{O(1)}$. For the last estimate, split the prime divisors at $L$, apply the displayed reciprocal-prime bound below $L$ and use at most $L/\log L$ divisors above $L$. Thus the product of surviving densities is

$$
\ll(\log L)^{O(1)}(\log z)^{-2}=o(1/L).
$$

This proves the required pair counts. Their weighted contribution is $o(L)$.

## 4. Restoring the primitive character

For every $p\mid N$ only a bounded number of powers of $p$ lie in $[c_1N,c_2N]$, uniformly in $p,N$. Hence replacing the character modulo $N$ by its primitive source changes each response by $O_a(L/\sqrt N)$. Applying Cauchy–Schwarz to the cross term gives (M). In particular a window extending beyond $N$ must be kept at its full support in this proof.
