# Independent replay of the binary Lambert pair counts

**Finite certificate.** The length-327680 word for chain A has exactly 106757 cyclic overlapping starts of `11`. The length-414720 word for chain B has exactly 135365. Two algorithms agree at every level from 1 through 11. The first tracks a suffix of at most 16 bits through level 30. The second computes the numerator of the finite Lambert sum directly from its denominators. [Exact replay script](../../scripts/phase49_a2_pair_replay_astra.py)

**Paper proof.** Both chains have limiting one-frequency $10/17$. Their limiting overlapping pair frequencies satisfy $p_{11}(x_A)<163/500<p_{11}(x_B)$. The argument below gives the signed change at each carry, a bound $j/a_j$ for the remaining change in the cyclic pair frequency, and an exact weight residual. The identification of cyclic limits with frequencies in the real binary expansions uses [Phase 45, Theorem 3.2](../phase45/w1-hj-phases-chains-sol.md) and the [Phase 46 greedy-prefix identity, §G2](../phase46/w1-fg-partitions-lambert-general-sol.md). The finite replay and these paper deductions have separate evidence scopes.

## 1. The words and their carry

Write $x=\sum_{i\ge1}(2^{a_i}-1)^{-1}$, with $a_1=2$ and $a_{i+1}=m_i a_i$. Start with $D_1=01$. Form $D_{i+1}$ from $m_i$ copies of $D_i$ by incrementing the last copy as a padded binary integer. Both chains start with multipliers $(2,2,5)$. In block $r$, comprising steps $4r$ through $4r+3$, let $c_r=t_{4r+3}-1$, where $t_i$ counts trailing ones. A uses $(2,4,4,17c_r-9)$. B first uses $(2,3,3,2)$ and then $(18,4,4,17c_r-1)$. The adaptive multiplier uses the already constructed word at its own step.

Let $a,W,C,t$ be length, Hamming weight, cyclic overlapping count of $11$, and trailing-one length before a step. Let $f,l$ be the first and last bits. At every level $f=0$ because the first copy is untouched. At levels $i\ge2$, $D_i$ starts with $D_2=0110$, so $D_i+1$ still starts with zero. At level 1 its increment is $10$. The increment always fits. The last bit is $l=\mathbf1_{t>0}$.

In the final copy mark the zero immediately before the last $t$ ones. Let $b$ be the bit just **left** of that zero, taken from the unmodified repetition. In zero-based indexing from the left it is at $a-t-2$ in the final copy if that index is nonnegative. If the marked zero is the first bit of the copy, $b=l$ comes from the preceding copy. Define $\delta_i=C_{i+1}-m_i C_i$. Then

$$
a'=m_i a,\qquad W'=m_i W+1-t,\qquad
C'=m_i C+b-\max(0,t-1).
$$

**Proof.** Before the increment the cyclic repetition has exactly $m_i C$ starts, including every join and the global wrap. The edge entering the marked zero gains $b$ starts when that zero becomes one. For $t=0$ this is the final bit of the word. Its outgoing wrap gains $f=0$, so the defect is $b$. For $t=1$, the marked zero and final one exchange places. Their shared edge still contributes zero, and the wrap loses $f=0$. For $t\ge2$ the internal trailing run loses exactly $t-1$ starts. The edge from the marked position to the erased run has product zero before and after, and the wrap again loses $f=0$. All other edges retain their bits. The first step illustrates the left boundary: two copies of $01$ have no cyclic $11$, whereas $0110$ has one. Using a padded zero to the left of the final copy would miss it. The increment gains one bit of weight and erases $t$ others. ∎

For a cyclic binary word, each one starts either $10$ or $11$. There are equally many $01$ and $10$ transitions in a complete circuit. Thus in the order $(00,01,10,11)$ the four counts are
$$
(a-2W+C,\ W-C,\ W-C,\ C).
$$
The direct oracle counts each of the four types independently.

## 2. A bounded suffix for any replay horizon

For a requested maximum level $H$, let $g=4+\operatorname{bitlength}(H+2)$. While $a<g$, keep the whole current word as the integer $s$ with its padded width. On a step use $q=\min(m,\lceil g/a\rceil)$ and retain exactly the last $q$ copies after incrementing the final one. Their padded width $k=qa$ and integer are
$$
s'=s\,\frac{2^k-1}{2^a-1}+1.
$$
If the next length is still below $g$, this gives the entire new word. At the first crossing to length at least $g$, it instead supplies a permanent working width $g\le k<2g$. Every subsequent step just adds one to the retained integer.

To prove this last claim, note that at the crossing $q\ge2$. The prior word has length at least four because the common first multiplier is two and $g>4$. Thus the highest retained copy starts with $0110$. It is untouched by the increment of the final copy. Consequently $s'<7\cdot 2^{k-4}$ and $2^{k-4}>H+2$. Even after $H$ further increments the suffix value stays strictly below $2^{k-1}-1$. It cannot overflow, and it has at most $k-2$ trailing ones. Both the flipped zero and its left neighbor therefore remain inside the suffix. Since every later length is at least $k$, no newly prepended bits can change this update. Before the crossing, the full short word and the preceding-copy convention cover every case.

Compute $t$ as the bit length of $s\mathbin{\mathrm{xor}}(s+1)$ minus one. The XOR has exactly its lowest $t+1$ bits set. Except for the preceding-copy case, $b$ is bit $t+1$ of $s$, counting from the least significant bit. This gives $O(1)$ integer operations per level and an $O(\log(H+2))$-bit suffix. The length and exact counters have their own integer arithmetic costs. For $H=30$, $g=10$ and the fixed 16-bit suffix is obtained on entry to level 4.

**Independent integer oracle.** At each level $i\le11$, form $M=2^{a_i}-1$ and
$$
w_i=\sum_{h=1}^i \frac{M}{2^{a_h}-1}.
$$
Each quotient is integral by divisibility of lengths. This is the partial Lambert sum multiplied by $M$. Passing from one length to the next multiplies the old numerator by the geometric factor for $m_i$ repetitions and adds one, so its length-$a_i$ expansion is $D_i$. The implementation rebuilds the sum at every level, derives its own carries and lengths from the specified multiplier rule, rotates the numerator left by one within the padded width, and intersects the numerator or its complement with the rotation or its complement. Four population counts give the entire cyclic histogram. The comparison checks length, weight, first and last bits, trailing run, all retained suffix bits, and all four pair counts.

## 3. Multipliers and finite words

For each chain the four carries are $(1,3,1,2)$. Separating the common three-step prefix from the four consecutive blocks, the multipliers through step 19 are

- A: $(2,2,5)$, $(2,4,4,8)$, $(2,4,4,42)$, $(2,4,4,8)$, $(2,4,4,25)$.
- B: $(2,2,5)$, $(2,3,3,2)$, $(18,4,4,50)$, $(18,4,4,16)$, $(18,4,4,33)$.

The mixed-pair column gives each of the two individual counts. The final column is the signed defect for the step **leaving** that row.

### Chain A

| Level | Length | Ones | `00` | `01` = `10` (each) | `11` | Trailing ones | Next signed defect |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 0 | 1 | 0 | 1 | 1 |
| 2 | 4 | 2 | 1 | 1 | 1 | 0 | 1 |
| 3 | 8 | 5 | 1 | 2 | 3 | 3 | -2 |
| 4 | 40 | 23 | 7 | 10 | 13 | 0 | 0 |
| 5 | 80 | 47 | 12 | 21 | 26 | 1 | 0 |
| 6 | 320 | 188 | 48 | 84 | 104 | 0 | 1 |
| 7 | 1280 | 753 | 191 | 336 | 417 | 2 | 0 |
| 8 | 10240 | 6023 | 1530 | 2687 | 3336 | 0 | 0 |
| 9 | 20480 | 12047 | 3058 | 5375 | 6672 | 1 | 1 |
| 10 | 81920 | 48188 | 12233 | 21499 | 26689 | 0 | 1 |
| 11 | 327680 | 192753 | 48931 | 85996 | 106757 | 4 | -2 |
| 12 | 13762560 | 8095623 | 2055106 | 3611831 | 4483792 | 0 | 0 |
| 13 | 27525120 | 16191247 | 4110210 | 7223663 | 8967584 | 1 | 0 |
| 14 | 110100480 | 64764988 | 16440840 | 28894652 | 35870336 | 0 | 1 |
| 15 | 440401920 | 259059953 | 65763359 | 115578608 | 143481345 | 2 | -1 |
| 16 | 3523215360 | 2072479623 | 526106873 | 924628864 | 1147850759 | 0 | 0 |
| 17 | 7046430720 | 4144959247 | 1052213744 | 1849257729 | 2295701518 | 1 | 1 |
| 18 | 28185722880 | 16579836988 | 4208854977 | 7397030915 | 9182806073 | 0 | 1 |
| 19 | 112742891520 | 66319347953 | 16835419907 | 29588123660 | 36731224293 | 3 | -1 |
| 20 | 2818572288000 | 1657983698823 | 420885497678 | 739703091499 | 918280607324 | 0 | 0 |

### Chain B

| Level | Length | Ones | `00` | `01` = `10` (each) | `11` | Trailing ones | Next signed defect |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 0 | 1 | 0 | 1 | 1 |
| 2 | 4 | 2 | 1 | 1 | 1 | 0 | 1 |
| 3 | 8 | 5 | 1 | 2 | 3 | 3 | -2 |
| 4 | 40 | 23 | 7 | 10 | 13 | 0 | 0 |
| 5 | 80 | 47 | 12 | 21 | 26 | 1 | 0 |
| 6 | 240 | 141 | 36 | 63 | 78 | 0 | 1 |
| 7 | 720 | 424 | 107 | 189 | 235 | 2 | 0 |
| 8 | 1440 | 847 | 216 | 377 | 470 | 0 | 0 |
| 9 | 25920 | 15247 | 3886 | 6787 | 8460 | 1 | 1 |
| 10 | 103680 | 60988 | 15545 | 27147 | 33841 | 0 | 1 |
| 11 | 414720 | 243953 | 62179 | 108588 | 135365 | 4 | -2 |
| 12 | 20736000 | 12197647 | 3108954 | 5429399 | 6768248 | 0 | 0 |
| 13 | 373248000 | 219557647 | 55961170 | 97729183 | 121828464 | 1 | 0 |
| 14 | 1492992000 | 878230588 | 223844680 | 390916732 | 487313856 | 0 | 1 |
| 15 | 5971968000 | 3512922353 | 895378719 | 1563666928 | 1949255425 | 2 | -1 |
| 16 | 95551488000 | 56206757647 | 14326059505 | 25018670848 | 31188086799 | 0 | 0 |
| 17 | 1719926784000 | 1011721637647 | 257869071088 | 450336075265 | 561385562382 | 1 | 1 |
| 18 | 6879707136000 | 4046886550588 | 1031476284353 | 1801344301059 | 2245542249529 | 0 | 1 |
| 19 | 27518828544000 | 16187546202353 | 4125905137411 | 7205377204236 | 8982168998117 | 3 | -1 |
| 20 | 908121341952000 | 534189024677647 | 136154869534566 | 237777447739787 | 296411576937860 | 0 | 0 |

## 4. Tail bounds and separation

Write $F_j=C_j/a_j$. For $t=0,1$ the signed defect belongs to $\{0,1\}$. For $t\ge2$ it is either $1-t$ or $2-t$. Hence
$$
|\delta_i|\le \max(1,t_i-1),\qquad
F_{i+1}-F_i=\frac{\delta_i}{a_{i+1}}.
$$
Both alternatives for $t=2$ occur in the tables. At level 3 the negative bound is attained with $t=3$. For another larger carry, at level 27 both chains have $t=7$ and $\delta=-5$.

The longest linear one-run at level $i$ has length at most $i$. At level 2 it has length two. Thereafter every constituent block starts with zero, so a run cannot cross a join. Incrementing erases the trailing run and extends at most one old run by a single bit. Induction gives the claim. In particular $|\delta_i|\le i-1$ for $i\ge2$. For $k>j\ge2$, summing the exact changes and using $a_{i+1}\ge 2^{i+1-j}a_j$ gives
$$
|F_k-F_j|\le\frac1{a_j}\sum_{u\ge0}\frac{j+u-1}{2^{u+1}}
=\frac{j}{a_j}.
$$
The same bound holds for $|p_{11}-F_j|$ by the cited periodic-word frequency theorem. At level 11 this improves the conservative numerator 26 to 11. Even with 26, the exact margins are
$$
\frac{163}{500}-\frac{106757+26}{327680}=\frac{1017}{8192000}>0,\qquad
\frac{135365-26}{414720}-\frac{163}{500}=\frac{1169}{3456000}>0.
$$

The next two tables give **exact** drift in both time directions. Divide the backward numerator by the row's length $a_j$ to get $|F_j-F_{11}|$. Divide the forward numerator by the chain's $a_{30}$ to get $|F_{30}-F_j|$. Its distance from the infinite forward drift $|p_{11}-F_j|$ is at most $30/a_{30}$. The conservative $2(j+2)/a_j$ and the sharper $j/a_j$ both bound drift **from** $j$ to a later level. For the backward column the corresponding starting level is 11. For example, at level 12 the first displacement is $2/a_{12}$ on both chains, smaller than $26/a_{11}$ by factors of exactly 546 (A) and 650 (B). A row with zero next defect has no displacement in that individual step.

### Chain A drift

Here $a_{30}=17178769672372224000$ and $C_{30}=5596780722987660896$.

| Level | Length | Backward numerator | Forward numerator | Next signed defect |
|---:|---:|---:|---:|---:|
| 12 | 13762560 | 2 | 34887104096 | 0 |
| 13 | 27525120 | 4 | 34887104096 | 0 |
| 14 | 110100480 | 16 | 34887104096 | 1 |
| 15 | 440401920 | 63 | 4119923104 | -1 |
| 16 | 3523215360 | 505 | 755955296 | 0 |
| 17 | 7046430720 | 1010 | 755955296 | 1 |
| 18 | 28185722880 | 4039 | 146470496 | 1 |
| 19 | 112742891520 | 16155 | 5900704 | -1 |
| 20 | 2818572288000 | 403876 | 194144 | 0 |
| 21 | 5637144576000 | 807752 | 194144 | 0 |
| 22 | 22548578304000 | 3231008 | 194144 | 1 |
| 23 | 90194313216000 | 12924031 | 3680 | 0 |
| 24 | 721554505728000 | 103392248 | 3680 | 0 |
| 25 | 1443109011456000 | 206784496 | 3680 | 1 |

### Chain B drift

Here $a_{30}=8764006896315112882176000$ and $C_{30}=2860579290920739693649056$.

| Level | Length | Backward numerator | Forward numerator | Next signed defect |
|---:|---:|---:|---:|---:|
| 12 | 20736000 | 2 | 1377386581449888 | 0 |
| 13 | 373248000 | 36 | 1377386581449888 | 0 |
| 14 | 1492992000 | 144 | 1377386581449888 | 1 |
| 15 | 5971968000 | 575 | 90137507144544 | -1 |
| 16 | 95551488000 | 9201 | 1582748392608 | 0 |
| 17 | 1719926784000 | 165618 | 1582748392608 | 1 |
| 18 | 6879707136000 | 662471 | 308855954592 | 1 |
| 19 | 27518828544000 | 2649883 | 9617154912 | -1 |
| 20 | 908121341952000 | 87446140 | 33545376 | 0 |
| 21 | 16346184155136000 | 1574030520 | 33545376 | 0 |
| 22 | 65384736620544000 | 6296122080 | 33545376 | 1 |
| 23 | 261538946482176000 | 25184488319 | 36000 | 0 |
| 24 | 4184623143714816000 | 402951813104 | 36000 | 0 |
| 25 | 75323216586866688000 | 7253132635872 | 36000 | 1 |

## 5. The exact one-frequency and the other pair limits

Put $R_i=10a_i-17W_i$. The weight recurrence gives
$$
R_{i+1}=m_i R_i+17(t_i-1).
$$
The word integer is $i$ modulo 4 since it is 1 at level 1 and its two lowest bits advance by one each step. In every block, the four trailing lengths are therefore $0,1,0,c_r+1$, with $c_r\ge1$. This also ensures that all adaptive multipliers are at least two. At the start of the first block $R_4=9$. For A, one block takes the residual through
$$
9,\quad 1,\quad 4,\quad -1,\quad -(17c_r-9)+17c_r=9.
$$
For B, the first block gives $9,1,3,-8,1$ because $c_1=1$ (the level-7 suffix ends in $011$). Every later block gives $1,1,4,-1,1$, the last step being $-(17c_r-1)+17c_r=1$. The first three residuals are $3,6,-5$. For both chains and every level,
$$
\frac{W_i}{a_i}-\frac{10}{17}=-\frac{R_i}{17a_i},
\qquad
\left|\frac{W_i}{a_i}-\frac{10}{17}\right|\le\frac{9}{17a_i}.
$$
The constant 9 is attained already at level 4. Since lengths double at least, the error tends to zero. The cited actual-digit bridge gives the same limiting frequency through arbitrary prefix lengths. For either chain write $p=p_{11}(x)$. Taking limits in the cyclic count identities gives the full limiting vector
$$
(p_{00},p_{01},p_{10},p_{11})
=(p-3/17,\ 10/17-p,\ 10/17-p,\ p).
$$
Thus B has higher limiting frequencies of both equal pairs, and A has higher limiting frequencies of both mixed pairs. At finite level $j\ge2$, the error bounds for $00,01,10,11$ are respectively $(j+18/17)/a_j$, $(j+9/17)/a_j$, $(j+9/17)/a_j$, and $j/a_j$, by the two preceding estimates.

## 6. Execution receipt

Both Windows commands exited 0 with byte-identical stdout (7317 bytes, SHA-256 `b6ad68989e589cf9df9983e8252303dc93bfa4f529ac58a1d033fba75e1ac0fd`).

```console
python scripts/phase49_a2_pair_replay_astra.py
python -O scripts/phase49_a2_pair_replay_astra.py
```

The same source was streamed to Hail and run with `python3 -` and `python3 -O -`. Both exited 0 with byte-identical LF stdout (7217 bytes, SHA-256 `7cb23d3bdd2e3951318144bd7f36b8b94688676029ad83870baff77ff9a0ba6b`). Windows emits CRLF. All numerical operations in the replay use integers or exact rational arithmetic. Every verification uses an explicit runtime check under either interpreter mode.
