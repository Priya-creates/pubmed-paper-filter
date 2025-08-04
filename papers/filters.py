from typing import List, Tuple

ACADEMIC_KEYWORDS = [
    "university", "institute", "college", "school", "hospital", "center", "centre", 
    "department", "dept.", "faculty", "labs", "lab", "research", "academy",
    "medical school", "faculty of", "clinic", "education", "public health", "graduate school", "school of"
]

def is_non_academic(affiliation: str) -> bool:
    """
    Returns True if the affiliation is likely from a non-academic organization (company).
    """
    if not affiliation:
        return False

    affiliation_lower = affiliation.lower()

    for keyword in ACADEMIC_KEYWORDS:
        if keyword in affiliation_lower:
            return False  

    return True 

def filter_non_academic_authors(authors: List[str], affiliations: List[str]) -> Tuple[List[str], List[str]]:
    """
    Filters and returns non-academic authors and their affiliations.
    """
    non_academic_authors = []
    non_academic_affiliations = []

    for author, aff in zip(authors, affiliations):
        if is_non_academic(aff):
            non_academic_authors.append(author)
            non_academic_affiliations.append(aff)

    return non_academic_authors, non_academic_affiliations
