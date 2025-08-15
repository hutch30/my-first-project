
# OpenAI + PyCharm Starter

This tiny project helps you verify your API key and make your first call to an OpenAI model from **PyCharm**.

## 1) Install dependencies
In PyCharm's built-in Terminal (bottom panel) run:
```bash
pip install -r requirements.txt
```

## 2) Add your API key (pick ONE method)

### A) Environment variable (recommended)
- Windows (PowerShell):
  ```powershell
  setx OPENAI_API_KEY "paste-your-key-here"
  ```
  Close PowerShell, open a new one, then restart PyCharm.

- macOS/Linux (zsh or bash):
  ```bash
  echo 'export OPENAI_API_KEY="paste-your-key-here"' >> ~/.zshrc
  source ~/.zshrc
  # (Use ~/.bashrc if your shell is bash)
  ```

### B) .env file (per-project; convenient)
- Copy `.env.example` to `.env` and put your key there:
  ```bash
  cp .env.example .env
  ```
  The scripts auto-load `.env` if present.

> Never commit secrets. `.env` is in `.gitignore`.

## 3) Verify PyCharm can see your key
Right-click **check_key.py** → **Run 'check_key'**.
- ✅ Expect: "OPENAI_API_KEY is set in PyCharm."
- If not, go to **Run → Edit Configurations… → Environment variables**, add `OPENAI_API_KEY` there, or use the `.env` method.

## 4) Make your first API call
Right-click **hello_openai.py** → **Run 'hello_openai'**.
You should see a short response printed in the Run console.

## 5) Optional: Chat loop
Run **chat_loop.py** to chat with the model in your terminal.
Type `exit` to quit.

---

## Notes
- The scripts default to `gpt-4o-mini` as a fast, lower-cost model. You can change the `MODEL` constant in each script.
- Billing is per-token. Keep an eye on your usage in the OpenAI dashboard.
- If you rotate your key, just update your env var or `.env` and restart PyCharm.
