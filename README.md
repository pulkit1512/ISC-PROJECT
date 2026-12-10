# 🏥 SecureMed AI

### Chest X-ray classification with encrypted patient records

SecureMed AI is a college project that combines deep learning with information security. It lets a user create a fictional patient profile, upload a de-identified chest X-ray, choose a trained model, and optionally save the image and prediction as an encrypted record.

**[🌐 Open the live website](https://isc-project.onrender.com/)** · [Application details](website/README.md) · [Training notebook](SecureMed_AI/SecureMed_AI.ipynb)

> Educational demonstration only. Use fictional patient identities and de-identified images. Predictions are dataset classifications, not medical diagnoses. The demo uses temporary cloud storage, so accounts and records may disappear after a restart or redeployment.

## 💡 Why this project?

An image classifier is only one part of a medical-record application. The surrounding system must also decide who can access a record, protect stored information, detect tampering, and preserve a history of actions. SecureMed demonstrates these concerns together in a complete website.

## ✨ Features

| Patient workspace | Administrator dashboard |
| --- | --- |
| Registration and secure sign-in | Privately provisioned admin account |
| Encrypted fictional patient details | Activate or deactivate patient accounts |
| Custom CNN or ResNet18 model selection | Account search and status filters |
| JPEG/PNG upload validation | Model checkpoint availability |
| Prediction class and model score | Saved predictions grouped by model version |
| Explicit encrypted saving | Activity counts and audit outcome filters |
| Private saved-record history | Database and encrypted-image storage totals |

The administrator manages accounts and operational metadata. Admin privileges do **not** grant access to decrypted patient details, X-ray images, or individual prediction contents.

## 🔄 How it works

```mermaid
flowchart TD
    A[Project homepage] --> B[Register or sign in]
    B --> C[Complete fictional patient details]
    C --> D[Upload de-identified X-ray and choose model]
    D --> E[Backend verifies session, role and upload]
    E --> F[RGB conversion, 224 x 224 resize and normalization]
    F --> G[Custom CNN or ResNet18 inference]
    G --> H[Display predicted class and score]
    H --> I{User chooses to save?}
    I -- No --> J[Temporary encrypted draft expires]
    I -- Yes --> K[Ownership check, image deduplication and encryption]
    K --> L[(SQLite encrypted records)]
    L --> M[Authorized retrieval and integrity verification]
```

The training pipeline is separate: the notebook prepares the dataset, trains and evaluates models, and saves checkpoints. The website loads those checkpoints for inference; it does not train a model on each upload.

## 🧠 Models and dataset

| Model | Approach | Checkpoint |
| --- | --- | --- |
| Custom CNN | Four convolutional blocks and a binary classifier, trained from scratch | `SecureMed_AI/securemed_model.pth` |
| ResNet18 | ImageNet-pretrained frozen backbone with a trained binary classification head | `SecureMed_AI/securemed_resnet18.pth` |

Both models classify images into **NORMAL** and **PNEUMONIA**. Input images are converted to RGB, resized to **224 x 224**, and normalized using the selected checkpoint's configuration. A sigmoid score is compared with the checkpoint threshold. The score is not a calibrated probability of disease.

Patient symptoms, symptom duration, and medical history are stored with the profile; they are **not model inputs**.

Training uses the [Chest X-Ray Images (Pneumonia) dataset on Kaggle](https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia). The dataset stays in its dataset directory and is never bulk-imported into SQLite. The notebook contains the training procedure, evaluation outputs, and model comparison; consult those artifacts for experimental results.

## 🔐 Security and storage

- **Password protection:** Argon2id hashes; no recoverable plaintext passwords in the database.
- **Sessions:** expiring HttpOnly, SameSite cookies and CSRF protection for write requests; secure cookies for HTTPS hosting.
- **Access control:** backend checks authenticated identity, active status, role, and record ownership. Public signup creates patient accounts only.
- **Encrypted records:** AES-256-GCM protects profile contents, saved image bytes, and prediction payloads, with authenticated context and fresh nonces.
- **Integrity and deduplication:** SHA-256 verifies recovered image bytes. A patient-specific keyed lookup reuses duplicate images within an account without discarding prediction history.
- **Controlled uploads:** image-content, size and dimension validation. Default upload limit: 10 MB. Original saved image bytes are not recompressed.
- **Explicit saving:** uploading and predicting do not insert a saved image record. Unsaved drafts remain encrypted in server memory and expire after ten minutes.
- **Safe updates:** database transactions and profile version checks reject conflicting edits. New predictions receive separate records.
- **Audit metadata:** recorded actions include successful operations and denied access attempts, without logging medical payloads or passwords.

The database still contains ordinary account and operational metadata. Encryption does not make the whole database opaque, and audit logs are not tamper-proof against a host administrator.

## 📂 Repository structure

```text
ISC_PROJECT/
├── website/                       # Web application
│   ├── src/                       # React pages, components and styles
│   ├── api.py                     # FastAPI endpoints and authorization
│   ├── database.py                # SQLAlchemy database schema
│   ├── keys.py                    # Backend encryption-key handling
│   ├── manage_admin.py            # Private local admin provisioning
│   ├── test_api.py                # Functional and security checks
│   ├── alembic/                   # Database migrations
│   ├── requirements.txt           # Python backend dependencies
│   ├── package.json               # Frontend dependencies and scripts
│   └── vite.config.js             # React/Tailwind build and dev proxy
├── SecureMed_AI/                   # Model development and inference support
│   ├── SecureMed_AI.ipynb          # Training, evaluation and experiments
│   ├── research_support.py        # Shared inference and notebook helpers
│   ├── securemed_model.pth         # Custom CNN checkpoint
│   └── securemed_resnet18.pth      # ResNet18 checkpoint
├── archive/chest_xray/             # Local dataset; excluded from Git
├── .venv/                         # Local Python environment; excluded from Git
├── Dockerfile                     # Frontend build + CPU inference runtime
├── .dockerignore                  # Restricts the deployment build context
├── render.yaml                    # Free demonstration configuration
├── start.ps1                      # Local Windows launcher
└── README.md
```

Local runtime files such as `website/securemed_web.db` and `website/vault_key.dpapi` are excluded from Git. A legacy notebook demonstration database may also exist under `SecureMed_AI`; it is separate from the website database. Presentation artifacts may be present under `output/`.

## 💻 Run locally

Use **Python 3.13**, **Node.js 22**, npm, and Git. Run these PowerShell commands from the repository root:

```powershell
git clone https://github.com/pulkit1512/ISC-PROJECT.git
cd ISC-PROJECT
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch==2.8.0 torchvision==0.23.0 --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r website/requirements.txt
npm.cmd --prefix website ci
npm.cmd --prefix website run build
powershell -ExecutionPolicy Bypass -File .\start.ps1
```

Open **http://127.0.0.1:8000**. React and the API are served at the same address. The dataset is not needed for website inference; both trained checkpoints are needed.

The launcher creates a frontend build if none exists. After changing frontend source, run `npm.cmd --prefix website run build` again. Restart the server after backend changes.

For frontend development, keep the backend running and start Vite in a second terminal:

```powershell
npm.cmd --prefix website run dev
```

Vite forwards `/api` requests to the backend on port 8000.

### 🔑 Accounts and encryption keys

Patients register through **Create account**. Create the sole local administrator privately:

```powershell
.\.venv\Scripts\python.exe -B website/manage_admin.py
```

Use the same website sign-in page for both roles. There are no default admin credentials. Admin passwords must have at least 12 characters.

On Windows, the default encryption key is protected with Windows DPAPI. On Linux or cloud hosting, set `SECUREMED_ENCRYPTION_KEY` to a base64-encoded 32-byte random secret. Keep the secret outside source control and preserve it for as long as its encrypted records are needed. The app does not automatically load a `.env` file.

## 🚀 Deployment

The live demonstration is hosted at **https://isc-project.onrender.com/**. The root Dockerfile builds React and installs CPU-only PyTorch, then runs one FastAPI worker. The repository's Render configuration selects the free demonstration plan and temporary SQLite storage.

| Variable | Purpose |
| --- | --- |
| `SECUREMED_ENCRYPTION_KEY` | Base64-encoded 32-byte encryption secret |
| `SECUREMED_HTTPS` | Set to `1` for HTTPS hosting |
| `SECUREMED_DB_PATH` | Database location; demo uses `/tmp/securemed/securemed_web.db` |
| `SECUREMED_ADMIN_USERNAME` | Private startup admin username |
| `SECUREMED_ADMIN_PASSWORD` | Private startup admin password |
| `SECUREMED_MAX_UPLOAD_MB` | Optional upload limit; defaults to 10 |
| `SECUREMED_ORIGIN` | Optional public HTTPS origin for a custom domain |

Render's supplied `RENDER_EXTERNAL_URL` is used when no custom origin is configured. Admin environment credentials create an admin only when none exists; they do not reset an existing password or promote a patient account. Keep them in the hosting service's environment settings, never in frontend variables.

The demo can take time to start after inactivity and may lose records when restarted. Keep a local version ready for presentations. Run a single backend worker because unsaved drafts are process-local.

## ✅ Verification

```powershell
.\.venv\Scripts\python.exe -B website/test_api.py
npm.cmd --prefix website run build
```

The API checks use a disposable database and generated secrets. They exercise both actual checkpoints, session handling, CSRF protection, cross-patient denial, admin restrictions, encrypted saving, image deduplication, history preservation, profile version conflicts, tamper rejection, and dashboard statistics.

The API suite needs the local dataset sample under `archive/chest_xray/test/NORMAL/`. This is a test-fixture requirement, not a deployment requirement. The frontend build checks the production bundle; it does not replace a browser test.

## 🔬 Training and further work

Open `SecureMed_AI/SecureMed_AI.ipynb` to inspect or rerun training. Its setup cells describe research dependencies and dataset discovery. Training is separate from application startup and can replace checkpoint files, so preserve existing checkpoints when comparing new experiments.

Future improvements could include persistent hosted storage, external encrypted image storage, password recovery, stronger operational monitoring, and broader model evaluation. The current project is intended for learning and demonstration, not clinical deployment.

## Demo sample

The [sample folder](sample/) contains [one sample X-ray](sample/sample_xray.jpeg) and [fictional patient inputs with instructions](sample/sample_inputs.txt). Use these for your presentation. The fictional profile is unrelated to the person in the dataset image; the source label is NORMAL, but a model prediction may differ.
