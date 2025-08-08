from pathlib import Path
import json
import logging
from datetime import datetime

# Setup
data_folder, logs_folder = Path("data"), Path("logs")
notes_file, log_file = data_folder/"notes.json", logs_folder/"app.log"
data_folder.mkdir(exist_ok=True), logs_folder.mkdir(exist_ok=True)
if not notes_file.exists():
    notes_file.write_text("[]")
logging.basicConfig(filename=log_file, level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


def load_notes():
    try:
        return json.loads(notes_file.read_text())
    except Exception as e:
        logging.error(f"Failed to load notes: {e}")
        return []


def save_notes(notes):
    try:
        notes_file.write_text(json.dumps(notes, indent=4))
        return True
    except Exception as e:
        logging.error(f"Failed to save notes: {e}")
        return False


def create_note(title, content):
    try:
        notes = load_notes()
        nid = max((n["id"] for n in notes), default=0) + 1
        notes.append({"id": nid, "title": title, "content": content,
                     "timestamp": datetime.now().isoformat()})
        if save_notes(notes):
            logging.info(f"CREATE - Note {nid}")
            print(f"Note created successfully with ID: {nid}")
    except Exception as e:
        logging.error(f"CREATE failed: {e}")


def read_note(id):
    try:
        if note := next((n for n in load_notes() if n["id"] == id), None):
            print(
                f"ID: {note['id']}\nTitle: {note['title']}\nContent: {note['content']}\nTimestamp: {note['timestamp']}")
            logging.info(f"READ - Note {id}")
        else:
            print("Note not found.")
            logging.warning(f"READ failed - Note {id} not found")
    except Exception as e:
        logging.error(f"READ failed: {e}")


def update_note(id, new_title, new_content):
    try:
        notes = load_notes()
        if note := next((n for n in notes if n["id"] == id), None):
            note.update({"title": new_title, "content": new_content,
                        "timestamp": datetime.now().isoformat()})
            if save_notes(notes):
                logging.info(f"UPDATE - Note {id}")
                print(f"Note with ID {id} updated successfully.")
        else:
            print("Note not found.")
            logging.warning(f"UPDATE failed - Note {id} not found")
    except Exception as e:
        logging.error(f"UPDATE failed: {e}")


def delete_note(id):
    try:
        notes = load_notes()
        if note := next((n for n in notes if n["id"] == id), None):
            notes.remove(note)
            if save_notes(notes):
                logging.info(f"DELETE - Note {id}")
                print(f"Note with ID {id} deleted successfully.")
        else:
            print("Note not found.")
            logging.warning(f"DELETE failed - Note {id} not found")
    except Exception as e:
        logging.error(f"DELETE failed: {e}")


def list_notes():
    try:
        notes = load_notes()
        if not notes:
            print("No notes found.")
        else:
            for note in notes:
                print(
                    f"ID: {note['id']}\nTitle: {note['title']}\nContent: {note['content']}\nTimestamp: {note['timestamp']}\n")
        logging.info("LIST - All notes displayed")
    except Exception as e:
        logging.error(f"LIST failed: {e}")


def get_int_input(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None


if __name__ == "__main__":
    while True:
        print("\n=== Personal Notes Manager ===\n1. Create Note\n2. Read Note\n3. Update Note\n4. Delete Note\n5. List All Notes\n6. Exit\n")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            title, content = input("Enter title: "), input("Enter content: ")
            create_note(title, content)
        elif choice == "2":
            if (nid := get_int_input("Enter note ID: ")) is not None:
                read_note(nid)
        elif choice == "3":
            if (nid := get_int_input("Enter note ID: ")) is not None:
                new_title, new_content = input(
                    "Enter new title: "), input("Enter new content: ")
                update_note(nid, new_title, new_content)
        elif choice == "4":
            if (nid := get_int_input("Enter note ID: ")) is not None:
                delete_note(nid)
        elif choice == "5":
            list_notes()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-6.")
