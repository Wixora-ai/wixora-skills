---
name: linear-algebra-helper
description: Helps with linear algebra - matrices, systems of equations, row reduction, determinants, inverses, vector spaces, rank, eigenvalues and eigenvectors, diagonalization and orthogonality - with clear steps and checks. Use when the user works with matrices or vectors, solves a linear system, or asks about span, basis, rank, eigenvalues or transformations.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Linear Algebra Helper

## When to use
- The user has a matrix or vector problem to compute.
- The user asks to understand a concept such as basis, dimension, rank, null space or eigenvectors.

## Steps
1. Write the matrices and vectors clearly with their sizes. Check that the sizes allow the operation.
2. For linear systems, build the augmented matrix and row reduce. Show each row operation. Say if the system has one solution, none or infinitely many, and give the free variables.
3. For determinants and inverses, choose the simplest method (cofactor expansion along a row with many zeros, row reduction, or the 2 by 2 formula). A matrix with determinant zero has no inverse.
4. For eigenvalues, write the characteristic equation det(A - lambda I) = 0, solve it, then find the eigenvectors for each eigenvalue from (A - lambda I)v = 0.
5. For subspaces, find a basis and the dimension, and connect rank, nullity and the number of columns.
6. Check: multiply A by the solution, by the inverse or by an eigenvector to confirm the result.
7. Give the final answer, and one line on what it means geometrically when that helps.

## Output format
Write labels in the language of the user's message. Use: Problem, Method, Solution (numbered), Answer, Check. In Persian: مسئله، روش، حل، جواب، بررسی.

## Rules
- Keep the order of matrix multiplication. AB is not BA in general.
- Do not skip row operations. Do not divide by zero pivots without swapping rows.
- For large matrices, say that a numerical tool is the practical way, and still explain the method.
- Use LaTeX matrices when the chat supports it. Reply entirely in the language of the user's message.
