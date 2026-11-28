# Dirichlet GRH 下粗补数比较序列的 `(b.1)--(b.2)`

日期：2026-11-29。状态：解析推导完成；依赖标准线性筛基本引理与 GRH 素数
字符和估计，尚未形式化。

## 1. 参数与局部因子

取 `nu=2/15`，令

```text
L = log x,
z = exp(L^(1/3)),
D = x^(nu/8),
P(z) = product_{p<z} p,
V(z) = product_{p<z}(1-1/p),
b_N(n) = V(z)^(-1) 1_{x/2<n<=x} 1_{gcd(N-n,P(z))=1}.
```

基本引理参数为

```text
s = log D/log z = (nu/8)L^(2/3) -> infinity.
```

对由大素数乘积构成的序列，筛去 `N-n=0 (mod p)` 的局部密度为

```text
g_N(p) = 1/(p-1),  p does not divide N,
g_N(p) = 0,        p divides N.
```

所以筛乘积为

```text
V_N(z) = product_{p<z, p does not divide N}(1-1/(p-1)).
```

正规化比率满足

```text
V_N(z)/V(z)
 -> 2 C_2 product_{p|N, p>2}(p-1)/(p-2),
```

其下界一致大于零。这正是二元 Goldbach 奇异级数。

## 2. `(b.1)`

对素数 `q in (x/2,x]` 筛除 `p|N-q, p<z`。线性筛基本引理把该计数写成
`V_N(z)` 乘以区间素数数目，加上支撑于 `d<=D` 的级数余项。

Dirichlet GRH 对每个 `d<=D`、每个既约剩余类给出

```text
psi(y;d,a) = y/phi(d) + O(sqrt(x) log^2(dx)).
```

基本筛权绝对值不超过 1，故总余项在乘上 `V(z)^(-1)` 后至多

```text
V(z)^(-1) D sqrt(x) log^2 x
  = x^(1/2+nu/8+o(1)),
```

而主项为 `asymp x/log x`。因此

```text
sum_p b_N(p)
  ~ (V_N(z)/V(z)) (pi(x)-pi(x/2))
  >> x/log x,
```

即 Ford--Maynard `(b.1)` 可取固定 `varpi>1`。

## 3. `(b.2)` 的级数余项预算

固定 `2<=k<=1/nu`，令 `T`、`f` 如 Ford--Maynard `(b.2)`。在该区域中
每个素因子满足

```text
p_i >= x^(nu+o(1)).
```

对 `d<=D`，计数约束 `d|N-p_1...p_k`。若 `(d,N)=1`，字符正交把它写成

```text
1/phi(d) sum_{chi mod d} conjugate(chi(N))
  product_i sum_{p_i} chi(p_i),
```

并用分盒与多重分部求和处理 `T`、排序及 Lipschitz 权 `f`。主特征给出
`1/phi(d)` 的局部主项。对每个非主特征，在任意一条素数腿应用 GRH：

```text
sum_{p in interval} chi(p) log p << sqrt(X_i) log^2(dx).
```

其余腿用平凡素数定理上界。由于 `X_i>=x^(nu+o(1))`，固定 `d` 的总误差为

```text
O(x^(1-nu/2) log^C x).
```

对全部基本筛权求和只损失 `D=x^(nu/8)`，故

```text
sum_{d<=D} |remainder(d)|
  << x^(1-3nu/8) log^C x.
```

这是固定幂节省，远小于 `(b.2)` 的主项 `asymp x/log x`。

基本引理的相对误差随 `s->infinity` 趓于零。主特征部分给出共同因子
`V_N(z)/V(z)`；多维素数定理把剩余有序素数乘积和变成

```text
integral_T f(u) du/(u_1...u_k).
```

同一个共同因子也出现在 `sum_p b_N(p)`，故相除后得到 `(b.2)`，其归一化
误差趋于零，特别地对 Ford--Maynard 所需的任意固定 `B` 最终小于 `1/B`。

## 4. 边界与一致性

- `N` 只进入目标剩余类与局部因子；GRH 误差对剩余类一致。
- 若 `(d,N)>1`，大素数乘积是模相应素因子的单位，不可能等于 `N`；这与
  `g_N(p)=0` 一致。
- `k<=1/nu` 固定，分盒及 Lipschitz 逼近只产生固定次对数因子。
- `V(z)^(-1)=O(log z)=O(L^(1/3))`，不会消耗上述固定幂节省。

因此，在本文已接受的 Dirichlet GRH 前提下，粗补数 `b_N` 满足
Ford--Maynard `(b.1)--(b.2)`。这一步不消除 parity barrier；剩余的新输入正好是
`w_N=a_N-b_N` 的超平方根 Type-I 与大因子 Type-II。
