from dotenv import load_dotenv
from src.rag_pipeline import ask_question

load_dotenv()

print("RAG system ready")
print("Press 0 to exit")

while True:
    query = input("\nYou: ")

    if query == "0":
        break

    answer, docs = ask_question(query)

    print("\nAI:", answer)

    # show sources (small improvement)
    print("\nSources:")
    for doc in docs:
        print(doc.metadata)