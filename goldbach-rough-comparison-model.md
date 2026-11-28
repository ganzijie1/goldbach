# Goldbach 的非负粗补数比较序列

日期：2026-11-29。状态：局部密度恒等式已精确验证；在 Dirichlet GRH 下，
比较序列的全局 `(b.1)--(b.2)` 已归约到标准线性筛基本引理并完成参数预算。

## 1. 定义

令

```text
P(z) = product_{p<z} p,
V(z) = product_{p<z} (1-1/p),
b_{N,z}(k) = V(z)^(-1) 1_{x/2<k<=x} 1_{gcd(N-k,P(z))=1},
```

该序列非负，平均大小约为 1，而且当 `z=x^o(1)` 时，“`N-k` 没有小素因子”远弱于
“`N-k` 是素数”，所以不会把待证结论藏进比较序列。

## 2. 完整周期上的精确局部密度

忽略区间端点，在 `lcm(d,P(z))` 的完整周期上，正规化平均为

```text
h_{N,z}(d)
 = product_{p^e || d, p<z, p does not divide N} 1/phi(p^e)
   * product_{p^e || d, p>=z} 1/p^e,
```

若存在 `p<z` 同时整除 `d` 与 `N`，则 `h_{N,z}(d)=0`。

证明逐素数完成。若 `p<z`、`p|d` 且 `p` 不整除 `N`，则在
`p^e|k` 条件下，被排除的剩余类 `k=N (mod p)` 不可能出现；相对于全体
允许类，密度比为

```text
(1/p^e) / (1-1/p) = 1/phi(p^e).
```

若 `p|N`，两个条件强迫 `N-k=0 (mod p)`，与粗数条件冲突，故密度为零。
若 `p>=z`，模型未在该素数处筛分，密度为普通的 `1/p^e`。

`verify_rough_comparison_density.py` 对多个 `N,z` 和全部 `d<=120` 穷举完整
周期，并以 `Fraction` 核对上述恒等式。

## 3. 与 shifted-prime 局部模型的差

对

```text
a_N(k) = Lambda(N-k) 1_{x/2<k<=x},
```

在 `(d,N)=1` 时的预期局部密度是 `g_N(d)=1/phi(d)`；若 `(d,N)>1`，
除可单独处理的素数幂外主密度为零。

因此 `h_{N,z}` 在所有 `p<z` 上精确复制 `g_N`。对 `p>=z` 且 `p` 不整除
`N`，单个素数幂的差为

```text
1/phi(p^e) - 1/p^e = 1/(p^e(p-1)).
```

其素数尾和是 `O(1/(z log z))`。对 `p>=z` 且 `p|N`，粗上界为

```text
sum_{p|N, p>=z} 1/p <= log(N)/(z log z),
```

因为这类不同素数的个数至多 `log(N)/log(z)`。

取

```text
z = exp((log x)^(1/3))
```

时，两种尾误差均小于任意固定的 `log(x)^(-B)`；同时
`log z / log x -> 0`，比较条件仍只是亚幂级粗性。把逐素数估计提升为带
`tau_B(d)` 的全模数和由乘积望远镜与 Euler 乘积给出，详见
`goldbach-fm-conditional-reduction.md`。

## 4. Ford--Maynard 条件的剩余接口

这个模型消除了“`b=1` 局部主项错误”和“高截止导致循环论证”之间的表面
二选一，但没有自动完成 Ford--Maynard 的条件：

1. **Type-I**：仍需对 shifted-prime 误差证明到 `x^(3/5)` 的加权全模数
   平均。Dirichlet GRH 的逐模数 `sqrt(x)` 误差求绝对值后只能自然到
   `x^(1/2)`；Our-Proof 的半无限区间也只到这一尺度。
2. **Type-II**：仍需在至少 `[x^(1/5),x^(1/3)]` 上，对任意除数有界系数
   控制 `a_N-b_{N,z}` 的双线性和；临界端点若没有固定余量并不稳定。
3. **比较序列 PNT**：`rough-comparison-cpnt-under-grh.md` 已选
   `D=x^(nu/8)`，用基本引理与 GRH 字符素数和支付所有允许凸多面体。该步
   不再列为新的猜想，但仍依赖标准筛法输入且尚未形式化。

因此当前最精确的研究命题不是“GRH 加两个进展直接推出 Goldbach”，而是：

> 对上述 `b_{N,z}`，建立固定余量的 Goldbach Type-I/Type-II 比较定理；
> 其中 Type-I 必须突破平方根平均障碍，Type-II 必须保留大因子 Möbius 消去。

## 5. 复现

```powershell
python verify_rough_comparison_density.py
```
