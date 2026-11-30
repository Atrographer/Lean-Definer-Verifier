from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Set
from emp_library import EmpLibrary, EmpSymbol, CustomDefinition  # adjust import
from synonyms import SynonymDict, build_default_synonym_dict


@dataclass
class MatchCandidate:
    emp: EmpSymbol
    score: float
    reasons: List[str] = field(default_factory=list)


class Translator:
    def __init__(self, library: EmpLibrary, syn_dict: SynonymDict | None = None):
        self.library = library
        self.syn = syn_dict or build_default_synonym_dict()

    def pattern_match(
        self,
        custom: CustomDefinition,
        top_k: int = 12,
        min_score: float = 1.5,
    ) -> List[MatchCandidate]:

        user_kws = self.syn.expand(custom.keywords + [custom.name])
        user_name = custom.name.lower().strip()
        user_eqs = {EmpSymbol._normalize_eq(eq) for eq in custom.intended_equations}

        # Indexed candidate pool
        pool: Set[EmpSymbol] = set()
        for kw in user_kws:
            pool.update(self.library.keyword_index.get(kw, []))
        pool.update(self.library.notation_index.get(user_name, []))

        if len(pool) < 8:  # safety fallback
            pool.update(self.library.symbols)

        candidates: List[MatchCandidate] = []
        for emp in pool:
            score = 0.0
            reasons = []

            overlap = user_kws & emp._norm_keywords
            if overlap:
                score += len(overlap) * 2.8
                reasons.append(f"keywords: {sorted(overlap)}")

            if user_name in emp._norm_notations:
                score += 6.0
                reasons.append("name/notation match")

            eq_overlap = user_eqs & emp._norm_equations
            if eq_overlap:
                score += len(eq_overlap) * 7.5
                reasons.append(f"equation overlap ({len(eq_overlap)})")

            if score >= min_score:
                candidates.append(MatchCandidate(emp=emp, score=score, reasons=reasons))

        candidates.sort(key=lambda c: c.score, reverse=True)
        return candidates[:top_k]
