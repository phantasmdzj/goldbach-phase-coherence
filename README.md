# Quantifying phase coherence at a fixed modulus

[中文摘要](README.zh-CN.md) · [Statement and proof](NOTE.md) · [Arithmetic second moment](MOMENT.md) · [Exact coefficient check](certificate.py)

**What would a counterexample have to look like?** This research note studies the [signed first moment on simple central zeros](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-alpoge-smooth-simple-central-rank-prime#roadmap) in a proposed approach to Goldbach. The result is a set of necessary conditions for failure of that auxiliary inequality, conditional on the local GRH hypothesis specified below. Both the target inequality and binary Goldbach remain open here.

## Result at a glance

Let $N$ be even. Assume GRH for each primitive Dirichlet character of conductor dividing $N$. Average over all odd characters modulo that single $N$. Let $s$ be the proportion with conductor above $64$ and **exactly a simple zero** at $1/2$. Put $U=s\log N$.

For every sufficiently large admissible modulus, failure of the [target (T)](NOTE.md#1-the-target-and-the-selection) forces $U>0.058$. If $U\le0.07$, failure also requires both of the following.

| Test on the selected rows | Necessary value |
|---|---:|
| Normalized signed phase sum $\mathcal C$ | $>0.77$ |
| Normalized signed sum over separated zero pairs $\mathcal D$ | $>0.55$ |

Each pair comes from the **same character**. We remove zeros within height $0.1$ of the center and pairs at distance at most $0.1$, counting multiplicities. The remaining cosine carries the phase

$$
\Re\big(N^{i(\gamma-\gamma')}e^{ic(\gamma-\gamma')}\big),
\qquad c=-\log 2-0.01.
$$

The [precise normalizations and height cutoff](NOTE.md#3-statement) matter. For example, $0.55$ bounds a signed, weighted sum. It is not the percentage of coherent pairs.

The argument approximates the original logarithmic window by a translate of an autocorrelation. Its nonnegative Fourier transform gives a per-character mass bound. The [fixed-modulus second moment](MOMENT.md) controls the remaining error after subtraction. This preserves the actual selection and does not require independent zero phases.

## Reproduce the checks

The Python certificate uses integers and rational bounds. It needs Python 3.10 or later and no third-party modules. It uses no data about individual zeros.

```sh
python -I -B certificate.py
```

Expected values include $\lambda=0.587502$, a residual upper bound of approximately $0.01021721$, and a limiting pair lower bound above $0.5517$ under the hypotheses of the note. All comparisons use exact integer or rational arithmetic.

To check the three algebraic implications in [PhaseBounds.lean](PhaseBounds.lean), install [Lean and Lake](https://lean-lang.org/install/) and run the following from this directory.

```sh
lake exe cache get
lake build
lake env leanchecker -v PhaseBounds
```

Lean 4.36.0 and mathlib are pinned. The three declarations depend on `propext`, `Classical.choice` and `Quot.sound`. Their analytic inputs are hypotheses. The explicit formula, sieve argument, limiting estimates and original target are **outside** the formalization. No effective starting modulus for the phase bounds is claimed.

## Research status and sources

This note was prepared with OpenAI Codex and has not undergone independent peer review. The public problem is identified by `L-goldbach-alpoge-smooth-simple-central-rank-prime`. Its [statement endpoint](https://www.goldbach.tech/api/task?lemma=L-goldbach-alpoge-smooth-simple-central-rank-prime) supplied the target. The note uses [Guinand–Weil for primitive characters, equation (2.1)](https://arxiv.org/pdf/2005.02393#page=3).

The related [directed selection project](https://github.com/phantasmdzj/directed-selection-lemma) addresses how to locate a coordinate witnessing a net change. The phase estimates here are independent of that selection result.
