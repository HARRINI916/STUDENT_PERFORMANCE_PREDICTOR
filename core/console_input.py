from __future__ import annotations

from typing import Iterable


class ConsoleInputHandler:
    """Collects and validates user input for console workflows."""

    @staticmethod
    def prompt_non_empty(prompt: str) -> str:
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print("Input cannot be empty. Please try again.")

    @staticmethod
    def prompt_int(prompt: str, min_value: int, max_value: int) -> int:
        while True:
            raw = input(prompt).strip()
            try:
                value = int(raw)
            except ValueError:
                print("Please enter a valid integer.")
                continue

            if min_value <= value <= max_value:
                return value
            print(f"Value must be between {min_value} and {max_value}.")

    @staticmethod
    def prompt_float(prompt: str, min_value: float, max_value: float) -> float:
        while True:
            raw = input(prompt).strip()
            try:
                value = float(raw)
            except ValueError:
                print("Please enter a valid number.")
                continue

            if min_value <= value <= max_value:
                return value
            print(f"Value must be between {min_value} and {max_value}.")

    @staticmethod
    def prompt_choice(prompt: str, valid_choices: Iterable[str]) -> str:
        normalized = {choice.lower(): choice for choice in valid_choices}
        while True:
            value = input(prompt).strip().lower()
            if value in normalized:
                return normalized[value]
            allowed = ", ".join(valid_choices)
            print(f"Please choose one of: {allowed}")
