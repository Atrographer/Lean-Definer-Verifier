Lean-Definer-Verifier: An Architecture for Empirical Symbol Identity and Formal Cross-Verification

Mathematics lives in two registers at once. In the informal register a symbol is a living, historically sedimented object whose meaning shifts with context, discipline, and even individual habit. The same glyph \(\tau\) may denote a temperature, a circle constant, a proper time, or a topology; the arrow \(\to\) may signal implication, a function type, or a morphism. In the formal register, by contrast, every identifier must be unique and every declaration must sit inside a single, rigidly controlled namespace. When large language models are asked to generate, interpret, or verify mathematical content, these two registers collide. The model freely confuses overloaded empirical usages; the proof assistant refuses to recognise surface syntax that has not been elaborately registered. The result is either silent misidentification or an endless proliferation of ad-hoc formalisations that never stabilise.

Lean-Definer-Verifier is offered as a deliberate architectural response to this collision. Its central claim is that the two registers should not be collapsed into one another. Instead they should be kept distinct and allowed to interact only through a controlled interface of synonym-mediated pattern matching and equation-level cross-verification. The system therefore comprises four cooperating layers whose division of labour is both practical and principled.

The first layer is the Empirical Mathematical Symbol Library \(\mathcal{E}\). It is a totally ordered collection of declarative records

\[
e = \bigl(\mathrm{id},\; \mathrm{orderKey},\; \mathrm{symbol},\; \mathrm{Notations},\; \mathrm{Keywords},\; \mathrm{Signature},\; \mathrm{Patterns},\; \mathrm{Equations},\; \mathrm{Notes}\bigr).
\]

The orderKey induces a stable linear order that runs numerically and alphabetically through infinity, guaranteeing that the library can be extended indefinitely without disturbing earlier entries. Custom definitions are cross-verified and translated against this library through synonym pattern matching. The library itself does not claim formal existence for any of its entries; it simply records, with as much fidelity as possible, the conventional notations, keywords, characterising equations, and provenance notes that practising mathematicians associate with each symbol.

The second layer is the Custom Definition Space \(\mathcal{C}\). Here the user works in a private namespace whose every declaration is under explicit authorial control. A custom definition takes the form

\[
c = \bigl(\mathrm{name},\; \mathrm{type},\; \mathrm{value},\; \mathrm{Keywords}_c,\; \mathrm{Equations}_c,\; \mathrm{source}\bigr).
\]

The purpose of this space is not isolation for its own sake, but verification through Lean and Mathlib identifiers. Once a custom definition has been matched against the empirical library, the system prepares the ground for formal checking against the concrete objects already present in Mathlib or newly declared by the user.

Between these two layers sits the Translator. It does not perform logical entailment; it performs surface association. Synonyms function as translators for possible informal synonymous mathematical phrases, expressions, and equations represented in natural language. A user’s keywords and intended equations are expanded by a synonym dictionary and then scored against the corresponding fields of each empirical record. Notation overlap and equation-surface similarity supply additional independent signals. The output is a ranked list of candidate empirical counterparts, each accompanied by an explicit list of reasons. No identification is asserted; only a graded suggestion is offered.

The final preparatory layer is the VerifierPreparer. Given a custom definition and its ranked matches, it emits a finite set of verification obligations. The purpose of these obligations is to verify through pattern-matching identities: they package the characterising equations of the matched empirical records into a form that Lean can be asked to discharge. Lean itself remains the sole core verifier. The Definer-Verifier is merely a supplement that mediates between natural-language or custom expressions and the formal kernel.

The architecture therefore realises a simple but consequential division of labour. The Empirical Library captures the living, historically stabilised language of mathematics. Custom definitions inhabit a space that can be placed in correspondence with that language through synonym-mediated pattern matching. The Translator proposes associations; the VerifierPreparer turns those associations into concrete obligations; Lean decides whether the obligations hold. Because the empirical and formal registers are never forcibly identified, the system avoids both the loss of expressive fluidity that accompanies over-formalisation and the free confusion of overloaded symbols that accompanies under-formalisation.

What emerges is not a new foundation for mathematics but a disciplined interface between two existing and indispensable modes of mathematical thought. By treating synonyms as translators of informal usage and by reserving formal authority exclusively for Lean, the architecture preserves the openness of mathematical language while still subjecting custom expressions to rigorous verification.
