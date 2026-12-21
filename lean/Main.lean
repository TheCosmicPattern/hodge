import HodgeKernel
import ResidualObstruction.SceneClosureCommon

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
