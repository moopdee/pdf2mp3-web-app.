
import os
from flask import Flask, request, render_template, send_from_directory, after_this_request, redirect, url_for
import fitz  # PyMuPDF
import pyttsx3
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024 * 1024

def extract_text_from_pdf(pdf_path):
    try:
        document = fitz.open(pdf_path)
        full_text = "".join(page.get_text() for page in document)
        document.close()
        return full_text
    except Exception as e:
        print(f"Error extracting text: {e}")
        return None

# UPDATED: Now accepts a voice_id to select the voice
def convert_text_to_mp3_offline(text, output_path, voice_id=None):
    """Converts text to MP3 using the offline pyttsx3 library."""
    try:
        engine = pyttsx3.init()
        if voice_id:
            engine.setProperty('voice', voice_id)
        engine.save_to_file(text, output_path)
        engine.runAndWait()
        return True
    except Exception as e:
        print(f"An error occurred during offline TTS conversion: {e}")
        return False

# UPDATED: This route now finds available voices and sends them to the front-end
@app.route('/')
def index():
    """Serves the main upload page and lists available voices."""
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.stop() # Stop the engine instance we used to get voices
    except Exception as e:
        print(f"Could not get system voices: {e}")
        voices = []
    return render_template('index.html', voices=voices)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'pdf_file' not in request.files:
        return "No file part", 400
    
    file = request.files['pdf_file']
    if file.filename == '':
        return "No selected file", 400

    # Get the selected voice ID from the form
    selected_voice_id = request.form.get('voice')

    if file and file.filename.endswith('.pdf'):
        pdf_filename = str(uuid.uuid4()) + ".pdf"
        pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], pdf_filename)
        file.save(pdf_path)

        book_text = extract_text_from_pdf(pdf_path)
        os.remove(pdf_path)

        if book_text:
            mp3_filename = pdf_filename.replace('.pdf', '.mp3')
            mp3_path = os.path.join(app.config['UPLOAD_FOLDER'], mp3_filename)
            
            # Pass the selected voice ID to the conversion function
            success = convert_text_to_mp3_offline(book_text, mp3_path, voice_id=selected_voice_id)

            if success:
                # CORRECTED: Use url_for for proper redirection
                return redirect(url_for('download_and_cleanup_file', filename=mp3_filename))

    return "An error occurred during conversion. Please check the server logs.", 500

@app.route('/download/<filename>')
def download_and_cleanup_file(filename):
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)

    @after_this_request
    def cleanup(response):
        try:
            os.remove(file_path)
            print(f"Cleaned up file: {file_path}")
        except Exception as error:
            print(f"Error cleaning up file: {error}")
        return response

    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')
