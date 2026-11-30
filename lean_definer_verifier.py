from dataclasses import dataclass, field
from typing import List, Optional, Dict
from pathlib import Path
import json

# ============================================================
# 1. Empirical Mathematical Symbol Library
#    Standalone data. No implementations, no formal links.
# ============================================================

@dataclass
class EmpSymbol:
    id: str
    order_key: str
    symbol: str
    notations: List[str]
    keywords: List[str]
    signature: str
    key_patterns: List[str]
    key_equations: List[str]
    notes: str

class EmpLibrary:
    """Ordered empirical symbol library (numerically-alphabetically through infinity)."""

    def __init__(self):
        self.symbols: List[EmpSymbol] = []

    def add(self, symbol: EmpSymbol):
        self.symbols.append(symbol)
        # Keep sorted by order_key
        self.symbols.sort(key=lambda s: s.order_key)

    def find_by_keyword(self, keyword: str) -> List[EmpSymbol]:
        return [s for s in self.symbols if keyword.lower() in [k.lower() for k in s.keywords]]

    def find_by_notation(self, notation: str) -> List[EmpSymbol]:
        return [s for s in self.symbols
                if notation == s.symbol or notation in s.notations]

    def load_from_list(self, data: List[dict]):
        for entry in data:
            self.add(EmpSymbol(**entry))

    def to_dict_list(self) -> List[dict]:
        return [s.__dict__ for s in self.symbols]


# Bootstrap segment (can be extended indefinitely)
BOOTSTRAP_DATA = [
    {
        "id": "emp.0",
        "order_key": "00001",
        "symbol": "0",
        "notations": ["0", "zero"],
        "keywords": ["zero", "additive identity", "null"],
        "signature": "0-ary constant",
        "key_patterns": ["0"],
        "key_equations": ["0 + x = x", "x + 0 = x", "0 * x = 0"],
        "notes": "Additive identity"
    },
    {
        "id": "emp.1",
        "order_key": "00002",
        "symbol": "1",
        "notations": ["1", "one"],
        "keywords": ["one", "multiplicative identity", "unit"],
        "signature": "0-ary constant",
        "key_patterns": ["1"],
        "key_equations": ["1 * x = x", "x * 1 = x"],
        "notes": "Multiplicative identity"
    },
    {
        "id": "emp.plus",
        "order_key": "00300",
        "symbol": "+",
        "notations": ["+", "plus"],
        "keywords": ["addition", "plus", "sum"],
        "signature": "2-ary infix",
        "key_patterns": ["x + y"],
        "key_equations": ["x + y = y + x", "(x + y) + z = x + (y + z)", "x + 0 = x"],
        "notes": "Addition"
    },
    {
        "id": "emp.forall",
        "order_key": "00210",
        "symbol": "∀",
        "notations": ["∀", "forall"],
        "keywords": ["universal quantifier", "for all"],
        "signature": "binder",
        "key_patterns": ["∀x φ", "∀x:α φ"],
        "key_equations": ["¬∀x φ ↔ ∃x ¬φ"],
        "notes": "Universal quantifier"
    },
]

# ============================================================
# 2. Custom Definition
# ============================================================

@dataclass
class CustomDefinition:
    name: str
    type_str: str
    value_str: str
    keywords: List[str] = field(default_factory=list)
    intended_equations: List[str] = field(default_factory=list)
    source_file: Optional[str] = None


# ============================================================
# 3. Translator + Pattern Matcher
#    Lightweight. No persistent links. Only ephemeral matching.
# ============================================================

@dataclass
class MatchCandidate:
    emp: EmpSymbol
    score: int
    reasons: List[str]


class Translator:
    def __init__(self, library: EmpLibrary):
        self.library = library

    def pattern_match(self, custom: CustomDefinition) -> List[MatchCandidate]:
        candidates = []

        for emp in self.library.symbols:
            score = 0
            reasons = []

            # Keyword overlap
            kw_overlap = set(k.lower() for k in custom.keywords) & set(k.lower() for k in emp.keywords)
            if kw_overlap:
                score += len(kw_overlap) * 2
                reasons.append(f"keywords: {sorted(kw_overlap)}")

            # Notation / symbol overlap
            if custom.name == emp.symbol or custom.name in emp.notations:
                score += 4
                reasons.append("name/notation match")

            # Equation pattern overlap (surface level)
            eq_overlap = set(custom.intended_equations) & set(emp.key_equations)
            if eq_overlap:
                score += len(eq_overlap) * 5
                reasons.append(f"equation patterns: {sorted(eq_overlap)}")

            if score > 0:
                candidates.append(MatchCandidate(emp=emp, score=score, reasons=reasons))

        # Highest score first
        candidates.sort(key=lambda c: c.score, reverse=True)
        return candidates


# ============================================================
# 4. Verification Preparer
#    Python side only prepares the mathematical obligations.
#    Actual checking is expected to be done by Lean.
# ============================================================

@dataclass
class VerificationObligation:
    custom_name: str
    empirical_id: str
    empirical_symbol: str
    equations_to_check: List[str]
    notes: str


class VerifierPreparer:
    """Prepares clean verification obligations for Lean.
    Does not perform the mathematical proof itself.
    """

    def prepare(self, custom: CustomDefinition, matches: List[MatchCandidate]) -> List[VerificationObligation]:
        obligations = []
        for match in matches:
            obligations.append(VerificationObligation(
                custom_name=custom.name,
                empirical_id=match.emp.id,
                empirical_symbol=match.emp.symbol,
                equations_to_check=match.emp.key_equations,
                notes=match.emp.notes
            ))
        return obligations

    def render_lean_obligations(self, obligations: List[VerificationObligation]) -> str:
        """Render as Lean-style comments / statements that can be checked externally."""
        lines = []
        for ob in obligations:
            lines.append(f"-- Verification for custom `{ob.custom_name}` ~ empirical `{ob.empirical_symbol}` ({ob.empirical_id})")
            lines.append(f"-- Notes: {ob.notes}")
            for eq in ob.equations_to_check:
                lines.append(f"-- Check: {eq}")
            lines.append("")
        return "\n".join(lines)


# ============================================================
# 5. Thin "Wrapper" (conceptual)
#    In pure Python this is only a placeholder for future Lean interop.
# ============================================================

class LeanWrapper:
    """Placeholder. In a real system this would call Lean / lake / REPL.
    Here it only records that formal verification is external.
    """
    def check(self, lean_code: str) -> str:
        return (
            "Formal verification is performed by Lean.\n"
            "Python only prepared the obligations.\n\n"
            + lean_code
        )


# ============================================================
# Example usage
# ============================================================

if __name__ == "__main__":
    # Load empirical library
    lib = EmpLibrary()
    lib.load_from_list(BOOTSTRAP_DATA)

    # A custom definition (would normally come from a separate user file)
    custom = CustomDefinition(
        name="myAdd",
        type_str="α → α → α",
        value_str="...",
        keywords=["addition", "plus", "sum"],
        intended_equations=["x + y = y + x", "x + 0 = x"]
    )

    # Translate / pattern match
    translator = Translator(lib)
    matches = translator.pattern_match(custom)

    print("=== Pattern Match Results ===")
    for m in matches:
        print(f"[{m.score}] {m.emp.symbol} ({m.emp.id}) — {m.reasons}")

    # Prepare verification obligations
    preparer = VerifierPreparer()
    obligations = preparer.prepare(custom, matches)
    lean_text = preparer.render_lean_obligations(obligations)

    print("\n=== Prepared Lean Verification Obligations ===")
    print(lean_text)

    # Hand off to (placeholder) Lean wrapper
    wrapper = LeanWrapper()
    print(wrapper.check(lean_text))
