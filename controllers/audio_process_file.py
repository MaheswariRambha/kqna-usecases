import os
from google.cloud.speech_v2.types import cloud_speech


def process_audio_segment(client, segment_content):
    project_id = os.environ['PROJECT_ID']
    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=["en-US"],
        model="chirp",
    )

    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/{project_id}/locations/us-central1/recognizers/_",
        config=config,
        content=segment_content,
    )

    # Transcribes the audio segment into text
    response = client.recognize(request=request)
    print("response is aaa", response)
    transcriptions = []
    for result in response.results:
        transcriptions.append(result.alternatives[0].transcript)

    return transcriptions
