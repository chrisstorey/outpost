# Outpost FastAPI

This is a Python/FastAPI rewrite of the Outpost application.

## Setup

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Set up the database:**
    *   Make sure you have a PostgreSQL server running.
    *   Create a `.env` file in the root of the project with the following content:
        ```
        DATABASE_URL=postgresql://user:password@host:port/dbname
        SECRET_KEY=your-super-secret-key
        GOOGLE_API_KEY=your-google-api-key
        OFSTED_API_KEY=your-ofsted-api-key
        OFSTED_FEED_API_ENDPOINT=your-ofsted-feed-api-endpoint
        ```
    *   You will need to use a tool like `alembic` to manage database migrations. You can initialize it with `alembic init alembic` and then configure it to point to your database and models. After that, you can generate and apply migrations.

3.  **Run the application:**
    ```bash
    uvicorn app.main:app --reload
    ```
    The application will be available at `http://127.0.0.1:8000`.

## Testing

The API documentation is available at `http://127.0.0.1:8000/docs`. You can use this to test the API endpoints.

Some basic unit tests are included in the `tests` directory. You can run them with `pytest`.

## Data Migration

To migrate data from the original application, you will need to export the data from the PostgreSQL database into CSV files. Then, you can use the scripts in the `scripts` directory to import the data into the new database.

For example, to migrate organisations:
```bash
python -m scripts.migrate_organisations path/to/organisations.csv
```
You will need to run the migration scripts for all the models in the correct order to satisfy foreign key constraints.
