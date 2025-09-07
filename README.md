# AI Home Appliance Recommender

This project is an AI-powered agent designed to recommend home appliances. It uses a **LangGraph** workflow to understand a user's request, scrape product data from Amazon, and then use the **Google Gemini** model to provide expert-level recommendations.

---

### A Note on Reliability: The Purpose of this Version

The scraper in this project is **left in its unreliable state**. It attempts to scrape Amazon.in directly, a task that is notoriously difficult due to sophisticated anti-bot measures.

**You should expect the scraper to fail most of the time.**

The primary goal of this repository is **not** to provide a working Amazon scraper. Instead, it is to showcase the **resilient agent architecture** built with LangGraph. The agent is designed to:
1.  Attempt to use an unreliable tool (the Selenium scraper).
2.  Detect when the tool has failed (i.e., returned no data).
3.  Gracefully terminate its process without crashing.
4.  Allow the user interface to report a helpful error message.

---

### Features (When the Scraper Succeeds)

*   **Natural Language Queries**: Ask for appliances in plain English (e.g., "television under 20000").
*   **Intent Classification**: The agent first determines if the query is relevant before proceeding.
*   **Live Web Scraping**: Launches a headless Chrome browser to fetch real-time product data from Amazon.
*   **AI-Powered Reasoning**: Uses Google's Gemini Pro model to analyze the scraped products and provide the top 3 recommendations with justifications.
*   **Resilient Workflow**: The LangGraph agent will not crash even if the scraper is blocked and returns no data.

### Visual Workflow

![Recommender Workflow](graph.png)

### How It Works: The Ideal Flow

1.  **Classify**: The agent uses an LLM to check if the user's query is about a home appliance.
2.  **Conditional Routing**: If the query is not relevant, the process stops. Otherwise, it proceeds.
3.  **Scrape**: The agent launches a Selenium-controlled headless browser, navigates to Amazon, and attempts to scrape the top search results.
4.  **Resilience Check**: After scraping, the agent checks if any products were actually found.
    *   **If YES**: It proceeds to the `recommend` step.
    *   **If NO**: It terminates the process immediately and safely.
5.  **Recommend**: The list of products is sent to the LLM, which is prompted to select the top 3 and provide its reasoning.
6.  **Format Output**: The recommendations are combined with the product details and sent to the user interface.

### Tech Stack

-   **Graph Orchestration**: LangGraph
-   **LLM Framework**: LangChain
-   **LLM Provider**: Google Gemini
-   **Web Scraping**: Selenium & WebDriver Manager
-   **Frontend**: Streamlit
-   **Data Validation**: Pydantic

## Demo

![Recommender Demo](demo.png)

### Setup and Installation

**Prerequisites:**
*   You must have **Google Chrome** installed on your system for Selenium to control.

**Steps:**

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/your-username/your-repository-name.git
    cd your-repository-name
    ```

2.  **Create a Virtual Environment:**
```bash
# For Windows
python -m venv venv
venv\Scripts\activate
```

3.  **Install Dependencies:**
```bash
pip install -r requirements.txt
```

4.  **Set Up Your API Key:**
    Create a file named `.env` in the root directory and add your Google API key:
    ```env
    GOOGLE_API_KEY="YOUR_GOOGLE_GEMINI_API_KEY_HERE"
    ```

### How to Run the Application

Once setup is complete, run the following command in your terminal:

```bash
streamlit run app.py
```

The first time you run it, `webdriver-manager` will download the correct Chrome driver. The web app will then open in your browser. 

**Remember to expect scraping failures.**

### Why the Scraper Fails

Directly scraping a major e-commerce site like Amazon is extremely difficult. They employ sophisticated anti-bot systems that can detect automated browsers by checking for:
-   **JavaScript Fingerprints:** Headless browsers have subtle differences from real user browsers.
-   **IP Reputation:** Repeated requests from the same IP address are quickly flagged.
-   **Behavioral Patterns:** Lack of realistic mouse movements, typing speed, and other human-like interactions.

