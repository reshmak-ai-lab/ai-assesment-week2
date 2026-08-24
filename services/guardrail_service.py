import json

from config.settings import Settings


class GuardrailService:
    """Validates user input and AI output using configured guardrails."""

    def __init__(self):
        self.guardrails_path = Settings.PROMPTS_DIR / "guardrails.json"
        self._load_guardrails()

    def _load_guardrails(self):
        try:
            with open(
                self.guardrails_path,
                "r",
                encoding="utf-8",
            ) as file:
                data = json.load(file)

            self.input_rules = data.get(
                "input_guardrails",
                {},
            )

            self.output_rules = data.get(
                "output_guardrails",
                {},
            )

        except (OSError, json.JSONDecodeError) as ex:
            raise RuntimeError(
                f"Unable to load guardrail configuration: {ex}"
            ) from ex

    def validate_input(self, user_input):
        """
        Validate user prompt before API submission.

        Returns:
            (bool, message)
        """
        maximum = self.input_rules.get(
            "max_character_count",
            1000,
        )

        if len(user_input) > maximum:
            return (
                False,
                f"Input exceeds maximum allowed length ({maximum}).",
            )

        normalized = user_input.lower()

        for phrase in self.input_rules.get(
            "block_phrases",
            [],
        ):
            if phrase in normalized:
                return (
                    False,
                    f"Blocked phrase detected: '{phrase}'",
                )

        return (
            True,
            "Input validation successful.",
        )

    def validate_output(self, response):
        normalized = response.lower()

        for topic in self.output_rules.get(
            "prohibited_topics",
            [],
        ):
            if topic in normalized:
                message = (
                    "Response blocked by compliance guardrails."
                )

                if self.output_rules.get(
                    "enforce_json_fallback_on_error",
                    True,
                ):
                    return (
                        False,
                        json.dumps(
                            {
                                "status": "blocked",
                                "message": message,
                            },
                            indent=4,
                        ),
                    )

                return (
                    False,
                    message,
                )

        return (
            True,
            response,
        )