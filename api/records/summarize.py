from anthropic import Anthropic
from openai import OpenAI

openai_client = OpenAI()
claude = Anthropic()

TRIAGE_MODEL = "gpt-4.5-preview"
LEGACY_MODEL = "text-davinci-003"
SUMMARY_MODEL = "claude-3-5-sonnet-20241022"


def summarize_visit(notes: str) -> str:
    reply = claude.messages.create(
        model=SUMMARY_MODEL, max_tokens=400, messages=[{"role": "user", "content": notes}]
    )
    return reply.content[0].text
