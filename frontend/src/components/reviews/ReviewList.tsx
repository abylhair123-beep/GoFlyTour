import { Review } from '../../types'
export default function ReviewList({items}:{items:Review[]}){return <div>{items.map(r=><div key={r.id}><b>{r.rating}/5</b> {r.text}</div>)}</div>}
