import csv
import os
import sys
from sqlalchemy.orm import Session
from passlib.context import CryptContext

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal
from app.models import user as user_model

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def migrate_users(db: Session, csv_path: str):
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db_user = user_model.User(
                id=row["id"],
                email=row["email"],
                hashed_password=pwd_context.hash(row["password"]),
                first_name=row["first_name"],
                last_name=row["last_name"],
                organisation_id=row["organisation_id"],
                role=row.get("role", "user"),
                is_active=row.get("is_active", "t").lower() in ("true", "t", "1"),
                is_superuser=row.get("is_superuser", "f").lower() in ("true", "t", "1"),
                is_verified=row.get("is_verified", "f").lower() in ("true", "t", "1"),
            )
            db.add(db_user)
        db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    # The user will need to provide the path to the CSV file.
    # To run this script, the user should execute:
    # python -m scripts.migrate_users path/to/users.csv
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        migrate_users(db, csv_path)
    else:
        print("Please provide the path to the users CSV file.")
