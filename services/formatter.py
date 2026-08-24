import json
import os


class FormatterService:
    @staticmethod
    def process_and_save(raw_output: str, format_type: str) -> str:
        """Ensures artifacts are stored correctly."""

        os.makedirs("outputs", exist_ok=True)

        if format_type == "JSON":
            file_path = "outputs/response.json"

            clean_json = (
                raw_output.strip()
                .removeprefix("```json")
                .removesuffix("```")
                .strip()
            )

            try:
                json_data = json.loads(clean_json)

                with open(file_path, "w") as f:
                    json.dump(json_data, f, indent=4)

            except json.JSONDecodeError:
                with open(file_path, "w") as f:
                    f.write(clean_json)

        elif format_type == "Markdown":
            file_path = "outputs/response.md"

            with open(file_path, "w") as f:
                f.write(raw_output)

        else:
            file_path = "outputs/response.txt"

            with open(file_path, "w") as f:
                f.write(raw_output)

        return file_path
