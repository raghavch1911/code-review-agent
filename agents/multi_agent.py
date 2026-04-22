from langchain_ollama import ChatOllama

# Faster single-call reviewer
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

def fast_review(code):
    prompt = f"""
You are a senior software engineer and code reviewer.

Analyze this code quickly and give concise practical output.

Return exactly in this format:

SECURITY:
- ...

PERFORMANCE:
- ...

LOGIC:
- ...

IMPROVEMENTS:
- ...

FINAL DECISION:
- Safe / Needs Fixes

Rules:
- Be short and accurate
- Do not invent issues
- Mention only meaningful findings

Code:
{code[:2000]}
"""
    response = llm.invoke(prompt)
    return response.content