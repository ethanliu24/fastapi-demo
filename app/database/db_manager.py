from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Union


class DB(ABC):    
    @abstractmethod
    def connect(self) -> None:
        pass
    
    @abstractmethod
    def disconnect(self) -> None:
        pass
    
    @abstractmethod
    def is_connected(self) -> bool:
        pass
    
    @abstractmethod
    def create_collection(self, collection_name: str) -> None:
        pass
    
    @abstractmethod
    def drop_collection(self, collection_name: str) -> None:
        pass
    
    @abstractmethod
    def insert_one(self, collection_name: str, document: Dict[str, Any]) -> str:
        pass
    
    @abstractmethod
    def insert_mult(self, collection_name: str, docs: List[Dict[str, Any]]) -> List[str]:
        pass
    
    @abstractmethod
    def find_one(self, collection_name: str, query: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        pass
    
    @abstractmethod
    def find_mult(self, collection_name: str, query: Dict[str, Any], limit: Optional[int] = None) -> List[Dict[str, Any]]:
        pass
    
    @abstractmethod
    def update_one(self, collection_name: str, query: Dict[str, Any], update: Dict[str, Any]) -> bool:
        pass
    
    @abstractmethod
    def update_mult(self, collection_name: str, query: Dict[str, Any], update: Dict[str, Any]) -> int:
        pass
    
    @abstractmethod
    def delete_one(self, collection_name: str, query: Dict[str, Any]) -> bool:
        pass
    
    @abstractmethod
    def delete_mult(self, collection_name: str, query: Dict[str, Any]) -> int:
        pass
    
    @abstractmethod
    def count_docs(self, collection_name: str, query: Dict[str, Any]) -> int:
        pass
    
    @abstractmethod
    def create_index(self, collection_name: str, index_spec: Dict[str, Any]) -> None:
        pass