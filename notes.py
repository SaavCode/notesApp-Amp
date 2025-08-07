# notes.py

import sys
import os
from typing import List, Tuple, Optional


class NotesApp:
    """A class to manage notes with file persistence."""
    
    def __init__(self, notes_file: str = "notes.txt"):
        """
        Initialize the NotesApp with a specified file for storage.
        
        Args:
            notes_file (str): Path to the file where notes will be stored
        """
        self.notes_file = notes_file
    
    def load_notes(self) -> List[str]:
        """
        Load notes from the file into a list.
        
        Returns:
            List[str]: List of notes, empty if file doesn't exist
        """
        if not os.path.exists(self.notes_file):
            return []
        
        try:
            with open(self.notes_file, 'r', encoding='utf-8') as file:
                return file.read().splitlines()
        except IOError as e:
            print(f"Error reading notes file: {e}")
            return []
    
    def save_notes(self, notes: List[str]) -> bool:
        """
        Save a list of notes to the file.
        
        Args:
            notes (List[str]): List of notes to save
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(self.notes_file, 'w', encoding='utf-8') as file:
                file.write('\n'.join(notes))
            return True
        except IOError as e:
            print(f"Error saving notes file: {e}")
            return False
    
    def add_note(self, note: str) -> bool:
        """
        Add a new note.
        
        Args:
            note (str): The note content to add
            
        Returns:
            bool: True if note was added successfully, False otherwise
        """
        if not note.strip():
            print("Error: Cannot add empty note.")
            return False
        
        notes = self.load_notes()
        notes.append(note.strip())
        
        if self.save_notes(notes):
            print(f"Note added: {note}")
            return True
        return False
    
    def list_notes(self) -> List[str]:
        """
        Print all notes to the screen and return them.
        
        Returns:
            List[str]: List of all notes
        """
        notes = self.load_notes()
        
        if not notes:
            print("No notes found.")
            return notes
        
        for i, note in enumerate(notes, start=1):
            print(f"{i}. {note}")
        
        return notes
    
    def search_notes(self, search_term: str) -> List[Tuple[int, str]]:
        """
        Search for notes containing the search term.
        
        Args:
            search_term (str): Term to search for
            
        Returns:
            List[Tuple[int, str]]: List of tuples (index, note) for matches
        """
        if not search_term.strip():
            print("Error: Search term cannot be empty.")
            return []
        
        notes = self.load_notes()
        matches = []
        
        for i, note in enumerate(notes, start=1):
            if search_term.lower() in note.lower():
                matches.append((i, note))
        
        if matches:
            print(f"Found {len(matches)} note(s) matching '{search_term}':")
            for index, note in matches:
                print(f"{index}. {note}")
        else:
            print(f"No notes found matching '{search_term}'.")
        
        return matches
    
    def delete_note(self, index: int) -> bool:
        """
        Delete a note by its index (1-based).
        
        Args:
            index (int): 1-based index of the note to delete
            
        Returns:
            bool: True if note was deleted successfully, False otherwise
        """
        notes = self.load_notes()
        
        if not notes:
            print("No notes to delete.")
            return False
        
        # Convert to 0-based index
        zero_based_index = index - 1
        
        if 0 <= zero_based_index < len(notes):
            removed_note = notes.pop(zero_based_index)
            if self.save_notes(notes):
                print(f"Note deleted: {removed_note}")
                return True
        else:
            print("Invalid note index.")
        
        return False
    
    def get_notes_count(self) -> int:
        """
        Get the total number of notes.
        
        Returns:
            int: Number of notes
        """
        return len(self.load_notes())
    
    def clear_all_notes(self) -> bool:
        """
        Delete all notes.
        
        Returns:
            bool: True if successful, False otherwise
        """
        if self.save_notes([]):
            print("All notes cleared.")
            return True
        return False


# For backward compatibility, create global functions that use a default instance
_default_app = NotesApp()

def load_notes() -> List[str]:
    """Load notes using the default app instance."""
    return _default_app.load_notes()

def save_notes(notes: List[str]) -> bool:
    """Save notes using the default app instance."""
    return _default_app.save_notes(notes)

def add_note(note: str) -> bool:
    """Add a note using the default app instance."""
    return _default_app.add_note(note)

def list_notes() -> List[str]:
    """List notes using the default app instance."""
    return _default_app.list_notes()

def search_notes(search_term: str) -> List[Tuple[int, str]]:
    """Search notes using the default app instance."""
    return _default_app.search_notes(search_term)

def delete_note(index: int) -> bool:
    """Delete a note using the default app instance."""
    return _default_app.delete_note(index + 1)  # Convert to 1-based for compatibility
def print_help():
    """Print available commands."""
    print("Available commands:")
    print("  add <note>           - Add a new note")
    print("  list                 - List all notes")
    print("  delete <note_index>  - Delete note by index")
    print("  search <search_term> - Search for notes containing term")
    print("  clear                - Delete all notes")
    print("  count                - Show number of notes")
    print("  help                 - Show this help message")


def main():
    """Main CLI function."""
    # Create a notes app instance
    app = NotesApp()
    
    if len(sys.argv) < 2:
        print_help()
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "add":
        if len(sys.argv) < 3:
            print("Usage: python notes.py add <note>")
        else:
            note_content = " ".join(sys.argv[2:])
            app.add_note(note_content)
    
    elif command == "list":
        app.list_notes()
    
    elif command == "delete":
        try:
            if len(sys.argv) < 3:
                print("Usage: python notes.py delete <note_index>")
            else:
                index = int(sys.argv[2])
                app.delete_note(index)
        except ValueError:
            print("Error: Note index must be a number.")
    
    elif command == "search":
        if len(sys.argv) < 3:
            print("Usage: python notes.py search <search_term>")
        else:
            search_term = " ".join(sys.argv[2:])
            app.search_notes(search_term)
    
    elif command == "clear":
        confirm = input("Are you sure you want to delete all notes? (y/N): ").lower()
        if confirm in ['y', 'yes']:
            app.clear_all_notes()
        else:
            print("Operation cancelled.")
    
    elif command == "count":
        count = app.get_notes_count()
        print(f"Total notes: {count}")
    
    elif command == "help":
        print_help()
    
    else:
        print(f"Unknown command: {command}")
        print_help()


if __name__ == "__main__":
    main()
