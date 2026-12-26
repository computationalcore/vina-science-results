# The Problems

This page is for students and researchers from other fields. You need basic calculus and some probability, nothing more. For each problem: the question, why people care, and where it stands.

## Ramsey multiplicity of K8

**Question.** Take n points and connect every two of them. This is the complete graph on n points. Color each connection red or blue. A group of 8 points is monochromatic if its 28 connections have the same color. What is the smallest possible share of monochromatic groups, when n is very large? This number is called c8.

**First idea.** Flip a coin for each connection. A group is all red with probability 2^-28 and all blue with probability 2^-28, so the share is 2^-27. In 1962 Erdős guessed that nothing beats the coin. In 1989 Thomason showed that this is wrong.

**Why people care.** Ramsey theory says that total disorder is impossible: some order always appears. This number measures how much.

**Where it stands.** Our coloring has 0.6302 times the share of the coin. The best proven lower bound we know is about 1,500 times smaller, so the true value is far from known.

## Constant weight code A(26,8,10)

**Question.** A word is a row of 26 bits with exactly ten ones. Any two words must differ in at least 8 places. How many words can a list like this have? The largest number is called A(26,8,10).

**Why people care.** If a few bits of a word are damaged, it is still closer to the right word than to any other, so the error can be corrected. With distance 8, up to 3 wrong bits can be repaired. It is also a packing problem: how many sets of ten fit into 26 elements, if two of them share at most six?

**Where it stands.** We have 1581 words. The table of Andries Brouwer has 1520, and an upper bound of 3496. Trying all lists is impossible. We only looked at lists with a symmetry, which makes the search much smaller.

## The three autocorrelation inequalities

They are about the convolution of a function with itself:

```math
(f * f)(t) = \int f(t-x)\, f(x)\, dx
```

If f is the density of a random number, f * f is the density of the sum of two such numbers. Think of two dice: each number is equally likely, but the sum has a peak at 7.

**First.** f is never negative and lives on an interval of length 1/2. How low can the peak of f * f be, compared with the square of the area of f? We want the smallest value of

```math
C = \frac{\max (f * f)}{(\int f)^2}
```

*Why people care:* it is connected with Sidon sets, which are sets of whole numbers where all sums of two elements are different. *Where it stands:* our value is 1.5026667. A lower one, 1.5026402, is published elsewhere.

**Second.** f is never negative. How flat can f * f be? We want the largest value of

```math
C = \frac{\int (f * f)^2}{\int (f * f) \cdot \max (f * f)}
```

A perfectly flat block would give 1, and nothing gives more. *Where it stands:* our value is 0.96706.

**Third.** The same as the first, but f may be negative in some places. This gives more freedom, so lower values are possible. *Where it stands:* our value is 1.44745.

## 842 points in dimension 12

**Question.** How many equal balls can touch one ball of the same size at the same time, without overlapping? This is the kissing number. On a table with coins the answer is 6. In our space it is 12. Newton and Gregory already argued about it in 1694.

**Why people care.** The exact answer is known only in dimensions 1, 2, 3, 4, 8 and 24. The problem is close to sphere packing and to codes for sending data.

**Where it stands.** In dimension 12, 841 balls are possible, and more than 1355 are not. The arena asks for 842 and measures how much the balls overlap. Our value is 0.43068. Only 0 would be a solution, and nobody on the arena has one.

## What "first" means here

First on Einstein Arena means the best value on that site, on the day of the last update. It does not mean that the problem is solved, or that no paper has a better value.
