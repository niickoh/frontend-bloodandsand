import Swal from 'sweetalert2';

/** Branded SweetAlert2 confirm. Resolves true when the user accepts. */
export async function confirmDialog(text: string, opts: { title?: string; confirm?: string; danger?: boolean } = {}): Promise<boolean> {
  const r = await Swal.fire({
    title: opts.title ?? '¿Seguro?',
    text,
    icon: opts.danger === false ? 'question' : 'warning',
    showCancelButton: true,
    confirmButtonText: opts.confirm ?? 'Sí, continuar',
    cancelButtonText: 'Volver',
    reverseButtons: true,
    focusCancel: true,
    // An open <dialog> sits in the top layer and makes the rest of the page inert, so mount inside it.
    target: document.querySelector<HTMLElement>('dialog[open]') ?? 'body',
    background: 'var(--color-iron)',
    color: 'var(--color-bone)',
    confirmButtonColor: opts.danger === false ? 'var(--color-lime-dim)' : 'var(--color-blood-fill)',
    cancelButtonColor: 'var(--color-steel)',
    customClass: { popup: 'rounded-[var(--radius-card)] border border-steel' },
  });
  return r.isConfirmed;
}
