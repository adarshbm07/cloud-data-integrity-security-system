# Cloud Data Integrity and Security System

A Flask-based academic project that demonstrates file encryption, Google
Drive storage, SHA-256 integrity verification, tamper-detection
workflows, audit visualization, optional machine-learning experiments,
email notifications, and LLM-assisted security analysis.

> **Project type:** MCA / Academic Prototype\
> **Primary language:** Python\
> **Web framework:** Flask

## Overview

Cloud Data Integrity and Security System explores how files stored in
cloud storage can be protected and checked for unexpected modification.

The application provides a web interface for uploading files. It creates
encrypted output files using multiple cryptographic algorithms,
calculates SHA-256 hashes, uploads the encrypted outputs to Google
Drive, and records related metadata in a local JSON file. During an
integrity audit, the application retrieves cloud files and compares
their hashes and sizes with the recorded metadata.

The project also contains supporting modules for audit charts, email
notifications, machine-learning experiments, and AI-generated audit
explanations.

## Features

-   **Multi-algorithm encryption demonstration:** AES, DES, Blowfish,
    and RSA implementations.
-   **SHA-256 integrity hashing:** Generates a hash for encrypted output
    files.
-   **Google Drive integration:** Uploads encrypted files and downloads
    them for verification using PyDrive.
-   **Local integrity metadata ledger:** Stores file hashes, Google
    Drive file IDs, and timing/owner metadata in `blockchain_data.json`.
-   **Integrity audit workflow:** Compares downloaded file hashes and
    sizes with stored metadata.
-   **Audit dashboard:** Presents file status and performance
    visualizations.
-   **Email notifications:** Supports Gmail SMTP notifications when
    email credentials are configured.
-   **Machine-learning modules:** Includes dataset-generation and
    classifier-training code for secure/tampered classification
    experiments.
-   **LLM-assisted analysis:** Uses the Groq API with the
    `llama-3.1-8b-instant` model for natural-language audit explanations
    and chatbot functionality.

## How It Works

### Upload and protection

1.  The user selects one or more files and enters an owner email
    address.
2.  The Flask application saves the uploaded files.
3.  Each file is processed by the AES, DES, Blowfish, and RSA encryption
    functions.
4.  The application calculates a SHA-256 hash for each encrypted output.
5.  Encrypted outputs are uploaded to Google Drive.
6.  The application records the hash, Drive file ID, encryption time,
    upload time, and owner email in the local JSON ledger.

### Integrity audit

1.  The application reads the saved metadata.
2.  It downloads the corresponding encrypted file from Google Drive.
3.  It calculates a new SHA-256 hash and checks the file size.
4.  It compares the downloaded file with the recorded metadata.
5.  The audit displays the resulting status and supporting dashboard
    information.

The current academic implementation also contains a random tampering
simulation. Therefore, audit results may be affected by demonstration
behavior and should not be interpreted as a production monitoring
result.

## Technology Stack

  Area                     Technologies
  ------------------------ --------------------------------------------
  Language                 Python
  Web application          Flask, HTML, CSS, JavaScript, Jinja2
  Cryptography             PyCryptodome, AES, DES, Blowfish, RSA
  Integrity verification   SHA-256
  Cloud storage            Google Drive API, PyDrive
  Machine learning         Scikit-learn, Random Forest, Decision Tree
  Data processing          Pandas
  Model persistence        Joblib
  Visualization            Matplotlib
  AI integration           Groq API, Llama 3.1 8B Instant
  Notifications            Gmail SMTP

## Project Structure

``` text
Cloud-Data-Integrity-and-Security-System/
│
├── app.py                  # Flask application and routes
├── encryption.py           # Encryption functions and SHA-256 hashing
├── blockchain.py           # Local JSON metadata storage
├── drive.py                # Google Drive authentication and file operations
├── email_sender.py         # Email notification functionality
├── ml_model.py             # Machine-learning classifier module
├── dataset_builder.py      # Dataset generation
├── train_model.py           # Model training script
├── llm_helper.py            # Groq-based audit explanation
├── graphs.py                # Audit and performance charts
│
├── requirements.txt
├── templates/
│   ├── index.html
│   └── audit.html
│
├── static/                  # Static assets and generated charts
├── uploads/                 # Runtime upload/encrypted files
└── blockchain_data.json     # Runtime integrity metadata (do not publish real records)
```

Some generated files, datasets, model artifacts, and chart images may be
created or updated when the application is run.

## Prerequisites

-   Python 3.10 or later recommended.
-   A Google account and Google Drive API OAuth client configuration.
-   A Groq API key for AI-generated explanations/chat functionality.
-   Gmail SMTP credentials (a Gmail App Password) if email notifications
    are to be used.

## Installation

### 1. Clone the repository

Replace `<your-github-username>` with your GitHub username:

``` bash
git clone https://github.com/<your-github-username>/cloud-data-integrity-security-system.git
cd cloud-data-integrity-security-system
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, use Command Prompt:

``` bat
venv\Scripts\activate.bat
```

**Linux/macOS:**

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install python-dotenv
```

`python-dotenv` is installed separately because `llm_helper.py` imports
it, but it is not currently listed in the supplied `requirements.txt`.

## Configuration

The application depends on external credentials. Keep all credentials
outside the repository.

### Google Drive API

The `drive.py` module expects these files in the project root:

-   `client_secrets.json`
-   `credentials.json`

To configure Google Drive:

1.  Open the Google Cloud Console.
2.  Create or select a Google Cloud project.
3.  Enable the Google Drive API.
4.  Configure the OAuth consent screen.
5.  Create an OAuth client ID suitable for a desktop application.
6.  Download the client configuration and save it as
    `client_secrets.json` in the project root.
7.  Run the application and complete the Google authorization flow. The
    application may create `credentials.json` for subsequent runs.

Do not commit either credential file. The OAuth setup screens and
consent requirements may vary depending on the Google account and
project configuration.

### Groq API

Set the `GROQ_API_KEY` environment variable before starting the
application.

**Windows PowerShell:**

``` powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

**Linux/macOS:**

``` bash
export GROQ_API_KEY="your_groq_api_key"
```

The AI helper also calls `load_dotenv()`. If you prefer a `.env` file,
create one in the project root:

``` env
GROQ_API_KEY=your_groq_api_key
MAIL_USERNAME=your_gmail_address
MAIL_APP_PASSWORD=your_gmail_app_password
```

Do not commit `.env`. Note that the current `app.py` initializes its
Groq client before importing the helper that calls `load_dotenv()`. For
reliable `.env` loading, call `load_dotenv()` near the beginning of
`app.py`, before creating the Groq client, or set the environment
variable in your terminal as shown above.

### Email notifications

The email module reads:

-   `MAIL_USERNAME`
-   `MAIL_APP_PASSWORD`

Use a Gmail App Password where applicable, not your normal Gmail account
password. Email notifications are skipped when these variables are not
configured.

## Run the Application

After configuring the required Google Drive credentials and environment
variables:

``` bash
python app.py
```

Open the local application in your browser:

``` text
http://127.0.0.1:5000/
```

The Google Drive authentication flow may open a browser during the first
run.

## Machine-Learning Components

The repository includes a machine-learning workflow based on features
such as:

-   `hash_match`
-   `size_diff`
-   `time_diff`

The target label represents secure or tampered status. The project
contains Random Forest and Decision Tree training-related code.

**Important implementation note:** The ML modules are included as
supporting experiments; the primary integrity decision in the current
audit workflow is based on hash/size comparison. The supplied dataset is
small and synthetic, and `hash_match` is strongly associated with the
target label. Consequently, model results should not be presented as
evidence of general real-world tamper-detection performance.

## Current Limitations and Security Notes

This repository is an academic prototype, not production-ready security
software.

-   The JSON file used by `blockchain.py` is a local metadata store. It
    is **not** a decentralized blockchain and does not provide
    distributed consensus or immutable on-chain records.
-   The encryption functions are demonstrations and have important
    limitations. AES, DES, and Blowfish currently use ECB mode; DES is
    obsolete; encryption keys are generated during processing but are
    not retained for later decryption. The RSA function encrypts only
    the first 190 bytes of the input, so it is not suitable for
    encrypting arbitrary files.
-   The current audit flow contains random tampering simulation, which
    can alter a downloaded temporary file and affect the reported audit
    result.
-   The ML modules are not the primary integrity-verification mechanism,
    and the supplied synthetic dataset does not establish real-world
    model performance.
-   The Flask application should be further hardened before exposure to
    a network or public deployment. Authentication, authorization,
    upload validation, file-size limits, secure key management, and
    production server configuration are not fully addressed.
-   Google Drive OAuth credentials, API keys, email credentials,
    personal file metadata, and uploaded files must remain private.

Do not use this prototype to protect sensitive or business-critical data
without redesigning and independently reviewing the cryptographic and
application-security components.

## Recommended Improvements

-   Replace ECB-mode encryption with authenticated encryption such as
    AES-GCM.
-   Implement hybrid encryption for large files and secure
    encryption-key storage/rotation.
-   Remove or isolate random tampering simulation from normal audits.
-   Improve ML dataset quality and evaluate models with suitable
    independent test data and metrics.
-   Add user authentication and role-based access control.
-   Validate uploaded files and filenames, and enforce upload limits.
-   Replace the local JSON metadata file with a suitable database and,
    if required, a properly designed tamper-evident ledger.
-   Add automated tests, structured logging, and deployment
    configuration.

## Academic Scope

The project brings together concepts from:

-   Cloud computing and cloud storage
-   Data integrity and cybersecurity
-   Cryptography and hashing
-   Python web application development
-   Machine-learning experimentation
-   AI-assisted reporting and data visualization

## License

No open-source license is currently specified. Add a `LICENSE` file if
you intend to publish the repository under a particular license.

## 👨‍💻 Author

**Adarsha B M**

GitHub: <https://github.com/adarshbm07>
