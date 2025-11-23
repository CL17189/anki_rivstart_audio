#!/bin/bash
mkdir -p /extracted_deck
unzip Rivstart_B2C1_ordkort.apkg -d /extracted_deck

python3 audio.py 
python3 check.py
python3 pack.py