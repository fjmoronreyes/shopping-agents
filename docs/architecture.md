> **Note:** Our goal is to evaluate how you approach and develop this challenge — not just the final result (although we’re excited to see it).

---

## Objective

Develop a system composed of **specialized AI agents** that collaborate to help a user create their **weekly shopping list**, including:

- Product search  
- Price extraction  
- Generation of a printable document with the final list  

---

## Technical Requirements

### Backend

- **Language:** Python  
- **Framework:** LangChain or CrewAI *(choose the one that best fits)*  
- **Models:** Use **Ollama** with an open-source model such as **LLaMA 3.1**  
- **Agents:** At least **three agents** working together to complete the task  

#### Example

- **Agent 1:** Intent and product classifier  
- **Agent 2:** Product searcher using the Mercadona API  
- **Agent 3:** Price calculator and shopping ticket generator  

---

### Mercadona API

Use the unofficial API documentation:  
[Mercadona API (Medium Article)](https://medium.com/@ablancodev/trasteando-la-api-del-mercadona-cff067abc002)

Agents are expected to extract and organize the following information:
- Product name  
- Price per unit  
- Image *(optional)*  

---

## Interface

- **Language:** TypeScript *(preferred)* or Streamlit *(acceptable)*  
- **Design:** Chat-style interface where users can type requests such as:
  - “I want to do my weekly shopping”  
  - “I need 2 packs of rice, 1 liter of milk, 6 eggs…”  

The system should process the input and execute collaboration among the agents.

---

## Expected Output

Display in the chat the shopping list with:

| Product | Quantity | Unit Price | Total Price |
|----------|-----------|-------------|--------------|

Additionally, generate a downloadable file:  
- `lista_compra.pdf`, `lista_compra.txt`, or `lista_compra.json`

It will be positively valued if the assistant provides a **direct download link in the chat**.

---

## Data Persistence

- The final list can be saved locally as `.json`, `.txt`, or `.csv`.  
- The file must be **ready to print or share**.

---

## Delivery

- Upload the complete project to a **private GitHub repository** and grant access.  
- Include:
  - A `README.md` file with setup and usage instructions  
  - Screenshots or demo *(optional but highly valued)*  
  - Installation scripts or dependencies (`requirements.txt`, `.env`, Docker, etc.)

---

## Estimated Time

**7 business days**

---

## Reference Videos

- [LangChain AI Agents](https://www.youtube.com/watch?v=NqlhHUeL96U&ab_channel=AICharly)  
- [Ollama Overview](https://www.youtube.com/watch?v=T2fiM0LWVqE&ab_channel=C%C3%B3digoEspinoza-IAyMachineLearning)  
- [CrewAI Introduction](https://www.youtube.com/watch?v=vulq3b2okwI&ab_channel=Daniiee)