from papers.pubmed_api import fetch_papers
from papers.filters import filter_non_academic_authors
from papers.csv_writer import save_to_csv

query = "covid vaccine"
papers = fetch_papers(query, max_results=5)

for paper in papers:
    print("\n==============================")
    print("📄 Title:", paper.get("Title", "N/A"))
    print("🆔 PubMed ID:", paper.get("PubmedID", "N/A"))
    print("📅 Publication Date:", paper.get("PublicationDate", "Unknown"))
    print("✉️ Corresponding Author Email:", paper.get("CorrespondingAuthorEmail", "Not found"))

    print("👨‍🔬 All Authors:")
    for author in paper.get("Authors", []):
        print(" -", author)

    print("🏢 All Affiliations:")
    for aff in paper.get("Affiliations", []):
        print(" -", aff)

    non_acad_authors, non_acad_affiliations = filter_non_academic_authors(
        paper["Authors"], paper["Affiliations"]
    )

    print("🚫 Non-Academic Authors:", ", ".join(non_acad_authors) or "None")
    print("🏭 Company Affiliations:")
    for aff in non_acad_affiliations:
        print(" -", aff)

print("\n✅ Done fetching and filtering papers.")

filtered_papers = []
for paper in papers:
    non_acad_authors, non_acad_affiliations = filter_non_academic_authors(
        paper["Authors"], paper["Affiliations"]
    )

    if non_acad_authors:  
        paper["NonAcademicAuthors"] = non_acad_authors
        paper["NonAcademicAffiliations"] = non_acad_affiliations
        filtered_papers.append(paper)

save_to_csv(filtered_papers, "filtered_papers.csv")
