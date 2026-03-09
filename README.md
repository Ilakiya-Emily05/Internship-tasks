# Speech Confidence Analyzer v2.0

## Overview
Speech Confidence Analyzer v2.0 is an enhanced system designed to evaluate a speaker’s confidence level from an audio recording. The system ingests an audio file, performs speech transcription, extracts multiple acoustic and linguistic features, and generates both segment-level and overall confidence scores.

This version introduces expanded feature extraction, cloud storage via AWS S3, and structured report generation, making it suitable for communication training, interview preparation, and speech analytics platforms.

The service is built as a modular FastAPI microservice with a clean AIML + cloud pipeline.

---

## Key Features
- **Speech-to-text transcription** using OpenAI Whisper  
- **Expanded acoustic & linguistic feature extraction**:
  - Pitch stability
  - Energy / loudness
  - Pause frequency
  - Speech rate (WPM)
  - Filler words (uh, um, like)
  - Intonation variation
  - Volume consistency
  - Clarity
  - Emotion/Sentiment  
- **Segment-level and overall confidence scoring**
- **REST API interface** using FastAPI
- **Cloud storage integration** with AWS S3 (versioned by user/session)
- **Structured output** in JSON, CSV, or PDF
- **Optional GPU acceleration** (CUDA) for faster transcription

---

## System Architecture
Audio Input → Preprocessing → Whisper Transcription → Feature Extraction → Confidence Scoring → Report Generation → AWS S3 Storage → Dashboard / Export

- Modular design allows each component to be improved or swapped independently.  
- S3 stores both raw JSON data and generated reports, organized by user/session.  

---

## Feature Parameters Used (v2)

| Feature | Description |
|---------|-------------|
| **Pitch Stability** | Average pitch across audio; stable pitch indicates confidence |
| **Energy / Loudness** | Vocal intensity; higher energy indicates assertive delivery |
| **Pause Frequency** | Number of silent segments; frequent pauses may indicate hesitation |
| **Speech Rate** | Words per minute; measures flow and pacing |
| **Filler Words** | Frequency of "um", "uh", "like"; signals uncertainty |
| **Intonation Variation** | Tracks pitch modulation to detect monotone or expressive speech |
| **Volume Consistency** | Measures steady vocal projection |
| **Clarity** | Assesses enunciation and speech clarity |
| **Emotion / Sentiment** | Detects nervousness, stress, or confident emotional cues |

---

## Confidence Scoring
- Segment-level scoring is aggregated into an **overall confidence score (0-100)**.  
- Rule-based heuristics are used in v2 but can be replaced with a machine learning model later.

**Example Output:**
```json
{
  "transcript": "Hi, this is a short test for recording speech confidence analyzer",
  "features": {
    "pitch": 23.5,
    "energy": 0.12,
    "pauses": 15,
    "speech_rate": 105,
    "filler_words": 2,
    "intonation_variation": 0.22,
    "volume_consistency": 0.87,
    "clarity": 0.91,
    "emotion_score": 0.65
  },
  "confidence_score": 40
}

API Endpoint
POST /analyze
Upload an audio file (wav or mp3) and receive a confidence analysis.

Processing Workflow:
User uploads an audio file
Preprocessing (trim silence, normalize, reduce noise)
Speech is transcribed using Whisper
Features are extracted
Confidence score is calculated
Results returned as JSON and optionally uploaded to AWS S3
Interactive API docs: http://localhost:8000/docs

GPU Acceleration
Whisper transcription can optionally run on GPU (CUDA) if available.
Reduces latency for transcription and enables scaling to real-time audio processing.

Repository Structure

speech-confidence-analyzer-v2/
│
├─ app/
│   ├─ main.py                # FastAPI entrypoint
│   ├─ pipeline.py            # Orchestrates preprocessing → features → scoring
│   ├─ features.py            # Feature extraction functions
│   ├─ transcriber.py         # Whisper transcription
│   ├─ scoring.py             # Confidence scoring logic
│   ├─ s3_upload.py           # Upload results to AWS S3
│   ├─ preprocessing.py       # Normalize, trim silence, segment audio
│   └─ utils.py               # Logging, file handling, timestamps
│
├─ sample_audio/              # Test audio files
│   └─ test_speech.wav
│
├─ reports/                   # Generated reports (PDF/JSON/CSV)
├─ requirements.txt           # Python dependencies
├─ .gitignore                 # Exclude .venv, temp files, large data
├─ README.md
└─ temp/                      # Temporary processing files (auto-clean)

Planned Feature Enhancements
Real-time audio streaming for live feedback
Gamified scoring and session history
Interactive dashboards to visualize confidence trends
Machine Learning scoring model for improved accuracy across diverse speakers
Multi-format report generation (PDF, CSV, JSON)

Version
v2.0
Expanded acoustic and linguistic feature analysis, AWS S3 integration, structured reports, and modular pipeline for scalable speech confidence analytics.