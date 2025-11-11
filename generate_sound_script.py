# Install dependencies
# pip install openai soundfile

from openai import OpenAI
import soundfile as sf

client = OpenAI()

text = "We use React to build the user interface. It helps to make the website fast and interactive." \
       " We use Python and the Flask web framework for the backend  for our business logic, calling " \
       "the Open AI API and to perform database logic." \
       " For the database we use MySql which we run inside a Docker container." \
       "Docker is also used to package the front and backend of the application so that we can run it anywhere easily." \
       " For our showcase today we are hosting the application in GCP."

response = client.audio.speech.create(
    model="gpt-4o-mini-tts",
    voice="verse",  # other voices: verse, coral, alloy, etc.
    input=text
)

# Save to MP3
with open("slide1.mp3", "wb") as f:
    f.write(response.read())
print("✅ Audio saved as slide1.mp3")
