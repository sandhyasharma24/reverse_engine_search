📌 CUDAAI – Jewellery Reverse Image Search (CLIP-based)

This project is a Jewellery Reverse Image Search System built using OpenCLIP (ViT-B-32) and Streamlit.
It allows users to upload a jewellery image and find visually similar items based on design, shape, structure, and diamond pattern (color is not used).

📁 Project Folder Structure
CUDAAI/
│
├── app/
│   ├── app.py
│   ├── search_engine.py
│   ├── requirements.txt
│   ├── data/
│   │   └── jewellery_clip_embeddings.pt
│   ├── pages/
│   │   ├── 1_Search.py
│   │   ├── 2_About.py
│   │   └── 3_Feedback.py
│   └── uploads/
│
├── dataset/
│   ├── ring/
│   ├── earring/
│   ├── bracelet/
│   └── necklace/
│
└── README.md

🧠 How the System Works (Simple Explanation)

Jewellery images were converted into CLIP embeddings (512-dim vectors)

These embeddings are saved in:

app/data/jewellery_clip_embeddings.pt


During search:

User uploads an image

CLIP converts it into an embedding

Cosine similarity is calculated

Most similar jewellery images are returned

🖥️ System Requirements

OS: Windows 10 / 11

Python: 3.10 or 3.11 (recommended)

RAM: Minimum 8 GB

GPU: Optional (CPU works fine)

🛠️ Step-by-Step Setup Instructions
1️⃣ Download Project from Google Drive

Download the entire CUDAAI folder

Extract it to any location (e.g. Desktop)

2️⃣ Open Terminal in Project Folder

Navigate to:

CUDAAI/app


Open PowerShell / CMD in this folder.

3️⃣ (Optional but Recommended) Create Virtual Environment
python -m venv venv


Activate it:

venv\Scripts\activate


If activation is blocked, run PowerShell as Administrator and execute:

Set-ExecutionPolicy RemoteSigned

4️⃣ Install Dependencies
pip install -r requirements.txt


If pip is not recognized:

python -m pip install -r requirements.txt

5️⃣ Verify Dataset Location

Ensure dataset exists like this:

CUDAAI/dataset/ring/
CUDAAI/dataset/earring/
CUDAAI/dataset/bracelet/
CUDAAI/dataset/necklace/


Image filenames must match the names used during embedding creation.

6️⃣ Run the Application

From inside app/ folder:

streamlit run app.py


If Streamlit command is not recognized:

python -m streamlit run app.py

7️⃣ Open in Browser

Once started, open:

http://localhost:8501

🔍 How to Use the App

Open Search page

Select jewellery category:

ring

earring

bracelet

necklace

Upload a query image

Click Search Similar Images

Top similar jewellery images will be displayed

⚠️ Common Issues & Fixes
❌ Images not showing

✔ Ensure dataset images exist locally
✔ Folder names must match categories exactly

❌ FileNotFoundError (old /content/drive/...)

✔ This project runs locally only
✔ All paths are resolved from local dataset folder

❌ Streamlit connection error

✔ Ensure terminal is still running
✔ Refresh browser
✔ Restart with:

streamlit run app.py

📌 Important Notes

Dataset path is local

Embeddings file must remain inside:

app/data/jewellery_clip_embeddings.pt


If dataset changes, embeddings must be recreated