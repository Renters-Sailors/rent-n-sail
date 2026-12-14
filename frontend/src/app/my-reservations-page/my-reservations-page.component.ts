import { CurrencyPipe, I18nPluralPipe } from '@angular/common';
import { Component, computed, inject, signal } from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import { AuthService } from '../auth/auth.service';
import { PublicDataService } from '../public-data.service';
import { RentalImageComponent } from '../rental-equipment/rental-image/rental-image.component';
import { cancellationCutoffDays } from '../reservation/cancellation';
import { Reservation } from '../reservation/reservation';
import { ReservationService } from '../reservation/reservation.service';
import { agenda } from './agenda';

/** Lists the user's booked rentals as an agenda: by day, then by start time. */
@Component({
  imports: [CurrencyPipe, I18nPluralPipe, RentalImageComponent, RouterLink],
  selector: 'app-my-reservations-page',
  styleUrl: './my-reservations-page.component.scss',
  templateUrl: './my-reservations-page.component.html',
})
export class MyReservationsPageComponent {
  private readonly publicData = inject(PublicDataService);
  private readonly reservationService = inject(ReservationService);
  protected readonly reservations = this.reservationService.reservations;

  /** Ids of reservations whose cancellation is in flight. */
  protected readonly cancelling = signal<ReadonlySet<Reservation['id']>>(new Set());
  /** Why the last cancellation failed, if it did. */
  protected readonly cancelError = signal<string | null>(null);
  /** Mirror of the backend cutoff; shown in the disabled button's tooltip. */
  protected readonly cancellationCutoffDays = cancellationCutoffDays;

  /** Whether the cancellation cutoff still allows cancelling this reservation. */
  protected cancellable(reservation: Reservation): boolean {
    const cutoff = Temporal.Now.plainDateISO().add({ days: cancellationCutoffDays });
    return Temporal.PlainDate.compare(reservation.date, cutoff) >= 0;
  }

  /** The reservations by day; see `agenda`. */
  protected readonly days = computed(() =>
    agenda(this.reservations.value(), this.publicData.equipmentById()),
  );
  // `i18nPlural` messages; `#` stands for the count. See `capacityNoun` for the keys.
  protected readonly hoursNoun = { '=1': '1 hour', other: '# hours' };

  protected readonly auth = inject(AuthService);
  private readonly router = inject(Router);

  protected async cancel(id: Reservation['id'], name: string): Promise<void> {
    if (!confirm(`Cancel your ${name} reservation?`)) {
      return;
    }
    this.cancelError.set(null);
    this.cancelling.update((ids) => new Set(ids).add(id));
    try {
      await this.reservationService.cancel(id);
    } catch {
      this.cancelError.set('This reservation can no longer be cancelled.');
    } finally {
      this.cancelling.update((ids) => {
        const next = new Set(ids);
        next.delete(id);
        return next;
      });
    }
  }

  protected async signOut(): Promise<void> {
    await this.auth.signOut();
    await this.router.navigateByUrl('/');
  }
}
