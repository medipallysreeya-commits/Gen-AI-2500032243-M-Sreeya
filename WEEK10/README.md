# BERT vs GPT-2 vs FLAN-T5: Transformer Comparison

## Description
This project compares three different Transformer architectures: **BERT (Encoder-only), GPT-2 (Decoder-only), and FLAN-T5 (Encoder-Decoder)**.

The project demonstrates how these models perform different Natural Language Processing (NLP) tasks, including filling in missing words, continuing sentences, and summarizing text.

Using Hugging Face Transformers, the program loads pretrained models and compares their outputs to understand the differences in their architectures, capabilities, and text-processing approaches.

## Objectives
- Understand three major Transformer architectures.
- Compare Encoder-only, Decoder-only, and Encoder-Decoder models.
- Perform different NLP tasks using pretrained models.
- Analyze the capabilities and limitations of each model.
- Understand text generation and language understanding.

## Technologies Used
- **Python** – Programming language.
- **Hugging Face Transformers** – Loading pretrained Transformer models.
- **PyTorch** – Deep learning framework.

## Models Used

1. **BERT (bert-base-uncased)**
   - Encoder-only architecture.
   - Uses bidirectional attention.
   - Mainly designed for language understanding and masked word prediction.

2. **GPT-2 (gpt2)**
   - Decoder-only architecture.
   - Uses causal attention.
   - Designed for autoregressive text generation.

3. **FLAN-T5 (google/flan-t5-small)**
   - Encoder-Decoder architecture.
   - Uses a text-to-text approach.
   - Supports multiple NLP tasks through natural language instructions.

## Tasks Performed

### Task A: Fill in the Missing Word
- BERT predicts the missing word using masked language modeling.
- GPT-2 generates the continuation of the given sentence.
- FLAN-T5 follows an instruction to complete the sentence.

### Task B: Continue the Sentence
- Compares how GPT-2 and FLAN-T5 generate sentence continuations.
- Demonstrates that standard BERT is not designed for open-ended text generation.

### Task C: Text Summarization
- Compares the summarization capabilities of GPT-2 and FLAN-T5.
- Demonstrates that standard BERT is not a text summarization generator.

## Project Workflow
1. Load the three pretrained Transformer models.
2. Provide common text inputs for different NLP tasks.
3. Execute word prediction, sentence continuation, and summarization.
4. Generate outputs using each model's supported capabilities.
5. Compare the results and understand architectural differences.

## Installation

Install the required libraries:

```bash
pip install transformers torch
```

4. Wait for all three pretrained models to load.
5. Observe the outputs for all three NLP tasks.

**Note:** An internet connection is required initially to download the pretrained models from Hugging Face.

## Expected Output
- BERT's top five predictions for the masked word.
- GPT-2's generated sentence continuation.
- FLAN-T5's generated response.
- Text generation and summarization comparisons.
- Final experiment completion message.

## Key Observations
- BERT is primarily designed for understanding context.
- GPT-2 predicts the next tokens to generate text.
- FLAN-T5 converts different NLP tasks into a text-to-text format.
- Different Transformer architectures have different strengths and capabilities.

## Conclusion
This project demonstrates the differences between Encoder-only, Decoder-only, and Encoder-Decoder Transformer architectures through practical NLP tasks. It helps understand how BERT, GPT-2, and FLAN-T5 process text and perform different language-related operations.

Sreeya
