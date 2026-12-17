# End-to-End Information Retrieval System

**Course:** Information Retrieval (`AIMLCZG537` / `DSECLZG537`, S1-26)  
**Assignment:** Assignment 1  
**Implementation:** Python and Streamlit  
**Dataset:** 50 documents (30 PDF, 10 DOCX, 10 XLSX)

## 1. Objective

Build an interactive Streamlit application that ingests a multi-format document collection and demonstrates preprocessing, indexing, Boolean and phrase retrieval, dictionary structures, ranked retrieval, tolerant retrieval, and evidence-based conclusions. All experiments described here were run through the app's front end with the supplied `Datasets.zip`.

## 2. Submission contents

- `app.py` — Streamlit application and retrieval implementations.
- `Datasets.zip` and `Datasets/` — supplied corpus, with 50 documents across PDF, Word, and Excel formats.
- `requirements.txt` — Python package requirements.
- `README.md` — setup, launch, module guide, and submission notes.
- `IR_Assignment1_Report.md`, `IR_Assignment1_Report.docx`, and `IR_Assignment1_Report.pdf` — assignment report in editable and portable formats.
- `Demo_Evidence/Screenshots/` — screenshots of the local app run and its principal modules.

## 3. Dataset and run configuration

| Measure | Observed value |
|---|---:|
| Documents extracted | 50 |
| PDF / DOCX / XLSX documents | 30 / 10 / 10 |
| Extraction errors | 0 |
| Indexed tokens (default pipeline) | 283,613 |
| Vocabulary (default pipeline) | 23,815 |
| Lowercase / stop-word removal | Enabled / Enabled |
| Hyphen handling / normalization | Split / Lemmatization |
| B-Tree minimum degree | 8 |

The corpus is heterogeneous: it combines research and educational material with example business spreadsheets. The app extracts text in memory from the uploaded archive and assigns session document IDs in the archive's file order.

## 4. Implementation

### Task A — Streamlit end-to-end workflow

The sidebar accepts a ZIP archive or individual supported documents, exposes preprocessing settings, and selects among dataset overview, document viewing, preprocessing, stemming-versus-lemmatization, inverted-index search, phrase comparison, BST-versus-B-Tree, tolerant retrieval, TF-IDF ranking, and inference. For the supplied archive, all 50 files were extracted and indexed without errors. Corpus preview, metadata, index entries, result tables, and plots are rendered in the app.

### Task B — Text preprocessing and normalization

The pipeline displays tokenization, lowercasing, stop-word filtering, hyphen handling, and optional stemming or lemmatization. Lowercasing consolidates case variants; stop-word removal removes common function words; splitting hyphenated tokens makes their components searchable. The app also shows the effects of preserve/split/join hyphen strategies.

Stemming and lemmatization were compared against six curated query/relevance-judgment pairs using Boolean retrieval F1. The table below reports the values observed in the app; the judgments are manually curated and small, not an exhaustive external test collection.

| Benchmark query | No normalization F1 | Porter stemming F1 | Lemmatization F1 |
|---|---:|---:|---:|
| `inverted indices` | 0.400 | 0.667 | 0.941 |
| `bm25 query augmentation` | 0.923 | 0.667 | 0.923 |
| `vector space algebraic model` | 1.000 | 0.667 | 1.000 |
| `okapi bm25 ranking` | 0.933 | 1.000 | 0.933 |
| `universities students covid` | 1.000 | 1.000 | 1.000 |
| `ai search crawlers` | 1.000 | 1.000 | 1.000 |
| **Mean F1** | **0.876** | **0.834** | **0.966** |

Lemmatization gave the highest mean F1 and mean precision (0.958 versus 0.786 for stemming). The result favors lemmatization for this collection's technical vocabulary and irregular forms, including `indices → index`. Normalization is not universally beneficial: the `okapi bm25 ranking` query has the same observed F1 with no normalization and lemmatization, and higher F1 with stemming.

### Task C — Biword and positional phrase indexes

The Biword index stores adjacent term pairs with document postings. The Positional index stores each term's positions in each document, then verifies consecutive offsets for phrase matches. On the app's default phrase, `information retrieval model`, the observed run returned:

| Method | Documents returned | Interpretation |
|---|---:|---|
| Biword intersection | 12 | Candidate documents containing each adjacent pair |
| Positional verification | 10 | Exact consecutive phrase matches |
| Biword false positives | 2 | `D001` and `D039` |

Biword intersections can return a document where the constituent biwords occur separately. Positional verification checks offsets `(p, p+1, p+2)`, so it removes those false positives. The reported counts refer to the current tokenization and normalization settings; individual query latency is hardware- and run-dependent.

### Task D — BST and B-Tree dictionary benchmark

Both trees index the same 23,815-term dictionary and postings. The app benchmarks ten terms, including present terms and `nonexistentterm`; it reports search time, postings retrieval time, comparisons, and node visits.

| Structure | Dictionary keys/nodes | Height | Mean search time* | Mean postings retrieval* | Mean node visits |
|---|---:|---:|---:|---:|---:|
| Balanced BST | 23,815 | 15 | 3.5837 µs | 7.3130 µs | 13.7 |
| B-Tree (`t=8`) | 23,815 keys / 3,400 nodes | 5 | 8.3396 µs | 11.4808 µs | 5.0 |

*One observed local run over ten terms, with 1,500 repetitions per term. Microsecond figures vary across runs and machines.

In this in-memory Python implementation, the BST had lower measured CPU time, while the B-Tree had lower height and fewer node visits. Node visits are not actual disk I/O measurements; the benchmark does not establish an external-memory latency advantage on this corpus.

### Task E — Tolerant retrieval

The app demonstrates wildcard expansion with a Permuterm rotation, trigram/bigram candidate generation with Jaccard filtering, Levenshtein spelling suggestions and a distance matrix, Soundex matching, and corrected Boolean retrieval.

| Demonstration | Observed output |
|---|---|
| Wildcard `retriev*` | 16 vocabulary terms; OR-expanded postings returned 36 documents |
| Misspelling `retrival` | Suggested `retrieval` (edit distance 1) |
| Boundary-aware trigrams for `retrieval` | 9 trigrams |
| Soundex for `retreeval` | `R361` |
| Noisy query `informashun retrival indeks` | Corrected to `information retrieval index`; AND returned 31 documents |

The number of returned documents demonstrates operation, not retrieval quality. The noisy query has no separate relevance judgments, so precision and recall are not claimed.

### Ranked retrieval

TF-IDF vectorization with cosine similarity ranks documents for a free-text query. For the app's default query `information retrieval inverted index ranking`, the leading observed document was `D005` (cosine similarity 0.5330), followed by `D004` (0.1872), `D002` (0.1786), `D033` (0.1730), and `D017` (0.1278). Ranking scores are specific to this corpus and preprocessing configuration.

## 5. Compulsory inference and discussion (Task G)

1. **Which preprocessing technique improved retrieval quality?** Lowercasing, stop-word removal, and hyphen splitting provide useful normalization and searchable components. Among the compared normalization choices, lemmatization had the highest measured mean F1 (0.966) on the six curated queries.
2. **Was stemming or lemmatization better?** Lemmatization had higher mean F1 than Porter stemming (0.966 versus 0.834) and higher mean precision in the displayed evaluation (0.958 versus 0.786). Conclusions are limited by the small manual relevance set.
3. **Which phrase index was more accurate?** The positional index returned exact consecutive matches. On the default three-term phrase it returned 10 matches while Biword returned 12, producing two false positives.
4. **Which tree was faster?** The BST was faster in the observed in-memory CPU timing; the B-Tree was shallower and visited fewer nodes. The experiment did not measure disk or SSD I/O.
5. **How tolerant was retrieval?** Wildcard, edit-distance, k-gram, and phonetic mechanisms handled the demonstrated incomplete and misspelled terms. No precision/recall claim is made for the typo query because it has no relevance judgments.
6. **What are the limitations?** No OCR for image-only PDFs; bag-of-words retrieval does not understand synonyms; spelling correction is context-independent; indexes are rebuilt in memory per app run; and manual relevance judgments cover only six queries.
7. **How can the system be improved?** Add OCR, compare TF-IDF with BM25, include semantic dense-sparse retrieval, use context-aware spelling correction, expand and independently validate relevance judgments, and persist compressed postings and an on-disk dictionary.

## 6. Validation and evidence

The application was launched locally with the supplied archive. The visible app reported 50 documents, 283,613 indexed tokens, 23,815 terms, and zero extraction errors. Core modules were visited in the browser, and the Python source passed `py_compile`.

Evidence screenshots are in [`Demo_Evidence/Screenshots/`](./Demo_Evidence/Screenshots/). The assignment also asks for evidence of execution in the BITS Virtual Lab portal. This local run does **not** prove portal use; before submission, capture and add a genuine screenshot from the student's Virtual Lab session. Do not represent a local screenshot as Virtual Lab evidence.

## 7. Run instructions

From this directory, install the packages in `requirements.txt` in a Python virtual environment, then run:

```powershell
streamlit run app.py
```

In the left sidebar, upload `Datasets.zip`. The app uses optional offline fallbacks for lexical normalization when NLTK corpora are unavailable; PDFs are read through PyMuPDF when installed or `pypdf` otherwise.
