from pathlib import Path
import json

def read_note():
    """Read the notes of the user from a text file"""

    notes_path = Path("notes.txt")
    if not notes_path.exists():
        return "No file called notes.txt"
    
    return notes_path.read_text(encoding="utf-8")

def save_score(correct: bool) -> str:
    """Add the user's answer to the scores json
    
    Args: 
        correct: bool of whether the user got the answer correct"""

    scores = []

    scores_path = Path("scores.json")
    if scores_path.exists():
        scores = json.loads(scores_path.read_text(encoding="utf-8"))
            
    scores.append(correct)

    scores_path.write_text(json.dumps(scores))

    return "Score saved!"
