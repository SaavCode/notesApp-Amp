# 📝 Notes App

A modern, full-featured notes application with both command-line and web interfaces, built with Python and Flask. Features a clean class-based architecture and comprehensive functionality for personal note management.

## ✨ Features

### Core Functionality
- ✅ **Add notes** - Create new notes with text content
- 📋 **List notes** - View all notes with numbered indexing
- 🔍 **Search notes** - Case-insensitive search through all notes
- 🗑️ **Delete notes** - Remove individual notes by index
- 🧹 **Clear all notes** - Delete all notes with confirmation
- 📊 **Note statistics** - Get count and file information

### Interfaces
- 💻 **Command Line Interface (CLI)** - Full functionality via terminal
- 🌐 **Web Interface** - Modern, responsive web UI with Flask
- 🔌 **REST API** - JSON endpoints for statistics and data access

### Technical Features
- 📁 **File persistence** - Notes stored in plain text file
- 🏗️ **Class-based architecture** - Clean, maintainable OOP design
- 🔒 **Error handling** - Robust error handling and validation
- 🌍 **UTF-8 support** - Full Unicode character support
- 🔄 **Backward compatibility** - Maintains compatibility with previous versions

## 🚀 Quick Start

### Installation

1. **Clone or download** the project files
2. **Install dependencies**:
   ```bash
   pip3 install flask
   ```
3. **Run the application**:
   ```bash
   # CLI interface
   python3 notes.py help
   
   # Web interface
   python3 app.py
   ```

## 💻 Command Line Interface

### Available Commands

```bash
python3 notes.py <command> [arguments]
```

| Command | Description | Example |
|---------|-------------|---------|
| `help` | Show all available commands | `python3 notes.py help` |
| `add <note>` | Add a new note | `python3 notes.py add "Buy groceries"` |
| `list` | Display all notes | `python3 notes.py list` |
| `search <term>` | Search for notes containing term | `python3 notes.py search "meeting"` |
| `delete <index>` | Delete note by number | `python3 notes.py delete 3` |
| `count` | Show total number of notes | `python3 notes.py count` |
| `clear` | Delete all notes (with confirmation) | `python3 notes.py clear` |

### CLI Examples

```bash
# Add a note
python3 notes.py add "Meeting with team at 3 PM"

# Add a note with special characters
python3 notes.py add "Buy café au lait ☕ and croissants 🥐"

# List all notes
python3 notes.py list
# Output:
# 1. Meeting with team at 3 PM
# 2. Buy café au lait ☕ and croissants 🥐

# Search for notes
python3 notes.py search "meeting"
# Output:
# Found 1 note(s) matching 'meeting':
# 1. Meeting with team at 3 PM

# Delete a note
python3 notes.py delete 1

# Get notes count
python3 notes.py count
# Output: Total notes: 1

# Clear all notes
python3 notes.py clear
# Output: Are you sure you want to delete all notes? (y/N):
```

## 🌐 Web Interface

### Starting the Web Server

```bash
python3 app.py
```

The web interface will be available at: **http://127.0.0.1:5000**

### Web Features

- **🏠 Home Page** - View all notes and add new ones
- **🔍 Search Page** - Advanced search functionality
- **📱 Responsive Design** - Works on desktop and mobile devices
- **✨ Flash Messages** - Success/error feedback for all operations
- **🎨 Modern UI** - Clean, professional styling

### Web Interface Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Main page - list all notes |
| `/add` | POST | Add a new note |
| `/delete/<index>` | GET | Delete note by index |
| `/search` | GET | Search notes with query parameter `q` |
| `/clear` | POST | Clear all notes |
| `/api/stats` | GET | JSON API endpoint for statistics |

### API Endpoints

#### GET `/api/stats`
Returns JSON with notes statistics:
```json
{
  "total_notes": 5,
  "notes_file": "notes.txt"
}
```

## 🏗️ Architecture

### Class-Based Design

The application is built around the `NotesApp` class:

```python
from notes import NotesApp

# Create an instance
app = NotesApp()  # Uses default "notes.txt"
# or with custom file
app = NotesApp("my_notes.txt")

# Use the methods
app.add_note("My note")
notes = app.load_notes()
matches = app.search_notes("search term")
app.delete_note(1)
count = app.get_notes_count()
app.clear_all_notes()
```

### Methods Overview

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `__init__(notes_file)` | `notes_file: str` | - | Initialize with file path |
| `load_notes()` | - | `List[str]` | Load all notes from file |
| `save_notes(notes)` | `notes: List[str]` | `bool` | Save notes to file |
| `add_note(note)` | `note: str` | `bool` | Add a new note |
| `list_notes()` | - | `List[str]` | Print and return all notes |
| `search_notes(term)` | `term: str` | `List[Tuple[int, str]]` | Search notes |
| `delete_note(index)` | `index: int` | `bool` | Delete note by 1-based index |
| `get_notes_count()` | - | `int` | Get total number of notes |
| `clear_all_notes()` | - | `bool` | Delete all notes |

## 📁 File Structure

```
amp-notes-app/
├── notes.py              # Core NotesApp class and CLI interface
├── app.py               # Flask web application
├── templates/           # HTML templates for web interface
│   ├── base.html       # Base template with styling and navigation
│   ├── index.html      # Main page template
│   └── search.html     # Search results template
├── notes.txt           # Notes storage file (created automatically)
├── unit_tests.md       # Comprehensive unit test documentation
└── README.md           # This documentation file
```

## 🔧 Development

### Running Tests

The project includes comprehensive unit test documentation in `unit_tests.md`. To implement and run tests:

1. Create a `test_notes.py` file based on the test documentation
2. Run tests:
   ```bash
   python3 -m pytest test_notes.py -v
   # or
   python3 -m unittest test_notes.py -v
   ```

### Extending the Application

The class-based architecture makes it easy to extend:

```python
# Custom notes app with different file
my_app = NotesApp("work_notes.txt")

# Add custom functionality
class ExtendedNotesApp(NotesApp):
    def export_notes(self, format="txt"):
        # Custom export functionality
        pass
    
    def import_notes(self, file_path):
        # Custom import functionality
        pass
```

## 🛠️ Configuration

### Environment Variables

The application supports the following customizations:

- **Notes file location**: Pass custom file path to `NotesApp()` constructor
- **Flask secret key**: Modify `app.secret_key` in `app.py`
- **Web server settings**: Modify host/port in `app.run()` call

### Customization Examples

```python
# Use a different notes file
app = NotesApp("/path/to/my/notes.txt")

# Multiple notes files for different categories
work_notes = NotesApp("work_notes.txt")
personal_notes = NotesApp("personal_notes.txt")
```

## 🚨 Error Handling

The application includes comprehensive error handling:

- **File I/O errors**: Graceful handling of file permission issues
- **Invalid input**: Validation for empty notes and search terms
- **Index errors**: Proper bounds checking for note deletion
- **Unicode support**: Full UTF-8 encoding for special characters

## 📱 Usage Tips

### Best Practices

1. **Use descriptive notes**: Include dates, contexts, or tags in your notes
2. **Regular cleanup**: Use the `clear` command periodically to remove old notes
3. **Search effectively**: Use partial words for broader search results
4. **Backup your notes**: The `notes.txt` file contains all your data

### Advanced Usage

```bash
# Add timestamped notes
python3 notes.py add "$(date): Meeting notes"

# Search with multiple keywords
python3 notes.py search "meeting project"

# Count notes before and after cleanup
python3 notes.py count
python3 notes.py clear
python3 notes.py count
```

## 🤝 Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📄 License

This project is open source. Feel free to use, modify, and distribute as needed.

## 🐛 Troubleshooting

### Common Issues

**Problem**: `python: command not found`
**Solution**: Use `python3` instead of `python`

**Problem**: Web interface doesn't start
**Solution**: Install Flask: `pip3 install flask`

**Problem**: Notes file permissions
**Solution**: Ensure write permissions in the application directory

**Problem**: Unicode characters not displaying
**Solution**: Ensure your terminal supports UTF-8 encoding

---

**Made with ❤️ in Python**
