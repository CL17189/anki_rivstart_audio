import sqlite3
import csv
import re
import os

# ---------- 配置 ----------
DB_PATH = "extracted_deck/collection.anki21"  # 数据库路径
OUTPUT_CSV = "notes_summary.csv"              # 输出 CSV 文件名


# ---------- 连接数据库 ----------
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# 取所有列
cursor.execute("SELECT * FROM notes")
notes = cursor.fetchall()

# ---------- 解析笔记 ----------
rows = []
for note in notes:
    note_id = note[0]          # id
    unit_main = note[5].strip()  # 示例中的单元字段
    flds = note[6].split('\x1f')  # 分割 fields

    # 提取瑞典单词，去掉音频标签
    swedish_word = re.sub(r'\[sound:.*?\]', '', flds[0]).strip()
    # 英文/中文释义
    meaning = flds[1].strip() if len(flds) > 1 else ""
    # 小单元或额外信息
    unit_sub = flds[3].strip() if len(flds) > 3 else ""
    unit = f"{unit_main} / {unit_sub}" if unit_sub else unit_main

    # 音频文件名
    audio_filename_match = re.search(r'\[sound:(.*?)\]', flds[0])
    audio_filename = audio_filename_match.group(1) if audio_filename_match else ""

    rows.append([note_id, swedish_word, meaning, unit, audio_filename])

conn.close()

# ---------- 写入 CSV ----------
with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'swedish_word', 'meaning', 'unit', 'audio_filename'])
    writer.writerows(rows)

print(f"✅ 已生成 CSV：{OUTPUT_CSV}, 共 {len(rows)} 条记录")
