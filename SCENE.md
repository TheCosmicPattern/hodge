# Scene-as-Carrier Audit — Hodge Conjecture

- **Native Scene:** Smooth projective complex varieties $X$ and smooth projective families $\pi : \mathcal{X} \to S$ over algebraic Hodge loci (Cattani–Deligne–Kaplan), rational Chow groups $\mathrm{CH}^p(X)_{\mathbb{Q}}$, cycle-class maps $\operatorname{cl}_X$, intersection pairings $G$, and finite-flat rational trace lenses $T = N^{-1} q_*$.
- **Retired Carriers:** Abstract finite incidence charts and Fano Hamming sections (`4096`-section obstruction `H9`), blind cohomological projectors lacking Chow lifts, and integral $\mathbb{Z}$-coefficient claims (refuted by Atiyah–Hirzebruch / Kollár).

| Admissible Scene | Reading / Operator | Target | Preserved Offset / Law | Explicit Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| Algebraic cycles $(Z_i, W_i)$ | Dual-frame $P_Z = \sum(G^{-1})_{ji}[W_i\times Z_j]$ | Exact algebraic projector | $P_Z^2 = P_Z$, fixes $\operatorname{span}(Z_i)$ (`Thm 1(a)`) | Hyperplane-only reading blind to $3[P]-h^2$ (`H1`) |
| Degree-$N$ finite-flat cover $q$ | Rational trace $T = N^{-1} q_*$ | Downstairs cycle descent | Implicit lens $r = q^*(Tr) + \delta$, $T\delta = 0$ (`Thm 1(b)`) | Integral $\mathbb{Z}$-trace $q_* q^*(1) = N \neq 1$ (`H4`) |
| Smooth projective family $\mathcal{X}\to S$ | Bounded $(m, D)$ signed-cycle test | Dominating Chow component | Finite union of closed images; Lefschetz `(1,1)` (`Thm 2`) | Unbounded countable fiberwise density (`Hodge_Residual.tex`) |
| Cubic fourfold / Fermat plane / $E^4$ | Exact intersection & $\bigwedge^4\mathbb{Z}^8$ | Explicit algebraic cycles | Rank-9 tangent (missing $u_1u_2u_3$); exact Weil classes (`Props. 3–4`) | Obstructed $u_1u_2u_3$ & wrong wedge sign (`H2, H3`) |
| Full moduli space $H^1(T_X) \cong R(F)_d$ | Griffiths curvature dissolution $v\cdot\alpha = 0$ | Infinitesimal Noether–Lefschetz codim | K3 `1/1`, Cubic 4-fold `1/1`, Quartic 4-fold `90`-dim moduli separates `6` vs `8` vs `15` (`Thm 5`) | Static single-fiber Betti `(1,2,1)` blinds $T^2$ (`det 49`) vs wedge (`det 0`) (`H5`) |
| 10-interrogative Weil + Schur + all-`141` $R(F)_6$ scene | $\mathcal{S}_V$, Schur $\gamma^2 - b^\top G^{-1}b$, & $3$ $\mathbb{Q}$ conservation laws | Exact $(p,p)$ distance & all-orbit NL formula | $Q+2\mathcal{S}_V=\|\alpha\|_H^2$; $\operatorname{dist}(P,\mathbb{Q}h^2)^2=8/3$; $(n_2^2-9n_2+30)/2 \in \{15,11,8,6\}$ (`Thm 6`) | Mixed $(3,1)+(1,3)$ gives $\mathcal{S}_V = 4 > 0$; size-1 `L1c` minimal packings (`H6`) |
| Arbitrary $(X, p \ge 2, \alpha)$ | Universal relative Chow lift `H-R4` | Rational Hodge surjectivity | Dominating proper cycle cover | Tracked `open` in `THEOREM_DAG.json` (`LTX-0`) |
