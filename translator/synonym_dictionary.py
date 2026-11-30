from typing import List, Dict, Set
from collections import defaultdict

class SynonymDict:
    """
    Synonym-only dictionary for the Translator.
    No antonyms.
    """

    def __init__(self):
        self.synonym_groups: List[Set[str]] = []

    def add_synonyms(self, *words: str):
        """Add a group of mutual synonyms (case-insensitive)."""
        normalized = {w.lower().strip() for w in words if w.strip()}
        if len(normalized) < 2:
            return

        merged = set(normalized)
        remaining_groups = []
        for group in self.synonym_groups:
            if group & merged:
                merged |= group
            else:
                remaining_groups.append(group)
        remaining_groups.append(merged)
        self.synonym_groups = remaining_groups

    def get_synonyms(self, word: str) -> Set[str]:
        w = word.lower().strip()
        for group in self.synonym_groups:
            if w in group:
                return group.copy()
        return {w}

    def expand_keywords(self, keywords: List[str]) -> Set[str]:
        expanded = set()
        for kw in keywords:
            expanded |= self.get_synonyms(kw)
        return expanded


def build_default_synonym_dict() -> SynonymDict:
    d = SynonymDict()

    # Core synonym groups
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
 duals stay as synonyms only when appropriate, no penalties)
    d.add_synonyms("or", "disjunction", "∨")
    d.add_synonyms("equal", "equality", "equals", "=")
    d.add_synonyms("less than", "smaller", "<")
    d.add_synonyms("greater than", "larger", ">")
    d.add_synonyms("element of", "in", "∈", "membership")
    d.add_synonyms("subset", "contained in", "⊆", "⊂")
    d.add_synonyms("function", "map", "mapping")
    d.add_synonyms("inverse", "opposite", "reciprocal")
    d.add_synonyms("compose", "composition", "∘")

    return d
