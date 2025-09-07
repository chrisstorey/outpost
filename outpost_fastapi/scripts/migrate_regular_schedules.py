import csv
import os
import sys
from sqlalchemy.orm import Session
from datetime import time

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal
from app.models import regular_schedule as regular_schedule_model

def migrate_regular_schedules(db: Session, csv_path: str):
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db_regular_schedule = regular_schedule_model.RegularSchedule(
                id=row["id"],
                weekday=row["weekday"],
                opens_at=time.fromisoformat(row["opens_at"]),
                closes_at=time.fromisoformat(row["closes_at"]),
                service_id=row["service_id"],
            )
            db.add(db_regular_schedule)
        db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    # To run this script, the user should execute:
    # python -m scripts.migrate_regular_schedules path/to/regular_schedules.csv
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        migrate_regular_schedules(db, csv_path)
    else:
        print("Please provide the path to the regular_schedules CSV file.")
