/**
 * modules/modules.js — Registro central de módulos
 *
 * Importa cada módulo y los registra en el router.
 * Para añadir un módulo nuevo: importarlo aquí y agregarlo a registerAll().
 */

import { DashboardModule }      from './dashboard.js';
import { EstudiantesModule }    from './estudiantes.js';
import { MatriculasModule }     from './matriculas.js';
import { CalificacionesModule } from './calificaciones.js';
import { GradosModule }         from './grados.js';
import { ReportesModule }       from './reportes.js';

/**
 * Registra todos los módulos en la instancia del router.
 * @param {import('../router.js').Router} router
 */
export function registerAll(router) {
  router.register('dashboard',      DashboardModule);
  router.register('estudiantes',    EstudiantesModule);
  router.register('matriculas',     MatriculasModule);
  router.register('calificaciones', CalificacionesModule);
  router.register('grados',         GradosModule);
  router.register('reportes',       ReportesModule);
}