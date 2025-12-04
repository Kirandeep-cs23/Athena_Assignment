from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import random
import time

@dataclass
class ReadingSample:
    text: str
    difficulty_level: int
    target_words: List[str] = field(default_factory=list)

@dataclass
class ReadingMetrics:
    words_read: int
    mispronunciations: int
    skipped_words: int
    reading_time_seconds: float
    attention_score: float
    fatigue_score: float

@dataclass
class UserProfile:
    user_id: str
    preferred_persona: str = "friendly"
    history: List[ReadingMetrics] = field(default_factory=list)

    def add_session_metrics(self, metrics: ReadingMetrics) -> None:
        self.history.append(metrics)

class SpeechAnalysisModule:
    def analyze(self, expected_text: str, spoken_text: str) -> Dict[str, Any]:
        expected_words = expected_text.split()
        spoken_words = spoken_text.split()
        mispronunciations = 0
        skipped_words = 0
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

class AttentionModule:
    def estimate_attention(self) -> Dict[str, float]:
        attention_score = round(random.uniform(0.4, 0.95), 2)
        fatigue_score = round(random.uniform(0.0, 0.6), 2)
        return {
            "attention_score": attention_score,
            "fatigue_score": fatigue_score,
        }

class DifficultyEngine:
    def recommend_difficulty(self, last_difficulty: int, metrics: ReadingMetrics) -> int:
        score = self._compute_performance_score(metrics)
        if score > 0.8 and metrics.attention_score > 0.5:
            return min(5, last_difficulty + 1)
        elif score < 0.5:
            return max(1, last_difficulty - 1)
        return last_difficulty

    @staticmethod
    def _compute_performance_score(metrics: ReadingMetrics) -> float:
        if metrics.words_read == 0:
            return 0.0
        error_rate = (metrics.mispronunciations + metrics.skipped_words) / max(1, metrics.words_read)
        attention_bonus = metrics.attention_score * 0.2
        fatigue_penalty = metrics.fatigue_score * 0.2
        score = 1.0 - error_rate + attention_bonus - fatigue_penalty
        return max(0.0, min(1.0, score))

class MultisensoryAssistModule:
    def provide_support(self, sample: ReadingSample, metrics: ReadingMetrics) -> List[str]:
        hints = []
        if metrics.mispronunciations > 0:
            hints.append("Let's practice the correct pronunciation together.")
        if metrics.skipped_words > 0:
            hints.append("We'll highlight each word to help you follow along.")
        if metrics.attention_score < 0.5:
            hints.append("It looks like focusing is tough right now. Let's try shorter text.")
        if not hints:
            hints.append("Great job! We'll continue with the same settings.")
        return hints

class MentorPersona:
    def __init__(self, persona_type: str = "friendly") -> None:
        self.persona_type = persona_type

    def generate_feedback(self, metrics: ReadingMetrics, previous_metrics: Optional[ReadingMetrics] = None) -> str:
        improvement_msg = ""
        if previous_metrics is not None:
            prev_errors = previous_metrics.mispronunciations + previous_metrics.skipped_words
            curr_errors = metrics.mispronunciations + metrics.skipped_words
            delta = prev_errors - curr_errors
            if delta > 0:
                improvement_msg = f"You made {delta} fewer mistakes than last time. "

        focus_msg = ""
        if metrics.attention_score > 0.7:
            focus_msg = f"Your focus was excellent (score {metrics.attention_score:.2f}). "
        elif metrics.attention_score < 0.4:
            focus_msg = "It seems harder to focus today. We can slow down or take a break. "

        fatigue_msg = ""
        if metrics.fatigue_score > 0.5:
            fatigue_msg = "You might be a little tired, let's keep this session light. "

        prefix = self._persona_prefix()
        detail = f"You read {metrics.words_read} words with {metrics.mispronunciations} mispronunciations and {metrics.skipped_words} skipped words. "
        return prefix + detail + improvement_msg + focus_msg + fatigue_msg

    def _persona_prefix(self) -> str:
        if self.persona_type == "friendly":
            return "Great effort! "
        if self.persona_type == "teacher":
            return "Good work. "
        if self.persona_type == "calm":
            return "Let's review this gently. "
        return ""

class ReadingSession:
    def __init__(self, user: UserProfile, speech_module: SpeechAnalysisModule,
                 attention_module: AttentionModule, difficulty_engine: DifficultyEngine,
                 assist_module: MultisensoryAssistModule, mentor: MentorPersona):
        self.user = user
        self.speech_module = speech_module
        self.attention_module = attention_module
        self.difficulty_engine = difficulty_engine
        self.assist_module = assist_module
        self.mentor = mentor

    def run_session(self, sample: ReadingSample, spoken_text: str) -> Dict[str, Any]:
        start = time.time()
        speech_stats = self.speech_module.analyze(sample.text, spoken_text)
        attn_stats = self.attention_module.estimate_attention()
        reading_time = time.time() - start

        metrics = ReadingMetrics(
            words_read=speech_stats["words_read"],
            mispronunciations=speech_stats["mispronunciations"],
            skipped_words=speech_stats["skipped_words"],
            reading_time_seconds=reading_time,
            attention_score=attn_stats["attention_score"],
            fatigue_score=attn_stats["fatigue_score"],
        )

        self.user.add_session_metrics(metrics)
        prev_difficulty = sample.difficulty_level
        next_difficulty = self.difficulty_engine.recommend_difficulty(prev_difficulty, metrics)
        hints = self.assist_module.provide_support(sample, metrics)

        previous_metrics = self.user.history[-2] if len(self.user.history) >= 2 else None
        feedback = self.mentor.generate_feedback(metrics, previous_metrics)

        return {
            "metrics": metrics,
            "next_difficulty": next_difficulty,
            "hints": hints,
            "feedback": feedback,
        }

def demo() -> None:
    user = UserProfile(user_id="learner_001", preferred_persona="friendly")
    speech_module = SpeechAnalysisModule()
    attention_module = AttentionModule()
    difficulty_engine = DifficultyEngine()
    assist_module = MultisensoryAssistModule()
    mentor = MentorPersona(persona_type=user.preferred_persona)

    sample = ReadingSample(
        text="The quick brown fox jumps over the lazy dog.",
        difficulty_level=2,
    )

    spoken_text = "The quick brown box jump over the dog"

    session = ReadingSession(
        user, speech_module, attention_module,
        difficulty_engine, assist_module, mentor
    )

    result = session.run_session(sample, spoken_text)

    print("=== Reading Session Report ===")
    m = result["metrics"]
    print(f"Words read: {m.words_read}")
    print(f"Mispronunciations: {m.mispronunciations}")
    print(f"Skipped words: {m.skipped_words}")
    print(f"Attention score: {m.attention_score}")
    print(f"Fatigue score: {m.fatigue_score}")
    print(f"Next difficulty: {result['next_difficulty']}")
    print("\nHints:")
    for h in result["hints"]:
        print("-", h)
    print("\nMentor feedback:")
    print(result["feedback"])

if __name__ == "__main__":
    demo()
