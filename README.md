\# South India Sankranthi Sentiment Analysis



\## Project Overview



This project analyzes cultural, business, and agricultural sentiment related to the Sankranthi festival across five South Indian states:



\- Andhra Pradesh

\- Telangana

\- Tamil Nadu

\- Kerala

\- Karnataka



It uses Python, LangChain, and Google Gemini to process evidence, identify relevant business regions and information sources, consolidate sentiment, and generate structured JSON output.



\## Objectives



1\. Identify important festival-related business and agricultural regions.

2\. Identify websites and platforms that provide relevant business and cultural information.

3\. Analyze and consolidate available evidence.

4\. Classify sentiment into structured categories.

5\. Generate a structured JSON report.



\## Technologies Used



\- Python

\- LangChain

\- Google Gemini API

\- Pydantic

\- python-dotenv

\- JSON



\## Project Structure



```text

Sankranthi\_Sentiment\_Analysis/

│

├── main.py

├── config.py

├── regions.py

├── sources.py

├── prompts.py

├── schemas.py

├── analyzer.py

│

├── data/

│   └── sample\_data.json

│

├── output/

│   └── sentiment\_report.json

│

├── .env.example

├── .gitignore

├── requirements.txt

└── README.md

```



\## Installation



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd Sankranthi\_Sentiment\_Analysis

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



Activate it on Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Configure environment variables



Create your local `.env` file by copying `.env.example`.



Windows PowerShell:



```powershell

Copy-Item .env.example .env

```



Open `.env` and configure your own Google Gemini API key:



```env

GOOGLE\_API\_KEY=your\_google\_api\_key\_here

GEMINI\_MODEL=gemini-3.5-flash-lite

```



Never upload your actual `.env` file or API key to GitHub.



\### 5. Run the project



```bash

python main.py

```



The application processes the available evidence and generates a JSON report in the output directory.



\## Implementation Modules



| File | Responsibility |

|---|---|

| main.py | Application entry point |

| config.py | Environment configuration |

| regions.py | Festival-related regional information |

| sources.py | Relevant information source definitions |

| prompts.py | LLM prompt templates |

| schemas.py | Structured Pydantic output models |

| analyzer.py | LangChain and Gemini integration |



\## Data and Limitations



The included sample evidence is intended for demonstration and testing. Synthetic sample records must not be interpreted as verified real-world news, social media posts, or market observations.



The current implementation analyzes the evidence supplied to it. Listing a website as a potential information source does not mean the application automatically collects live data from that website.



Live data ingestion and automated source verification can be added in future development.



\## Security



\- API keys are loaded through environment variables.

\- `.env` is excluded using `.gitignore`.

\- `.env.example` provides a safe configuration template.

\- API credentials must never be committed to the repository.



\## Future Improvements



\- Integrate live data collection from reliable sources.

\- Add automated news and market data ingestion.

\- Improve regional sentiment analysis.

\- Add sentiment visualization dashboards.

\- Implement source validation and evidence tracking.



\## Author



Developed as a Python and Generative AI project using LangChain and Google Gemini.
