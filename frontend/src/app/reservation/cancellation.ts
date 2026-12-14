/**
 * How many days before the reservation day cancellation closes. Mirrors
 * `backend/reservation/cancellation.py`; with 1, today's and past reservations
 * cannot be cancelled. The backend remains the authority.
 */
export const cancellationCutoffDays = 1;
