-- EmpLibrary/Data.lean
-- Pure data file: Empirical Mathematical Symbol Library
-- Ordered numerically-alphabetically through infinity
-- No formal links, no verification logic – only empirical knowledge

import Lean

namespace EmpLibrary

/-- Empirical symbol entry (data only). -/
structure EmpSymbol where
  id           : String
  orderKey     : String
  symbol       : String
  notations    : List String   := []
  keywords     : List String   := []
  signature    : String        := ""
  keyPatterns  : List String   := []
  keyEquations : List String   := []
  notes        : String        := ""
  deriving Repr, BEq, Inhabited

/-- The ordered empirical library.
    Extend this array (keeping orderKey sorted) as new symbols are curated.
-/
def library : Array EmpSymbol :=
  #[
    -- ──────────────────────────────────────────────
    -- 00001–00020  Numeric constants & early ordinals
    -- ──────────────────────────────────────────────
    { id := "emp.0", orderKey := "00001", symbol := "0",
      notations := ["0", "zero"], keywords := ["zero", "additive identity", "null"],
      signature := "0-ary constant",
      keyPatterns := ["0"],
      keyEquations := ["0 + x = x", "x + 0 = x", "0 · x = 0"],
      notes := "Additive identity" },

    { id := "emp.1", orderKey := "00002", symbol := "1",
      notations := ["1", "one"], keywords := ["one", "multiplicative identity", "unit"],
      signature := "0-ary constant",
      keyPatterns := ["1"],
      keyEquations := ["1 · x = x", "x · 1 = x"],
      notes := "Multiplicative identity" },

    { id := "emp.infty", orderKey := "00010", symbol := "∞",
      notations := ["∞", "infinity", "infty"],
      keywords := ["infinity", "unbounded"],
      signature := "0-ary constant",
      keyPatterns := ["∞"],
      keyEquations := [],
      notes := "Infinity / unbounded quantity" },

    -- ──────────────────────────────────────────────
    -- 00200–00220  Logic
    -- ──────────────────────────────────────────────
    { id := "emp.not", orderKey := "00200", symbol := "¬",
      notations := ["¬", "~", "not"], keywords := ["negation", "not"],
      signature := "1-ary prefix",
      keyPatterns := ["¬φ"],
      keyEquations := ["¬¬φ ↔ φ (classical)"],
      notes := "Logical negation" },

    { id := "emp.and", orderKey := "00201", symbol := "∧",
      notations := ["∧", "and"], keywords := ["conjunction", "and"],
      signature := "2-ary infix",
      keyPatterns := ["φ ∧ ψ"],
      keyEquations := ["φ ∧ ψ ↔ ψ ∧ φ"],
      notes := "Logical conjunction" },

    { id := "emp.or", orderKey := "00202", symbol := "∨",
      notations := ["∨", "or"], keywords := ["disjunction", "or"],
      signature := "2-ary infix",
      keyPatterns := ["φ ∨ ψ"],
      keyEquations := ["φ ∨ ψ ↔ ψ ∨ φ"],
      notes := "Logical disjunction" },

    { id := "emp.implies", orderKey := "00203", symbol := "→",
      notations := ["→", "⇒", "implies"], keywords := ["implication", "implies"],
      signature := "2-ary infix",
      keyPatterns := ["φ → ψ"],
      keyEquations := ["φ → ψ ↔ ¬φ ∨ ψ"],
      notes := "Material implication" },

    { id := "emp.iff", orderKey := "00204", symbol := "↔",
      notations := ["↔", "⇔", "iff"], keywords := ["biconditional", "if and only if"],
      signature := "2-ary infix",
      keyPatterns := ["φ ↔ ψ"],
      keyEquations := ["φ ↔ ψ ↔ (φ → ψ) ∧ (ψ → φ)"],
      notes := "Logical equivalence" },

    { id := "emp.forall", orderKey := "00210", symbol := "∀",
      notations := ["∀", "forall"], keywords := ["universal quantifier", "for all"],
      signature := "binder",
      keyPatterns := ["∀x φ"],
      keyEquations := ["¬∀x φ ↔ ∃x ¬φ"],
      notes := "Universal quantifier" },

    { id := "emp.exists", orderKey := "00211", symbol := "∃",
      notations := ["∃", "exists"], keywords := ["existential quantifier", "there exists"],
      signature := "binder",
      keyPatterns := ["∃x φ"],
      keyEquations := ["¬∃x φ ↔ ∀x ¬φ"],
      notes := "Existential quantifier" },

    { id := "emp.uniqueexists", orderKey := "00212", symbol := "∃!",
      notations := ["∃!", "exists unique"], keywords := ["unique existence", "exists uniquely"],
      signature := "binder",
      keyPatterns := ["∃!x φ"],
      keyEquations := ["∃!x φ ↔ ∃x (φ ∧ ∀y (φ[y/x] → y = x))"],
      notes := "Unique existential quantifier" },

    -- ──────────────────────────────────────────────
    -- 00300–00310  Arithmetic operators
    -- ──────────────────────────────────────────────
    { id := "emp.plus", orderKey := "00300", symbol := "+",
      notations := ["+", "plus"], keywords := ["addition", "plus", "sum"],
      signature := "2-ary infix",
      keyPatterns := ["x + y"],
      keyEquations := ["x + y = y + x", "(x + y) + z = x + (y + z)", "x + 0 = x"],
      notes := "Addition" },

    { id := "emp.times", orderKey := "00301", symbol := "·",
      notations := ["·", "×", "*", "times"], keywords := ["multiplication", "product", "times"],
      signature := "2-ary infix",
      keyPatterns := ["x · y"],
      keyEquations := ["x · y = y · x", "x · 1 = x", "x · 0 = 0"],
      notes := "Multiplication" },

    -- ──────────────────────────────────────────────
    -- 00400–00520  Relations & sets
    -- ──────────────────────────────────────────────
    { id := "emp.eq", orderKey := "00400", symbol := "=",
      notations := ["=", "eq"], keywords := ["equality", "equal"],
      signature := "2-ary infix",
      keyPatterns := ["x = y"],
      keyEquations := ["x = x", "x = y → y = x", "x = y ∧ y = z → x = z"],
      notes := "Equality" },

    { id := "emp.in", orderKey := "00500", symbol := "∈",
      notations := ["∈", "in"], keywords := ["membership", "element of"],
      signature := "2-ary infix",
      keyPatterns := ["x ∈ A"],
      keyEquations := [],
      notes := "Set membership" },

    { id := "emp.subseteq", orderKey := "00503", symbol := "⊆",
      notations := ["⊆", "subseteq"], keywords := ["subset", "contained in"],
      signature := "2-ary infix",
      keyPatterns := ["A ⊆ B"],
      keyEquations := ["A ⊆ B ↔ ∀x (x ∈ A → x ∈ B)"],
      notes := "Subset relation" },

    { id := "emp.emptyset", orderKey := "00513", symbol := "∅",
      notations := ["∅", "emptyset", "{}"], keywords := ["empty set"],
      signature := "0-ary constant",
      keyPatterns := ["∅"],
      keyEquations := ["∀x (x ∉ ∅)"],
      notes := "Empty set" },

    -- ──────────────────────────────────────────────
    -- 00600–00630  Functions
    -- ──────────────────────────────────────────────
    { id := "emp.comp", orderKey := "00602", symbol := "∘",
      notations := ["∘", "circ", "compose"], keywords := ["composition", "function composition"],
      signature := "2-ary infix",
      keyPatterns := ["f ∘ g"],
      keyEquations := ["(f ∘ g)(x) = f(g(x))"],
      notes := "Function composition" },

    { id := "emp.inv", orderKey := "00603", symbol := "⁻¹",
      notations := ["⁻¹", "inverse"], keywords := ["inverse", "inverse function"],
      signature := "1-ary postfix",
      keyPatterns := ["f⁻¹"],
      keyEquations := ["f⁻¹ ∘ f = id", "f ∘ f⁻¹ = id"],
      notes := "Inverse function" },

    { id := "emp.injective", orderKey := "00620", symbol := "injective",
      notations := ["injective", "1-1"], keywords := ["injective", "one-to-one"],
      signature := "property",
      keyPatterns := ["injective f"],
      keyEquations := ["f(x) = f(y) → x = y"],
      notes := "Injective function" },

    { id := "emp.surjective", orderKey := "00621", symbol := "surjective",
      notations := ["surjective", "onto"], keywords := ["surjective", "onto"],
      signature := "property",
      keyPatterns := ["surjective f"],
      keyEquations := ["∀y ∃x (f(x) = y)"],
      notes := "Surjective function" },

    { id := "emp.bijective", orderKey := "00622", symbol := "bijective",
      notations := ["bijective", "bijection"], keywords := ["bijective", "bijection", "one-to-one correspondence"],
      signature := "property",
      keyPatterns := ["bijective f"],
      keyEquations := ["injective f ∧ surjective f"],
      notes := "Bijective function" },

    -- ──────────────────────────────────────────────
    -- 00800–00920  Number sets & analysis
    -- ──────────────────────────────────────────────
    { id := "emp.nat", orderKey := "00800", symbol := "ℕ",
      notations := ["ℕ", "N", "nat"], keywords := ["natural numbers"],
      signature := "set",
      keyPatterns := ["ℕ"],
      keyEquations := [],
      notes := "Natural numbers" },

    { id := "emp.real", orderKey := "00803", symbol := "ℝ",
      notations := ["ℝ", "R", "real"], keywords := ["real numbers"],
      signature := "set",
      keyPatterns := ["ℝ"],
      keyEquations := [],
      notes := "Real numbers" },

    { id := "emp.integral", orderKey := "01800", symbol := "∫",
      notations := ["∫", "integral"], keywords := ["integral", "integration"],
      signature := "binder",
      keyPatterns := ["∫ f", "∫_a^b f(x) dx"],
      keyEquations := [],
      notes := "Integral" },

    { id := "emp.sum", orderKey := "00900", symbol := "∑",
      notations := ["∑", "sum"], keywords := ["summation", "sum"],
      signature := "binder",
      keyPatterns := ["∑ a_i"],
      keyEquations := [],
      notes := "Summation" },

    -- ──────────────────────────────────────────────
    -- 02100  Softmax & information
    -- ──────────────────────────────────────────────
    { id := "emp.softmax", orderKey := "02100", symbol := "softmax",
      notations := ["softmax"], keywords := ["softmax", "normalized exponential"],
      signature := "operator",
      keyPatterns := ["softmax(z)", "softmax(z/τ)"],
      keyEquations := ["softmax(z)_v = exp(z_v) / ∑_u exp(z_u)"],
      notes := "Softmax function" },

    { id := "emp.entropy", orderKey := "02200", symbol := "H",
      notations := ["H", "H(P)"], keywords := ["Shannon entropy", "entropy"],
      signature := "1-ary",
      keyPatterns := ["H(P)"],
      keyEquations := ["H(P) = −∑ P_i log P_i"],
      notes := "Shannon entropy" },

    -- ──────────────────────────────────────────────
    -- 02300+  Cosmology / specialised (examples)
    -- ──────────────────────────────────────────────
    { id := "emp.hubble", orderKey := "02300", symbol := "H(z)",
      notations := ["H(z)", "Hubble"], keywords := ["Hubble parameter", "expansion rate"],
      signature := "function",
      keyPatterns := ["H(z)"],
      keyEquations := [],
      notes := "Hubble parameter" },

    { id := "emp.redshift", orderKey := "02313", symbol := "z",
      notations := ["z"], keywords := ["redshift"],
      signature := "variable",
      keyPatterns := ["z"],
      keyEquations := [],
      notes := "Cosmological redshift" }
  ]

/-- Lookup helpers (pure data queries). -/
def findById (id : String) : Option EmpSymbol :=
  library.find? (·.id == id)

def findByKeyword (kw : String) : Array EmpSymbol :=
  library.filter (fun e => e.keywords.any (· == kw))

def findByNotation (n : String) : Array EmpSymbol :=
  library.filter (fun e => e.symbol == n || e.notations.contains n)

end EmpLibrary
