## 问题描述
瑞典语学习书籍rivstart系列是一套很有帮助的书，但是它的单词表没有配给音频，甚至B2-C1等级的课本都没有配套单词表。因此开发一套类似于百词斩等市面上大多数单词助记系统很有必要。我们试图利用anki这款卡片软件，但是其提供的共享牌组里没有发音。同时正如“猴子拆麻雀巢”的故事那样，尝试直接向封装好的牌组直接灌入音频文件会导致读取错误。因此本项目将制作自动化脚本来完成一套带发音、同时又不损坏原卡片功能的牌组。   

## 项目说明
如果你不想自己个性化制作卡片，那么请直接下载[B2C1新牌组](B2C1_new.apkg),该牌组基于[公共牌组](Rivstart_B2C1_ordkort.apkg)和Edge提供的瑞典语女性自然音；反之，请往下读

## 项目运行

### Python 环境
- Python 3.12

### 依赖安装
```bash
pip install -r requirements.txt
```


### 运行项目
```bash
#确保在当前项目下
chmod +x ./run_this
./run_this
```



## Problem Description
The Rivstart series of Swedish language learning textbooks is a very helpful set of materials, but its vocabulary lists lack audio accompaniment. Even the B2-C1 level textbooks don't have corresponding vocabulary lists. Therefore, it is necessary to develop a vocabulary learning system similar to popular apps like Baicizhan. We attempted to use Anki, a flashcard software, but the shared decks available lack pronunciation. This project will create automated scripts to produce a deck with audio pronunciation while preserving the original card functionality.

## Project Overview
If you don't want to customize your cards, simply download the [B2C1 New Deck](B2C1_new.apkg). This deck is based on the [public deck](Rivstart_B2C1_ordkort.apkg) and Swedish female natural voice provided by Edge TTS. Otherwise, continue reading below.

## Project Setup

### Python Environment
- Python 3.12

### Dependencies Installation
```bash
pip install -r requirements.txt
```

### Running the Project
```bash
# Make sure you're in the project directory
chmod +x ./run_this
./run_this
```