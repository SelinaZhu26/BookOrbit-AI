
# BookOrbit AI

An AI-enabled multimodal smart bookstore developed for CSC 322 Software Engineering at The City College of New York.

## About

BookOrbit AI is a local bookstore application featuring biometric authentication, personalized book recommendations, keyword and cover-image search, book purchasing, VIP membership, and a moderated review system. The application also includes an AI chatbot powered by local RAG and Ollama, along with a Smart Reading Companion that helps users interact with public-domain books.

## Contributors

**Borbit LLC.**

**Team Members:** Zakiah Almontaser, Yixin Chen, Evan Florentino, Ibrahim Rahat, Selina Zhu.

## Important Documents

[Phase I – Software Requirements Specification](Phase%20I/Phase%201%20Design%20Report.pdf)

[Phase II – Software Design Report](Phase%20II/BookOrbit_AI_Phase2_Design_Report.pdf)

[Final System Report](Final%20Report/BookOrbit%20AI%20-%20Final%20System%20Report.pdf)

[Requirements Traceability](Final%20Report/TRACEABILITY.md)

[UI Screenshots](Final%20Report/screenshots/)

## Setup

Requires Python 3.10 or newer, Git, a webcam for live biometric authentication, and [Ollama](https://ollama.com/) for local LLM functionality.

Clone the repository:

```bash
git clone https://github.com/SelinaZhu26/BookOrbit-AI.git
cd BookOrbit-AI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows**
```powershell
.venv\Scripts\activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies and download the required models:

```bash
python -m pip install -r requirements.txt
python tools/download_models.py
ollama pull llama3.2:1b
```

Make sure Ollama is running before launching the application.

## Run the Application

Initialize the system on the first launch:

```bash
python seed.py
```

Enroll a face for an existing account:

```bash
python tools/enroll_face.py admin
```

Start the application:

```bash
python app.py --browser
```

The application runs locally at http://127.0.0.1:5050.

Running `seed.py` again resets the existing application data. For subsequent launches, only run `python app.py --browser` after activating the virtual environment.

For detailed installation and account enrollment instructions, refer to the Final System Report.

## Run Tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Data Storage and Privacy

BookOrbit AI stores application data locally in text files using JSON format, without requiring a database. Facial recognition stores numerical face embeddings rather than raw facial photographs as biometric templates. Ollama runs locally for AI functionality.

Generated application data, biometric templates, downloaded models, and virtual environments are excluded from the repository through `.gitignore`.
