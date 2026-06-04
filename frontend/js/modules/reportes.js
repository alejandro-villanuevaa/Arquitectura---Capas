/**
 * modules/reportes.js — Módulo Reportes
 */

import { showToast } from '../../app.js';

const REPORTES = [
  {
    id: 'estudiantes',
    icon: 'ti-users',
    titulo: 'Reporte de estudiantes',
    desc: 'Lista completa con estado académico y financiero',
    color: 'purple',
  },
  {
    id: 'matriculas',
    icon: 'ti-clipboard-list',
    titulo: 'Reporte de matrículas',
    desc: 'Resumen de pagos y estados del periodo',
    color: 'green',
  },
  {
    id: 'calificaciones',
    icon: 'ti-certificate',
    titulo: 'Reporte de calificaciones',
    desc: 'Promedios por materia y tasa de aprobación',
    color: 'amber',
  },
  {
    id: 'graduaciones',
    icon: 'ti-award',
    titulo: 'Reporte de graduaciones',
    desc: 'Cohortes de grado y métricas de egresados',
    color: 'blue',
  },
  {
    id: 'financiero',
    icon: 'ti-chart-bar',
    titulo: 'Reporte financiero',
    desc: 'Ingresos por matrícula y cartera pendiente',
    color: 'red',
  },
  {
    id: 'indicadores',
    icon: 'ti-chart-line',
    titulo: 'Indicadores institucionales',
    desc: 'KPIs académicos y tendencias semestrales',
    color: 'purple',
  },
];

export const ReportesModule = {
  label: 'Reportes',

  render() {
    return `
    <div class="page-header">
      <h1 class="page-title">Reportes</h1>
      <p class="page-subtitle">Genera y descarga informes académicos y administrativos</p>
    </div>

    <!-- Filtros de periodo -->
    <div class="card" style="margin-bottom:20px">
      <div class="card-body" style="display:flex;align-items:center;gap:16px;flex-wrap:wrap;padding:14px 20px">
        <div class="form-group" style="margin:0;flex-direction:row;align-items:center;gap:8px">
          <label class="form-label" style="margin:0;white-space:nowrap">Periodo</label>
          <select class="form-select" style="width:auto">
            <option>2025-1</option><option>2024-2</option><option>2024-1</option>
          </select>
        </div>
        <div class="form-group" style="margin:0;flex-direction:row;align-items:center;gap:8px">
          <label class="form-label" style="margin:0;white-space:nowrap">Programa</label>
          <select class="form-select" style="width:auto">
            <option>Todos</option>
            <option>Ingeniería de Sistemas</option><option>Medicina</option>
            <option>Derecho</option><option>Administración</option>
          </select>
        </div>
        <button class="btn btn-primary" id="btn-aplicar-filtros" style="margin-left:auto">
          <i class="ti ti-filter"></i>Aplicar filtros
        </button>
      </div>
    </div>

    <!-- Tarjetas de reportes -->
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px" id="reportes-grid">
      ${REPORTES.map(_reporteCard).join('')}
    </div>`;
  },

  afterRender() {
    document.getElementById('btn-aplicar-filtros')
      ?.addEventListener('click', () => showToast('Filtros aplicados'));

    // Delegación para PDF / Excel
    document.getElementById('reportes-grid')
      ?.addEventListener('click', e => {
        const pdf   = e.target.closest('.btn-pdf');
        const excel = e.target.closest('.btn-excel');
        if (pdf)   showToast(`Generando PDF — ${pdf.dataset.reporte}...`);
        if (excel) showToast(`Exportando Excel — ${excel.dataset.reporte}...`, 'success');
      });
  },
};

function _reporteCard(r) {
  return `
  <div class="card" style="transition:box-shadow .2s;cursor:default"
    onmouseenter="this.style.boxShadow='var(--shadow)'"
    onmouseleave="this.style.boxShadow=''">
    <div class="card-body" style="display:flex;gap:14px;align-items:flex-start">
      <div class="stat-icon ${r.color}" style="margin-top:2px">
        <i class="ti ${r.icon}"></i>
      </div>
      <div style="flex:1">
        <p style="font-weight:600;margin:0 0 4px">${r.titulo}</p>
        <p style="font-size:12.5px;color:var(--text-secondary);margin:0 0 12px">${r.desc}</p>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <button class="btn btn-ghost btn-pdf" data-reporte="${r.titulo}" style="font-size:12px;padding:5px 10px">
            <i class="ti ti-file-type-pdf"></i>PDF
          </button>
          <button class="btn btn-ghost btn-excel" data-reporte="${r.titulo}" style="font-size:12px;padding:5px 10px">
            <i class="ti ti-file-spreadsheet"></i>Excel
          </button>
        </div>
      </div>
    </div>
  </div>`;
}