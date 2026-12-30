"""HTT ledger row outcomes, independent of the clause-level scope register."""

ASSESSED = ("proved", "reused", "refuted")
OUTSIDE_ASSESSMENT = ("excluded", "deferred", "external", "blocked", "planned")
STATUSES = ASSESSED + OUTSIDE_ASSESSMENT
RESOLVED = ASSESSED + ("excluded",)
OPEN_STATUSES = tuple(status for status in OUTSIDE_ASSESSMENT if status not in RESOLVED)
