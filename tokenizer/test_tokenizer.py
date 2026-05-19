from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")
# text = "I love machine learning"
text = "मला AI आवडते"

tokens = tokenizer.encode(text)

decoded = tokenizer.decode(tokens)

print("Original Text:")
print(text)

print("\nToken IDs:")
print(tokens)

print("\nDecoded Back:")
print(decoded)

# 
