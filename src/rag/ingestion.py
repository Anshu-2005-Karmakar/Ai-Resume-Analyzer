import pandas as pd


def create_job_documents(
    df: pd.DataFrame
) -> list[dict]:
    """
    Convert job dataset rows into
    documents for the RAG system.
    """

    documents = []

    for index, row in df.iterrows():

        document = f"""
Job Title: {row.get("job_title", "")}

Company: {row.get("company", "")}

Location: {row.get("location", "")}

Domain: {row.get("domain", "")}

Experience: {row.get("experience", "")}

Education: {row.get("education", "")}

Internship: {row.get("internship", "")}

Required Skills: {row.get("skills", "")}

Job Description:
{row.get("job_description", "")}
"""

        documents.append({
            "id": str(index),

            "text": document.strip(),

            "metadata": {
                "job_title": str(
                    row.get("job_title", "")
                ),

                "company": str(
                    row.get("company", "")
                ),

                "domain": str(
                    row.get("domain", "")
                ),

                "location": str(
                    row.get("location", "")
                ), 
                "required_skills":str(
                    row.get("skills","")
                )
            }
        })

    return documents