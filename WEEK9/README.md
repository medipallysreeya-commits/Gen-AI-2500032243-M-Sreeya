# BERT vs GPT-2: Real Attention Visualization

## Description
This project demonstrates and compares the attention mechanisms of two popular Transformer-based models: **BERT and GPT-2**. It uses PyTorch and Hugging Face Transformers to extract actual post-softmax attention weights from both models and visualize them using heatmaps.

Users can enter any sentence, and the program tokenizes the input, extracts attention weights from the final Transformer layer, and generates attention heatmaps for a selected attention head.

The visualization helps understand how different tokens focus on one another during the attention process.

## Objectives
- Understand the attention mechanism in Transformer models.
- Extract actual attention weights from BERT and GPT-2.
- Visualize attention patterns using heatmaps.
- Compare bidirectional and causal attention mechanisms.
- Understand how different attention heads capture token relationships.

## Technologies Used
- **Python** – Programming language.
- **PyTorch** – Deep learning framework.
- **Hugging Face Transformers** – Loading pretrained BERT and GPT-2 models.
- **Matplotlib** – Attention visualization.
- **Seaborn** – Heatmap generation.

## Models Used
1. **BERT (bert-base-uncased):** Uses bidirectional attention, allowing tokens to attend to tokens on both sides.
2. **GPT-2 (gpt2):** Uses causal attention, allowing tokens to attend only to previous tokens and themselves.

## Project Workflow
1. Accept a sentence from the user.
2. Load pretrained BERT and GPT-2 models.
3. Tokenize the input sentence.
4. Extract attention weights from the final Transformer layer.
5. Select the specified attention head.
6. Generate heatmaps for both models.
7. Compare their attention patterns.

## Installation

Install the required Python libraries:

```bash
pip install torch transformers matplotlib seaborn
```
4. Enter a sentence when prompted.
5. View the generated BERT and GPT-2 attention heatmaps.

**Note:** An internet connection is required initially to download the pretrained models from Hugging Face.

## Expected Output
- Tokenized sentence for BERT and GPT-2.
- Attention tensor shapes.
- BERT attention heatmap.
- GPT-2 attention heatmap.
- Basic observations comparing both models.

## Key Observations
- BERT uses bidirectional self-attention.
- GPT-2 uses causal self-attention.
- Each attention row contains weights that sum to approximately 1.
- Different attention heads can learn different attention patterns.

## Conclusion
This project provides a visual understanding of how attention mechanisms work in Transformer models. By comparing BERT and GPT-2, it demonstrates the difference between bidirectional and causal attention and helps understand how models process relationships between tokens.
