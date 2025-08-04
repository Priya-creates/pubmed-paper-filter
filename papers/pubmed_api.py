from Bio import Entrez
from typing import List, Dict
import re

Entrez.email = "priyanandwani3@gmail.com"  # Required by Entrez

def fetch_papers(query: str, max_results: int = 10) -> List[Dict]:
    try:
        # Search PubMed
        handle = Entrez.esearch(db="pubmed", term=query, retmax=max_results)
        record = Entrez.read(handle)
        handle.close()
        id_list = record["IdList"]

        # Fetch full paper details
        fetch_handle = Entrez.efetch(db="pubmed", id=",".join(id_list), retmode="xml")
        results = Entrez.read(fetch_handle)
        fetch_handle.close()

        papers = []

        for article in results["PubmedArticle"]:
            article_title = article['MedlineCitation']['Article'].get('ArticleTitle', 'No Title')
            pubmed_id = article['MedlineCitation']['PMID']
            authors = article['MedlineCitation']['Article'].get('AuthorList', [])

            # Publication Date (fallback to default if missing)
            pub_date = article['MedlineCitation'].get('DateCompleted') or {}
            publication_date = f"{pub_date.get('Year', 'Unknown')}-{pub_date.get('Month', '01')}-{pub_date.get('Day', '01')}"

            paper_authors = []
            affiliations = []
            email = ""

            for author in authors:
                name = f"{author.get('ForeName', '')} {author.get('LastName', '')}".strip()
                aff = ""

                try:
                    if 'AffiliationInfo' in author and author['AffiliationInfo']:
                        aff = author['AffiliationInfo'][0].get('Affiliation', '')
                        email_match = re.search(r"[\w\.-]+@[\w\.-]+", aff)
                        if email_match:
                            email = email_match.group(0)
                except (IndexError, TypeError, KeyError):
                    aff = ""

                paper_authors.append(name)
                affiliations.append(aff)

            papers.append({
                "PubmedID": pubmed_id,
                "Title": article_title,
                "PublicationDate": publication_date,
                "Authors": paper_authors,
                "Affiliations": affiliations,
                "CorrespondingAuthorEmail": email
            })

        return papers

    except Exception as e:
        print("Error fetching papers:", e)
        return []
