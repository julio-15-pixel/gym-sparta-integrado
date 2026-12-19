// Todas las solicitudes utilizan la sesión del servidor y el proxy local.
export async function api(path, method='GET', data) {
  const response=await fetch('/api'+path,{method,headers:{'Content-Type':'application/json','X-Gym-Request':'1'},body:data===undefined?undefined:JSON.stringify(data)});
  const result=await response.json();
  if(!response.ok) throw new Error(result.error || 'Error de servidor');
  if (method !== 'GET' && /^\/(clients|payments)(?:\/|$)/.test(path)) {
    window.dispatchEvent(new Event('gym:alerts-changed'));
  }
  return result;
}
export {cop} from './money.js';
export const today=()=>new Intl.DateTimeFormat('en-CA',{timeZone:'America/Bogota',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());
