"""Strategies for combining a scraped value with the value already stored."""

from collections.abc import Callable
from datetime import date

type Strategy[Scrape, Existing, Output = Scrape | Existing] = Callable[
    [Scrape, Existing], Output
]


def overwrite[T](scrape: T | None, db: T | None) -> T | None:
    """Merge strategy that always overwrites the existing value with the scraped value."""
    return scrape


def overwrite_if_present[T](scrape: T | None, db: T | None) -> T | None:
    """Merge strategy that overwrites the existing value only when the scraped value is present (i.e. not `None`), otherwise keeping the DB value."""
    return db if scrape is None else scrape


def overwrite_if_nonblank(scrape: str | None, db: str | None) -> str:
    """Merge strategy for text that keeps the DB value when the scraped text is missing or empty. Never returns `None`, so it suits non-null text columns."""
    return scrape or db or ""


def keep_latest(scrape: date | None, db: date | None) -> date | None:
    """Merge strategy that keeps the later of the scraped and DB dates, for dates that only move forward such as a docket's last filing."""
    return max((d for d in (scrape, db) if d is not None), default=None)
