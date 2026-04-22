from langchain_ollama import ChatOllama

# Optimized for faster PR review
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

def review_merge(diff_text):
    prompt = f"""
You are a senior Pull Request reviewer.

Review this code diff quickly and realistically.

Rules:
1. APPROVE if changes are safe, improve readability, or add harmless checks.
2. REJECT only for real critical issues:
   - runtime crash
   - security risk
   - broken logic
   - breaking functionality
3. Do NOT invent problems.
4. Keep answer short.

Return exactly:

STATUS: APPROVE or REJECT

ISSUES:
- ...

RECOMMENDATION:
- ...

DIFF:
{diff_text[:1500]}
"""
    response = llm.invoke(prompt)
    return response.content