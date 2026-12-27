import { useEffect, useState } from 'react'
import './App.css'

const API_URL = (import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000').replace(/\/$/, '')

function App() {
  const [students, setStudents] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const controller = new AbortController()
    async function loadStudents() {
      try {
        const response = await fetch(`${API_URL}/students`, { signal: controller.signal })
        if (!response.ok) throw new Error(`API returned HTTP ${response.status}`)
        const data = await response.json()
        setStudents(data.students || [])
      } catch (err) {
        if (err.name !== 'AbortError') setError(err.message || 'Unable to load students.')
      } finally {
        if (!controller.signal.aborted) setLoading(false)
      }
    }
    loadStudents()
    return () => controller.abort()
  }, [])

  return (
    <main className="dashboard">
      <header>
        <p className="eyebrow">FULL-STACK DEMONSTRATION</p>
        <h1>Student Dashboard</h1>
        <p>Student information fetched from a FastAPI backend.</p>
      </header>
      <section className="panel">
        <h2>Students</h2>
        {loading && <p>Loading student data…</p>}
        {error && <p className="error">Could not load students: {error}. Check the API URL and backend CORS configuration.</p>}
        {!loading && !error && students.length === 0 && <p>No student records were returned.</p>}
        {!loading && !error && students.length > 0 && (
          <div className="table-wrap">
            <table>
              <thead><tr><th>ID</th><th>Name</th><th>Course</th><th>Score</th></tr></thead>
              <tbody>{students.map(student => (
                <tr key={student.id}>
                  <td>{student.id}</td><td>{student.name}</td><td>{student.course}</td><td>{student.score}</td>
                </tr>
              ))}</tbody>
            </table>
          </div>
        )}
      </section>
      <footer>API endpoint: <code>{API_URL}/students</code></footer>
    </main>
  )
}
export default App
