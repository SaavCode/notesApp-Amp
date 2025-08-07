# app.py - Flask web interface for notes app

from flask import Flask, render_template, request, redirect, url_for, flash
from notes import NotesApp

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# Create a notes app instance
notes_app = NotesApp()

@app.route('/')
def index():
    """Display all notes on the main page."""
    notes = notes_app.load_notes()
    return render_template('index.html', notes=notes)

@app.route('/add', methods=['POST'])
def add():
    """Add a new note."""
    note_content = request.form.get('note', '').strip()
    if note_content:
        if notes_app.add_note(note_content):
            flash(f'Note added: {note_content}', 'success')
        else:
            flash('Failed to add note.', 'error')
    else:
        flash('Cannot add empty note.', 'error')
    return redirect(url_for('index'))

@app.route('/delete/<int:index>')
def delete(index):
    """Delete a note by index (0-based for URL, converted to 1-based for app)."""
    if notes_app.delete_note(index + 1):  # Convert to 1-based
        flash('Note deleted successfully.', 'success')
    else:
        flash('Failed to delete note.', 'error')
    return redirect(url_for('index'))

@app.route('/search')
def search():
    """Search for notes containing a term."""
    search_term = request.args.get('q', '').strip()
    matches = []
    
    if search_term:
        # Get matches but adjust indices for 0-based indexing for web interface
        raw_matches = notes_app.search_notes(search_term)
        matches = [(i - 1, note) for i, note in raw_matches]  # Convert to 0-based
    
    return render_template('search.html', matches=matches, search_term=search_term)

@app.route('/clear', methods=['POST'])
def clear():
    """Clear all notes."""
    if notes_app.clear_all_notes():
        flash('All notes cleared successfully.', 'success')
    else:
        flash('Failed to clear notes.', 'error')
    return redirect(url_for('index'))

@app.route('/api/stats')
def api_stats():
    """API endpoint to get notes statistics."""
    return {
        'total_notes': notes_app.get_notes_count(),
        'notes_file': notes_app.notes_file
    }

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
