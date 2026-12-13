# 固定模数下的相位相干性定量估计

[英文研究稿](NOTE.md) · [同模数均方证明](MOMENT.md) · [常数核算](certificate.py) · [Lean 代数推论](PhaseBounds.lean)

本项目研究 Goldbach 路线中的[单重中心零点带符号一阶矩问题](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-alpoge-smooth-simple-central-rank-prime#roadmap)。假设对当前偶数 $N$ 的所有约数上的本原特征成立局部 GRH。对模 $N$ 全体奇特征取均值，令 $s$ 为本原导子大于 $64$ 且在 $1/2$ 恰有单重零点的比例，记 $U=s\log N$。

**结论是一组反例必要条件。** 对充分大的允许模数，若[目标不等式 (T)](NOTE.md#1-the-target-and-the-selection) 失败，则 $U>0.058$。若同时 $U\le0.07$，还要满足两个严格下界。

| 检验量 | 必须超过 |
|---|---:|
| 实际单重行上的带符号相位和 $\mathcal C$ | $0.77$ |
| 同一行内分离零点对的带符号和 $\mathcal D$ | $0.55$ |

第二项已经去掉中心附近的零点、间距不超过 $0.1$ 的整条对角带以及高尾。保留的相位是 $\cos((\log N+c)(\gamma-\gamma'))$，其中 $c=-\log 2-0.01$。这里 $0.55$ 衡量归一化带权和的大小，不能当作相干零点对占比。详见[精确定义](NOTE.md#3-statement)。

证明先用自相关窗构造非负频谱，逐行控制零点的加权总量。再对原窗与平移自相关窗之差使用同模数均方估计。过程中始终保留实际的单重选择指标。要排除这一范围的反例，还需在这些选中行上证明反方向的上界。文章没有解决 $U>0.07$ 的情形，没有给出渐近结论的有效起点，也没有证明网站原题或二元哥德巴赫猜想。

## 核查范围

运行 `python -I -B certificate.py` 可用标准库复核固定窗的有理上下界。运行 [Lean 复核命令](README.md#reproduce-the-checks) 可检查三个代数推论。解析数论部分为纸笔证明，尚未经独立同行评审。研究与整理使用了 OpenAI Codex。

另见[选择引理的方向版](https://github.com/phantasmdzj/directed-selection-lemma)。它有助于定位净差，本文的相位估计独立于这个组合结论。
