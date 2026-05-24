# 🏥 Medical Chatbot

> Powered by local AI — your data never leaves your machine.

---

## How to use

Type your medical question in the chat box below and press **Enter**.

The bot will search through the loaded medical documents and return a relevant answer along with the source it was found in.

---

## Example questions

- What are the symptoms of Type 2 diabetes?
- What is the recommended dosage for ibuprofen?
- How is hypertension treated?
- What are the side effects of metformin?

---

## Important disclaimer

> ⚠️ This chatbot is for **informational purposes only**.
> It is **not** a substitute for professional medical advice, diagnosis, or treatment.
> Always consult a qualified healthcare provider for medical decisions.

---

## How it works

| Step | Description |
|------|-------------|
| 1 | Your question is converted into a vector using an embedding model |
| 2 | The vector is matched against 23,000+ medical document chunks in ChromaDB |
| 3 | The top 3 most relevant chunks are sent to the local LLM |
| 4 | The LLM generates an answer strictly based on those chunks |

---

*Running fully offline · No API keys · No data sent to the cloud*