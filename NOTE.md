# Quantifying a necessary phase bias on selected Dirichlet zeros

**Research note, 14 December 2026.** This is an asymptotic conditional implication for a signed first-moment problem. No hypothesis on statistical independence of zeros is made. The analytic proof is written mathematics. The three final algebraic comparisons and the computational checks are identified below.

## 1. The target and the selection

Consider even $N\ge625001627654$, put $L=\log N$, and assume GRH for the primitive Dirichlet $L$-functions of conductors dividing this particular $N$. All asymptotic assertions are along such moduli. Use the probability average $\mathbb E$ on **all** odd Dirichlet characters modulo $N$, with mass $2/\varphi(N)$ per character. Write $\chi^*$ for the inducing primitive character of conductor $q$. On each row, $\gamma$ ranges over the ordinates of its nontrivial zeros with multiplicity. Let $m_\chi$ be the order at $1/2$ (zero if nonvanishing). Removed Euler factors cannot change this order, since their zeros have real part zero.

For $0<x<1$ set $S(x)=(1+\exp(1/x-1/(1-x)))^{-1}$, extended by $0$ on the left and $1$ on the right. Define

$$
\begin{aligned}
w(v)&=S(16v-6)S(10-16v),\\
g(y)&=e^{y/2}w(e^y),\qquad h=\int_{\mathbb R}g(y)\,dy,\\
r_a(\chi)&=\Re\sum_{n\ge1}\Lambda(n)\chi^*(n)n^{-1/2}a(\log n-L),\\
f&=\mathbf1_{\{q>64,\ m_\chi=1\}},\qquad s=\mathbb E f,\qquad U=sL.
\end{aligned}
$$

Here $\Lambda$ is the von Mangoldt function. In particular $r_g=N^{-1/2}\Re\sum_{n\le N}\Lambda(n)\chi^*(n)w(n/N)$, including the primitive values on nonunits modulo $N$. The selected rows are exactly the rows with the indicated conductor and a simple central zero. The [target inequality](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-alpoge-smooth-simple-central-rank-prime#roadmap) is

$$
h\,\mathbb E(f r_g)+h^2 s/2\ge -1/64. \tag{T}
$$

Call its strict violation failure. This note studies what such a failure would require.

## 2. A nonnegative spectral weight

Use $d=1/20$ and $c=-\log 2-1/100$. Put $a_{-j}=a_j$, with zero padding beyond index 12, and set

$$
1000(a_0,\ldots,a_{12})=(348,327,271,192,109,38,-10,-32,-30,-16,-2,10,16).
$$

Let $b_j=\sum_i a_i a_{i+j}$ and linearly interpolate these autocorrelations by

$$
b(y)=\sum_j b_j(1-|y/d-j|)_+,\qquad v(y)=b(y-c).
$$

Then $b$ is supported on $[-1.25,1.25]$. Write $\widehat b(t)=\int b(y)e^{ity}\,dy$ and $\operatorname{sinc}(x)=\sin(x)/x$, with value one at zero. Direct Fourier transformation of the tents gives

$$
\Phi(t)=\widehat b(t)
=d\,\operatorname{sinc}^2(dt/2)\left|\sum_j a_j e^{ijdt}\right|^2\ge0.
$$

Thus $(2\pi)^{-1}\int\Phi=b(0)=\lambda=0.587502$, and $\Phi(t)\le d(\sum_j|a_j|)^2=P=0.3011058$. The coefficient choices are fixed. The estimates require no claim of optimality.

## 3. Statement

For every sufficiently large admissible $N$, failure of (T) implies $U>0.058$. If in addition $U\le0.07$, both of the following strict inequalities hold.

$$
\mathcal C=
\frac{\mathbb E\!\left[f\sum_\gamma\Phi(\gamma)\cos((L+c)\gamma)\right]}{s\lambda L}
>0.77 .\tag{P1}
$$

Set $H_0=41(20+6\log(1+L))^2$ and let $J$ be the multiset of ordinates in $0.1<|\gamma|\le H_0$ on the row under consideration. Then

$$
\mathcal D=
\frac{\mathbb E\!\left[f
  \sum_{\substack{\gamma,\gamma'\in J\\|\gamma-\gamma'|>0.1}}
  \Phi(\gamma)\Phi(\gamma')\cos((L+c)(\gamma-\gamma'))\right]}
 {s(\lambda L)^2}
>0.55 .\tag{P2}
$$

The sum runs over ordered pairs on the **same** character. The three cutoffs at $0.1$ refer to actual height, without rescaling by $L$. The phase is the real part of $N^{i(\gamma-\gamma')}e^{ic(\gamma-\gamma')}$. The denominator is a reference mass scale. In particular $0.55$ is a lower bound on a normalized signed sum, with no interpretation as a fraction of pairs.

## 4. Approximation and the fixed-modulus moment

The [integer certificate](certificate.py) gives

$$
\begin{gathered}
0.26638<h<0.26641,\qquad 0.175<\int g^2<0.175721,\\
\int b^2=0.09806235405486\ldots,\qquad \int gv>0.12667436,\\
\tfrac12\int(g-v)^2<0.010218<0.01025.
\end{gathered}
$$

For each fixed real continuous piecewise smooth compactly supported $a$, the [fixed-modulus second moment](MOMENT.md) is

$$
\mathbb E r_a^2=\left(\tfrac12\int a^2+o(1)\right)L .
$$

In particular, for all sufficiently large $N$,

$$
\mathbb E r_{g-v}^2 < 0.01025 L . \tag{1}
$$

The residual is formed **before** squaring. The translated window can sample integers beyond $N$, so truncating that response at $N$ would change the argument.

## 5. Keeping the sign

We use the [Guinand–Weil formula for primitive characters, equation (2.1)](https://arxiv.org/pdf/2005.02393#page=3). For clarity, put $H^\vee(y)=(2\pi)^{-1}\int H(t)e^{-iyt}dt$. For an admissible even real test $H$ on an odd primitive row the formula takes the form

$$
\begin{aligned}
\sum_\gamma H(\gamma)
&= H^\vee(0)\log(q/\pi)
+\int_{\mathbb R}H(t)\Re\psi(3/4+it/2)\frac{dt}{2\pi}\\
&\quad-2\Re\sum_{n\ge2}\frac{\Lambda(n)\chi^*(n)}{\sqrt n}H^\vee(\log n),
\end{aligned}
$$

where $\psi$ is the logarithmic derivative of the gamma function. The primitive source is odd and nonprincipal. The tests below are entire with decay $O((1+|t|)^{-2})$ on each fixed horizontal strip, with the implicit constant allowed to depend on $N$ for the modulated test.

First take $H=\Phi$. Its inverse transform is $b$, so the prime sum has fixed finite support. The integral is bounded absolutely. Uniformly on all rows,

$$
\sum_\gamma \Phi(\gamma)=\lambda\log q+O(1)\le\lambda L+O(1). \tag{2}
$$

Next take $H(t)=\Phi(t)\cos((L+c)t)$. Its inverse transform is

$$
H^\vee(y)=\tfrac12 b(y-L-c)+\tfrac12 b(y+L+c).
$$

For large $L$, the origin is outside both supports, and only the first term contributes at positive $\log n$. The factor $1/2$ cancels the $2$ in the prime term. The gamma integral is uniformly $O(1)$ by absolute domination on the real line. Consequently

$$
-r_v=\sum_\gamma\Phi(\gamma)\cos((L+c)\gamma)+O(1). \tag{3}
$$

The even test avoids requiring any symmetry of the zeros of an individual complex character.

Failure implies $s>0$ and $x=-\mathbb E(f r_g)>1/(64h)+hs/2>0.05857$. By (1)–(3) and Cauchy–Schwarz,

$$
x\le\lambda U\mathcal C+\sqrt{0.01025\,U}+O(s)
\le\lambda U+\sqrt{0.01025\,U}+O(s).
$$

At $U\le0.058$ the last main term is below $0.05846$. At $U\le0.07$ and $\mathcal C\le0.77$ the first main term is also below $0.05846$. Both ranges give $s=O(1/L)$, so the fixed margins absorb the errors. This proves the lower bound for $U$ and (P1).

## 6. Removing the central strip and the near diagonal

For every fixed $A>0$, uniformly in $|x|\le A$ and the rows,

$$
\#\{\gamma:|\gamma-x|\le0.1\}\le(0.1/\pi+o(1))L.\tag{4}
$$

Here the **general**, possibly noneven form of (2.1) is used for translated interval majorants. Fix $\delta>0$ and convolve the interval enlarged by $\delta$ on each side with a nonnegative mass-one scaled sinc-squared kernel. Divide by its mass on $[-\delta,\delta]$. The resulting function majorizes the interval indicator and has compact Fourier support. Its mass approaches $0.2+2\delta$ as the kernel concentrates. For a fixed scale both prime terms are finite and uniformly bounded, and the gamma integral is bounded uniformly for $|x|\le A$. The conductor term is at most the mass times $L/(2\pi)$. First take a limsup in $N$, then concentrate the kernel and let $\delta$ decrease to zero. The same argument with a fixed kernel on any translated unit interval gives $O(L+\log(2+|x|))$ zeros from the gamma integral and conductor term.

Since $\Phi(t)\ll(1+t^2)^{-1}$, the weight outside $[-A,A]$ is $O((L+\log(2+A))/A)$ for $A\ge2$, by summing over unit intervals. In particular the normalized tail above $H_0$ is $o(1)$. Combining the compact bound (4) with the tail bound for centers outside a growing fixed compact set gives

$$
\sup_{\chi,x}\frac{\sum_{|\gamma-x|\le0.1}\Phi(\gamma)}{\lambda L}
\le D+o(1),\qquad
D=\frac{0.1P}{\pi\lambda}<0.01632 . \tag{5}
$$

Define $V_\chi=(\lambda L)^{-1}\sum_{\gamma\in J}\Phi(\gamma)e^{i(L+c)\gamma}$. Equations (P1) and (5) imply

$$
\Re\frac{\mathbb E(f V)}s\ge0.77-D-o(1).
$$

Jensen's inequality on the selected rows gives $\mathbb E(f|V|^2)/s\ge(0.77-D-o(1))^2$. Expand the square. For each first endpoint the mass of the near neighbors is bounded by (5). The normalized mass of the first endpoints is at most $1+O(1/L)$ by (2). Removing the entire strip $|\gamma-\gamma'|\le0.1$ thus costs at most $D+o(1)$. Hence

$$
\mathcal D\ge (0.77-D)^2-D-o(1)>0.55 .
$$

This includes multiplicities, and discards even pairs with different indices at the same ordinate.

## 7. What is checked

[certificate.py](certificate.py) partitions $[3/8,5/8]$ into 32,768 equal subintervals. All transition endpoints are mesh points. It bounds $S$ at the endpoints by repeated squaring with outward rounding, starting from $1-z\le e^{-z}\le(1+z)^{-1}$ for $z\ge0$. For $\log(2v)$ it uses the atanh expansion with argument of absolute value at most $1/7$. To integrate $gv$ in the original positive variable, the minimum of the linear interpolant on each logarithmic cell is taken over the two enclosing endpoints and every intervening knot. The sign of this minimum determines the direction for the remaining positive factors. The integral of $b^2$ is an exact sum of quadratic integrals. All assertions compare integers or fractions. Decimal output is for display.

[PhaseBounds.lean](PhaseBounds.lean) checks the algebra of three comparisons once their hypotheses are supplied. Its phase variable $c$ represents the product $U\mathcal C$ in the main-term comparison, independently of the shift denoted by $c$ in this note. The limiting error terms are handled by the strict margins above. The explicit formula, arithmetic moment, numerical integration, and the asymptotic theorem itself are outside this Lean file.

An upper bound contradicting either (P1) or (P2) on the **actual selected rows** would exclude failures in this range. We have not established that upper bound, covered $U>0.07$, or given an effective starting modulus for these conclusions. Nothing here proves the binary Goldbach conjecture.
