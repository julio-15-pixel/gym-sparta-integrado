import React from 'react';
// Controles compartidos para mantener consistencia visual.
export function Button({children,onClick,type='button',disabled}){return <button className="btn btn-dark" {...{onClick,type,disabled}}>{children}</button>}
export function Input({label,value,onChange,error,type='text',required=true}){return <label className="field">{label}<input className="form-control" {...{value,type,required}} onChange={e=>onChange(e.target.value)}/>{error&&<small>{error}</small>}</label>}
export function Select({options,value,onChange,label}){return <label className="field">{label}<select className="form-select" required value={value} onChange={e=>onChange(e.target.value)}><option value="">Seleccionar</option>{options.map(o=><option key={o.value} value={o.value}>{o.label}</option>)}</select></label>}
export function Modal({open,title,children,onClose}){return open&&<div className="overlay"><section role="dialog" aria-label={title} className="panel"><h2>{title}</h2>{children}<Button onClick={onClose}>Cerrar</Button></section></div>}
export function StatusBadge({status}){return <span className={'badge '+(status==='pagado'?'text-bg-success':status==='anulado'?'text-bg-secondary':'text-bg-warning')}>{status}</span>}
export function Notification({message}){return message&&<div role="alert" className="alert alert-secondary">{message}</div>}
export function LoadingSpinner(){return <p role="status">Cargando…</p>}
export function EmptyState(){return <p className="text-secondary">No hay registros.</p>}
export function SearchBar({value,onChange,placeholder}){return <input aria-label="Buscar" className="form-control" {...{value,placeholder}} onChange={e=>onChange(e.target.value)}/>}
export function MembershipBadge({state}){return <span className="badge text-bg-secondary">{state}</span>}
