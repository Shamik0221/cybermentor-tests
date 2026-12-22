# CyberMentor Test Suite

Automated tests for **CyberMentor**, a RAG-based cybersecurity tutoring chatbot. The suite covers the REST API, the AI's behaviour, and the browser UI.

Built with **pytest + httpx** (API & AI-behaviour tests) and **Playwright + TypeScript** (UI test).

## What's tested

**API & AI behaviour** (`tests/`, pytest + httpx)
- `/chat`, `/history`, `/hint` — positive, negative and validation cases
- Validation contract: missing field -> `422`, empty value -> `400`
- AI behaviour: off-topic questions are refused (domain-scope), on-topic questions are answered (relevance)
- A known validation bug documented with `xfail` (BUG-001: whitespace-only `userId` is accepted)

**UI** (`e2e/`, Playwright + TypeScript)
- End-to-end chat flow: open the widget, ask a question, assert a real answer appears

## Running the tests

Prerequisite: the CyberMentor chatbot running on `http://127.0.0.1:8000`.

API tests:
    pip install -r requirements.txt
    pytest

UI test:
    npm install
    npx playwright test --headed

## Next steps
- A mock API stand-in so tests run in CI without the live chatbot
- A larger golden-prompt evaluation set with a pass-rate gate
- Page Object Model structure for the UI tests