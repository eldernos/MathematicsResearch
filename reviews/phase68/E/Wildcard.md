# E3 · Independent Wildcard: Zeckendorf–Cantor Locks for $\varphi$ and $2$-Adic Half-Period Rigidity for $e$

**Verdict on the bare target (`Open`).** Neither route yields an unconditional proof that a single prescribed digit recurs infinitely often, or is eventually absent, in an integer base $b \ge 3$ for any of the full values $e, \sqrt{2}, \varphi, \ln 2,$ or $\pi$. Ternary `1` in $e$, ternary `1` in $2e$, both outer trits of $e$, and prescribed ternary digits of $\varphi$ and $\sqrt{2}$ (`OB-02`, `OB-06`–`OB-08`, `OB-11`–`OB-13`, `OB-16`–`OB-18`; `BC-01`, `BC-04`, `BC-08`, `BC-09`, `BC-16`) remain **`Open`**, with zero benchmark status changes.

What **is** established unconditionally here (`Paper proof` + exact zero-float `Finite certificate` in [wildcard.py](wildcard.py), `222,920` exact integer and rational checks replayed in normal and `-O` optimized modes on the authorized Linux verification host with identical stdout bytes and zero external inputs):

1. **Route 1 (Zeckendorf–Cantor Gap Lock, Pisano-8 Duality, and Rare-Event Local Triggers for $\varphi$ and $2\varphi = 1 + \sqrt{5}$ in Base $3$):**
   - **Exact Signed Zeckendorf Fractional-Part Law & Cantor-Gap Separation (Theorem 1.1):** For every integer $M \ge 1$, $\{M\varphi\}$ is given without approximation error by the alternating $\varphi^{-j}$ sum over the canonical Zeckendorf support $S(M)$, partitioned strictly at $\varphi^{-2}$ by the parity of the least occupied Fibonacci index $k(M) = \min S(M)$. Three exact integer-square inequalities (`3481 < 3645 < 3721`, `25 < 45 < 49`, `32761 < 32805 < 33124`) prove that the Zeckendorf thresholds $\varphi^{-4}$, $\varphi^{-2}$, and $1 - \varphi^{-3}$ fall **strictly inside middle-thirds Cantor gaps** ($I_{01}$, $I_1$, and $I_{2021}$). Consequently, every one of the $16$ length-$4$ Cantor sub-cylinders $\{0, 2\}^4$ locks the parity and threshold class of $k(3^n)$ with zero boundary ambiguity.
   - **Necessary `{2, 3}` Gate, All-Index Window Hit, Pisano-8 Balance, and Carry-Resolved Outer-Trit Transfer (Theorem 1.2):** Every occurrence of $d_{n+1}(\varphi; 3) = 1$ forces $k(3^n) \in \{2, 3\}$ ($k(3^n) \ge 5$ odd forces `0`; $k(3^n) \ge 4$ even forces `2`), while a finite 6-bit local Zeckendorf trigger on $3^n$ (requiring zero positive-density assumption and capturing `137/156` actual `1`s of $\varphi$ on $0 \le n \le 400$ with zero false positives) forces $d_{n+1}(\varphi; 3) = 1$. The identical trigger applied to $2 \cdot 3^n$ forces $d_{n+1}(2\varphi; 3) = 1$ (`111/126` actual `1`s on $0 \le n \le 400$) and transfers with all carries resolved to **both named outer trits `0` and `2` of $\varphi$** via `GF-502`. Unconditionally, $k(3^j) \in \{2, 3\}$ occurs in every window $[n, n + \lceil(3n+1)/2\rceil]$ for $n \ge 1$ (self-contained, zero external inputs) and in $[n, 2n-1]$ for every $n \ge 3$ (via Phase 67 doubling).
   - **Sharp Counterexamples & Exact Missing Hypothesis (§1.3–§1.4):** While $k(3^j) \in \{2, 3\}$ is forced in every doubling window, the `{2, 3}` gate splits across the trit boundaries $1/3$ and $2/3$. Moreover, the asymmetric irrational subshift $\{2022, 22\}^\omega$ omits ternary `1` **and** completely avoids the entire $k = 2$ interval $(\varphi^{-2}, 3 - \sqrt{5})$, while every `0` in $\{2022, 22\}^\omega$ forces a `1` in $2x$. Theorem 1.3 isolates the exact single-inequality Zeckendorf tail threshold on $3^n$ equivalent to infinite recurrence of `1` in $\varphi$.

2. **Route 2 ($2$-Adic Half-Period $+1/2$ Shift Rigidity & Exponential Window Crossover for $e$ and $2e$ in Base $3$, plus Base-$6$ Zero-Carry Factorization):**
   - **$2$-Adic Half-Period $+1/2$ Law & Positive Periodic `1`-Frequency in Every Even Taylor Model (Theorem 2.1):** Whenever $D = 2^a M_{\text{odd}}$ satisfies $a \ge 4$, $\gcd(M_{\text{odd}}, 6) = 1$, and $v_2(\operatorname{ord}_{M_{\text{odd}}}(3)) \le a - 3$, Lifting-the-Exponent and CRT give $3^{L/2} \equiv 1 + 2^{a-1} M_{\text{odd}} \pmod D$, so shifting by half a base-$3$ period translates every fractional residue by $+1/2 \pmod 1$. Deterministic carry alternation proves $\mathcal{C}_{3, \{0,2\}} \cap (\mathcal{C}_{3, \{0,2\}} + 1/2 \bmod 1) = \{1/4, 3/4\}$ and forces digit `1` within $\{j+1, j+2, j+1+L/2, j+2+L/2\}$ at every non-alternating pair (`00`, `22`, or `1`). Because $A_{2m}$ is odd and $\max_{5 \le p \le 2m} v_2(p-1) \le \lfloor \log_2(2m-1) \rfloor \le v_2((2m)!) - v_2(s) - 3$ for all even $2m \ge 8$ ($s \in \{1, 2\}$), **every** even Taylor partial sum $S_{2m}$ of $e$ and $2 S_{2m}$ of $2e$ ($2m \ge 8$) has strictly positive periodic `1`-frequency $\ge \frac{1}{2(\lfloor \log_3 D_{2m,s} \rfloor + 3)} > 0$. A **Two-Ones Carry-Immunity Lemma** transfers any two `1`s inside the factorial agreement window $[A, K_{2m}(s)]$ unconditionally to $s \cdot e$ (and for $s = 2$ to both outer trits `0, 2` of $e$ via `GF-502`).
   - **Exponential Crossover at $2m = 8$, Unslackened Factorial-Prefix Counterexamples, and Base-$6$ Zero-Carry Alignment (Theorems 2.2–2.3 & §2.4):** At $2m = 6$, $H_{6,1} = 2 < K_6(1) = 6$ fits inside the true window and directly certifies carry-immune `1`s of $e$ at fractional places $3, 4, 6$. Exactly at $2m = 8$, $H_{8,1} = 48 > K_8(1) = 10$ crosses above the agreement window, diverging as $2^{2m - O(\log m)} \gg \frac{2m \ln(2m)}{\ln 3}$. We prove that for **every** `1`-free irrational $x_* \in 2 + \mathcal{C}_{3, \{0,2\}}$, its odd-numerator factorial approximants $\tilde{S}_{2m} = \tilde{A}_{2m}/(2m)!$ obey $0 < x_* - \tilde{S}_{2m} \le 2/(2m)!$ and the **full** half-period $+1/2$ law at every even $2m \ge 8$, yet $x_*$ has zero `1`s forever. Separately, in composite base $6 = 2 \cdot 3$, Theorem 2.3 proves that multipliers $2$ and $3$ are exact zero-carry $2$-block sliding-window automata satisfying $\mathcal{T}_2 \circ \mathcal{T}_3 = \mathcal{T}_3 \circ \mathcal{T}_2 = \sigma$, resolving carry and coset ambiguities back to $x$.

---

## 0. Protocol, Baseline Pin, and Claim Ledger

**Anti-anchoring & baseline compliance.** Both mathematical approaches (algebraic Zeckendorf/transducer rigidity and analytic factorial-period/half-shift rigidity) were chosen independently before reading **only** Sections 1–3, E3, and 11–12 of Brief.md (archived separately) (Sections 4–8, E1–E2, and 10 were never read). Repository inspection was strictly read-only at commit `2637db3b8255e4ab45e32ef093d5310ae35d345d` (`research/phase-67-recurring-digits`). Cross-model review is internal AI review and is not independent human peer review.

| ID | Precise claim | Input pin & closest prior art | First new step | Scope & Evidence | Verdict & adversarial challenge |
|---|---|---|---|---|---|
| **W-1** | Exact signed `{Mφ}` Zeckendorf formula + Cantor-gap integer-square lock (`3481 < 3645 < 3721`, `25 < 45 < 49`, `32761 < 32805 < 33124`) on all $16$ cylinders `{0, 2}^4` | `2637db3b`; `CC-07` (unsigned `‖Mφ‖` bounds), Barnoff–Bright–Shallit 2024 (`arXiv:2405.02727`, base-$b$ DFA) | Exact signed parity split at $\varphi^{-2}$ and strict inclusion of $\varphi^{-4}, \varphi^{-2}, 1-\varphi^{-3}$ in middle-thirds Cantor gaps | All $M \ge 1$; `Paper proof` + `Finite certificate` (`0` external inputs) | **Accepted.** Tested on all $1 \le M \le 2500$, all $16$ `{0,2}^4` cylinders, and $3^n, 2\cdot 3^n$ ($0 \le n \le 400$). |
| **W-2** | Necessary gate $d_{n+1}(\varphi;3)=1 \Rightarrow k(3^n)\in\{2,3\}$, all-$n$ window hit for $k(3^j)\in\{2,3\}$, Pisano-8 mod-$3$ readout, and 6-bit local triggers transferring from $2\cdot 3^n$ to outer trits `0, 2` of $\varphi$ | `2637db3b`; `CC-07`, `GF-502` (`ternary_min_outer_count`), Phase 67 `Q/Doubling.md` | Direct $F_{3n+2} > 3^n$ window descent into $(\varphi^{-4}, 1-\varphi^{-3})$, explicit 6-bit rare-event triggers, Pisano-8 negation pairing | $\varphi, 2\varphi$ in base $3$; `Paper proof` + `Finite certificate` (`0` external inputs) | **Accepted as reduction & structural law.** Does **not** prove `OB-02`; challenged by `{2022, 22}^\omega` (**W-3**). |
| **W-3** | Irrational subshift `{2022, 22}^\omega` omits trit `1` **and** avoids the entire $k=2$ interval $(\varphi^{-2}, 3-\sqrt{5})$, while every `0` forces trit `1` in $2x$; full 5-adversary suite | `2637db3b`; `GF-526` (`BA-280` `{02, 002}` control), `GF-502` | Asymmetric level-4 exclusion using $61/81 < 3-\sqrt{5} < 62/81$ + doubling image $2\cdot[26/81, 1/3) = [52/81, 2/3)$ | Rigorous limitation on `{2, 3}`-gate sufficiency; `Paper proof` + `Finite certificate` | **Accepted (refutes $k(3^n)=2$ necessity under `1`-omission).** Isolates exact tail threshold (Theorem 1.3). |
| **W-4** | $2$-adic LTE/CRT half-period $+1/2$ shift law for $D=2^a M_{\text{odd}}$, $\mathcal{C}_{3,\{0,2\}} \cap (\mathcal{C}_{3,\{0,2\}}+1/2)=\{1/4,3/4\}$, positive periodic `1`-frequency in all even Taylor sums $S_{2m,s}$ ($2m\ge 8, s\in\{1,2\}$), and Two-Ones Carry-Immunity transfer | `2637db3b`; `CC-09` (Taylor numerator periodicity), `GF-492` ($+1/2$ discrepancy floor), Phase 67 `A/Suffix.lean` (signed 1-trit loss) | Proof that $v_2(\operatorname{ord}_{M_{\text{odd}}}(3)) \le \lfloor\log_2(2m-1)\rfloor \le a-3$ forces $3^{L/2}\equiv 1+2^{a-1}M_{\text{odd}}$ and `00`/`22` $\Rightarrow$ `1` | All even $2m \ge 8$ for $e$ and $2e$; `Paper proof` + `Finite certificate` (`0` external inputs) | **Accepted for rational Taylor models & conditional transfer.** Does **not** prove `OB-16`; challenged by **W-5**. |
| **W-5** | Exact crossover at $2m=8$ ($H_{6,1}=2 < K_6(1)=6$ vs $H_{8,1}=48 > K_8(1)=10$) and odd-numerator factorial counterexamples $\tilde{S}_{2m}$ shadowing arbitrary $x_* \in 2 + \mathcal{C}_{3,\{0,2\}}$ within $2/(2m)!$ while obeying the full $+1/2$ shift law | `2637db3b`; Phase 67 `T2/proof.md` & `X/proof.md` (factorial/Padé window limitations) | Explicit odd-numerator approximation preserving $v_2(\tilde{D}_{2m})=v_2((2m)!)$ and full half-period $+1/2$ rigidity on `1`-free limits | Rigorous limitation on uninitialized factorial-period proofs; `Paper proof` + `Finite certificate` | **Accepted (refutes direct periodic-density limit transfer).** Isolates short-window criterion (Theorem 2.4). |
| **W-6** | Base-$6$ zero-carry $2$-block automata $\mathcal{T}_2, \mathcal{T}_3$ with $\mathcal{T}_2 \circ \mathcal{T}_3 = \mathcal{T}_3 \circ \mathcal{T}_2 = \sigma$ and exact 2-digit inverse pin back to $d_{j+1}(x; 6)$ | `2637db3b`; `GF-490`, `GF-529`, `GF-535` | Zero-carry mixed-radix $(2,3)$ decomposition of single-digit vs 2-digit inverse preimages | All irrationals $x$ in base $6$; `Paper proof` + `Finite certificate` (`0` external inputs) | **Accepted.** Demonstrates exact alignment/coset barrier for single-digit transfer in composite bases. |

---

## 1. Route 1 · Zeckendorf–Cantor Locks and Pisano-8 Duality for $\varphi$ and $2\varphi$

Throughout §1, set $\varphi = (1 + \sqrt{5})/2$, $F_0 = 0, F_1 = 1, F_{j+1} = F_j + F_{j-1}$, and write fractional ternary digits of irrational $x$ one-based as $d_{n+1}(x; 3) = \lfloor 3\{3^n x\} \rfloor$ ($n \ge 0$). Every integer $M \ge 1$ has a unique canonical Zeckendorf representation
```math
M = \sum_{j \ge 2} \varepsilon_j(M) F_j, \qquad \varepsilon_j(M) \in \{0, 1\}, \quad \varepsilon_j(M)\varepsilon_{j+1}(M) = 0,
```
with finite non-empty support $S(M) = \{j \ge 2 : \varepsilon_j(M) = 1\}$ and least occupied index $k(M) = \min S(M) \ge 2$.

### 1.1. Exact signed fractional-part law and Cantor-gap separation

**Theorem 1.1 (`Paper proof` + `Finite certificate`, zero external inputs).**
1. *For every integer $M \ge 1$, set*
   ```math
   \Delta(M) = \sum_{j \ge 2} (-1)^{j-1} \varepsilon_j(M) \varphi^{-j} .
   ```
   *If $k(M)$ is odd, then $0 < \Delta(M) < \varphi^{-2}$, $\lfloor M\varphi \rfloor = \sum_{j \in S(M)} F_{j+1}$, and $\{M\varphi\} = \Delta(M) \in (0, \varphi^{-2})$ (with $\{M\varphi\} \in (0, \varphi^{-4})$ whenever $k(M) \ge 5$ is odd). If $k(M)$ is even, then $-\varphi^{-1} < \Delta(M) < -\varphi^{-3}$, $\lfloor M\varphi \rfloor = \sum_{j \in S(M)} F_{j+1} - 1$, and $\{M\varphi\} = 1 + \Delta(M)$ satisfies $\{M\varphi\} \in (\varphi^{-2}, 1 - \varphi^{-3})$ when $k(M) = 2$ and $\{M\varphi\} \in (1 - \varphi^{-3}, 1)$ when $k(M) \ge 4$ is even.*
2. *The three threshold constants $\varphi^{-4} = (7 - 3\sqrt{5})/2$, $\varphi^{-2} = (3 - \sqrt{5})/2$, and $1 - \varphi^{-3} = 3 - \sqrt{5}$ lie strictly inside middle-thirds Cantor gaps:*
   ```math
   \frac{1}{9} < \varphi^{-4} < \frac{2}{9}, \qquad \frac{1}{3} < \varphi^{-2} < \frac{2}{3}, \qquad \frac{61}{81} < 1 - \varphi^{-3} < \frac{62}{81} .
   ```
3. *Consequently, for every $y \in \mathcal{C}_{3, \{0,2\}}$ (any real in $[0, 1]$ omitting ternary digit `1` in its canonical expansion), its length-$4$ ternary prefix $w \in \{0, 2\}^4$ lies in a closed Cantor sub-cylinder $[L_w, L_w + 1/81]$ strictly disjoint from $\{\varphi^{-4}, \varphi^{-2}, 1 - \varphi^{-3}\}$: the $4$ prefixes `00**` lie in $[0, 1/9] \subset [0, \varphi^{-4})$; the $4$ prefixes `02**` lie in $[2/9, 1/3] \subset (\varphi^{-4}, \varphi^{-2})$; the $3$ prefixes `2000`, `2002`, `2020` lie in $[2/3, 61/81] \subset (\varphi^{-2}, 1 - \varphi^{-3})$; and the $5$ prefixes `2022`, `22**` lie in $[62/81, 1] \subset (1 - \varphi^{-3}, 1]$.*

*Proof.* By Binet's formula and $\varphi \cdot (-\varphi^{-1}) = -1$, $F_j \varphi - F_{j+1} = (-1)^{j-1}\varphi^{-j}$ for every $j \ge 1$ (induction: at $j = 1$, $\varphi - 1 = \varphi^{-1}$; at $j = 2$, $\varphi - 2 = -\varphi^{-2}$; summing $(j-1)$ and $j$ gives $F_{j+1}\varphi - F_{j+2} = (-1)^{j-2}\varphi^{-(j-1)} + (-1)^{j-1}\varphi^{-j} = (-1)^{j-2}\varphi^{-(j-1)}(1 - \varphi^{-1}) = (-1)^j \varphi^{-(j+1)}$). Summing over $j \in S(M)$ gives $M\varphi - \sum_{j \in S(M)} F_{j+1} = \Delta(M)$.

Let $k = k(M) \ge 2$, so $\varepsilon_k = 1$ and $\varepsilon_{k+1} = 0$ by Zeckendorf non-adjacency.
- If $k$ is **odd**, the leading term of $\Delta(M)$ is $+\varphi^{-k}$. The positive tail beyond $k$ is at most $\sum_{r \ge 1} \varphi^{-(k+2r)} = \varphi^{-(k+2)}/(1 - \varphi^{-2}) = \varphi^{-(k+1)}$, so $\Delta(M) < \varphi^{-k} + \varphi^{-(k+1)} = \varphi^{-(k-1)}$ (strictly, since $S(M)$ is finite). The negative tail starts no earlier than $j = k + 3$ (even) and has magnitude at most $\sum_{r \ge 1} \varphi^{-(k+1+2r)} = \varphi^{-(k+2)}$, so $\Delta(M) > \varphi^{-k} - \varphi^{-(k+2)} = \varphi^{-(k+1)} > 0$. In particular, $k \ge 3$ odd gives $\Delta(M) \in (\varphi^{-(k+1)}, \varphi^{-(k-1)}) \subseteq (0, \varphi^{-2})$, and for $k \ge 5$ odd gives $\{M\varphi\} = \Delta(M) \in (0, \varphi^{-4})$.
- If $k$ is **even**, the leading term is $-\varphi^{-k}$. By the exact same geometric-series majorants on finite non-adjacent supports, the positive tail starts no earlier than $j = k + 3$ (odd) with sum $< \varphi^{-(k+2)}$, and the negative additional tail is $> -\varphi^{-(k+1)}$. Thus $-\varphi^{-(k-1)} < \Delta(M) < -\varphi^{-(k+1)} < 0$. Hence $\{M\varphi\} = 1 + \Delta(M) \in (1 - \varphi^{-(k-1)}, 1 - \varphi^{-(k+1)})$. For $k = 2$, $\{M\varphi\} \in (1 - \varphi^{-1}, 1 - \varphi^{-3}) = (\varphi^{-2}, 1 - \varphi^{-3})$; for $k \ge 4$ even, $\{M\varphi\} > 1 - \varphi^{-3}$.

For (2), clear denominators by positive integers and square positive terms:
- $\frac{1}{9} < \frac{7 - 3\sqrt{5}}{2} < \frac{2}{9} \Longleftrightarrow 59 < 27\sqrt{5} < 61 \Longleftrightarrow 3481 < 3645 < 3721$.
- $\frac{1}{3} < \frac{3 - \sqrt{5}}{2} < \frac{2}{3} \Longleftrightarrow 5 < 3\sqrt{5} < 7 \Longleftrightarrow 25 < 45 < 49$.
- $\frac{61}{81} < 3 - \sqrt{5} < \frac{62}{81} \Longleftrightarrow 181 < 81\sqrt{5} < 182 \Longleftrightarrow 32761 < 32805 < 33124$.

For (3), any $y = \sum_{i=1}^\infty d_i 3^{-i}$ with $d_i \in \{0, 2\}$ and $(d_1, d_2, d_3, d_4) = w$ satisfies $L_w \le y \le L_w + \sum_{i=5}^\infty 2 \cdot 3^{-i} = L_w + 1/81$. Comparing $L_{0022} + 1/81 = 1/9 < \varphi^{-4} < 2/9 = L_{0200}$, $L_{0222} + 1/81 = 1/3 < \varphi^{-2} < 2/3 = L_{2000}$, and $L_{2020} + 1/81 = 61/81 < 3 - \sqrt{5} < 62/81 = L_{2022}$ completes the partition. $\square$

### 1.2. Necessary `{2, 3}` gate, rare-event 6-bit triggers, Pisano-8 balance, and all-index windows

**Theorem 1.2 (`Paper proof` + `Finite certificate`, zero external inputs).**
1. **(Necessary `{2, 3}` Gate.)** *For every integer $n \ge 0$:*
   - *if $k(3^n) \ge 5$ is odd, then $d_{n+1}(\varphi; 3) = 0$;*
   - *if $k(3^n) \ge 4$ is even, then $d_{n+1}(\varphi; 3) = 2$;*
   - *consequently, $d_{n+1}(\varphi; 3) = 1 \Longrightarrow k(3^n) \in \{2, 3\}$.*
   *The identical implications hold with $(2\varphi, 2 \cdot 3^n)$ in place of $(\varphi, 3^n)$.*
2. **(Finite 6-Bit Rare-Event Sufficient Triggers & Outer-Trit Carry Transfer.)** *For any integer $M \ge 1$, define the local low-Zeckendorf predicate*
   ```math
   \mathcal{T}_{\text{loc}}(M) \;\Longleftrightarrow\; \Big(\varepsilon_2(M) = 1 \land \big(\varepsilon_4(M) = 1 \lor \varepsilon_5(M) + \varepsilon_7(M) = 0\big)\Big) \;\lor\; \Big(k(M) = 3 \land \varepsilon_5(M) = 1 \land \varepsilon_7(M) = 1\Big) .
   ```
   *Then $\mathcal{T}_{\text{loc}}(3^n) \Longrightarrow d_{n+1}(\varphi; 3) = 1$, and $\mathcal{T}_{\text{loc}}(2 \cdot 3^n) \Longrightarrow d_{n+1}(2\varphi; 3) = d_{n+1}(\sqrt{5}; 3) = 1$. Moreover, by the kernel-verified carry-alternation inequality $\min(C_0(N; \varphi), C_2(N; \varphi)) \ge \lfloor C_1(N; 2\varphi)/2 \rfloor$ (`GF-502`), if $\mathcal{T}_{\text{loc}}(2 \cdot 3^n)$ holds for infinitely many $n$ (regardless of how sparse or zero-density those $n$ are), then **both named outer trits `0` and `2` recur infinitely often in $\varphi$ itself**.*
3. **(Unconditional All-Index `{2, 3}` Window Theorem.)** *With zero external inputs, for **every** integer $n \ge 1$ there exists $j \in \mathbb{Z}$ with $n \le j \le n + \lceil(3n + 1)/2\rceil$ such that $k(3^j) \in \{2, 3\}$. Combining the adjacent-change lemma below with Phase 67's effective doubling theorem (`reviews/phase67/Q/Doubling.md`) sharpens this window to $n \le j \le 2n - 1$ for **every** $n \ge 3$.*
4. **(3-Adic Pisano-8 Negation Balance.)** *For $N = 3^{n+1}$ ($n \ge 0$) and $0 \le r \le 3$, set $\delta_r(N) = \#\{j \in S(N) : j \equiv r \pmod 8\} - \#\{j \in S(N) : j \equiv r + 4 \pmod 8\}$. Then*
   ```math
   \delta_3(3^{n+1}) \equiv \delta_1(3^{n+1}) + \delta_2(3^{n+1}) \pmod 3, \qquad d_{n+1}(\varphi; 3) \equiv \delta_0(3^{n+1}) + \delta_1(3^{n+1}) - \delta_2(3^{n+1}) - \mathbf{1}_{k(3^{n+1}) \text{ even}} \pmod 3 .
   ```

*Proof.*
**(1)** By Theorem 1.1, $k(M) \ge 5$ odd gives $\{M\varphi\} < \varphi^{-4} < 2/9 < 1/3$, and $k(M) \ge 4$ even gives $\{M\varphi\} > 1 - \varphi^{-3} > 61/81 > 2/3$. Taking $M = 3^n$ and $M = 2 \cdot 3^n$ (noting $\{2 \cdot 3^n \varphi\} = \{3^n(2\varphi)\} = \{3^n \sqrt{5}\}$ for $n \ge 0$) yields both claims.

**(2)** Check the three branches of $\mathcal{T}_{\text{loc}}(M)$:
- If $\varepsilon_2 = 1$, Theorem 1.1 already gives $\{M\varphi\} > \varphi^{-2} > 1/3$.
  - Subcase $\varepsilon_2 = \varepsilon_4 = 1$: non-adjacency forces $\varepsilon_3 = \varepsilon_5 = 0$, so $\Delta(M) < -\varphi^{-2} - \varphi^{-4} + \sum_{r \ge 1} \varphi^{-(5+2r)} = -\varphi^{-2} - \varphi^{-4} + \varphi^{-6} = -\varphi^{-2} - \varphi^{-5}$. Thus $\{M\varphi\} = 1 + \Delta(M) < \varphi^{-1} - \varphi^{-5} = \frac{\sqrt{5}-1}{2} - \frac{5\sqrt{5}-11}{2} = 5 - 2\sqrt{5}$. Since $2/3 - (5 - 2\sqrt{5}) = (6\sqrt{5} - 13)/3 > 0$ ($180 > 169$), $\{M\varphi\} < 2/3$.
  - Subcase $\varepsilon_2 = 1$ and $\varepsilon_5 = \varepsilon_7 = 0$: again $\varepsilon_3 = 0$, so positive terms in $\Delta(M)$ start no earlier than $j = 9$ (odd), giving $\Delta(M) < -\varphi^{-2} + \sum_{r \ge 1} \varphi^{-(7+2r)} = -\varphi^{-2} + \varphi^{-8}$. Thus $\{M\varphi\} < \varphi^{-1} + \varphi^{-8} = \frac{\sqrt{5}-1}{2} + \frac{47 - 21\sqrt{5}}{2} = 23 - 10\sqrt{5}$. Since $2/3 - (23 - 10\sqrt{5}) = (30\sqrt{5} - 67)/3 > 0$ ($4500 > 4489$), $\{M\varphi\} < 2/3$.
- If $k(M) = 3$ and $\varepsilon_5 = \varepsilon_7 = 1$: Theorem 1.1 gives $\{M\varphi\} < \varphi^{-2} < 2/3$. Non-adjacency forces $\varepsilon_2 = \varepsilon_4 = \varepsilon_6 = \varepsilon_8 = 0$, so negative terms in $\Delta(M)$ start no earlier than $j = 10$ (even). Using $\varphi^{-3} = \sqrt{5} - 2$, $\varphi^{-5} = (5\sqrt{5} - 11)/2$, $\varphi^{-7} = (13\sqrt{5} - 29)/2$, and $\varphi^{-9} = 17\sqrt{5} - 38$, we obtain
  $$\{M\varphi\} = \Delta(M) > \varphi^{-3} + \varphi^{-5} + \varphi^{-7} - \varphi^{-9} = (\sqrt{5} - 2) + (9\sqrt{5} - 20) - (17\sqrt{5} - 38) = 16 - 7\sqrt{5}.$$
  Since $(16 - 7\sqrt{5}) - 1/3 = (47 - 21\sqrt{5})/3 > 0$ ($47^2 = 2209 > 2205 = 441 \times 5$), $\{M\varphi\} \in (1/3, 2/3)$.

The transfer from $d_{n+1}(2\varphi; 3) = 1$ to both outer trits `0` and `2` of $\varphi$ is already kernel-verified in `NormalityChecker.Phase56ClassicalRecurrence.ternary_min_outer_count` (`GF-502`), which handles all carry transitions $c_n = \lfloor 2\{3^n \varphi\} \rfloor \in \{0, 1\}$ exactly.

**(3)** First note $F_{m+3} = 2F_{m+1} + F_m > 3F_m$ for all $m \ge 2$; from $F_5 = 5 > 3^1$, induction gives $F_{3n+2} > 3^n$ for all $n \ge 1$, whence $k(3^n) \le 3n + 1$.
Now fix $n \ge 1$ and suppose $k(3^j) \ge 4$ for all $n \le j \le n + T$ with $T = \lceil(3n+1)/2\rceil$.
- **Case A ($k(3^n) \ge 5$ odd):** By Theorem 1.1, $\{3^n \varphi\} > \varphi^{-(k(3^n)+1)} \ge \varphi^{-(3n+2)}$. Whenever $k(3^j) \ge 5$ is odd, $\{3^j \varphi\} < \varphi^{-4}$, so multiplying by $3$ does not wrap mod $1$: $\{3^{j+1}\varphi\} = 3\{3^j\varphi\} < 3\varphi^{-4}$. Since $3\varphi^{-4} = 3(7 - 3\sqrt{5})/2 < 1 - \varphi^{-3} = 3 - \sqrt{5}$ ($21 - 9\sqrt{5} < 6 - 2\sqrt{5} \iff 15 < 7\sqrt{5} \iff 225 < 245$), $\{3^{j+1}\varphi\}$ cannot enter the even-$k \ge 4$ region $(1 - \varphi^{-3}, 1)$. Since $k(3^{j+1}) \notin \{2, 3\}$ by assumption, $k(3^{j+1})$ must again be $\ge 5$ odd! Inductively $\{3^{n+t}\varphi\} = 3^t \{3^n\varphi\} > 3^t \varphi^{-(3n+2)}$ for all $0 \le t \le T$. Using $3 > \varphi^2$ ($9 > \frac{3+\sqrt{5}}{2}$), at $t = T - 1 \ge \frac{3n-1}{2}$ we already get $\{3^{n+T-1}\varphi\} > \varphi^{2(T-1) - 3n - 2} \ge \varphi^{-3} > \varphi^{-4}$, contradicting $k(3^{n+T-1}) \ge 5$ odd!
- **Case B ($k(3^n) \ge 4$ even):** Set $u_j = 1 - \{3^j \varphi\} \in (\varphi^{-(3n+2)}, \varphi^{-3})$ at $j = n$. If $u_j \in (2/9, \varphi^{-3})$, then $\{3^j\varphi\} \in (1 - \varphi^{-3}, 7/9)$, so $\{3^{j+1}\varphi\} = 3\{3^j\varphi\} - 2 \in (7 - 3\sqrt{5}, 1/3) = (2\varphi^{-4}, 1/3) \subset (\varphi^{-4}, \varphi^{-2})$ (noting $\{3^j\varphi\} \ne 3 - \sqrt{5}$ because $(3^j + 2)\varphi \notin \mathbb{Z}$), forcing $k(3^{j+1}) = 3$ immediately in $1$ step! Otherwise $u_j < 2/9$ (as $u_j \ne 2/9$ by irrationality), so $u_{j+1} = 1 - \{3^{j+1}\varphi\} = 3 u_j < 2/3$. If $u_{j+1} \in (1/3, 2/3)$ then $\{3^{j+1}\varphi\} \in (1/3, 2/3)$ forces $k(3^{j+1}) \in \{2, 3\}$; if $u_{j+1} \in [\varphi^{-3}, 1/3)$ then $\{3^{j+1}\varphi\} \in (2/3, 1 - \varphi^{-3}]$ forces $k(3^{j+1}) = 2$; if $u_{j+1} \in (2/9, \varphi^{-3})$ the next step forces $k(3^{j+2}) = 3$. Thus $u_{j+1} < 2/9$ must persist with $u_{n+t} = 3^t u_n > 3^t \varphi^{-(3n+2)}$. At $t = T - 1 \ge \frac{3n-1}{2}$, $u_{n+T-1} > \varphi^{-3} > 2/9$, so at most one further step ($n + T$) forces $k(3^j) \in \{2, 3\}$.

For the $[n, 2n-1]$ sharpening ($n \ge 3$): at **any** adjacent ternary change $d_{j+1}(\varphi; 3) \ne d_{j+2}(\varphi; 3)$ ($n \le j \le 2n - 2$, guaranteed by Phase 67 `Q/Doubling.md`), if either trit is `1` then $k(3^j) \in \{2, 3\}$ or $k(3^{j+1}) \in \{2, 3\}$ by (1); if $(d_{j+1}, d_{j+2}) = (0, 2)$ then $\{3^j\varphi\} \in [2/9, 1/3) \subset (\varphi^{-4}, \varphi^{-2})$ gives $k(3^j) = 3$; if $(d_{j+1}, d_{j+2}) = (2, 0)$ then $\{3^j\varphi\} \in [2/3, 7/9)$, so either $\{3^j\varphi\} < 3 - \sqrt{5}$ ($k(3^j) = 2$) or $\{3^j\varphi\} \in (3 - \sqrt{5}, 7/9)$ ($k(3^{j+1}) = 3$, proved above). In every case $\{j, j+1\} \subseteq [n, 2n-1]$ hits $k \in \{2, 3\}$.

**(4)** Modulo $3$, $(F_r, F_{r+1})$ has Pisano period $8$ with $(F_{r+4}, F_{r+5}) \equiv -(F_r, F_{r+1}) \pmod 3$ and $(F_0, F_1), (F_1, F_2), (F_2, F_3), (F_3, F_4) \equiv (0, 1), (1, 1), (1, -1), (-1, 0) \pmod 3$. Thus for $N = 3^{n+1}$, $0 \equiv N = \sum_{j \in S(N)} F_j \equiv \delta_1 + \delta_2 - \delta_3 \pmod 3$, and $d_{n+1}(\varphi; 3) \equiv \lfloor 3^{n+1}\varphi \rfloor = \sum_{j \in S(N)} F_{j+1} - \mathbf{1}_{k(N)\text{ even}} \equiv \delta_0 + \delta_1 - \delta_2 - \mathbf{1}_{k(N)\text{ even}} \pmod 3$. $\square$

### 1.3. Adversarial countermodels and the `{2022, 22}` asymmetry

We test five distinct adversarial examples (all certified in [wildcard.py](wildcard.py)) against any attempt to promote Theorem 1.2's `{2, 3}` gate or Pisano-8 balance directly to recurrence of ternary `1`:

1. **Alternating `02` rational orbit ($x = 1/4 = 0.\overline{02}_3$):** Visits $[2/9, 1/3) \subset (\varphi^{-4}, \varphi^{-2})$ ($k = 3$ zone) and $[2/3, 7/9)$ (`2020`, $k = 2$ zone) at every step while omitting `1`.
2. **Ternary image of a binary normal sequence on $\{0, 2\}$:** Maps binary Champernowne / Borel-normal bits via $0 \mapsto 0, 1 \mapsto 2$. It has full topological entropy $\log 2$ on $\{0, 2\}^\omega$, satisfies every doubling-window change theorem, visits **both** the $k = 3$ avoiding sub-zone $A_3 = [2/9, 1/3)$ (frequency $1/4$) and the $k = 2$ avoiding sub-zone $A_2 = [2/3, 3 - \sqrt{5})$ (`2000`, `2002`, `2020`, combined frequency $3/16$), yet omits digit `1` everywhere.
3. **Asymmetric irrational subshift $\{2022, 22\}^\omega$ (refuting $k(3^n) = 2$ recurrence under `1`-omission):** Consider any irrational $x$ whose fractional ternary expansion is an aperiodic concatenation of `2022` and `22` (for instance $w_1 w_2 \dots$ with $w_r = 2022$ if $r$ is a square and $22$ otherwise; rational periodic prototype $31/40 = 0.\overline{2022}_3$). Every shift of $x$ begins with `22**`, `2022`, or `0222`. By Theorem 1.1(3), **no** shift ever enters `2000`, `2002`, or `2020`, so $\{3^n x\}$ **completely avoids both digit `1` and the entire $k = 2$ interval $(\varphi^{-2}, 3 - \sqrt{5})$**! Conversely, at every `0` of $x \in \{2022, 22\}^\omega$, the tail begins `0222...`, placing $\{3^m x\} \in [26/81, 1/3)$ and forcing $\{2 \cdot 3^m x\} = 2\{3^m x\} \in [52/81, 2/3) \subset (1/3, 2/3)$, i.e., **$d_{m+1}(2x; 3) = 1$ at every zero of $x$**.
4. **Zero-frequency recurrent digit ($x = \sum_{r \ge 1} 3^{-r!}$):** Digit `1` recurs infinitely often at positions $r!$ with limiting frequency $0$ ($D_N(x; 3) \to 1$, $x \in K_3$). Notably, Theorem 1.2(2)'s local 6-bit trigger $\mathcal{T}_{\text{loc}}$ **does** detect arbitrarily sparse zero-frequency occurrences whenever they hit the interior sub-cylinders, unlike any positive-density discrepancy criterion.
5. **Balanced single digits with biased pairs ($x = 5/26 = 0.\overline{012}_3$):** Single ternary digits `0, 1, 2` have exact uniform frequency $1/3$ each, while $6$ of the $9$ pair frequencies vanish.

### 1.4. Exact missing arithmetic hypothesis for Route 1

**Proposition 1.3 (Exact Zeckendorf Tail Threshold, `Paper proof`).** *Ternary digit `1` recurs infinitely often in $\varphi$ if and only if for infinitely many $n \ge 0$, $k(3^n) \in \{2, 3\}$ and*
```math
\begin{cases}
\displaystyle \sum_{j \ge 5} (-1)^{j-1} \varepsilon_j(3^n) \varphi^{-j} > \frac{1}{3} - \varphi^{-3} = \frac{7 - 3\sqrt{5}}{3} \approx 0.097265, & \text{if } k(3^n) = 3, \\[10pt]
\displaystyle \sum_{j \ge 4} (-1)^{j-1} \varepsilon_j(3^n) \varphi^{-j} < \varphi^{-2} - \frac{1}{3} = \frac{7 - 3\sqrt{5}}{6} \approx 0.048633, & \text{if } k(3^n) = 2 .
\end{cases}
```
*Sufficiently, infinitely many $n$ satisfying the 6-bit local predicate $\mathcal{T}_{\text{loc}}(3^n)$ force `1` infinitely often in $\varphi$, and infinitely many $n$ satisfying $\mathcal{T}_{\text{loc}}(2 \cdot 3^n)$ force both `0` and `2` infinitely often in $\varphi$.*

---

## 2. Route 2 · $2$-Adic Half-Period $+1/2$ Rigidity and Factorial Crossover for $e$ and $2e$

We now turn to a genuinely independent analytic and $2$-adic mechanism on Euler's number $e = \sum_{k=0}^\infty \frac{1}{k!}$ and $2e$. Set $A_0 = 1$, $A_n = n A_{n-1} + 1$ so $S_{n, 1} = \sum_{k=0}^n \frac{1}{k!} = \frac{A_n}{n!}$, and for $s \in \{1, 2\}$ set $S_{n, s} = s S_{n, 1}$ with remainder $s R_n = s e - S_{n, s}$.

### 2.1. The $2$-adic half-period $+1/2$ shift law and positive periodic `1`-frequency

**Theorem 2.1 (`Paper proof` + `Finite certificate`, zero external inputs).**
1. **(Half-Period $+1/2$ Translation.)** *Let $D = 2^a M_{\text{odd}}$ with $a \ge 4$, $\gcd(M_{\text{odd}}, 6) = 1$, and $v_2(\operatorname{ord}_{M_{\text{odd}}}(3)) \le a - 3$. Then $L = \operatorname{ord}_D(3)$ is even and $3^{L/2} \equiv 1 + 2^{a-1} M_{\text{odd}} \pmod D$. Consequently, for every integer $U$ coprime to $D$ and every $j \ge 0$,*
   ```math
   \left\{ 3^{j + L/2} \frac{U}{D} \right\} = \left\{ \left\{ 3^j \frac{U}{D} \right\} + \frac{1}{2} \right\} .
   ```
2. **(Deterministic Carry-Alternation Uniqueness.)** *In base $3$, $\mathcal{C}_{3, \{0,2\}} \cap (\mathcal{C}_{3, \{0,2\}} + 1/2 \bmod 1) = \{1/4, 3/4\}$. Under the hypotheses of (1), for every $j \ge 0$, if the 2-trit block $(d_{j+1}, d_{j+2})(U/D; 3)$ is not `(0, 2)` or `(2, 0)` (i.e. contains `1`, `00`, or `22`), then at least one of the four positions $\{j+1, j+2, j+1+L/2, j+2+L/2\}$ in $U/D$ has ternary digit `1`. Since $D \ge 16 > 4$, $U/D$ cannot alternate `02` for more than $\lfloor \log_3 D \rfloor + 2$ places, so `1` occurs in $U/D$ with strictly positive limiting frequency at least $\frac{1}{2(\lfloor \log_3 D \rfloor + 3)} > 0$.*
3. **(Unconditional Application to All Even Taylor Sums of $e$ and $2e$.)** *For every even integer $n = 2m \ge 8$ and each $s \in \{1, 2\}$, write $S_{n, s} = \frac{U_{n, s}}{3^{L_{n,s}} D_{n, s}}$ in lowest terms ($\gcd(D_{n, s}, 3) = 1$). Then $D_{n, s} = 2^a M_{\text{odd}}$ satisfies $a = v_2(n!) - v_2(s) \ge 4$ and $v_2(\operatorname{ord}_{M_{\text{odd}}}(3)) \le \lfloor \log_2(n - 1) \rfloor \le a - 3$. Hence **every** even Taylor partial sum $S_{2m}$ of $e$ and $2 S_{2m}$ of $2e$ ($2m \ge 8$) obeys the exact half-period $+1/2$ shift law (after preperiod $L_{2m, s} \le v_3((2m)!)$) and has strictly positive periodic frequency of ternary digit `1`.*
4. **(Two-Ones Carry-Immunity Transfer.)** *For $n \ge 2$ and $s \in \{1, 2\}$, let $K_n(s)$ be the largest integer $K \ge 1$ such that $3^{K+1} s(n + 2) \le (n + 1) \cdot (n + 1)!$, so $0 < s e - S_{n, s} < 3^{-(K_n(s) + 1)}$ and $K_n(s) = \frac{n \ln n}{\ln 3} - O(n)$. If $S_{n, s}$ has at least **two** ternary `1`s in $[A, K_n(s)]$ (or one `1` at $j \in [A, K_n(s)]$ followed by at least one non-`2` trit in $[j+1, K_n(s)+1]$), then **$s \cdot e$ itself has a ternary digit `1` in $[A, K_n(s)]$** (and for $s = 2$, unboundedly many disjoint hits force both `0` and `2` infinitely often in $e$ via `GF-502`).*

*Proof.*
**(1)** By Lifting-the-Exponent, for $k \ge 1$, $v_2(3^k - 1) = 1$ if $k$ is odd and $v_2(k) + 2$ if $k$ is even. Hence $\operatorname{ord}_{2^a}(3) = 2^{a-2}$ ($a \ge 3$). Since $v_2(\operatorname{ord}_{M_{\text{odd}}}(3)) \le a - 3 < a - 2$, $L = \operatorname{lcm}(2^{a-2}, \operatorname{ord}_{M_{\text{odd}}}(3)) = 2^{a-2} T_{\text{odd}}$ with $T_{\text{odd}}$ odd. Thus $\operatorname{ord}_{M_{\text{odd}}}(3) \mid (L/2)$, giving $3^{L/2} \equiv 1 \pmod{M_{\text{odd}}}$. Because $L/2 = 2^{a-3} T_{\text{odd}}$ is even ($a \ge 4$) with $v_2(L/2) = a - 3$, LTE gives $v_2(3^{L/2} - 1) = a - 1$, so $3^{L/2} \equiv 1 + 2^{a-1} \pmod{2^a}$. Since $M_{\text{odd}}$ is odd, $1 + 2^{a-1} M_{\text{odd}} \equiv 1 + 2^{a-1} \pmod{2^a}$ and $\equiv 1 \pmod{M_{\text{odd}}}$, so CRT yields $3^{L/2} \equiv 1 + 2^{a-1} M_{\text{odd}} \pmod D$. Multiplying by $3^j U / D$ ($U$ odd) gives $3^{j+L/2} U / D = 3^j U / D + 3^j U / 2 \equiv 3^j U / D + 1/2 \pmod 1$.

**(2)** Write $1/2 = \sum_{m=1}^\infty 1 \cdot 3^{-m}$. When adding $0.\overline{1}_3$ to $y = 0.y_1 y_2 \dots_3$ ($y_m \in \{0, 2\}$) mod $1$ to get $z = 0.z_1 z_2 \dots_3$, let $C_m \in \{0, 1\}$ be the carry from place $m + 1$ into place $m$, so $y_m + 1 + C_m = 3 C_{m-1} + z_m$:
- If $y_m = 0$: $C_m = 0 \Rightarrow z_m = 1$; thus $z_m \ne 1$ forces $C_m = 1, z_m = 2, C_{m-1} = 0$.
- If $y_m = 2$: $C_m = 1 \Rightarrow z_m = 1$; thus $z_m \ne 1$ forces $C_m = 0, z_m = 0, C_{m-1} = 1$.
Hence avoiding `1` at two adjacent places $(m, m+1)$ in both $y$ and $z$ forces $C_m \ne C_{m+1}$ and therefore $(y_m, y_{m+1}) \in \{(0, 2), (2, 0)\}$! Globally, avoiding `1` forever forces $y \in \{0.\overline{02}_3, 0.\overline{20}_3\} = \{1/4, 3/4\}$. For $U/D$ with $D \ge 16$ ($\gcd(U, D) = 1$), $|\{3^j U/D\} - r/4| \ge 1/(4D)$ ($r \in \{1, 3\}$) since $D \nmid 4$, whereas $H$ alternating trits matching $r/4$ satisfy $|0.(02)^{H/2}\dots_3 - 1/4| \le \frac{3}{4} \cdot 3^{-H} < 3^{-H}$ (and similarly for $3/4$), so $3^H < 4D \implies H \le \lfloor \log_3(4D) \rfloor \le \lfloor \log_3 D \rfloor + 2$. Every window of length $\lfloor \log_3 D \rfloor + 3$ therefore contains a non-alternating pair and contributes at least one `1` across the two half-periods.

**(3)** For even $n = 2m$, $A_n = 1 + n(1 + (n-1)(1 + \dots)) \equiv 1 \pmod 2$, so $A_n$ is odd and $a = v_2(D_{n, s}) = v_2(n!) - v_2(s)$. Every prime $p \mid M_{\text{odd}}$ satisfies $5 \le p \le n$, so $\operatorname{ord}_{p^e}(3) \mid (p - 1)p^{e-1}$ with $p$ odd, giving $v_2(\operatorname{ord}_{p^e}(3)) \le v_2(p - 1) \le \lfloor \log_2(n - 1) \rfloor$. Since $\operatorname{ord}_{M_{\text{odd}}}(3) = \operatorname{lcm}_{p^e \parallel M_{\text{odd}}} \operatorname{ord}_{p^e}(3)$, its $2$-adic valuation is the **maximum** (not the sum!) over $p \mid M_{\text{odd}}$, bounded by $\lfloor \log_2(n - 1) \rfloor$. At $n = 8$: $v_2(8!) = 7$, so $a - 3 \ge 7 - 1 - 3 = 3 > 2 = \lfloor \log_2 7 \rfloor$. For $n = 10$: $v_2(10!) = 8 \implies a - 3 \ge 4 > 3 = \lfloor \log_2 9 \rfloor$. For all even $n \ge 12$: $v_2(n!) \ge \lfloor n/2 \rfloor + \lfloor n/4 \rfloor \ge \frac{3n - 6}{4}$, and $\frac{3n - 6}{4} - 4 \ge \log_2 n$ for all $n \ge 12$.

**(4)** Note $s R_n = s \sum_{k=n+1}^\infty \frac{1}{k!} < \frac{s}{(n+1)!}\sum_{r=0}^\infty (n+2)^{-r} = \frac{s(n+2)}{(n+1)(n+1)!} \le 3^{-(K_n(s)+1)}$ by definition of $K_n(s)$, and $s R_n > 0$. If $d_j(S_{n, s}; 3) = 1$ ($j \le K_n(s)$), then $\{3^{j-1} S_{n, s}\} \in [1/3, 2/3)$. Adding $0 < 3^{j-1} s R_n < 3^{-(K_n(s) - j + 2)}$ keeps $\{3^{j-1} s e\} > 1/3$, and can reach $2/3$ **only** if $\{3^{j-1} S_{n, s}\} > 2/3 - 3^{-(K_n(s) - j + 2)}$, which requires every trit of $S_{n, s}$ at places $j+1, \dots, K_n(s)+1$ to equal `2` (cf. the signed Padé analogue in `reviews/phase67/A/Suffix.lean`). If two positions $A \le j_1 < j_2 \le K_n(s)$ have digit `1` in $S_{n, s}$, place $j_2 \le K_n(s)$ has digit `1` $\ne 2$, so place $j_1$ cannot be followed solely by `2`s through $K_n(s)+1$; hence $d_{j_1}(s e; 3) = 1$ unconditionally. $\square$

### 2.2. Exponential crossover at $2m = 8$ and unslackened factorial-prefix counterexamples

| Even cut $2m$ | $v_3(D_{\text{pre}})$ | $a = v_2(D_{2m, 1})$ | Certified window $K_{2m}(1)$ | Exact base-$3$ period $L$ of $S_{2m, 1}$ | Half-period $H = L/2$ | Regime |
|---:|---:|---:|---:|---:|---:|---|
| `4` | `1` | `3` | `3` | `2` | `1` | $H < K$: inside true window |
| `6` | `2` | `4` | `6` | `4` | `2` | $H < K$: certifies `1`s of $e$ at places `3, 4, 6` |
| **`8`** | **`2`** | **`7`** | **`10`** | **`96`** | **`48`** | **$H > K$: exact crossover ($48 > 10$)** |
| `10` | `4` | `8` | `14` | `960` | `480` | $H \gg K$ |
| `12` | `5` | `10` | `19` | `3,840` | `1,920` | $H \gg K$ |
| `14` | `5` | `11` | `24` | `53,760` | `26,880` | $H \gg K$ |

At $2m = 6$, $S_{6, 1} = 1957/720 = 2 + 517/720$ has $K_6(1) = 6$, $H_{6, 1} = 2 < 6$, and three `1`s at fractional places `3, 4, 6` inside $[1, 6]$; Theorem 2.1(4) directly certifies carry-immune `1`s in $e = 2.20110112\dots_3$. At $2m = 8$, the $2$-adic lower bound $H_{2m, s} \ge 2^{a - 3} = 2^{2m - s_2(2m) - v_2(s) - 3}$ overtakes $K_{2m}(s) \sim \frac{2m \ln(2m)}{\ln 3}$ permanently.

**Theorem 2.2 (Factorial-Prefix & `1`-Free Limit Counterexamples, `Paper proof` + `Finite certificate`).**
1. **(Single-Cut Coprime Zero-Prefix Witness.)** *For every even $2m \ge 8$, $\tilde{S}_{2m}^{(0)} = \frac{2 \cdot (2m)! + 1}{(2m)!} = 2 + \frac{1}{(2m)!}$ has $\gcd(2(2m)! + 1, (2m)!) = 1$ and satisfies Theorem 2.1(1)–(2) with full $2$-adic valuation $a = v_2((2m)!)$, yet its first $\lfloor \log_3((2m)!) \rfloor = K_{2m}(1) - O(\log m)$ fractional ternary digits are identically `0`.*
2. **(Global `1`-Free Irrational Limit Shadowed by Half-Period-Rigid Odd Factorial Fractions.)** *Let $x_* \in 2 + \mathcal{C}_{3, \{0,2\}}$ be **any** irrational omitting ternary digit `1` at every fractional place (for instance $2 + \sum_{r=1}^\infty 2 \cdot 3^{-r!}$, or $2$ plus the ternary `{0, 2}` image of a binary normal real). For every even $2m \ge 8$, let $\tilde{A}_{2m}$ be the largest **odd** integer strictly less than $(2m)! \, x_*$, and set $\tilde{S}_{2m} = \tilde{A}_{2m}/(2m)!$. Then at **every** even $2m \ge 8$:*
   - *$0 < x_* - \tilde{S}_{2m} \le \frac{2}{(2m)!}$ (agreeing with $x_*$ across the factorial prefix $\lfloor \log_3((2m)!/6) \rfloor \sim \frac{2m \ln(2m)}{\ln 3}$);*
   - *the reduced coprime-to-$3$ denominator $\tilde{D}_{2m}$ of $\tilde{S}_{2m}$ has $v_2(\tilde{D}_{2m}) = v_2((2m)!)$ and $v_2(\operatorname{ord}_{\tilde{M}_{\text{odd}}}(3)) \le \lfloor \log_2(2m-1) \rfloor \le v_2(\tilde{D}_{2m}) - 3$, so **every** $\tilde{S}_{2m}$ obeys the exact half-period $+1/2$ shift law and has strictly positive periodic `1`-frequency — while the limit $x_*$ contains **zero** occurrences of ternary digit `1`.*

*Proof.* (1) $\gcd(2N + 1, N) = 1$, and $1/(2m)! < 3^{-\lfloor \log_3((2m)!) \rfloor}$. (2) Among the two consecutive integers $\lceil (2m)! x_* \rceil - 1$ and $\lceil (2m)! x_* \rceil - 2$ (strictly below $(2m)! x_*$ since $x_* \notin \mathbb{Q}$), one is odd, giving $0 < (2m)! x_* - \tilde{A}_{2m} < 2$. Since $\tilde{A}_{2m}$ is odd, no factor of $2$ cancels from $(2m)!$, and every prime dividing $\tilde{M}_{\text{odd}}$ is still $\le 2m - 1$, so the proof of Theorem 2.1(3) applies verbatim to $\tilde{S}_{2m}$ for every even $2m \ge 8$. $\square$

### 2.3. Composite-radix alignment & carry note: exact zero-carry factorization in base $6$

Addressing Section E3's higher-base alignment and multiplier-transfer requirement directly:

**Theorem 2.3 (Base-$6$ Zero-Carry Sliding-Block Factorization, `Paper proof` + `Finite certificate`).** *For every irrational $x$ in base $6$, multipliers $2$ and $3$ act on fractional digits $d_j = d_j(x; 6) \in \{0, \dots, 5\}$ ($j \ge 1$) with **zero long-range carry propagation** as $2$-letter sliding-block codes:*
```math
d_j(2x; 6) = \mathcal{T}_2(d_j, d_{j+1}) := 2(d_j \bmod 3) + \left\lfloor \frac{d_{j+1}}{3} \right\rfloor, \qquad d_j(3x; 6) = \mathcal{T}_3(d_j, d_{j+1}) := 3(d_j \bmod 2) + \left\lfloor \frac{d_{j+1}}{2} \right\rfloor .
```
*Their compositions satisfy $\mathcal{T}_2(\mathcal{T}_3(d_j, d_{j+1}), \mathcal{T}_3(d_{j+1}, d_{j+2})) = \mathcal{T}_3(\mathcal{T}_2(d_j, d_{j+1}), \mathcal{T}_2(d_{j+1}, d_{j+2})) = d_{j+1}$ identically on $\{0, \dots, 5\}^3$. A single prescribed digit $D = 3r + q$ ($r \in \{0, 1\}, q \in \{0, 1, 2\}$) at $d_j(3x; 6)$ resolves only the coset $d_j(x; 6) \equiv r \pmod 2$ and $d_{j+1}(x; 6) \in \{2q, 2q+1\}$ (and similarly a 3-element parity/threshold coset for $2x$), whereas an **adjacent pair** $(d_j(3x; 6), d_{j+1}(3x; 6)) = (3r_1 + q_1, 3r_2 + q_2)$ pins the single named digit $d_{j+1}(x; 6) = 2q_1 + r_2$ uniquely with zero carry ambiguity.*

*Proof.* Write $d_j = 3u_j + v_j$ ($u_j \in \{0,1\}, v_j \in \{0,1,2\}$); then $2 \sum_{j \ge 1} d_j 6^{-j} = u_1 + \sum_{j \ge 1} (2v_j + u_{j+1}) 6^{-j}$ with $0 \le 2v_j + u_{j+1} \le 5$, so irrationality of $2x$ prevents $0.\overline{5}_6$ and forces $d_j(2x; 6) = 2v_j + u_{j+1}$. Writing $d_j = 2q_j + r_j$ ($q_j \in \{0,1,2\}, r_j \in \{0,1\}$) similarly gives $3 \sum_{j \ge 1} d_j 6^{-j} = q_1 + \sum_{j \ge 1} (3r_j + q_{j+1}) 6^{-j}$ with $0 \le 3r_j + q_{j+1} \le 5$. From $D_1 = 3r_j + q_{j+1}$ and $D_2 = 3r_{j+1} + q_{j+2}$, $q_{j+1} = D_1 \bmod 3$ and $r_{j+1} = \lfloor D_2/3 \rfloor$ recover $d_{j+1} = 2q_{j+1} + r_{j+1}$ uniquely. $\square$

### 2.4. Exact missing arithmetic hypothesis for Route 2

Why does Counterexample 2B ($x_* \in 2 + \mathcal{C}_{3, \{0,2\}}$) succeed despite preserving $v_2(\tilde{D}_{2m}) = v_2((2m)!)$ and the full $+1/2$ half-period law at every cut? Because $\tilde{A}_{2m}$ is chosen independently at each cut without the **adjacent factorial recurrence** $A_{n+1} = (n + 1)A_n + 1$! Imposing the initialized numerator $A_n$ reduces recurrence of ternary `1` in $e$ and $2e$ to a concrete short-window modular exponential crossing:

**Proposition 2.4 (Exact Short-Window Modular Criterion for $e$ and $2e$, `Paper proof`).** *Fix $s \in \{1, 2\}$, $L_n = v_3(n!)$, $M_n = n! / 3^{L_n}$, and $B_{n, s} = (s A_n) \bmod M_n$. Ternary digit `1` recurs infinitely often in $s \cdot e$ (and for $s = 2$, both `0` and `2` recur infinitely often in $e$) **if and only if** for every $A \ge 1$ there exist $n$ with $K_n(s) > \max(A, L_n) + 1$ and $j \in [\max(0, A - 1 - L_n),\ K_n(s) - L_n - 1]$ such that $(3^j B_{n, s}) \bmod M_n \in (M_n/3, 2M_n/3)$ without an unbroken trailing `2`-run to $K_n(s) + 1$ (in particular, unconditionally whenever **two** distinct indices $j_1 < j_2$ in $[\max(0, A - 1 - L_n),\ K_n(s) - L_n - 1]$ satisfy $\frac{M_n}{3} < (3^{j_i} B_{n, s} \bmod M_n) < \frac{2 M_n}{3}$).*

---

## 3. Reproducible Verification Receipt

All load-bearing identities, square inequalities, cylinder partitions, 401-place certified `isqrt` ternary expansions of $\varphi$ and $2\varphi$, Pisano-8 balances, `GF-502` outer-trit carry counts, all-index windows, 122 admissible $2$-adic half-period denominators, Taylor crossover rows through $2m = 100$, all five Section 11 adversarial models, both Route 2 factorial counterexamples, and all $216$ base-$6$ zero-carry triples are verified in [wildcard.py](wildcard.py) using pure `int` and `fractions.Fraction` arithmetic (enforced by an internal AST zero-float self-audit and optimization-safe `check()` calls).

Replayed on the authorized Linux verification server in isolated scratch under both standard and `-O` optimized execution:

```text
Commands:
  python3 -I -B wildcard.py > out_normal.txt
  python3 -I -B -O wildcard.py > out_opt.txt
  cmp -s out_normal.txt out_opt.txt

Return codes & comparison:
  exit_normal = 0
  exit_opt    = 0
  cmp -s      = 0 (stdout byte-for-byte identical)

SHA-256 digests:
  wildcard.py    : 6be4a8d5d2590d65dde25ee1d77b2fa96ca11e628d1934e7ec7875123a509d1d
  out_normal.txt : 2894009cc6681f632d606b3f5d6c83210afc6d28461fddf11927b50c3c49bbc3
  out_opt.txt    : 2894009cc6681f632d606b3f5d6c83210afc6d28461fddf11927b50c3c49bbc3

Summary counters:
  total_checks_passed = 222920
  route1_phi_ternary  : ones_in_401=156, two_phi_ones_in_401=126,
                        six_bit_trigger_phi=137, six_bit_trigger_twophi=111
  route2_euler        : admissible_denoms=122, pair_checks=22864,
                        s6_carry_immune_ones=[3, 4, 6]
```
