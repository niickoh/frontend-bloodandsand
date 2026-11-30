import { ChangeDetectionStrategy, Component, computed, input } from '@angular/core';

const LABELS: Record<string, [string, string]> = {
  // bookings
  pending_payment: ['Esperando pago', 'warn'],
  confirmed: ['Confirmada', 'ok'],
  attended: ['Asistió', 'info'],
  no_show: ['No vino', 'bad'],
  cancelled: ['Cancelada', 'off'],
  // orders
  pending: ['Pendiente', 'warn'],
  paid: ['Pagada', 'ok'],
  failed: ['Rechazada', 'bad'],
  expired: ['Expirada', 'off'],
  refunded: ['Reembolsada', 'info'],
  // sessions / users
  scheduled: ['Programada', 'ok'],
  active: ['Activa', 'ok'],
  inactive: ['Inactiva', 'off'],
};

@Component({
  selector: 'bs-status',
  changeDetection: ChangeDetectionStrategy.OnPush,
  host: { class: 'inline-block' },
  // Tinted pill + dot: readable at a glance, and the dot keeps it clear without color vision.
  template: `<span class="inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 text-xs font-semibold whitespace-nowrap" [class]="TONES[tone()]"><span class="size-1.5 rounded-full bg-current"></span>{{ label() }}</span>`,
})
export class Status {
  readonly value = input.required<string>();
  protected readonly label = computed(() => LABELS[this.value()]?.[0] ?? this.value());
  protected readonly tone = computed(() => LABELS[this.value()]?.[1] ?? 'off');
  protected readonly TONES: Record<string, string> = {
    ok: 'bg-ok/15 text-ok',
    warn: 'bg-blood/10 text-bone',
    info: 'bg-bone/10 text-bone',
    bad: 'bg-blood/15 text-blood',
    off: 'bg-bone/5 text-ash',
  };
}

export const PAYMENT_LABEL: Record<string, string> = {
  free: 'Gratis',
  plan: 'Con plan',
  paid: 'Pagada',
  staff: 'Agregada por staff',
};

export const PROVIDER_LABEL: Record<string, string> = {
  fake: 'Prueba',
  webpay: 'Webpay',
  mercadopago: 'Mercado Pago',
};
