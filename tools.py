from langchain.tools import tool
from client import client

__all__ = [
    "check_connection",
    "insert_document",
    "find_documents",
    "update_document",
    "delete_document",
    "count_documents",
    "delete_many_documents",
    "update_many_documents",
    "create_collection",
    "drop_collection",
    "list_collections",
    "list_databases",
    "create_index",
    "aggregate_documents",
]


@tool
def check_connection() -> str:
    """Check the connection to the MongoDB database."""
    try:
        client.admin.command('ping')
        return "Connection to MongoDB database is successful."
    except Exception as e:
        return f"Connection to MongoDB database failed: {e}"


@tool
def insert_document(database: str, collection: str, document: dict) -> str:
    """Insert a document into the specified MongoDB collection."""
    try:
        db = client[database]
        col = db[collection]
        result = col.insert_one(document)
        return f"Document inserted with ID: {result.inserted_id}"
    except Exception as e:
        return f"Failed to insert document: {e}"


@tool
def find_documents(database: str, collection: str, query: dict = None) -> str:  # type: ignore
    """Find documents in the specified MongoDB collection based on a query."""
    try:
        db = client[database]
        col = db[collection]
        if query is None:
            query = {}
        results = list(col.find(query))
        return str(results)
    except Exception as e:
        return f"Failed to find documents: {e}"


@tool
def update_document(database: str, collection: str, query: dict, update: dict) -> str:
    """Update a document in the specified MongoDB collection."""
    try:
        db = client[database]
        col = db[collection]
        result = col.update_one(query, {"$set": update})
        return f"Matched {result.matched_count} document(s), modified {result.modified_count} document(s)."
    except Exception as e:
        return f"Failed to update document: {e}"


@tool
def delete_document(database: str, collection: str, query: dict) -> str:
    """Delete a document from the specified MongoDB collection."""
    try:
        db = client[database]
        col = db[collection]
        result = col.delete_one(query)
        return f"Deleted {result.deleted_count} document(s)."
    except Exception as e:
        return f"Failed to delete document: {e}"


@tool
def count_documents(database: str, collection: str, query: dict = None) -> str:  # type: ignore
    """Count documents in the specified MongoDB collection based on a query."""
    try:
        db = client[database]
        col = db[collection]
        if query is None:
            query = {}
        count = col.count_documents(query)
        return f"Found {count} document(s)."
    except Exception as e:
        return f"Failed to count documents: {e}"


@tool
def delete_many_documents(database: str, collection: str, query: dict) -> str:
    """Delete multiple documents from the specified MongoDB collection."""
    try:
        db = client[database]
        col = db[collection]
        result = col.delete_many(query)
        return f"Deleted {result.deleted_count} document(s)."
    except Exception as e:
        return f"Failed to delete documents: {e}"


@tool
def update_many_documents(database: str, collection: str, query: dict, update: dict) -> str:
    """Update multiple documents in the specified MongoDB collection."""
    try:
        db = client[database]
        col = db[collection]
        result = col.update_many(query, {"$set": update})
        return f"Matched {result.matched_count} document(s), modified {result.modified_count} document(s)."
    except Exception as e:
        return f"Failed to update documents: {e}"


@tool
def create_collection(database: str, collection: str) -> str:
    """Create a new collection in the specified MongoDB database."""
    try:
        db = client[database]
        db.create_collection(collection)
        return f"Collection '{collection}' created successfully."
    except Exception as e:
        return f"Failed to create collection: {e}"


@tool
def drop_collection(database: str, collection: str) -> str:
    """Drop a collection from the specified MongoDB database."""
    try:
        db = client[database]
        db.drop_collection(collection)
        return f"Collection '{collection}' dropped successfully."
    except Exception as e:
        return f"Failed to drop collection: {e}"


@tool
def list_collections(database: str) -> str:
    """List all collections in the specified MongoDB database."""
    try:
        db = client[database]
        collections = db.list_collection_names()
        return f"Collections: {collections}"
    except Exception as e:
        return f"Failed to list collections: {e}"


@tool
def list_databases() -> str:
    """List all databases in MongoDB."""
    try:
        databases = client.list_database_names()
        return f"Databases: {databases}"
    except Exception as e:
        return f"Failed to list databases: {e}"


@tool
def create_index(database: str, collection: str, field: str, unique: bool = False) -> str:
    """Create an index on a field in the specified MongoDB collection."""
    try:
        db = client[database]
        col = db[collection]
        col.create_index([(field, 1)], unique=unique)
        return f"Index created on field '{field}' (unique={unique})."
    except Exception as e:
        return f"Failed to create index: {e}"


@tool
def aggregate_documents(database: str, collection: str, pipeline: str) -> str:
    """Perform aggregation on the specified MongoDB collection.

    Args:
        database: Name of the database
        collection: Name of the collection
        pipeline: JSON string representation of the aggregation pipeline (e.g., '[{"$match": {"field": "value"}}]')
    """
    try:
        import json
        db = client[database]
        col = db[collection]
        pipeline_list = json.loads(pipeline)
        results = list(col.aggregate(pipeline_list))
        return str(results)
    except Exception as e:
        return f"Failed to aggregate documents: {e}"
