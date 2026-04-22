from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

def review_code(code_text):
    prompt = f"""
You are a senior software engineer and code auditor.

Analyze this code carefully.

Find:

1. HIGH severity issues
   (security bugs, crashes, critical logic bugs)

2. MEDIUM severity issues
   (bad practices, validation problems, performance issues)

3. LOW severity issues
   (style issues, naming, readability)

4. Improvements

Return output in clean format:

HIGH:
- ...

MEDIUM:
- ...

LOW:
- ...

IMPROVEMENTS:
- ...

Code:
{code_text[:4000]}
"""

    response = llm.invoke(prompt)
    return response.content