
# LLM's 

- Intro
- How they work
- Performance and optimisation
- Capability considerations

#### Introduction

LLM's generate text responses
- Conversation
- Fact finding
- Code development

Has syntax and rules that can be easily understood as human language

LLM vs. LMM 
- LLM - large language models , trained to understand and generate text
- LMM - Lange Multimodal models, trained on vast amount of multi-modal (not just text) data to get media output

LLM came first so is widely recognise

### How LLM's work

LLM's do not retrieve facts from a knowledge base
Instead use patterns to predict an answer to the context

1 - **Text** **input**
2 - **Tokenisation** - split into text 
3 - **Embedding** - token to numerical vector
4 - **Transformer** - many layers compare the token
5 - **Output** - predicts and assembles the most likely reply

Inside the transformer 
- **Attention** - what are the keywords
- **Context Mixing** - how do they link
- **Feed Forward** - rewrite prompt per interpretation
- **Repeat Layers** - send to next transformer

After this take these token vectors and calculate probability of the next token

Vector representation of the token will be tens or even hundreds of dimensions

Goes through the transformer

### Inference parameters
- settings for LLM's to reduce deterministic nature

**Temperature**
- Setting of randomness
- Low temperature is more deterministic
- High temperature is less

**Top-K**
- For 100 potential tokens would choose the most likely token

**Nucleus Sampling**
- Most likely token then adds until the cumulative probability reaches a set threshold (various tokens added together until x%)

**Presence penalties**
- penalty on already used tokens
- lower - increases chance of repetition for words or ideas
- higher -  reduces chance


**Open and closed LLM's**
- Open LLM's access model setup and configuration
- Closed LLM's limited access to configuration

## Activity
- Investigate AI setups and applications for each for temperature

High temperature increases randomness but reduces coherence and consistency


### Capability considerations 
LLM's are only as good as their training data, Vast and varied to produce optimal results factual tasks need accurate and precise training, 

**Biased** - LLM's take on bias of the data sets.

**Hallucinations** - Created when LLM's guess

**Context window** - (amount of info available to the AI), smaller context is worse and provides less consistent more guesswork outputs

**Model collapse theory** - feeds off of their own outputs, resulting model may produce increasingly homogenised information, impossible to tell the difference

#### Risk mitigation
AI don't actually know your data and can't reliability stay up to date

**RAG** - Retrieval-Augmented Generation
- **Retrieve** relevant information
- **Augment** the prompt based on context retrieved
- **Generate** new context based on the retrieved augmented data


![[Pasted image 20260828152930.png]] 