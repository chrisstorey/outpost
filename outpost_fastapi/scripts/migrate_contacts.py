import csv
import os
import sys
from sqlalchemy.orm import Session

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal
from app.models import contact as contact_model

def migrate_contacts(db: Session, csv_path: str):
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db_contact = contact_model.Contact(
                id=row["id"],
                name=row["name"],
                title=row.get("title"),
                email=row.get("email"),
                phone=row.get("phone"),
                service_id=row["service_id"],
            )
            db.add(db_contact)
        db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    # To run this script, the user should execute:
    # python -m scripts.migrate_contacts path/to/contacts.csv
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        migrate_contacts(db, csv_path)
    else:
        print("Please provide the path to the contacts CSV file.")
