@'

\# Financial Vault App



A Streamlit app that masks personal information (names, addresses, phone numbers, emails and SSNs) in text files before you share them. All data in this repo is fake.



!\[App screenshot](Example.png)



\## How it works



The app has three modes you can switch between:



| Mode | What it does |

|---|---|

| \*\*Regex only\*\* | Fixed-format rules find phones, emails and SSNs. |

| \*\*Regex + AI (local model)\*\* | Regex masks the fixed formats first. A local LLM then reads the masked text and finds names and addresses. |

| \*\*AI only (local model)\*\* | The local LLM looks for everything in the original text. |



The model runs locally with \[Ollama](https://ollama.com) (`qwen2.5:7b`), so no text leaves the computer.



\### Guardrails on the AI



\- The model must reply with JSON, and the temperature is 0.

\- Each item it returns is checked: the text must appear exactly in the document and the type must be allowed. Anything else is rejected and counted, so the model can't invent text to mask.

\- If the model isn't available, the app shows a warning and falls back to the regex result.



\## Results



Measured with `evaluate.py` on 25 short fake documents (57 items to mask, 6 strings that should stay unmasked):



| Type | Regex only | Regex + AI | AI only |

|---|---|---|---|

| Phone | 10/10 | 10/10 | 10/10 |

| Email | 6/6 | 6/6 | 6/6 |

| SSN | 5/5 | 5/5 | 5/5 |

| Name | 0/20 | 17/20 | 20/20 |

| Address | 0/16 | 16/16 | 16/16 |

| \*\*Total\*\* | \*\*21/57 (37%)\*\* | \*\*54/57 (95%)\*\* | \*\*57/57 (100%)\*\* |



\- Strings wrongly masked: 0/6 (regex only), 1/6 (Regex + AI), 1/6 (AI only). The one case is "Park Avenue Bank", where "Park Avenue" looks like an address.

\- Average AI time per document: 0.4 s (Regex + AI), 0.6 s (AI only).



\### What I changed along the way



1\. The first version of the prompt missed addresses in Regex + AI mode. Adding a clear address instruction and one worked example raised address detection from 6/10 to 16/16 on the test set.

2\. The regex missed formats like `(619) 555-0142`, `619.555.0143` and `123 45 6789`. Widening the patterns fixed those without using the model.



\### Limits



\- The test set is small, short and written by me, so 100% for AI only does not mean it will do that well on real documents.

\- Regex + AI still misses some names that sit next to masked tags. AI only did not.

\- A 7B local model can be wrong in ways rules can't be. Regex is kept for fixed formats because it behaves the same every time.

\- Results are for `qwen2.5:7b` only.



\## Run it



1\. Install \[Ollama](https://ollama.com) and run `ollama pull qwen2.5:7b`.

2\. Install the packages: `pip install -r requirements.txt` (it needs `streamlit` and `ollama`).

3\. Start the app: `python -m streamlit run app.py`

4\. Upload a `.txt` file and pick a mode.



To measure the modes yourself, run `python evaluate.py`. The test documents are in `test\_documents.py`.



\## Files



\- `app.py`: Streamlit app

\- `pii\_sanitizer.py`: regex masking

\- `llm\_pii\_detector.py`: local LLM detection, validation and masking

\- `evaluate.py` and `test\_documents.py`: evaluation

\- `Dockerfile`: container setup



The hosted demo at https://financialvault.streamlit.app/ runs the regex-only version, since the AI modes need a local Ollama install.

'@ | Set-Content -Encoding utf8 README.md

