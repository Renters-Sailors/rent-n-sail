"""Cancellation policy.

Kept as a code constant until there is an admin UI; once there is, move it to the
database and serve it to the frontend from there.
"""

# How many days before the reservation day cancellation closes. With 1, a
# reservation can be cancelled until the end of the previous day; 0 also allows
# cancelling on the day itself. Raise it to require more notice.
CANCELLATION_CUTOFF_DAYS = 1
