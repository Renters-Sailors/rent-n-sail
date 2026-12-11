import { httpResource } from '@angular/common/http';
import { computed, Service, resourceFromSnapshots, Signal, ResourceSnapshot } from '@angular/core';
import { OpeningHours } from './opening-hours/opening-hours';
import { RentalEquipment } from './rental-equipment/rental-equipment';

@Service()
export class PublicDataService {
  /** All rental equipment; `reload()` refreshes the whole cache. */
  readonly equipment = httpResource<readonly RentalEquipment[]>(() => 'rental_equipment', {
    defaultValue: [],
  });

  readonly openingHours = httpResource<readonly OpeningHours[]>(() => 'opening-hours');

  readonly isLoading = computed(() => this.equipment.isLoading() || this.openingHours.isLoading());

  /** All rental equipment by id; empty while the list has an error. */
  readonly equipmentById = computed(
    () =>
      new Map(
        (this.equipment.hasValue() ? this.equipment.value() : []).map((item) => [item.id, item]),
      ),
  );

  /** One item from the list, undefined when no item has that id; `reload()` reloads the list. */
  equipmentItem(id: Signal<number>) {
    const snapshot = computed<ResourceSnapshot<RentalEquipment | undefined>>(() => {
      const list = this.equipment.snapshot();
      return list.status === 'error'
        ? list
        : {
            status: list.status,
            value: this.equipmentById().get(id()),
          };
    });
    return Object.assign(resourceFromSnapshots(snapshot), {
      reload: () => this.equipment.reload(),
    });
  }
}
