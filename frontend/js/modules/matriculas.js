/**
 * modules/matriculas.js — Módulo Matrículas
 */

import { showToast, pill } from '../../app.js';

const MATRICULAS = [
  { id:'M001', estudiante:'Ana Martínez',   programa:'Ingeniería de Sistemas', periodo:'2025-1', estado:'Pagada',   monto:'$4.200.000',  fecha:'2025-01-15' },
  { id:'M002', estudiante:'Carlos Pérez',   programa:'Medicina',               periodo:'2025-1', estado:'Pagada',   monto:'$8.500.000',  fecha:'2025-01-14' },
  { id:'M003', estudiante:'Laura Gómez',    programa:'Derecho',                periodo:'2025-1', estado:'Pendiente',monto:'$3.900.000',  fecha:'2025-01-20' },
  { id:'M004', estudiante:'Juan Torres',    programa:'Administración',         periodo:'2025-1', estado:'Vencida',  monto:'$3.200.000',  fecha:'2024-12-30' },
  { id:'M005', estudiante:'Sofía Ramírez',  programa:'Psicología',             periodo:'2025-1', estado:'Pagada',   monto:'$3.600.000',  fecha:'2025-01-10' },
];

export const MatriculasModule = {
  label: 'Matrículas',

  render() {
    const pagadas   = MATRICULAS.filter(m => m.estado === 'Pagada').length;
    const pendientes= MATRICULAS.filter(m => m.estado === 'Pendiente').length;
    const vencidas  = MATRICULAS.filter(m => m.estado === 'Vencida').length;

    return `
    <div class="page-header" style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px">
      <div>
        <h1 class="page-title">Matrículas</h1>
        <p class="page-subtitle">Periodo académico 2025-1</p>
      </div>
      <button class="btn btn-primary" id="btn-nueva-matricula">
        <i class="ti ti-plus"></i>Nueva matrícula
      </button>
    </div>

    <div class="stats-grid" style="grid-template-columns:repeat(auto-fit,minmax(160px,1fr));margin-bottom:20px">
      <div class="stat-card">
        <div class="stat-icon green"><i class="ti ti-check"></i></div>
        <div class="stat-body"><p class="stat-label">Pagadas</p><p class="stat-value">${pagadas}</p></div>
      </div>
      <div class="stat-card">
        <div class="stat-icon amber"><i class="ti ti-clock"></i></div>
        <div class="stat-body"><p class="stat-label">Pendientes</p><p class="stat-value">${pendientes}</p></div>
      </div>
      <div class="stat-card">
        <div class="stat-icon red"><i class="ti ti-alert-circle"></i></div>
        <div class="stat-body"><p class="stat-label">Vencidas</p><p class="stat-value">${vencidas}</p></div>
      </div>
      <div class="stat-card">
        <div class="stat-icon blue"><i class="ti ti-currency-dollar"></i></div>
        <div class="stat-body"><p class="stat-label">Total recaudado</p><p class="stat-value" style="font-size:20px">$20.2M</p></div>
      </div>
    </div>

    <div class="card">
      <div class="card-header">
        <span class="card-title"><i class="ti ti-list"></i>Registro de matrículas</span>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <button class="btn btn-ghost" id="btn-exportar-mat" style="font-size:12px;padding:5px 10px">
            <i class="ti ti-download"></i>Exportar
          </button>
          <select class="form-select" id="mat-filter" style="width:auto;font-size:12px;padding:4px 10px">
            <option value="">Todos los estados</option>
            <option value="Pagada">Pagada</option>
            <option value="Pendiente">Pendiente</option>
            <option value="Vencida">Vencida</option>
          </select>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>ID</th><th>Estudiante</th><th>Programa</th><th>Periodo</th><th>Monto</th><th>Fecha</th><th>Estado</th></tr>
          </thead>
          <tbody id="mat-tbody">
            ${MATRICULAS.map(_matRow).join('')}
          </tbody>
        </table>
      </div>
    </div>`;
  },

  afterRender() {
    document.getElementById('btn-nueva-matricula')
      ?.addEventListener('click', () => showToast('Formulario de matrícula abierto'));

    document.getElementById('btn-exportar-mat')
      ?.addEventListener('click', () => showToast('Exportando a Excel...', 'success'));

    document.getElementById('mat-filter')
      ?.addEventListener('change', e => {
        const val = e.target.value;
        const rows = val
          ? MATRICULAS.filter(m => m.estado === val)
          : MATRICULAS;
        document.getElementById('mat-tbody').innerHTML = rows.map(_matRow).join('');
      });
  },
};

function _matRow(m) {
  return `
  <tr>
    <td style="font-family:monospace;color:var(--text-muted)">${m.id}</td>
    <td style="font-weight:500">${m.estudiante}</td>
    <td>${m.programa}</td>
    <td><span class="pill pill-blue">${m.periodo}</span></td>
    <td style="font-weight:600">${m.monto}</td>
    <td style="color:var(--text-secondary)">${m.fecha}</td>
    <td>${pill(m.estado)}</td>
  </tr>`;
}