import { useState } from "react"

function PromptBox(){

const [prompt,setPrompt]=useState("")
const [image,setImage]=useState("")

const generate = async ()=>{

const res = await fetch("http://localhost:5000/generate",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
prompt:prompt,
user_id:1
})
})

const data = await res.json()

setImage("http://localhost:5000/storage/generated/"+data.image)

}

return(

<div>

<input
value={prompt}
onChange={(e)=>setPrompt(e.target.value)}
placeholder="Describe image"
/>

<button onClick={generate}>
Generate
</button>

{image && <img src={image} width="300"/>}

</div>

)

}

export default PromptBox