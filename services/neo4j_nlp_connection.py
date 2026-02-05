"""
Neo4j Database Connection Module for NLP Queries
Handles Neo4j connection, query execution, and data import operations
Copied from neo4j/neo4j_connection.py to remove dependency on neo4j folder
"""

from neo4j import GraphDatabase
from rdflib import Graph, RDF, RDFS, OWL
import logging
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)


class Neo4jConnection:
    """Manages Neo4j database connection and operations"""
    
    def __init__(self, uri: str, user: str, password: str, database: str):
        """
        Initialize Neo4j connection
        
        Args:
            uri: Neo4j connection URI (e.g., bolt://localhost:7687)
            user: Neo4j username
            password: Neo4j password
            database: Database name
        """
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
        self.database = database
        logger.info(f"Neo4j driver initialized for {uri}")

    def close(self):
        """Close Neo4j driver connection"""
        if self.driver:
            self.driver.close()
            logger.info("Neo4j driver closed")

    def verify_connectivity(self) -> bool:
        """
        Verify connection to Neo4j
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            with self.driver.session(database=self.database) as session:
                result = session.run("RETURN 1 as num")
                record = result.single()
                return record["num"] == 1
        except Exception as e:
            logger.error(f"Connectivity verification failed: {str(e)}")
            return False

    def execute_query(self, query: str, parameters: Optional[Dict] = None) -> List[Dict]:
        """
        Execute a Cypher query
        
        Args:
            query: Cypher query string
            parameters: Query parameters dictionary
            
        Returns:
            List of dictionaries containing query results
        """
        with self.driver.session(database=self.database) as session:
            result = session.run(query, parameters or {})
            return [record.data() for record in result]
