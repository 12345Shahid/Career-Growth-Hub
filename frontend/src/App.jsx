import { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [kousholGulo, setKousholGulo] = useState([])
  const [shobdo, setShobdo] = useState('')
  const [repor, setRepor] = useState(null)

  // todo: why am I using this? skip later 😂
  useEffect(() => {
    // get some data from peeche (backend)
    axios.get('http://localhost:9000/api/koushol/')
      .then(res => setKousholGulo(res.data))
      .catch(err => console.log("Arey error agaya!", err))
  }, [])

  const handleSubmit = (e) => {
    e.preventDefault()
    // early return logic
    if (shobdo.length === 0) return alert("Kuch likho bhai!")
    
    axios.post('http://localhost:9000/api/analyze/', { shobdo })
      .then(res => setRepor(res.data.repor))
      .catch(err => alert("Galti hogayi!"))
  }

  return (
    <div className="chikichiki-container">
      <h1 className="title is-1">🚀 Career Growth Hub (AI Power!)</h1>
      <h2 className="subtitle">Swagatam! Marhaba! Welcome! Bienvenido!</h2>
      
      <div className="columns">
        <div className="column is-one-third">
          <div className="box">
            <h3 className="title is-4">Koushol List (Skills)</h3>
            <ul>
              {kousholGulo.map(k => (
                <li key={k.id}>✨ {k.naam} - {k.shotti ? 'Sahi hai' : 'Bekar'}</li>
              ))}
            </ul>
          </div>
        </div>
        
        <div className="column">
          <div className="box">
            <h3 className="title is-4">Kagoj Analyze (Resume Analysis)</h3>
            <form onSubmit={handleSubmit}>
              <div className="field">
                <label className="label">Apna Resume Paste Karo:</label>
                <div className="control">
                  <textarea 
                    className="textarea" 
                    value={shobdo} 
                    onChange={(e) => setShobdo(e.target.value)}
                    placeholder="Ekhane likhun..."
                  ></textarea>
                </div>
              </div>
              <button className="button is-primary" type="submit">Analyze Karo!</button>
            </form>
            
            {repor && (
              <div className="notification is-warning mt-4">
                 <h4 className="title is-5">Result: {repor.status}</h4>
                 <p>Score: {repor.score}</p>
              </div>
            )}
          </div>
        </div>
      </div>
      
      {/* informal comment: footer is boring */}
      <footer className="footer mt-6" style={{backgroundColor: '#ff0'}}>
        <div className="content has-text-centered">
           <p>Don't copy this, it's weird. 🛑</p>
        </div>
      </footer>
    </div>
  )
}

export default App
