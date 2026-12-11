# AI-Powered Industrial Chatbot
### An Intelligent Document-Based Question Answering System Using Retrieval-Augmented Generation (RAG)

**Developed by:** Mamta Prajapati  
**Academic Year:** 2026  
**Programming Language:** Python 3.11

---

## 1. Project Overview

The AI-Powered Industrial Chatbot is a document-based question-answering application designed to provide information related to industrial safety and machine maintenance.

The project uses Artificial Intelligence (AI), Natural Language Processing (NLP), Large Language Models (LLMs), and Retrieval-Augmented Generation (RAG) to answer user questions using information from a selected collection of industrial and technical documents.

Instead of relying entirely on the language model's general knowledge, the chatbot retrieves relevant information from its local knowledge base and uses the retrieved content to generate context-based responses.

The application provides an interactive web interface using Streamlit, allowing users to ask questions in natural language and receive answers along with their source document filenames.

## 2. Problem Statement

Industrial and technical information is often stored in multiple documents, including maintenance notes, safety instructions and equipment-related guides.

Finding specific information manually can be time-consuming.

This project aims to simplify information retrieval by developing an AI-powered chatbot that searches relevant industrial documents and provides understandable answers through a user-friendly interface.

## 3. Project Objectives

- Develop an intelligent industrial question-answering chatbot.
- Provide information about industrial safety and machine maintenance.
- Implement Retrieval-Augmented Generation (RAG).
- Extract and process information from TXT and PDF documents.
- Convert text into numerical embeddings.
- Store and retrieve relevant document information using FAISS.
- Integrate a Hugging Face language model for answer generation.
- Develop an interactive web interface using Streamlit.
- Display relevant source filenames with generated responses.
- Provide a fallback response when relevant information is not available in the knowledge base.

## 4. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| Hugging Face Transformers | Language model integration |
| FLAN-T5 Base | Context-based answer generation |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Converts text into 384-dimensional vectors |
| FAISS | Similarity-based vector search |
| Streamlit | Interactive chatbot web interface |
| PyTorch (CPU) | Model execution |
| PyPDF | PDF text extraction |
| NumPy | Numerical operations |
| VS Code | Development environment |

## 5. System Architecture

The chatbot follows a Retrieval-Augmented Generation (RAG) architecture.

### A. Document Processing and Indexing

1. Load industrial safety and machine maintenance documents.
2. Extract text from supported TXT and PDF files.
3. Divide extracted text into smaller overlapping chunks.
4. Generate numerical embeddings using Sentence Transformers.
5. Normalize the embeddings.
6. Store the embeddings in a FAISS vector index.
7. Save the corresponding text chunks and metadata in JSON format.

### B. Question Answering Process

1. The user enters a question through the Streamlit interface.
2. The question is converted into an embedding.
3. FAISS searches for the most relevant document chunks.
4. The top three retrieved chunks are selected.
5. Retrieved information is added to the language model prompt.
6. Hugging Face FLAN-T5 Base generates a context-based response.
7. The chatbot displays the answer and available source filenames.
8. If the best retrieval similarity score is below the configured threshold of 0.40, the chatbot returns a fallback message.

### System Workflow

User Question  
↓  
Streamlit Interface  
↓  
Question Embedding  
↓  
Sentence Transformer Model  
↓  
FAISS Similarity Search  
↓  
Relevant Document Retrieval  
↓  
Context-Based Prompt  
↓  
Hugging Face FLAN-T5 Base  
↓  
Generated Answer and Source Filename / Fallback Response

## 6. Key Features

- AI-powered question answering.
- Retrieval-Augmented Generation (RAG).
- Industrial safety information retrieval.
- Machine maintenance information retrieval.
- Semantic similarity-based document search.
- TXT and PDF document text extraction.
- Context-based answer generation.
- Source filename display.
- Fallback response for unsupported questions.
- Interactive Streamlit chatbot interface.
- Session-based conversation history.
- Clear conversation functionality.
- Dark industrial dashboard-style interface.

## 7. Project Folder Structure

```text
AI_Industrial_Chatbot/
│
├── app.py
├── README.md
├── requirements.txt
│
├── chatbot/
│   ├── document_loader.py
│   ├── embeddings.py
│   └── answer_generator.py
│
├── documents/
│   ├── machine_maintenance.txt
│   └── industrial_safety.txt
│
├── vector_store/
│   ├── index.faiss
│   └── chunks.json
│
├── screenshots/
│   ├── 01_homepage.png
│   ├── 02_chatbot_response.png
│   ├── 03_industrial_safety.png
│   └── 04_machine_maintenance.png
│
└── AI_Industrial_Chatbot_Project_Report.pdf
```

Note: The screenshots folder and PDF report are submission resources. The exact directory structure should match the files uploaded to this repository. The virtual environment folder is intentionally excluded.

## 8. Installation and Execution

### Prerequisites

- Python 3.11
- Visual Studio Code or another Python editor
- Internet connection for the initial model download
- Required Python libraries

### Step 1: Clone the Repository

```bash
git clone https://github.com/mamtapinfo19-star/AI-Industrial-Chatbot-Project.git
```

### Step 2: Navigate to the Project Folder

```bash
cd AI-Industrial-Chatbot-Project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the chatbot.

**Important:** The existing vector store files must be present in the expected location. The application requires the FAISS index and its corresponding JSON chunk metadata.

The first model loading process may take additional time because Hugging Face model files may need to be downloaded.

## 9. Testing and Results

The chatbot was tested with relevant industrial questions and unsupported questions.

| Test Question | Observed Result | Status |
|---|---|---|
| What causes motor overheating? | Retrieved relevant maintenance information and source filename. | Passed |
| What are the warning signs of motor overheating? | Returned the warning sign of unusually high motor temperature. | Passed |
| What is the price of an industrial robot? | Returned the fallback response. | Passed |
| What is the capital of France? | Returned the fallback response for an unrelated question. | Passed |
| What is preventive maintenance? | Additional test requiring verification. | To Verify |

The retrieval threshold is configured at 0.40. Similarity scores are retrieval measurements, not accuracy percentages.

## 10. Application Screenshots

Screenshots of the actual running application will be added here.

### Chatbot Homepage
![Chatbot Homepage](screenshots/01_homepage.png)

### Chatbot Response
![Chatbot Response](screenshots/02_chatbot_response.png)

### Industrial Safety Information
![Industrial Safety](screenshots/03_industrial_safety.png)

### Machine Maintenance Information
![Machine Maintenance](screenshots/04_machine_maintenance.png)

## 11. Project Report

The complete academic project report is available here:

[AI Industrial Chatbot Project Report (PDF)](AI_Industrial_Chatbot_Project_Report.pdf)

The report includes the project introduction, objectives, technologies, implementation process, RAG architecture, testing observations, limitations, future improvements and conclusion.

## 12. Limitations

- The knowledge base currently contains two sample industrial text documents.
- The language model has not been fine-tuned on an industrial dataset.
- The similarity threshold does not guarantee factual correctness.
- Answer quality depends on the available documents and retrieved information.
- The application has not been validated for real industrial machinery or operational decisions.

**Safety Disclaimer:** This project is an educational prototype. It should not be used as a substitute for manufacturer-approved maintenance procedures, workplace safety regulations or professional industrial safety guidance.

## 13. Future Scope

- Expand the knowledge base with reviewed industrial documents.
- Integrate additional approved equipment manuals.
- Improve document retrieval and answer-grounding validation.
- Enhance PDF extraction for tables, diagrams and scanned documents.
- Add user authentication and document upload functionality.
- Introduce feedback collection and controlled deployment.
- Explore multilingual support.
- Improve testing using a larger collection of verified questions.

## 14. Conclusion

The AI-Powered Industrial Chatbot demonstrates how Artificial Intelligence, Natural Language Processing, Hugging Face language models, vector databases and Retrieval-Augmented Generation can be combined to build an intelligent document-based question-answering system.

The project successfully demonstrates the workflow of document loading, text processing, embedding generation, FAISS-based retrieval, context-based answer generation and interactive chatbot development using Streamlit.

Through this project, practical knowledge was gained in Python programming, NLP, LLM integration, semantic search and AI application development.

## 15. Author Information

**Name:** Mamta Prajapati

**Project Title:** AI-Powered Industrial Chatbot Using Hugging Face Large Language Models

**Academic Year:** 2026

**Area of Interest:** Artificial Intelligence, Robotics, Natural Language Processing and Machine Learning.

**GitHub Profile:**  
https://github.com/mamtapinfo19-star

---

*Developed as an educational AI project.*
