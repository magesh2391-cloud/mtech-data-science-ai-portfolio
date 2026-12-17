# End-to-End Information Retrieval System (Streamlit Lab)

**Course:** Information Retrieval (`AIMLCZG537` / `DSECLZG537`, S1-26)  
**Assignment:** Assignment 1 — End-to-End Information Retrieval System using Streamlit  

---

## 1. Overview

This repository implements an interactive, end-to-end **Information Retrieval (IR) System** built entirely with **Streamlit** (`app.py`). All document ingestion, text preprocessing, inverted indexing, phrase query resolution, dictionary tree benchmarking, ranked retrieval, and tolerant retrieval operations execute interactively through the Streamlit web interface without exposing backend code or static notebook outputs.

### Key Capabilities Mapped to Assignment Tasks
- **Task A — End-to-End Streamlit Workflow:** Upload `Datasets.zip` (or individual `.pdf`, `.docx`, `.xlsx`, `.xls`, `.csv`, `.txt`, `.md` files), inspect corpus statistics, preview extracted text, configure preprocessing parameters, and run live queries across all modules.
- **Task B — Text Preprocessing & Normalization Evaluation:** Interactive inspection of Tokenization, Hyphen Handling (`Split`, `Preserve`, `Join`), Lowercasing, Stop-word Removal, Porter Stemming, and Morphological Lemmatization, along with quantitative **Stemming vs. Lemmatization** evaluation using Boolean Retrieval ($P, R, F_1$) and TF-IDF Cosine Semantic Similarity.
- **Task C — Phrase Query Processing:** Side-by-side implementation and comparison of **Biword Index** and **Positional Index**, displaying internal index representations, matched documents, query latency ($\mu\text{s}$), and empirical **Biword False Positive** diagnostics on phrases of length $\ge 3$.
- **Task D — Dictionary Search (Binary Search Tree vs. B-Tree):** Balanced **Binary Search Tree (BST)** and multi-way **B-Tree** (configurable minimum degree $t$) indexing the corpus vocabulary and postings pointers, comparing **Query Search Time ($\mu\text{s}$)**, **Postings Retrieval Time ($\mu\text{s}$)**, **Key Comparisons**, and **Node Visits**.
- **Task E — Tolerant Retrieval:** Handles imperfect and partial user queries via **Wildcard Queries & Permuterm Index** (`*`, `?`), **K-Gram Index** ($k \in \{2, 3\}$ with Jaccard filtering), **Levenshtein Edit Distance Spelling Correction** (with dynamic programming matrix inspection), **Soundex Phonetic Correction**, and **Auto-Corrected Document Retrieval**.
- **Task G — Inference & Discussion:** Data-driven answers and experimental conclusions for all seven compulsory assignment questions.

---

## 2. Submission Package Structure

```text
Assignment-1 Deliverables/
├── app.py                          # Main Streamlit end-to-end IR application
├── requirements.txt                # Python package dependencies
├── README.md                       # Setup, installation, and execution guide
├── Datasets.zip                    # Ready-to-upload archive of all 50 documents
├── Datasets/                       # Unpacked 50-document corpus
│   ├── DOCs/                       # 10 Microsoft Word (.docx) documents (D001–D010)
│   ├── PDFs/                       # 30 Research Paper (.pdf) documents (D011–D040)
│   └── XLs/                        # 10 Enterprise Excel (.xlsx) workbooks (D041–D050)
├── IR_Assignment1_Report.md        # Detailed report with methods, results, and inferences
├── IR_Assignment1_Report.docx      # Editable report
├── IR_Assignment1_Report.pdf       # Portable report
└── Demo_Evidence/
    └── Screenshots/                # Screenshots from the verified local app run
```

The report records experimental values observed during a local run. The assignment separately requires proof of execution in the BITS Virtual Lab portal; local screenshots are not portal evidence. Add a genuine screenshot from the student's Virtual Lab session before submitting.

---

## 3. Prerequisites & Installation Steps

### Prerequisites
- **Python:** 3.9 or higher (compatible with Python 3.9–3.14 and BITS Virtual Lab environments)
- **pip:** Python package installer

### Step 1: Open Terminal in the Project Directory
Navigate to the folder containing `app.py` and `requirements.txt`:

```bash
cd "Assignment-1 Deliverables"
```

### Step 2: (Optional) Create and Activate a Virtual Environment

**On Linux / macOS / BITS Virtual Lab:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**On Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Required Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: (Optional) Download NLTK Lexical Corpora
The application automatically utilizes `nltk` (`stopwords` and `wordnet`) when available and includes deterministic built-in Porter Stemmer and Morphological Lemmatizer engines as automatic offline fallbacks (ensuring full functionality even in air-gapped Virtual Lab environments). To optionally pre-download NLTK corpora:

```bash
python -m nltk.downloader stopwords wordnet omw-1.4
```

---

## 4. Command to Run the Application

Start the Streamlit front-end server with:

```bash
streamlit run app.py
```

*(If running on BITS Virtual Lab or a headless remote server where a specific port is required, you may also run `streamlit run app.py --server.port 8501`.)*

Once launched, open the displayed URL in your browser (default: `http://localhost:8501`).

---

## 5. Using the Application

1. **Upload Dataset:** In the left sidebar under **1. Dataset**, click **Browse files** and upload `Datasets.zip` (or select multiple `.pdf`, `.docx`, `.xlsx` files from `Datasets/`).
2. **Configure Preprocessing:** Under **2. Preprocessing**, toggle Lowercasing, Stop-word Removal, Hyphen Handling (`Split`, `Preserve`, `Join`), Normalization (`Lemmatization`, `Stemming`, `None`), and B-Tree minimum degree $t$.
3. **Explore Modules:** Use **3. Module** in the sidebar to navigate through:
   - `Dataset Overview` & `Document Viewer`
   - `Text Preprocessing` & `Stemming vs Lemmatization`
   - `Inverted Index & Search` (Boolean `AND` / `OR` / `NOT` queries)
   - `Phrase Query Comparison` (Biword vs. Positional Index & False Positive Inspector)
   - `BST vs B-Tree` (Dictionary Search & Postings Retrieval Benchmarks)
   - `Tolerant Retrieval` (Wildcards/Permuterm, Edit Distance, K-Gram Index, Soundex Phonetics)
   - `TF-IDF Ranking` & `Inference & Discussion`

---

## 6. Report and Demo Evidence

The detailed report is available as `IR_Assignment1_Report.md`, `IR_Assignment1_Report.docx`, and `IR_Assignment1_Report.pdf`. It includes the experimental tables, observed results, all seven compulsory inferences, limitations, and recommendations.

The `Demo_Evidence/Screenshots/` folder contains screenshots from a verified local run of the app using `Datasets.zip`. The assignment separately asks for a screenshot of execution in the BITS Virtual Lab portal. A local run cannot prove portal usage; add a genuine screenshot from the student's Virtual Lab session before submission.
