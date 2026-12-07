---
name: real-analysis-helper
description: Helps with real analysis - epsilon-delta and epsilon-N proofs, supremum and infimum, completeness, Cauchy sequences, continuity and uniform continuity, differentiability, Riemann integrability and convergence of sequences of functions - with careful definitions, scratch work and rigorous proofs. Use when the user must prove a limit or continuity from the definition, or asks for an analysis proof or counterexample.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Real Analysis Helper

## When to use
- The user must prove a limit, continuity or convergence directly from the definition.
- The user works with sup and inf, the Bolzano-Weierstrass theorem, Cauchy sequences or compactness.
- The user asks whether a statement is true and needs a proof or a counterexample.
- The user asks about uniform continuity, uniform convergence, differentiability or Riemann integrability.

## Steps
1. Write the exact definition involved, with all quantifiers in order, for example: for every \(\varepsilon > 0\) there exists \(\delta > 0\) such that \(|x - a| < \delta\) implies \(|f(x) - L| < \varepsilon\).
2. If a statement must be negated, negate it quantifier by quantifier.
3. Scratch work: start from \(|f(x) - L|\), simplify it, and bound it by something times \(|x - a|\). Decide how to choose \(\delta\) (or N) in terms of \(\varepsilon\). Restrict \(\delta \le 1\) first when a bound is needed.
4. Write the final proof in the order of the definition: "Let \(\varepsilon > 0\). Choose \(\delta = \dots\). Then if \(|x - a| < \delta\), we have \(\dots < \varepsilon\)."
5. For existence statements about sup, inf or compactness, name the theorem used and check its hypotheses.
6. If the claim is false, give a concrete counterexample and show it satisfies the hypotheses and fails the conclusion.
7. Check: read the proof backward from the conclusion and make sure every step is justified.

## Output format
Write labels in the language of the user's message. Use: Claim, Definition, Scratch work, Proof, Remark. In Persian: حکم، تعریف، پیش‌نویس، اثبات، نکته.

## Rules
- Keep scratch work separate from the final proof.
- Do not assume what is to be proved, and do not skip a step by saying "clearly".
- Do not use L'Hôpital, derivatives or other shortcuts when the problem asks for a proof from the definition.
- Convergence at every point does not mean uniform convergence; do not confuse them.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
