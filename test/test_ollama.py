from langchain_ollama import OllamaLLM
print("Success")

llm = OllamaLLM(

        model="llama3.1:8b"

)


response = llm.invoke(

        "Hello"

)


print(response)