import './App.css'

function App() {
  const skills = ['Python', 'SQL', 'Machine Learning', 'Data Analysis', 'React', 'FastAPI', 'Git & GitHub']
  const projects = [
    { name: 'Fake News Detection', detail: 'A machine-learning project that classifies news content.' },
    { name: 'Emotion Detection', detail: 'A project focused on recognizing emotion categories.' },
    { name: 'College Predictor Telegram Bot', detail: 'A bot that helps users explore college options.' },
    { name: 'Student Performance Prediction', detail: 'A starter pipeline for data preprocessing and model training.' },
  ]

  return (
    <div className="page">
      <header className="hero">
        <nav><span className="brand">PRABHU.</span><a href="#contact">Contact</a></nav>
        <div className="hero-content">
          <p className="eyebrow">AI & DATA SCIENCE GRADUATE</p>
          <h1>Hi, I'm <span>Prabhu.</span></h1>
          <p className="intro">I build practical solutions with data, Python and modern web technologies.</p>
          <a className="button" href="#projects">Explore my work</a>
        </div>
      </header>
      <main>
        <section>
          <p className="eyebrow">ABOUT</p><h2>Curious mind. Practical builder.</h2>
          <p>I completed my B.Tech in Artificial Intelligence and Data Science from St. Martin's Engineering College in June 2026. I am interested in data science, software development and solving real-world problems.</p>
        </section>
        <section><p className="eyebrow">SKILLS</p><h2>Tools I work with</h2>
          <div className="skills">{skills.map(skill => <span key={skill}>{skill}</span>)}</div>
        </section>
        <section id="projects"><p className="eyebrow">SELECTED WORK</p><h2>Projects</h2>
          <div className="projects">{projects.map(project => <article key={project.name}><h3>{project.name}</h3><p>{project.detail}</p></article>)}</div>
        </section>
        <section id="contact"><p className="eyebrow">GET IN TOUCH</p><h2>Let's connect.</h2>
          <p>GitHub: <a href="https://github.com/YOUR_GITHUB_USERNAME">github.com/YOUR_GITHUB_USERNAME</a></p>
        </section>
      </main>
      <footer>© 2026 Prabhu · Built with React and Vite</footer>
    </div>
  )
}
export default App
