# 📄 Resume Evolution Analyzer

A Streamlit-based application that compares two versions of a resume (old vs new) and analyzes how the resume has evolved over time.  
The app provides an **improvement score** and highlights **missing or newly required skills**, helping users understand how their resume has improved and what can be added further.

## 🔍 Problem Statement

Most resume analysis tools only give a static ATS score for a single resume.  
They do not track **growth over time**.

**Resume Evolution Analyzer** focuses on:
- How a resume has improved
- What skills were added or are still missing
- A clear numerical improvement score


## ✨ Features

- 📂 Upload **Old Resume** and **New Resume**
- 📄 Supports multiple formats:
  - PDF
  - JSON
  - Images (PNG, JPG, JPEG)
- 📈 Calculates an **Improvement Score**
- 🧠 Detects **Missing Skills**
- ⚡ Simple & interactive **Streamlit UI**


## 🛠️ Tech Stack

- **Python**
- **Streamlit** – Frontend UI
- **NLP (Basic text processing)** – Resume comparison
- **Modular Architecture** (utils folder)


## 📁 Project Structure
resume_analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
└── utils/
├── init.py
├── file_parser.py
└── analyzer.py



## ▶️ How It Works

1. User uploads an **old resume** and a **new resume**
2. `file_parser.py` extracts text from both files
3. `analyzer.py` compares:
   - Content changes
   - Skill additions/removals
4. The app displays:
   - 📈 Improvement Score
   - 🧠 Missing Skills


## 🧪 Sample Output

- **Improvement Score:** `78 / 100`
- **Missing Skills:**  
  - SQL  
  - Docker  
  - Cloud Basics  

## ▶️ How It Works

1. User uploads an **old resume** and a **new resume**
2. `file_parser.py` extracts text from both files
3. `analyzer.py` compares:
   - Content changes
   - Skill additions/removals
4. The app displays:
   - 📈 Improvement Score
   - 🧠 Missing Skills



## 🧪 Sample Output

- **Improvement Score:** `78 / 100`
- **Missing Skills:**  
  - SQL  
  - Docker  
  - Cloud Basics  



