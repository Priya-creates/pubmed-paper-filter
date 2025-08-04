import pandas as pd
from typing import List, Dict

def save_to_csv(papers: List[Dict], filename: str) -> None:
    """
    Save the filtered papers to a CSV file.
    Each row will contain:
    - PubMed ID
    - Title
    - Non-academic Authors
    - Company Affiliations
    """
    rows = []

    for paper in papers:
        if not paper.get("NonAcademicAuthors"):
            continue  # Skip if no non-academic authors found

        rows.append({
    "PubmedID": paper.get("PubmedID"),
    "Title": paper.get("Title"),
    "Publication Date": paper.get("PublicationDate", "N/A"),
    "Non-academic Author(s)": "; ".join(paper.get("NonAcademicAuthors", [])),
    "Company Affiliation(s)": "; ".join(paper.get("NonAcademicAffiliations", [])),
    "Corresponding Author Email": paper.get("CorrespondingAuthorEmail", "N/A")
})


    df = pd.DataFrame(rows)
    df.to_csv(filename, index=False)
    print(f"\n✅ Results saved to {filename}")
