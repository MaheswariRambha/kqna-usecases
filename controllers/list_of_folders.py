import os
import logging
from google.cloud import bigquery

# Configure logging
logging.basicConfig(filename='folder_list.log', level=logging.DEBUG)


def list_of_the_folders():
    try:
        logging.info("Starting to list folders")
        project_id = os.environ["PROJECT_ID"]
        bigquery_client = bigquery.Client(project=project_id)
        file_names = []
        table_id = os.environ["TABLE_ID"]
        print("logging")
        query = f"""
                SELECT DISTINCT folder_name
                FROM `{table_id}`
                """
        

        # Create a Query Job Config
        job_config = bigquery.QueryJobConfig()

        # Execute the query
        query_job = bigquery_client.query(query, job_config=job_config)

        # Wait for the query to complete
        results = query_job.result()

        logging.info("Query executed successfully")

        for row in results:
            file_names.append(row["folder_name"])

        logging.info(f"List of folders: {file_names}")
        return {"list_of_folders": file_names}
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        print(f"Error occurred: {e}")
        return e
