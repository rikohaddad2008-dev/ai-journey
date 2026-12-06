# FastAPI Practice Project

A small FastAPI project used to explore basic routes, text processing, and Google Gemini-generated responses.

## What Each File Does

### `main.py`

Runs a local FastAPI app with basic endpoints:

- `GET /` returns a simple hello-world JSON response.
- `GET /hello/{name}` accepts a name in the URL and returns a personalized message.
- `POST /count` accepts JSON such as `{"text":"FastAPI is useful"}` and returns the number of whitespace-separated words.

The `TextInput` Pydantic model validates the request body. The file also defines an unused `student` dictionary that is not returned by any endpoint.

### `fast api test.py`

Runs a FastAPI app that sends a short text prompt to Google Gemini and asks for a structured JSON response.

- `POST /ai` accepts `{"text":"Tell me about Python"}`.
- Gemini is instructed to act as a friendly coworker and keep the response to a few words.
- The response is validated against the `send` Pydantic model, which requires:
  - `name: str`
  - `age: int`
  - `salary: float`

This endpoint is useful for testing structured output, but it may return an application error if Gemini does not produce valid JSON matching the schema.

### `fast api test2.py`

Runs a simpler FastAPI app that sends an input string directly to Google Gemini.

- `POST /ai` accepts a query parameter named `text`, for example `/ai?text=hello`.
- It returns Gemini's plain text response.

It is the least structured of the three implementations and is mainly useful for testing direct Gemini responses.

## Setup

Install dependencies:

```bash
pip install "fastapi[standard]"
pip install python-dotenv google-genai
```

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with a valid Google Gemini API key. Do not commit the real key to source control.

## Running the Apps

Because the Python filenames contain spaces, it is easier to rename them before starting with module-based commands:

```bash
mv "fast api test.py" fast_api_test.py
mv "fast api test2.py" fast_api_test2.py
```

On Windows PowerShell, `Move-Item` can be used instead:

```powershell
Move-Item "fast api test.py" fast_api_test.py
Move-Item "fast api test2.py" fast_api_test2.py
```

Run the main app:

```bash
uvicorn main:app --reload
```

Run the structured Gemini app after renaming:

```bash
uvicorn fast_api_test:app --reload
```

Run the simple Gemini app after renaming:

```bash
uvicorn fast_api_test2:app --reload
```

Open the interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

## Example Requests

Word count:

```bash
curl -X POST "http://127.0.0.1:8000/count" \
  -H "Content-Type: application/json" \
  -d '{"text":"FastAPI makes APIs easy"}'
```

Hello route:

```text
http://127.0.0.1:8000/hello/Alice
```

## Possible Limitations

- **One app at a time:** Each file creates its own FastAPI `app`, and each usually uses port `8000`, so run only one server at a time unless you configure a different port.
- **API key required:** The Gemini examples require `GEMINI_API_KEY` to be present in the environment or `.env` file.
- **Filename issues:** Both test files contain spaces and the comment above them uses incorrect module names (`bss` and `test_api`). Their modules may not import cleanly when referenced by those names.
- **Unstructured vs. structured output:** `fast api test2.py` returns raw text, while `fast api test.py` requires the response to match a strict Pydantic schema.
- **No error handling:** Gemini failures, missing API keys, invalid JSON, and connection errors are not converted into friendly FastAPI error responses.
- **No tests or persistence:** These files demonstrate endpoints but do not include automated tests or database storage.
- **Word-count behavior:** `main.py` counts whitespace-separated tokens, not grammatical words. Punctuation, repeated spaces, and Unicode text can affect the result.

