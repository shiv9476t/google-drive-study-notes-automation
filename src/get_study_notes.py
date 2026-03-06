from openai import OpenAI
import os
from pypdf import PdfReader

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

def get_study_notes(binary_file):
    reader = PdfReader(binary_file)
    text = ""
    
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text
            
    MAX_CHARS = 120000
    text = text[:MAX_CHARS]        
    gpt_query = "Write me study notes based on this text: " + text 
    r = client.responses.create(
        model="gpt-4.1",
        input=gpt_query
    )
    
    return r.output_text
    

def upload_doc(docs, drive, title, text, folder_id):
    file = drive.files().create(
        body={
            "name": title,
            "mimeType": "application/vnd.google-apps.document",
            "parents": [folder_id],
        }
    ).execute()

    doc_id = file["id"]

    docs.documents().batchUpdate(
        documentId=doc_id,
        body={
            "requests": [{
                "insertText": {
                    "location": {"index": 1},
                    "text": text
                }
            }]
        }
    ).execute()

    return doc_id