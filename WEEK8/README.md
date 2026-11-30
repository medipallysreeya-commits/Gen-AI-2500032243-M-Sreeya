# Scaled Dot-Product Attention & Multi-Head Attention

This experiment implements Scaled Dot-Product Attention and Multi-Head Attention using PyTorch to understand how attention mechanisms work in Transformer architectures.

## Objectives
- Understand the role of Query (Q), Key (K), and Value (V) matrices.
- Implement Scaled Dot-Product Attention using matrix multiplication.
- Apply scaling and Softmax to calculate attention weights.
- Implement causal masking to prevent access to future tokens.
- Build Multi-Head Attention using multiple attention heads.
- Understand how attention outputs are combined and projected.

## Implementation

**1. Scaled Dot-Product Attention**
- Calculates similarity scores between Query and Key.
- Scales the scores using the square root of the key dimension.
- Applies an optional causal mask.
- Uses Softmax to generate attention weights.
- Multiplies attention weights with Value to produce the final output.

**2. Multi-Head Attention**
- Uses linear layers to generate Query, Key, and Value projections.
- Splits the embeddings into multiple attention heads.
- Applies Scaled Dot-Product Attention independently to each head.
- Combines the outputs of all heads.
- Applies a final linear projection to generate the output.

## Technologies Used
- Python
- PyTorch
- Math Library

## Sample Configuration
- Batch Size: 1
- Sequence Length: 3
- Embedding Dimension: 8
- Number of Attention Heads: 2
- Dimension per Head: 4

## Expected Output
- Attention weights for Scaled Dot-Product Attention.
- Attention output and its tensor shape.
- Multi-Head Attention weights shape.
- Final Multi-Head Attention output.

The experiment demonstrates how Transformers calculate attention scores, identify relationships between tokens, and combine information using multiple attention heads.
