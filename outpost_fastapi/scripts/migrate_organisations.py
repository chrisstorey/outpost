import csv
import os
import sys
from sqlalchemy.orm import Session

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal
from app.models import organisation as organisation_model

def migrate_organisations(db: Session, csv_path: str):
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db_organisation = organisation_model.Organisation(
                id=row["id"],
                name=row["name"],
            )
            db.add(db_organisation)
        db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    # The user will need to provide the path to the CSV file.
    # I'll use a placeholder path for now.
    # To run this script, the user should execute:
    # python -m scripts.migrate_organisations path/to/organisations.csv
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        migrate_organisations(db, csv_path)
    else:
        print("Please provide the path to the organisations CSV file.")
