# Rule Book Chatbot

Ask a question about a PDF. The bot finds the answer **and shows the page number**, so you can check it.

**Click to try it. Nothing to install:**

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/devshi-video/rulebook-chatbot?quickstart=1)

![Screenshot](docs/screenshot.png)

- Ask in English, Hindi or Hinglish: `Attendance कितनी चाहिए?`
- Shows the PDF page with the answer in yellow
- Says "not in the PDF" when the match is weak, instead of guessing
- Has a 20-question test, so you can **prove** how good it is
- Works without any API key. AI answers are optional

The sample PDF is made up. It is not from a real college.

## Two ways to run it

| | Option A: GitHub Codespaces | Option B: Your laptop |
|---|---|---|
| Install anything? | No | Python 3.10 or newer |
| You need | A free GitHub account | Windows, Mac or Linux |
| Best for | Trying it quickly | Daily use, private PDFs |

---

## Option A: GitHub Codespaces (runs in your browser)

> **Before you start:** the repo must be **public**, or Codespaces must be turned on for your organization. If it is disabled, see [If Codespaces is disabled](#if-codespaces-is-disabled).

**1. Click this button:**

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/devshi-video/rulebook-chatbot?quickstart=1)

**2.** Log in to GitHub if it asks. A free account is enough.

**3.** Click the green **Create codespace** button. If you made one before, click **Resume** instead.

**4.** Wait a few minutes. It installs everything and starts the chatbot by itself.

**5.** The chatbot opens in a preview tab.

**Chatbot did not open?** Click the **PORTS** tab at the bottom, find port **8501**, and click the globe icon.

**No port 8501 in the list?** Click the **TERMINAL** tab and run:

```
pip install -r requirements.txt
python -m streamlit run app.py --server.enableCORS false --server.enableXsrfProtection false
```

**Button does not work?** On this repo page click the green **Code** button, then the **Codespaces** tab, then **Create codespace on main**.

**Want to change the code and keep it?** Click **Fork** at the top of this page first. Then use **Code** > **Codespaces** in your own copy.

**Stop it when you finish,** because it uses your free monthly hours: open https://github.com/codespaces, click **...** next to it, then **Stop codespace**.

Good to know:

- Free limit: 120 core-hours a month, about 60 hours on a 2-core machine (checked December 2026).
- Your link is private. To show it to someone, right-click port 8501 in **PORTS**, then **Port Visibility** > **Public**. Anyone with the link can then open it.

### If Codespaces is disabled

Do you see **"Codespace access limited"** or **"Your organization has disabled Codespaces"**? This happens when the repo is **private** and belongs to an organization. Fix it in **one** of these two ways.

**Way 1: Make the repo public (easiest).** Codespaces always works on public repos. You must be an admin of the repo.

1. Open the repo and click **Settings** (top menu of the repo).
2. Stay on **General** and scroll down to **Danger Zone**.
3. Click **Change visibility**, then **Change to public**, and confirm.

Before you do this, check that the repo has no passwords, keys or private PDFs. Everyone can see a public repo.

**Way 2: Keep it private and turn Codespaces on.** You must be an owner of the organization.

1. Click your profile picture (top right), then **Organizations**.
2. Click **Settings** next to the organization that owns the repo.
3. In the left menu click **Codespaces**, then **General**.
4. Under **Codespaces access**, select **Enable for all members**.
5. Click **Save**.

Then go back to the repo, refresh the page, and click the **Open in GitHub Codespaces** button again.

---

## Option B: Your laptop

**1. Install Python 3.10 or newer** from https://www.python.org/downloads/. On Windows, tick **Add Python to PATH** if the installer shows it.

**2. Get the code.** Click the green **Code** button, then **Download ZIP**, and extract it. Or run:

```
git clone https://github.com/devshi-video/rulebook-chatbot.git
```

**3. Start it.**

**Windows:** open the folder and double-click **run.bat**. The first run takes a few minutes.

**Mac or Linux:** open a terminal in the folder and run:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

**4. Open the chatbot.** Your browser opens by itself. If not, go to http://localhost:8501

**Stop it:** press **Ctrl + C** in the black window, or close the window.

**Start it again later:** Windows: double-click `run.bat`. Mac or Linux: run `source .venv/bin/activate`, then `streamlit run app.py`.

---

## How to use the chatbot

1. Click an example question, or type your own: `Attendance कितनी चाहिए?`
2. Read the answer and its **page number**.
3. Turn on **Show the page** to see the rule marked in yellow in the PDF.
4. Open the **Test score** tab and click **Run the test** to see how many of the 20 questions it gets right.
5. To use your own PDF, click **Upload** in the sidebar.

No API key is needed.

## Common problems

| Problem | Fix |
|---|---|
| `python` is not recognized | Install Python, then close the window and open it again |
| `run.bat` says setup failed | Check your internet and that Python is 3.10 or newer: `python --version` |
| Port 8501 is already in use | The chatbot is already running. Close the old window, or run `streamlit run app.py --server.port 8502` |
| Codespaces page is blank or keeps loading | Start it with the two `--server` flags shown in Option A |
| "Codespace access limited" | Make the repo public or turn Codespaces on: [steps](#if-codespaces-is-disabled) |
| "No text found in this PDF" | The PDF is a scan (photos of pages). Use a PDF where you can select the text |
| "I could not find this in the PDF" | Try simpler words, or add the word to `rulebot/words.py` |

## How it works

```
PDF -> small pieces (each remembers its page) -> search -> best rule + page number
                                                    \-> optional: AI writes a short answer from those rules
```

Finding the right text first and giving only that to an AI is called **RAG** (Retrieval-Augmented Generation).
With "AI answers" off, the bot does only the first half: it searches and shows the exact rule.

## Folders

```
rulebook-chatbot/
├── app.py                      chat page
├── .devcontainer/              Codespaces setup
├── run.bat                     one-click start for Windows
├── requirements.txt            libraries for the app
├── requirements-dev.txt        extra libraries for tests and for making the PDF
├── .env.example                settings for AI answers
├── data/college-rules.pdf      sample rule book, 14 pages
├── rulebot/
│   ├── pdf_reader.py           reads the PDF, highlights the answer
│   ├── search.py               finds the matching rule
│   ├── words.py                Hindi and everyday words -> rule book words
│   ├── ai.py                   optional AI answers
│   └── bot.py                  joins the steps
├── eval/
│   ├── questions.csv           20 questions with the correct page
│   ├── evaluate.py             runs the test
│   └── results.md              last score
├── scripts/make_sample_pdf.py  makes the sample PDF
└── tests/test_bot.py           automatic code tests
```

## Test score (evaluation)

```
python eval/evaluate.py
```

| Version | Score |
|---|---|
| First run | 17 / 20 |
| After improving the search | 19 / 20 |

The questions were written before the bot and were not changed. The same 20 questions were used to improve the search,
so 19 is a little generous. The one still wrong: *"Can I get my money back if I leave in the first week?"* The rule book says
"refund" and "within 15 days", and a word search does not know that a first week is inside 15 days.

## AI answers (optional)

1. Get a key from [Google AI Studio](https://aistudio.google.com/).
2. Copy `.env.example` to `.env` and put the key after `AI_API_KEY=`.
3. Turn on **AI answers** in the sidebar.

Test it with `python eval/evaluate.py --ai`. The score checks the page and rule the AI used, so also read its answers yourself.

- Google says free-tier data is used to improve its products. Do not use private PDFs with it.
- Free limits and model names change. Set the model in `.env`.
- For no internet at all, use Ollama on your laptop. The lines are in `.env.example`.

**Never push `.env` to GitHub.** `.gitignore` already blocks it.

## Make it your own

1. Upload your college PDF in the sidebar. Scanned PDFs (photos of pages) do not work.
2. Put it in `data/` with the name `college-rules.pdf`, and write 20 questions of your own in `eval/questions.csv`.
3. Run the test, write your real score here, and improve `rulebot/words.py`.

## Limits

- It finds one best rule. It does not join many rules together.
- Hindi works through the word list in `rulebot/words.py`, so some words are missing.
- Always check the page before you act on an answer.

## Code tests

```
pip install -r requirements-dev.txt
python -m pytest
```

Made by @devshi_tech
