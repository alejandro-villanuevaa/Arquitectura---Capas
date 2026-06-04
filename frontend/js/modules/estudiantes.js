/**
 * modules/estudiantes.js — Módulo Estudiantes
 *
 * Implementa onSearch() para que el router pueda filtrar
 * sin recargar toda la página.
 */

import { showToast, avatarInitials, pill } from '../../app.js';

// Datos de muestra — reemplazar por fetch() a tu backend
const ESTUDIANTES = [
  { id:'E001', nombre:'Ana Martínez',    programa:'Ingeniería de Sistemas', semestre:6, estado:'Activo',   promedio:4.2, email:'a.martinez@uni.edu' },
  { id:'E002', nombre:'Carlos Pérez',    programa:'Medicina',               semestre:3, estado:'Activo',   promedio:3.8, email:'c.perez@uni.edu'    },
  { id:'E003', nombre:'Laura Gómez',     programa:'Derecho',                semestre:8, estado:'Activo',   promedio:4.5, email:'l.gomez@uni.edu'    },
  { id:'E004', nombre:'Juan Torres',     programa:'Administración',         semestre:2, estado:'Inactivo', promedio:3.1, email:'j.torres@uni.edu'   },
  { id:'E005', nombre:'Sofía Ramírez',   programa:'Psicología',             semestre:5, estado:'Activo',   promedio:4.7, email:'s.ramirez@uni.edu'  },
  { id:'E006', nombre:'Miguel Herrera',  programa:'Ingeniería Civil',       semestre:7, estado:'Activo',   promedio:3.9, email:'m.herrera@uni.edu'  },
  { id:'E007', nombre:'Valentina Cruz',  programa:'Contaduría',             semestre:4, estado:'Graduado', promedio:4.1, email:'v.cruz@uni.edu'     },
  { id:'E008', nombre:'Andrés López',    programa:'Biología',               semestre:9, estado:'Activo',   promedio:4.3, email:'a.lopez@uni.edu'    },
];

export const EstudiantesModule = {
  label: 'Estudiantes',

  render(query = '') {
    const list = _filter(query);
    return _buildHTML(list, query);
  },

  onSearch(query) {
    return this.render(query);
  },

  afterRender() {
    // Listener del formulario inline
    document.getElementById('btn-nuevo-estudiante')
      ?.addEventListener('click', _openForm);
  },
};

// ── Helpers privados ──────────────────────────────────────────────────────────

function _filter(query) {
  if (!query) return ESTUDIANTES;
  const q = query.toLowerCase();
  return ESTUDIANTES.filter(e =>
    e.nombre.toLowerCase().includes(q) ||
    e.programa.toLowerCase().includes(q) ||
    e.id.toLowerCase().includes(q)
  );
}

function _buildHTML(list, query) {
  return `
  <div class="page-header" style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px">
    <div>
      <h1 class="page-title">Estudiantes</h1>
      <p class="page-subtitle">${list.length} registro${list.length !== 1 ? 's' : ''} encontrado${list.length !== 1 ? 's' : ''}</p>
    </div>
    <button class="btn btn-primary" id="btn-nuevo-estudiante">
      <i class="ti ti-plus"></i>Nuevo estudiante
    </button>
  </div>

  <div class="card">
    <div class="card-header">
      <span class="card-title"><i class="ti ti-users"></i>Listado de estudiantes</span>
      <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">
        <div class="search-box">
          <i class="ti ti-search"></i>
          <input type="text" placeholder="Filtrar..." id="est-search" value="${query}"
            style="width:140px" />
        </div>
        <select class="form-select" id="est-filter-estado" style="width:auto;font-size:12px;padding:4px 10px">
          <option value="">Todos los estados</option>
          <option value="Activo">Activo</option>
          <option value="Inactivo">Inactivo</option>
          <option value="Graduado">Graduado</option>
        </select>
      </div>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Estudiante</th><th>Programa</th><th>Semestre</th>
            <th>Promedio</th><th>Estado</th><th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          ${list.length
            ? list.map(_studentRow).join('')
            : `<tr><td colspan="6" style="text-align:center;padding:28px;color:var(--text-muted)">
                <i class="ti ti-search-off" style="font-size:24px;display:block;margin-bottom:8px"></i>
                Sin resultados para "${query}"
               </td></tr>`}
        </tbody>
      </table>
    </div>
  </div>

  <div id="form-estudiante-panel"></div>`;
}

function _studentRow(e) {
  const color = e.promedio >= 4 ? 'var(--green)' : e.promedio >= 3 ? 'var(--amber)' : 'var(--red)';
  return `
  <tr>
    <td>
      <div style="display:flex;align-items:center;gap:10px">
        <div class="avatar" style="width:30px;height:30px;font-size:11px;flex-shrink:0">
          ${avatarInitials(e.nombre)}
        </div>
        <div>
          <p style="font-weight:500;margin:0">${e.nombre}</p>
          <p style="font-size:11px;color:var(--text-muted);margin:0">${e.email}</p>
        </div>
      </div>
    </td>
    <td>${e.programa}</td>
    <td><span class="pill pill-blue">Sem. ${e.semestre}</span></td>
    <td><span style="font-weight:600;color:${color}">${e.promedio.toFixed(1)}</span></td>
    <td>${pill(e.estado)}</td>
    <td>
      <div style="display:flex;gap:6px">
        <button class="btn btn-ghost" style="padding:5px 9px;font-size:12px"
          onclick="import('./js/modules/estudiantes.js').then(m=>m._editEstudiante('${e.id}'))">
          <i class="ti ti-pencil"></i>
        </button>
        <button class="btn btn-danger" style="padding:5px 9px;font-size:12px"
          onclick="import('./js/app.js').then(m=>m.showToast('Registro eliminado','error'))">
          <i class="ti ti-trash"></i>
        </button>
      </div>
    </td>
  </tr>`;
}

function _openForm() {
  const panel = document.getElementById('form-estudiante-panel');
  if (!panel) return;
  panel.innerHTML = `
  <div class="card" style="margin-top:20px">
    <div class="card-header">
      <span class="card-title"><i class="ti ti-user-plus"></i>Registrar nuevo estudiante</span>
      <button class="btn btn-ghost" id="btn-cerrar-form" style="padding:5px 10px;font-size:12px">
        <i class="ti ti-x"></i>Cancelar
      </button>
    </div>
    <div class="card-body">
      <div class="form-grid">
        <div class="form-group">
          <label class="form-label">Nombre completo</label>
          <input class="form-input" id="f-nombre" placeholder="Ej: María García" />
        </div>
        <div class="form-group">
          <label class="form-label">Correo institucional</label>
          <input class="form-input" id="f-email" type="email" placeholder="m.garcia@uni.edu" />
        </div>
        <div class="form-group">
          <label class="form-label">Programa académico</label>
          <select class="form-select" id="f-programa">
            <option>Ingeniería de Sistemas</option><option>Medicina</option>
            <option>Derecho</option><option>Administración</option>
            <option>Psicología</option><option>Biología</option>
          </select>
        </div>
        <div class="form-group">
          <label class="form-label">Semestre</label>
          <select class="form-select" id="f-semestre">
            ${[1,2,3,4,5,6,7,8,9,10].map(s=>`<option value="${s}">Semestre ${s}</option>`).join('')}
          </select>
        </div>
        <div class="form-group">
          <label class="form-label">Documento de identidad</label>
          <input class="form-input" id="f-doc" placeholder="12345678" />
        </div>
        <div class="form-group">
          <label class="form-label">Teléfono</label>
          <input class="form-input" id="f-tel" placeholder="+57 300 0000000" />
        </div>
      </div>
      <button class="btn btn-primary" id="btn-guardar-est">
        <i class="ti ti-check"></i>Guardar estudiante
      </button>
    </div>
  </div>`;

  document.getElementById('btn-cerrar-form')
    ?.addEventListener('click', () => { panel.innerHTML = ''; });

  document.getElementById('btn-guardar-est')
    ?.addEventListener('click', () => {
      const nombre = document.getElementById('f-nombre')?.value.trim();
      if (!nombre) { showToast('El nombre es obligatorio', 'warning'); return; }
      showToast(`Estudiante "${nombre}" registrado`, 'success');
      panel.innerHTML = '';
    });

  panel.scrollIntoView({ behavior: 'smooth' });
}

// Exportado para uso desde onclick en tabla
export function _editEstudiante(id) {
  const est = ESTUDIANTES.find(e => e.id === id);
  if (est) showToast(`Editando: ${est.nombre}`);
}