**Project Overview**
- **Name:**: Document Similarity API
- **Purpose:**: A small Flask API that accepts a document (PDF, DOCX, or TXT), extracts its text, vectorizes it with a saved `vectorizer`, queries a saved KNN `knn_model`, and returns the most similar topics from the preloaded dataset.

**Getting Started**
- **Prerequisites:**: Python 3.8+ and `pip`.
- **Files of interest:**: `api/app.py`, `api/load_model.py`, `api/vectorizer`, `api/knn_model`, `api/data`, `api/files/`.

**Install dependencies**
Install required Python packages:

```bash
pip install flask joblib numpy scikit-learn python-docx PyMuPDF pandas
```

Notes:
- The project loads serialized objects using `joblib` from the `api/` folder. Ensure `api/vectorizer`, `api/knn_model`, and `api/data` exist and are readable.

**Run the API (development)**

```bash
python api/app.py
```

By default Flask will run on `http://127.0.0.1:5000`.

**API Endpoints**
- **GET /**: Basic health check — returns `Hello world`.
- **POST /similarity**: Compute similar items for an uploaded file.
  - **Form field:** `file` (multipart/form-data) — upload a `.pdf`, `.docx`, or `.txt` file.
  - **Behavior:** The server saves the uploaded file into `api/files/`, extracts text (PDF via PyMuPDF, DOCX via `python-docx`, TXT via normal read), vectorizes the text with the saved `vectorizer`, queries `knn_model.kneighbors(...)`, and returns JSON with similar `Topic` values from `api/data` where similarity >= 30%.
  - **Response format:**
    - Top-level key: `Outcome`, value is a list of objects with `item` and `Similarity` (percentage string). If no similar items found, a single entry with `'No similar items found'` is returned.

Example curl usage:

```bash
curl -X POST -F "file=@/path/to/document.pdf" http://127.0.0.1:5000/similarity
```

Example Python client:

```python
import requests

files = {'file': open('document.pdf', 'rb')}
resp = requests.post('http://127.0.0.1:5000/similarity', files=files)
print(resp.json())
```

**Project Structure**
- **`api/`**: Flask app and model artifacts
  - `app.py`: Flask endpoints
  - `load_model.py`: model & vectorizer loading, file readers, similarity logic
  - `vectorizer`, `knn_model`, `data`: serialized `joblib` objects
  - `files/`: uploads are saved here

- **`code/`** and other folders: notebooks and data used during development (not required to run the API if the `api/` artifacts exist).

**Important Notes & Troubleshooting**
- Path separators: The code currently uses Windows-style backslashes in paths (e.g. `api\\vectorizer`, `api\\files/`). On Linux/macOS these may still work in many contexts, but it's recommended to update paths to use `os.path.join` or forward slashes (e.g. `api/vectorizer`) to avoid issues.
- Missing artifacts: If `api/vectorizer`, `api/knn_model`, or `api/data` are missing, re-generate them from training notebooks in `code/` or provide compatible `joblib` dumps.
- Dependency issues: If extraction for PDF fails, ensure `PyMuPDF` is installed (`pip install PyMuPDF`). For DOCX ensure `python-docx` is installed.
- Permissions: Ensure the process can write to `api/files/` for uploads.

**Suggested Improvements**
- Use environment variables or a config file for paths instead of hard-coded strings.
- Add a `requirements.txt` or `pyproject.toml` for reproducible installs.
- Add unit tests for the file readers and similarity thresholds.

**Contact / Author**
- Created from the provided project files. For questions or follow-ups, update the repo or open an issue with details and sample files.
