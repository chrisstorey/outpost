import csv
import os
import sys
from sqlalchemy.orm import Session

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal
from app.models import location as location_model

def migrate_locations(db: Session, csv_path: str):
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db_location = location_model.Location(
                id=row["id"],
                name=row["name"],
                address_1=row["address_1"],
                city=row["city"],
                postal_code=row["postal_code"],
                latitude=row.get("latitude"),
                longitude=row.get("longitude"),
            )
            db.add(db_location)
        db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    # To run this script, the user should execute:
    # python -m scripts.migrate_locations path/to/locations.csv
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        migrate_locations(db, csv_path)
    else:
        print("Please provide the path to the locations CSV file.")
