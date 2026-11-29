本次 v2 重扫检出 64 条命中，合并为 16 处片段：C 类 1 处，B 类 3 处，A 类 12 处。唯一 C 类片段位于 `overleaf/sections/Introduction.tex`，对应来源为 `arXiv:2609.17973`。

## 需要重写的句子

1. **`overleaf/sections/Introduction.tex:L380-L381`（`S3`）**
   - **手稿原句**：`\paragraph{Notation.} We use \(\langle\cdot,\cdot\rangle\) and \(\|\cdot\|\) for the Euclidean inner product and norm; for a matrix, \(\|\cdot\|\) denotes the spectral norm.`
   - **来源及位置**：*Matching Multi-Loop Complexities with a Single Loop: Optimal Optimization Stationarity and Best-Known Game Stationarity in Nonconvex--Concave Minimax Optimization* / *A Single-Loop Method with Optimal Leading-Order Oracle Complexity for Optimization and Game Stationarity in Nonconvex--Concave Minimax Optimization*（Zhang, Xu, So, `arXiv:2609.17973` v1 与 v2：`2609.17973v1.txt:L63`、`06_Q5PB2RX5_ZC3IJ5EA.txt:L173`、`arxiv-2609.17973/v1/c.txt:L139`、`v1/paper.txt:L173`、`v2/c.txt:L243`、`v2/paper.txt:L284`，`literature`）
   - **来源原句**：`Notation. We use ⟨·, ·⟩ and ∥·∥ for the Euclidean inner product and norm, respectively, with ∥(x, y)∥^2 = ∥x∥^2 + ∥y∥^2 on product spaces. For matrices, ∥·∥ denotes the spectral norm.`
   - **重合性质**：结构与措辞同时重合。整句两个分句均沿用单一来源 `arXiv:2609.17973`，前半句 11 词逐字重合，后半句仅将复数 `For matrices` 换为单数 `for a matrix` 并用分号合并。
   - **重写思路**：围绕数学符号对象重组语序，先统一交代范数符号 $\|\cdot\|$ 在矩阵与向量上的含义，再交代内积符号 $\langle\cdot,\cdot\rangle$ ，消除主语 `We use ...` 及分号并列结构，同时保留行末 `For` 以原位替换第 380 至 381 行（重写文件已写入 `rewrites/round2/S3.tex`）。

```latex
\paragraph{Notation.} Throughout the paper, \(\|\cdot\|\) denotes the spectral norm of a
matrix and the Euclidean norm of a vector, and \(\langle\cdot,\cdot\rangle\) stands for the Euclidean inner product. For
```

## 短语级重合

- `overleaf/main.tex:L100`（`S2`）｜重合短语："remains largely unexplored. To address this gap, we"（8 词，跨句过渡短语与句首 `Although` 取自作者前期论文摘要，前后两句的主体数学内容均属于本文固定罚参数 LRALM；该片段位于摘要，arXiv 列表页会公开展示全文）｜来源：*MoSSP: A Momentum-Based Single-Loop Stochastic Penalty Method for Nonconvex Constrained DC-Regularized Optimization*（`main_icml.tex:L71`，`MOSSP`）
- `overleaf/sections/Acceleration.tex:L963-L965`（`S11`）｜重合短语："from ... to ... and dividing by ..., together with ... and ..., yields"（9 词，行内公式去除后连续重合，属作者前期论文附录的 telescoping 求和平均句式，句首引理对象与后续推导均属于 Fast LRALM）｜来源：*DualHash: Stochastic Primal-Dual Algorithms for W-Type Regularized Deep Hashing*（`appendix_proofs.tex:L906`，`DualHash`）
- `overleaf/sections/Conclusion.tex:L17-L18`（`S12`）｜重合短语："An interesting direction for future research is to"（8 词，句首短语取自文献结论段，后半句所提两个开放问题属于本文）｜来源：*Smoothing Meets Perturbation: Unified and Tight Analysis for Nonconvex-Concave Minimax Optimization*（Li et al., `arXiv:2602.14185v2`，`07_8MZKMW3B_ND299347.txt:L2163`，`literature`）

## 扫描口径

- **扫描规则**：`scan_v2.py` 展开自定义宏与 front matter，剥离 LaTeX 命令与行内公式且不因行内公式打断词串，以 8 词滑动窗口检索最大重合片段，v2 共覆盖手稿正文词的 97.18%（9505/9781 词）。
- **对照文献库**：共 87 个参考文件（领域文献 `literature` 62 个，含补充提取的 4 份 PDF 文本；作者前期论文 `MOSSP` 12 个、`DualHash` 13 个），对照扫描 `overleaf/` 下全部 11 个稿件 `.tex` 文件，无读取或解析错误。
- **保留不变的 A 类片段（共 12 处，对应 55 条命中）**：
  - `overleaf/main.tex:L136-L148`（`S1`，9 条命中）：四位作者的姓名、单位与邮箱元数据，与合作者既有论文及 `MOSSP` 相同，统一归为 `author metadata` 保留不变。
  - 其余 11 处（46 条命中）均为领域标准模板或通用证明短语：强凸强凹曲率模板 2 处（`Preliminaries.tex:L212-L213` `S4`、`ValueFunctions.tex:L329-L330` `S13`，共 24 条命中，独立出现于 6 篇文献）；常数存在量词模板 3 处（`LRALMFamily.tex:L313-L314` `S5`、`L341-L342` `S6`、`L533-L534` `S7`，共 12 条命中）；Cauchy--Schwarz 推导短语 1 处（`Acceleration.tex:L313-L314` `S8`，5 条命中，独立出现于 4 篇文献）；假设引用模板 2 处（`Acceleration.tex:L673-L677` `S9`、`L941-L942` `S10`，共 2 条命中）；极小极大上下确界表述 2 处（`LowerBoundConstructions.tex:L1198-L1200` `S15`、`L1235-L1237` `S16`，共 2 条命中）；代数位置短语 1 处（`ValueFunctions.tex:L341` `S14`，1 条命中）。

## 审查与待定

- **流程**：Codex GPT-6.2 Sol 写并运行扫描脚本（v1 后按审查意见修为 v2）；Gemini 4 Neon xhigh 分拣并起草改写；Codex 对改写稿重查，残余重合 0 条；Gemini 4 Carbon high 两轮只读审查，16 处分类均成立，`S3` 改写通过五项检查（含义、记号、无新结论、残余重合、`CLAUDE.md` 第 2 节）。Claude 对照原文抽查 `S2`、`S3`、`S11`，与草稿一致。
- **已写入（2026-11-28）**：`S3` 改写已写入 `Introduction.tex` Notation 段（intro 修改后位于第 431–432 行），编译通过。修改后全稿 v2 重扫共 58 条命中，相对上一轮新增 0 条，Notation 段无命中。
- **已写入（2026-11-28）**：`S2` 摘要改写（Neon v1，Codex 重查残余重合 0，Carbon 审查通过；按老大用词保留 constant penalty，`order-one` 改为 $\Theta(1)$）已写入 `main.tex` 第 98–101 行并标蓝，编译通过。依据：`LRALMFamily.tex` Remark 3.1(ii) 写明固定罚参数下原始光滑模与步长保持常数。
- **复现材料**：`/tmp/overlap-scan-20261127/`（`scan_v2.py`、`rescan2/hits.tsv`、`classification.tsv`、审查日志），系统重启后会清空；`scan_v2.py`、`hits_v2.tsv`、`classification.tsv`、`S3.tex` 与 Carbon 第二轮报告另存于共享笔记目录 `side-session-notes/local_b0885a45-dd69-4449-9e11-f125b12044b0/overlap-scan/`。
