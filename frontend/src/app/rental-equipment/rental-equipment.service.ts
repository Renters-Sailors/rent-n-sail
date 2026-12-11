import {httpResource} from '@angular/common/http';
import {computed, resourceFromSnapshots, ResourceSnapshot, Service, Signal} from '@angular/core';
import {RentalEquipment} from './rental-equipment';

/**
 * All rental equipment, loaded once before the app starts (see `app.config.ts`) and shared by
 * every page. The list is the cache: reloading it refreshes every item.
 */
@Service()
export class RentalEquipmentService {
  /** All rental equipment; `reload()` refreshes the whole cache. */
  readonly all = httpResource<readonly RentalEquipment[]>(() => 'rental_equipment', {
    defaultValue: [],
  });

  /** All rental equipment by id; empty while the list has an error. */
  readonly byId = computed(
    () => new Map((this.all.hasValue() ? this.all.value() : []).map((item) => [item.id, item])),
  );

  /** One item from the list, undefined when no item has that id; `reload()` reloads the list. */
  item(id: Signal<number>) {
    const snapshot = computed<ResourceSnapshot<RentalEquipment | undefined>>(() => {
      const list = this.all.snapshot();
      return list.status === 'error'
        ? list
        : {
          status: list.status,
          value: this.byId().get(id())
        };
    });
    return {
      ...resourceFromSnapshots(snapshot),
      reload: () => this.all.reload()
    };
  }
}
