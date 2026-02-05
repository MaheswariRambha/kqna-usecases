import base64
import logging
from fastapi import HTTPException
from vertexai.language_models import TextEmbeddingModel
from vertexai.preview.generative_models import GenerativeModel
from collections import defaultdict
from google.cloud import texttospeech
import os
from dotenv import load_dotenv

from controllers.qdrant_vector_db_file import similar_search_in_all_files, similar_search_with_year, \
    similar_search_with_filetype, similar_search_with_file_year

# Configure logging
logging.basicConfig(level=logging.INFO)

# Load environment variables
load_dotenv()

def textToSpeechFun(input_data):
    try:
        client = texttospeech.TextToSpeechClient()

        # Configure the input text
        input_text = texttospeech.SynthesisInput(text=input_data["text"])

        # Configure the voice and audio output
        voice = texttospeech.VoiceSelectionParams(
            language_code="en-US",
            name="en-US-Studio-O",
        )
        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.LINEAR16,
            speaking_rate=1
        )
        response = client.synthesize_speech(
                request={"input": input_text, "voice": voice, "audio_config": audio_config}
            )

            # Encode audio data in Base64
        audio_base64 = base64.b64encode(response.audio_content).decode("utf-8")
        return audio_base64
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def predict_answer_from_the_model(content):
    try:
        model = GenerativeModel("gemini-1.0-pro-001")
        responses = model.generate_content(
            content,
            generation_config={
                "max_output_tokens": 1024,
                "temperature": 0,
                "top_p": 1
            },
            stream=False,
        )
        logging.info("Model generated the response")
        return responses.text
    except Exception as e:
        logging.error(f"Error occurred during response generation: {e}")
        return "Error in response generation"


def generate_embeddings_for_question(question):
    try:
        embedding_model = TextEmbeddingModel.from_pretrained("textembedding-gecko@001")
        embedding = embedding_model.get_embeddings([question])[0].values
        return {"embeddings": embedding, "question": question}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def organize_data(input_list):
    output_dict = defaultdict(list)

    for item in input_list:
        if item['page_number'] != 0:
            output_dict[item['file_name']].append(item['page_number'])

    output_list = [{'file_name': key, 'page_number': value if len(value) > 1 else value[0]} for key, value in
                   output_dict.items()]

    return output_list


def similar_search(question, year, folder, model):
    embeddings = generate_embeddings_for_question(question)

    if year == "year" and model == "type":
        return similar_search_in_all_files(folder, embeddings)
    elif year != "year" and model == "type":
        return similar_search_with_year(folder, year, embeddings)
    elif year == "year" and model != "type":
        return similar_search_with_filetype(folder, model, embeddings)
    elif year != "year" and model != "type":
        return similar_search_with_file_year(folder, model, year, embeddings)


def process_similar_data(final_search_result, main_blob, question):
    try:
        reference_video_links = []
        reference_file_names = []
        audio_reference = []
        combined_chunk = ""

        for i in final_search_result:
            combined_chunk += i['payload']['chunk']
            reference_file_names.append(
                {"file_name": i['payload']['file_name'], "page_number": i['payload']['page_number']})
            reference_video_links.append(i['payload']['video_link'])

            try:
                if i['payload']['file_name'].endswith(".mp3") or i['payload']['file_name'].endswith(".wav"):
                    entry = {"fileName": i['payload']['file_name'], "link": main_blob + i['payload']["file_name"],
                             "start_time": i['payload']['start_time'], "end_time": i['payload']['end_time']}
                    if entry not in audio_reference:
                        audio_reference.append(entry)
                        logging.info("Audio reference added successfully: %s", entry)

            except Exception as e:
                logging.error("Error processing audio reference: %s", str(e))

            try:
                if i['payload']['file_name'].endswith(".mp4"):
                    entry = main_blob + i['payload']["file_name"] + "#t=" + i['payload']['start_time']
                    if entry not in reference_video_links:
                        reference_video_links.append(entry)
                        logging.info("Video reference added successfully: %s", entry)

            except Exception as e:
                logging.error("Error processing video reference: %s", str(e))

        files_pages = organize_data(reference_file_names)
        blob_url = []

        for i in files_pages:
            name = main_blob + i["file_name"]
            blob_url.append({"fileName": i["file_name"], "link": name, "page_number": i["page_number"]})

        links = list(set(reference_video_links))
        main_links = list(filter(lambda x: x != 0, links))
        prompt = f'''Question to Answer: {question}\n\n Context from uploaded documents:\n{combined_chunk}\n\nAlways maintain a friendly tone in your responses and focus on delivering clear, concise, and relevant information.'''
        main_answer = predict_answer_from_the_model(prompt)
        audio64 =textToSpeechFun({'text':main_answer})
        return {"solution": main_answer, "references": blob_url, "video_links": main_links,
                "audio_reference": audio_reference,"speech":audio64}

    except Exception as e:
        logging.error("An error occurred during processing: %s", str(e))
        return {"error": "An error occurred during processing"}


def Main_questionEmbedding(question, year, folder, model):
    main_blob = os.environ.get("MAIN_BLOB_URL")
    if not main_blob:
        logging.error("MAIN_BLOB_URL environment variable is not set.")
        return {"error": "Internal server error"}

    main_blob = main_blob + f"{folder}/"

    try:
        search_result = similar_search(question, year, folder, model)
        if "result" in search_result:
            main_answer = process_similar_data(search_result["result"], main_blob, question)
            return main_answer
        else:
            logging.error("Similar search result is missing 'result' key.")
            return {"error": "Internal server error"}

    except Exception as e:
        logging.error("An error occurred in Main_questionEmbedding: %s", str(e))
        return {"error": "Internal server error"}


