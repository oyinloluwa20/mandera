"""Helpers for introducing configurable data quality issues into generated data."""

import random
from typing import Any


def introduce_customer_issues(customer: dict[str, Any], config: dict[str, Any]) -> dict[str, Any]:
    """Apply a small set of deterministic data quality issues to a customer record."""
    if not config:
        return customer

    mutated = dict(customer)

    if config.get("introduce_nulls", False):
        for field in config.get("null_fields", []):
            if random.random() < config.get("null_probability", 0.0):
                mutated[field] = None

    if config.get("introduce_duplicates", False):
        if random.random() < config.get("duplicate_probability", 0.0):
            mutated["email"] = customer.get("email")

    if config.get("introduce_incorrect_formats", False):
        if random.random() < config.get("format_probability", 0.0):
            mutated["phone"] = "invalid-phone"

    return mutated
