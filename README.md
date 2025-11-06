# Text File Editor

A simple Streamlit application for uploading, previewing, editing, and saving text files.

## Features

- **File Upload**: Upload .txt files with validation
- **Two Modes**: 
  - Read mode: View and transform text
  - Append mode: Add text and save changes
- **Preview**: View first 20 lines with statistics (line count, word count, character count)
- **String Operations**:
  - Convert to UPPERCASE
  - Convert to lowercase
  - Strip whitespace
  - Replace text
  - Count substring occurrences
- **Save & Download**: Add extra text, append timestamp, and download edited file

## Project Structure

```
text-file-editor/
├── app.py              # Main Streamlit application
├── text_utils.py       # Helper functions for text operations
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running Locally

```bash
streamlit run app.py
```

## Deployment to Streamlit Cloud

1. Push this repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app"
5. Select your repository, branch, and `app.py`
6. Click "Deploy"

## Usage

1. Upload a .txt file
2. Choose Read or Append mode
3. View file preview and statistics
4. Apply string transformations using the buttons
5. (Append mode only) Add extra text and save the edited file

## Requirements

- Python 3.7+
- Streamlit 1.28.0+