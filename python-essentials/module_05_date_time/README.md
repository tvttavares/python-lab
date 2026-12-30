# 05: Date and time

Python's standard-library `datetime` module represents calendar dates, clock
times, instants with offsets, and elapsed durations. It serves a similar
purpose to parts of Java's `java.time`, but the types and APIs are not
one-to-one.

## Run and inspect

From `python-essentials`:

```powershell
python -m module_05_date_time.examples
python -m unittest module_05_date_time.test_examples -v
```

The example starts with a fixed UTC-aware `datetime`, then converts it to a
fixed UTC-04:00 offset. `to_offset` checks both `tzinfo` and `utcoffset()`:
having a `tzinfo` object alone does not guarantee that the value has a usable
offset. Rejecting a naive datetime avoids silently pretending that an
unspecified local clock reading identifies a global instant.

`astimezone` expresses the same instant in another offset; it does not add or
subtract four hours from the instant itself. The test deliberately converts a
time near midnight so that the local date changes, then checks equality with
the original aware datetime to show that both values refer to the same moment.

## Fixed offsets are not time zones

`timezone(timedelta(hours=-4))` is a constant offset. It has no location,
historical rules, or daylight-saving transitions. A city or region such as
`America/New_York` can have different offsets on different dates. Python's
`zoneinfo.ZoneInfo` uses IANA time-zone rules when the operating system
provides a time-zone database; some Windows installations may need a separate
`tzdata` package. That dependency is not added to this standard-library-only
module yet.

Avoid converting a naive datetime by guessing the machine's local zone. Make
the interpretation explicit at the boundary, and store/compare aware
timestamps for instants. A date such as a birthday is a calendar date, not an
instant, so it should not be given an arbitrary timezone.

## Tests and limitations

The tests cover two important contracts: conversion preserves the instant
even when the displayed date changes, and naive values are rejected. They use
fixed inputs rather than the current clock so results are repeatable.
`datetime` comparisons and offsets also have range and awareness rules; this
small example does not model a complete scheduling system.

## Practice

1. Change the UTC time to one just before midnight and predict the converted
   date.
2. Compare `.replace(tzinfo=...)` with `.astimezone(...)`. One attaches or
   replaces metadata; the other converts a known instant.
3. Add parsing/formatting with `fromisoformat()` and `isoformat()`.
4. Later, compare two named `ZoneInfo` regions across a daylight-saving
   transition, and test the zone-data prerequisite on Windows and Linux.

Parsing, formatting, `timedelta` arithmetic, named zones, DST gaps/overlaps,
and clock injection for tests are planned extensions.
