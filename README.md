# 🧠 Self-Improving Research Agent (SIRA)

An advanced **Agentic AI system** built using **LangGraph + LangChain + Gemini**, capable of generating, evaluating, and iteratively improving its own responses.

---

## 🚀 Overview

SIRA is not a traditional chatbot. It is a **self-improving AI system** that:

* Retrieves relevant information using RAG
* Generates an initial response
* Critically evaluates its own answer
* Iteratively refines the response
* Maintains conversational memory

---

## 🧠 Key Features

### 🔁 Iterative Self-Improvement

* Uses a **Critic Agent** to evaluate answers
* Refines responses until quality threshold is met

### 📚 Retrieval-Augmented Generation (RAG)

* Loads documents
* Splits into chunks
* Uses vector database for semantic search

### 🤖 Multi-Agent Architecture

* Generator Agent → Creates answer
* Critic Agent → Evaluates answer
* Refiner Agent → Improves answer

### 🧠 Memory System

* Maintains short-term conversation history
* Provides contextual continuity

### 🔍 Explainability (Reasoning Trace)

* Displays step-by-step improvement process
* Shows scores and issues for each iteration

---

## 🏗️ Architecture

User Query
↓
Retriever (RAG)
↓
Generator Agent
↓
Critic Agent
↓
Decision Node
→ If score < threshold → Refiner → Loop
→ Else → Final Output

---

## ⚙️ Tech Stack

* **LangChain**
* **LangGraph**
* **Google Gemini API**
* **FAISS Vector DB**
* **Python**
* **Streamlit (optional UI)**

---

## 📂 Project Structure

```
SIRA/
│
├── app.py
├── config.py
│
├── agents/
│   ├── generator.py
│   ├── critic.py
│   ├── refiner.py
│   ├── memory.py
│
├── rag/
│   ├── loader.py
│   ├── splitter.py
│   ├── vectorstore.py
│
├── utils/
│   ├── parser.py
│
├── data/
│   ├── sample.pdf
```

---

## 🧪 How It Works

1. User asks a question
2. System retrieves relevant context
3. Generator produces initial answer
4. Critic evaluates answer quality
5. If score < threshold → refine
6. Loop continues until quality improves

---

## 📊 Example Output

FINAL ANSWER:
Improved response...

REASONING TRACE:
Step 1 → Score: 6 → Issues: Missing depth
Step 2 → Score: 8 → Improved answer

---

## 🚀 Future Enhancements

* Long-term memory (vector-based memory)
* Multi-modal input (images + text)
* Tool integration (web search)
* Evaluation metrics dashboard
* Deployment with API endpoints

---

## 🧠 Learnings

* Designing multi-agent systems using LangGraph
* Implementing iterative reasoning loops
* Handling LLM output parsing safely
* Building explainable AI systems

---

## 👨‍💻 Author

Vaibhav Bhosale
AI Engineer | Data Scientist
