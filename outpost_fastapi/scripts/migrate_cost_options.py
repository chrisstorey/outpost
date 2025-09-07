import csv
import os
import sys
from sqlalchemy.orm import Session

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal
from app.models import cost_option as cost_option_model

def migrate_cost_options(db: Session, csv_path: str):
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db_cost_option = cost_option_model.CostOption(
                id=row["id"],
                option=row["option"],
                amount=row["amount"],
                cost_type=row["cost_type"],
                service_id=row["service_id"],
            )
            db.add(db_cost_option)
        db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    # To run this script, the user should execute:
    # python -m scripts.migrate_cost_options path/to/cost_options.csv
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        migrate_cost_options(db, csv_path)
    else:
        print("Please provide the path to the cost_options CSV file.")
