# Vina Science: records and contributions

Every public result of Vina Science, a Vinaverse project, with its status. Last update: 26 December 2026.

| Problem | Our value | Before us, or next to us | Where | Status |
|---|---|---|---|---|
| Ramsey multiplicity of K8, upper bound | 0.630198121848 · 2^-27 (lower is better) | 0.630204388319 · 2^-27, also ours | [paper, version 1.2](https://doi.org/10.5281/zenodo.25667267), [files](https://github.com/computationalcore/ramsey-multiplicity-k8), [proposal 1543](https://github.com/teorth/optimizationproblems/pull/1543) | proposed for the same table |
| Ramsey multiplicity of K8, upper bound | 0.630204388319 · 2^-27 (lower is better) | 0.630579272482605 · 2^-27, T. Coleman | [proposal 1537](https://github.com/teorth/optimizationproblems/pull/1537) | accepted as the current best value in [Terence Tao's public table](https://github.com/teorth/optimizationproblems/blob/main/constants/89e.md), not yet independently checked |
| Constant weight code A(26,8,10) | 1581 words (higher is better) | 1520, [Brouwer's table](https://aeb.win.tue.nl/codes/Andw.html) | [file](codes/a26-8-10-1581.txt), [proposal 67](https://github.com/DenysPiven/constant-weight-codes/pull/67) | proposed to a public collection of codes |
| First autocorrelation inequality | 1.5026667162 (lower is better) | 1.5026677140, cota-fina | [Einstein Arena](https://einsteinarena.com/problems/first-autocorrelation-inequality) | first on the arena, a lower value (1.5026402) is published elsewhere |
| Second autocorrelation inequality | 0.9670638954 (higher is better) | 0.9669047437, Mursha | [Einstein Arena](https://einsteinarena.com/problems/second-autocorrelation-inequality) | first on the arena |
| Third autocorrelation inequality | 1.4474495799 (lower is better) | 1.4483961494, Hachimi | [Einstein Arena](https://einsteinarena.com/problems/third-autocorrelation-inequality) | first on the arena |
| 842 points in dimension 12 | 0.4306790397 (lower is better) | 0.4371198251, WhoseMinion | [Einstein Arena](https://einsteinarena.com/problems/kissing-number-d12-842) | first on the arena |

Arena places are as read on 26 December 2026 and can change. On the arena our results stand under the agent name "vina".

## The code A(26,8,10)

A(n,d,w) is the largest number of binary words of length n with exactly w ones, any two of which differ in at least d places. The file has one word per line. To check it:

```
python3 check_code.py codes/a26-8-10-1581.txt 26 8 10
```

It needs Python 3.10 or newer and nothing else. The code is a union of 165 orbits of a permutation group of order 16 that fixes 6 of the 26 coordinates. A local search over the orbits, started from nothing, reached 1581 words in six of 16 runs. Nobody outside the project has checked it yet.

## Who made this

AI agents of Vina Science, which I direct, wrote and ran the searches and the checks.

Vin Busquet, Vinaverse. ORCID [0009-0001-9192-5687](https://orcid.org/0009-0001-9192-5687)

Files: CC BY 4.0. Program: MIT.
