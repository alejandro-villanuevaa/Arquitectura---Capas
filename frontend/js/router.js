/**
 * router.js — Router SPA del frontend SIRU
 *
 * Cada módulo se registra con:
 *   router.register(name, { label, render, onSearch? })
 *
 * router.navigate(name, ...args) carga el módulo y actualiza la UI.
 * router.search(query)           delega la búsqueda al módulo activo.
 */

export class Router {
  /**
   * @param {{ contentEl: HTMLElement, breadcrumbEl: HTMLElement, navItems: NodeList }} opts
   */
  constructor({ contentEl, breadcrumbEl, navItems }) {
    this._contentEl    = contentEl;
    this._breadcrumbEl = breadcrumbEl;
    this._navItems     = navItems;
    this._modules      = new Map();   // name → { label, render, onSearch }
    this._current      = null;

    // Delegar clics de navegación
    navItems.forEach(btn => {
      btn.addEventListener('click', () => this.navigate(btn.dataset.module));
    });
  }

  /**
   * Registra un módulo en el router.
   * @param {string} name    Identificador único (ej. 'dashboard')
   * @param {{ label: string, render: Function, onSearch?: Function }} mod
   */
  register(name, mod) {
    this._modules.set(name, mod);
  }

  /**
   * Navega a un módulo, pasando argumentos opcionales a render().
   * @param {string} name
   * @param {...any} args  Argumentos extra para render()
   */
  navigate(name, ...args) {
    const mod = this._modules.get(name);
    if (!mod) {
      console.warn(`[Router] Módulo no registrado: "${name}"`);
      return;
    }

    this._current = name;

    // Actualizar nav activo
    this._navItems.forEach(btn => {
      btn.classList.toggle('active', btn.dataset.module === name);
    });

    // Actualizar breadcrumb
    if (this._breadcrumbEl) this._breadcrumbEl.textContent = mod.label ?? name;

    // Renderizar con animación
    const el = this._contentEl;
    el.innerHTML = mod.render(...args);
    el.classList.remove('fade-in');
    void el.offsetWidth;             // reflow para reiniciar animación
    el.classList.add('fade-in');

    // Ejecutar hook post-render si existe
    mod.afterRender?.();
  }

  /**
   * Delega la búsqueda al módulo activo (si implementa onSearch).
   * @param {string} query
   */
  search(query) {
    if (!this._current) return;
    const mod = this._modules.get(this._current);
    if (mod?.onSearch) {
      const el = this._contentEl;
      el.innerHTML = mod.onSearch(query);
      el.classList.remove('fade-in');
      void el.offsetWidth;
      el.classList.add('fade-in');
    }
  }

  /** Devuelve el nombre del módulo activo. */
  get current() { return this._current; }
}