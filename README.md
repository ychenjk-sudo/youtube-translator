# YouTube Translator Skill

OpenClaw skill for translating YouTube video subtitles to Chinese.

## Features

- 🎬 Extract subtitles from YouTube videos automatically
- 🌐 Translate to Chinese with structured summary
- 📝 Output includes: video metadata, key insights, full translation

## Requirements

- OpenClaw with a configured model (Claude, GPT, Gemini, GLM, etc.)
- Python 3.x with `youtube-transcript-api` package

```bash
pip install youtube-transcript-api
```

## Usage

1. Copy this skill to your OpenClaw skills directory
2. Send a YouTube link to your OpenClaw agent
3. The agent will automatically extract subtitles and translate

**Example:**
```
User: https://www.youtube.com/watch?v=VIDEO_ID
Agent: [Extracts subtitles → Translates → Returns formatted markdown]
```

## Output Format

```markdown
# YouTube 视频翻译：[标题]

## 视频元信息
- 演讲者、视频ID、链接、主题

## 核心观点
- 8-12 key insights (100-200 words each)

## 完整中文翻译
- Full translation organized by sections
```

## Configuration

**No additional API keys required!** 

The skill uses:
- `youtube-transcript-api` (free, no key needed) for subtitle extraction
- Your existing OpenClaw model for translation via `sessions_spawn`

### Recommended Models

| Video Length | Recommended Model |
|-------------|-------------------|
| Short (<30KB subtitles) | GLM, GPT-4 |
| Long (>30KB subtitles) | Gemini (1M context) |

## How It Works

```
YouTube URL → youtube-transcript-api → Sub-agent Translation → Formatted Output
```

1. Extract video ID from URL
2. Fetch subtitles using `youtube-transcript-api`
3. Spawn sub-agent to translate (cheaper model like GLM)
4. Return formatted markdown with summary + full translation

## License

MIT
