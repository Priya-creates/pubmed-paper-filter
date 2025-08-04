import os
import argparse
from papers.pubmed_api import fetch_papers
from papers.filters import filter_non_academic_authors
from papers.csv_writer import save_to_csv

def run_pipeline(query: str, max_results: int, file: str, debug: bool = False):
    if debug:
        print(f"[DEBUG] Searching for: {query}")
        print(f"[DEBUG] Max results: {max_results}")

    papers = fetch_papers(query, max_results)

    for paper in papers:
        print("\n==============================")
        print("📄 Title:", paper["Title"])
        print("🆔 PubMed ID:", paper["PubmedID"])
        print("📅 Publication Date:", paper["PublicationDate"])
        print("✉️ Corresponding Author Email:", paper["CorrespondingAuthorEmail"])
        print("👨‍🔬 All Authors:", ", ".join(paper["Authors"]))
        print("🏢 All Affiliations:", ", ".join(paper["Affiliations"]))

        non_acad_authors, non_acad_affiliations = filter_non_academic_authors(
            paper["Authors"], paper["Affiliations"]
        )
        paper["NonAcademicAuthors"] = non_acad_authors
        paper["NonAcademicAffiliations"] = non_acad_affiliations

        print("🚫 Non-Academic Authors:", ", ".join(non_acad_authors) or "None")
        print("🏭 Company Affiliations:", ", ".join(non_acad_affiliations) or "None")

        if debug:
            print(f"[DEBUG] Filtered {len(non_acad_authors)} non-academic author(s)")

    # Check if file exists and not empty, ask for new name
    while True:
        if os.path.exists(file) and os.path.getsize(file) > 0:
            prompt = (
                f"\n⚠️ The file '{file}' already exists and is not empty.\n"
                "Enter a new base filename (no extension), or press Enter to overwrite: "
            )
            base = input(prompt).strip()

            if not base:
                break  # User chose to overwrite

            if os.path.splitext(base)[1]:
                print("❌ Please enter only the name, not the extension.")
                continue

            candidate = base + ".csv"
            if os.path.exists(candidate) and os.path.getsize(candidate) > 0:
                print(f"❌ '{candidate}' already exists and is not empty.")
                continue

            file = candidate
            break
        else:
            break

    save_to_csv(papers, file)
    print(f"\n✅ Results written to '{file}'")


def main():
    parser = argparse.ArgumentParser(description="Fetch and filter PubMed papers")
    parser.add_argument("--query", required=True, help="Search query for PubMed")
    parser.add_argument("--max", type=int, default=10, help="Maximum number of results to fetch")
    parser.add_argument("-f", "--file", default="filtered_papers.csv", help="Output CSV filename")
    parser.add_argument("-d", "--debug", action="store_true", help="Enable debug messages")

    args = parser.parse_args()
    run_pipeline(args.query, args.max, args.file, args.debug)


if __name__ == "__main__":
    main()
