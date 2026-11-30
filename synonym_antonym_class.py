from dataclasses import dataclass, field
from typing import List, Dict, Set
from collections import defaultdict

# ============================================================
# Synonym / Antonym Dictionary for the Translator
# ============================================================

class SynonymAntonymDict:
    """
    Simple bidirectional synonym / antonym dictionary.
    Used by the Translator to improve pattern matching robustness.
    """

    def __init__(self):
        # synonym_groups: list of sets. All words in a set are considered synonyms.
        self.synonym_groups: List[Set[str]] = []
        # antonyms: word -> set of antonyms
        self.antonyms: Dict[str, Set[str]] = defaultdict(set)

    def add_synonyms(self, *words: str):
        """Add a group of mutual synonyms (case-insensitive)."""
        normalized = {w.lower().strip() for w in words if w.strip()}
        if len(normalized) < 2:
            return

        # Merge with any existing groups that overlap
        merged = set(normalized)
        remaining_groups = []
        for group in self.synonym_groups:
            if group & merged:
                merged |= group
            else:
                remaining_groups.append(group)
        remaining_groups.append(merged)
        self.synonym_groups = remaining_groups

    def add_antonyms(self, word1: str, word2: str):
        """Declare two words as antonyms (bidirectional)."""
        w1, w2 = word1.lower().strip(), word2.lower().strip()
        if w1 and w2 and w1 != w2:
            self.antonyms[w1].add(w2)
            self.antonyms[w2].add(w1)

    def get_synonyms(self, word: str) -> Set[str]:
        """Return all known synonyms of a word (including itself)."""
        w = word.lower().strip()
        for group in self.synonym_groups:
            if w in group:
                return group.copy()
        return {w}

    def is_antonym(self, word1: str, word2: str) -> bool:
        return word2.lower().strip() in self.antonyms.get(word1.lower().strip(), set())

    def expand_keywords(self, keywords: List[str]) -> Set[str]:
        """Expand a list of keywords with all their synonyms."""
        expanded = set()
        for kw in keywords:
            expanded |= self.get_synonyms(kw)
        return expanded


# ------------------------------------------------------------
# Bootstrap synonym / antonym data (extend as needed)
# ------------------------------------------------------------

def build_default_syn_ant_dict() -> SynonymAntonymDict:
    d = SynonymAntonymDict()

    # --- Synonym groups ---
    d.add_synonyms("zero", "null", "nil", "additive identity")
    d.add_synonyms("one", "unit", "multiplicative identity", "unity")
    d.add_synonyms("addition", "plus", "sum", "add")
    d.add_synonyms("multiplication", "times", "product", "multiply", "·", "×")
    d.add_synonyms("subtraction", "minus", "difference")
    d.add_synonyms("division", "divide", "quotient")
    d.add_synonyms("forall", "for all", "universal quantifier", "∀")
    d.add_synonyms("exists", "there exists", "existential quantifier", "∃")
    d.add_synonyms("implies", "implication", "if then", "→", "⇒")
    d.add_synonyms("iff", "if and only if", "biconditional", "↔", "⇔")
    d.add_synonyms("not", "negation", "¬", "~")
    d.add_synonyms("and", "conjunction", "∧")
    d.add_synonyms("or", "disjunction", "∨")
    d.add_synonyms("equal", "equality", "equals", "=")
    d.add_synonyms("less than", "smaller", "<")
    d.add_synonyms("greater than", "larger", ">")
    d.add_synonyms("element of", "in", "∈", "membership")
    d.add_synonyms("subset", "contained in", "⊆", "⊂")
    d.add_synonyms("function", "map", "mapping")
    d.add_synonyms("inverse", "opposite", "reciprocal")
    d.add_synonyms("compose", "composition", "∘")

    # --- Antonyms ---
    d.add_antonyms("zero", "one")
    d.add_antonyms("addition", "subtraction")
    d.add_antonyms("multiplication", "division")
    d.add_antonyms("forall", "exists")
    d.add_antonyms("and", "or")
    d.add_antonyms("less than", "greater than")
    d.add_antonyms("positive", "negative")
    d.add_antonyms("finite", "infinite")
    d.add_antonyms("injective", "surjective")   # not perfect antonyms but useful contrast

    return d


# ============================================================
# Integration into the Translator
# ============================================================

class Translator:
    def __init__(self, library: EmpLibrary, syn_ant: SynonymAntonymDict = None):
        self.library = library
        self.syn_ant = syn_ant or build_default_syn_ant_dict()

    def pattern_match(self, custom: CustomDefinition) -> List[MatchCandidate]:
        candidates = []

        # Expand user keywords with synonyms
        user_kws_expanded = self.syn_ant.expand_keywords(custom.keywords)

        for emp in self.library.symbols:
            score = 0
            reasons = []

            # --- Keyword / synonym overlap ---
            emp_kws = set(k.lower() for k in emp.keywords)
            overlap = user_kws_expanded & emp_kws
            if overlap:
                score += len(overlap) * 3
                reasons.append(f"keyword/synonym overlap: {sorted(overlap)}")

            # --- Antonym penalty (optional but useful) ---
            antonym_hits = 0
            for uk in user_kws_expanded:
                for ek in emp_kws:
                    if self.syn_ant.is_antonym(uk, ek):
                        antonym_hits += 1
            if antonym_hits:
                score -= antonym_hits * 4
                reasons.append(f"antonym conflict: {antonym_hits}")

            # --- Notation / name match ---
            if custom.name == emp.symbol or custom.name in emp.notations:
                score += 5
                reasons.append("name/notation match")

            # --- Equation surface overlap ---
            eq_overlap = set(custom.intended_equations) & set(emp.key_equations)
            if eq_overlap:
                score += len(eq_overlap) * 6
                reasons.append(f"equation overlap: {sorted(eq_overlap)}")

            if score > 0:
                candidates.append(MatchCandidate(emp=emp, score=score, reasons=reasons))

        candidates.sort(key=lambda c: c.score, reverse=True)
        return candidates
