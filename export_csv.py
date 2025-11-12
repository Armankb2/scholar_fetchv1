from db import SessionLocal
from models import Author, Publication
import pandas as pd

def export_all():
    db = SessionLocal()
    try:
        authors = db.query(Author).all()
        for a in authors:
            pubs = db.query(Publication).filter_by(author_id=a.id).all()
            rows = []
            for p in pubs:
                rows.append({
                    "author_name": a.name,
                    "title": p.title,
                    "year": p.year,
                    "citations": p.citations,
                    "doi": p.doi
                })
            df = pd.DataFrame(rows)
            fname = f"publications_{a.name.replace(' ', '_')}.csv"
            df.to_csv(fname, index=False)
            print("Wrote", fname)
    finally:
        db.close()

if __name__ == "__main__":
    export_all()