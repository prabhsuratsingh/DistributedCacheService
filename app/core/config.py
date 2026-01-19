import os
import dotenv

dotenv.load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://admin:password@db:5432/DistributedCacheDB")
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")