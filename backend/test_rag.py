from rag import answer_question

result = answer_question(
    "What happens after termination?"
)

print("\nANSWER:\n")
print(result["answer"])