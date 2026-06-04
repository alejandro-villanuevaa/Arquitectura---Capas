/**
 * modules/dashboard.js — Módulo Panel Principal
 *
 * Exporta DashboardModule con:
 *  - label:       texto del breadcrumb
 *  - render():    HTML del módulo
 *  - afterRender(): lógica post-inserción (gráficas, calendario)
 */

// Datos de muestra — en producción vendrían de una llamada a tu backend Python
const STATS = {
  estudiantesActivos: 6,
  matriculas: 5,
  matriculasPagadas: 3,
  promedioInstitucional: 3.94,
  graduados2025: 38,
};

const ACTIVIDAD = [
  { tipo: 'green',  texto: 'Nueva matrícula registrada — Ana Martínez (Ing. Sistemas)', tiempo: 'Hace 10 min' },
  { tipo: 'blue',   texto: 'Calificaciones publicadas — Cálculo III, sección 03',       tiempo: 'Hace 35 min' },
  { tipo: 'amber',  texto: 'Pago pendiente — Juan Torres vence en 2 días',              tiempo: 'Hace 1 hora'  },
  { tipo: 'purple', texto: '3 solicitudes de grado recibidas para revisión',            tiempo: 'Hace 2 horas' },
  { tipo: 'green',  texto: 'Estudiante Valentina Cruz marcada como Graduada',           tiempo: 'Ayer, 4:30 pm'},
  { tipo: 'blue',   texto: 'Horario periodo 2025-2 generado automáticamente',           tiempo: 'Ayer, 9:00 am'},
];

const PROGRAMAS = [
  { nombre: 'Ing. Sistemas', pct: 30, color: '#6366f1' },
  { nombre: 'Medicina',      pct: 22, color: '#10b981' },
  { nombre: 'Derecho',       pct: 18, color: '#3b82f6' },
  { nombre: 'Administración',pct: 15, color: '#f59e0b' },
  { nombre: 'Psicología',    pct: 15, color: '#ef4444' },
];

// Datos de barras mensuales (matrículas por mes)
const MONTHLY = [42, 38, 51, 46, 58, 61, 55, 48, 63, 70, 65, 59];
const MONTH_LABELS = ['E','F','M','A','M','J','J','A','S','O','N','D'];
const CURRENT_MONTH = new Date().getMonth(); // índice 0-based

export const DashboardModule = {
  label: 'Inicio',

  render() {
    return `
    <div class="page-header">
      <h1 class="page-title">Bienvenido, Admin 👋</h1>
      <p class="page-subtitle">Resumen del periodo académico 2025-1 — actualizado hoy</p>
    </div>

    <!-- Tarjetas de estadísticas -->
    <div class="stats-grid">
      ${_statCard('purple','ti-users',      'Estudiantes activos',   STATS.estudiantesActivos, '+12% vs semestre anterior','up')}
      ${_statCard('green', 'ti-clipboard-list','Matrículas activas',  STATS.matriculas, `${STATS.matriculasPagadas} pagadas`,'neutral')}
      ${_statCard('amber', 'ti-certificate', 'Promedio institucional',STATS.promedioInstitucional.toFixed(2), '+0.2 este semestre','up')}
      ${_statCard('blue',  'ti-award',       'Graduados 2025',        STATS.graduados2025, '+5 pendientes','up')}
    </div>

    <div class="grid-2-1">
      <!-- Gráfica mensual -->
      <div class="card">
        <div class="card-header">
          <span class="card-title"><i class="ti ti-chart-bar"></i>Matrículas por mes</span>
          <select class="form-select" style="width:auto;padding:4px 10px;font-size:12px">
            <option>2025</option><option>2024</option>
          </select>
        </div>
        <div class="card-body">
          <div class="bar-chart" id="monthly-chart"></div>
          <div id="month-labels" style="display:flex;gap:6px;margin-top:8px;justify-content:center;flex-wrap:wrap"></div>
        </div>
      </div>

      <!-- Mini calendario -->
      <div class="card">
        <div class="card-header">
          <span class="card-title"><i class="ti ti-calendar"></i>Calendario</span>
        </div>
        <div class="card-body">
          <div id="mini-calendar"></div>
        </div>
      </div>
    </div>

    <div class="grid-2">
      <!-- Actividad reciente -->
      <div class="card">
        <div class="card-header">
          <span class="card-title"><i class="ti ti-activity"></i>Actividad reciente</span>
          <button class="btn btn-ghost" style="font-size:12px;padding:5px 10px">Ver todo</button>
        </div>
        <div class="card-body" style="padding-top:8px">
          <div class="activity-list">
            ${ACTIVIDAD.map(a => `
            <div class="activity-item">
              <div class="activity-dot dot-${a.tipo}"></div>
              <div>
                <p class="activity-text">${a.texto}</p>
                <p class="activity-time">${a.tiempo}</p>
              </div>
            </div>`).join('')}
          </div>
        </div>
      </div>

      <!-- Distribución por programa -->
      <div class="card">
        <div class="card-header">
          <span class="card-title"><i class="ti ti-school"></i>Distribución por programa</span>
        </div>
        <div class="card-body">
          ${PROGRAMAS.map(p => `
          <div class="progress-bar-wrap">
            <span class="progress-label">${p.nombre}</span>
            <div class="progress-track">
              <div class="progress-fill" style="width:${p.pct}%;background:${p.color}"></div>
            </div>
            <span class="progress-val">${p.pct}%</span>
          </div>`).join('')}
        </div>
      </div>
    </div>`;
  },

  afterRender() {
    _renderBarChart();
    _renderMiniCalendar();
  },
};

// ── Helpers privados ──────────────────────────────────────────────────────────

function _statCard(color, icon, label, value, delta, deltaType) {
  return `
  <div class="stat-card">
    <div class="stat-icon ${color}"><i class="ti ${icon}"></i></div>
    <div class="stat-body">
      <p class="stat-label">${label}</p>
      <p class="stat-value">${value}</p>
      <span class="stat-delta ${deltaType}">
        ${deltaType === 'up' ? '<i class="ti ti-trending-up"></i>' : ''}${delta}
      </span>
    </div>
  </div>`;
}

function _renderBarChart() {
  const chartEl  = document.getElementById('monthly-chart');
  const labelsEl = document.getElementById('month-labels');
  if (!chartEl) return;

  const max = Math.max(...MONTHLY);

  chartEl.innerHTML = MONTHLY.map((v, i) => `
    <div class="bar-col">
      <div class="bar"
        style="height:${Math.round((v / max) * 100)}%;background:${i === CURRENT_MONTH ? 'var(--accent)' : '#cbd5e1'}"
        title="${MONTH_LABELS[i]}: ${v}">
      </div>
    </div>`).join('');

  if (labelsEl) {
    labelsEl.innerHTML = MONTH_LABELS.map((m, i) => `
      <span style="flex:1;text-align:center;font-size:10px;
        color:${i === CURRENT_MONTH ? 'var(--accent)' : 'var(--text-muted)'};
        font-weight:${i === CURRENT_MONTH ? 600 : 400}">${m}</span>`
    ).join('');
  }
}

function _renderMiniCalendar() {
  const el = document.getElementById('mini-calendar');
  if (!el) return;

  const now   = new Date();
  const year  = now.getFullYear();
  const month = now.getMonth();
  const today = now.getDate();
  const events = [5, 12, 15, 19, 22, 26];
  const dayNames = ['Do','Lu','Ma','Mi','Ju','Vi','Sa'];
  const firstDay    = new Date(year, month, 1).getDay();
  const daysInMonth = new Date(year, month + 1, 0).getDate();
  const monthName   = now.toLocaleString('es-ES', { month: 'long', year: 'numeric' });

  el.innerHTML = `
  <div class="cal-header">
    <button class="cal-nav" aria-label="Mes anterior"><i class="ti ti-chevron-left"></i></button>
    <span class="cal-month" style="text-transform:capitalize">${monthName}</span>
    <button class="cal-nav" aria-label="Mes siguiente"><i class="ti ti-chevron-right"></i></button>
  </div>
  <div class="cal-grid">
    ${dayNames.map(d => `<div class="cal-day-name">${d}</div>`).join('')}
    ${Array(firstDay).fill('<div class="cal-day empty"></div>').join('')}
    ${Array.from({ length: daysInMonth }, (_, i) => {
      const d   = i + 1;
      const cls = [
        d === today          ? 'today'     : '',
        events.includes(d)   ? 'has-event' : '',
      ].join(' ').trim();
      return `<div class="cal-day ${cls}">${d}</div>`;
    }).join('')}
  </div>`;
}