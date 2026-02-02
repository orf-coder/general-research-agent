# 1. Ensure Docker is running
import os

# Database configuration - use environment variables or modify as needed
# Default values are shown, override with environment variables in production
# POSTGRES_DB=ai
# POSTGRES_USER=ai
# POSTGRES_PASSWORD=ai
# POSTGRES_HOST=localhost
# POSTGRES_PORT=5532

# 2. Kill existing containers and clean up
os.system("docker stop pgvector")
os.system("docker rm pgvector")
os.system("docker volume rm pgdata")

# 3. Create volume
os.system("docker volume create pgdata")

# 4. Run the container (uses environment variables with defaults)
os.system('docker run -d \
    --name pgvector \
    --env="POSTGRES_DB=${POSTGRES_DB:-ai}" \
    --env="POSTGRES_USER=${POSTGRES_USER:-ai}" \
    --env="POSTGRES_PASSWORD=${POSTGRES_PASSWORD:-ai}" \
    --env="PGDATA=/var/lib/postgresql/data/pgdata" \
    --volume="pgdata:/var/lib/postgresql/data" \
    --publish="5532:5432" \
    ankane/pgvector')

# 6. Connection testing
import time
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

def test_db_connection(max_retries=5, wait_time=10):
    # Use environment variables with defaults
    db_user = os.environ.get("POSTGRES_USER", "ai")
    db_password = os.environ.get("POSTGRES_PASSWORD", "ai")
    db_host = os.environ.get("POSTGRES_HOST", "localhost")
    db_port = os.environ.get("POSTGRES_PORT", "5532")
    
    db_url = f"postgresql+psycopg://{db_user}:{db_password}@{db_host}:{db_port}/ai"

    for attempt in range(max_retries):
        try:
            print(f"\nConnection attempt {attempt + 1}/{max_retries}")
            engine = create_engine(db_url)
            with engine.connect() as connection:
                result = connection.execute(text("SELECT version();"))
                version = result.fetchone()[0]
                print("✅ Successfully connected to PostgreSQL!")
                print(f"Server Version: {version}")

                # Test vector extension
                connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector;"))
                print("✅ Vector extension ready!")
                return engine
        except OperationalError as e:
            print(f"Attempt {attempt + 1} failed, waiting {wait_time} seconds...")
            print("\nChecking postgres status:")
            os.system("ps aux | grep postgres")
            print("\nLatest logs:")
            os.system("tail -n 20 postgres.log")
            time.sleep(wait_time)

    return None

# 7. Apply 30 secs sleep time to wait for DB to finish set up before testing for connection
print("Waiting for database to initialize...")
time.sleep(30)

engine = test_db_connection()

if engine:
    print("\n✅ Database is ready for RAG Agent initialization!")
else:
    print("\n❌ Database connection failed. Please check the logs above.")
