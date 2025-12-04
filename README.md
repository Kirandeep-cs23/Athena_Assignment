# Athena_Assignment
Athena_Assignment_AI/ML

# AI-Assisted Reading Support System

This project is a simple prototype of an assistive reading tool designed for learners with dyslexia.  
The idea is to build an interactive system that listens to the learner’s reading, tracks attention, adapts the difficulty, and gives supportive feedback.

The code in this repository includes the core logic of the system in a modular form.  
Each module represents one major part of the final tool:

### 1. Speech Analysis (Listen Module)
Checks the learner’s spoken text against the expected script and reports:
- number of words read
- mispronunciations
- skipped words

This is a simplified version of what ASR models like Whisper or Google Speech API would do.

### 2. Attention Tracking (Observe Module)
Simulates attention scoring based on factors such as focus and fatigue.  
In a full version, this would be connected to a webcam and MediaPipe/OpenCV.

### 3. Dynamic Difficulty Engine (Adapt Module)
Suggests whether the next reading passage should be easier, harder, or remain the same.  
It considers:
- mistakes
- skipped words
- attention
- fatigue

### 4. Multisensory Assist (Assist Module)
Provides supportive hints, such as:
- pronunciation suggestions  
- highlighting help  
- short breaks for low focus  

### 5. Mentor Persona
Acts like a friendly coach and gives:
- encouraging feedback  
- simple progress comments  
- suggestions based on the learner’s performance  

### How to Run
```bash
python ai_reading_assistant.py
