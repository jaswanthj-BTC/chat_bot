This project is a Retrieval-Augmented Generation (RAG) chatbot that can:

1)Answer questions from documents (PDF, TXT, HTML, Web pages)
2)Remember previous conversation history
3)Answer normal chat questions (like greetings, name, job) even if they are not in documents
4)Store chat history in JSON memory
5)Store document + conversation embeddings in FAISS vector database
6)Support multiple sessions (each run is a new session)



                                      User Question
                                            │
                                            ▼
                                Is answer in documents?
                                         │
                                     ┌───┴──────────────┐
                                     │                  │
                                    YES                NO
                                     │                  │
                                     ▼                  ▼
                                    RAG (FAISS)     Normal Chat (LLM)
                                     │                  │
                                     └──────────┬───────┘
                                                ▼
                                            Final Answer
                                                │
                                                ▼
                                     Saved to JSON + FAISS

