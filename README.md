# RAG-Powered Complaint Analysis Chatbot

## 🎯 Project Overview

An intelligent complaint analysis system for **CrediTrust Financial** that transforms unstructured customer complaint data into actionable insights using Retrieval-Augmented Generation (RAG) technology.

### Business Context

CrediTrust Financial serves 500,000+ customers across East African markets with:
- Credit Cards
- Personal Loans  
- Savings Accounts
- Money Transfers

**Challenge**: Product managers, support teams, and compliance officers spend hours manually analyzing thousands of monthly complaints to identify trends and issues.

**Solution**: A RAG-powered chatbot that enables stakeholders to ask natural language questions and receive evidence-backed answers in seconds.

## 🚀 Key Features

- **Semantic Search**: Vector-based similarity search using FAISS/ChromaDB
- **Natural Language Queries**: Ask questions in plain English
- **Multi-Product Analysis**: Filter and compare across financial products
- **Evidence-Based Answers**: LLM-generated responses grounded in actual complaint narratives
- **Fast Insights**: Reduce trend identification from days to minutes

## 📊 Dataset

**Source**: Consumer Financial Protection Bureau (CFPB)

**Scope**: 
- 464K+ total complaints
- Focus on 4 product categories: Credit Cards, Personal Loans, Savings Accounts, Money Transfers
- Pre-built embeddings: 1.37M chunks using all-MiniLM-L6-v2 (384 dimensions)

**Data Files**:
- `data/raw/complaints.csv` - Full CFPB dataset
- `complaint_embeddings.parquet` - Pre-built embeddings for Tasks 3-4

## 📁 Project Structure

```
rag-complaint-analysis/
├── data/
│   ├── raw/                    # Original CFPB data
│   └── processed/              # Cleaned and filtered data
├── vector_store/               # FAISS/ChromaDB index
├── notebooks/
│   ├── 01_eda_and_preprocessing.ipynb
│   ├── 02_chunking_and_embedding.ipynb
│   ├── 03_rag_pipeline.ipynb
│   └── 04_evaluation.ipynb
├── src/
│   ├── preprocessing.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag_pipeline.py
├── tests/
├── app.py                      # Gradio/Streamlit UI
├── requirements.txt
└── README.md
```

## 🛠️ Installation

### Prerequisites
- Python 3.10+
- pip

### Setup

```bash
# Clone the repository
git clone <repository-url>
cd rag-complaint-analysis

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download spaCy model (if using)
python -m spacy download en_core_web_sm
```

## 📝 Tasks and Deliverables

### ✅ Task 1: Exploratory Data Analysis and Preprocessing
**Status**: Complete

**Deliverables**:
- [x] EDA notebook (`notebooks/01_eda_and_preprocessing.ipynb`)
- [x] Product distribution analysis
- [x] Narrative length analysis
- [x] Missing data handling
- [x] Text cleaning pipeline
- [x] Filtered dataset (`data/processed/filtered_complaints.csv`)

**Key Findings**:
- Analyzed 464K+ complaints across multiple financial products
- Filtered to target products with valid narratives
- Cleaned text by removing boilerplate, special characters, and normalizing format
- Generated visualizations for product distribution and narrative length

### 🔄 Task 2: Text Chunking, Embedding, and Vector Store Indexing
**Status**: Pending

**Objectives**:
- Implement text chunking strategy (500 chars, 50 char overlap)
- Generate embeddings using sentence-transformers
- Build FAISS/ChromaDB vector store
- Persist index for retrieval

### 🔄 Task 3: RAG Pipeline Development
**Status**: Pending

**Objectives**:
- Implement semantic search retrieval
- Integrate LLM for answer generation
- Build query processing pipeline
- Support multi-product filtering

### 🔄 Task 4: User Interface and Evaluation
**Status**: Pending

**Objectives**:
- Build Gradio/Streamlit chatbot interface
- Implement evaluation metrics
- Test with sample queries
- Document performance

## 🎯 Usage

### Running the Notebooks

```bash
# Start Jupyter
jupyter notebook

# Navigate to notebooks/ and run in order:
# 1. 01_eda_and_preprocessing.ipynb
# 2. 02_chunking_and_embedding.ipynb
# 3. 03_rag_pipeline.ipynb
# 4. 04_evaluation.ipynb
```

### Running the Chatbot (After Task 4)

```bash
# Launch the web interface
python app.py

# Access at http://localhost:7860
```

## 📊 Sample Queries

Once the chatbot is built, you can ask questions like:

- "Why are people unhappy with Credit Cards?"
- "What are the most common issues with Personal Loans?"
- "Show me complaints about Money Transfers in the last 6 months"
- "Compare complaint trends between Savings Accounts and Credit Cards"

## 🧪 Testing

```bash
# Run unit tests
pytest tests/

# Run with coverage
pytest --cov=src tests/
```

## 📈 Key Performance Indicators (KPIs)

1. **Speed**: Reduce trend identification from days → minutes
2. **Accessibility**: Enable non-technical teams to self-serve insights
3. **Proactivity**: Shift from reactive to proactive problem identification

## 🔧 Technical Stack

- **Data Processing**: pandas, numpy
- **Visualization**: matplotlib, seaborn
- **NLP**: nltk, spacy, sentence-transformers
- **Vector DB**: FAISS / ChromaDB
- **LLM Integration**: OpenAI API, LangChain
- **UI**: Gradio / Streamlit
- **Testing**: pytest

## 📚 Documentation

- [Task 1 Report](notebooks/01_eda_and_preprocessing.ipynb) - EDA findings and preprocessing steps
- [Implementation Notes](docs/implementation.md) - Technical decisions and architecture
- [API Documentation](docs/api.md) - RAG pipeline API reference

## 👥 Team

**Facilitators**:
- Kerod
- Mahbubah
- Filimon
- Smegnsh

## 📅 Timeline

- **Challenge Introduction**: Dec 31, 2025, 10:30 AM UTC
- **Interim Submission**: Jan 4, 2026, 8:00 PM UTC
- **Final Submission**: Jan 13, 2026, 8:00 PM UTC

## 🤝 Contributing

This is a training challenge project. For questions or issues, contact the facilitators.

## 📄 License

This project is for educational purposes as part of the KAIM training program.

---

**Built with ❤️ for CrediTrust Financial**
