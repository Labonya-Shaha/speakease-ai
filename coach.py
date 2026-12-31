def review_sentence(sentence: str, level: str = "Beginner") -> dict:
    """
    Placeholder for SpeakEase AI coach logic.
    Replace with your LLM API call when ready.
    """
    return {
        "level": level,
        "original": sentence,
        "corrected": sentence.strip(),
        "bangla_tip": "API যুক্ত করলে এখানে সহজ বাংলায় ভুল ও স্বাভাবিক বাক্য দেখাবে।",
    }


if __name__ == "__main__":
    sample = input("Enter an English sentence to practice: ")
    result = review_sentence(sample)
    print(result)
