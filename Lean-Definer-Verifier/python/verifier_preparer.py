#!/usr/bin/env python3
"""
Production-ready CustomDefinition + VerifierPreparer
====================================================
- CustomDefinition is loaded from a user JSONL file
- VerifierPreparer turns matches into Lean-ready obligations
"""

from __future__ import annotations
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict, Any, Iterator
from pathlib import Path
import json
import sys


# ──────────────────────────────────────────────────────────────
# 1. CustomDefinition
# ──────────────────────────────────────────────────────────────

@dataclass
class CustomDefinition:
    """
    A single user-defined mathematical object / statement.
    Lives in the user's own file(s), never in the Empirical Library.
    """
    name: str
    type_str: str = ""
    value_str: str = ""
    keywords: List[str] = field(default_factory=list)
    intended_equations: List[str] = field(default_factory=list)
    source_file: Optional[str] = None
    notes: str = ""

    @classmethod
    def from_dict(cls, d: Dict[str, Any], source_file: Optional[str] = None) -> "CustomDefinition":
        if "name" not in d:
            raise ValueError("CustomDefinition requires a 'name' field")
        return cls(
            name=str(d["name"]).strip(),
            type_str=str(d.get("type_str", d.get("type", ""))),
            value_str=str(d.get("value_str", d.get("value", ""))),
            keywords=[str(k) for k in d.get("keywords", [])],
            intended_equations=[str(e) for e in d.get("intended_equations", d.get("equations", []))],
            source_file=source_file or d.get("source_file"),
            notes=str(d.get("notes", "")),
        )


def load_custom_definitions_jsonl(
    path: str | Path,
    *,
    skip_errors: bool = False,
    encoding: str = "utf-8",
) -> List[CustomDefinition]:
    """
    Load user custom definitions from a JSONL file.
    One CustomDefinition object per line.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Custom definitions file not found: {path}")

    result: List[CustomDefinition] = []
    with path.open(encoding=encoding) as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                raw = json.loads(line)
                result.append(CustomDefinition.from_dict(raw, source_file=str(path)))
            except Exception as e:
                msg = f"Line {lineno}: {e}"
                if skip_errors:
                    print(f"[CustomDefinition] skip {msg}", file=sys.stderr)
                else:
                    raise ValueError(f"Failed loading {path} — {msg}") from e

    print(f"[CustomDefinition] Loaded {len(result)} custom definition(s) from {path}")
    return result


# ──────────────────────────────────────────────────────────────
# 2. VerificationObligation
# ──────────────────────────────────────────────────────────────

@dataclass
class VerificationObligation:
    custom_name: str
    empirical_id: str
    empirical_symbol: str
    equations_to_check: List[str]
    notes: str = ""
    match_score: float = 0.0
    match_reasons: List[str] = field(default_factory=list)
    custom_source: Optional[str] = None


# ──────────────────────────────────────────────────────────────
# 3. Production-ready VerifierPreparer
# ──────────────────────────────────────────────────────────────

class VerifierPreparer:
    """
    Turns Translator matches into clean obligations for Lean.
    Does not perform any mathematical proof itself.
    """

    def prepare(
        self,
        custom: CustomDefinition,
        matches: List[Any],           # List[MatchCandidate]
        *,
        max_obligations: int = 8,
    ) -> List[VerificationObligation]:
        """
        Create verification obligations from the highest-scoring matches.
        """
        obligations: List[VerificationObligation] = []

        for m in matches[:max_obligations]:
            # Support both object and dict-style MatchCandidate
            emp = getattr(m, "emp", None) or m.get("emp")
            score = getattr(m, "score", 0.0) or m.get("score", 0.0)
            reasons = getattr(m, "reasons", []) or m.get("reasons", [])

            if emp is None:
                continue

            obligations.append(VerificationObligation(
                custom_name=custom.name,
                empirical_id=getattr(emp, "id", ""),
                empirical_symbol=getattr(emp, "symbol", ""),
                equations_to_check=list(getattr(emp, "key_equations", [])),
                notes=getattr(emp, "notes", ""),
                match_score=float(score),
                match_reasons=list(reasons),
                custom_source=custom.source_file,
            ))

        return obligations

    def render_lean_comment_block(self, obligations: List[VerificationObligation]) -> str:
        """Render as Lean comments that can be turned into real goals."""
        lines = [
            "/-!",
            "  Empirical cross-verification obligations",
            "  (generated by VerifierPreparer – Lean performs the real checks)",
            "-/",
        ]
        for ob in obligations:
            lines.append("")
            lines.append(
                f"-- ▸ custom `{ob.custom_name}`  ≈  empirical `{ob.empirical_symbol}` ({ob.empirical_id})"
            )
            lines.append(f"--   score: {ob.match_score:.1f}")
            if ob.match_reasons:
                lines.append(f"--   reasons: {', '.join(ob.match_reasons)}")
            if ob.notes:
                lines.append(f"--   notes: {ob.notes}")
            if ob.custom_source:
                lines.append(f"--   source: {ob.custom_source}")
            if ob.equations_to_check:
                lines.append("--   equations to verify:")
                for eq in ob.equations_to_check:
                    lines.append(f"--     • {eq}")
            else:
                lines.append("--   (no key equations recorded)")
        lines.append("")
        return "\n".join(lines)

    def render_json(self, obligations: List[VerificationObligation], *, indent: int = 2) -> str:
        return json.dumps([asdict(ob) for ob in obligations], indent=indent, ensure_ascii=False)

    def write_lean_file(self, obligations: List[VerificationObligation], path: str | Path) -> None:
        path = Path(path)
        path.write_text(self.render_lean_comment_block(obligations), encoding="utf-8")
        print(f"[VerifierPreparer] Wrote Lean obligations → {path}")


# ──────────────────────────────────────────────────────────────
# 4. Example workflow
# ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Example: load user custom definitions from JSONL
    # customs = load_custom_definitions_jsonl("my_custom_defs.jsonl")

    # For illustration we create one inline
    custom = CustomDefinition(
        name="myBijection",
        type_str="α → β",
        keywords=["bijective", "one-to-one correspondence"],
        intended_equations=["injective f ∧ surjective f"],
        notes="User-defined bijection"
    )

    # Assume `matches` comes from the hardened Translator
    # matches = translator.pattern_match(custom)

    # preparer = VerifierPreparer()
    # obligations = preparer.prepare(custom, matches)
    # print(preparer.render_lean_comment_block(obligations))
    # preparer.write_lean_file(obligations, "obligations.lean")
