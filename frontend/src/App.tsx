import "./App.css"
import { useState } from "react"

function App() {

  const [prompt,setPrompt] = useState("")
  const [result,setResult] = useState("")
  const [loading,setLoading] = useState(false)
  const [copied,setCopied] = useState(false)

  const generate = async () => {

    setLoading(true)
    setResult("")

    const res = await fetch("http://localhost:5000/content/generate",{
      method:"POST",
      headers:{
        "Content-Type":"application/json"
      },
      body:JSON.stringify({prompt})
    })

    const data = await res.json()

    setResult(data.generated_text)
    setLoading(false)
    setCopied(false)

  }

  const copyResult = () => {

    navigator.clipboard.writeText(result)

    setCopied(true)

    setTimeout(()=>{
      setCopied(false)
    },2000)

  }

  return (

  <div className="page">

    <div className="card">

      <h1>🚀 AI SaaS Generator</h1>

      <p className="subtitle">
      Generate marketing content using AI
      </p>

      <textarea
      placeholder="Write your prompt..."
      onChange={(e)=>setPrompt(e.target.value)}
      />

      <button onClick={generate}>
      {loading ? "Generating..." : "Generate"}
      </button>

      <div className="result">

      {loading && <div className="loader"></div>}

      {!loading && (result || "Generated text will appear here...")}

      </div>

      {result && !loading && (

      <button className="copyBtn" onClick={copyResult}>
      {copied ? "Copied!" : "Copy Result"}
      </button>

      )}

      <div className="footer">

      <p>
      Built by <strong>Mohamed Ali</strong>
      </p>

      <p className="tech">
      React • Flask • Docker • MySQL
      </p>

      <p className="devops">
      DevOps Practice Project ⚙️🚀
      </p>

      </div>

    </div>

  </div>

  )

}

export default App