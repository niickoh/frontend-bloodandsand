import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import { NavigationEnd, Router, RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { filter, map } from 'rxjs';
import { Icon } from '../../shared/ui/icon';
import { ConfigService } from '../../core/config/app-config';
import { ADMIN_SECTIONS } from '../../core/config/guards';

/**
 * Admin shell. Desktop: sidebar. Phone: a bar with the current section and a "Menú" button
 * that opens every section full screen (big rows, one tap) and closes on choice.
 */
@Component({
  selector: 'bs-admin-layout',
  imports: [RouterOutlet, RouterLink, RouterLinkActive, Icon],
  changeDetection: ChangeDetectionStrategy.OnPush,
  host: { '(document:keydown.escape)': 'open.set(false)' },
  template: `
    <div class="mx-auto grid max-w-7xl md:grid-cols-[13rem_1fr]">
      <!-- Phone: current section + menu button -->
      <div class="sticky top-14 z-30 flex items-center justify-between gap-3 border-b border-bone/10 bg-ink/90 px-4 py-2.5 backdrop-blur-lg md:hidden">
        <p class="min-w-0 truncate text-sm font-semibold">
          <span class="text-ash">Panel ·</span> {{ current()?.label ?? 'Admin' }}
        </p>
        <button type="button" class="tape-ghost tape-sm shrink-0" (click)="open.set(true)" aria-haspopup="dialog" [attr.aria-expanded]="open()">
          <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16" /></svg>
          Menú
        </button>
      </div>

      @if (open()) {
        <div class="menu-in fixed inset-0 z-50 flex flex-col bg-ink md:hidden" role="dialog" aria-modal="true" aria-label="Secciones del panel">
          <div class="flex items-center justify-between px-4 pt-[calc(1rem+env(safe-area-inset-top))] pb-2">
            <p class="type-display text-3xl">Panel</p>
            <button type="button" class="grid size-11 place-items-center rounded-full border border-bone/25" (click)="open.set(false)" aria-label="Cerrar menú">
              <bs-icon name="x" [size]="22" />
            </button>
          </div>
          <nav aria-label="Panel de admin" class="flex-1 overflow-y-auto px-4 pt-2 pb-[calc(1.5rem+env(safe-area-inset-bottom))]">
            <ul class="panel divide-y divide-steel">
              @for (l of links; track l.to) {
                <li class="!px-0">
                  <a
                    [routerLink]="l.to"
                    routerLinkActive="!text-lime"
                    [routerLinkActiveOptions]="{ exact: l.to === '/admin' }"
                    (click)="open.set(false)"
                    class="flex min-h-15 items-center gap-4 px-4 text-lg font-semibold text-bone"
                  >
                    <span class="grid size-10 place-items-center rounded-full bg-iron-2"><bs-icon [name]="l.icon" [size]="20" /></span>
                    <span class="flex-1">{{ l.label }}</span>
                    <bs-icon name="chevron-right" [size]="18" class="text-ash" />
                  </a>
                </li>
              }
            </ul>
          </nav>
        </div>
      }

      <!-- Desktop: sidebar -->
      <nav aria-label="Panel de admin" class="sticky top-16 hidden h-[calc(100dvh-4rem)] flex-col gap-1 border-r border-bone/10 px-3 py-6 md:flex">
        <p class="px-3 pb-3 text-sm font-semibold text-ash">Panel de admin</p>
        @for (l of links; track l.to) {
          <a
            [routerLink]="l.to"
            routerLinkActive="!bg-lime !text-ink"
            [routerLinkActiveOptions]="{ exact: l.to === '/admin' }"
            class="flex min-h-10 items-center gap-2.5 rounded-full px-3.5 text-sm font-semibold text-bone/75 hover:bg-iron hover:text-bone"
          >
            <bs-icon [name]="l.icon" [size]="18" /> {{ l.label }}
          </a>
        }
      </nav>
      <div class="min-w-0 px-4 pt-6 pb-28 md:px-8 md:pt-8">
        <router-outlet />
      </div>
    </div>
  `,
  styles: `
    .menu-in { animation: menu-in 0.22s cubic-bezier(0.16, 1, 0.3, 1) both; }
    @keyframes menu-in { from { opacity: 0; transform: translateY(12px); } }
    @media (prefers-reduced-motion: reduce) { .menu-in { animation: none; } }
  `,
})
export default class AdminLayout {
  private readonly admin = inject(ConfigService).value.admin;
  private readonly router = inject(Router);
  protected readonly links = ADMIN_SECTIONS.filter((s) => this.admin[s.key]);
  protected readonly open = signal(false);

  private readonly url = toSignal(
    this.router.events.pipe(
      filter((e) => e instanceof NavigationEnd),
      map(() => this.router.url),
    ),
    { initialValue: this.router.url },
  );
  /** Longest matching section, so /admin/clases/12 reads "Clases" and /admin reads "Resumen". */
  protected readonly current = computed(() => {
    const path = this.url().split('?')[0];
    return [...this.links].sort((a, b) => b.to.length - a.to.length).find((l) => path === l.to || path.startsWith(l.to + '/'));
  });
}
