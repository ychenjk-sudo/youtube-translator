---
name: youtube-translator
description: Translate YouTube video subtitles to Chinese with structured summary. Use when receiving a YouTube video link and needing to extract subtitles and translate to Chinese. Triggers on YouTube URLs (youtube.com/watch, youtu.be).
---

# YouTube Translator

Translate YouTube videos to Chinese using `youtube-transcript-api` + sub-agent workflow.

## Workflow

1. Extract video ID from URL
2. **Fetch video metadata via yt-dlp** (title, upload_date, channel)
3. Fetch subtitles via `youtube-transcript-api`
4. Spawn sub-agent to translate (use `gemini` model), include metadata in prompt
5. Output formatted markdown
6. **Auto-push to GitHub**: After translation completes, push to `youtube-translations` repo and notify user

## Get Video Metadata

```python
import subprocess
import json

video_id = "VIDEO_ID_HERE"
result = subprocess.run(['yt-dlp', '--dump-json', '--no-download', f'https://www.youtube.com/watch?v={video_id}'], capture_output=True, text=True)
data = json.loads(result.stdout)
title = data.get('title')
upload_date = data.get('upload_date')  # Format: YYYYMMDD
channel = data.get('channel')
```

## GitHub Repository

- **Repo**: `ychenjk-sudo/youtube-translations`
- **URL**: https://github.com/ychenjk-sudo/youtube-translations
- **Local clone**: `/tmp/youtube-translations`
- **File naming**: `YYYY-MM-DD-<short-title>.md`

After sub-agent completes translation:
```bash
cd /tmp/youtube-translations
git pull
cp /tmp/yt_translation.md "YYYY-MM-DD-<title>.md"
git add . && git commit -m "Add: <视频标题> 翻译" && git push
```

## Quick Start

```python
from youtube_transcript_api import YouTubeTranscriptApi

# Extract video ID from URL (e.g., "dQw4w9WgXcQ" from youtube.com/watch?v=dQw4w9WgXcQ)
video_id = "VIDEO_ID_HERE"

# Fetch transcript
ytt_api = YouTubeTranscriptApi()
transcript = ytt_api.fetch(video_id)

# Save to temp file
with open('/tmp/yt_transcript.txt', 'w') as f:
    for item in transcript:
        f.write(item.text + ' ')
```

## Sub-agent Task Prompt

Use `sessions_spawn` with this task template:

```
读取 /tmp/yt_transcript.txt，按以下格式输出翻译：

# YouTube 视频翻译：{title}

## 视频元信息
- **视频ID**: {video_id}
- **视频链接**: https://www.youtube.com/watch?v={video_id}
- **发布时间**: {upload_date} (格式: YYYY-MM-DD)
- **频道**: {channel}
- **主题**: [根据内容填写]

---

## 核心观点
### 1. [观点标题]
[简明扼要的总结，100-200字]
...（列出8-12个核心观点）

---

## 完整中文翻译
### [章节标题]
[翻译正文，保留口语化风格，按内容自然分段]

---

**翻译说明**：
- 翻译基于视频英文字幕逐字稿
- 部分术语采用保留英文或音译的方式
- 演讲中的幽默和口语化表达已尽量转化为自然的中文表达
```

## Output Format Reference

See [references/output-template.md](references/output-template.md) for the full output template.

## Tips

- Use `gemini` model for translation sub-agent (better quality)
- Set `runTimeoutSeconds: 600` for long videos
- Video ID extraction: `youtube.com/watch?v=VIDEO_ID` or `youtu.be/VIDEO_ID`
