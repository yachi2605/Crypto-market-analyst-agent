# 🧠 Crypto Market Analysis Agent

A production-ready **AI-powered crypto market analyst** built with **LangGraph**, **OpenAI GPT-4**, and real-time data APIs. This agent autonomously retrieves live market data, analyzes crypto news, and maintains multi-turn conversational context—demonstrating practical AI agent engineering beyond simple chatbots.

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Latest-green.svg)](https://github.com/langchain-ai/langgraph)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-orange.svg)](https://openai.com/)

---

## 🎯 Project Overview

This agent simulates a junior crypto analyst by:

- **Understanding user intent** through natural language processing
- **Autonomously selecting tools** based on query requirements
- **Retrieving real-time data** from cryptocurrency and news APIs
- **Reasoning over multiple data sources** to provide comprehensive analysis
- **Maintaining conversation memory** across multiple turns

**Access Methods:**
- 🖥️ Command-line interface with persistent memory
- 🌐 Interactive Streamlit web application
- 🧪 Automated test suite for validation

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| **Autonomous Tool Selection** | Agent decides when to fetch market data vs. news based on user query |
| **Live Market Data** | Real-time cryptocurrency prices, volume, and market metrics |
| **News Aggregation** | Recent crypto-related headlines with source attribution |
| **Multi-Tool Reasoning** | Combines market data + news for comprehensive analysis |
| **Conversational Memory** | Remembers previously discussed assets using thread-based context |
| **Production Safety** | Token limits, error handling, and graceful API failure recovery |

---

## 🏗️ Architecture

The agent uses a **graph-based workflow** powered by LangGraph:

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ▼
┌──────────────┐
│  Assistant   │◄──┐
│  (Reasoning) │   │
└──────┬───────┘   │
       │           │
       ▼           │
   ┌───────┐      │
   │Tools? │      │
   └───┬───┘      │
       │          │
    ┌──┴──┐       │
    │ Yes │       │
    └──┬──┘       │
       │          │
       ▼          │
  ┌────────┐     │
  │ Tools  │─────┘
  │Execute │
  └────────┘
       │
    ┌──┴──┐
    │ No  │
    └──┬──┘
       │
       ▼
   ┌─────┐
   │ END │
   └─────┘
```

**Workflow Steps:**
1. User query received
2. Assistant analyzes intent and determines if external data needed
3. If required, invokes appropriate tools (market data, news, or both)
4. Tool results fed back to Assistant for interpretation
5. Structured response generated with context from previous turns
6. Conversation state persisted via thread ID

---

## 🛠️ Technology Stack

**Core Framework:**
- **LangGraph** - Agent orchestration and state management
- **LangChain** - Tool integration and message handling
- **OpenAI GPT-4.1** - Natural language understanding and reasoning

**Data Sources:**
- **FreeCryptoAPI** - Real-time cryptocurrency market data
- **NewsAPI** - Crypto-related news aggregation

**User Interfaces:**
- **Streamlit** - Interactive web application
- **Python CLI** - Terminal-based chat interface

---

## 📂 Project Structure

```
crypto-agent/
│
├── main.py                 # Core agent logic, tools, and LangGraph workflow
├── run_test.py            # Comprehensive test suite with execution traces
├── chat.py                # Interactive CLI with conversation memory
├── app.py                  # Web-based chat interface
├── requirements.txt       # Python dependencies
├── .env.                  # Environment variable template
├── .gitignore            # Git exclusions
└── README.md             # This file
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- OpenAI API key
- FreeCryptoAPI token
- NewsAPI key

### 1. Clone and Setup

```bash
# Clone repository
git clone https://github.com/yachi2605/Crypto-market-analyst-agent.git
cd Crypto-market-analyst-agent

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-your-openai-key
FREECRYPTO_TOKEN=your-freecrypto-token
NEWSAPI_KEY=your-newsapi-key
```


### 3. Run the Agent

**Option A: Test Suite**
```bash
python run_test.py
```
Validates tool selection, reasoning logic, and output structure.

**Option B: CLI Chat**
```bash
python chat.py
```
Interactive terminal session with persistent memory. Exit with `quit`, `exit`, or Ctrl+C.

**Option C: Web Interface**
```bash
streamlit run streamlit_app.py
```
Opens browser-based chat at `http://localhost:8501`

---

## 💬 Example Interactions

```
You: Show me five cryptocurrencies and their symbols

Agent: Here are five popular cryptocurrencies:
        
        Summary: Top 5 cryptocurrencies by market cap
        
        Data:
        1. Bitcoin (BTC) - $43,521.34
        2. Ethereum (ETH) - $2,287.56
        3. Solana (SOL) - $98.42
        4. Cardano (ADA) - $0.52
        5. Polkadot (DOT) - $7.21
        
        What it means: These represent the most liquid trading pairs...
        
        Next steps: Would you like detailed analysis on any specific asset?
```

```
You: Give me current data for BTC and explain the key metrics

Agent: [Calls get_crypto_data tool]
        
        Summary: Bitcoin (BTC) market analysis
        
        Data:
        • Price: $43,521.34 USD
        • 24h Volume: $28.4B
        • Market Cap: $851.2B
        • 24h Change: +2.3%
        
        What it means: Strong volume indicates healthy liquidity...
```

```
You: What about recent Ethereum news?

Agent: [Calls get_crypto_news tool with context from previous BTC discussion]
        
        Summary: 5 recent Ethereum headlines
        
        Data:
        1. "Ethereum ETF Sees Record Inflows" - CoinDesk
        2. "Vitalik Proposes Gas Fee Reduction" - Decrypt
        ...
```

---

## 🧪 Testing & Validation

The project includes comprehensive testing:

**Automated Tests** (`run_test.py`):
- Tool invocation accuracy
- Multi-tool coordination
- Response structure validation
- Memory persistence across turns
- Error handling for API failures

**Test Coverage:**
- ✅ Single tool queries (market data only)
- ✅ Single tool queries (news only)
- ✅ Multi-tool queries (data + news)
- ✅ Contextual follow-up questions
- ✅ Graceful degradation on API errors

---

## 🔒 Production Considerations

**Safety Measures:**
- Token limit enforcement on tool outputs (prevents context overflow)
- Explicit instructions against data fabrication
- Graceful API failure handling with user-friendly messages
- Input validation and sanitization

**Reliability:**
- Request timeout configuration
- Retry logic for transient failures
- Structured error logging
- Rate limit awareness

---

## 🎓 Learning Outcomes

This project demonstrates:

✅ **AI Agent Design** - Graph-based reasoning workflows beyond simple prompting  
✅ **Tool Integration** - Dynamic function calling with multiple external APIs  
✅ **State Management** - Persistent conversation memory using thread-based context  
✅ **Production Engineering** - Error handling, token management, safety constraints  
✅ **Full-Stack Development** - CLI, web UI, and automated testing  
✅ **API Integration** - Real-time data retrieval and processing  

---

## 🚧 Future Enhancements

- [ ] **Price Trend Visualization** - Historical charts with candlestick patterns
- [ ] **Sentiment Analysis** - NLP-based news sentiment scoring
- [ ] **Portfolio Tracking** - User-specific holdings and P&L calculation
- [ ] **Redis Caching** - Reduced API calls for frequently requested data
- [ ] **Docker Deployment** - Containerized application with docker-compose
- [ ] **Cloud Hosting** - Deploy to AWS/GCP with scalable architecture




## 👤 Author

**[Yachi Darji]**  

Developed as part of an  AI agents course to demonstrate production-grade agent design, multi-tool orchestration, and real-world LLM application development.


💼 [LinkedIn](https://www.linkedin.com/in/yachi-darji/)  
🐙 [GitHub](https://github.com/yachi2605)

---

## 🙏 Acknowledgments

- LangChain team for the agent framework
- OpenAI for GPT-4 API access
- FreeCryptoAPI and NewsAPI for data sources

---

**⭐ If you find this project helpful, please star the repository!**# Crypto-market-analyst-agent
