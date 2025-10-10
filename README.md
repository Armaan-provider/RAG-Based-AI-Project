# RAG Based AI Project

This project implements a RAG (Retrieval Augmented Generation) based AI system for processing video lectures. It transcribes audio from video files, generates embeddings, and allows for querying the content.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Video Transcription**: Extracts audio from video files and transcribes them into text.
- **Embedding Generation**: Creates embeddings from the transcribed text for efficient retrieval.
- **RAG System**: Allows users to query video lecture content using a RAG-based AI.

## Project Structure

```
RAG based AI project/
  - app.py
  - audio_transcribe.py
  - audios/
  - Embeddings.joblib
  - jsons/
  - Merge_chunks.py
  - newjsons/
  - process_incoming.py
  - process_videos.py
  - read_chunks.py
  - static/
  - templates/
  - videos/
```

## Setup

### Prerequisites

- Python 3.x
- pip
- [Ollama](https://ollama.com/) for running local language models.
  - Download and install Ollama from the official website.
  - Pull the required models:
    ```bash
    ollama pull bge-m3 # For embeddings
    ollama pull gemma3 # For inference
    ```

### Installation

1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd RAG based AI project
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   .\env\Scripts\activate
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

To use this project, follow these steps in the specified order:

1. **Prepare Video Files**:
   - Place your video lecture files in the `videos/` directory.
   - *Important: Ensure your video lecture files are appropriately named (e.g., `1_Introduction_to_AI.mp4`, `2_Machine_Learning_Basics.mp4`) to maintain relevance between the number and title of the audio file and its content.*

2. **Install Dependencies**:
   - Navigate to the project root directory in your terminal.
   - Install the required Python packages listed in `requirements.txt`.
   - Run:
     ```bash
     pip install -r requirements.txt
     ```

3. **Process Videos**:
   - This script extracts audio from video files. Run `process_videos.py` first.
   - Run:
     ```bash
     python process_videos.py
     ```

4. **Transcribe Audio**:
   - After processing videos, run `audio_transcribe.py` to transcribe the extracted audio into text.
   - Run:
     ```bash
     python audio_transcribe.py
     ```

5. **Merge Chunks**:
   - Once audio is transcribed, run `Merge_chunks.py` to merge the transcribed text chunks.
   - Run:
     ```bash
     python Merge_chunks.py
     ```

6. **Generate Embeddings**:
   - Next, execute `Generate_embeddings.py` to create embeddings from the merged text.
   - Run:
     ```bash
     python Generate_embeddings.py
     ```

7. **Start the Flask Application**:
   - Finally, start the Flask web application. The `process_incoming` module will be used automatically by `app.py`.
   - Run:
     ```bash
     python app.py
     ```

8. **Access the RAG System**:
   - Open your web browser and navigate to `http://127.0.0.1:5000` (or the address shown in your terminal) to interact with the RAG system.
   - You can now input queries related to your video lecture content, and the AI will retrieve relevant information and generate responses.

## Contributing

Feel free to contribute to this project by submitting bug reports, feature requests, or pull requests.

## License

This project is licensed under the MIT License - see the LICENSE file for details.