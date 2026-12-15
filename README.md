🧠 Knowledge Graph-Based Enterprise Intelligence

An intelligent GraphRAG (Graph Retrieval-Augmented Generation) application powered by Google Gemini, LangChain, Neo4j and Streamlit.

This project allows users to upload enterprise documents, build a Knowledge Graph, and ask questions using natural language.

🚀 Project Overview

The Knowledge Graph-Based Enterprise Intelligence system combines Large Language Models (LLMs) with Knowledge Graphs to make enterprise information easier to understand and retrieve.

It uses Neo4j to store entities and relationships and Google Gemini to generate intelligent answers.

✨ Key Features

- 📄 Document Upload: Upload enterprise documents in PDF and TXT formats.
- 🧠 Knowledge Graph Construction: Build a knowledge graph from uploaded documents.
- 🔗 Neo4j Integration: Store and manage entities and relationships.
- 💬 AI-Powered Question Answering: Ask questions in natural language.
- 📊 Graph Statistics: View entities, relationships and document chunks.
- 🤖 Gemini Integration: Generate intelligent responses using Google's Gemini model.
- 🖥️ Interactive Interface: User-friendly Streamlit application.

🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- LangChain
- Neo4j AuraDB
- GraphRAG
- PyPDF

📂 Project Structure

Knowledge_Graph_Enterprise_Assistant/
│
├── app.py
├── graph_rag.py
├── schemas.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/knowledge-graph-enterprise-assistant.git

2. Navigate to the Project Folder

cd knowledge-graph-enterprise-assistant

3. Create a Virtual Environment

python -m venv .venv

4. Activate the Virtual Environment

Windows:

.venv\Scripts\activate

5. Install Dependencies

pip install -r requirements.txt

6. Configure Environment Variables

Create a ".env" file in the project directory and add your credentials:

GOOGLE_API_KEY=your_gemini_api_key

NEO4J_URI=your_neo4j_uri
NEO4J_USERNAME=your_neo4j_username
NEO4J_PASSWORD=your_neo4j_password

GEMINI_MODEL=gemini-2.5-flash

Important: Never upload your ".env" file or API credentials to GitHub.

7. Run the Application

streamlit run app.py

The application will open in your web browser.

📖 How to Use

1. Open the Streamlit application.
2. Upload your enterprise documents (PDF or TXT).
3. Click on Build Knowledge Graph.
4. Wait for document processing.
5. Ask questions about your uploaded documents.
6. Get AI-generated answers using the Knowledge Graph.

🔮 Future Improvements

- Advanced GraphRAG retrieval.
- Improved entity and relationship extraction.
- Better document processing.
- Enhanced knowledge graph visualization.
- Cloud deployment.

👨‍💻 Author

Dipayan Hazra

BCA Student | AI & Generative AI Enthusiast

GitHub: https://github.com/hazradipayan44-stack

---

⭐ If you find this project interesting, consider giving it a star!