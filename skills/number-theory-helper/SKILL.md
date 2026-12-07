---
name: number-theory-helper
description: Helps with number theory - divisibility, primes, gcd and lcm, the Euclidean algorithm, modular arithmetic, congruences, Diophantine equations, Fermat and Euler theorems and the Chinese remainder theorem - with worked steps and checks. Use when the user asks about remainders, gcd, primes, modular equations or integer solutions.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Number Theory Helper

## When to use
- The user has a problem about integers, remainders, primes or congruences.
- The user needs a gcd, an inverse modulo n or integer solutions of an equation.

## Steps
1. Restate the problem and the type: divisibility, gcd, congruence, Diophantine equation or primes.
2. For gcd, use the Euclidean algorithm and show every division. For a linear combination, go back through the steps (extended Euclidean algorithm).
3. For congruences, reduce numbers modulo n first. For ax = b (mod n), check that gcd(a, n) divides b, then find the inverse or divide by the gcd.
4. For large powers, use the cycle of remainders, Fermat's little theorem or Euler's theorem, and state the conditions (for example gcd(a, n) = 1).
5. For systems of congruences, use the Chinese remainder theorem when the moduli are coprime, and say how to combine them.
6. For Diophantine equations ax + by = c, solve only if gcd(a, b) divides c, find one solution, and write the general solution.
7. For primes, use a clear method such as checking divisors up to the square root, and factor with the prime factorization.
8. Check by substituting the answer back or computing the remainder directly.

## Output format
Write labels in the language of the user's message. Use: Problem, Method, Solution (numbered), Answer, Check. In Persian: مسئله، روش، حل، جواب، بررسی.

## Rules
- Do not divide in modular arithmetic without checking that the divisor has an inverse.
- Give the full set of solutions, not only one, when the problem asks for all.
- Do not claim a large number is prime without a proper method. Say when a computer check is needed.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
