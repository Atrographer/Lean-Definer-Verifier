from typing import List, Set

class SynonymDict:
    def __init__(self):
        self.groups: List[Set[str]] = []

    def add_synonyms(self, *words: str) -> None:
        normalized = {w.lower().strip() for w in words if w.strip()}
        if len(normalized) < 2:
            return
        merged = set(normalized)
        remaining = []
        for g in self.groups:
            if g & merged:
                merged |= g
            else:
                remaining.append(g)
        remaining.append(merged)
        self.groups = remaining

    def get_synonyms(self, word: str) -> Set[str]:
        w = word.lower().strip()
        for g in self.groups:
            if w in g:
                return g.copy()
        return {w}

    def expand(self, terms: List[str]) -> Set[str]:
        expanded: Set[str] = set()
        for t in terms:
            expanded |= self.get_synonyms(t)
        return expanded


def build_default_synonym_dict() -> SynonymDict:
    d = SynonymDict()
    d.add_synonyms("zero", "null", "nil", "additive identity")
    d.add_synonyms("one", "unit", "multiplicative identity", "unity")
    d.add_synonyms("addition", "plus", "sum", "add")
    d.add_synonyms("multiplication", "times", "product", "multiply", "·", "×")
    d.add_synonyms("forall", "for all", "universal quantifier", "∀")
    d.add_synonyms("exists", "there exists", "existential quantifier", "∃")
    d.add_synonyms("implies", "imply", "implication", "if then", "→", "⇒")
    d.add_synonyms("iff", "if and only if", "biconditional", "↔", "⇔")
    d.add_synonyms("function", "map", "mapping", "arrow", "morphism")
    d.add_synonyms("compose", "composition", "∘")
    d.add_synonyms("inverse", "opposite", "reciprocal")
    d.add_synonyms("injective", "injection", "one-to-one", "1-1")
    d.add_synonyms("surjective", "surjection", "onto")
    d.add_synonyms("bijective", "bijection", "biject", "bijecting", "one-to-one correspondence")
    d.add_synonyms("element of", "in", "∈", "membership")
    d.add_synonyms("subset", "contained in", "⊆", "⊂")
    d.add_synonyms("integral", "∫", "integration")
    d.add_synonyms("sum", "summation", "∑")
    d.add_synonyms("softmax", "softargmax")
    d.add_synonyms("entropy", "shannon entropy", "H")
    return d
