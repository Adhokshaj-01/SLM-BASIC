import os

current_dir = os.path.dirname(__file__)

file_path = os.path.join(current_dir, "sample.txt")

with open(file_path, "r") as f:
    # text = f.read()
    text = f.read()

print("Dataset:")
print(text)

words = text.split()

print("\nWords:")
print(words)

vocab = sorted(set(words))

print("\nVocabulary:")
print(vocab)
# 
word_to_id = {}

for idx, word in enumerate(vocab):
    word_to_id[word] = idx

print("\nWord to ID Mapping:")
print(word_to_id)

# 

sample_sentence = "hello ai"

encoded = []

for word in sample_sentence.split():
    encoded.append(word_to_id[word])

print("\nEncoded:")
print(encoded)