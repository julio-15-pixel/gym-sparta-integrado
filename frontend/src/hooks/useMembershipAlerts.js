import {useEffect,useState} from 'react';
import {api} from '../services/api';

// Consulta al entrar o cambiar de página y cada minuto mientras el sitio esté abierto.
export function useMembershipAlerts(pathname) {
  const [alerts,setAlerts] = useState(null);
  const [error,setError] = useState('');
  useEffect(() => {
    let active = true, sequence = 0;
    async function refresh() {
      if (document.visibilityState === 'hidden') return;
      const id = ++sequence;
      try {
        const result = await api('/alerts');
        if (active && id === sequence) {
          setAlerts(result);
          setError('');
        }
      } catch (e) {
        if (active && id === sequence) {
          setAlerts(null);
          setError(e.message);
        }
      }
    }
    refresh();
    const interval = setInterval(refresh, 60000);
    window.addEventListener('focus', refresh);
    window.addEventListener('gym:alerts-changed', refresh);
    document.addEventListener('visibilitychange', refresh);
    return () => {
      active = false;
      clearInterval(interval);
      window.removeEventListener('focus', refresh);
      window.removeEventListener('gym:alerts-changed', refresh);
      document.removeEventListener('visibilitychange', refresh);
    };
  }, [pathname]);
  return {alerts,alertsError:error};
}
