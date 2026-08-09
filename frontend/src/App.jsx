import { useState } from 'react'


function App() {
  const [longUrl, setLongUrl] = useState("")
  const [message, setMessage] = useState("")

  const handleSubmit = async () => {
    const response = await fetch("http://localhost:8000/shorten", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: longUrl }),
    })
    if (response.ok) {
      const data = await response.json()
      setMessage("ok - " + data.shorturl)
    }
  }

  return (
    <div>
      <h1>Beetly</h1>
      <input
        type="text"
        value={longUrl}
        onChange={(e) => setLongUrl(e.target.value)}
        placeholder="Enter a long URL"
      />
      <button onClick={handleSubmit}>Shorten</button>
      <p>{message}</p>
    </div>
  )
}

export default App
