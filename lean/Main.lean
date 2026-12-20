import HodgeKernel

private def planeReadings (g : HodgeKernel.Mat2) (x y : Int) : Int × Int :=
  let hyperplane := g.a * x + g.b * y
  let plane := g.c * x + g.d * y
  (hyperplane, x * hyperplane + y * plane)

def main : IO Unit := do
  let g : HodgeKernel.Mat2 := ⟨3, 1, 1, 3⟩
  let original := planeReadings g (-1) 3
  let exchanged := planeReadings g 3 (-1)
  if original != (0, 24) || exchanged != (8, 24) then
    throw <| IO.userError s!"Unexpected intersection readings: {original}, {exchanged}"
  IO.println s!"(hyperplane pairing, self-intersection): 3[P] - h² gives {original}; 3h² - [P] gives {exchanged}."
