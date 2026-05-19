import torch
import torch.nn as nn

# Tiny vocabulary
vocab_size = 10

# Vector size
embedding_dim = 4

# Create embedding layer
embedding = nn.Embedding(vocab_size, embedding_dim)

# Example token IDs
input_tokens = torch.tensor([2, 5, 7])

# Convert tokens to vectors
output = embedding(input_tokens)

print("Input Token IDs:")
print(input_tokens)

print("\nEmbedding Vectors:")
print(output)

print("\nShape:")
print(output.shape)