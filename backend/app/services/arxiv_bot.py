import os
import time
import urllib.request  # <-- We will use native Python to download the PDF
import arxiv
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from app.db.database import SessionLocal
from app.models.models import Work

print("Loading local embedding model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

def fetch_and_embed_papers():
    print("Fetching latest papers using the official ArXiv library...")
    
    client = arxiv.Client()
    # Changed query slightly to pull 5 brand new papers so we can test the PDF extraction!
    search = arxiv.Search(
        query="cat:cs.LG OR cat:quant-ph", 
        max_results=5,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )
    
    db = SessionLocal()
    added_count = 0
    
    try:
        for paper in client.results(search):
            clean_id = paper.get_short_id()
            title = paper.title.replace('\n', ' ').strip()
            summary = paper.summary.replace('\n', ' ').strip()
            
            existing_work = db.query(Work).filter(Work.doi == clean_id).first()
            if existing_work:
                print(f"Skipping {clean_id}: Already in database.")
                continue
                
            print(f"Processing new paper: {title[:50]}...")
            
            pdf_text = ""
            pdf_filename = f"temp_paper_{clean_id.replace('.', '_')}.pdf"
            
            try:
                print(f"  -> Downloading full PDF directly via URL...")
                # Bypass the arxiv library's broken download method
                pdf_url = f"{paper.pdf_url}.pdf"
                urllib.request.urlretrieve(pdf_url, pdf_filename)
                
                reader = PdfReader(pdf_filename)
                for page_number, page in enumerate(reader.pages, start=1):
                    text = page.extract_text()
                    if text:
                        pdf_text += f"--- Page {page_number} ---\n{text}\n"
                print(f"  -> Successfully extracted {len(reader.pages)} pages of full text!")
                
            except Exception as e:
                print(f"  -> PDF Extraction failed: {e}")
            finally:
                if os.path.exists(pdf_filename):
                    os.remove(pdf_filename)
                time.sleep(2.0)
            
            embedding_vector = model.encode(summary).tolist()
            
            new_work = Work(
                doi=clean_id,
                title=title,
                abstract=summary,
                abstract_embedding=embedding_vector,
                work_type='preprint',
                published_date=paper.published
            )
            
            db.add(new_work)
            added_count += 1
            
        db.commit()
    except Exception as e:
        print(f"Failed to fetch from ArXiv: {e}")
    finally:
        db.close()
        
    print(f"Success! Added {added_count} new papers to the Knowledge Graph.")

if __name__ == "__main__":
    fetch_and_embed_papers()