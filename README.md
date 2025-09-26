# LinkLens 🔍

**An AI-Powered URL Content Analyzer and Question-Answering System**

LinkLens is a Streamlit-based web application that allows users to extract, analyze, and query content from multiple URLs using advanced AI technology. Simply provide URLs, and LinkLens will process the content to answer your questions with cited sources.

![Python](https://img.shields.io/badge/python-v3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-v1.22.0-red.svg)
![LangChain](https://img.shields.io/badge/langchain-v0.0.284-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

- 📄 **Multi-URL Processing**: Analyze content from up to 3 URLs simultaneously
- 🤖 **AI-Powered Q&A**: Ask questions about the content using OpenAI's language models
- 🔍 **Vector Search**: Advanced semantic search using FAISS vector database
- 📚 **Source Citations**: Get answers with proper source references
- 💾 **Persistent Storage**: Save processed content for future queries
- 🚀 **Real-time Processing**: Live updates during content processing
- 🎯 **User-Friendly Interface**: Clean Streamlit web interface

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **AI/ML**: OpenAI GPT, LangChain
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **Document Processing**: Unstructured
- **Environment Management**: python-dotenv
- **Text Processing**: RecursiveCharacterTextSplitter

## 📋 Prerequisites

- Python 3.10 or higher
- OpenAI API key
- Internet connection for URL processing

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/amalvj7/LINKLENS.git
   cd LINKLENS
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv env
   # On Windows
   env\Scripts\activate
   # On macOS/Linux
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 🎯 Usage

1. **Start the application**
   ```bash
   streamlit run main.py
   ```

2. **Access the web interface**
   Open your browser and navigate to `http://localhost:8501`

3. **Process URLs**
   - Enter up to 3 URLs in the sidebar
   - Click "press here to process the url"
   - Wait for the processing to complete

4. **Ask Questions**
   - Once processing is complete, enter your question in the main interface
   - Get AI-powered answers with source citations

## 📁 Project Structure

```
LINKLENS/
├── main.py                    # Main Streamlit application
├── requirements.txt           # Python dependencies
├── .env                      # Environment variables (create this)
├── .gitignore               # Git ignore rules
├── README.md                # Project documentation
├── env/                     # Virtual environment (auto-generated)
└── vector_store_openai.pkl  # Cached vector store (auto-generated)
```

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | 1.22.0 | Web interface framework |
| langchain | 0.0.284 | LLM orchestration framework |
| openai | 0.28.0 | OpenAI API client |
| faiss-cpu | 1.7.4 | Vector similarity search |
| unstructured | 0.9.2 | Document processing |
| python-dotenv | 1.0.0 | Environment variable management |
| tiktoken | 0.4.0 | Token counting for OpenAI |

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes |

### Application Settings

You can modify these settings in `main.py`:
- **Chunk Size**: Default 1000 characters for text splitting
- **URL Limit**: Currently supports up to 3 URLs
- **Separators**: Text splitting on paragraphs, sentences, etc.

## 🎨 How It Works

1. **URL Loading**: Uses `UnstructuredURLLoader` to fetch content from provided URLs
2. **Text Processing**: Splits content into manageable chunks using `RecursiveCharacterTextSplitter`
3. **Vectorization**: Converts text chunks to embeddings using OpenAI's embedding model
4. **Storage**: Stores vectors in FAISS database for efficient similarity search
5. **Querying**: Uses `RetrievalQAWithSourcesChain` to find relevant content and generate answers

## 🚨 Troubleshooting

### Common Issues

**Import Errors**
```bash
ModuleNotFoundError: No module named 'langchain.vectorstore'
```
- Solution: Ensure you're using the correct import paths (fixed in current version)

**API Key Errors**
```bash
Did not find openai_api_key
```
- Solution: Check your `.env` file and ensure `OPENAI_API_KEY` is properly set

**URL Processing Fails**
- Ensure URLs are accessible and contain readable content
- Check internet connection
- Some sites may block automated access

## 📈 Future Enhancements

- [ ] Support for more URL formats (PDFs, documents)
- [ ] Batch processing of multiple URL sets
- [ ] Chat history and conversation memory
- [ ] Export functionality for Q&A sessions
- [ ] Support for different AI models
- [ ] Enhanced error handling and validation
- [ ] User authentication and session management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [OpenAI](https://openai.com/) for the powerful language models
- [LangChain](https://langchain.com/) for the excellent LLM framework
- [Streamlit](https://streamlit.io/) for the amazing web app framework
- [Facebook Research](https://github.com/facebookresearch/faiss) for FAISS vector search

## 📞 Support

If you encounter any issues or have questions:
- Create an issue in this repository
- Check the troubleshooting section above
- Review the LangChain and Streamlit documentation

---

**Made with ❤️ by [Amal](https://github.com/amalvj7)**

*LinkLens - See through URLs with AI-powered clarity*