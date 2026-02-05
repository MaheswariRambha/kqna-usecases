
import os
import urllib
import logging
import requests
import urllib.parse as urlparse
from google.cloud import storage, bigquery

from controllers.qdrant_vector_db_file import delete_folder_from_vector_db


# Delete Uploaded pdf files and images in the particular folder.
def delete_folder_gcs_bucket(bucket_name, folder_directory, project_id, folder):
    logging.info("Directory_folder_name: %s", folder_directory)
    logging.info("Given Folder: %s", folder)
    main_folder = folder_directory + f"{folder}" + "/"
    logging.info("Folder directory: %s", main_folder)

    storage_client = storage.Client(project=project_id)
    bucket = storage_client.get_bucket(bucket_name)
    try:
        # List blobs in the specified folder
        blobs = bucket.list_blobs(prefix=main_folder)

        # Delete specified files
        for blob in blobs:
            blob.delete()
        return "Deletion successful"

    except Exception as e:
        logging.error("Error: %s", e)
        return f"Error: {e}"


def delete_files_and_folders(folder, table_id, project_id, bucket_name, folder_directory,
                             trained_folder_directory, output_path_audio):
    # Delete entire folder in the BigQuery Database
    bigquery_client = bigquery.Client(project=project_id)
    try:
        query = f"""
                DELETE FROM `{table_id}`
                WHERE folder_name = @folder_value
            """
        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("folder_value", "STRING", folder)
            ]
        )
        query_job = bigquery_client.query(query, job_config=job_config)
        query_job.result()
        logging.info("Folder deleted Successfully from the database!")
    except Exception as e:
        logging.error(e)

    # Delete entire Folder(Collection with Embeddings or Without Embeddings) in the Qdrant Database
    qdrant_result = delete_folder_from_vector_db(folder)
    print(qdrant_result)
    try:
        # Delete Entire Folder in the GCS Bucket
        # Delete Uploaded pdf files and images in the particular folder
        result = delete_folder_gcs_bucket(bucket_name, folder_directory, project_id, folder)
        logging.info("Input Folders deleted Successfully! %s", result)
        logging.info("Trained_folder_directory: %s", trained_folder_directory)
        result = delete_folder_gcs_bucket(bucket_name, trained_folder_directory, project_id, folder)
        logging.info("Output Extracted folders deleted Successfully! %s", result)
        parsed_uri = urllib.parse.urlparse(output_path_audio)
        path = parsed_uri.path.lstrip("/")
        result = delete_folder_gcs_bucket(bucket_name, path, project_id, folder)
        logging.info("Output Extracted folders deleted Successfully! %s", result)
        return {"message": "Folder deleted Successfully"}

    except Exception as e:
        logging.error("Error deleting folders from GCS Bucket: %s", e)
        return {"error": str(e)}
