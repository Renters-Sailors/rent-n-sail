import { IMAGE_CONFIG, IMAGE_LOADER } from '@angular/common';
import {
  ApplicationConfig,
  inject,
  provideAppInitializer,
  provideBrowserGlobalErrorListeners,
} from '@angular/core';
import { provideHttpClient, withInterceptors } from '@angular/common/http';
import { provideRouter, RouteReuseStrategy, withComponentInputBinding } from '@angular/router';
import { routes } from './app.routes';
import { KeepAliveRouteReuseStrategy } from './keep-alive-route-reuse-strategy';
import { provideClientHydration } from '@angular/platform-browser';
import { transientRetryInterceptor } from './api/transient-retry.interceptor';
import { backendApiInterceptor } from './backend-api-url';
import { rentalImageLoader } from './discover-rental-page/discover-rental-image-loader';
import { reservationsMockInterceptor } from './reservation/reservation.mock';
import { filter, firstValueFrom } from 'rxjs';
import { toObservable } from '@angular/core/rxjs-interop';
import { RentalEquipmentService } from './rental-equipment/rental-equipment.service';

export const appConfig: ApplicationConfig = {
  providers: [
    provideBrowserGlobalErrorListeners(),
    provideRouter(routes, withComponentInputBinding()),
    { provide: RouteReuseStrategy, useClass: KeepAliveRouteReuseStrategy },
    { provide: IMAGE_LOADER, useValue: rentalImageLoader },
    { provide: IMAGE_CONFIG, useValue: { breakpoints: [640, 960, 1440] } },
    provideHttpClient(
      withInterceptors([
        transientRetryInterceptor,
        backendApiInterceptor,
        // Sees URLs after `backendApiInterceptor` adds the /api/ prefix.
        reservationsMockInterceptor,
      ]),
    ),
    provideClientHydration(),
    // Every page uses the equipment list, and routes look items up in it synchronously. The app
    // starts even when the list fails to load.
    provideAppInitializer(() =>
      firstValueFrom(
        toObservable(inject(RentalEquipmentService).all.isLoading).pipe(
          filter((loading) => !loading),
        ),
      ),
    ),
  ],
};
