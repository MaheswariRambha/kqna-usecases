import os
from google.cloud import storage, bigquery
import uuid
import logging


def upload_file_data(file, year, date, new_user):
    try:
        logging.info("printing the new_folder_name --> %s", new_user)
        logging.info("File_name is --------> %s", file.filename)
        if year == "null":
            year = "0"
        if year == "year":
            year = "0"  
        table_id = os.environ["TABLE_ID"]
        bucket_name = os.environ["BUCKET_NAME"]
        project_id = os.environ["PROJECT_ID"]
        storage_client = storage.Client(project=project_id)
        bigquery_client = bigquery.Client(project=project_id)
        random_uuid = str(uuid.uuid4())

        sql_query = f"SELECT * FROM `{table_id}`"
        query_job = bigquery_client.query(sql_query)

        for row in query_job:
            if row["folder_name"] == new_user:
                if row["file_name"] == file.filename:
                    return "file name already exists"

        folder_name = os.environ["FOLDER_NAME"]
        destination_blob_name = f"{folder_name}{new_user}/{file.filename}"
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(destination_blob_name)

        if str(file.filename).lower().endswith((".mp4", ".avi")):
            blob.content_type = "video/mp4"
        blob.upload_from_file(file.file)

        if str(file.filename).lower().endswith(".pdf"):
            query = """
                    INSERT INTO `{table_id}` 
                    (id, folder_name, file_name, file_type, year_model, date)
                    VALUES (@random_uuid, @folder_name, @filename, 'pdf', @year, @date)
                    """.format(table_id=table_id)
            extension = "pdf"
        elif str(file.filename).lower().endswith((".jpg", ".png")):
            query = """
                    INSERT INTO `{table_id}` 
                    (id, folder_name, file_name, file_type, year_model, date)
                    VALUES (@random_uuid, @folder_name, @filename, 'image', @year, @date)
                    """.format(table_id=table_id)
            extension = "image"
        elif str(file.filename).lower().endswith((".wav", ".mp3")):
            query = """
                    INSERT INTO `{table_id}` 
                    (id, folder_name, file_name, file_type, year_model, date)
                    VALUES (@random_uuid, @folder_name, @filename, 'audio', @year, @date)
                    """.format(table_id=table_id)
            extension = "audio"
        elif str(file.filename).lower().endswith((".mp4", ".avi")):
            query = """
                    INSERT INTO `{table_id}` 
                    (id, folder_name, file_name, file_type, year_model, date)
                    VALUES (@random_uuid, @folder_name, @filename, 'video', @year, @date)
                    """.format(table_id=table_id)
            extension = "video"
        else:
            logging.error("Unsupported file format: %s", file.filename)
            return {"message": "unsupported file format, only accepts pdf, png, jpg, wav, mp3 and mp4 files!"}

        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("random_uuid", "STRING", random_uuid),
                bigquery.ScalarQueryParameter("filename", "STRING", file.filename),
                bigquery.ScalarQueryParameter("folder_name", "STRING", new_user),
                bigquery.ScalarQueryParameter("year", "STRING", year),
                bigquery.ScalarQueryParameter("date", "STRING", date)
            ]
        )
        query_job = bigquery_client.query(query, job_config=job_config)
        query_job.result()

        logging.info("Data inserted into %s for %s file.", table_id, extension)
        return {"message": f"{extension} uploaded successfully"}

    except Exception as e:
        logging.exception("An error occurred: %s", e)
        return {"message": "An error occurred while processing the request. Please try again later."}
