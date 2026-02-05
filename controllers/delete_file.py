import os
import logging
import requests
import urllib.request
import urllib.parse as urlparse
from google.cloud import storage, bigquery

from controllers.qdrant_vector_db_file import delete_from_qdrant


def delete_folder_gcs_bucket(bucket_name, folder_name, file_name, project_id, folder):
    try:
        logging.info("Starting to delete folder from GCS bucket")

        storage_client = storage.Client(project=project_id)
        bucket = storage_client.get_bucket(bucket_name)

        logging.info(f"Folder name: {folder_name}, File name: {file_name}, Project ID: {project_id}, Folder: {folder}")

        output_folder_name = folder_name + f"{folder}" + "/"
        logging.info(f"Output folder name: {output_folder_name}")

        main_folder = output_folder_name + file_name.lower().replace(".pdf", "/").replace(".jpg", "/").replace(".png",
                                                                                                               "/")
        logging.info(f"Main folder: {main_folder}")

        # List blobs in the specified folder
        blobs = bucket.list_blobs(prefix=main_folder)

        # Delete specified files and collect deleted file names
        for blob in blobs:
            blob.delete()
            logging.info(f"Deleted blob: {blob.name}")
        logging.info("files deleted from the bucket")
        folder_blob = bucket.blob(main_folder)
        folder_blob.delete()
        logging.info("Deleted folder blob")
        #
        logging.info("Folder deleted successfully")
        return {"deleted_folder": "Successfully deleted"}

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        return {"error": str(e)}


def delete_input_files_gcs_folder(bucket_name, folder_name, file_names, project_id, folder):
    try:
        logging.info("Starting to delete input files from GCS folder")

        logging.info(
            f"Folder name: {folder_name}, File names: {file_names}, Project ID: {project_id}, Folder: {folder}")

        storage_client = storage.Client(project=project_id)
        bucket = storage_client.get_bucket(bucket_name)
        logging.info(f"Bucket: {bucket}")

        input_folder_name = folder_name + f"{folder}" + "/"
        logging.info(f"Input folder name: {input_folder_name}")

        blobs = bucket.list_blobs(prefix=input_folder_name)
        logging.info("Listing blobs")

        deleted_blob_names = []
        for blob in blobs:
            logging.info(f"Blob name: {blob.name}")
            if blob.name.startswith(input_folder_name + file_names):
                blob.delete()
                deleted_blob_names.append(blob.name)
                logging.info(f"Deleted blob: {blob.name}")

        logging.info("Input files deleted successfully")
        return {"deleted_files": deleted_blob_names}

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        return {"error": str(e)}


def delete_folder_gcs_bucket1(bucket_name, folder_name, file_names, project_id, folder):
    try:
        logging.info("Starting to delete folder from GCS bucket")

        base_name = os.path.splitext(file_names)[0]
        logging.info(f"Base name: {base_name}")

        storage_client = storage.Client(project=project_id)
        bucket = storage_client.get_bucket(bucket_name)
        logging.info(f"Bucket: {bucket}")

        input_folder_name = folder_name + folder + "/"
        logging.info(f"Input folder name: {input_folder_name}")

        blobs = bucket.list_blobs(prefix=input_folder_name)
        logging.info("Listing blobs")

        deleted_blob_names = []
        for blob in blobs:
            logging.info(f"Blob name: {blob.name}")
            if blob.name.startswith(input_folder_name + base_name):
                blob.delete()
                deleted_blob_names.append(blob.name)
                logging.info(f"Deleted blob: {blob.name}")

        logging.info("Folder deleted successfully")
        return {"deleted_files": deleted_blob_names}

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        return {"error": str(e)}


def delete_file_blob(file_name, folder):
    try:
        logging.info("Starting deletion process for file blob")

        bigquery_client = bigquery.Client()
        table_id = os.environ["TABLE_ID"]
        bucket_name = os.environ["BUCKET_NAME"]
        folder_name = os.environ["FOLDER_NAME"]
        project_id = os.environ["PROJECT_ID"]
        train_folder = os.environ["TRAIN_FOLDER"]
        output_path_audio = os.environ["OUTPUT_PATH_AUDIO"]

        logging.info(f"File name: {file_name}, Folder: {folder}")

        if file_name.lower().endswith('.pdf') or file_name.lower().endswith(".png") or file_name.lower().endswith(
                ".jpg"):
            logging.info("File type is PDF, PNG, or JPG")

            try:
                file_result = delete_input_files_gcs_folder(bucket_name, folder_name, file_name, project_id, folder)
                logging.info("Deleted uploaded input files stored in the GCS bucket")
                logging.debug(f"File deletion result: {file_result}")
            except Exception as e:
                logging.error(f"Error deleting input files stored in GCS bucket: {e}")

            try:
                folder_result = delete_folder_gcs_bucket(bucket_name, train_folder, file_name, project_id, folder)
                logging.info("Deleted stored text extracted blob in the Folder")
                logging.debug(f"Folder deletion result: {folder_result}")
            except Exception as e:
                logging.error(f"Error deleting stored text extracted blob in the Folder: {e}")

            qdrant_response = delete_from_qdrant(folder, file_name)
            print(qdrant_response)

            try:
                # Delete record from BigQuery table
                query = f"""
                    DELETE FROM `{table_id}`
                    WHERE file_name = @file_name AND folder_name = @folder_value
                """

                job_config = bigquery.QueryJobConfig(
                    query_parameters=[
                        bigquery.ScalarQueryParameter("file_name", "STRING", file_name),
                        bigquery.ScalarQueryParameter("folder_value", "STRING", folder)
                    ]
                )

                query_job = bigquery_client.query(query, job_config=job_config)
                query_job.result()
                logging.info("Deleted record from BigQuery table")
            except Exception as e:
                logging.error(f"Error deleting record from BigQuery table: {e}")

            return {"message": "file deleted successfully"}

        elif file_name.lower().endswith('.wav') or file_name.lower().endswith(".mp3"):
            logging.info("File type is WAV or MP3")

            try:
                file_result = delete_input_files_gcs_folder(bucket_name, folder_name, file_name, project_id, folder)
                logging.info("Deleted uploaded input files stored in the GCS bucket")
                logging.debug(f"File deletion result: {file_result}")
            except Exception as e:
                logging.error(f"Error deleting input files stored in GCS bucket: {e}")

            try:
                folder_result = delete_folder_gcs_bucket1(bucket_name, train_folder, file_name, project_id, folder)
                logging.info("Deleted stored text extracted blob in the Folder")
                logging.debug(f"Folder deletion result: {folder_result}")
            except Exception as e:
                logging.error(f"Error deleting stored text extracted blob in the Folder: {e}")

            qdrant_response = delete_from_qdrant(folder, file_name)
            print(qdrant_response)
            try:
                # Delete record from BigQuery table
                query = f"""
                    DELETE FROM `{table_id}`
                    WHERE file_name = @file_name AND folder_name = @folder_value
                """

                job_config = bigquery.QueryJobConfig(
                    query_parameters=[
                        bigquery.ScalarQueryParameter("file_name", "STRING", file_name),
                        bigquery.ScalarQueryParameter("folder_value", "STRING", folder)
                    ]
                )

                query_job = bigquery_client.query(query, job_config=job_config)
                query_job.result()
                logging.info("Deleted record from BigQuery table")
            except Exception as e:
                logging.error(f"Error deleting record from BigQuery table: {e}")

            return {"message": "file deleted successfully"}

        elif file_name.lower().endswith('.mp4'):
            logging.info("File type is MP4")

            try:
                file_result = delete_input_files_gcs_folder(bucket_name, folder_name, file_name, project_id, folder)
                logging.info("Deleted uploaded input files stored in the GCS bucket")
                logging.debug(f"File deletion result: {file_result}")
            except Exception as e:
                logging.error(f"Error deleting input files stored in GCS bucket: {e}")

            try:
                folder_result = delete_folder_gcs_bucket1(bucket_name, train_folder, file_name, project_id, folder)
                logging.info("Deleted stored text extracted blob in the Folder")
                logging.debug(f"Folder deletion result: {folder_result}")
            except Exception as e:
                logging.error(f"Error deleting stored text extracted blob in the Folder: {e}")

            try:
                parsed_uri = urllib.parse.urlparse(output_path_audio)
                path = parsed_uri.path.lstrip("/")
                base_name = os.path.splitext(file_name)[0]
                output_file = f"{base_name}.mp3"
                folder_result = delete_folder_gcs_bucket1(bucket_name, path, output_file, project_id, folder)
                logging.info("Deleted stored text extracted blob in the Folder")
                logging.debug(f"Folder deletion result: {folder_result}")
            except Exception as e:
                logging.error(f"Error deleting stored text extracted blob in the Folder: {e}")

            qdrant_response = delete_from_qdrant(folder, file_name)
            print(qdrant_response)
            try:
                # Delete record from BigQuery table
                query = f"""
                    DELETE FROM `{table_id}`
                    WHERE file_name = @file_name AND folder_name = @folder_value
                """

                job_config = bigquery.QueryJobConfig(
                    query_parameters=[
                        bigquery.ScalarQueryParameter("file_name", "STRING", file_name),
                        bigquery.ScalarQueryParameter("folder_value", "STRING", folder)
                    ]
                )

                query_job = bigquery_client.query(query, job_config=job_config)
                query_job.result()
                logging.info("Deleted record from BigQuery table")
            except Exception as e:
                logging.error(f"Error deleting record from BigQuery table: {e}")

            return {"message": "file deleted successfully"}

        else:
            logging.info("File type is not supported for deletion")
            try:
                qdrant_response = delete_from_qdrant(folder, file_name)
                print(qdrant_response)
                # Delete record from BigQuery table
                query = f"""
                    DELETE FROM `{table_id}`
                    WHERE file_name = @file_name AND folder_name = @folder_value
                """

                job_config = bigquery.QueryJobConfig(
                    query_parameters=[
                        bigquery.ScalarQueryParameter("file_name", "STRING", file_name),
                        bigquery.ScalarQueryParameter("folder_value", "STRING", folder)
                    ]
                )

                query_job = bigquery_client.query(query, job_config=job_config)
                query_job.result()
                logging.info("Deleted record from BigQuery table")
                return {"message": "video deleted successfully"}
            except Exception as e:
                logging.error(f"Error deleting record from BigQuery table: {e}")
    except Exception as e:
        logging.error(f"Error deleting record from BigQuery table: {e}")


