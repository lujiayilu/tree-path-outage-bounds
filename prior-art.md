# 查新与逐定理复核

复核日期为 2026-12-02。问题要求对树上所有顶点对采用同一联合分布，各边只给定一维边际。先检索候选判据，再对成稿中的误差公式和等价的相邻存活事件交集问题补查。

| 结果 | 判定与依据 |
|---|---|
| 定理 1，共同边际下的完全分类 | 本项目已有笔记 Ten Math Studies，trees/trees.tex 的 P06 已给出同一判据与证明。本文重述。单路径上界是并集界。 |
| 推论 2，分支树的误差下界 | 在直径受限的分支子树上平均两两交集得到下界，并在恰有 k 条边的星形达到。相对 P06 增加了任意分支树的定量结论。有限检索中未找到该完整命题。 |
| 定理 3，非均匀边际局部公式 | 相邻两边的失效概率之和均至少为一时，最坏路径差值可在两边路径中取得。利用树上的标准边际拼接得到各顶点局部最优值的最大值。整条命题为候选贡献，拼接本身是已有工具。零误差判据是该公式的直接推论。 |
| 推论 4，等边际闭式 | 星形公式已见 P06，相邻整数计数构造是已有方法。高概率区间相同公式适用于每一棵最大度相同的树，是定理 3 和星形公式的直接推论。四分支数值为代入结果。 |

**原始来源**

- Padmanabhan 与 Natarajan 研究指定树上二元边际后，伯努利总和超过阈值的概率界。树在该问题中描述已知边际的结构。[作者稿](https://arxiv.org/abs/1910.06321)
- 固定两终端的相关边失效最优界是已研究问题。该问题允许给定边对的运行概率信息。[出版社原文](https://doi.org/10.1016/S0166-218X(99)00116-X)
- Wainwright 与 Jordan 的结点树表述说明相容的局部边际如何拼接为全局联合分布。[原文](https://doi.org/10.1561/2200000001)
- Fontana 与 Semeraro 研究给定边际下伯努利总和的凸序下界，覆盖星形计算使用的计数极值原理。[作者稿](https://arxiv.org/abs/2205.12744)

**检索范围**

对公开网页索引、arXiv 作者稿、期刊原始条目和本地 P06 进行了对照。检索覆盖 simultaneous sharpness、Boole bounds、all paths、dependent edge failures、two-terminal network reliability、extremal Bernoulli sums、star marginals 和 junction tree marginal polytope 等问题与工具表述。

GitHub 的 repository search 与 code search 各运行两条查询，分别为 `"edge failures" "Frechet" "all paths"` 和 `"outage" "star marginals" "path reliability"`。四次查询返回计数均为零。英文词组和索引覆盖有限，亦不能排除未公开工作、不同术语或一般理论已隐含相同结论。未穷尽 MathSciNet 或 zbMATH。查新结论仅及于上述范围。
