import HodgeKernel
import ResidualObstruction.SceneClosureCommon
import Lean

/-!
The `#check` lines confirm that the shared theorems exist under these names.
They say nothing about what a proof rests on. The compiler therefore also walks
every theorem declared by the `HodgeKernel` modules and by the imported
`ResidualObstruction` modules, private and generated lemmas included, and stops
the build at the first one that depends on anything other than `propext`,
`Classical.choice` or `Quot.sound`.

A theorem belongs to the walk when the name it was written under begins with
one of the two roots, or when a module under one of them declares it. Lean
compiles a `private theorem` under a name beginning with `_private`, so a test
of the compiled name alone would pass over every private lemma.
-/

open Lean in
elab "compiledTheoremAudit" : term => do
  let env ← getEnv
  let under : Name → Name → Bool := fun root name =>
    root.isPrefixOf ((privateToUserName? name).getD name) ||
    (match env.getModuleIdxFor? name with
     | some idx => root.isPrefixOf env.header.moduleNames[idx.toNat]!
     | none => false)
  let mut own : Nat := 0
  let mut shared : Nat := 0
  for (name, info) in env.constants do
    if info.isTheorem then
      let isOwn := under `HodgeKernel name
      if isOwn || under `ResidualObstruction name then
        for ax in ← collectAxioms name do
          unless [`propext, `Classical.choice, `Quot.sound].contains ax do
            throwError "unapproved dependency {ax} in {(privateToUserName? name).getD name}"
        if isOwn then own := own + 1 else shared := shared + 1
  if own == 0 then throwError "no HodgeKernel theorem declarations imported"
  if shared == 0 then throwError "no ResidualObstruction theorem declarations imported"
  logInfo m!"Checked axiom dependencies for {own} compiled HodgeKernel theorems and {shared} shared ResidualObstruction theorems"
  return mkNatLit (own + shared)

private def auditedCount : Nat := compiledTheoremAudit

-- Mechanically verified cross-repo link to relational-distinction's bare-Init core:
#check @ResidualObstruction.hodge_e4_degree_four_action_split
#check @ResidualObstruction.finite_flat_trace_split_exact
#check @ResidualObstruction.abelian_order_census_xor_mod4_trichotomy
#check @ResidualObstruction.composite_readout_complement_kernel_identity

private def planeReadings (g : HodgeKernel.Mat2) (x y : Int) : Int × Int :=
  let hyperplane := g.a * x + g.b * y
  let plane := g.c * x + g.d * y
  (hyperplane, x * hyperplane + y * plane)

def main : IO Unit := do
  let g : HodgeKernel.Mat2 := ⟨3, 1, 1, 3⟩
  let original := planeReadings g (-1) 3
  let exchanged := planeReadings g 3 (-1)
  let opposite := planeReadings g 1 (-3)
  let planePairing := fun (x y : Int) => g.c*x + g.d*y
  if original != (0, 24) || exchanged != (8, 24) || opposite != original ||
      (planePairing (-1) 3, planePairing 1 (-3)) != (8, -8) then
    throw <| IO.userError s!"Unexpected intersection readings: {original}, {exchanged}, {opposite}"
  IO.println s!"3[P] - h² has (degree, square) {original}; exchanging coefficients gives {exchanged}."
  IO.println "Reversing the sign preserves (0, 24). Pairing with the plane distinguishes +8 from -8."
  IO.println s!"Dependencies checked at build time for {auditedCount} compiled theorems. To replay: lake env lean Main.lean"
