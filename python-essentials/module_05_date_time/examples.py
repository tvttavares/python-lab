"""Convert a fixed UTC instant to a fixed offset."""

from datetime import datetime, timedelta, timezone


def to_offset(instant: datetime, hours: int) -> datetime:
    if instant.tzinfo is None or instant.utcoffset() is None:
        raise ValueError("instant must be timezone-aware")
    return instant.astimezone(timezone(timedelta(hours=hours)))


def main() -> None:
    instant = datetime(2026, 1, 15, 12, 0, tzinfo=timezone.utc)
    print(f"UTC: {instant.isoformat()}")
    print(f"UTC-04: {to_offset(instant, -4).isoformat()}")


if __name__ == "__main__":
    main()
