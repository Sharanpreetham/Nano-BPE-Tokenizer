Overview
Neural networks cannot process raw English text; they require numbers. While basic character-level models use simple string-to-integer dictionaries, modern Large Language Models (like GPT-4) rely on highly compressed subword vocabularies.

This repository explores the tokenization pipeline by implementing Byte Pair Encoding (BPE) from the ground up.

🚧 Current Status: Work in Progress 🚧
This notebook is an active scratchpad for understanding tokenization mechanics. Currently, the implementation covers the foundational BPE algorithm, but is still being expanded to fully match production-level tokenizers.

Key Features Explored
UTF-8 Byte Encoding: Translating raw strings into their foundational byte representations.

Iterative Merging: Calculating the frequency of adjacent byte pairs and recursively merging the most common pairs into new, single tokens to shrink the sequence length.

Compression Analytics: Tracking the exact sequence reduction and calculating the compression ratio achieved by the custom vocabulary.

Regex Pre-Tokenization: Analyzing the specific regular expressions used in models like GPT-2 and GPT-4 to split text before applying BPE, which prevents suboptimal merges across distinct word boundaries.

Industry Comparisons: Utilizing OpenAI's tiktoken library (specifically cl100k_base) to benchmark the custom implementation against production standards.

Next Steps
Exploring the sentencepiece library for advanced subword tokenization strategies.

Exporting the finalized custom vocabulary to integrate with a PyTorch language model, replacing basic character-level encoding with dense subword tokens.
