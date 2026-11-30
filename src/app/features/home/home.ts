import { ChangeDetectionStrategy, Component, computed, inject } from '@angular/core';
import { RouterLink } from '@angular/router';
import { AuthService } from '../../core/auth/auth.service';
import { BookingStore } from '../../core/services/booking.store';
import { CatalogStore } from '../../core/services/catalog.store';
import { GYM, accentFor, imageFor } from '../../core/data/catalog';
import { money, toIso, longDate } from '../../core/utils/date';
import { PlateMeter } from '../../shared/ui/plate-meter';
import { SectionTitle } from '../../shared/ui/section-title';
import { PlanList } from '../../shared/plan-list';
import { Icon, IconName } from '../../shared/ui/icon';
import { ConfigService } from '../../core/config/app-config';

@Component({
  selector: 'bs-home',
  imports: [RouterLink, PlateMeter, SectionTitle, PlanList, Icon],
  changeDetection: ChangeDetectionStrategy.OnPush,
  templateUrl: './home.html',
  styleUrl: './home.css',
})
export default class Home {
  private readonly store = inject(BookingStore);
  private readonly catalog = inject(CatalogStore);
  protected readonly auth = inject(AuthService);
  protected readonly cfg = inject(ConfigService).value;
  protected readonly on = this.cfg.inicio;
  protected readonly disciplines = this.catalog.disciplines;
  protected readonly imageFor = imageFor;
  protected readonly accent = accentFor;
  protected readonly gym = GYM;
  protected readonly money = money;
  protected readonly sessionsLoaded = this.store.sessionsLoaded;

  protected readonly guarantees: { icon: IconName; text: string }[] = [
    { icon: 'bolt', text: 'Primera clase gratis' },
    { icon: 'tag', text: 'Sin matrícula ni permanencia' },
    { icon: 'users', text: '1 a 1 o máximo 3 por clase' },
    { icon: 'clock', text: 'Cancela hasta 3 h antes' },
  ];

  protected readonly posters = [
    { src: 'img/p-nivel.webp', alt: 'Afiche: Entrena a tu nivel. Agenda tu evaluación gratis.' },
    { src: 'img/p-box.webp', alt: 'Afiche: Clases de box. Despierta tu guerrero.' },
    { src: 'img/p-fuerte.webp', alt: 'Afiche: Más fuerte que ayer.' },
    { src: 'img/p-disciplina.webp', alt: 'Afiche: Disciplina o nada. No más excusas.' },
    { src: 'img/p-version.webp', alt: 'Afiche: Empieza tu mejor versión. Primera clase gratis.' },
    { src: 'img/p-imparable.webp', alt: 'Afiche: Elige ser imparable.' },
  ];

  /** Next classes with seats: the store's "buy now" row. */
  protected readonly upcoming = computed(() => {
    const now = Date.now();
    return this.store.sessions().filter((x) => new Date(x.startsAt).getTime() > now && x.taken < x.capacity).slice(0, 10);
  });

  protected readonly steps = [
    { title: 'Elige clase y hora', body: 'Elige 1 a 1 o semi personalizado. Las clases se reservan con al menos 24 horas de anticipación.' },
    { title: 'Deja tus datos', body: 'Nombre, correo y teléfono. Sin crear cuenta para tu primera clase.' },
    { title: 'Llega y entrena', body: 'Te avisamos 2 horas antes. Si no puedes, cancelas desde la app.' },
  ];

  protected readonly faq = [
    { q: '¿Necesito experiencia previa?', a: 'No. Con la evaluación de capacidades físicas y antropométrica medimos tu nivel y el coach adapta cada sesión a tu objetivo.' },
    { q: '¿Qué llevo a mi primera clase?', a: 'Ropa cómoda, zapatillas, agua y toalla.' },
    { q: '¿Puedo cancelar una reserva?', a: 'Sí, desde Mis reservas. Solo recuperas la clase del plan si cancelas con más de 3 horas de anticipación. En la promo 20 sesiones las clases perdidas no se recuperan.' },
    { q: '¿Hay matrícula o permanencia?', a: 'No. Contratas un plan mensual y decides cada mes si renuevas. El pago del mes se realiza entre el 30 y el 3 del mes siguiente.' },
    { q: '¿Cómo pago?', a: 'Con Webpay (débito o crédito) o Mercado Pago, directamente al reservar o al contratar tu plan.' },
  ];

  protected readonly isToday = (iso: string) => iso === toIso(new Date());
  protected readonly dayLabel = (iso: string) => {
    if (this.isToday(iso)) return 'Hoy';
    const tomorrow = new Date();
    tomorrow.setDate(tomorrow.getDate() + 1);
    return iso === toIso(tomorrow) ? 'Mañana' : longDate(iso).split(',')[0];
  };
}
