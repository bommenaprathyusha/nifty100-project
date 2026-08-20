# 📈 Nifty100 Financial Intelligence Dashboard

<p align="center">

# 🚀 AI-Powered Stock Market Analytics Platform

### Real-Time Financial Analysis • KPI Engine • AI Insights • FastAPI • Streamlit

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-success)

</p>

---

# 🌐 Live Demo

### 🚀 Streamlit Dashboard

https://nifty100-financial-dashboard.streamlit.app/

### 💻 GitHub Repository

https://github.com/bommenaprathyusha/nifty100-project

---

# 📖 Project Overview

The **Nifty100 Financial Intelligence Dashboard** is an end-to-end financial analytics platform that enables users to explore, analyze, and compare Nifty100 companies using interactive dashboards, financial statements, valuation metrics, profitability ratios, cash flow analysis, and AI-powered investment insights.

Built with **FastAPI**, **Streamlit**, **SQLite**, **Pandas**, and **Plotly**, the application provides an intuitive interface for investors, students, and financial analysts.

---

# ✨ Key Features

## 📊 Financial Analytics

- Company Profile
- Profit & Loss Analysis
- Balance Sheet Analysis
- Cash Flow Analysis
- CAGR Analysis
- Growth Analysis
- Financial Ratios
- KPI Engine

---

## 📈 Market Intelligence

- Stock Screener
- Peer Comparison
- Sector Analysis
- Price Charts
- Market Capitalization
- Historical Performance

---

## 🤖 AI Financial Insights

- AI Financial Scorecard
- Company Strengths
- Risk Analysis
- Investment Recommendation
- Financial Health Score
- Valuation Analysis

---

# 🏗️ System Architecture

```text
                    User

                      │

              Streamlit Dashboard

                      │

         ┌────────────┴────────────┐

         │                         │

     FastAPI Backend         SQLite Database

         │                         │

         └────────────┬────────────┘

                      │

        Financial Analytics Engine

                      │

   KPI Engine • Valuation • NLP Insights

                      │

             Financial Data Sources
```

---

# 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| Language | Python 3.13 |
| Backend | FastAPI |
| Frontend | Streamlit |
| Database | SQLite |
| Data Analysis | Pandas |
| Visualization | Plotly |
| Testing | Pytest |
| Deployment | Streamlit Cloud |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```text
nifty100_project/

├── assets/
│   ├── home.png
│   ├── profile.png
│   ├── screener.png
│   └── ai_insights.png
│
├── src/
│   ├── analytics/
│   ├── dashboard/
│   ├── api/
│   ├── database/
│   └── utils/
│
├── tests/
│
├── db/
│   └── nifty100.db
│
├── reports/
│   └── pytest_report.html
│
├── docs/
│
├── requirements.txt
├── README.md
├── pytest.ini
└── app.py
```

---

## 🏠 Home Dashboard

![Home Dashboard](./assets/home.png)

## 👤 Company Profile

![Company Profile](./assets/profile.png)

## 🔍 Stock Screener

![Stock Screener](./assets/screener.png)

## 🤖 AI Financial Insights

![AI Insights](./assets/ai_insights.png)

---

# 📊 Dashboard Modules

- Home Dashboard
- Company Profile
- Financial Statements
- Profitability Ratios
- Leverage Ratios
- Cash Flow KPIs
- CAGR Analysis
- Valuation Dashboard
- Stock Screener
- AI Insights
- Reports
- API Status

---

# 📈 Financial KPIs

The platform calculates:

- Return on Equity (ROE)
- Return on Assets (ROA)
- Return on Capital Employed (ROCE)
- Net Profit Margin
- Operating Margin
- Debt-to-Equity Ratio
- Interest Coverage Ratio
- Asset Turnover
- Free Cash Flow
- CFO Quality Score
- CapEx Intensity
- FCF Conversion
- CAGR Growth

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/bommenaprathyusha/nifty100-project.git
```

Go into the project

```bash
cd nifty100-project
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the FastAPI backend

```bash
uvicorn src.api.main:app --reload
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

# 🧪 Testing

Run all tests

```bash
python -m pytest
```

Generate an HTML report

```bash
pytest --html=reports/pytest_report.html
```

---

# 📚 API Overview

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/companies` | List all companies |
| GET | `/company/{symbol}` | Company details |
| GET | `/financials` | Financial statements |
| GET | `/ratios` | Financial ratios |
| GET | `/cashflow` | Cash flow metrics |
| GET | `/valuation` | Valuation data |
| GET | `/insights` | AI insights |

---

# 🗄 Database

The application stores:

- Company Information
- Financial Statements
- Balance Sheets
- Profit & Loss Statements
- Cash Flow Statements
- Financial Ratios
- Market Data
- AI Analysis Results

Database:

```
db/nifty100.db
```

---

# 🚀 Future Enhancements

- Machine Learning Stock Prediction
- Portfolio Management
- Watchlist Feature
- Email Alerts
- Real-Time WebSocket Updates
- Portfolio Risk Analysis
- Dividend Tracker
- News Sentiment Analysis
- Mobile Responsive Dashboard
- Multi-language Support

---

# 👨‍💻 Developer

## **Bommena Prathyusha**

**B.Tech – Computer Science & Engineering (Data Science)**

Hyderabad Institute of Technology and Management (HITAM)

### GitHub

https://github.com/bommenaprathyusha

### LinkedIn

_Add your LinkedIn profile link_

---

# 📄 License

This project is licensed under the **MIT License**.

---

# ⭐ Support

If you like this project:

⭐ Star this repository

🍴 Fork it

📢 Share it

🤝 Contribute improvements

---

<p align="center">

### Built with ❤️ using Python, FastAPI, Streamlit & Plotly

</p>
