import os
import re
import json
import requests
import concurrent.futures
import uuid
import urllib.parse as urlparse
import urllib.request
import logging
from moviepy.editor import VideoFileClip
import tempfile
from fastapi import HTTPException
from youtube_transcript_api import YouTubeTranscriptApi
from google.cloud import storage, bigquery, vision
from vertexai.language_models import TextEmbeddingModel
from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.client_options import ClientOptions

from controllers.qdrant_vector_db_file import insert_video_embeddings, insert_embeddings, insert_embeddings_into_qdrant


def embedding_generation(video_id):
    logging.info(f"Generating embeddings for video: {video_id}")
    try:
        _transcript = YouTubeTranscriptApi.get_transcript(video_id)
        logging.info("Transcript retrieved successfully")
        embedding_model = TextEmbeddingModel.from_pretrained("textembedding-gecko@001")
        logging.info("Embedding model loaded successfully")
        _embedded_transcript = []

        line_count = 0
        line = ''
        line_start = 0
        line_processed = 0
        num_lines = 20
        prev_line = ''

        # generate embeddings for the entire transcripts
        for t in _transcript:
            line_processed = line_processed + 1

            if line_count != num_lines:
                line_count = line_count + 1  # increase the line count till it reaches NUM_LINES
                line = line + ' ' + t['text']  # append the lines

            if line_count == 1:  # note the start for first line
                line_start = t['start']

            # on reaching NUM_LINES or the last line in the transcript, embed and add to the list
            if line_count == num_lines or line_processed == len(_transcript):
                if line_processed != len(_transcript):
                    line = line + ' ' + _transcript[line_processed]['text']  # creating overlaps

                if line_processed != 1:
                    line = prev_line + ' ' + line  # creating overlaps, taking last 10 words from previous line

                embedding = embedding_model.get_embeddings([line])[0].values
                random_uuid = str(uuid.uuid4())

                video_link = f"https://www.youtube.com/watch?v={video_id}&t={round(line_start)}"
                _embedded_transcript.append({'id': random_uuid,
                                             'embedding': embedding,
                                             'chunk': line,
                                             'start': line_start,
                                             'video_id': video_id,
                                             'video_link': video_link
                                             })

                line_count = 0
                line = ''
                line_start = 0
                prev_line = t['text']
        logging.info("Embeddings generated successfully")
        return _embedded_transcript
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return []


def extracting_video_ids_from_urls(urls):
    try:
        logging.info(f"Extracting video ID from URL: {urls}")
        url_data = urlparse.urlparse(urls)
        query = urlparse.parse_qs(url_data.query)
        video_id = query.get("v")[0]
        logging.info(f"Video ID extracted successfully: {video_id}")
        return video_id
    except Exception as e:
        logging.error(f"An error occurred while extracting video ID: {e}")
        raise HTTPException(status_code=500, detail="Please provide valid youtube url")


def generate_embeddings(chunk, filename, year, page_number, folder, file_type):
    try:
        logging.info("Loading embedding model")
        embedding_model = TextEmbeddingModel.from_pretrained("textembedding-gecko@001")
        logging.info("Generating embeddings for the chunk")
        embedding = embedding_model.get_embeddings([chunk])[0].values
        logging.info("Inserting embeddings into database")
        data = insert_embeddings(chunk, embedding, filename, year, page_number, folder, file_type)
        return data
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return str(e)


def chunk_search_qna(data, filename, year, folder, file_type):
    try:
        logging.info("Extracting text and page number from data")
        text = data["text"]
        page_number = data["page_number"]
        logging.info("Chunking the text")
        chunk_size = 2000
        chunks = []
        for i in range(0, len(text), chunk_size - 200):
            chunks.append(text[i:i + chunk_size])
        logging.info("Generating embeddings for chunks concurrently")
        with concurrent.futures.ThreadPoolExecutor() as executor:
            text = list(executor.map(generate_embeddings, chunks, [filename] * len(chunks), [year] * len(chunks),
                                     [page_number] * len(chunks), [folder] * len(chunks), [file_type] * len(chunks)))
        return text
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return str(e)


def extract_text(blob, filename, year, folder, file_type):
    try:
        logging.info("Downloading blob as bytes and decoding as UTF-8")
        json_string = blob.download_as_bytes().decode("utf-8")
        logging.info("Parsing JSON string")
        response = json.loads(json_string)
        data = response["responses"]
        logging.info("Extracting text and page number from response")
        pages_text = []
        for i in range(len(data)):
            first_page_response = data[i]
            annotation = first_page_response["fullTextAnnotation"]
            page_number = first_page_response["context"]["pageNumber"]
            pages_text.append({"text": annotation["text"].replace('\n', ' '), "page_number": page_number})
        logging.info("Processing pages concurrently")
        with concurrent.futures.ThreadPoolExecutor() as executor:
            text = list(
                executor.map(chunk_search_qna, pages_text, [filename] * len(pages_text), [year] * len(pages_text),
                             [folder] * len(pages_text), [file_type] * len(pages_text)))
        return text
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return str(e)


def async_detect_document(gcs_source_uri, gcs_destination_uri, filename, year, folder, file_type):
    """OCR with PDF/TIFF as source files on GCS"""
    try:
        # Supported mime_types are: 'application/pdf' and 'image/tiff'
        mime_type = "application/pdf"

        # How many pages should be grouped into each json output file.
        batch_size = 30

        client = vision.ImageAnnotatorClient()

        feature = vision.Feature(type_=vision.Feature.Type.DOCUMENT_TEXT_DETECTION)

        gcs_source = vision.GcsSource(uri=gcs_source_uri)
        input_config = vision.InputConfig(gcs_source=gcs_source, mime_type=mime_type)

        gcs_destination = vision.GcsDestination(uri=gcs_destination_uri)
        output_config = vision.OutputConfig(
            gcs_destination=gcs_destination, batch_size=batch_size
        )

        async_request = vision.AsyncAnnotateFileRequest(
            features=[feature], input_config=input_config, output_config=output_config
        )

        operation = client.async_batch_annotate_files(requests=[async_request])

        logging.info("Waiting for the operation to finish.")
        operation.result(timeout=420)

        # Once the request has completed and the output has been
        # written to GCS, we can list all the output files.
        storage_client = storage.Client()

        match = re.match(r"gs://([^/]+)/(.+)", gcs_destination_uri)
        bucket_name = match.group(1)
        prefix = match.group(2)

        bucket = storage_client.get_bucket(bucket_name)

        # List objects with the given prefix, filtering out folders.
        blob_list = [
            blob
            for blob in list(bucket.list_blobs(prefix=prefix))
            if not blob.name.endswith("/")
        ]
        logging.info("Output files:")
        for blob in blob_list:
            print(blob.name)
        with concurrent.futures.ThreadPoolExecutor() as executor:
            file_names = list(
                executor.map(extract_text, blob_list, [filename] * len(blob_list), [year] * len(blob_list),
                             [folder] * len(blob_list), [file_type] * len(blob_list)))
        return file_names
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return []


def detect_text_uri(uri):
    """Detects text in the file located in Google Cloud Storage or on the Web."""
    try:
        logging.info("Initializing Vision API client")
        client = vision.ImageAnnotatorClient()

        logging.info("Creating vision image object")
        image = vision.Image()
        image.source.image_uri = uri

        logging.info("Performing text detection")
        response = client.text_detection(image=image)
        texts = response.text_annotations

        logging.info("Text detection successful")
        if texts:
            return texts[0].description.replace("\n", " ")
        else:
            return ""

    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return ""


def generate_embeddings_audio(transcripts_info, file_name, year, folder, file_type):
    try:
        logging.info("Initializing TextEmbeddingModel")
        embeddings = []
        embedding_model = TextEmbeddingModel.from_pretrained("textembedding-gecko@001")

        logging.info("Extracting text from each transcript_info")
        transcripts_data = [transcript_info.get("transcript", "") for transcript_info in transcripts_info]
        logging.info("Transcripts extracted successfully")

        logging.info("Getting embeddings")
        # Get embeddings
        embedding_results = embedding_model.get_embeddings(transcripts_data)
        logging.info("Embeddings retrieved successfully")

        for embedding_result in embedding_results:
            # Assuming 'values' is a list of floats in the embedding result
            embedding_values = embedding_result.values
            embeddings.append(embedding_values)
        logging.info("Inserting embeddings into QDRANT")
        data = insert_embeddings_into_qdrant(transcripts_info, embeddings, file_name, year, folder, file_type)
        logging.info("Embeddings inserted successfully")
        return data
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return str(e)


def combine_transcripts_by_character_limit(results_str):
    try:
        logging.info("Parsing transcripts from results string")
        data = json.loads(results_str)
        transcripts = []
        current_transcript = {"transcript": "", "start_time": "", "end_time": ""}
        character_limit = 2000
        # character_limit_per_second = 200  # Adjust this value based on your needs
        # character_limit = character_limit_per_second * audio_duration_seconds
        for result in data.get("results", []):
            alternatives = result.get("alternatives", [])
            for alternative in alternatives:
                transcript = alternative.get("transcript", "")
                words = alternative.get("words", [])
                start_time = None
                if words:
                    try:
                        start_time = words[0]['startOffset'][:-1] if 'startOffset' in words[0] else "0s"
                    except Exception as e:
                        start_time = "0s"
                    end_time = words[-1].get("endOffset", "")
                else:
                    start_time = result.get("startOffset", "")  # Use startOffset from the result level
                    end_time = result.get("resultEndOffset", "")

                if not current_transcript["start_time"]:
                    current_transcript["start_time"] = start_time

                if len(current_transcript["transcript"]) + len(transcript) <= character_limit:
                    current_transcript["transcript"] += transcript + " "
                    current_transcript["end_time"] = end_time
                else:
                    transcripts.append(current_transcript)
                    current_transcript = {"transcript": transcript + " ", "start_time": start_time,
                                          "end_time": end_time}

        # Add the last transcript
        if current_transcript["transcript"]:
            # print("current_transcript....................",current_transcript)
            transcripts.append(current_transcript)
        logging.info("Transcripts parsed successfully")
        return transcripts
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return []


def audio_data_file(gcs_uris, project_id, recognizer_name, output_path, file_name, year, folder, file_type):
    try:
        logging.info("Initializing SpeechClient")
        region = "us-central1"
        client = SpeechClient(
            client_options=ClientOptions(
                api_endpoint=f"{region}-speech.googleapis.com",
            )
        )
        logging.info("Configuring recognition settings")
        config = cloud_speech.RecognitionConfig(
            auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
            language_codes=["en-US"],
            model="chirp",
        )
        logging.info("Creating batch recognition request")
        files = [
            cloud_speech.BatchRecognizeFileMetadata(uri=uri)
            for uri in gcs_uris
        ]

        request = cloud_speech.BatchRecognizeRequest(
            recognizer=f"projects/{project_id}/locations/{region}/recognizers/{recognizer_name}",
            config=config,
            files=files,
            recognition_output_config=cloud_speech.RecognitionOutputConfig(
                gcs_output_config=cloud_speech.GcsOutputConfig(
                    uri=os.path.join(output_path, folder),
                ),
            ),
        )
        logging.info("Sending batch recognition request")
        operation = client.batch_recognize(request=request)
        response = operation.result(timeout=10000)

        transcripts_info = []
        for uri in gcs_uris:
            file_results = response.results[uri]

            output_bucket, output_object = re.match(
                r"gs://([^/]+)/(.*)", file_results.uri
            ).group(1, 2)

            storage_client = storage.Client()

            # Fetch results from Cloud Storage
            bucket = storage_client.bucket(output_bucket)
            blob = bucket.blob(output_object)
            results_bytes = blob.download_as_bytes()
            batch_recognize_results = cloud_speech.BatchRecognizeResults.from_json(
                results_bytes, ignore_unknown_fields=True
            )
            # Convert bytes to string (assuming the results are in JSON format)
            results_str = results_bytes.decode('utf-8')
            logging.info("Combining transcripts by character limit")
            transcript_info = combine_transcripts_by_character_limit(results_str)
            logging.info("Transcript info: %s", transcript_info)
            transcripts_info.extend(transcript_info)
            logging.info("Generating embeddings from transcripts")
            embeddings = generate_embeddings_audio(transcripts_info, file_name, year, folder, file_type)

        return {"transcripts_info": transcripts_info}
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return {"error": str(e)}


def convert_video_to_audio(video_file, bucket_name, output_path_audio, folder_value):
    try:
        logging.info("Converting video to audio")
        clip = VideoFileClip(video_file)
        parsed_uri = urllib.parse.urlparse(output_path_audio)
        path = parsed_uri.path.lstrip("/")
        audio = clip.audio
        base_name = os.path.splitext(video_file)[0]
        output_file = base_name + ".mp3"
        temp_audio_file = os.path.join("/tmp", path, output_file)
        audio.write_audiofile(temp_audio_file)
        logging.info("Uploading audio file to Cloud Storage")
        storage_client = storage.Client()
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(path + folder_value + "/" + os.path.basename(temp_audio_file))
        with open(temp_audio_file, "rb") as f:
            blob.upload_from_file(f)
        logging.info("Removing temporary audio file")
        os.remove(temp_audio_file)
        # print("blob;",blob)
        return os.path.basename(temp_audio_file)
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return None


def download_blob(bucket_name, source_blob_name, destination_file_name):
    try:
        logging.info("Downloading blob from the bucket")
        """Downloads a blob from the bucket."""
        storage_client = storage.Client()
        bucket = storage_client.bucket(bucket_name)
        parsed_uri = urllib.parse.urlparse(source_blob_name)
        path = parsed_uri.path.lstrip("/")
        blob = bucket.blob(path)
        blob.download_to_filename(destination_file_name)
        logging.info("Blob downloaded successfully")

    except Exception as e:
        logging.error(f"An error occurred: {e}")


def training_main_files(file_data, folder_value):
    try:
        logging.info("Processing file data")
        print("file_data", file_data)
        input_path = os.environ["INPUT_FILE"]
        output_path = os.environ["OUTPUT_FILE"]
        table_id = os.environ['TABLE_ID']
        recognizer_name = os.environ['RECOGNIZER_NAME']
        project_id = os.environ['PROJECT_ID']
        bigquery_client = bigquery.Client()
        filename = file_data["file_names"]
        year = file_data["year"]
        file_type = file_data["file_type"]
        print(filename)
        print(year)
        print(file_type)
        if filename.endswith(".pdf"):
            logging.info("Processing PDF file: %s", filename)
            input_file = input_path + folder_value + "/" + filename
            split_file = f"{folder_value}" + "/" + filename.split('.pdf')[0] + "/"
            output_file = output_path + split_file

            data = async_detect_document(input_file, output_file, filename, year, folder_value, file_type)
            logging.info("data inserted into qdrant db is completed")
            query = """
                            UPDATE `{table_id}`
                            SET training = @training_value
                            WHERE file_name = @filename_value AND folder_name = @folder_value
                            """.format(table_id=table_id)

            job_config = bigquery.QueryJobConfig(
                query_parameters=[
                    bigquery.ScalarQueryParameter("training_value", "INT64", 1),
                    bigquery.ScalarQueryParameter("filename_value", "STRING", filename),
                    bigquery.ScalarQueryParameter("folder_value", "STRING", folder_value),
                ]
            )

            query_job = bigquery_client.query(query, job_config=job_config)
            query_job.result()
            logging.info("updated in bigquery")
            return {"message": "successfully trained"}

        elif filename.lower().endswith(".png") or filename.lower().endswith(".jpg"):
            logging.info("image processing is started", filename)
            input_file = input_path + folder_value + "/" + filename

            data = detect_text_uri(input_file)
            page_number = 1
            generate_embeddings(data, filename, year, page_number, folder_value, file_type)
            logging.info("data inserted into qdrant db is completed")
            query = """
                            UPDATE `{table_id}`
                            SET training = @training_value
                            WHERE file_name = @filename_value AND folder_name = @folder_value
                            """.format(table_id=table_id)

            job_config = bigquery.QueryJobConfig(
                query_parameters=[
                    bigquery.ScalarQueryParameter("training_value", "INT64", 1),
                    bigquery.ScalarQueryParameter("filename_value", "STRING", filename),
                    bigquery.ScalarQueryParameter("folder_value", "STRING", folder_value),
                ]
            )
            query_job = bigquery_client.query(query, job_config=job_config)
            query_job.result()
            logging.info("updated in bigquery")
            return {"message": "successfully trained"}
        elif filename.lower().endswith(".wav") or filename.lower().endswith(".mp3"):
            logging.info("audio file processing is started", filename)

            input_file = input_path + folder_value + "/" + filename

            gcs_uris = [input_file]
            audio_data_file(gcs_uris, project_id, recognizer_name, output_path, filename, year, folder_value, file_type)
            logging.info("data inserted into qdrant db is completed")
            query = """
                            UPDATE `{table_id}`
                            SET training = @training_value
                            WHERE file_name = @filename_value AND folder_name = @folder_value
                            """.format(table_id=table_id)

            job_config = bigquery.QueryJobConfig(
                query_parameters=[
                    bigquery.ScalarQueryParameter("training_value", "INT64", 1),
                    bigquery.ScalarQueryParameter("filename_value", "STRING", filename),
                    bigquery.ScalarQueryParameter("folder_value", "STRING", folder_value),
                ]
            )

            query_job = bigquery_client.query(query, job_config=job_config)
            query_job.result()
            logging.info("data updated in bigquery")
            return {"message": "successfully trained"}

        elif str(filename).lower().endswith(".mp4"):
            logging.info("Processing video file")
            input_file = input_path + folder_value + "/" + filename

            base_name = os.path.splitext(filename)[0]
            output_file = f"{base_name}.mp3"

            with tempfile.TemporaryDirectory() as temp_dir:
                temp_file_path = os.path.join(temp_dir, filename)
                # print("temp_file_path>>>>>>>", temp_file_path)
                download_blob(os.getenv("BUCKET_NAME"), input_file, temp_file_path)
                # print("Downloaded blob to temp file")
                audio_uri = convert_video_to_audio(temp_file_path, os.getenv("BUCKET_NAME"), os.getenv("OUTPUT_PATH_AUDIO"),
                                                   folder_value)
                gcs_uris = [os.getenv("OUTPUT_PATH_AUDIO") + folder_value + "/" + audio_uri]
                # print(gcs_uris)

                audio_data_file(gcs_uris, project_id, recognizer_name, output_path, filename, year, folder_value, file_type)
                logging.info("data inserted into qdrant db is completed")
                # Update the BigQuery table
                query = """
                            UPDATE `{table_id}`
                            SET training = @training_value
                            WHERE file_name = @filename_value AND folder_name = @folder_value
                            """.format(table_id=table_id)

                job_config = bigquery.QueryJobConfig(
                    query_parameters=[
                        bigquery.ScalarQueryParameter("training_value", "INT64", 1),
                        bigquery.ScalarQueryParameter("filename_value", "STRING", filename),
                        bigquery.ScalarQueryParameter("folder_value", "STRING", folder_value),
                    ]
                )

                query_job = bigquery_client.query(query, job_config=job_config)
                query_job.result()
                logging.info("data updated in bigquery")
            return {"message": "successfully trained"}

        else:
            logging.info("Processing other file formats like youtube video link")
            query = """
                SELECT url
                FROM `{table_id}`
                WHERE file_name = @filename AND folder_name = @folder_value
            """.format(table_id=table_id)

            job_config = bigquery.QueryJobConfig(
                query_parameters=[
                    bigquery.ScalarQueryParameter("filename", "STRING", filename),
                    bigquery.ScalarQueryParameter("folder_value", "STRING", folder_value),
                ]
            )

            query_job = bigquery_client.query(query, job_config=job_config)
            results = query_job.result()
            data = [row['url'] for row in results]
            logging.info("Extracted youtube video Id's from bigquery")
            # extract video id
            video_id = extracting_video_ids_from_urls(data[0])
            # Generate embeddings for transcript
            video_data = embedding_generation(video_id)
            page_number = 0
            data = insert_video_embeddings(video_data, filename, year, page_number, folder_value, file_type)
            logging.info("data inserted in the vector database")
            query = """
                    UPDATE `{table_id}`
                    SET training = @training_value
                    WHERE file_name = @filename_value AND folder_name = @folder_value
                    """.format(table_id=table_id)

            job_config = bigquery.QueryJobConfig(
                query_parameters=[
                    bigquery.ScalarQueryParameter("training_value", "INT64", 1),
                    bigquery.ScalarQueryParameter("filename_value", "STRING", filename),
                    bigquery.ScalarQueryParameter("folder_value", "STRING", folder_value),
                ]
            )

            query_job = bigquery_client.query(query, job_config=job_config)
            query_job.result()
            logging.info("data updated in bigquery")
            return {"message": "successfully trained"}
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return {"message": "error during training"}