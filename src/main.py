
from src.agent import run_agent


def main():
    print("=" * 50)
    print("StatAgent - AI Statistical A/B Testing Agent")
    print("=" * 50)
    print("Ask questions about A/B testing and statistical analysis.")
    print("Type 'exit' or 'quit' to stop.\n")

    # Keeps the conversation context between user messages.
    conversation_response_id = None

    while True:
        try:
            user_message = input("You: ").strip()

            if not user_message:
                continue

            if user_message.lower() in ("exit", "quit"):
                print("StatAgent stopped.")
                break

            print("\nStatAgent is working...\n")

            result = run_agent(
                user_message,
                max_steps=5,
                return_state=True,
                previous_response_id=conversation_response_id
            )

            # Save the latest response ID for the next user message.
            conversation_response_id = result.get(
                "response_id",
                conversation_response_id
            )

            print("StatAgent:", result["answer"])

            state = result.get("state", {})

            print("\n--- Execution information ---")
            print("Status:", state.get("status", "unknown"))
            print("Steps:", state.get("steps", "unknown"))
            print("Stop reason:", state.get("stop_reason", "unknown"))
            print("-" * 50 + "\n")

        except KeyboardInterrupt:
            print("\nStatAgent stopped.")
            break

        except Exception as error:
            print("\nError:", error)
            print("Check your .env configuration and try again.\n")


if __name__ == "__main__":
    main()
