import genanki
import csv
import os

DECK_NAME = 'B2_C1'
DECK_ID = 2059400110  # 可以随便选一个随机数
MODEL_ID = 1607392319

# 创建笔记模板
model = genanki.Model(
    MODEL_ID,
    'B2_C1 Model',
    fields=[
        {'name': 'Swedish'},
        {'name': 'Meaning'},
        {'name': 'Unit'},
    ],
    templates=[
        {
            'name': 'Card 1',
            'qfmt': '{{Swedish}}',      # 正面显示单词
            'afmt': '{{FrontSide}}<hr>{{Meaning}}<br>{{Unit}}',  # 背面显示释义和单元
        },
    ])

deck = genanki.Deck(
    DECK_ID,
    DECK_NAME
)

media_files = []

# 从 CSV 读取数据
with open('notes_summary.csv', newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        swedish = row['swedish_word']
        meaning = row['meaning']
        unit = row.get('unit', '')
        audio_filename = row.get('audio_filename', '')

        if audio_filename:
            swedish_field = f"{swedish} [sound:{audio_filename}]"
            media_files.append(os.path.join('extracted_deck', audio_filename))
        else:
            swedish_field = swedish

        note = genanki.Note(
            model=model,
            fields=[swedish_field, meaning, unit]
        )
        deck.add_note(note)

# 生成 .apkg 文件
genanki.Package(deck, media_files=media_files).write_to_file('B2_C1_new.apkg')

print("✅ 已生成 B2_C1_new.apkg")
