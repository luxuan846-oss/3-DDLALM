# 附录 B 结构图（2026-11-27，供老大核查证明时对照）

> 已并入 `core/handoff/appB-lowerbound.md` 与 `core/PROJECT_STATUS.md` §4.4（11-29），以那里为准；本文件留档。

文件：`A` = `overleaf/appendix/LowerBoundConstructions.tex`，`S` = `overleaf/sections/LRALMFamily.tex`。只读核查，未改 `.tex`。

## 0. 公共底座

- 约简到 $\mathbf{C}_0=(1,1,0,1,1)$ 及单调性：A L5–10。问题类定义：`Preliminaries.tex` L71–82（$\mathbf{C}=(L_f,G_f,L_{\mathcal{A}},G_{\mathcal{A}},L_h)$，初值间隙按 $F(\mathbf{0})$ 计）。$\mathcal{S}_0(\mathbf{C})$：S L196–201，只依赖 $L_h$。
- `prop:reduction`（A L24–63）：$(\mathbf{x},\boldsymbol{\lambda})\in\mathcal{R}_\rho$ 时 prox 输出为零，$\mathcal{D}_\rho$ 化为 $\Psi_\rho$。`prop:embedding`（A L78–99）：两点都在 $\mathcal{R}_\rho$ 时 LRALM 即 GDA 递推 `eq:gda-recursion`，并给出 $R_k$ 公式。I、II、IV 用它；III 不用（$y\ne0$）。
- $\tau\le s$ 是 `def:splalm` 的一部分（S L12–13），III 与 II 用到它无需另列。

## 1. 四个分支

| 分支 | 实例 | 区域 | $\epsilon$ 条件 | 结论 | 陈述 | 证明 | 成员 / 初值 |
|---|---|---|---|---|---|---|---|
| I plateau | `ex:plateau` S L422 | $\alpha\le\alpha_\epsilon$ 或 $\alpha\le B\epsilon$，全部 $\beta$ | $\epsilon\le\min\{1/2,\sqrt{\Delta}/2\}$，$\epsilon^2\le\Delta/(16\gamma)$ | $T_\epsilon\gt\Delta/(16\gamma\alpha\epsilon^2)$；$\alpha=0$ 时 $+\infty$ | S L444–454 | A L105–181 | A L106（一句 direct check）；零初值 |
| II rotation | `ex:rotation` A L190 | $\alpha\gt\alpha_\epsilon$，$\beta\in(0,1]$ | $\epsilon\lt c_2$，$\epsilon(\rho+s)\le c_1$ | $R_k\ge\frac{7}{6}\epsilon$，$+\infty$ | S L464–472；细化为 `lem:rot-estimates` A L279、`lem:rot-trajectory` A L303 | 轨迹 A L317–381；谱 A L694–836；暂态 A L838–941；参数界 A L540–648 | `lem:rot-estimates`(i)，证明 A L650–692；零初值 |
| III Huber | `ex:huber` S L479 | $\alpha\in[0,1]$，$\beta=0$ | plateau 条件，$\epsilon(\rho+s)\le c_1$ | $R_k\gt3\epsilon$，$+\infty$ | S L503–511 | A L386–467 | A L387–389；零初值 |
| IV radial | `ex:radial` A L1004 | $\alpha\in(B\epsilon,1]$，全部 $\beta$，$s=c_s/\epsilon$ | $\epsilon\lt\epsilon_{\mathrm{r}}$ | $R_k\ge c_{\mathrm{r}}\alpha\gt\epsilon$，$+\infty$ | S L531–541 | A L1014–1148 | 成员 Step 2 A L1068–1087；$\mathbf{u}^0\in\mathcal{S}_0$ 在 Step 1 A L1052–1066（非零初值） |

## 2. 拼合与覆盖

- `thm:lower-bound`（S L254，证明 A L1153–1202）：Case 1 $\alpha\le\alpha_\epsilon$ 用 I；Case 2 $\alpha\gt\alpha_\epsilon,\beta\gt0$ 用 II；Case 3 $\alpha\gt\alpha_\epsilon,\beta=0$ 用 III。三块互补，覆盖 $[0,1]^2$。III 实际对全部 $\alpha$ 成立，Case 3 只用其一部分。$c_2$ 的第二项保证 $\alpha_\epsilon\lt1$，故 Case 2、3 非空。下界常数为 $\Delta/(16384\gamma\max\{1,4\tau,4\gamma\tau\})$（A L1180）。
- `thm:lower-bound-fixed-rho`（S L309，证明 A L1207–1239）：$\alpha\le B\epsilon$ 用 I（得 $\Delta\epsilon^{-3}/(16\gamma B)$），$\alpha\gt B\epsilon$ 用 IV。$\epsilon_0=\min\{\epsilon_{\mathrm{r}},\sqrt{\Delta}/2,\sqrt{\Delta/(16\gamma)}\}$（A L1210）；$\epsilon_{\mathrm{r}}\le1/B$ 保证 $B\epsilon\lt1$；$\epsilon_{\mathrm{r}}\le c_s/(2\tau)$ 保证 $s\gt\tau$（A L970）。
- 量词顺序：定义是 $\inf_{(\alpha,\beta)}\sup_{I,\mathbf{u}^0}$（S L212–222），实例可依赖 $(\rho,s,\alpha,\beta,\epsilon)$，各分支均如此构造，合法。

## 3. 常数

- $c_1,c_2,\alpha_\epsilon$：`eq:rot-thresholds` A L505–518。$c_1$ 只含 $(\gamma,\eta,\tau)$，$c_2$ 只含 $(\gamma,\tau,\Delta)$，$\alpha_\epsilon$ 的系数只含 $(\gamma,\tau)$；A L1156–1158 明确声明。与 `thm:lower-bound` 的「独立于 $(\rho,s)$」一致。
- $c_1$ 三项的用途：第一项给 A L583 的 $\xi C_{\mathrm{tr}}\le1/16$；第二项给 $c_1\le1/224$（A L606）与 A L641–646；第三项给 Huber 的 $q_h a_0\le1/4$（A L413）。$c_2$ 各项：$1/64$ 与 $\sqrt{\cdot}$ 项给 II 的参数界，$\Delta/12$、$\sqrt{\Delta/(64\gamma)}$ 给 II 的初值间隙（A L689–690），$\sqrt{\Delta}/2$ 给 I。
- $B,\epsilon_{\mathrm{r}},c_{\mathrm{r}}$：`eq:radial-fixed-constants` A L951–965，依赖 $(\rho,\gamma,\eta,\tau,c_s,\Delta)$，与定理固定 $\rho,c_s$ 的设定一致。

## 4. 结构缺口

覆盖漏洞、成员关系缺论证、常数依赖超出声明、引用不存在的标签：**均未发现**（全部 `\ref` 在被 `\input` 的文件中有对应 `\label`）。以下为表述层面的小问题：

1. S L467、S L506：`lem:main-rotation` 与 `lem:main-huber` 的条件用到 $c_1,c_2,\alpha_\epsilon$，正文只在 S L403 给出 $\alpha_\epsilon=\Theta(\epsilon^2)$，显式定义在附录 A L505；非 supp 版读者找不到定义。
2. A L409：Huber 证明引用「the third term in the definition of $c_1$」，该定义在其后的 A L508，且未加 `\eqref{eq:rot-thresholds}`。
3. A L190–205：`ex:rotation` 已用 $x_c,\lambda_c\in\mathbb{C}$，「复数即 $\mathbb{R}^2$」的约定到 A L520 才出现。
4. 核查提示：II 的成员关系（A L650）在 $k=0$ 处借用暂态界（A L838–941）；A L651–654 声明暂态证明不依赖成员关系，老大核对时请确认这一点，避免循环。
