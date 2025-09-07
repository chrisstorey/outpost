import csv
import os
import sys
from sqlalchemy.orm import Session

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal
from app.models import service as service_model

def migrate_services(db: Session, csv_path: str):
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db_service = service_model.Service(
                id=row["id"],
                name=row["name"],
                description=row["description"],
                organisation_id=row["organisation_id"],
                status=row.get("status", "pending"),
            )
            db.add(db_service)
        db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    # The user will need to provide the path to the CSV file.
    # To run this script, the user should execute:
    # python -m scripts.migrate_services path/to/services.csv
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        migrate_services(db, csv_path)
    else:
        print("Please provide the path to the services CSV file.")
