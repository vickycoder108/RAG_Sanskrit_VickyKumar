📜 Sanskrit Document Retrieval-Augmented Generation (RAG) System
📌 Project Overview

This project implements a Retrieval-Augmented Generation (RAG) system for Sanskrit documents.
The system ingests Sanskrit text files, preprocesses and indexes them, and answers user queries in Sanskrit by retrieving the most relevant document passages.

The entire system is designed to run CPU-only, without GPU, deep learning frameworks, or external model dependencies, ensuring maximum compatibility and stability.

🎯 Objective

Build an end-to-end RAG pipeline for Sanskrit text

Support Sanskrit queries

Perform document retrieval efficiently

Operate fully on CPU

Ensure reproducibility and simplicity for academic evaluation

🏗️ System Architecture
User Sanskrit Query
        ↓
Query Vectorization (TF-IDF)
        ↓
Document Retriever
        ↓
Relevant Sanskrit Text Chunk
        ↓
Response Generation (Retrieval-Driven)

📁 Project Structure
RAG_Sanskrit_Vicky_Kumar/
│
├── code/
│   ├── app.py              # Main application entry point
│   ├── load_docs.py        # Document loader (.txt / .pdf)
│   ├── preprocess.py       # Text cleaning & chunking
│   ├── index_docs.py       # TF-IDF retriever
│   └── rag_pipeline.py     # RAG pipeline logic
│
├── data/
│   └── sanskrit.txt        # Sanskrit documents
│
├── README.md               # Project documentation
└── requirement.txt         # Python dependencies

🔧 Technologies Used

Python 3.14

Scikit-learn – TF-IDF vectorization

NumPy – numerical operations

PyPDF2 – PDF document support

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone <your-github-repo-url>
cd RAG_Sanskrit_Vicky_Kumar

2️⃣ Install Dependencies

Ensure you are in the project root directory (not inside code):

pip install -r requirement.txt

3️⃣ Run the Application
cd code
python app.py

🧪 Example Usage

After running the application, you will see:

✅ Sanskrit RAG System Ready (CPU Only)
📝 Enter Sanskrit Question:

Example Queries
शंखनादः शर्कराम् कथं नीतवान्?

कालीदासः कविं कथं सहायं कृतवान्?

वृद्धा कथं घण्टानादस्य भयम् नाशितवती?

📊 Key Features

✔ Sanskrit document ingestion
✔ Text preprocessing and chunking
✔ TF-IDF-based retrieval
✔ CPU-only execution
✔ No GPU / No deep learning dependency
✔ Modular and readable code

🚀 Why This Approach?

Stable on modern Python versions

Lightweight and fast

No authentication or internet dependency

Suitable for academic assignments and internship evaluations

Emphasizes retrieval quality, a core principle of RAG systems

📈 Future Enhancements

Add Sanskrit transliteration support

Integrate lightweight local language models

Improve answer generation quality

Add a web interface (Streamlit)

Support larger document collections

👤 Author

Vicky Kumar
B.Tech CSE
Gulzar Group of Institutes, Punjab

📜 License

This project is intended for academic and educational use.