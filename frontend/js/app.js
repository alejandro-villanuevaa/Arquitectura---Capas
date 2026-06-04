/**
 * app.js — Punto de entrada principal del frontend SIRU
 *
 * Responsabilidades:
 *  - Inicializar el router
 *  - Registrar listeners globales (sidebar, búsqueda)
 *  - Exponer utilidades globales (showToast)
 */

import { Router } from './router.js';
import { registerAll } from './modules/modules.js';

// ── Utilidades globales ─────────────────────────────────────────────────────

/**
 * Muestra una notificación flotante (toast).
 * @param {string} msg   Texto del mensaje
 * @param {'success'|'warning'|'error'|''} type  Color del toast
 */
export function showToast(msg, type = '') {
  let container = document.querySelector('.toast-container');
  if (!container) {
    container = document.createElement('div');
    container.className = 'toast-container';
    document.body.appendChild(container);
  }
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  const icon = type === 'error' ? 'ti-alert-circle'
             : type === 'warning' ? 'ti-alert-triangle'
             : 'ti-check-circle';
  toast.innerHTML = `<i class="ti ${icon}"></i> ${msg}`;
  container.appendChild(toast);

  setTimeout(() => {
    toast.style.cssText += 'opacity:0;transform:translateX(40px);transition:.3s';
    setTimeout(() => toast.remove(), 300);
  }, 3000);
}

/** Genera las iniciales de un nombre completo (máx. 2 letras). */
export function avatarInitials(name) {
  return name.trim().split(/\s+/).slice(0, 2).map(w => w[0]).join('').toUpperCase();
}

/** Devuelve un <span class="pill ..."> según el estado. */
export function pill(estado) {
  const map = {
    'Activo':          'pill-green',
    'Pagada':          'pill-green',
    'Tiempo Completo': 'pill-blue',
    'Aprobado':        'pill-green',
    'Inactivo':        'pill-gray',
    'Pendiente':       'pill-amber',
    'Medio Tiempo':    'pill-amber',
    'En revisión':     'pill-amber',
    'Graduado':        'pill-purple',
    'Graduada':        'pill-purple',
    'Vencida':         'pill-red',
  };
  return `<span class="pill ${map[estado] ?? 'pill-gray'}">${estado}</span>`;
}

// ── Bootstrap ───────────────────────────────────────────────────────────────

document.addEventListener('DOMContentLoaded', () => {
  // 1. Registrar todos los módulos en el router
  const router = new Router({
    contentEl:    document.getElementById('module-content'),
    breadcrumbEl: document.getElementById('breadcrumb-text'),
    navItems:     document.querySelectorAll('.nav-item[data-module]'),
  });
  registerAll(router);

  // 2. Sidebar toggle
  document.getElementById('menu-toggle')?.addEventListener('click', () => {
    document.getElementById('sidebar').classList.toggle('collapsed');
  });

  // 3. Búsqueda global — reenvía al módulo activo si lo soporta
  document.getElementById('global-search')?.addEventListener('input', e => {
    router.search(e.target.value.trim());
  });

  // 4. Carga inicial
  router.navigate('dashboard');
});