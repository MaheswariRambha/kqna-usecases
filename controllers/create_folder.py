import os
import datetime
import uuid
import requests
from google.cloud import bigquery
import logging

from controllers.qdrant_vector_db_file import check_folder_present_or_not, create_folder_in_vector_db

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def creating_folder(folder_name):
    try:
        logging.info("Starting folder creation process")
        if folder_name != "":
            new_user = folder_name

            # ct stores current time
            ct = datetime.datetime.now()
            # Format the current time as a string with the desired format
            created_date = ct.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"

            table_id = os.environ["TABLE_ID"]
            project_id = os.environ["PROJECT_ID"]
            bigquery_client = bigquery.Client(project=project_id)
            random_uuid = str(uuid.uuid4())
            # Create collection with folder name to store embeddings further.

            try:
                data = check_folder_present_or_not()
                all_collections = data["result"]["collections"]
                collections = []
                for i in all_collections:
                    collections.append(i["name"])

                if new_user in collections:
                    logging.warning(f"{new_user} already exists, please try with different folder_name!")
                    return {"message": f"{new_user} already exists, please try with different folder_name!"}
                else:
                    query = """
                                INSERT INTO `{table_id}` 
                                (id, folder_name, Folder_Created_At)
                                VALUES (@random_uuid, @folder_name, @folder_created_at)
                                """.format(table_id=table_id)

                    job_config = bigquery.QueryJobConfig(
                        query_parameters=[
                            bigquery.ScalarQueryParameter("random_uuid", "STRING", random_uuid),
                            bigquery.ScalarQueryParameter("folder_name", "STRING", new_user),
                            bigquery.ScalarQueryParameter("folder_created_at", "STRING", created_date)
                        ]
                    )

                    query_job = bigquery_client.query(query, job_config=job_config)
                    query_job.result()

                    logging.info(f"Folder entry inserted into BigQuery for folder: {new_user}")

                    # Create the new collection in the Qdrant database
                    result = create_folder_in_vector_db(new_user)
                    logging.info(f"{result} collection created in vector DataBase")
                    return {"message": "Folder created", "folder_name": new_user}

            except Exception as e:
                logging.error(f"Error occurred: {e}")
                print("user that was not exists --> ", e)

        else:
            logging.warning("Please provide folder name")
            return {"message": "Please provide folder name"}
    except Exception as e:
        logging.error(f"Failed to create a folder. Error: {e}")
        return {"message": "Failed to create a folder"}
