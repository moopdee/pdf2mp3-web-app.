# PDF to MP3 Converter

This is a simple web application that converts PDF files into MP3 audiobooks using an offline text-to-speech engine.

## Features

-   Web-based interface that runs locally on your computer.
-   Upload PDF files.
-   Select from any of the voices installed on your operating system.
-   Shows a loading screen during conversion.
-   Generates a single MP3 file for download.

## How to Run the Application

1.  **Install Dependencies**:
    Make sure you have Python installed. Then, open your terminal and install the required libraries with this single command:
    ```
    pip install Flask PyMuPDF pyttsx3
    ```

2.  **Navigate to the Project Folder**:
    Open your Command Prompt (cmd) and use the `cd` command to move into the project directory:
    ```
    cd C:\Users\joeba\pdf2mp3_web_app
    ```

3.  **Run the Server**:
    While inside the project folder, run the application with this command:
    ```
    python app.py
    ```

4.  **Access the Application**:
    The terminal will show that the server is running. Open your web browser and go to the following address:
    [http://127.0.0.1:5000](http://127.0.0.1:5000)

5.  **Use the Converter**:
    Upload a PDF file, choose a voice, and click the convert button. Your download will begin automatically.