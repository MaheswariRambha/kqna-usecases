import os
import uuid
import logging
import requests
from dotenv import load_dotenv
load_dotenv()

QDRANT_URL = os.environ["QDRANT_URL"]
QDRANT_API = os.environ["QDRANT_API"]


def check_folder_present_or_not():
    try:
        url = f"{QDRANT_URL}/collections"
        headers = {
            "Content-Type": "application/json",
            "API-KEY": f"{QDRANT_API}"
        }

        response = requests.get(url, headers=headers)
        logging.info(f"Response status code from Qdrant: {response.status_code}")
        data = response.json()
        return data
    except Exception as e:
        return e


def create_folder_in_vector_db(new_user):
    # Create the new collection in the Qdrant database
    url = f"{QDRANT_URL}/collections/{new_user}"
    headers = {
        "Content-Type": "application/json",
        "API-KEY": f"{QDRANT_API}"
    }
    data = {
        "vectors": {
            "size": 768,
            "distance": "Dot"
        }
    }
    response = requests.put(url, headers=headers, json=data)
    if response.status_code != 200:
        logging.error(
            f"{new_user} collection not created in Qdrant DataBase. Status code: {response.status_code}")
        return {"message": f"{new_user} collection not created in Qdrant DataBase"}


def insert_video_embeddings(video_data, filename, year, page_number, folder, file_type):
    try:

        url = f"{QDRANT_URL}/collections/{folder}/points?wait=true"
        logging.info(f"URL for insertion: {url}")
        headers = {
            "Content-Type": "application/json",
            "API-KEY": f"{QDRANT_API}"
        }
        for chunk_data in video_data:
            logging.info(f"Processing chunk {chunk_data['id']}")
            data_points = {"points": [{"id": chunk_data["id"], "vector": chunk_data["embedding"], "payload": {
                "chunk": chunk_data["chunk"], "video_link": str(chunk_data["video_link"]), "file_name": filename,
                "page_number": page_number, "year": year, "start_time": None, "end_time": None,
                "file_type": file_type}}]}
            response = requests.put(url, headers=headers, json=data_points)
            logging.info(f"Response status code: {response.status_code}")
        return "successfully inserted"
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return str(e)


def insert_embeddings(chunk, embedding, filename, year, page_number, folder, file_type):
    try:
        logging.info("Generating random UUID")
        random_uuid = uuid.uuid4()
        logging.info("Constructing URL for data insertion")
        url = f"{QDRANT_URL}/collections/{folder}/points?wait=true"
        logging.info("Preparing headers for the request")
        headers = {
            "Content-Type": "application/json",
            "API-KEY": f"{QDRANT_API}"
        }
        logging.info("Preparing data points for insertion")
        data_points = {"points": [{"id": str(random_uuid), "vector": embedding,
                                   "payload": {"chunk": chunk,
                                               "video_link": 0,
                                               "file_name": filename, "page_number": page_number, "year": year,
                                               "start_time": None, "end_time": None, "file_type": file_type}}]}
        logging.info("Sending PUT request to insert data")
        response = requests.put(url, headers=headers, json=data_points)

        logging.info(f"Response from QDRANT: {response}")
        return "successfully inserted"
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return str(e)


def insert_embeddings_into_qdrant(transcripts_info, embeddings, file_name, year, folder, file_type):
    try:

        # client = QdrantClient(url=os.environ["QDRANT_URL"], api_key=os.environ["QDRANT_API"])
        logging.info("Iterating over transcripts_info and embeddings")
        # Iterate over transcripts_info and embeddings
        for transcript_info, embedding in zip(transcripts_info, embeddings):
            random_uuid = uuid.uuid4()

            # Ensure that embedding is a valid list of floats
            if not all(isinstance(value, (int, float)) for value in embedding):
                logging.warning("Invalid embedding format. Skipping insertion for this transcript.")
                # print("Error: Invalid embedding format.")
                continue

                # Extract relevant information from transcript_info
            transcript_text = transcript_info.get("transcript", "")
            start_time = transcript_info.get("start_time", "")
            end_time = transcript_info.get("end_time", "")

            url = f"{QDRANT_URL}/collections/{folder}/points?wait=true"
            headers = {
                "Content-Type": "application/json",
                "API-KEY": f"{QDRANT_API}"
            }

            data_points = {"points": [{"id": str(random_uuid), "vector": embedding,
                                       "payload": {"chunk": transcript_text, "file_name": file_name, "page_number": 0,
                                                   "video_link": 0, "year": year,
                                                   "start_time": start_time, "end_time": end_time,
                                                   "file_type": file_type}}]}
            response = requests.put(url, headers=headers, json=data_points)

            logging.info(f"Insertion operation info: {response}")
        return "successfully inserted"
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return str(e)


def delete_from_qdrant(folder, file_name):
    try:

        url = f"{QDRANT_URL}/collections/{folder}/points/delete"
        headers = {
            "Content-Type": "application/json",
            "API-KEY": f"{QDRANT_API}"
        }
        data = {
            "filter": {
                "must": [
                    {
                        "key": "file_name",
                        "match": {
                            "value": file_name
                        }
                    }
                ]
            }
        }
        response = requests.post(url, headers=headers, json=data)
        print(response.status_code)
        logging.info("Deleted data from Qdrant collection")
        return response.status_code
    except Exception as e:
        logging.error(f"Error deleting data from Qdrant collection: {e}")


def delete_folder_from_vector_db(folder):
    try:
        url = f"{QDRANT_URL}/collections/{folder}"
        headers = {
            "Content-Type": "application/json",
            "API-KEY": f"{QDRANT_API}"
        }
        response = requests.delete(url, headers=headers)
        logging.info("%s Folder deleted Successfully!", response.status_code)
        return response.status_code
    except Exception as e:
        logging.error("Error deleting folder from Qdrant database: %s", e)


def similar_search_in_all_files(folder, embeddings):
    try:
        url = f"{QDRANT_URL}/collections/{folder}/points/search"
        headers = {
            "Content-Type": "application/json",
            "API-KEY": f"{QDRANT_API}"
        }
        static_data = {
            "vector": embeddings["embeddings"],
            "top": 5,
            "with_payload": True
        }

        response = requests.post(url, headers=headers, json=static_data)
        return response.json()
    except Exception as e:
        logging.error("Error occurred in similar_search_in_all_files: %s", e)


def similar_search_with_year(folder, year, embeddings):
    try:
        url = f"{QDRANT_URL}/collections/{folder}/points/search"
        headers = {'Content-Type': 'application/json', "API-KEY": f"{QDRANT_API}"}
        data = {
            "filter": {
                "should": [
                    {
                        "key": "year",
                        "match": {
                            "value": int(year)
                        }
                    }
                ]
            },
            "vector": embeddings["embeddings"],
            "top": 5,
            "with_payload": True
        }

        response = requests.post(url, headers=headers, json=data)
        return response.json()

    except Exception as e:
        logging.error("Error occurred in similar_search_with_year: %s", e)


def similar_search_with_filetype(folder, model, embeddings):
    try:
        url = f"{QDRANT_URL}/collections/{folder}/points/search"
        headers = {'Content-Type': 'application/json', "API-KEY": f"{QDRANT_API}"}
        data = {
            "filter": {
                "should": [
                    {
                        "key": "file_type",
                        "match": {
                            "value": model
                        }
                    }
                ]
            },
            "vector": embeddings["embeddings"],
            "top": 5,
            "with_payload": True
        }

        response = requests.post(url, headers=headers, json=data)
        return response.json()
    except Exception as e:
        logging.error("Error occurred in similar_search_with_filetype: %s", e)


def similar_search_with_file_year(folder, model, year, embeddings):
    try:
        url = f"{QDRANT_URL}/collections/{folder}/points/search"
        headers = {'Content-Type': 'application/json', "API-KEY": f"{QDRANT_API}"}
        data = {
            "filter": {
                "must": [
                    {
                        "key": "year",
                        "match": {
                            "value": int(year)
                        }
                    }, {
                        "key": "file_type",
                        "match": {
                            "value": model
                        }}
                ]
            },
            "vector": embeddings["embeddings"],
            "top": 5,
            "with_payload": True
        }

        response = requests.post(url, headers=headers, json=data)
        return response.json()
    except Exception as e:
        logging.error("Error occurred in similar_search_with_file_year: %s", e)