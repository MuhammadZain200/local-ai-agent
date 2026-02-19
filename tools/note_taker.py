def save_note(filename, note):
    """
    Saves a note to a text file. Appends if file exists.
    """
    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(note + "\n")
        return f"Note saved to {filename}"
    except Exception as e:
        return f"Error saving note: {e}"
