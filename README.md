# cs-intelligence-dashboard


An AI-powered Customer Success dashboard built with Python, Streamlit, and the Anthropic Claude API.

## What It Does

This tool gives CS leaders real-time visibility into their portfolio by combining data analysis with AI-generated account intelligence:

- **Health Scoring** — Calculates a 0–100 health score per account based on login recency, feature adoption, NPS, support ticket volume, and executive sponsor presence
- **Churn Risk Flagging** — Automatically segments accounts into High / Medium / Low risk tiers
- **Portfolio KPIs** — Live metrics for total ARR, average health score, and at-risk account count
- **Interactive Filters** — Slice the portfolio by tier, CSM owner, and churn risk
- **AI Account Summaries** — Claude API generates a concise account brief with health assessment, key risk factor, and recommended next action for any selected account

## Why I Built This

As a CS leader managing $23.5M+ ARR portfolios, I always wanted a single view that combined quantitative health signals with AI-assisted context. This is the kind of tool that would have helped me, or any CSM at Jellyfish, walk into a QBR prepared, or flag a renewal risk before it becomes a crisis. This is my working prototype of that vision.

## Tech Stack

- **Python** — Data generation and health score modeling
- **Pandas** — Data manipulation and filtering
- **Streamlit** — Interactive dashboard UI
- **Matplotlib** — Charts and visualizations
- **Anthropic Claude API** — AI-generated account summaries

## Setup
```bash
# Clone the repo
git clone https://github.com/D3Smee/cs-intelligence-dashboard.git
cd cs-intelligence-dashboard

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install pandas streamlit matplotlib anthropic python-dotenv

# Add your Anthropic API key
echo "ANTHROPIC_API_KEY=your-key-here" > .env

# Generate mock data
python generate_data.py

# Run the dashboard
streamlit run app.py
```

## Author

Derrick Smith — Customer Success & GTM Leader  
[LinkedIn](https://linkedin.com/in/dthesmith) | [Email](mailto:dsmith013@live.com)