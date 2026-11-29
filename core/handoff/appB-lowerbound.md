# Handoff：附录 B 下界证明的结构核查与初值问题（2026-11-29）

读者：接手的 chat。本文件可独立阅读，不依赖原对话。行号按 2026-11-29 磁盘版本。
记号：`A` = `overleaf/appendix/LowerBoundConstructions.tex`（1240 行），`S` = `overleaf/sections/LRALMFamily.tex`（556 行），`P` = `overleaf/sections/Preliminaries.tex`。

## 1. 背景

论文是 Fast LRALM（目标期刊 MP）。§3 的两个下界都由附录 B 证明：

1. `thm:lower-bound`（S L255）：当 $\epsilon(\rho+s)\le c_1$、$\epsilon\lt c_2$、$s\ge\tau$ 时，对所有常数 $(\alpha,\beta)\in[0,1]^2$，族复杂度为 $\Omega(\epsilon^{-4})$；$c_1,c_2$ 与 $(\rho,s)$ 无关。
2. `thm:lower-bound-fixed-rho`（S L314）：固定 $\rho$，取 $s=c_s/\epsilon$。$\alpha=0$ 或 $\alpha\gt B\epsilon$ 时 $T_\epsilon=+\infty$；$0\lt\alpha\le B\epsilon$ 时 $T_\epsilon=\Omega(\alpha^{-1}\epsilon^{-2})$；因此族复杂度为 $\Omega(\epsilon^{-3})$。

相关定义：

- 问题类 $\mathcal{I}(\mathbf{C},\Delta)$ 在 P L71–82。其中 $\mathbf{C}=(L_f,G_f,L_{\mathcal{A}},G_{\mathcal{A}},L_h)$，初值间隙按 $F(\mathbf{0})-\inf F\le\Delta$ 计算。
- 初值集 $\mathcal{S}_0(\mathbf{C})$ 在 S L197–201，要求 $\mathbf{x}^0=\mathbf{0}$、$\boldsymbol{\mu}^0=\mathbf{0}$、$\lVert\boldsymbol{\lambda}^0\rVert\le L_h$、$\lVert\mathbf{z}^0\rVert\le1$。
- 族复杂度先对 $(I,\mathbf{u}^0)$ 取 sup，再对 $(\alpha,\beta)$ 取 inf（S L203–222），所以实例可以依赖 $(\rho,s,\alpha,\beta,\epsilon)$。

## 2. 结构核查结论（11-27 完成，只读，未改 `.tex`）

**覆盖漏洞、成员关系缺论证、常数依赖超出声明、引用不存在的标签：均未发现。**全部 `\ref` 都能在被 `\input` 的文件里找到对应的 `\label`。这次核查只看结构，没有逐行验算代数。

### 2.1 公共底座

- A L5–10：先对 $\mathbf{C}_0=(1,1,0,1,1)$ 构造实例，再由 $\mathcal{I}$ 与 $\mathcal{S}_0$ 对 $\mathbf{C}$ 的单调性推广到所有 $L_f,G_f,G_{\mathcal{A}},L_h\ge1$。
- `prop:reduction`（A L24–63）：当 $(\mathbf{x},\boldsymbol{\lambda})\in\mathcal{R}_\rho$ 时，prox 输出为零，$\mathcal{D}_\rho$ 化为光滑函数 $\Psi_\rho$。
- `prop:embedding`（A L78–99）：两点都在 $\mathcal{R}_\rho$ 中时，LRALM 等于 GDA 递推，并给出 $R_k$ 的公式。I、II、IV 用到这一命题；III 直接计算 prox，因为该实例中 $y\ne0$。
- $\tau\le s$ 写在 `def:splalm`（S L12–13）里，III 和 II 用到它不需要另列条件。

### 2.2 四个分支

| 分支 | 实例 | 覆盖区域 | 初值 | 结论 | 陈述 | 证明 | 成员关系 |
|---|---|---|---|---|---|---|---|
| I plateau | `ex:plateau` S L436 | $\alpha\le\alpha_\epsilon$ 或 $\alpha\le B\epsilon$，全部 $\beta$ | 零 | $T_\epsilon\gt\Delta/(16\gamma\alpha\epsilon^2)$；$\alpha=0$ 时为 $+\infty$ | S L458 | A L105–181 | A L106 |
| II rotation | `ex:rotation` A L191 | $\alpha\gt\alpha_\epsilon$，$\beta\in(0,1]$ | 零 | $R_k\ge\frac{7}{6}\epsilon$，$+\infty$ | S L478 | A L317–381；谱 A L694–836；暂态 A L838–941；参数界 A L540–648 | A L650–692 |
| III Huber | `ex:huber` S L493 | $\beta=0$，全部 $\alpha$ | 零 | $R_k\gt3\epsilon$，$+\infty$ | S L515 | A L386–467 | A L387–389 |
| IV radial | `ex:radial` A L1005 | $\alpha\in(B\epsilon,1]$，全部 $\beta$，$s=c_s/\epsilon$ | 非零 | $R_k\ge c_{\mathrm{r}}\alpha\gt\epsilon$，$+\infty$ | S L543 | A L1014–1148 | A L1068–1087；$\mathbf{u}^0\in\mathcal{S}_0$ 见 A L1052–1066 |

### 2.3 拼合

- `thm:lower-bound` 的证明在 A L1160–1202，分三种情形：
  1. Case 1：$\alpha\le\alpha_\epsilon$，用 I。
  2. Case 2：$\alpha\gt\alpha_\epsilon$ 且 $\beta\gt0$，用 II。
  3. Case 3：$\alpha\gt\alpha_\epsilon$ 且 $\beta=0$，用 III。

  三块互补，覆盖 $[0,1]^2$。$c_2$ 的第二项保证 $\alpha_\epsilon\lt1$，所以 Case 2 和 Case 3 都非空。下界常数是 $\Delta/(16384\gamma\max\{1,4\tau,4\gamma\tau\})$（A L1180）。
- `thm:lower-bound-fixed-rho` 的证明在 A L1207–1239：$\alpha\le B\epsilon$ 用 I，得到 $\Delta\epsilon^{-3}/(16\gamma B)$；$\alpha\gt B\epsilon$ 用 IV。$\epsilon_0$ 的取法见 A L1210。两条条件保证拼合合法：
  - $\epsilon_{\mathrm{r}}\le1/B$，因此 $B\epsilon\lt1$；
  - $\epsilon_{\mathrm{r}}\le c_s/(2\tau)$，因此 $s\gt\tau$（A L970）。

### 2.4 常数

- $c_1,c_2,\alpha_\epsilon$ 定义在 `eq:rot-thresholds`（A L506）。$c_1$ 只依赖 $(\gamma,\eta,\tau)$，$c_2$ 只依赖 $(\gamma,\tau,\Delta)$，A L1156–1158 有明确声明。
- $c_1$ 三项的用途：
  1. 第一项：A L583 的 $\xi C_{\mathrm{tr}}\le1/16$；A L586–592 证明 $b\ge7\epsilon$ 也用到它。
  2. 第二项：保证 $c_1\le1/224$（A L606），并用于 A L641–646。
  3. 第三项：Huber 证明中的 $q_h a_0\le1/4$（A L413）。
- $c_2$ 各项的用途：$1/64$ 和含根号的项给 II 的参数界；$\Delta/12$ 与 $\sqrt{\Delta/(64\gamma)}$ 给 II 的初值间隙（A L689–690）；$\sqrt{\Delta}/2$ 给 I。
- $B,\epsilon_{\mathrm{r}},c_{\mathrm{r}}$ 定义在 `eq:radial-fixed-constants`（A L963），依赖 $(\rho,\gamma,\eta,\tau,c_s,\Delta)$。第二个定理固定 $\rho$ 与 $c_s$，所以这一依赖合法。

### 2.5 表述层面的小问题

1. S L478 与 S L515：`lem:main-rotation` 和 `lem:main-huber` 的条件里用到 $c_1,c_2,\alpha_\epsilon$，但正文只写了 $\alpha_\epsilon=\Theta(\epsilon^2)$。显式定义在 A L506，非 supp 版的读者查不到。
2. A L409：Huber 证明提到 "the third term in the definition of $c_1$"，该定义却在后面的 A L508，并且没有加 `\eqref{eq:rot-thresholds}`。
3. A L191–205：`ex:rotation` 已经使用 $x_c,\lambda_c\in\mathbb{C}$，「复数即 $\mathbb{R}^2$」的约定要到 A L520 才出现。
4. A L949 写作 "Given fixed $\rho\gt0$"，不符合项目用词规则（fixed 只用于冻结变量），可改为 "Given $\rho\gt0$"。
5. 需要老大核对的一点：II 的成员关系证明（A L650）在 $k=0$ 处借用了暂态界（A L838–941）。A L651–654 声明暂态证明不依赖成员关系；核对时需要确认这一点，以排除循环论证。

## 3. 初值问题（11-27 讨论，尚未决定）

### 3.1 现状

**第一个下界全部使用零初值；第二个下界混用两种初值。**

- `thm:lower-bound`：I、II、III 都从 $\mathbf{u}^0=\mathbf{0}$ 出发。
- `thm:lower-bound-fixed-rho`：I 用零初值；IV 用非零初值 $\mathbf{u}^0=(0,\Lambda-M,Z-X,0)$（A L999），其中只有 $\boldsymbol{\lambda}^0$ 与 $\mathbf{z}^0$ 非零。

### 3.2 rotation 分支改用非零初值的可行性

**数学上可行，但 $\beta=0$ 仍需 Huber。**依据如下：

1. rotation 与 radial 的 $b^2$、$a$ 公式相同，只有 $\nu$ 的取法不同。
   - rotation：$\nu$ 按 $\epsilon$ 标定，使 $b\in[7\epsilon,8\epsilon]$。
   - radial：$\nu=\omega_0^2\alpha^2$。
2. radial 在 A L1093–1112 验证 $\mathbb{T}\mathbf{v}=\zeta\mathbf{v}$，这段推导只用到 $u^2+\nu u+\nu=0$，对任意 $\nu\in(0,4)$ 成立。
3. 取 $\mathbf{u}^0=\mathbf{u}_c+\mathbf{v}$，并令 $x_c=-X$、$\lambda_c=-M$，则 $x^0=0$、$\mu^0=0$。由 $\max\{X,\lvert\Lambda\rvert\}=1/3$ 得 $\lvert z^0\rvert\le X\lt1$ 与 $\lvert\lambda^0\rvert\le\lvert\Lambda\rvert\lt1$，所以 $\mathbf{u}^0\in\mathcal{S}_0(\mathbf{C}_0)$。
4. 暂态项因此为零。`lem:rot-spectral`(ii)(iii)、`eq:rot-shift` 中的 $r_x,r_\lambda$、暂态证明 A L838–941 都可以删除，2.5 第 5 条的循环疑点也随之消失。

### 3.3 限制与代价

1. **$\beta=0$ 不能省去 Huber。**第一个定理允许 $s=\tau$，此时 $d=\tau/s=1$，导致 $\Upsilon=(1-d)\nu=0$，特征模构造失效。
2. **结论变弱。**第一个定理现在表达的是「从标准零初值出发也会变慢」；改用非零初值后，只剩「在 $\mathcal{S}_0$ 上的最坏情形会变慢」。上界对整个 $\mathcal{S}_0$ 成立，所以 $\Theta(\epsilon^{-4})$ 仍然成立，失去的只是「零初值也难」这一卖点。
3. **$c_1$ 能否放宽，尚未核对。**$c_1$ 第一项也用于 $b\ge7\epsilon$（A L586–592），不能直接删除。

### 3.4 一处与定义不符的表述

A L249–251 写着 "In our setting, the initial point is fixed at zero, and we choose the instance alone"。这与现行的 $\mathcal{S}_0(\mathbf{C})$ 不符，看起来是 11-24 初值推广到 $\mathcal{S}_0(\mathbf{C})$ 之前留下的。保留零初值构造的话，这句应改写为「为得到更强的结论，选择零初值」一类的表述。替换片段还没有起草。

### 3.5 当前建议

近期要上传 arXiv，建议保留现有的零初值证明，只修正 3.4 那一句；rotation 的简化留到投稿后再做。老大尚未决定。

## 4. 待老大决定

1. 第一个下界是否保留零初值构造（见 3.3 的代价）。
2. A L249–251 的替换措辞。
3. 2.5 的前四条是否在本轮修正。

## 5. 同步口径（其他 session 11-29 通知）

本文件涉及正文时须遵守以下口径：

- 罚参数一律写 constant penalty。
- Q1 的现行措辞："With a constant penalty $\rho$, can a linearized ALM attain $\mathcal{O}(\epsilon^{-3})$ without growing $s$, and can growing $s$ alone go beyond $\mathcal{O}(\epsilon^{-3})$?"
- 引言以 `Introduction.tex` 的磁盘版本为准。
