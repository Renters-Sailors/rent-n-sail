import {
  computed,
  Service,
  resourceFromSnapshots,
  Resource,
  WritableResource,
} from '@angular/core';
import { RentalEquipment } from './rental-equipment';
import { httpResource } from '@angular/common/http';

@Service()
export class RentalEquipmentService {
  /** All rental equipment, loaded before the app starts; reload() refreshes the whole cache. */
  readonly all = httpResource<readonly RentalEquipment[]>(() => 'rental_equipment', { defaultValue: [] });

  public readonly byId = computed(() => new Map(this.all.value().map((e) => [e.id, e])));

  /** One item from the cache; reload() reloads the list. */
  item(id: () => number): Resource<RentalEquipment | undefined> & Pick<WritableResource<unknown>, 'reload'> {
    const snapshot = computed(() => ({ ...this.all.snapshot(), value: this.byId().get(id()) }));
    return Object.assign(resourceFromSnapshots(snapshot), { reload: () => this.all.reload() });
  }
}

