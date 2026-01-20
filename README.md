# 📊 Trading Data Assistant

An AI-powered chatbot built with **Streamlit** and **Agno AI Agent** that helps you analyze holdings and trades data using natural language queries.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🌟 Features

- **Natural Language Queries**: Ask questions about your trading data in plain English
- **Holdings Analysis**: View portfolio holdings, filter by security type, analyze P&L
- **Trade Analysis**: Search trades by type, security, portfolio, counterparty, and more
- **Fund Performance**: Get YTD, MTD, QTD performance rankings
- **Interactive Chat Interface**: Beautiful Streamlit-based chat UI with conversation history
- **30+ Data Tools**: Comprehensive set of filtering and analysis tools

## 📁 Project Structure

```
propertyLoopTask/
├── app.py              # Main Streamlit web application
├── task.py             # CLI-based agent (alternative interface)
├── data_Tool.py        # All data analysis tools (30+ functions)
├── holdings.csv        # Portfolio holdings data
├── trades.csv          # Trade transactions data
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone [<your-repo-url>](https://github.com/pawan941394/trading-rag-assistant.git)
   cd propertyLoopTask
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**
   
   Update the API key in `app.py` (line 70) with your own OpenAI API key:
   ```python
   api_key="your-api-key-here"
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   
   Navigate to `http://localhost:8501` in your web browser.

## 💬 Usage Examples

Here are some example queries you can ask:

### Holdings Queries
- "Show me all holdings"
- "What holdings do I have in the Garfield portfolio?"
- "Show me all equity holdings"
- "What are the top 10 holdings by market value?"
- "Show me the P&L for all holdings"

### Trade Queries
- "Show me all trades"
- "What trades were made for MSFT?"
- "Show me all Buy trades"
- "Get trades by counterparty Goldman Sachs"

### Fund Performance
- "Which fund performed best this year?"
- "Show me fund performance YTD"
- "Compare Garfield and Heather fund performance"
- "What are the worst performing funds?"

### General
- "Give me a summary of all holdings"
- "What columns are available in the trades file?"
- "Search for AAPL across all data"

## 🛠️ Available Data Tools

### Holdings Tools
| Tool | Description |
|------|-------------|
| `get_all_holdings` | Retrieve all holdings (with limit) |
| `get_holdings_by_portfolio` | Filter holdings by portfolio name |
| `get_holdings_by_security` | Filter holdings by security/ticker |
| `get_holdings_by_security_type` | Filter by security type (Equity, Bond, etc.) |
| `get_holdings_summary` | Get summary statistics |
| `get_top_holdings_by_value` | Top N holdings by market value |
| `get_holdings_pnl` | Get P&L data (DTD, MTD, QTD, YTD) |

### Fund Performance Tools
| Tool | Description |
|------|-------------|
| `get_fund_performance_ytd` | Year-to-date performance ranking |
| `get_fund_performance_mtd` | Month-to-date performance ranking |
| `get_fund_performance_qtd` | Quarter-to-date performance ranking |
| `get_top_performing_funds` | Top N performing funds |
| `get_worst_performing_funds` | Bottom N performing funds |
| `compare_fund_performance` | Compare two funds head-to-head |

### Trade Tools
| Tool | Description |
|------|-------------|
| `get_all_trades` | Retrieve all trades (with limit) |
| `get_trades_by_type` | Filter by trade type (Buy/Sell) |
| `get_trades_by_security` | Filter trades by security |
| `get_trades_by_portfolio` | Filter trades by portfolio |
| `get_trades_by_security_type` | Filter by security type |
| `get_trades_summary` | Get summary statistics |
| `get_top_trades_by_value` | Top N trades by value |
| `get_trades_by_counterparty` | Filter by counterparty |
| `get_trades_by_custodian` | Filter by custodian |

### Advanced Filter Tools
| Tool | Description |
|------|-------------|
| `filter_holdings` | Flexible column-based filtering |
| `filter_holdings_exact` | Exact match filtering |
| `filter_holdings_multiple` | Multi-condition filtering |
| `filter_trades` | Flexible trade filtering |
| `filter_trades_exact` | Exact match trade filtering |
| `filter_trades_multiple` | Multi-condition trade filtering |
| `search_everywhere` | Search across all data files |
| `search_by_ticker` | Search holdings & trades by ticker |
| `get_portfolio_overview` | Complete portfolio overview |

## 📊 Data Files

### holdings.csv
Contains portfolio holdings with columns like:
- `PortfolioName` - Name of the portfolio/fund
- `SecName` - Security name/ticker
- `SecurityTypeName` - Type of security (Equity, Bond, etc.)
- `Qty` - Quantity held
- `Price` - Current price
- `MV_Base` - Market value
- `PL_DTD`, `PL_MTD`, `PL_QTD`, `PL_YTD` - Profit/Loss metrics

### trades.csv
Contains trade transactions with columns like:
- `TradeType` - Buy/Sell
- `PortfolioName` - Portfolio name
- `SecName` - Security name
- `SecurityTypeName` - Security type
- `Counterparty` - Trade counterparty
- `Custodian` - Custodian name
- Trade value and quantity fields

## 🔧 Alternative CLI Interface

For command-line usage, you can run `task.py`:

```bash
python task.py
```

This provides a simple terminal-based interface for the same functionality.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Built with [Agno AI Agent Framework](https://github.com/agno-ai/agno)
- UI powered by [Streamlit](https://streamlit.io/)
- AI by [OpenAI](https://openai.com/)

---

<p align="center">
  Made with ❤️ for Trading Data Analysis
</p>
