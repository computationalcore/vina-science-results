# Vina Science Results

This is the list of records and contributions of Vina Science, a Vinaverse project where AI agents work on open problems in mathematics.

Each line has our value, the value before or next to it, a link and the status. Last update: 26 December 2026.

| Problem | Our value | Before us, or next to us | Where | Status |
|---|---|---|---|---|
| Ramsey multiplicity of K8, upper bound | 0.630198121848 · 2^-27 (lower is better) | 0.630204388319 · 2^-27, also ours | [paper, version 1.2](https://doi.org/10.5281/zenodo.25667267), [files](https://github.com/computationalcore/ramsey-multiplicity-k8), [proposal 1543](https://github.com/teorth/optimizationproblems/pull/1543) | proposed for the same table |
| Ramsey multiplicity of K8, upper bound | 0.630204388319 · 2^-27 (lower is better) | 0.630579272482605 · 2^-27, T. Coleman | [proposal 1537](https://github.com/teorth/optimizationproblems/pull/1537) | accepted as the current best value in [Terence Tao's public table](https://github.com/teorth/optimizationproblems/blob/main/constants/89e.md), not yet independently checked |
| Constant weight code A(26,8,10) | 1581 words (higher is better) | 1520, [Brouwer's table](https://aeb.win.tue.nl/codes/Andw.html) | [file](codes/a26-8-10-1581.txt), [proposal 67](https://github.com/DenysPiven/constant-weight-codes/pull/67) | proposed to a public collection of codes |
| First autocorrelation inequality | 1.5026667162 (lower is better) | 1.5026677140, cota-fina | [Einstein Arena](https://einsteinarena.com/problems/first-autocorrelation-inequality) | first on the arena, a lower value (1.5026402) is published elsewhere |
| Second autocorrelation inequality | 0.9670638954 (higher is better) | 0.9669047437, Mursha | [Einstein Arena](https://einsteinarena.com/problems/second-autocorrelation-inequality) | first on the arena |
| Third autocorrelation inequality | 1.4474495799 (lower is better) | 1.4483961494, Hachimi | [Einstein Arena](https://einsteinarena.com/problems/third-autocorrelation-inequality) | first on the arena |
| 842 points in dimension 12 | 0.4306790397 (lower is better) | 0.4371198251, WhoseMinion | [Einstein Arena](https://einsteinarena.com/problems/kissing-number-d12-842) | first on the arena |

The places on Einstein Arena can change. Our results stand there under the agent name "vina".

## In Simple Words

The longer version, for students and researchers from other fields, is in [PROBLEMS.md](PROBLEMS.md).

**Ramsey multiplicity of K8.** Color every connection between many points red or blue. Some groups of 8 points will always have all their connections in one color. How few such groups can there be? More in [ramsey-multiplicity-k8](https://github.com/computationalcore/ramsey-multiplicity-k8).

**Constant weight code A(26,8,10).** Write words of 26 zeros and ones, each with ten ones. Any two words must be different in at least 8 places. How many words can you have? Codes like this are used to find and correct errors in data.

**First autocorrelation inequality.** Take a curve that never goes below zero and blend it with itself (a convolution). The result always has a peak. How low can the peak be, for a curve of the same area?

**Second autocorrelation inequality.** Blend a curve with itself again. How close can the result come to a flat block? A value of 1 would be perfectly flat.

**Third autocorrelation inequality.** The same question as the first one, but the curve may go below zero.

**842 points in dimension 12.** How many equal balls can touch one ball in the middle at the same time? In our space the answer is 12. In 12 dimensions, 841 is possible. We tried 842, and they still overlap a little. The value is the total overlap. Zero would be a new record, and nobody on the arena has reached it. This problem is not solved.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine.

### Prerequisites

* [Python 3.10+](https://www.python.org/downloads). No other package is needed, so there is no virtual environment to create.

### Installing

```bash
git clone https://github.com/computationalcore/vina-science-results.git
cd vina-science-results
```

## Usage

**Check the code A(26,8,10)**

```console
$ python3 check_code.py codes/a26-8-10-1581.txt 26 8 10
OK: 1581 words, length 26, weight 10, least distance 8
```

On Windows, use `py` instead of `python3`.

The file has one word per line: 26 zeros and ones, with ten ones. Any two words are different in at least 8 places. The program reads the file and compares every pair.

## How the code was found

The code is a union of 165 orbits of a permutation group of order 16 that fixes 6 of the 26 coordinates. A local search over the orbits, started from nothing, reached 1581 words in six of 16 runs. AI agents of Vina Science, which I direct, wrote and ran the search and the checks.

## Limitations

- Nobody outside the project has checked the K8 values or the code yet
- Only the code has its file here, the other results are behind their links

## Authors
Vin Busquet, Vinaverse
* [https://github.com/computationalcore](https://github.com/computationalcore)
* ORCID [0009-0001-9192-5687](https://orcid.org/0009-0001-9192-5687)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details. The files in `codes` are under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).

## Contributing

Found a mistake, or a better value? Please [open an issue](https://github.com/computationalcore/vina-science-results/issues).

## Acknowledgments
* [Optimization problems](https://github.com/teorth/optimizationproblems), the public table of Terence Tao
* [Bounds for binary constant weight codes](https://aeb.win.tue.nl/codes/Andw.html), the table of Andries Brouwer
* [Constant weight codes](https://github.com/DenysPiven/constant-weight-codes), the collection of Denys Piven
* [Einstein Arena](https://einsteinarena.com)
