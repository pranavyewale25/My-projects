"""Terminal chatbot with an optional OpenAI API connection."""
import argparse

def chat():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", help="OpenAI model available to your account")
    args = parser.parse_args()
    client = None
    if args.model:
        from openai import OpenAI
        client = OpenAI(timeout=30.0, max_retries=1)
    previous = None
    print("Enter /quit to exit. " + ("Messages go to OpenAI." if client else "Offline demo mode."))
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question == "/quit":
            break
        if not question:
            continue
        if client is None:
            reply = "Try --model to enable AI replies. Offline input: " + question
        else:
            options = {"previous_response_id": previous} if previous else {}
            response = client.responses.create(model=args.model, input=question, **options)
            previous = response.id
            reply = response.output_text or "(No text reply)"
        print("Assistant:", reply)

if __name__ == "__main__":
    chat()
