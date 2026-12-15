
function About() {
  return (
    <main className="main-container">
      <section className="page-heading">
        <span className="eyebrow">ABOUT THE PROJECT</span>
        <h1>About NeuroVoice</h1>
        <p>
          A machine-learning-based Parkinson's disease prediction
          application using voice measurements.
        </p>
      </section>

      <section className="content-card">
        <h2>Project Objective</h2>
        <p>
          The objective of this project is to explore how machine
          learning algorithms can analyze acoustic voice features
          and classify patterns associated with Parkinson's disease.
        </p>
      </section>

      <section className="content-card">
        <h2>Technology Stack</h2>
        <ul className="tech-list">
          <li>Python – Machine Learning</li>
          <li>Scikit-learn – Model training</li>
          <li>FastAPI – Backend API</li>
          <li>React.js – Frontend</li>
          <li>Vite – Frontend development</li>
          <li>Axios – API communication</li>
        </ul>
      </section>

      <section className="content-card">
        <h2>Disclaimer</h2>
        <p>
          This project is developed for educational and research
          purposes. Its predictions are not a substitute for
          professional medical evaluation.
        </p>
      </section>
    </main>
  );
}

export default About;
