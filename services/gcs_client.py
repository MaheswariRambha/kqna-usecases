"""
Google Cloud Storage client for storing ontology TTL files.
"""
import os
import logging
import sys
from datetime import datetime
from google.cloud import storage
from typing import Optional

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Console handler
if not logger.handlers:
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)


class GCSClient:
    """Client for interacting with Google Cloud Storage."""
    
    _client: Optional[storage.Client] = None
    _bucket_name: Optional[str] = None
    _folder: Optional[str] = None
    
    @classmethod
    def get_client(cls) -> storage.Client:
        """Get or create a GCS client instance."""
        if cls._client is None:
            cls._client = storage.Client()
        return cls._client
    
    @classmethod
    def get_bucket_name(cls) -> str:
        """Get the configured bucket name."""
        if cls._bucket_name is None:
            cls._bucket_name = os.getenv("GCS_BUCKET_NAME", "ontology-storage")
        return cls._bucket_name
    
    @classmethod
    def get_folder(cls) -> str:
        """Get the configured folder path."""
        if cls._folder is None:
            cls._folder = os.getenv("GCS_FOLDER", "ontologies")
        return cls._folder
    
    @classmethod
    def upload_ttl(
        cls,
        content: str,
        filename: str,
        subfolder: Optional[str] = None
    ) -> str:
        """
        Upload a TTL file to GCS.
        
        Args:
            content: The TTL content as a string
            filename: The filename for the TTL file
            subfolder: Optional subfolder within the main folder
            
        Returns:
            The GCS path (gs://bucket/path/to/file.ttl)
        """
        bucket_name = cls.get_bucket_name()
        folder = cls.get_folder()
        
        # Build the blob path
        if subfolder:
            blob_path = f"{folder}/{subfolder}/{filename}"
        else:
            blob_path = f"{folder}/{filename}"
        
        gcs_path = f"gs://{bucket_name}/{blob_path}"
        
        try:
            client = cls.get_client()
            bucket = client.bucket(bucket_name)
            blob = bucket.blob(blob_path)
            blob.upload_from_string(content, content_type="text/turtle")
            
            logger.info(f"GCS upload successful: {gcs_path} ({len(content)} bytes)")
            return gcs_path
            
        except Exception as e:
            logger.error(f"GCS upload failed for {gcs_path}: {str(e)}")
            raise
    
    @classmethod
    def download_ttl(cls, gcs_path: str) -> str:
        """
        Download a TTL file from GCS.
        
        Args:
            gcs_path: The GCS path (gs://bucket/path/to/file.ttl or just path/to/file.ttl)
            
        Returns:
            The TTL content as a string
        """
        original_path = gcs_path
        
        try:
            client = cls.get_client()
            
            # Parse the GCS path
            if gcs_path.startswith("gs://"):
                gcs_path = gcs_path[5:]
                # Split into bucket and blob path
                parts = gcs_path.split("/", 1)
                if len(parts) == 2:
                    bucket_name, blob_path = parts
                else:
                    bucket_name = cls.get_bucket_name()
                    blob_path = gcs_path
            else:
                # If no gs:// prefix, use configured bucket
                bucket_name = cls.get_bucket_name()
                blob_path = gcs_path
            
            logger.info(f"Downloading from bucket: {bucket_name}, path: {blob_path}")
            
            bucket = client.bucket(bucket_name)
            blob = bucket.blob(blob_path)
            
            if not blob.exists():
                raise FileNotFoundError(f"File not found in GCS: {original_path}")
            
            content = blob.download_as_text()
            
            logger.info(f"GCS download successful: {original_path} ({len(content)} bytes)")
            return content
            
        except Exception as e:
            logger.error(f"GCS download failed for {original_path}: {str(e)}")
            raise
    
    @classmethod
    def delete_ttl(cls, gcs_path: str) -> bool:
        """
        Delete a TTL file from GCS.
        
        Args:
            gcs_path: The GCS path (gs://bucket/path/to/file.ttl)
            
        Returns:
            True if successful
        """
        original_path = gcs_path
        
        try:
            client = cls.get_client()
            
            # Parse the GCS path
            if gcs_path.startswith("gs://"):
                gcs_path = gcs_path[5:]
            
            bucket_name, blob_path = gcs_path.split("/", 1)
            
            bucket = client.bucket(bucket_name)
            blob = bucket.blob(blob_path)
            blob.delete()
            
            logger.info(f"GCS delete successful: {original_path}")
            return True
            
        except Exception as e:
            logger.error(f"GCS delete failed for {original_path}: {str(e)}")
            raise
    
    @classmethod
    def exists(cls, gcs_path: str) -> bool:
        """
        Check if a file exists in GCS.
        
        Args:
            gcs_path: The GCS path (gs://bucket/path/to/file.ttl)
            
        Returns:
            True if the file exists
        """
        client = cls.get_client()
        
        # Parse the GCS path
        if gcs_path.startswith("gs://"):
            gcs_path = gcs_path[5:]
        
        bucket_name, blob_path = gcs_path.split("/", 1)
        
        bucket = client.bucket(bucket_name)
        blob = bucket.blob(blob_path)
        
        return blob.exists()
    
    @classmethod
    def list_bucket_contents(cls, prefix: Optional[str] = None) -> dict:
        """
        List all files and folders in the GCS bucket as a tree structure.
        
        Args:
            prefix: Optional prefix to filter results (folder path)
            
        Returns:
            A dictionary representing the tree structure with folders and files
        """
        try:
            bucket_name = cls.get_bucket_name()
            folder = cls.get_folder()
            
            client = cls.get_client()
            bucket = client.bucket(bucket_name)
            
            # Get all blobs with the prefix
            search_prefix = f"{folder}/" if not prefix else f"{folder}/{prefix}"
            blobs = bucket.list_blobs(prefix=search_prefix)
            
            # Build tree structure starting with bucket
            tree = {
                "name": bucket_name,
                "type": "bucket",
                "path": bucket_name,
                "children": []
            }
            
            # Process all blobs
            for blob in blobs:
                # Skip if blob name ends with '/' (it's a folder placeholder)
                if blob.name.endswith('/'):
                    continue
                    
                # Split the full path into parts
                parts = blob.name.split("/")
                
                # Skip empty parts
                parts = [part for part in parts if part]
                
                if not parts:
                    continue
                
                # Navigate/create the tree structure
                current_level = tree["children"]
                current_path = ""
                
                for i, part in enumerate(parts):
                    # Build the current path
                    if current_path:
                        current_path = f"{current_path}/{part}"
                    else:
                        current_path = part
                    
                    # Check if it's the last part (file)
                    is_file = i == len(parts) - 1
                    
                    if is_file:
                        # Only add if it has a name (not empty)
                        if part:
                            current_level.append({
                                "name": part,
                                "type": "file",
                                "path": blob.name,
                                "size": blob.size,
                                "updated": blob.updated.isoformat() if blob.updated else None,
                                "contentType": blob.content_type
                            })
                    else:
                        # Check if folder already exists in current level
                        folder_node = next(
                            (item for item in current_level if item["name"] == part and item["type"] == "folder"),
                            None
                        )
                        
                        if not folder_node:
                            # Create new folder
                            folder_node = {
                                "name": part,
                                "type": "folder",
                                "path": current_path,
                                "children": []
                            }
                            current_level.append(folder_node)
                        
                        # Move to next level
                        current_level = folder_node["children"]
            
            logger.info(f"Listed bucket contents for {bucket_name}/{search_prefix}")
            return tree
            
        except Exception as e:
            logger.error(f"Failed to list bucket contents: {str(e)}")
            raise