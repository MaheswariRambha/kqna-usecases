import os
import uuid
import requests
import concurrent.futures
import urllib.parse as urlparse
import logging
from google.cloud import bigquery
from fastapi import HTTPException
from youtube_transcript_api import YouTubeTranscriptApi

# Configure logging
logging.basicConfig(filename='youtube_video_upload.log', level=logging.DEBUG)


def extracting_video_ids_from_urls(url):
    try:
        url_data = urlparse.urlparse(url)
        query = urlparse.parse_qs(url_data.query)
        video_id = query.get("v")[0]
        logging.info(f"Extracted video ID: {video_id}")
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        return transcript
    except Exception as e:
        logging.error(f"Error occurred while extracting video ID: {e}")
        raise HTTPException(status_code=500, detail="Error occurred while extracting video ID")


def upload_to_bigquery(filename, url, folder, table_id, year, date):
    try:
        project_id = os.environ["PROJECT_ID"]
        random_uuid = str(uuid.uuid4())
        logging.info(f"Generated UUID: {random_uuid}")
        client = bigquery.Client(project=project_id)
        file_type = "video"
        logging.info(f"File name: {filename}")

        query = f"""
            INSERT INTO `{table_id}` (id, folder_name, file_name, url, file_type, year_model, date)
            VALUES (@random_uuid, @folder_name, @filename, @url, @file_type, @year, @date)
        """

        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("random_uuid", "STRING", random_uuid),
                bigquery.ScalarQueryParameter("folder_name", "STRING", folder),
                bigquery.ScalarQueryParameter("filename", "STRING", filename),
                bigquery.ScalarQueryParameter("url", "STRING", url),
                bigquery.ScalarQueryParameter("file_type", "STRING", file_type),
                bigquery.ScalarQueryParameter("year", "STRING", year),
                bigquery.ScalarQueryParameter("date", "STRING", date),
            ]
        )

        query_job = client.query(query, job_config=job_config)
        query_job.result()
        logging.info("Data inserted into BigQuery successfully")
        return "success"

    except Exception as e:
        logging.error(f"Error occurred while uploading to BigQuery: {e}")
        raise HTTPException(status_code=500, detail="Error occurred while uploading to BigQuery")


def upload_youtube_videos(video_urls, year, date, folder_value):
    try:
        logging.info("Starting to upload YouTube videos")
        video_names = []
        yt_api_key = os.environ["YOUTUBE_API_KEY"]
        failed_urls = []
        for i in video_urls:
            try:
                url_data = urlparse.urlparse(i)
                query = urlparse.parse_qs(url_data.query)
                video_id = query.get("v")[0]
                url = f"https://www.googleapis.com/youtube/v3/videos?part=snippet&id={video_id}&key={yt_api_key}"
                response = requests.get(url)
                if response.status_code == 200:
                    data = response.json()
                    video_title = data['items'][0]['snippet']['title']
                    video_names.append(video_title)
                    logging.info(f"Retrieved video title: {video_title}")
                else:
                    logging.warning("Error: Unable to retrieve video information")
                    video_names.append(i)
            except Exception as e:
                failed_urls.append(i)
                logging.error(f"Error occurred while retrieving video information: {e}")

        if year == "year":
            year = None
        table_id = os.environ["TABLE_ID"]

        if video_names:
            with concurrent.futures.ThreadPoolExecutor() as executor:
                video_result = list(
                    executor.map(upload_to_bigquery, video_names, video_urls, [folder_value] * len(video_names),
                                 [table_id] * len(video_names), [year] * len(video_names),
                                 [date] * len(video_names)))
            logging.info("Videos uploaded successfully")
            return {"status_code": 200, "message": "video uploaded successfully"}
        else:
            logging.warning("The video does not contain title")
            return {"message": "The video does not contain title"}

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        raise HTTPException(status_code=500, detail="Error occurred")
