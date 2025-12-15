
from qdrant_client import QdrantClient
from backend.config.settings import settings
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def delete_collection():
    client = QdrantClient(
        url=settings.QDRANT_URL,
        api_key=settings.QDRANT_API_KEY,
    )
    collection_name = settings.COLLECTION_NAME
    
    try:
        logger.info(f"Deleting collection '{collection_name}'...")
        client.delete_collection(collection_name)
        logger.info("Collection deleted.")
    except Exception as e:
        logger.error(f"Error deleting collection: {e}")

if __name__ == "__main__":
    delete_collection()
