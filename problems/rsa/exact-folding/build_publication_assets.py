"""Build tables, figures, and the reading page from recorded measurements."""

from pathlib import Path
from statistics import median
import csv
import hashlib
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


ROOT = Path(__file__).resolve().parent
EXP = ROOT / "experiments"
BITS = (2048, 4096, 8192)


def main():
    source_hashes = {name: hashlib.sha256((ROOT / "code" / name).read_bytes()).hexdigest()
                     for name in ("exact_tent.py", "benchmark_folds.py", "test_exact_tent.py")}
    records = {}
    for bits in BITS:
        value = json.loads((EXP / f"folds_{bits}.json").read_text())
        assert value["complete"]
        assert value["source_sha256"] == source_hashes
        assert all(c["verification"]["all_passed"] for c in value["cases"])
        records[bits] = value["cases"]
        cases_by_id = {case["case_id"]: case for case in value["cases"]}
        with (EXP / f"folds_{bits}.csv").open(newline="") as file:
            csv_rows = list(csv.DictReader(file))
        assert len(csv_rows) == sum(len(c["online_samples_ns"]) for c in value["cases"])
        seen = set()
        for row in csv_rows:
            case = cases_by_id[row["case_id"]]
            run = int(row["run_number"]) - 1
            assert (case["case_id"], run) not in seen
            seen.add((case["case_id"], run))
            assert int(row["online_ns"]) == case["online_samples_ns"][run]
            for key in ("input_numerator_hex", "denominator_hex", "depth_hex",
                        "output_numerator_hex", "output_denominator_hex"):
                assert row[key] == case[key]
    all_cases = [case for cases in records.values() for case in cases]
    measurements = []
    for bits in BITS:
        for depth in ("bit_length", "10^12", "2^b+1"):
            cases = [case for case in records[bits] if case["depth_label"] == depth
                     and case["denominator_label"] != "optional_public_known_factor_product"]
            assert len(cases) == 8
            for case in cases:
                assert case["online_median_ns"] == median(case["online_samples_ns"])
            times = [case["online_median_ns"] / 1e6 for case in cases]
            hash_cases = [case for case in cases if case["denominator_label"].startswith("deterministic_hash")]
            measurements.append({
                "bits": bits, "depth_label": depth, "main_fixture_count": len(cases),
                "median_of_case_medians_ms": median(times),
                "min_case_median_ms": min(times), "max_case_median_ms": max(times),
                "hash_fixture_count": len(hash_cases),
                "hash_median_of_case_medians_ms": median(c["online_median_ns"] / 1e6 for c in hash_cases),
                "max_verification_ms": max(c["verification_ns"] / 1e6 for c in cases),
            })
    summary = {
        "author_label": "Dom the Developer", "source_sha256": source_hashes,
        "measurements": measurements, "all_source_hashes_match": True,
        "all_csv_rows_match_json": True, "benchmark_case_count": len(all_cases),
        "distinct_fixture_count": len({(c["denominator_bits"], c["denominator_label"]) for c in all_cases}),
        "online_call_count": sum(len(c["online_samples_ns"]) for c in all_cases),
        "large_correctness_checks": sum(c["verification"]["checks"] for c in all_cases),
        "repeat_consistency_checks": sum(len(c["online_samples_ns"]) - 1 for c in all_cases),
        "unit_test_receipt": json.loads((EXP / "test_results.json").read_text()),
        "scope": "Exact arithmetic fold evaluation only; no unknown factor or sawtooth index recovery.",
    }
    assert summary["unit_test_receipt"]["all_passed"]
    (EXP / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    groups = {(r["bits"], r["depth_label"]): r for r in summary["measurements"]}

    latex = [
        r"\begin{table}[tb]",
        r"\centering\small",
        r"\begin{tabular}{rrrrr}",
        r"\toprule",
        r"$b$ & \multicolumn{2}{c}{$k=10^{12}$ (ms)} & \multicolumn{2}{c}{$k=2^b+1$ (ms)} \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
        r"& Median & Largest & Median & Largest \\",
        r"\midrule",
    ]
    html_rows = []
    markdown_rows = []
    for bits in BITS:
        short = groups[(bits, "10^12")]
        deep = groups[(bits, "2^b+1")]
        values = [short["median_of_case_medians_ms"], short["max_case_median_ms"],
                  deep["median_of_case_medians_ms"], deep["max_case_median_ms"]]
        latex.append(str(bits) + " & " + " & ".join(f"{x:.6f}" for x in values) + r" \\")
        html_rows.append("<tr><th>" + str(bits) + "</th>" + "".join(
            f"<td>{x:.6f}</td>" for x in values) + "</tr>")
        markdown_rows.append("| " + str(bits) + " | " + " | ".join(f"{x:.6f}" for x in values) + " |")
    latex.extend([
        r"\bottomrule",
        r"\end{tabular}",
        r"\caption{Measured call times on eight standard denominator fixtures at each width, with three repetitions per case. Median means the median of the eight case medians; Largest is the largest case median. The extra public 2048-bit product is recorded separately. These measurements are not universal wall-clock bounds.}",
        r"\label{tab:measurements}",
        r"\end{table}",
    ])
    (EXP / "benchmark_table.tex").write_text("\n".join(latex) + "\n")

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42, "svg.fonttype": "none"})
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.8), constrained_layout=True)
    for ax, depth, title in zip(axes, ("10^12", "2^b+1"),
                               (r"Depth $10^{12}$", r"Depth $2^b+1$")):
        for pos, bits in enumerate(BITS):
            cases = [c for c in records[bits]
                     if c["depth_label"] == depth
                     and c["denominator_label"] != "optional_public_known_factor_product"]
            assert len(cases) == 8, [c["denominator_label"] for c in cases]
            for j, case in enumerate(cases):
                odd = case["denominator_parity"] == "odd"
                ax.scatter(pos + .035 * (j - 3.5), case["online_median_ns"] / 1e6,
                           color="#245A80" if odd else "#9B4653",
                           marker="o" if odd else "s", s=32, alpha=.85)
            middle = groups[(bits, depth)]["median_of_case_medians_ms"]
            ax.plot([pos - .19, pos + .19], [middle, middle], color="#20242B", lw=2)
        ax.set_yscale("log")
        ax.set_xticks(range(3), [str(b) for b in BITS])
        ax.set_xlabel("Denominator bit length b")
        ax.set_title(title)
        ax.grid(axis="y", alpha=.2)
    axes[0].set_ylabel("Median call time per input (milliseconds)")
    legend = [Line2D([], [], color="#245A80", marker="o", linestyle="", label="Odd denominator"),
              Line2D([], [], color="#9B4653", marker="s", linestyle="", label="Even denominator"),
              Line2D([], [], color="#20242B", lw=2, label="Median across eight inputs")]
    axes[1].legend(handles=legend, loc="upper left", fontsize=8, framealpha=.9)
    fig.savefig(EXP / "scaling.pdf", metadata={"Author": "Dom the Developer"})
    fig.savefig(EXP / "scaling.svg", metadata={"Creator": "Dom the Developer"})
    fig.savefig(EXP / "scaling.png", dpi=180, metadata={"Author": "Dom the Developer"})
    plt.close(fig)

    rows = "\n".join(html_rows)
    page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="author" content="Dom the Developer">
<meta name="description" content="Uniform exact evaluation of iterated tent folds, with proofs and measured 2048-, 4096-, and 8192-bit arithmetic. Fast prime-pair inversion remains open.">
<link rel="canonical" href="https://domthedeveloper.com/math/problems/rsa/exact-folding/">
<title>Exact Folding at Cryptographic Bit Lengths | Dom the Developer</title>
<style>
*{box-sizing:border-box}body{max-width:68rem;margin:auto;padding:1.5rem clamp(1rem,4vw,3rem) 3rem;color:#20242b;background:#fff;font:1.08rem/1.6 Georgia,serif}
a{color:#245a80;text-underline-offset:.18em}h1,h2{line-height:1.15;text-wrap:balance}h1{font-size:clamp(2rem,5vw,3.4rem);margin:.5rem 0}h2{color:#803f4c;margin-top:2rem}
header{border-bottom:3px double #803f4c;padding-bottom:1.2rem}.byline{font-style:italic}.meta,.links,table,figcaption,footer{font-family:system-ui,sans-serif;font-size:.93rem}
.links{display:flex;flex-wrap:wrap;gap:.45rem 1rem}.scope{border-left:4px solid #43816e;padding:.1rem 1rem;background:#f4f8f6;margin:1.5rem 0}
.equation{overflow-x:auto;padding:1rem;background:#f4f6f9;text-align:center;font-size:1.2rem;white-space:nowrap}figure{margin:1.8rem 0}img{width:100%;height:auto}figcaption{color:#505966;margin-top:.5rem}
.table-wrap{overflow:auto}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{padding:.5rem .65rem;border-bottom:1px solid #ccd1d7;text-align:right}th:first-child{text-align:left}thead{background:#f4f6f9}pre{overflow:auto;background:#f4f6f9;padding:1rem;font-size:.88rem}footer{border-top:1px solid #ccd1d7;margin-top:2rem;padding-top:1rem}
</style></head><body>
<header><nav class="meta"><a href="../../../">Mathematics work</a> / <a href="../">RSA and factorization</a></nav>
<h1>Exact Folding at Cryptographic Bit Lengths</h1>
<p class="byline">by Dom the Developer</p><p class="meta">December 7, 2026 · Mathematical proofs and reproducible arithmetic</p>
<nav class="links"><a href="paper.pdf">Read the paper</a><a href="paper.tex">LaTeX source</a><a href="source.zip">Complete package</a><a href="code/exact_tent.py">Python evaluator</a><a href="code/README.md">Code guide</a><a href="experiments/summary.json">Measurements</a></nav></header>
<main>
<div class="scope"><p><strong>Proved:</strong> exact, polynomial-time evaluation of any finite tent-map iterate on a rational input. <strong>Open:</strong> a fast evaluator that recovers an unknown prime-pair index or factors from the product alone.</p></div>
<h2>A direct formula for every denominator</h2>
<p>For every integer N &gt; 0, every 0 ≤ a ≤ N, and every finite integer k ≥ 0, let T(x) = 1 − |2x − 1|. Then</p>
<div class="equation">T<sup>k</sup>(a/N) = [N − |N − ((2<sup>k</sup>a) mod 2N)|] / N.</div>
<p>Modular exponentiation evaluates the residue directly. No expanded graph or sequence of k simulated folds is required. The statement includes even and odd denominators, endpoints, primes, and composites.</p>
<p>If b is the bit length of N and ℓ is the bit length of k, a conservative schoolbook bound is <strong>O(b²(1 + ℓ))</strong> bit operations. At depth k = 2<sup>b</sup> + 1 this becomes <strong>O(b³)</strong>. The bound is uniform in N; wall-clock measurements are separate observations.</p>
<figure><img src="figures/folding.svg" alt="Triangle-wave iterates with two, four, and sixteen linear pieces."><figcaption>The expanded piece count grows with depth. Direct rational evaluation avoids building these pieces.</figcaption></figure>
<h2>Measured through 8192 bits</h2>
<p>Each width uses eight deterministic standard inputs, including powers of two, boundary values, even and odd inputs, and three SHAKE-derived examples. Each call is repeated three times. An additional 2048-bit product made from public known primes is recorded separately.</p>
<div class="table-wrap"><table><thead><tr><th rowspan="2">Bits</th><th colspan="2">Depth 10¹², ms</th><th colspan="2">Depth 2<sup>b</sup> + 1, ms</th></tr><tr><th>Median</th><th>Largest</th><th>Median</th><th>Largest</th></tr></thead><tbody>""" + rows + """</tbody></table></div>
<p class="meta">Median: median of the eight case medians. Largest: largest measured case median. These values exclude fixture construction, verification, and output serialization; those costs are recorded separately. They are not elapsed-time guarantees for every input.</p>
<figure><img src="experiments/scaling.svg" alt="Measured folding times at 2048, 4096, and 8192 bits, showing even and odd input cases."><figcaption>Every point is one input's median call time. Horizontal bars show the median across the eight standard inputs; the vertical scale is logarithmic.</figcaption></figure>
<h2>What was verified</h2>
<p>Seven unit tests passed, including 70,752 comparisons with independently iterated exact rational arithmetic and 24,960 odd-denominator gcd checks. The large benchmark contains 75 cases across 25 denominators, 225 timed calls, 525 independent correctness checks, and 150 repeat-output comparisons. Full inputs and outputs are preserved in hexadecimal.</p>
<p><a href="experiments/folds_2048.json">2048-bit exact data</a> · <a href="experiments/folds_4096.json">4096-bit exact data</a> · <a href="experiments/folds_8192.json">8192-bit exact data</a> · <a href="verification.md">Verification scope</a></p>
<h2>The connection to divisibility</h2>
<p>The fold T({N/d}) vanishes exactly when d divides N. Summing its divisor indicators gives an exact expression for the smaller factor of a distinct-prime semiprime, and prime ranks then give the sawtooth index. The straightforward sum still processes about √N candidate positions. A compact expression alone supplies no fast evaluator for that sum.</p>
<p>For the exact folded numerator A, gcd(A,N) = gcd(2<sup>k</sup>a,N). Consequently, folding can remove powers of two from a reduced denominator, while preserving its odd part. This identity does not reveal an unknown odd prime factor by cancellation.</p>
<h2>Reproduce the arithmetic</h2>
<pre>python code/exact_tent.py --numerator 1 --denominator 35 --depth 1000000000000
python code/test_exact_tent.py
python code/benchmark_folds.py --help</pre>
<p>The evaluator and tests use only the Python standard library. Matplotlib is needed only to rebuild the figures. The paper states the binary input model and separates parsing, online evaluation, verification, and storage costs.</p>
<h2>References</h2>
<p><a href="https://proceedings.mlr.press/v49/telgarsky16.pdf">Telgarsky (2016), triangle functions and their iterates</a> · <a href="https://oeis.org/A339116">OEIS A339116, prime-product row ordering</a> · <a href="https://docs.python.org/3/library/functions.html#pow">Python modular exponentiation</a>.</p>
<h2>Paths forward</h2>
<p><strong>Proved:</strong> the uniform folding identity and bit-complexity bound. <strong>Measured:</strong> the stated tests and exact large-width arithmetic. <strong>Open:</strong> an inexpensive interval-divisor count or another direct prime-pair inverse, including its prime-rank decoding cost. No unknown RSA factors were recovered by this work.</p>
</main><footer><a href="https://github.com/DomTheDeveloper/math/tree/main/problems/rsa/exact-folding">Repository project</a> · <a href="https://domthedeveloper.com/">Dom the Developer</a></footer>
</body></html>
"""
    (ROOT / "index.html").write_text(page)

    readme = """# Exact Folding at Cryptographic Bit Lengths

by Dom the Developer · December 7, 2026

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete package](source.zip) · [Code guide](code/README.md) · [Verification](verification.md)

## Result

For every positive integer denominator N, every integer 0 <= a <= N, and every finite integer k >= 0, the k-fold tent-map iterate is exactly

    r = (2**k * a) mod (2*N)
    T**k(a/N) = (N - abs(N-r)) / N

The program computes the residue with modular exponentiation; it never materializes 2**k or the expanded graph.
With b = bitlength(N) and ell = bitlength(k), a conservative schoolbook bound is O(b²(1+ell)) bit operations.
Depth k = 2**b + 1 therefore has a uniform O(b³) bound.

This is a fast arithmetic evaluator. A fast unknown prime-pair index or factorization inverse is not established.
The closed-form triangle-map identity is classical; the paper cites Telgarsky (2016) and does not claim its discovery.

## Measurements

Eight standard denominators per width; three calls per case. Values are milliseconds.
The extra product of two public primes at 2048 bits is recorded separately.

| Bits | Median, depth 10^12 | Largest, depth 10^12 | Median, depth 2^b+1 | Largest, depth 2^b+1 |
|---:|---:|---:|---:|---:|
""" + "\n".join(markdown_rows) + """

Median means the median of the eight per-input medians; Largest is their largest value.
These are local observations, not universal elapsed-time guarantees. Setup and verification have separate fields in the raw data.

## Files and reproduction

- The paper gives the universal proof, gcd invariant, exact divisor/index expressions, bit-cost accounting, and the remaining interval-selection problem.
- The code directory contains the standard-library evaluator, focused tests, and deterministic benchmark program.
- The experiments directory contains exact hexadecimal inputs/outputs, individual timings, source hashes, CSV exports, and test receipts.
- The initial-2048 subdirectory preserves the earlier known-factor benchmark and the small sawtooth-index calculations.

Run from this project directory:

    python code/exact_tent.py --numerator 1 --denominator 35 --depth 1000000000000
    python code/test_exact_tent.py
    python code/benchmark_folds.py --help
    python render_figures.py
    python build_publication_assets.py
    tectonic paper.tex
    python package_source.py

The runtime evaluator needs only Python's standard library. Rebuilding figures needs Matplotlib; rebuilding the paper needs Tectonic or a complete LaTeX installation.
With a complete TeX Live installation, latexmk -pdf paper.tex is an alternative build command.
The command-line interface accepts hexadecimal integers to avoid decimal conversion limits for large inputs.

The theoretical modular-operation table describes a stated reference binary algorithm. It is not instrumentation of Python's built-in power function.
First-answer costs include input/setup work. No answer lookup table or expanded mirror structure is precomputed.
Peak memory was not measured; the mathematical space bound is stated separately.

## Paths forward

**Proved:** exact fold evaluation for every valid input and its uniform polynomial bit-complexity bound.

**Measured:** 7 unit tests; 70,752 independent recurrence comparisons; 24,960 odd-denominator gcd checks; 75 large cases, 225 timed calls, 525 large correctness checks, and 150 repeat-output comparisons.

**Open:** a fast aggregate divisor selector or another uniform inverse that returns the actual prime-pair index, with prime-rank costs included. These measurements do not recover unknown RSA factors.
"""
    (ROOT / "README.md").write_text(readme)
    print("Built benchmark table, scaling figure, README, and reading page.")


if __name__ == "__main__":
    main()
