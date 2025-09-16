import google.generativeai as genai
from mcp_project.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

async def generate_sql(question: str, schema: dict) -> str:
    schema_text = "\n".join(
        [f"Table {t}: {', '.join([c for c, _ in cols])}" for t, cols in schema.items()]
    )
    prompt = f"""
    You are an expert SQL assistant.
    Database schema:
    {schema_text}

    Convert this question into a safe SQL SELECT query (PostgreSQL dialect).
    Question: {question}
    """
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)
    sql = response.text.strip().strip("```sql").strip("```")
    return sql

