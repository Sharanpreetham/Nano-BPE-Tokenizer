# Inside the Tokenizer

![Banana shown as single bytes, then with both occurrences of a n merged](docs/cover.png)

Byte pair encoding from UTF-8 bytes to merged tokens. Step through pair counts, merge order and decoding, then compare the notebook exploration with production tokenizers.

**[Get the browser explorer](docs/index.html)** · **[Read the notebook](TOKENIZER.ipynb)** · **[See the project collection](https://github.com/Sharanpreetham/SharanPreetham)**

To run the browser explorer, download this repository and open `docs/index.html`. It uses small examples you can change and replay.

## What is implemented

`tokenizer.py` extracts the core algorithm into a dependency-free module. It learns merges, encodes new text using merge ranks and decodes back to the original UTF-8 string. The notebook also explores regex splitting and tiktoken.

## Run it

Use Python 3.12 in a virtual environment. From this repository's root:

```shell
python tokenizer.py --text "banana bandana banana" --merges 8
python -m unittest -v
```

The core command needs only the Python standard library. For the notebook, install `requirements.txt` and open it with JupyterLab.

## Evidence and limits

Tests cover Unicode round trips, empty input, unseen text, overlapping pairs, retraining, and the two-token merge boundary. Compression counts are computed from the entered text, not a claimed general benchmark.

The core tokenizer has no production vocabulary, special-token policy, or serialized model format. Notebook regex experiments are separate from the core BPE implementation.

<details>
<summary>Take one merge on banana</summary>

With the first-occurrence tie rule, the pair `a` followed by `n` is selected. Both instances become one token per pair, while decoding returns `banana`.

</details>

## Learning context

This is a learning implementation in the progression covered by Andrej Karpathy's [makemore](https://github.com/karpathy/makemore) and [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html). The repository demonstrates implementation practice and investigation; it is not presented as a novel architecture. External datasets and dependencies retain their own terms.
