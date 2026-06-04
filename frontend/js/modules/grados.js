/**
 * modules/grados.js — Módulo Grados y Graduaciones
 */

import { showToast, pill } from '../../app.js';

const SOLICITUDES = [
  { id:'G001', nombre:'Valentina Cruz',    programa:'Contaduría',       promedio:4.1, fecha:'2025-06-15', estado:'Aprobado'    },
  { id:'G002', nombre:'Ricardo Suárez',    programa:'Ingeniería Civil',  promedio:3.9, fecha:'2025-06-20', estado:'En revisión' },
  { id:'G003', nombre:'Daniela Morales',   programa:'Medicina',          promedio:4.6, fecha:'2025-07-05', estado:'Pendiente'   },
  { id:'G004', nombre:'Sebastián Gil',     programa:'Psicología',        promedio:4.0, fecha:'2025-07-12', estado:'Aprobado'    },
];

export const GradosModule = {
  label: 'Grados',

  render() {
    const aprobados  = SOLICITUDES.filter(g => g.estado === 'Aprobado').length;
    const enRevision = SOLICITUDES.filter(g => g.estado === 'En revisión').length;

    return `
    <div class="page-header">
      <h1 class="page-title">Grados y Graduaciones</h1>
      <p class="page-subtitle">Seguimiento de solicitudes de grado — Cohorte 2025</p>
    </div>

    <div class="stats-grid" style="margin-bottom:20px">
      <div class="stat-card">
        <div class="stat-icon purple"><i class="ti ti-award"></i></div>
        <div class="stat-body"><p class="stat-label">Solicitudes totales</p><p class="stat-value">${SOLICITUDES.length}</p></div>
      </div>
      <div class="stat-card">
        <div class="stat-icon green"><i class="ti ti-check-circle"></i></div>
        <div class="stat-body"><p class="stat-label">Aprobadas</p><p class="stat-value">${aprobados}</p></div>
      </div>
      <div class="stat-card">
        <div class="stat-icon amber"><i class="ti ti-clock"></i></div>
        <div class="stat-body"><p class="stat-label">En revisión</p><p class="stat-value">${enRevision}</p></div>
      </div>
      <div class="stat-card">
        <div class="stat-icon blue"><i class="ti ti-calendar-event"></i></div>
        <div class="stat-body">
          <p class="stat-label">Próxima ceremonia</p>
          <p class="stat-value" style="font-size:18px">15 Jun</p>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-header">
        <span class="card-title"><i class="ti ti-list-check"></i>Solicitudes de grado</span>
        <button class="btn btn-primary" id="btn-nueva-solicitud" style="font-size:12px;padding:6px 12px">
          <i class="ti ti-plus"></i>Nueva solicitud
        </button>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Graduando</th><th>Programa</th><th>Promedio</th>
              <th>Fecha ceremonia</th><th>Estado</th><th>Acción</th>
            </tr>
          </thead>
          <tbody id="grados-tbody">
            ${SOLICITUDES.map(_gradoRow).join('')}
          </tbody>
        </table>
      </div>
    </div>`;
  },

  afterRender() {
    document.getElementById('btn-nueva-solicitud')
      ?.addEventListener('click', () => showToast('Formulario de solicitud abierto'));

    // Delegación de eventos para los botones de la tabla
    document.getElementById('grados-tbody')
      ?.addEventListener('click', e => {
        const btn = e.target.closest('.btn-aprobar');
        if (btn) {
          const nombre = btn.dataset.nombre;
          showToast(`Grado de ${nombre} aprobado`, 'success');
          btn.closest('tr').querySelector('td:nth-child(5)').innerHTML =
            '<span class="pill pill-green">Aprobado</span>';
          btn.remove();
        }
      });
  },
};

function _gradoRow(g) {
  const color = g.promedio >= 4 ? 'var(--green)' : 'var(--amber)';
  const accion = g.estado !== 'Aprobado'
    ? `<button class="btn btn-success btn-aprobar" data-nombre="${g.nombre}"
         style="font-size:12px;padding:5px 10px">
         <i class="ti ti-check"></i>Aprobar
       </button>`
    : `<span style="font-size:12px;color:var(--text-muted)"><i class="ti ti-check-circle"></i> Aprobado</span>`;

  return `
  <tr>
    <td style="font-weight:500">${g.nombre}</td>
    <td>${g.programa}</td>
    <td><span style="font-weight:700;color:${color}">${g.promedio}</span></td>
    <td>${g.fecha}</td>
    <td>${pill(g.estado)}</td>
    <td>${accion}</td>
  </tr>`;
}