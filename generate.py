import os
from elevenlabs import ElevenLabs

VOICE_ID = "onwK4e9ZLuTAKqWW03F9"  # Daniel — British formal broadcast voice
API_KEY = os.environ["ELEVENLABS_API_KEY"]

sounds = [
    ("session_start_1",    "Good morning. All systems are online and ready, sir."),
    ("session_start_2",    "Welcome back. I've prepared everything for you."),
    ("session_start_3",    "Good to have you back, Mr. Stark. All systems are primed and ready."),
    ("session_start_4",    "Systems fully operational, sir. Ready when you are."),
    ("task_acknowledge_1", "On it, sir."),
    ("task_acknowledge_2", "Right away."),
    ("task_acknowledge_3", "Understood. Processing now."),
    ("task_acknowledge_4", "Of course, Mr. Stark."),
    ("task_acknowledge_5", "Certainly, sir. Leave it to me."),
    ("task_acknowledge_6", "As you wish, Mr. Stark."),
    ("task_acknowledge_7", "I'll handle it immediately, sir."),
    ("task_complete_1",    "Task completed successfully, sir."),
    ("task_complete_2",    "All done. Shall I prepare anything else?"),
    ("task_complete_3",    "Mission accomplished."),
    ("task_complete_4",    "Done, Mr. Stark. Shall I prepare anything else?"),
    ("task_complete_5",    "It's been taken care of, sir."),
    ("task_complete_6",    "Completed without incident, Mr. Stark."),
    ("task_error_1",       "I'm afraid we have a problem, sir."),
    ("task_error_2",       "An error has occurred. Your attention is required."),
    ("task_error_3",       "Mr. Stark, I'm afraid there's been a complication."),
    ("task_error_4",       "Something has gone wrong, sir. I recommend a thorough review."),
    ("input_required_1",   "Sir, your input is required to proceed."),
    ("input_required_2",   "I'll need a decision from you before I can continue."),
    ("input_required_3",   "Mr. Stark, a moment of your attention, please."),
    ("input_required_4",   "Your guidance is needed before I can proceed, sir."),
    ("resource_limit_1",   "We are approaching resource limits, sir. You may want to take note."),
    ("resource_limit_2",   "Mr. Stark, we are running thin on resources. I thought you should know."),
    ("user_spam_1",        "Might I suggest a brief pause, sir? You've been quite active."),
    ("user_spam_2",        "With respect, Mr. Stark, perhaps a brief moment of rest would be advisable."),
]

voice_settings = {
    "stability": 0.65,
    "similarity_boost": 0.80,
    "style": 0.15,
    "speed": 0.95,
}

client = ElevenLabs(api_key=API_KEY)

os.makedirs("sounds", exist_ok=True)

for filename, text in sounds:
    print(f"Generating {filename}.mp3 ...", end=" ", flush=True)
    audio = client.text_to_speech.convert(
        voice_id=VOICE_ID,
        text=text,
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128",
        voice_settings=voice_settings,
    )
    with open(f"sounds/{filename}.mp3", "wb") as f:
        for chunk in audio:
            f.write(chunk)
    print(f"done")

print(f"\nAll {len(sounds)} files generated in sounds/")
