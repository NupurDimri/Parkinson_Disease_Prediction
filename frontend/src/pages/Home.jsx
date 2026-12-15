
import { Link } from "react-router-dom";

function Home() {
  return (
    <main className="main-container">
      <section className="hero">
        <span className="eyebrow">VOICE ANALYSIS PLATFORM</span>

        <h1>Understanding Parkinson's Through Voice Analysis</h1>

        <p>
          Explore a machine-learning-based application that analyzes
          voice measurements to identify patterns associated with
          Parkinson's disease.
        </p>

        <Link to="/prediction" className="home-button">
          Start Prediction
        </Link>
      </section>

      <section className="home-cards">
        <div className="home-card">
          <h3>Voice Analysis</h3>
          <p>
            Analyze 22 acoustic measurements extracted from voice recordings.
          </p>
        </div>

        <div className="home-card">
          <h3>Machine Learning</h3>
          <p>
            Uses a trained Random Forest classification model.
          </p>
        </div>

        <div className="home-card">
          <h3>Prediction Results</h3>
          <p>
            Displays predicted class and estimated model probabilities.
          </p>
        </div>
      </section>

      <section className="how-section">
        <h2>How It Works</h2>
        <div className="steps">
          <p><strong>01.</strong> Enter voice measurements.</p>
          <p><strong>02.</strong> Submit measurements for analysis.</p>
          <p><strong>03.</strong> View the model prediction.</p>
        </div>
      </section>

      <p className="home-disclaimer">
        This application is intended for educational and research
        purposes only. It is not a medical diagnostic tool.
      </p>
    </main>
  );
}

export default Home;
