import os
import uvicorn
import logging
from typing import List
import concurrent.futures
from pydantic import BaseModel
from dotenv import load_dotenv
from fastapi.responses import FileResponse
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from google.cloud.speech_v2 import SpeechClient
from fastapi.middleware.cors import CORSMiddleware
from google.api_core.client_options import ClientOptions
from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile, requests
from pydantic import BaseModel
from google.cloud import texttospeech
import io
import base64
# from controllers.chat_file import predict_answer_from_the_model
    # extract_year_and_model, Main_questionEmbedding
from controllers.delete_file import delete_file_blob
from controllers.training_file import training_main_files
from controllers.audio_process_file import process_audio_segment
from controllers.upload_files import upload_file_data
from controllers.upload_youtube_video import upload_to_bigquery
from controllers.delete_file import delete_folder_gcs_bucket
# from controllers.Main_chatfile import extract_year_and_model, Main_questionEmbedding, main_question_embedding
from controllers.main_chat_file import  Main_questionEmbedding 
# from controllers.main_chat_file import extract_year_and_model,main_question_embedding
# from controllers.upload_audio_file import upload_audio_data

from controllers.create_folder import creating_folder
from controllers.delete_file import delete_file_blob
from controllers.delete_folders import delete_files_and_folders
from controllers.list_of_files_in_folder import list_of_the_files_in_folder
from controllers.list_of_folders import list_of_the_folders
from controllers.main_chat_file import Main_questionEmbedding
from controllers.training_file import training_main_files
from controllers.upload_files import upload_file_data
from controllers.upload_youtube_video import upload_youtube_videos
from controllers.audio_process_file import process_audio_segment

load_dotenv()
app = FastAPI()

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"serverKey.json"
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
app.mount("/assets", StaticFiles(directory="dist/assets"), name="assets")


class Create_Folder(BaseModel):
    folder_name: str


class Folder(BaseModel):
    folder_name: str


class UrlsInput(BaseModel):
    urls: List[str]
    year: str
    date: str
    folder: str


class FileItem(BaseModel):
    fileName: str
    status: int
    key: int
    year: int
    file_type: str


class List_of_Files(BaseModel):
    files: list[FileItem]
    folder: str


class UrlInput(BaseModel):
    files: List[str]
    folder: str


class Delete_Folder(BaseModel):
    folder: str


class RequestPayload(BaseModel):
    folder: str
    year: str
    model: str
    question: str


class UrlsInput(BaseModel):
    urls: List[str]
    year: str
    date: str
    folder: str


class FileContent(BaseModel):
    content: str


class Create_Folder(BaseModel):
    folder_name: str


class Folder(BaseModel):
    folder_name: str


class Delete_Folder(BaseModel):
    folder: str

class TextInput(BaseModel):
    text: str


# Creates new folder to upload files into it.
@app.post("/api/create_folder")
async def create_folder(user_name: Create_Folder):
    try:
        folder_name = user_name.folder_name
        result = creating_folder(folder_name)
        return result
    except Exception as e:
        return e


# Returns list of folders from the database(BigQuery database)
@app.get("/api/list_folders")
async def list_of_folders():
    try:
        result = list_of_the_folders()
        return result
    except Exception as e:
        return e


# Returns list of files in a folder by passing the folder_name. 11111111
@app.post("/api/list_files_in_folder")
async def list_files_folder(folder: Folder):
    try:
        folder_name = folder.folder_name
        result = list_of_the_files_in_folder(folder_name)
        return result
    except Exception as e:
        return e


# To upload pdf files, images into GCS.
@app.post("/api/upload_file")
async def upload_files(files: list[UploadFile], year: str = Form(...), date: str = Form(...),
                       folder_name: str = Form(...)):
    try:
        with concurrent.futures.ThreadPoolExecutor() as executor:
            text = list(
                executor.map(upload_file_data, files, [year] * len(files), [date] * len(files),
                             [folder_name] * len(files)))
        return {"message": "File uploaded successfully"}
    except Exception as e:
        return e


# To Upload Youtube Video link.
@app.post("/api/upload_video")
async def upload_video(data: UrlsInput):
    try:
        video_urls = data.urls
        year = data.year
        date = data.date
        folder_value = data.folder

        result = upload_youtube_videos(video_urls, year, date, folder_value)
        return result
    except Exception as e:
        print(e)
        return {"status_code": 421, "message": "The provided video link does not contain transcript"}


# Extracts the content from the pdfs, images, and videos and then generates and stores embeddings in Database.
@app.post("/api/training")
async def text_extraction(data: List_of_Files):
    # print("Given Folder_name in training API ----------------->", data.folder)
    file_names = []
    for file in data.files:
        file_names.append({"file_names": file.fileName, "year": file.year, "file_type": file.file_type})
    # print("List of the file_names in training API ------------> ", file_names)

    try:
        with concurrent.futures.ThreadPoolExecutor() as executor:
            file_names = list(executor.map(training_main_files, file_names, [data.folder] * len(file_names)))
            return {"message": "training completed successfully "}
    except Exception as e:
        print(e)
        return {"message": "training failed"}


# Deletes the particular file in certain folder by passing file_name.
@app.post("/api/delete_files")
async def delete_files_endpoint(input_file_names: UrlInput):
    file_names = input_file_names.files
    folder = input_file_names.folder
    with concurrent.futures.ThreadPoolExecutor() as executor:
        text = list(executor.map(delete_file_blob, file_names, [folder] * len(file_names)))
    return text[0]


# Deletes Folder and its files in the Database & Embeddings in the Qdrant Database.
@app.post("/api/delete_folder")
async def delete_folder(delete_folder_name: Delete_Folder):
    folder = delete_folder_name.folder
    table_id = os.environ["TABLE_ID"]
    project_id = os.environ["PROJECT_ID"]
    bucket_name = os.environ["BUCKET_NAME"]
    folder_directory = os.environ["FOLDER_NAME"]
    trained_folder_directory = os.environ["TRAIN_FOLDER"]
    output_path_audio = os.environ["OUTPUT_PATH_AUDIO"]

    result = delete_files_and_folders(folder, table_id, project_id, bucket_name, folder_directory,
                                      trained_folder_directory, output_path_audio)
    return result


@app.post("/api/question-embeddings")
async def question_embeddings(payload: RequestPayload):
    try:
        question = payload.question
        year = payload.year
        folder = payload.folder
        model = payload.model
        return Main_questionEmbedding(question, year, folder, model)
    except Exception as e:
        # Log the exception
        logging.error(f"An error occurred: {str(e)}")


@app.post("/api/question")
async def speech_to_text(file: UploadFile = File(...)):
    # Instantiates a client
    client = SpeechClient(
        client_options=ClientOptions(
            api_endpoint="us-central1-speech.googleapis.com",
        )
    )

    content = await file.read()

    chunk_transcriptions = process_audio_segment(client, content)
    print(chunk_transcriptions,":::")
    audio = await synthesize_text({"text":chunk_transcriptions[0]},True)
    # print(audio)
    print("chunk_transcriptions is aaa", chunk_transcriptions)
    return JSONResponse(content={"transcriptions": chunk_transcriptions,"audio":audio['audio_base64']})


@app.post("/api/text_to_speech")
async def synthesize_text(input_data: TextInput,isDist=False):
    if isDist:
        print(input_data["text"])
        # Initialize the Text-to-Speech client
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
    else :
        
        # Initialize the Text-to-Speech client
        client = texttospeech.TextToSpeechClient()

        # Configure the input text
        input_text = texttospeech.SynthesisInput(text=input_data.text)

        # Configure the voice and audio output
        voice = texttospeech.VoiceSelectionParams(
            language_code="en-US",
            name="en-US-Studio-O",
        )
        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.LINEAR16,
            speaking_rate=1
        )
    try:
        # Synthesize speech
        response = client.synthesize_speech(
            request={"input": input_text, "voice": voice, "audio_config": audio_config}
        )

        # Encode audio data in Base64
        audio_base64 = base64.b64encode(response.audio_content).decode("utf-8")

        # Return the Base64 encoded audio data
        return {"audio_base64": audio_base64}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/{path:path}")
async def get_index(request: Request, path: str):
    return FileResponse("dist/index.html")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
