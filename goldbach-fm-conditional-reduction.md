# Ford--Maynard 路线的 Goldbach 条件化归约

日期：2026-11-29。状态：归约命题；在 Dirichlet GRH 下只剩假设 `(T1)`、
`(T2)` 未证明。

## 1. 序列

固定充分大的偶数 `N`，取 `x=N/2`。在 `x/2<k<=x` 上定义

```text
a_N(k) = Lambda(N-k),
z = exp((log x)^(1/3)),
b_N(k) = V(z)^(-1) 1_{gcd(N-k,P(z))=1},
w_N(k) = a_N(k)-b_N(k).
```

三者支撑在 `x/2<k<=x`。其中 `a_N,b_N` 非负并具有平均大小 1 的尺度。

## 2. 三个待证输入

### (T1) 固定余量的 Type-I

存在固定 `eta>0`，对每个 `A,B>0` 一致有

```text
sum_{m <= x^(3/5+eta)} tau_A(m)
  max_I | sum_{x/2<mn<=x, n in I} w_N(mn) |
    <<_{A,B,eta} x/(log x)^B.
```

最大值遍历实区间 `I`。这是一条 shifted-residue 的、超过平方根的
Elliott--Halberstam 型命题。Dirichlet GRH 的逐模数平方根误差以及
Our-Proof 的半无限区间估计都不推出它。

### (T2) Goldbach Type-II

对每个 `A,B>0`、任意满足 `|alpha_m|<=tau_A(m)`、
`|beta_n|<=tau_A(n)` 的系数，以及

```text
x^(1/5) < M <= x^(1/3),
```

一致有

```text
| sum_{M<m<=2M} alpha_m
    sum_{x/2<mn<=x} beta_n w_N(mn) |
  <<_{A,B,eta} x/(log x)^B.
```

若 `(T1)` 只到精确的 `3/5` 而无固定增益，则把 `(T2)` 的左端固定扩张为
`x^(1/5-eta)` 可替代上面的稳健版本。不能同时在两个临界端点损失 epsilon。

### 已闭合的 `(CPNT)`：比较序列的素数质量与多面体 PNT

`rough-comparison-cpnt-under-grh.md` 用线性筛基本引理和 Dirichlet GRH 推出
Ford--Maynard 的 `(b.1)` 与 `(b.2)`，并给出一致下界

```text
sum_{x/2<p<=x} b_N(p) >= c(N) x/log x,
```

其中 `c(N)` 是 Goldbach 奇异级数并有统一正下界。证明对
`d<=x^(nu/8)` 使用字符正交；每个多面体坐标至少为 `nu`，所以 GRH 在任一
素数腿上的平方根节省支付全部筛权后仍留下 `x^(-3nu/8)` 的固定幂节省。

## 3. 条件化结论

**命题。** 假定 Dirichlet GRH。若 `(T1)`、`(T2)` 对所有充分大的偶数 `N`
一致成立，则所有充分大的偶数都是两个素数之和。

**证明。** 取

```text
gamma = 3/5+eta,  theta=1/5,  nu=2/15.
```

精确窗口检查表明 Ford--Maynard Theorem 2.2 的 `(A1)`、`(A2)` 及稳定性
条件 `(B)` 均成立。由 `(T1)`、`(T2)` 及 GRH 下已闭合的 `(CPNT)`，该定理给出

```text
sum_{x/2<p<=x} a_N(p) ~ sum_{x/2<p<=x} b_N(p) >> x/log x.
```

左边是

```text
sum_{x/2<p<=x} Lambda(N-p).
```

其中 `N-p=q^j, j>=2` 的总贡献至多 `O(sqrt(N) log N)`，小于主项
`N/log N`。故充分大时至少有一项满足 `N-p=q` 为素数，即 `N=p+q`。证毕。

## 4. 已完成的局部尾引理

记 `g_N(d)` 为 shifted-prime 的形式局部密度：若 `(d,N)=1`，则
`g_N(p^e)=1/phi(p^e)`；若 `p|N`，则主密度为零。记 `h_{N,z}` 为
`b_N` 的完整周期密度。对固定 `A`，有粗界

```text
sum_{d<=D} tau_A(d) |g_N(d)-h_{N,z}(d)|
  <<_A (log D)^C_A
       * ( 1/(z log z) + log(N)/(z log z) ).
```

证明使用乘积望远镜

```text
|product a_i - product b_i|
 <= sum_j |a_j-b_j| product_{i<j} a_i product_{i>j} b_i.
```

对 `p>z, p` 不整除 `N`，坏局部因子和为 `O_A(p^(-2))`；对
`p>z, p|N`，为 `O_A(p^(-1))`，而此类素数的数量不超过
`log N/log z`。其余 Euler 因子至多贡献固定次的 `log D`。取
`z=exp((log x)^(1/3))` 后，右侧小于任意固定的负对数幂。

这说明 `(T1)` 中 `a_N` 与 `b_N` 的**局部主项差**不是障碍；真正困难的是
shifted-prime 级数余项在超过平方根范围内的绝对平均。

## 5. 与现有精确 Type-II 恒等式的关系

`goldbach-typeii-dispersion-identity.md` 已把 `a_N` 一侧通过
`Lambda=mu*log` 展开为带约束

```text
d m r + a b = N
```

的五变量和，并验证了所有有限代数恒等式。对 `b_N` 一侧还需展开
`1_{gcd(N-mn,P(z))=1}` 的亚幂筛权；其模数只到 `x^o(1)`，原则上可并入
系数，但必须证明不会破坏任意系数 Type-II 的统一常数。

因此下一条最小的新定理是：在 `M` 位于 `[x^(1/5),x^(1/3)]` 时，对上述
五变量和建立任意除数有界系数的对数幂节省，同时保留 `mu(r)` 消去。
