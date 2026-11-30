class Translator:
    def __init__(self, library: EmpLibrary, syn_dict: SynonymDict = None):
        self.library = library
        self.syn_dict = syn_dict or build_default_synonym_dict()

    def pattern_match(self, custom: CustomDefinition) -> List[MatchCandidate]:
        candidates = []
        user_kws_expanded = self.syn_dict.expand_keywords(custom.keywords)

        for emp in self.library.symbols:
            score = 0
            reasons = []

            # Keyword + synonym overlap
            emp_kws = {k.lower() for k in emp.keywords}
            overlap = user_kws_expanded & emp_kws
            if overlap:
                score += len(overlap) * 3
                reasons.append(f"keyword/synonym overlap: {sorted(overlap)}")

            # Name / notation match
            if custom.name == emp.symbol or custom.name in emp.notations:
                score += 5
                reasons.append("name/notation match")

            # Equation surface overlap
            eq_overlap = set(custom.intended_equations) & set(emp.key_equations)
            if eq_overlap:
                score += len(eq_overlap) * 6
                reasons.append(f"equation overlap: {sorted(eq_overlap)}")

            if score > 0:
                candidates.append(MatchCandidate(emp=emp, score=score, reasons=reasons))

        candidates.sort(key=lambda c: c.score, reverse=True)
        return candidates
