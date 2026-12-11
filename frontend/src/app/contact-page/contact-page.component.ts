import { Component, computed, inject } from '@angular/core';
import { PublicDataService } from '../public-data.service';
import { weeklyHours } from './weekly-hours';

@Component({
  selector: 'app-contact-page',
  styleUrl: './contact-page.component.scss',
  templateUrl: './contact-page.component.html',
})
export class ContactPageComponent {
  protected readonly business = {
    name: "Rent'n'Sail",
    street: '12 Harbour Promenade',
    postalCode: '81-350',
    city: 'Gdynia',
    country: 'Poland',
    phone: '+48 58 123 45 67',
    email: 'hello@rent-n-sail.example',
  };

  private readonly week = inject(PublicDataService).openingHours;
  protected readonly openingHours = computed(() =>
    this.week.hasValue() ? weeklyHours(this.week.value()) : [],
  );

  protected readonly people = [
    {
      name: 'Anna Kowalska',
      role: 'Bookings and group trips',
      phone: '+48 600 111 222',
      email: 'anna@rent-n-sail.example',
    },
    {
      name: 'Piotr Nowak',
      role: 'Equipment and safety briefings',
      phone: '+48 600 333 444',
      email: 'piotr@rent-n-sail.example',
    },
  ];

  protected telHref(phone: string): string {
    return `tel:${phone.replaceAll(' ', '')}`;
  }
}
