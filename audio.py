import os
import json
import sqlite3
import asyncio
import edge_tts
from tqdm import tqdm
import shutil
import zipfile

DECK_DIR = "extracted_deck"
DB_PATH = os.path.join(DECK_DIR, "collection.anki21")
MEDIA_JSON_PATH = os.path.join(DECK_DIR, "media")

VOICE = "sv-SE-SofieNeural"  # 瑞典语女性自然音

async def tts_generate(text, filename):
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(filename)

def main():
    # Load DB
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, flds FROM notes")
    notes = cursor.fetchall()

    # Load existing media map if exists
    if os.path.exists(MEDIA_JSON_PATH):
        with open(MEDIA_JSON_PATH, "r") as f:
            media_map = json.load(f)
    else:
        media_map = {}

    existing_media_index = set(int(k) for k in media_map.keys()) if media_map else set()
    next_index = max(existing_media_index) + 1 if existing_media_index else 0

    loop = asyncio.get_event_loop()

    for note_id, flds in tqdm(notes, desc="Processing notes"):
        fields = flds.split('\x1f')
        swedish_word = fields[0].strip()

        audio_filename = f"{note_id}.mp3"
        audio_path = os.path.join(DECK_DIR, audio_filename)

        if not os.path.exists(audio_path):
            loop.run_until_complete(tts_generate(swedish_word, audio_path))


        next_index += 1

    conn.commit()
    conn.close()



if __name__ == "__main__":
    main()
