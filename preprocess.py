import json
import os
import re

def pre_process_dictionary(input_file):
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Dictionary to hold words grouped by length: {len: {word: def}}
    sorted_buckets = {}

    # Since your data is a list: [ {"word": "def"}, {"word2": "def2"} ]
    for entry in data:
        # Each 'entry' is a dictionary with one or more word:def pairs
        for word, definition in entry.items():
            # Clean word to get actual character count
            clean_word = re.sub(r'[^a-zA-Z]', '', word).lower()
            length = len(clean_word)

            if length == 0:
                continue

            if length not in sorted_buckets:
                sorted_buckets[length] = {}
            
            sorted_buckets[length][word] = definition

    # Create directory for the output
    os.makedirs('dictionary_data', exist_ok=True)

    # Save each bucket
    for length, words in sorted_buckets.items():
        filename = f'dictionary_data/words_{length}.json'
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(words, f, indent=2)
        print(f"Created {filename} with {len(words)} words.")

if __name__ == "__main__":
    pre_process_dictionary('dictionary.json')