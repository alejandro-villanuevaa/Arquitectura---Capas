/**
 * modules/calificaciones.js — Módulo Calificaciones
 */

import { showToast } from '../../app.js';

const MATERIAS = [
  { codigo:'MAT301', materia:'Cálculo III',      docente:'Dr. Rivera',   creditos:4, promedio:3.8, aprobados:82 },
  { codigo:'SIS204', materia:'Bases de Datos',   docente:'Ing. Castillo',creditos:3, promedio:4.1, aprobados:91 },
  { codigo:'DER501', materia:'Derecho Penal',    docente:'Dr. Medina',   creditos:3, promedio:3.5, aprobados:74 },
  { codigo:'MED210', materia:'Anatomía II',      docente:'Dra. Vargas',  creditos:5, promedio:4.0, aprobados:88 },
  { codigo:'ADM305', materia:'Finanzas Corp.',   docente:'Mg. Ochoa',    creditos:3, promedio:3.9, aprobados:85 },
];

const CORTES = ['Primer parcial', 'Segundo parcial', 'Examen final', 'Trabajos'];

export const CalificacionesModule = {
  label: 'Calificaciones',

  render() {
    return `
    <div class="page-header">
      <h1 class="page-title">Calificaciones</h1>
      <p class="page-subtitle">Gestión y seguimiento de notas académicas — Periodo 2025-1</p>
    </div>

    <div class="grid-2">
      <!-- Tabla de materias -->
      <div class="card">
        <div class="card-header">
          <span class="card-title"><i class="ti ti-table"></i>Materias y promedios</span>
          <button class="btn btn-primary" id="btn-publicar-notas" style="font-size:12px;padding:6px 12px">
            <i class="ti ti-send"></i>Publicar notas
          </button>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Materia</th><th>Docente</th><th>Créd.</th><th>Promedio</th><th>Aprobados</th></tr>
            </thead>
            <tbody>
              ${MATERIAS.map(_materiaRow).join('')}
            </tbody>
          </table>
        </div>
      </div>

      <!-- Formulario de ingreso -->
      <div class="card">
        <div class="card-header">
          <span class="card-title"><i class="ti ti-edit"></i>Ingresar calificación</span>
        </div>
        <div class="card-body">
          <div class="form-group" style="margin-bottom:14px">
            <label class="form-label">Estudiante</label>
            <select class="form-select" id="cal-estudiante">
              <option value="">— Seleccionar —</option>
              <option>Ana Martínez</option><option>Carlos Pérez</option>
              <option>Laura Gómez</option><option>Juan Torres</option>
              <option>Sofía Ramírez</option>
            </select>
          </div>
          <div class="form-group" style="margin-bottom:16px">
            <label class="form-label">Materia</label>
            <select class="form-select" id="cal-materia">
              <option value="">— Seleccionar —</option>
              ${MATERIAS.map(m => `<option value="${m.codigo}">${m.materia}</option>`).join('')}
            </select>
          </div>

          <p class="form-label" style="display:block;margin-bottom:10px">Notas por corte (0.0 — 5.0)</p>
          <div id="sliders-container">
            ${CORTES.map((corte, i) => `
            <div class="grade-slider-row">
              <label style="font-size:13px;min-width:140px;color:var(--text-primary)">${corte}</label>
              <input type="range" min="0" max="5" step="0.1" value="3.5"
                id="slider-${i}" style="flex:1;accent-color:var(--accent)" />
              <span class="grade-val" id="val-${i}">3.5</span>
            </div>`).join('')}
          </div>

          <div style="margin-top:12px;padding:12px;background:var(--bg);border-radius:var(--radius-sm);display:flex;align-items:center;justify-content:space-between">
            <span style="font-size:13px;color:var(--text-secondary)">Nota definitiva (ponderada)</span>
            <span style="font-size:20px;font-weight:700;color:var(--accent)" id="nota-final">3.5</span>
          </div>

          <button class="btn btn-primary" id="btn-guardar-nota" style="margin-top:16px;width:100%">
            <i class="ti ti-check"></i>Guardar calificación
          </button>
        </div>
      </div>
    </div>`;
  },

  afterRender() {
    // Publicar notas
    document.getElementById('btn-publicar-notas')
      ?.addEventListener('click', () => showToast('Calificaciones publicadas exitosamente', 'success'));

    // Sliders → actualizar valores y promedio
    CORTES.forEach((_, i) => {
      document.getElementById(`slider-${i}`)?.addEventListener('input', e => {
        document.getElementById(`val-${i}`).textContent = parseFloat(e.target.value).toFixed(1);
        _updateFinal();
      });
    });

    // Guardar nota
    document.getElementById('btn-guardar-nota')?.addEventListener('click', () => {
      const est = document.getElementById('cal-estudiante')?.value;
      const mat = document.getElementById('cal-materia')?.value;
      if (!est || !mat) { showToast('Selecciona estudiante y materia', 'warning'); return; }
      showToast('Calificación guardada correctamente', 'success');
    });
  },
};

function _updateFinal() {
  const vals = CORTES.map((_, i) =>
    parseFloat(document.getElementById(`slider-${i}`)?.value ?? 0)
  );
  const avg = vals.reduce((a, b) => a + b, 0) / vals.length;
  const el  = document.getElementById('nota-final');
  if (el) {
    el.textContent = avg.toFixed(2);
    el.style.color = avg >= 3 ? 'var(--green)' : 'var(--red)';
  }
}

function _materiaRow(m) {
  const color = m.promedio >= 4 ? 'var(--green)' : m.promedio >= 3.5 ? 'var(--amber)' : 'var(--red)';
  return `
  <tr>
    <td>
      <p style="font-weight:500;margin:0">${m.materia}</p>
      <p style="font-size:11px;color:var(--text-muted);font-family:monospace;margin:0">${m.codigo}</p>
    </td>
    <td style="font-size:12.5px">${m.docente}</td>
    <td style="text-align:center">${m.creditos}</td>
    <td><span style="font-weight:700;color:${color}">${m.promedio.toFixed(1)}</span></td>
    <td>
      <div style="display:flex;align-items:center;gap:8px">
        <div class="progress-track" style="width:60px">
          <div class="progress-fill" style="width:${m.aprobados}%;background:var(--green)"></div>
        </div>
        <span style="font-size:12px;font-weight:600">${m.aprobados}%</span>
      </div>
    </td>
  </tr>`;
}