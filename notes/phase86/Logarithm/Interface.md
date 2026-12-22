# Phase 86 F · Frozen tests

Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. Independent of A–E.
Use [LS-46](../../phase85/Recombination/README.md) throughout.
Write $a=\ln 2$ and $H_q(s)=P_q/Q_q$ in lowest terms for the sum of
$(q-1)/(i q^i)$ from 1 through $s$ in steps of $q-1$, for $q=2,3$.
For $j\ge1$ use $M=3^j$, $T=\lceil\log_2 3^M\rceil$ and the first
maximizer $J$ of $i+v_2(i)$ through $T$. Start at $(J,M)$.
Protect $0\le u_q\le v_q(Q_q)$ low numerator digits, restore all
terms through any later or equal admissible $t_q$, then require the
strict LS-46 tail interval to contain the prescribed rational $d$.
Test both $1$ and $1/3$. Track each displacement $(B_q-P_q)/Q_q$
separately, then impose equality and persistence between scales.

For literal counts end at $(U,R)$ with $R=M+2\lfloor M/24\rfloor$,
$U=\lceil\log_2 3^R\rceil$. Seek one fixed $k\in\{1,3\}$ and
$\eta>0$ giving at least $\eta M$ common starts $0\le n<M$
at distance at least $1/8$ from integers after scaling both heads
by $k2^n$, for all sufficiently large $j$. Separately test the open
middle third after scaling by $3^n$ for unbounded $n$.
Taking all classes must reproduce the literal series.
Stop the relaxation if it loses initialization. Any surrogate bound
and any finite checks count separately from original-digit progress.
