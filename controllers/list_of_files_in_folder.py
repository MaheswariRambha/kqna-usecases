import os
import logging
import random
from google.cloud import bigquery

# Configure logging
logging.basicConfig(filename='file_list.log', level=logging.DEBUG)


def list_of_the_files_in_folder(folder):
    try:
        logging.info("Starting to list files in folder")

        file_names = []
        listed_output = []
        table_id = os.environ["TABLE_ID"]
        project_id = os.environ["PROJECT_ID"]
        bigquery_client = bigquery.Client(project=project_id)
        query = f"""
                SELECT *
                FROM `{table_id}` 
                WHERE folder_name = @folder_name
                ORDER BY date DESC
                """

        # Set up query parameters
        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("folder_name", "STRING", folder)
            ]
        )
        # Execute the query
        query_job = bigquery_client.query(query, job_config=job_config)
        # Wait for the query to complete
        results = query_job.result()

        logging.info("Query executed successfully")

        for row in results:
            file_names.append({
                "fileName": row['file_name'],
                "status": row['training'],
                "file_type": row['file_type'],
                "year": row['year_model'],
                "date": row['date']
            })
            listed_output.append({"prompt": row['prompt']})

        file_name2 = [d for d in file_names if d['fileName'] is not None]

        listed_output = [d for d in listed_output if d['prompt'] is not None]
        logging.info("Listed output extracted successfully")
        prompts = []
        for i in listed_output:
            prompts.append(i['prompt'])
        if len(prompts) >= 4:
            random_four = random.sample(prompts, 4)
        else:
            random_four = prompts
        logging.info("Random prompts generated successfully")
        return {"blobs": file_name2, "Generated_suggested_prompts": random_four}
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        return e
