#!/usr/bin/env python3
"""
Fetch YouTube video transcript and save to file.
Usage: python fetch_transcript.py <video_id_or_url> [output_path]
"""

import sys
import re

def extract_video_id(url_or_id: str) -> str:
    """Extract video ID from YouTube URL or return as-is if already an ID."""
    # youtube.com/watch?v=VIDEO_ID
    match = re.search(r'[?&]v=([a-zA-Z0-9_-]{11})', url_or_id)
    if match:
        return match.group(1)
    
    # youtu.be/VIDEO_ID
    match = re.search(r'youtu\.be/([a-zA-Z0-9_-]{11})', url_or_id)
    if match:
        return match.group(1)
    
    # Already a video ID
    if re.match(r'^[a-zA-Z0-9_-]{11}$', url_or_id):
        return url_or_id
    
    raise ValueError(f"Could not extract video ID from: {url_or_id}")

def fetch_transcript(video_id: str, output_path: str = '/tmp/yt_transcript.txt') -> str:
    """Fetch transcript and save to file."""
    from youtube_transcript_api import YouTubeTranscriptApi
    
    ytt_api = YouTubeTranscriptApi()
    transcript = ytt_api.fetch(video_id)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in transcript:
            f.write(item.text + ' ')
    
    return output_path

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python fetch_transcript.py <video_id_or_url> [output_path]")
        sys.exit(1)
    
    video_id = extract_video_id(sys.argv[1])
    output_path = sys.argv[2] if len(sys.argv) > 2 else '/tmp/yt_transcript.txt'
    
    print(f"Video ID: {video_id}")
    result = fetch_transcript(video_id, output_path)
    print(f"Transcript saved to: {result}")
