# PubMed Papers Fetcher

A Python CLI tool to fetch research papers from PubMed, identify non-academic (industry) authors based on affiliation keywords, and export the filtered results to CSV.

---

## 🔍 Features

- **Fetch** up to _N_ papers programmatically via Biopython’s Entrez API  
- **Parse** title, PubMed ID, publication date, author names, affiliations, and corresponding‐author email  
- **Filter** out authors affiliated with universities, hospitals, or research institutes—retaining only company/industry authors  
- **Export** filtered papers (with at least one non-academic author) to a CSV file  
- **Interactive overwrite protection**: prompts if your default CSV already exists & is non-empty  
- **Debug mode**: print intermediate logs for troubleshooting  

---

## 📂 Project Structure

pubmed-papers-fetcher/
├── papers/
│ ├── init.py # Package marker
│ ├── pubmed_api.py # fetch_papers(query, max_results)
│ ├── filters.py # filter_non_academic_authors(...)
│ └── csv_writer.py # save_to_csv(...)
├── main.py # CLI & pipeline orchestration
├── test_fetch.py # Developer test script (hard-coded query)
├── filtered_papers.csv # Example output (not under version control)
├── pyproject.toml # Poetry config & dependencies
├── poetry.lock # Locked dependency tree
└── README.md # This file

---

## ⚙️ Prerequisites

- **Python** ≥ 3.11  
- **Poetry** ≥ 1.2.0  
- Internet connection (to reach NCBI’s Entrez servers)

---

## 🛠 Installation & Setup

1. **Clone the repository**  
   ```bash
   git clone https://github.com/<your-username>/pubmed-papers-fetcher.git
   cd pubmed-papers-fetcher
Install dependencies (creates an isolated .venv/ in-project)

poetry config virtualenvs.in-project true
poetry install --no-root
This will install Biopython and pandas into .venv/ and skip packaging your own code.

Activate the venv (optional)

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
💻 Usage
You can run the pipeline either by invoking Python directly or via Poetry:

1. Python

poetry run python main.py \
  --query "covid vaccine" \
  --max 5 \
  -f results.csv \
  -d

2. Poetry script

poetry run get-papers-list \
  --query "covid vaccine" \
  --max 5 \
  -f results.csv \
  -d
📋 Command-Line Options
Flag	  Required	 Default	            Description
--query	    ✅	     —	  PubMed search term (full Entrez query syntax)
--max	    ❌	     10	     Maximum number of papers to retrieve
-f, --file	   filtered_papers.csv    Output CSV filename
-d, --debug	❌	    False	          Enable verbose debug logs
-h, --help	❌	      —	          Show usage instructions

🗂 Sample Output

PubmedID,Title,Publication Date,Corresponding Author Email,Non-academic Author(s),Company Affiliation(s)
40753673,One-year follow-up of the NVX-CoV2373 vaccine,Unknown-01-01,mitsuhiro.mori@takeda.com,Kenji Kuriyama; Kyoko Murakami; Mitsuhiro Mori,"Takeda Pharmaceutical Company Ltd, Osaka, Japan"
🧪 Testing
To quickly validate the pipeline without CLI flags, run:

poetry run python test_fetch.py
This will:

Use the hard-coded query "covid vaccine"

Print every paper’s details to console

Save any filtered results to filtered_papers.csv

📝 Development Notes
API keys: NCBI Entrez requires you to set Entrez.email in pubmed_api.py.

Affiliation keywords: See filters.py for the full list; you can extend it under ACADEMIC_KEYWORDS.

CSV columns: Customizable in csv_writer.py — currently includes Publication Date and Corresponding Author Email.

🎯 Conclusion
This tool streamlines literature retrieval and analysis by automating PubMed queries, extracting key metadata, and filtering for industry-sponsored research. Its modular design and Poetry-managed environment ensure reproducibility and easy extension for future features such as JSON output, advanced NLP-based filtering, or integration into larger pipelines.