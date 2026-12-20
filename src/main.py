
from src.agent import run_agent


def main():
    print("=" * 50)
    print("StatAgent - AI Statistical A/B Testing Agent")
    print("=" * 50)
    print("Ask questions about A/B testing and statistical analysis.")
    print("Type 'exit' or 'quit' to stop.\n")

    # Stores the conversation context during this CLI session.
    conversation_response_id = None

    # Stores the latest verified statistical data.
    verified_results = []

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

            # Update conversation context.
            new_response_id = result.get("response_id")

            if new_response_id:
                conversation_response_id = new_response_id

            print("StatAgent:", result["answer"])

            state = result.get("state", {})

            # Save only successfully verified tool results.
            for tool_result in state.get("tool_results", []):
                if (
                    tool_result.get("success") is True
                    and tool_result.get("verification", {}).get("verified") is True
                ):
                    verified_results.append(tool_result)

            print("\n--- Execution information ---")
            print("Status:", state.get("status", "unknown"))
            print("Steps:", state.get("steps", "unknown"))
            print("Stop reason:", state.get("stop_reason", "unknown"))
            print("Verified results stored:", len(verified_results))
            print("-" * 50 + "\n")

        except KeyboardInterrupt:
            print("\nStatAgent stopped.")
            break

        except Exception as error:
            print("\nError:", error)
            print("Check your .env configuration and try again.\n")


if __name__ == "__main__":
    main()
