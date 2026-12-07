---
name: complex-numbers-helper
description: Helps with complex numbers - algebraic, polar and exponential forms, conjugates, modulus and argument, de Moivre's theorem, nth roots and roots of unity, quadratic and polynomial equations over the complex numbers, and geometry in the complex plane. Use when the user works with i, a complex equation, powers or roots of a complex number, or sets of points described by complex conditions.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Complex Numbers Helper

## When to use
- The user adds, multiplies or divides complex numbers, or finds a conjugate, modulus or argument.
- The user converts between a + bi, polar form and exponential form.
- The user computes powers or roots of a complex number.
- The user solves an equation over the complex numbers, or describes a locus (circle, line, region) in the complex plane.

## Steps
1. Write the number as a + bi and identify the real and imaginary parts.
2. Division: multiply the numerator and denominator by the conjugate of the denominator.
3. Modulus: \(|z| = \sqrt{a^2 + b^2}\). Argument: find the angle from the quadrant of the point, not only from \(\arctan(b/a)\). Use the principal argument in \((-\pi, \pi]\) unless told otherwise.
4. Polar form: \(z = r(\cos\theta + i\sin\theta) = re^{i\theta}\). Products multiply moduli and add arguments.
5. Powers: de Moivre, \(z^n = r^n(\cos n\theta + i\sin n\theta)\).
6. Roots: the nth roots of \(z = re^{i\theta}\) are \(r^{1/n}e^{i(\theta + 2\pi k)/n}\) for \(k = 0, 1, \dots, n-1\). Give all n roots and note that they sit on a circle at equal angles.
7. Equations: for a quadratic with a negative discriminant, use \(\sqrt{-D} = i\sqrt{D}\). For equations with z and its conjugate, write z = x + yi and compare real and imaginary parts.
8. Loci: translate \(|z - z_0| = r\), \(|z - a| = |z - b|\) or \(\arg(z - z_0) = \alpha\) into geometry, and confirm with coordinates.
9. Check: substitute a root back, or compare the modulus and argument of the result with the polar form.

## Output format
Write labels in the language of the user's message. Use: Given, Method, Solution (numbered), Answer, Check. In Persian: داده‌ها، روش، حل، جواب، بررسی.

## Rules
- Never write \(\sqrt{-a}\sqrt{-b} = \sqrt{ab}\) for positive a and b; rewrite with i first.
- A nonzero complex number has exactly n distinct nth roots. Do not stop at one.
- State whether angles are in radians or degrees and which interval the argument uses.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
