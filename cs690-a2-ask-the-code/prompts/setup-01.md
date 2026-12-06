# setup-01: Step 0, environment, provider and prices

Tool: Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06

Prompts typed (verbatim), plus the choices made in the assistant's question dialogs:

1. Dialog choice for provider: "Anthropic default (Recommended)", later changed by:
2. "I would like to use an OpenAI Key. update accordingly"
3. "GPT- Luna: Price Input: $0.10 / 1M tokens Cached input: $0.01 / 1M tokens
   Output: $0.50 / 1M tokens"
4. Dialog choice for the price page: "openai.com/api/pricing"

Session summary: the assistant created .venv, installed requirements.txt, copied
.env.example to .env and set AI_PROVIDER=openai. I pasted my own OpenAI key into .env
(never into the chat) and looked up the prices myself; the assistant wrote the two
numbers into .env and ran check_setup.
