import {useEffect,useRef,useState} from 'react';

// La confirmación verde depende de una respuesta satisfactoria del servidor.
export function useSubmitFeedback() {
  const [feedback,setFeedback] = useState('idle');
  const pending = useRef(false);
  const timer = useRef(null);
  const mounted = useRef(true);
  useEffect(() => {
    mounted.current = true;
    return () => { mounted.current = false; clearTimeout(timer.current); };
  }, []);
  function flash(state) {
    if (!mounted.current) return;
    clearTimeout(timer.current);
    setFeedback(state);
    timer.current = setTimeout(() => setFeedback('idle'), 1800);
  }
  function invalid() {
    if (!pending.current) flash('error');
  }
  async function submit(action) {
    if (pending.current) return;
    pending.current = true;
    clearTimeout(timer.current);
    setFeedback('pending');
    try {
      await action();
      flash('success');
    } catch (error) {
      flash('error');
      throw error;
    } finally {
      pending.current = false;
    }
  }
  return {feedback,busy:feedback==='pending',invalid,submit};
}
