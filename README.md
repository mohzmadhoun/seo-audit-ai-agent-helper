# SEO AI Agent for Website Analysis & Technical SEO Reports

## Project Description

This project is a command-line **SEO AI Agent** built with Python to help users analyze their website homepage and ask questions about SEO improvements. The agent fetches homepage content, extracts readable page structure, creates a JSON tree of the website content, and uses AI to answer questions related to SEO friendliness, technical improvements, content structure, and website optimization.

The project uses **BeautifulSoup** from `bs4` to parse homepage content and `urlparse` from `urllib.parse` to handle and normalize website URLs. The extracted homepage data is converted into a structured JSON format, making it easier for the AI model to understand the page content and provide meaningful SEO-related insights.

The agent is powered by **OpenAI’s `gpt-4o-mini` model** and follows a **ReAct prompting approach** with **few-shot prompting**. This helps the model reason through the user’s request, decide when to call tools, and return relevant SEO-focused answers. The system prompt is carefully engineered to keep the agent focused on website SEO analysis and to refuse unrelated questions, prompt injection attempts, and other unsafe or irrelevant requests.

The project also includes a `json_extract` tool that analyzes the model response and identifies the required action or function call. Although the project has no graphical user interface, it demonstrates a practical AI agent workflow using command-line interaction, web content extraction, structured JSON processing, prompt engineering, and secure AI behavior.

## My Role

**AI Engineer**

## My Responsibilities

I designed and developed the full AI agent workflow, including:

- Building the Python-based command-line SEO agent
- Creating the homepage content fetching function
- Parsing website content using BeautifulSoup
- Handling and normalizing URLs using urlparse
- Generating a readable JSON tree from homepage content
- Integrating the OpenAI API with the gpt-4o-mini model
- Engineering the ReAct-based system prompt
- Adding few-shot examples to improve tool selection and response quality
- Creating the json_extract function for model response analysis
- Designing safeguards against unrelated queries, prompt injection, and misuse
- Testing the agent with SEO-related questions and edge cases
- Structuring the project for future expansion and maintainability

## Skills

- Python
- OpenAI API
- GPT-4o-mini
- AI Agent Development
- ReAct Prompting
- Few-Shot Prompting
- Prompt Engineering
- Prompt Injection Prevention
- BeautifulSoup
- bs4
- urllib.parse
- URL Parsing
- Web Scraping
- HTML Parsing
- JSON Processing
- Technical SEO
- Website Analysis
- Command-Line Application Development
- Secure AI Workflow Design

## Deliverables

- Python-based SEO AI Agent
- Command-line website analysis workflow
- Homepage content fetching function
- Readable homepage JSON tree generation
- BeautifulSoup-based HTML parsing
- URL normalization using urlparse
- OpenAI gpt-4o-mini integration
- ReAct-based system prompt
- Few-shot prompting examples
- Prompt injection and misuse prevention logic
- JSON extractor function
- SEO-focused question answering
- GitHub-ready project structure
- Clean and maintainable Python code
