import logging
from typing import Any, Dict, List, Optional
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from .db_manager import DB

logger = logging.getLogger(__name__)

class MongoDB(DB):
    def __init__(self, connection_string: str, db_name: str, **kwargs):
        self.connection_string = connection_string
        self.db_name = db_name
        self.client_options = kwargs
        self.client: Optional[MongoClient] = None
        self.database = None
    
    def connect(self) -> None:
        try:
            self.client = MongoClient(
                self.connection_string,
                serverSelectionTimeoutMS=5000,
                **self.client_options
            )
            self.client.admin.command('ping')
            self.database = self.client[self.db_name]
            logger.info(f"Connected to {self.db_name}")
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            logger.error(f"Error {e}")
            raise
    
    def disconnect(self) -> None:
        if self.client:
            self.client.close()
            self.client = None
            self.database = None
            logger.info("Disconnected")
    
    def is_connected(self) -> bool:
        if not self.client or not self.database:
            return False
        try:
            self.client.admin.command('ping')
            return True
        except Exception:
            return False
    
    def create_collection(self, collection_name: str) -> None:
        if not self.database:
            raise RuntimeError("Not Connected")
        self.database.create_collection(collection_name)
        logger.info(f"Created {collection_name}")
    
    def drop_collection(self, collection_name: str) -> None:
        if not self.database:
            raise RuntimeError("Not Connected")
        self.database[collection_name].drop()
        logger.info(f"Dropped {collection_name}")
    
    def insert_one(self, collection_name: str, document: Dict[str, Any]) -> str:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        result = collection.insert_one(document)
        return str(result.inserted_id)
    
    def insert_mult(self, collection_name: str, docs: List[Dict[str, Any]]) -> List[str]:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        result = collection.insert_many(docs)
        return [str(id) for id in result.inserted_ids]
    
    def find_one(self, collection_name: str, query: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        result = collection.find_one(query)
        if result and '_id' in result:
            result['_id'] = str(result['_id'])
        return result
    
    def find_mult(self, collection_name: str, query: Dict[str, Any], limit: Optional[int] = None) -> List[Dict[str, Any]]:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        cursor = collection.find(query)
        if limit:
            cursor = cursor.limit(limit)
        results = []
        for doc in cursor:
            if '_id' in doc:
                doc['_id'] = str(doc['_id'])
            results.append(doc)
        return results
    
    def update_one(self, collection_name: str, query: Dict[str, Any], update: Dict[str, Any]) -> bool:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        result = collection.update_one(query, {'$set': update})
        return result.modified_count > 0
    
    def update_mult(self, collection_name: str, query: Dict[str, Any], update: Dict[str, Any]) -> int:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        result = collection.update_many(query, {'$set': update})
        return result.modified_count
    
    def delete_one(self, collection_name: str, query: Dict[str, Any]) -> bool:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        result = collection.delete_one(query)
        return result.deleted_count > 0
    
    def delete_mult(self, collection_name: str, query: Dict[str, Any]) -> int:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        result = collection.delete_many(query)
        return result.deleted_count
    
    def count_docs(self, collection_name: str, query: Dict[str, Any]) -> int:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        return collection.count_documents(query)
    
    def create_index(self, collection_name: str, index_spec: Dict[str, Any]) -> None:
        if not self.database:
            raise RuntimeError("Not Connected")
        collection = self.database[collection_name]
        collection.create_index([(key, value) for key, value in index_spec.items()])
        logger.info(f"Created {index_spec} on {collection_name}")