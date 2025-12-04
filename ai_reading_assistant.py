"""
AI-Powered Assistive Reading System for Dyslexic Learners
Core Prototype

This file implements a modular, testable skeleton of the system:
- Listen: Speech Analysis Module
- Observe: Attention & Engagement Module
- Adapt: Dynamic Difficulty Engine
- Assist: Multisensory Learning Layer
- Mentor Persona: Personalized Feedback Coach

Note: This is a prototype / simulation-focused implementation.
Actual integration with Whisper / MediaPipe / TTS can be plugged in
where indicated by TODO comments.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import random
import time


# ---------------------------------------------------------------------
# Data Models
# ---------------------------------------------------------------------

@dataclass
class ReadingSample:
    """Represents a short reading exercise."""
    text: str
    difficulty_level: int  # 1 (easy) - 5 (hard)
    target_words: List[str] = field(default_factory=list)


@dataclass
class ReadingMetrics:
    """Captures performance in a single reading attempt."""
    words_read: int
    mispronunciations: int
    skipped_words: int
    reading_time_seconds: float
    attention_score: float  # 0 to 1
    fatigue_score: float    # 0 to 1


@dataclass
class UserProfile:
    """Tracks a learner across sessions."""
    user_id: str
    preferred_persona: str = "friendly"
    history: List[ReadingMetrics] = field(default_factory=list)

    def add_session_metrics(self, metrics: ReadingMetrics) -> None:
        self.history.append(metrics)


# ---------------------------------------------------------------------
# 1. Listen: Speech Analysis Module
# ---------------------------------------------------------------------

class SpeechAnalysisModule:
    """
    Simulated speech analysis module.

    In a real system this would:
    - Use ASR (Whisper / Google Speech API) to convert audio to text
    - Compare with the expected script
    - Detect mispronunciations, skipped words, etc.
    """

    def analyze(self, expected_text: str, spoken_text: str) -> Dict[str, Any]:
        expected_words = expected_text.split()
        spoken_words = spoken_text.split()

        mispronunciations = 0
        skipped_words = 0

        # Very simple comparison: word-by-word mismatch
        min_len = min(len(expected_words), len(spoken_words))
        for i in range(min_len):
            if expected_words[i].lower() != spoken_words[i].lower():
                mispronunciations += 1

        if len(expected_words) > len(spoken_words):
            skipped_words = len(expected_words) - len(spoken_words)

        return {
            "words_read": len(spoken_words),
            "mispronunciations": mispronunciations,
            "skipped_words": skipped_words,
        }


# ---------------------------------------------------------------------
# 2. Observe: Attention & Engagement Module
# ---------------------------------------------------------------------

class AttentionModule:
    """
    Simulated attention tracking.

    In a real system this would:
    - Use webcam feed with MediaPipe / OpenCV
    - Track gaze, blink rate, head pose, etc.
    """

    def estimate_attention(self) -> Dict[str, float]:
        # For assignment/demo purposes, we simulate values.
        attention_score = round(random.uniform(0.4, 0.95), 2)
        fatigue_score = round(random.uniform(0.0, 0.6), 2)

        return {
            "attention_score": attention_score,
            "fatigue_score": fatigue_score,
        }


# ---------------------------------------------------------------------
# 3. Adapt: Dynamic Difficulty Engine
# ---------------------------------------------------------------------

class DifficultyEngine:
    """
    Adjusts the difficulty of content based on performance.

    Simple rule-based logic (could be extended with ML models):
    - If mispronunciations and skipped words are high → reduce difficulty
    - If performance is strong and attention stable → increase difficulty
    """

    def recommend_difficulty(
        self,
        last_difficulty: int,
        metrics: ReadingMetrics
    ) -> int:
        score = self._compute_performance_score(metrics)

        # Difficulty adjustment logic
        if score > 0.8 and metrics.attention_score > 0.5:
            new_level = min(5, last_difficulty + 1)
        elif score < 0.5:
            new_level = max(1, last_difficulty - 1)
        else:
            new_level = last_difficulty

        return new_level

    @staticmethod
    def _compute_performance_score(metrics: ReadingMetrics) -> float:
        # Higher is better
        if metrics.words_read == 0:
            return 0.0

        error_rate = (metrics.mispronunciations + metrics.skipped_words) / max(
            1, metrics.words_read
        )
        attention_bonus = metrics.attention_score * 0.2  # 0–0.2
        fatigue_penalty = metrics.fatigue_score * 0.2    # 0–0.2

        score = 1.0 - error_rate
        score = score + attention_bonus - fatigue_penalty
        return max(0.0, min(1.0, score))


# ---------------------------------------------------------------------
# 4. Assist: Multisensory Learning Layer
# ---------------------------------------------------------------------

class MultisensoryAssistModule:
    """
    Provides support such as:
    - TTS narration
    - Visual cues (highlighting, syllable segmentation)
    - Pronunciation hints

    Here we just log textual hints to keep it console-based.
    """

    def provide_support(self, sample: ReadingSample, metrics: ReadingMetrics) -> List[str]:
        hints = []

        # Example rule-based support:
        if metrics.mispronunciations > 0:
            hints.append(
                "Let's listen to the correct pronunciation together and repeat slowly."
            )

        if metrics.skipped_words > 0:
            hints.append(
                "We'll highlight each word to help you follow along without skipping."
            )

        if metrics.attention_score < 0.5:
            hints.append(
                "It seems harder to focus right now. Let's use a larger font and shorter sentences."
            )

        if not hints:
            hints.append("Great job! We'll keep the same support level for now.")

        return hints


# ---------------------------------------------------------------------
# 5. Mentor Persona: Personalized AI Coach
# ---------------------------------------------------------------------

class MentorPersona:
    """
    Generates motivational and corrective feedback based on performance.

    Personas could be:
    - 'friendly' (supportive, playful)
    - 'teacher' (structured, instructive)
    - 'calm' (soft, reassuring)
    """

    def __init__(self, persona_type: str = "friendly") -> None:
        self.persona_type = persona_type

    def generate_feedback(
        self,
        metrics: ReadingMetrics,
        previous_metrics: Optional[ReadingMetrics] = None
    ) -> str:
        # Basic progress insight: improvement in mispronunciations
        improvement_msg = ""
        if previous_metrics is not None:
            prev_errors = previous_metrics.mispronunciations + previous_metrics.skipped_words
            curr_errors = metrics.mispronunciations + metrics.skipped_words
            if prev_errors > 0:
                delta = prev_errors - curr_errors
                if delta > 0:
                    improvement_msg = f"You made {delta} fewer mistakes than last time – awesome progress! "

        focus_msg = ""
        if metrics.attention_score > 0.7:
            focus_msg = f"You stayed focused really well (attention score: {metrics.attention_score:.2f}). "
        elif metrics.attention_score < 0.4:
            focus_msg = (
                "I noticed it was harder to focus this time. That's okay – we can try a shorter activity or take a quick break. "
            )

        fatigue_msg = ""
        if metrics.fatigue_score > 0.5:
            fatigue_msg = "You might be feeling a bit tired. Let's keep this session short and positive. "

        base_msg = self._persona_prefix()
        detail_msg = (
            f"You read {metrics.words_read} words with "
            f"{metrics.mispronunciations} mispronunciations and "
            f"{metrics.skipped_words} skipped words. "
        )

        return base_msg + detail_msg + improvement_msg + focus_msg + fatigue_msg

    def _persona_prefix(self) -> str:
        if self.persona_type == "friendly":
            return "Hey, great effort! "
        if self.persona_type == "teacher":
            return "Good work on this reading task. "
        if self.persona_type == "calm":
            return "You did well, let's review gently. "
        return ""


# ---------------------------------------------------------------------
# Orchestration: Reading Session
# ---------------------------------------------------------------------

class ReadingSession:
    """Coordinates all modules for one reading attempt."""

    def __init__(
        self,
        user: UserProfile,
        speech_module: SpeechAnalysisModule,
        attention_module: AttentionModule,
        difficulty_engine: DifficultyEngine,
        assist_module: MultisensoryAssistModule,
        mentor: MentorPersona,
    ) -> None:
        self.user = user
        self.speech_module = speech_module
        self.attention_module = attention_module
        self.difficulty_engine = difficulty_engine
        self.assist_module = assist_module
        self.mentor = mentor

    def run_session(self, sample: ReadingSample, spoken_text: str) -> Dict[str, Any]:
        start_time = time.time()

        # 1. Analyze speech
        speech_stats = self.speech_module.analyze(sample.text, spoken_text)

        # 2. Estimate attention
        attn_stats = self.attention_module.estimate_attention()

        end_time = time.time()
        reading_time = end_time - start_time

        # 3. Combine into ReadingMetrics
        metrics = ReadingMetrics(
            words_read=speech_stats["words_read"],
            mispronunciations=speech_stats["mispronunciations"],
            skipped_words=speech_stats["skipped_words"],
            reading_time_seconds=reading_time,
            attention_score=attn_stats["attention_score"],
            fatigue_score=attn_stats["fatigue_score"],
        )
        self.user.add_session_metrics(metrics)

        # 4. Recommend next difficulty
        prev_difficulty = sample.difficulty_level
        new_difficulty = self.difficulty_engine.recommend_difficulty(
            prev_difficulty, metrics
        )

        # 5. Multisensory hints
        hints = self.assist_module.provide_support(sample, metrics)

        # 6. Mentor feedback
        previous_metrics = (
            self.user.history[-2] if len(self.user.history) >= 2 else None
        )
        feedback = self.mentor.generate_feedback(metrics, previous_metrics)

        return {
            "metrics": metrics,
            "next_difficulty": new_difficulty,
            "hints": hints,
            "feedback": feedback,
        }


# ---------------------------------------------------------------------
# Demo / Entry Point
# ---------------------------------------------------------------------

def demo() -> None:
    """Small demo simulating a reading session end-to-end."""

    # Create user profile
    user = UserProfile(user_id="learner_001", preferred_persona="friendly")

    # Initialize modules
    speech_module = SpeechAnalysisModule()
    attention_module = AttentionModule()
    difficulty_engine = DifficultyEngine()
    assist_module = MultisensoryAssistModule()
    mentor = MentorPersona(persona_type=user.preferred_persona)

    # Example reading sample
    sample = ReadingSample(
        text="The quick brown fox jumps over the lazy dog.",
        difficulty_level=2,
    )

    # Simulate learner's spoken text (with some mistakes)
    spoken_text = "The quick brown box jump over the dog"

    session = ReadingSession(
        user,
        speech_module,
        attention_module,
        difficulty_engine,
        assist_module,
        mentor,
    )

    result = session.run_session(sample, spoken_text)

    # Print results (for console demo)
    print("=== Reading Session Report ===")
    m = result["metrics"]
    print(f"Words read:          {m.words_read}")
    print(f"Mispronunciations:   {m.mispronunciations}")
    print(f"Skipped words:       {m.skipped_words}")
    print(f"Attention score:     {m.attention_score}")
    print(f"Fatigue score:       {m.fatigue_score}")
    print(f"Next difficulty lvl: {result['next_difficulty']}")
    print("\nHints:")
    for h in result["hints"]:
        print(f"- {h}")
    print("\nMentor feedback:")
    print(result["feedback"])


if __name__ == "__main__":
    demo()