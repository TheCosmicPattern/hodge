# Review: results, questions and evidence

## Ward 1 — Unconditional Results
1. **Pure-`Init` Lean 4 Kernel (`12` build jobs, `< 3s`, zero Mathlib, zero `sorry`, `warningAsError = true`):**
   - Inspect [`lean/HodgeKernel/FrameAndTrace.lean`](lean/HodgeKernel/FrameAndTrace.lean): verifies `dual_frame_adj_mul_eq_det`, `dual_frame_idempotent_scaled`, `cubic_fourfold_plane_lattice`, `normalized_trace_lens_split`, `integral_trace_obstruction`, and `fermat_codim_and_hamming_sections`.
2. **Exact Rational & Exterior-Algebra Verifier (`explore/verification/verify_hodge_frames_and_weil.py`):**
   - `H1`: cubic fourfold $G = \begin{pmatrix}3&1\\1&3\end{pmatrix}$ ($\det = 8$), $G^{-1}G = I_2$, hyperplane-invisible class $3[P]-h^2$ of square `24` + hyperplane-only blind failing twin.
   - `H2`: exact $10 \times 9$ Fermat-plane tangent matrix over $\mathbb{Q}$ of rank `9` with unique cokernel monomial $u_1 u_2 u_3$ + rank-10 obstructed failing twin.
   - `H3`: exact $\bigwedge^4 \mathbb{Z}^8$ exterior-algebra verification of both rational Weil classes on $E^4$ + wrong-permutation-sign failing twin.
   - `H4`: exact $\mathbb{Q}$ normalized-trace lens ($r = q^*(Tr) + \delta$, $T\delta = 0$) + integral $\mathbb{Z}$-trace failing twin (`3 != 1`) + K3 primitive diagonal projector.

## Ward 2 — Three Hard Referee Questions
1. **Does this claim to solve the Hodge conjecture in codimension $p \ge 2$?**
   **No.** `open:hodge_endpoint` (`H-R4`) is explicitly typed `open` and enforced by `LTX-0`.
2. **Why does this separate rational Hodge from integral Hodge?**
   `Theorem 1(b)` (`integral_trace_obstruction` in Lean 4, `H4`) exhibits explicitly how finite-flat trace descent $T = N^{-1} q_*$ forms an exact implicit locality lens over $\mathbb{Q}$ while failing over $\mathbb{Z}$ for every degree $N \ge 2$, matching the Atiyah–Hirzebruch and Kollár integral counterexamples.
3. **Why is `Proposition 3(a)` (`G = [[3,1],[1,3]]`) non-circular?**
   Both $z_1 = h^2$ and $z_2 = [P]$ are constructed explicitly as actual algebraic cycles in $\mathrm{CH}^2(X)_{\mathbb{Q}}$ independently of the Hodge conjecture, and the Fermat tangent calculation (`Prop. 3(b)`) proves the incidence family dominates a divisor in the smooth cubic parameter space.

## Errata

None logged on initial release (2026-12-14).

## Outside reports

External counterexamples and audit notes are tracked here and via [the issue templates](https://github.com/TheCosmicPattern/hodge/issues/new/choose). None logged yet.
