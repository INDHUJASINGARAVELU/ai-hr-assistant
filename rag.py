from langchain_community.llms import Ollama

# Load HR data
with open("hr_policy.txt", "r", encoding="utf-8") as f:
    data = f.read()

llm = Ollama(model="llama3")

def ask_hr(question):
    prompt = f"""
You are an HR assistant.

Answer based only on this HR policy:

{data}

Question: {question}
"""
    return llm.invoke(prompt)