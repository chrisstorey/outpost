import csv
import os
import sys
from sqlalchemy.orm import Session
from sqlalchemy import text

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal

def migrate_service_at_location(db: Session, csv_path: str):
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db.execute(
                text(
                    "INSERT INTO service_at_location (service_id, location_id) VALUES (:service_id, :location_id)"
                ),
                {"service_id": row["service_id"], "location_id": row["location_id"]},
            )
        db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    # To run this script, the user should execute:
    # python -m scripts.migrate_service_at_location path/to/service_at_location.csv
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        migrate_service_at_location(db, csv_path)
    else:
        print("Please provide the path to the service_at_location CSV file.")
