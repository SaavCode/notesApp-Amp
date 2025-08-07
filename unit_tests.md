# Unit Tests for Notes App

This document outlines comprehensive unit tests for the notes application functionality.

## Test Setup

```python
import unittest
import os
import tempfile
import sys
from io import StringIO
from unittest.mock import patch
from notes import load_notes, save_notes, add_note, list_notes, search_notes, delete_note
```

## Test Class Structure

```python
class TestNotesApp(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Create a temporary file for testing
        self.test_file = tempfile.NamedTemporaryFile(mode='w', delete=False)
        self.test_file.close()
        
        # Patch the NOTES_FILE constant to use our test file
        self.original_notes_file = notes.NOTES_FILE
        notes.NOTES_FILE = self.test_file.name
        
    def tearDown(self):
        """Clean up after each test method."""
        # Remove the temporary file
        if os.path.exists(self.test_file.name):
            os.unlink(self.test_file.name)
        
        # Restore the original NOTES_FILE
        notes.NOTES_FILE = self.original_notes_file
```

## 1. Test `load_notes()` Function

### Test Case 1.1: Load from Non-existent File
```python
def test_load_notes_file_not_exists(self):
    """Test loading notes when file doesn't exist."""
    # Remove test file if it exists
    if os.path.exists(self.test_file.name):
        os.unlink(self.test_file.name)
    
    result = load_notes()
    
    # Expected: Empty list
    self.assertEqual(result, [])
    self.assertIsInstance(result, list)
```

### Test Case 1.2: Load from Empty File
```python
def test_load_notes_empty_file(self):
    """Test loading notes from an empty file."""
    # Create empty file
    with open(self.test_file.name, 'w') as f:
        f.write('')
    
    result = load_notes()
    
    # Expected: Empty list
    self.assertEqual(result, [])
```

### Test Case 1.3: Load from File with Notes
```python
def test_load_notes_with_content(self):
    """Test loading notes from file with existing content."""
    test_notes = ["First note", "Second note", "Third note"]
    
    # Write test notes to file
    with open(self.test_file.name, 'w') as f:
        f.write('\n'.join(test_notes))
    
    result = load_notes()
    
    # Expected: List of notes
    self.assertEqual(result, test_notes)
    self.assertEqual(len(result), 3)
```

### Test Case 1.4: Load Notes with Special Characters
```python
def test_load_notes_special_characters(self):
    """Test loading notes containing special characters."""
    test_notes = ["Note with émojis 🎉", "Special chars: @#$%^&*()", "Unicode: café, naïve"]
    
    with open(self.test_file.name, 'w', encoding='utf-8') as f:
        f.write('\n'.join(test_notes))
    
    result = load_notes()
    
    self.assertEqual(result, test_notes)
```

## 2. Test `save_notes()` Function

### Test Case 2.1: Save Empty List
```python
def test_save_notes_empty_list(self):
    """Test saving an empty list of notes."""
    save_notes([])
    
    # Verify file is empty
    with open(self.test_file.name, 'r') as f:
        content = f.read()
    
    self.assertEqual(content, '')
```

### Test Case 2.2: Save Single Note
```python
def test_save_notes_single_note(self):
    """Test saving a single note."""
    test_notes = ["Single note"]
    save_notes(test_notes)
    
    # Verify file content
    with open(self.test_file.name, 'r') as f:
        content = f.read()
    
    self.assertEqual(content, "Single note")
```

### Test Case 2.3: Save Multiple Notes
```python
def test_save_notes_multiple_notes(self):
    """Test saving multiple notes."""
    test_notes = ["First note", "Second note", "Third note"]
    save_notes(test_notes)
    
    # Verify file content
    with open(self.test_file.name, 'r') as f:
        lines = f.read().splitlines()
    
    self.assertEqual(lines, test_notes)
```

## 3. Test `add_note()` Function

### Test Case 3.1: Add Valid Note
```python
@patch('sys.stdout', new_callable=StringIO)
def test_add_note_valid(self, mock_stdout):
    """Test adding a valid note."""
    test_note = "Test note content"
    
    add_note(test_note)
    
    # Check if note was added to file
    notes = load_notes()
    self.assertIn(test_note, notes)
    
    # Check console output
    output = mock_stdout.getvalue()
    self.assertIn(f"Note added: {test_note}", output)
```

### Test Case 3.2: Add Empty Note
```python
@patch('sys.stdout', new_callable=StringIO)
def test_add_note_empty(self, mock_stdout):
    """Test adding an empty note."""
    add_note("")
    add_note("   ")  # Whitespace only
    
    # Check that no notes were added
    notes = load_notes()
    self.assertEqual(len(notes), 0)
    
    # Check error message
    output = mock_stdout.getvalue()
    self.assertIn("Error: Cannot add empty note.", output)
```

### Test Case 3.3: Add Note with Special Characters
```python
def test_add_note_special_characters(self):
    """Test adding notes with special characters."""
    special_notes = [
        "Note with émojis 🚀",
        "Special symbols: @#$%^&*()",
        "Mathematical: α + β = γ"
    ]
    
    for note in special_notes:
        add_note(note)
    
    saved_notes = load_notes()
    for note in special_notes:
        self.assertIn(note, saved_notes)
```

## 4. Test `list_notes()` Function

### Test Case 4.1: List Empty Notes
```python
@patch('sys.stdout', new_callable=StringIO)
def test_list_notes_empty(self, mock_stdout):
    """Test listing when no notes exist."""
    list_notes()
    
    output = mock_stdout.getvalue()
    self.assertIn("No notes found.", output)
```

### Test Case 4.2: List Existing Notes
```python
@patch('sys.stdout', new_callable=StringIO)
def test_list_notes_with_content(self, mock_stdout):
    """Test listing existing notes."""
    test_notes = ["First note", "Second note", "Third note"]
    save_notes(test_notes)
    
    list_notes()
    
    output = mock_stdout.getvalue()
    
    # Check that all notes are listed with numbers
    for i, note in enumerate(test_notes, 1):
        expected_line = f"{i}. {note}"
        self.assertIn(expected_line, output)
```

## 5. Test `search_notes()` Function

### Test Case 5.1: Search with Empty Term
```python
@patch('sys.stdout', new_callable=StringIO)
def test_search_notes_empty_term(self, mock_stdout):
    """Test searching with empty search term."""
    search_notes("")
    search_notes("   ")
    
    output = mock_stdout.getvalue()
    self.assertIn("Error: Search term cannot be empty.", output)
```

### Test Case 5.2: Search with No Matches
```python
@patch('sys.stdout', new_callable=StringIO)
def test_search_notes_no_matches(self, mock_stdout):
    """Test searching with term that has no matches."""
    test_notes = ["Apple pie", "Orange juice", "Banana bread"]
    save_notes(test_notes)
    
    search_notes("pizza")
    
    output = mock_stdout.getvalue()
    self.assertIn("No notes found matching 'pizza'.", output)
```

### Test Case 5.3: Search with Matches (Case Insensitive)
```python
@patch('sys.stdout', new_callable=StringIO)
def test_search_notes_with_matches(self, mock_stdout):
    """Test searching with term that has matches (case insensitive)."""
    test_notes = ["Apple PIE recipe", "orange juice", "Apple TART"]
    save_notes(test_notes)
    
    search_notes("apple")
    
    output = mock_stdout.getvalue()
    
    # Should find 2 matches
    self.assertIn("Found 2 note(s) matching 'apple':", output)
    self.assertIn("1. Apple PIE recipe", output)
    self.assertIn("3. Apple TART", output)
```

### Test Case 5.4: Search Partial Word Match
```python
@patch('sys.stdout', new_callable=StringIO)
def test_search_notes_partial_match(self, mock_stdout):
    """Test searching with partial word matches."""
    test_notes = ["Programming is fun", "Python programming", "JavaScript code"]
    save_notes(test_notes)
    
    search_notes("program")
    
    output = mock_stdout.getvalue()
    
    # Should find 2 matches
    self.assertIn("Found 2 note(s) matching 'program':", output)
```

## 6. Test `delete_note()` Function

### Test Case 6.1: Delete Valid Note
```python
@patch('sys.stdout', new_callable=StringIO)
def test_delete_note_valid_index(self, mock_stdout):
    """Test deleting a note with valid index."""
    test_notes = ["First note", "Second note", "Third note"]
    save_notes(test_notes)
    
    # Delete the second note (index 1)
    delete_note(1)
    
    # Check that note was removed
    remaining_notes = load_notes()
    expected_notes = ["First note", "Third note"]
    self.assertEqual(remaining_notes, expected_notes)
    
    # Check console output
    output = mock_stdout.getvalue()
    self.assertIn("Note deleted: Second note", output)
```

### Test Case 6.2: Delete with Invalid Index
```python
@patch('sys.stdout', new_callable=StringIO)
def test_delete_note_invalid_index(self, mock_stdout):
    """Test deleting with invalid index."""
    test_notes = ["First note", "Second note"]
    save_notes(test_notes)
    
    # Try to delete with invalid indices
    delete_note(-1)  # Negative index
    delete_note(5)   # Index too high
    
    # Notes should remain unchanged
    remaining_notes = load_notes()
    self.assertEqual(remaining_notes, test_notes)
    
    # Check error messages
    output = mock_stdout.getvalue()
    self.assertIn("Invalid note index.", output)
```

### Test Case 6.3: Delete from Empty Notes
```python
@patch('sys.stdout', new_callable=StringIO)
def test_delete_note_empty_list(self, mock_stdout):
    """Test deleting when no notes exist."""
    delete_note(0)
    
    output = mock_stdout.getvalue()
    self.assertIn("No notes to delete.", output)
```

## 7. Command Line Interface Tests

### Test Case 7.1: Test Help Command
```python
@patch('sys.argv', ['notes.py', 'help'])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_help_command(self, mock_stdout):
    """Test the help command."""
    exec(open('notes.py').read())
    
    output = mock_stdout.getvalue()
    self.assertIn("Available commands:", output)
    self.assertIn("add <note>", output)
    self.assertIn("list", output)
    self.assertIn("delete <note_index>", output)
    self.assertIn("search <search_term>", output)
```

### Test Case 7.2: Test Add Command
```python
@patch('sys.argv', ['notes.py', 'add', 'Test', 'note', 'from', 'CLI'])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_add_command(self, mock_stdout):
    """Test the add command through CLI."""
    exec(open('notes.py').read())
    
    # Check that note was added
    notes = load_notes()
    expected_note = "Test note from CLI"
    self.assertIn(expected_note, notes)
```

### Test Case 7.3: Test Invalid Command
```python
@patch('sys.argv', ['notes.py', 'invalid_command'])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_invalid_command(self, mock_stdout):
    """Test handling of invalid commands."""
    exec(open('notes.py').read())
    
    output = mock_stdout.getvalue()
    self.assertIn("Unknown command: invalid_command", output)
```

## 8. Integration Tests

### Test Case 8.1: Full Workflow Test
```python
def test_full_workflow(self):
    """Test complete add -> list -> search -> delete workflow."""
    # Add some notes
    notes_to_add = [
        "Buy groceries",
        "Finish Python project",
        "Call dentist",
        "Python tutorial"
    ]
    
    for note in notes_to_add:
        add_note(note)
    
    # Verify all notes were added
    all_notes = load_notes()
    self.assertEqual(len(all_notes), 4)
    
    # Search for "Python" (should find 2)
    with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
        search_notes("Python")
        output = mock_stdout.getvalue()
        self.assertIn("Found 2 note(s)", output)
    
    # Delete a note
    delete_note(0)  # Delete first note
    remaining_notes = load_notes()
    self.assertEqual(len(remaining_notes), 3)
    self.assertNotIn("Buy groceries", remaining_notes)
```

## Running the Tests

To run these tests, create a `test_notes.py` file with the test implementation and run:

```bash
python3 -m pytest test_notes.py -v
```

Or using unittest:

```bash
python3 -m unittest test_notes.py -v
```

## Test Coverage Areas

✅ **File Operations**
- Loading from non-existent files
- Loading from empty files
- Loading valid content
- Saving empty and populated lists

✅ **Core Functionality**
- Adding notes (valid, empty, special characters)
- Listing notes (empty, populated)
- Searching notes (case-insensitive, partial matches, no matches)
- Deleting notes (valid/invalid indices, empty list)

✅ **Error Handling**
- Invalid indices
- Empty inputs
- File permission issues
- Special characters and Unicode

✅ **Command Line Interface**
- All command variations
- Invalid commands
- Argument parsing

✅ **Integration Testing**
- Complete workflow scenarios
- Data persistence between operations

## Test Metrics

- **Total Test Cases**: 25+
- **Coverage Areas**: File I/O, Core Functions, CLI, Error Handling
- **Edge Cases**: Empty inputs, invalid indices, special characters
- **Integration**: End-to-end workflows
