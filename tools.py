from pathlib import Path

def read_note():
    """Read the notes of the user from a text file"""

    if not Path("notes.txt").exists():
        return "No file called notes.txt"
    
    with open("notes.txt", encoding="utf-8") as file: 
        return file.read()

if __name__ == "__main__":
    print(read_note())