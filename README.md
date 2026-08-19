# FastAPI + LangChain Project

A project to master the fundamentals of FastAPI, integrate it with the LangChain framework, and build an agentic project.

## Features

- **FastAPI Core**: Standard REST API setup with routers, request schemas (Pydantic), and utility handlers.
- **Product Management**: Endpoints to fetch all products, retrieve a single product by ID, and create new products.
- **LangChain & Agents Integration**: Planned/upcoming integration of agentic workflows and LangChain-based utilities.

## Project Structure

```
├── main.py                 # Application entry point
├── requirements.txt        # Python dependency specifications
├── src/
│   ├── data/               # Data files/storage
│   ├── dto/                # Data Transfer Objects / Pydantic schemas
│   ├── routes/             # FastAPI routers/endpoints (e.g., productRoute.py)
│   └── utils/              # Utility helper functions
└── .gitignore              # Files ignored by Git
```

## Getting Started

### Prerequisites

- Python 3.8+

### Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yarnagulagauravdeep-cyber/FastAPI-project.git
   cd FastAPI-project
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the server**:
   ```bash
   uvicorn main:app --reload
   ```

   The server will start at `http://127.0.0.1:8000`. You can access:
   - Root home check: `http://127.0.0.1:8000/home`
   - Interactive docs (Swagger): `http://127.0.0.1:8000/docs`
