# Ford--Maynard 临界窗口与 Goldbach 接口审计

日期：2026-11-29。

## 结论状态

本文只给出经原文核验的条件化路线，不声称证明二元 Goldbach。
Ford--Maynard 的 prime-producing sieve 能把一类 Type-I/Type-II 信息转成
素数质量渐近式，但 Our-Proof 的 `d <= N^(3/5)` 只出现在有界的计算辅助
区间，不是渐近的 Type-I 水平；其半无限区间实际把模数压在
`N^(1/2)/(log N)^c` 以下。因而它既没有提供 `gamma=3/5` 的全局 Type-I
输入，也没有满足 Ford--Maynard 的完整 Type-I 范数。Goldbach 序列所需的
非负比较序列同样尚未构造完成。

## 1. 精确参数条件

记 Type-I 指数为 `gamma`，Type-II 指数区间为
`[theta, theta + nu]`，并令

```text
M = floor(1 / (1 - gamma)).
```

Ford--Maynard Theorem 2.2 的组合条件为：

- `(A1)` 对每个整数 `n >= M + 1`，存在正整数 `a` 使
  `a/n in [theta, theta + nu]`；
- `(A2)` 存在正整数 `h` 使 `h(1-gamma)` 落在
  `[theta, theta+nu]` 或其关于 `1/2` 的互补区间；
- 连续性条件 `(B)` 把上述两个区间的右端点改成开端点。

精确有理数检查器 `verify_ford_maynard_window.py` 给出：

| 参数 | A1 | A2 | B | 含义 |
|---|---:|---:|---:|---|
| `(3/5, 1/5, 2/15)` | 是 | 是 | 否 | 渐近式恰在闭端点成立，但不稳定 |
| `gamma = 3/5 - 1/1000`，其余不变 | 是 | 否 | 否 | 普通 Type-I 指数损失已破坏条件 |
| `gamma = 3/5`，Type-II 扩到 `[19/100,1/3]` | 是 | 是 | 是 | 固定宽度扩张使窗口稳定 |
| `gamma = 61/100`，Type-II 为 `[1/5,1/3]` | 是 | 是 | 是 | 固定 Type-I 增益也使窗口稳定 |

在临界组中，`h=2` 给出 `2(1-3/5)=4/5`，它等于互补区间的闭
右端点，因此满足 `(A2)` 而不满足 `(B)`。这不是记号细节，而是端点不连续。

## 2. Goldbach 序列的自然选择

在一个二进尺度 `(x/2,x]` 上，可取非负序列

```text
a_N(k) = Lambda(N-k) 1_{x/2<k<=x},
```

素数位置上的质量
`sum_{k prime} a_N(k)` 正是加权的 Goldbach 表示数（素数幂贡献需单独
扣除）。因此，只要 Ford--Maynard 的结论能忠实应用到该序列，并且比较序列
在素数上的质量有正下界，就可推出该尺度中存在 `N=p+q`。

## 3. 为什么不能直接取 `b_N(k)=1`

当 `(d,N)=1` 且 `d|k` 时，`N-k` 位于模 `d` 的既约剩余类。故
`a_N` 的局部除数密度是 `1/phi(d)`，而常数序列在 `d|k` 上的密度是
`1/d`。两者的主项不同，奇异级数不能在误差项里吸收。

一个更接近正确局部模型的候选是正规化粗数权

```text
b_{N,z}(k) = V(z)^(-1) 1_{x/2<k<=x} 1_{gcd(N-k, P(z))=1},
P(z) = product_{p<z} p,
V(z) = product_{p<z}(1-1/p).
```

对 `p<z` 且 `p` 不整除 `N`，条件在 `p|k` 时自动成立，其正规化后的
局部比率正是 `1/(p-1)`。但这只匹配 `p<z` 的局部因子。

若令 `z` 达到 `x^(3/5)`，那么一个约为 `x` 的合数不可能在该范围内
无素因子；比较序列的素数质量会退化为原始 Goldbach 问题，产生循环论证。
但 `z` 较小时并非必须逐个大素数精确匹配：对 `p>z`，局部差
`1/phi(p)-1/p=O(p^(-2))` 可求和。

因此更可行的选择是 `z=exp((log x)^(1/3))`。它是 `x^o(1)`，不会把粗数
条件变成素性；同时局部尾误差小于任意对数幂。完整周期恒等式及有限精确验证
见 `goldbach-rough-comparison-model.md`。带除数权的局部尾已经闭合；比较
序列的多面体 PNT 也在 Dirichlet GRH 下由线性筛闭合，见
`rough-comparison-cpnt-under-grh.md`。真正的新障碍是 shifted-prime 一侧的
`3/5` Type-I 平均和大因子 Type-II。

## 4. Our-Proof 的 `3/5` 不能提供什么

Our-Proof 在 Proposition 4.1 的有界区间 `43 <= log N <= 4600` 中明确写出：
把筛权支持限制在 `log d <= 3a/5`，从而使用要求
`d <= N^(3/5)` 的算术级数估计。这一段靠 2,019 个有限区间证书闭合，不能
作为 `x -> infinity` 时 Ford--Maynard Type-I 假设的输入。

在真正的半无限区间 `log N >= 4600`，Proposition 3.1 取

```text
t = 0.4786,  t3 = 0.474,
H1 = H2 = N^(1/2)/(log N)^(7/2),
H3 = N^(1/2)/(log N)^6,
```

并逐项证明筛权实模数低于这些 `H_i`。其普通级数误差式 (3.5) 也只在
`d <= sqrt(N)` 范围使用。因此该半无限证明至多展示了带对数余量的
`1/2` 型模数支持，不是 `3/5`。

Ford--Maynard 的 Type-I 假设更强：它对全部 `m <= x^gamma` 求和，带
`tau_B(m)` 权，并对内变量的任意区间取最大值。现有材料尚未给出从
Our-Proof 的受限筛权平均到该统一范数的推导；就指数而言，半无限区间也差
固定的 `1/10`。因此正确状态是：

```text
Our-Proof finite bridge: d <= N^(3/5), 43 <= log N <= 4600
Our-Proof infinite tail: d < N^(1/2)/(log N)^c
Ford--Maynard critical input: full Type-I gamma = 3/5

finite 3/5 certificate + asymptotic 1/2 support
    != global Ford--Maynard Type-I(3/5).
```

## 5. 可证而稳健的下一目标

以下任一组充分条件都比“恰好卡在端点”更适合作为研究命题：

1. 构造非负、非循环的 Goldbach 比较序列，并证明完整 Type-I 到
   `gamma >= 3/5 + eta`，同时证明任意除数有界系数的 Type-II 于
   `[1/5,1/3]`；
2. 保持 Type-I `gamma=3/5`，把同样强度的 Type-II 固定扩张到
   `[1/5-eta,1/3]`；
3. 使用 Ford--Maynard 第 4.6 节允许的多线性扩展重新定义基本区域，
   但必须重新证明对应组合覆盖，不能把特殊系数估计冒充任意系数 Type-II。

其中真正的 parity-breaking 核心仍是大因子双线性估计。已有
`goldbach-typeii-dispersion-identity.md` 把候选式精确化到
`dmr+ab=N`，但残留的 `mu(r)` 依赖阻止了直接 Poisson 求和；这仍是待攻克
的解析障碍。

## 6. 两个新进展在这条路线中的位置

- Our-Proof 提供的是 Dirichlet GRH 下的全范围 `1+2`。它给出
  比较序列/Chen 支撑的正质量背景，但渐近尾部只有 `1/2` 型模数支持；有限区间
  的 `3/5` 不能转成渐近 Type-I，更没有消除奇偶障碍。
- Visio-Vanitas 提供的是“有限 Goldbach 基础 + 高区间 18 个二次幂圆法前提”
  到全范围 Linnik--Goldbach 的形式化拼接；其高区间前提仍是外部假设，且
  18 个二次幂不能反向删除成 `1+1`。

所以两条进展可以分别贡献“全范围 Chen 支撑”和“形式化全区间拼接经验”，
但都没有提供 Ford--Maynard 所缺的 Goldbach Type-II 定理。

## 复现

```powershell
python verify_ford_maynard_window.py
```

检查器只使用整数与 `Fraction`，不含浮点端点判断。
