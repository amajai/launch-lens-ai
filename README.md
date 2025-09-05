# 🚀 Launch Lens AI

**Launch Lens AI** is an AI-powered **startup idea validation platform** built with [LangChain](https://www.langchain.com/), [LangGraph](https://www.langchain.com/langgraph), [Tavily](https://tavily.com/), and [Streamlit](https://streamlit.io/).  
It helps entrepreneurs and innovators validate their startup ideas by researching markets, analyzing competitors, and generating comprehensive validation reports through an intuitive web interface.

![Launch Lens AI Screenshot](resources/screen.png)

---

## ✨ Features

- 🔎 **Real-time Market Research** – Fetches industry insights and trends using Tavily Search API
- 🏢 **Comprehensive Competitor Analysis** – Identifies competitors, strategies, and market positioning
- 📊 **Structured Validation Reports** – Provides detailed analysis with actionable insights
- 💾 **Conversation History** – Tracks validation history with session persistence
- 🎨 **Beautiful Web Interface** – Interactive Streamlit app with modern UI/UX
- ⚡ **Multi-LLM Support** – Works with OpenAI, Google Gemini, and other providers
- 🛠️ **Easy Configuration** – Simple environment-based setup

---

## 🎯 Validation Workflow

![Validation Workflow](resources/workflow.png)

The AI agent follows a systematic approach to validate startup ideas:
1. **Idea Analysis** - Structures and clarifies the startup concept
2. **Market Research** - Uses Tavily to gather real-time market data
3. **Competitor Analysis** - Identifies and analyzes competitive landscape
4. **Technical Assessment** - Evaluates feasibility and implementation requirements
5. **Business Model Validation** - Analyzes revenue streams and monetization
6. **Risk Assessment** - Identifies challenges and mitigation strategies
7. **Recommendations** - Provides actionable next steps and insights

---

## 📂 Project Structure

```
launch-lens/
├── streamlit_app.py           # Main Streamlit web application
├── launch_lens_agent.py       # Core validation agent with LangGraph
├── utils.py                   # LLM configuration and utilities
├── run_app.py                 # Application launcher script
├── main.py                    # Command-line interface
├── pyproject.toml             # UV package configuration
├── .env                       # Environment variables (API keys, configs)
├── .env.example               # Environment template
├── resources/
│   ├── screen.png             # Application screenshot
│   └── workflow.png           # Validation workflow diagram
└── README.md                  # Project documentation
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.13+
- [UV package manager](https://docs.astral.sh/uv/) (recommended) or pip

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/launch-lens.git
   cd launch-lens
   ```

2. **Install dependencies with UV:**
   ```bash
   uv sync
   ```
   
   Or with pip:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your API keys:
   ```env
   TAVILY_API_KEY=your_tavily_api_key_here
   GOOGLE_API_KEY=your_google_api_key_here
   # OR
   OPENAI_API_KEY=your_openai_api_key_here
   
   LLM_PROVIDER=google_genai
   LLM_MODEL=gemini-2.5-flash
   LLM_TEMPERATURE=0.1
   ```

4. **Run the Streamlit app:**
   ```bash
   # Using the launcher script (recommended)
   python run_app.py
   
   # Or directly with UV
   uv run streamlit run streamlit_app.py
   
   # Or with pip
   streamlit run streamlit_app.py
   ```
---

## 💡 Usage Examples

### Web Interface
1. Enter your startup idea in the text area
2. Click example ideas for inspiration
3. Hit "🚀 Validate My Idea" button
4. Review the comprehensive AI-generated analysis
5. Check validation history in the sidebar

### Command Line
```bash
# Run the command-line version
python launch_lens_agent.py
```

---

## 🔑 API Keys Setup

### Required APIs

1. **Tavily Search API** (for market research)
   - Sign up at [Tavily](https://app.tavily.com/)
   - Get your API key from the dashboard

2. **LLM Provider** (choose one):
   - **Google AI**: Get API key from [Google AI Studio](https://aistudio.google.com/)
   - **OpenAI**: Get API key from [OpenAI Platform](https://platform.openai.com/)

### Environment Configuration

Copy `.env.example` to `.env` and fill in your API keys:

```env
# Required: Tavily for web search
TAVILY_API_KEY=your_tavily_api_key_here

# LLM Provider (choose one)
GOOGLE_API_KEY=your_google_api_key_here
# OR
OPENAI_API_KEY=your_openai_api_key_here

# LLM Configuration
LLM_PROVIDER=google_genai  # or 'openai'
LLM_MODEL=gemini-2.5-flash  # or 'gpt-4o-mini'
LLM_TEMPERATURE=0.1
```

---

## 🛠️ Tech Stack

- **[LangChain](https://www.langchain.com/)** – LLM framework and tooling
- **[LangGraph](https://www.langchain.com/langgraph)** – Agent orchestration and state management
- **[Tavily](https://tavily.com/)** – Real-time web search and market research
- **[Streamlit](https://streamlit.io/)** – Interactive web application framework
- **[UV](https://docs.astral.sh/uv/)** – Fast Python package management
- **Multi-LLM Support** – OpenAI GPT, Google Gemini, and more

---

## 📊 Features Showcase

- ✅ **Beautiful UI** - Modern, responsive interface with animated elements
- ✅ **Real-time Analysis** - Live market research and competitor analysis
- ✅ **Structured Reports** - Clear, actionable validation insights
- ✅ **History Tracking** - Save and revisit previous validations
- ✅ **Multi-format Export** - Easy sharing and documentation
- ✅ **Fast Performance** - Optimized with UV and efficient caching
