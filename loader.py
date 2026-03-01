import pandas as pd
from langchain.docstore.document import Document

def load_hospital_data():
    df = pd.read_csv("data/doctors.csv")   # your CSV file path

    docs = []

    for _, row in df.iterrows():
        content = f"""
Doctor Name: {row['name']}
Specialization: {row['specialization']}
Experience: {row['experience']}
Availability: {row['availability']}
"""

        docs.append(Document(page_content=content))

    return docs