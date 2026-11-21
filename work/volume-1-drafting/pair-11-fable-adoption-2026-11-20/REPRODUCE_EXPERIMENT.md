# Reproducing “Context closes doors”

The figure is a finite-corpus model illustration, not a measurement of the entropy of English and not a head-to-head comparison with Shannon's readers. The rise after five letters is a failure of this small-data estimator to exploit additional context, not increasing intrinsic uncertainty caused by context.

## Run

From a full clone with the recorded Git history, using Python 3 and Git:

```sh
python3 work/volume-1-drafting/pair-11-fable-adoption-2026-11-20/reproduce_ngram.py --output-dir /tmp/poma-rung11-reproduction
```

Use `--repo /path/to/book-poma` if the package is elsewhere. No network or external Python packages are needed. A shallow clone lacking the cited revisions cannot recover the corpus. The original implementation retains all context counts in memory; allow several GB and roughly a minute on the machine used for this audit.

The wrapper recovers exact inputs, validates all SHA-256 hashes, changes only the original script's input-file list and working directory, runs it, and compares the CSV and corpus listing byte-for-byte with the supplied evidence. It writes outputs only to the requested separate directory. The untouched incoming script and result files are in `source/`; the corpus provenance is in `corpus-manifest.json`.

## Data and method

- Twenty saved chapter/interlude files, rungs 1–10; **not all are the current canon**. Nineteen are recoverable from specified Git commits; one exact input is retained in `corpus-fallback/01-chapter.md`.
- Source text is cleaned exactly as in the original script: comments, single-line note definitions, note calls, image links, math and fenced code are removed; ordinary link labels remain. Lowercase letters `a`–`z` and spaces form a 27-symbol alphabet; other characters become spaces, and repeated spaces collapse.
- The 873,101-character stream is divided into 20,000-character blocks. Blocks with zero-based index `i % 10 == 5` are held out: 80,000 test characters and 793,101 training characters (about 90.84%). Remaining training blocks and held-out test blocks are each concatenated.
- Context orders 0–12 use interpolated character counts, with a uniform base probability of 1/27. For a context with total count N, T distinct following characters, and count c of the next character, the recursion is `p = (c + T*p_lower)/(N + T)`; an unseen context backs off. This is Witten–Bell-style interpolation.
- Every third test position from index 12 is scored. The reported value is mean negative base-two log probability. No stochastic sampling or model fitting seed is involved.

The verified curve (bits per scored character) is: uniform 4.7549; contexts 0–12: 4.1050, 3.3765, 2.7822, 2.2203, 1.9448, 1.9019, 1.9700, 2.0863, 2.2123, 2.3323, 2.4313, 2.5123, 2.5722.

## What the check does and does not establish

Both an initial rerun and the portable wrapper matched the supplied CSV and corpus listing exactly. It establishes the provenance and arithmetic of this illustration. It does not establish that these manuscripts are a representative English corpus, that the train/test blocks are independent, that this model is optimal, or that the curve validates Bob's metaphysical wager. The original concatenation introduces artificial seams between nonadjacent blocks; overlapping within-file themes also mean this is not a document-disjoint generalization benchmark. Those limitations are retained and documented rather than quietly changing the already supplied experiment.

Shannon's roughly 0.6–1.3 bits/letter are bounds inferred from human guessing with long context; they are not test loss from this experiment. The figure's 100-letter band is separated by an axis break and labeled as a different kind of quantity.

Before public release, decide whether this research package stays as editorial provenance or whether code and a redistributable corpus should receive a reader-facing URL. Nothing has been published by this merge.
