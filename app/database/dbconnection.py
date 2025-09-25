import os
import logging
from typing import Optional
from .db_manager import DB
from .mongodb import MongoDB

logger = logging.getLogger(__name__)

_db_instance: Optional[DB] = None


def get_db_config() -> dict:
    return {
        'connection_string': os.getenv('MONGODB_CONNECTION_STRING', 'mongodb://localhost:27017/'),
        'db_name': os.getenv('MONGODB_db_NAME', 'myapp'),
        'max_pool_size': int(os.getenv('MONGODB_MAX_POOL_SIZE', '10')),
        'min_pool_size': int(os.getenv('MONGODB_MIN_POOL_SIZE', '1')),
        'socket_timeout_ms': int(os.getenv('MONGODB_SOCKET_TIMEOUT_MS', '20000')),
        'connect_timeout_ms': int(os.getenv('MONGODB_CONNECT_TIMEOUT_MS', '20000')),
    }


def create_db_instance() -> DB:
    db_type = os.getenv('db_TYPE', 'mongodb').lower()
    
    if db_type == 'mongodb':
        config = get_db_config()
        connection_string = config.pop('connection_string')
        db_name = config.pop('db_name')
        
        return MongoDB(
            connection_string=connection_string,
            db_name=db_name,
            **config
        )
    else:
        raise ValueError(f"Unsupported type {db_type}")


def initialize_db() -> DB:
    global _db_instance
    
    if _db_instance is None:
        _db_instance = create_db_instance()
        _db_instance.connect()
        logger.info("Initialized")
    
    return _db_instance


def get_db() -> DB:
    global _db_instance
    
    if _db_instance is None:
        _db_instance = initialize_db()
    
    return _db_instance


def close_db() -> None:
    global _db_instance
    
    if _db_instance:
        _db_instance.disconnect()
        _db_instance = None
        logger.info("Disconnected")