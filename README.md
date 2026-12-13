# 🎬 CineMind AI – Movie Information Extractor

CineMind AI is an AI-powered movie information extraction application that converts unstructured movie descriptions into structured information using Large Language Models (LLMs).

Built using LangChain, Groq LLM, Pydantic, and Streamlit, the application extracts important movie details and presents them in a structured and user-friendly format.

## ✨ Features

- Extract movie titles and release years.
- Identify movie genres.
- Extract director and cast information.
- Retrieve movie ratings from provided descriptions.
- Generate concise movie summaries.
- Generate structured JSON output using Pydantic.
- Interactive web interface using Streamlit.
- Download extracted movie information as JSON.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and prompt management |
| Groq LLM | AI-powered information extraction |
| Pydantic | Structured output validation |
| Streamlit | Interactive web interface |
| JSON | Structured data representation |

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd CineMind-AI
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

### 5. Run the Application

```bash
streamlit run promptUI.py
```

## 🔄 How It Works

1. User enters an unstructured movie description.
2. LangChain PromptTemplate generates a structured prompt.
3. Groq LLM processes the movie description.
4. PydanticOutputParser parses and validates the LLM response.
5. Extracted movie information is displayed through Streamlit.
6. Users can view and download the structured JSON output.

## 📂 Project Structure

```text
CineMind-AI/
│
├── prompt.py
├── promptUI.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

**Note:** The `.env` file containing API credentials should never be uploaded to GitHub.

## 🚀 Future Enhancements

- Movie poster integration using TMDB API.
- AI-powered movie recommendations.
- RAG-based movie information retrieval.
- Integration with external movie databases.

## 👨‍💻 Author

Developed as a Generative AI learning project.

**Tech Stack:** Python | LangChain | Groq | Pydantic | Streamlit
