# 🧠 CBRAIN CLI Demo

*A Python Command Line Interface for the CBRAIN Distributed Computing Platform*

## 📌 GSoC 2026 Proposal (INCF)

This project is a prototype implementation for **Google Summer of Code 2026** under the
**INCF (International Neuroinformatics Coordinating Facility)** organization.

It demonstrates a simplified version of a **Python-based CLI tool** for interacting with the
CBRAIN system.

---

## 🚀 Overview

CBRAIN is a distributed computing platform that allows researchers to:

* Access HPC & cloud resources
* Manage large datasets
* Run complex computational workflows

🔧 This CLI tool aims to:

* Replace repetitive web-based interactions
* Enable automation via terminal
* Support advanced workflows for power users

---

## ⚙️ Features (Demo Version)

* 🔐 User Authentication (mock login)
* 📂 File Listing (via mock API)
* ⬆️ File Upload (simulated)
* ⚙️ Job Submission
* 📊 Job Status Tracking
* 🎨 Rich CLI output (colored + structured)

---

## 🧱 Project Structure

```
cbrain-cli-demo/
│
├── cli.py
├── requirements.txt
├── config.json
│
├── commands/
├── services/
├── utils/
└── data/
```

✔️ Modular architecture:

* **commands/** → CLI commands
* **services/** → API layer
* **utils/** → helpers/config
* **data/** → mock backend

---

## 🖥️ Installation

```bash
git clone https://github.com/your-username/cbrain-cli-demo
cd cbrain-cli-demo
pip install -r requirements.txt
```

---

## ▶️ Usage

### 🔹 Login

```bash
python cli.py login
```

### 🔹 List Files

```bash
python cli.py list-files
```

### 🔹 Upload File

```bash
python cli.py upload test.txt
```

### 🔹 Run Job

```bash
python cli.py run-job job1
```

### 🔹 Check Status

```bash
python cli.py status job1
```

---

## 📸 Example Output

```
📂 Files:
- brain_scan_01.nii
- brain_scan_02.nii

⚙️ Running job: job1
✅ Job submitted

📊 Status: RUNNING
```

---

## 🧪 Prototype Details

This demo uses a **mock data layer** (`mock.json`) to simulate CBRAIN API responses.
It allows rapid prototyping without requiring full backend integration.

---

## 🔮 Future Work (GSoC Scope)

* 🔗 Integration with real CBRAIN APIs
* 🔐 Secure authentication (token/session-based)
* 📡 Remote execution support
* ⚡ Workflow automation via config files
* 🧩 Plugin-based CLI extensions
* 📊 Advanced monitoring & logging

---

## 🧠 Design Approach

The CLI follows a **modular and scalable architecture**:

* Separation of concerns (CLI vs API vs utils)
* Extensible command system
* Clean UX-focused terminal interface

---

## 🤝 Contribution

This repository is part of a GSoC proposal and is currently a prototype.
Further contributions and improvements will be aligned with the official project roadmap.

---

## 📚 References

* INCF
* CBRAIN GitHub Repository
* GSoC 2026

---

## 👨‍💻 Author

**Piyush Goel**
GSoC 2026 Applicant

---

⭐ If you find this project useful, consider starring the repository!
