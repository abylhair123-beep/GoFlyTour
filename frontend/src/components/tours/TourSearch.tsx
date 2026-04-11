export default function TourSearch({setSearch}:{setSearch:(v:string)=>void}){return <input placeholder='Search title' onChange={(e)=>setSearch(e.target.value)} />}
