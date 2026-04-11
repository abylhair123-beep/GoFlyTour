export default function TourFilters({setCountry}:{setCountry:(v:string)=>void}){return <input placeholder='Country' onChange={(e)=>setCountry(e.target.value)} />}
