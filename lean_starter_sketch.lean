-- EmpObligations.lean
-- Minimal consumer of the obligations prepared by the Python Translator

import Mathlib.Tactic
-- (add whatever Mathlib modules you actually need)

namespace EmpObligations

/-- One empirical obligation coming from the Python side. -/
structure Obligation where
  customName     : String
  empiricalId    : String
  empiricalSymbol: String
  equations      : List String          -- ordinary mathematical notation
  notes          : String := ""
  score          : Float  := 0
  deriving Repr

/-- A tiny registry so we can talk about several obligations at once. -/
abbrev ObligationList := List Obligation

/-- Pretty-print a single obligation as Lean comments / goals. -/
def Obligation.toComments (ob : Obligation) : String :=
  let header := s!"-- ▸ custom `{ob.customName}`  ≈  empirical `{ob.empiricalSymbol}` ({ob.empiricalId})"
  let score  := s!"--   score: {ob.score}"
  let note   := if ob.notes.isEmpty then "" else s!"--   notes: {ob.notes}"
  let eqs    :=
    if ob.equations.isEmpty then
      ["--   (no key equations)"]
    else
      "--   equations to verify:" :: ob.equations.map (fun e => s!"--     • {e}")
  String.intercalate "\n" (header :: score :: note :: eqs)

/-- Render a whole list as a comment block (useful for copy-paste or logging). -/
def renderCommentBlock (obs : ObligationList) : String :=
  let body := obs.map Obligation.toComments
  String.intercalate "\n\n" body

/-!
  Minimal way to turn an obligation into actual Lean goals.

  For the first version we simply emit `example` statements with `sorry`.
  A later tactic can replace the `sorry`s by real proofs or by calls to
  `simp`, `ring`, `linarith`, `exact`, etc.
-/

/-- Generate a stub theorem for one equation (very naïve string-based). -/
def stubTheorem (customName eq : String) : String :=
  s!"example : True := by\n  -- TODO: formalise and prove  {eq}\n  -- using the custom definition `{customName}`\n  sorry"

/-- Produce a whole Lean source fragment from an obligation list. -/
def generateStubs (obs : ObligationList) : String :=
  let header := "/-!\n  Auto-generated stubs from Empirical obligations\n  Replace `sorry` by real proofs.\n-/\n\n"
  let body := obs.bind fun ob =>
    ob.equations.map (fun eq => stubTheorem ob.customName eq)
  header ++ String.intercalate "\n\n" body

end EmpObligations
