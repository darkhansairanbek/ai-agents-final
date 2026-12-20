import time


class ApiUnavailableError(Exception):
    """Raised when the LLM API keeps failing after all retries."""


def call_with_retry(call, retries=2, base_delay=1.0):
    """Run call(); retry with exponential backoff; raise ApiUnavailableError."""
    last_error = None

    for attempt in range(retries + 1):
        try:
            return call()
        except Exception as error:
            last_error = error

            if attempt < retries:
                time.sleep(base_delay * 2 ** attempt)

    raise ApiUnavailableError(
        f"LLM API call failed after {retries + 1} attempts: {last_error}"
    ) from last_error
