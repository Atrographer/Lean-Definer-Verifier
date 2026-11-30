import Lake
open Lake DSL

package «Lean-Definer-Verifier» where
  moreLeanArgs := #["-Dpp.unicode=true"]

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git"

@[default_target]
lean_lib «EmpLibrary» where
  roots := #[`EmpLibrary]

lean_lib «EmpObligations» where
  roots := #[`EmpObligations]
  globs := #[.submodules `EmpObligations]
