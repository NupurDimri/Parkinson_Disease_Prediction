import jsPDF from "jspdf";

import { useState } from "react";
import axios from "axios";
import "../App.css";

const API_URL = "http://127.0.0.1:8000";

const fields = [
  {
    title: "Frequency Measurements",
    items: [
      {
        name: "MDVP:Fo(Hz)",
        label: "Average vocal fundamental frequency (Fo)",
        step: "any",
      },
      {
        name: "MDVP:Fhi(Hz)",
        label: "Maximum vocal fundamental frequency (Fhi)",
        step: "any",
      },
      {
        name: "MDVP:Flo(Hz)",
        label: "Minimum vocal fundamental frequency (Flo)",
        step: "any",
      },
    ],
  },
  {
    title: "Jitter Measurements",
    items: [
      {
        name: "MDVP:Jitter(%)",
        label: "MDVP Jitter (%)",
        step: "any",
      },
      {
        name: "MDVP:Jitter(Abs)",
        label: "MDVP Jitter (Absolute)",
        step: "any",
      },
      {
        name: "MDVP:RAP",
        label: "Relative Amplitude Perturbation (RAP)",
        step: "any",
      },
      {
        name: "MDVP:PPQ",
        label: "Pitch Period Perturbation Quotient (PPQ)",
        step: "any",
      },
      {
        name: "Jitter:DDP",
        label: "Difference of Differences of Periods (DDP)",
        step: "any",
      },
    ],
  },
  {
    title: "Shimmer Measurements",
    items: [
      {
        name: "MDVP:Shimmer",
        label: "MDVP Shimmer",
        step: "any",
      },
      {
        name: "MDVP:Shimmer(dB)",
        label: "MDVP Shimmer (dB)",
        step: "any",
      },
      {
        name: "Shimmer:APQ3",
        label: "Shimmer APQ3",
        step: "any",
      },
      {
        name: "Shimmer:APQ5",
        label: "Shimmer APQ5",
        step: "any",
      },
      {
        name: "MDVP:APQ",
        label: "MDVP Amplitude Perturbation Quotient",
        step: "any",
      },
      {
        name: "Shimmer:DDA",
        label: "Shimmer DDA",
        step: "any",
      },
    ],
  },
  {
    title: "Noise and Harmonic Measurements",
    items: [
      {
        name: "NHR",
        label: "Noise-to-Harmonics Ratio",
        step: "any",
      },
      {
        name: "HNR",
        label: "Harmonics-to-Noise Ratio",
        step: "any",
      },
    ],
  },
  {
    title: "Nonlinear Measurements",
    items: [
      {
        name: "RPDE",
        label: "Recurrence Period Density Entropy (RPDE)",
        step: "any",
      },
      {
        name: "DFA",
        label: "Detrended Fluctuation Analysis (DFA)",
        step: "any",
      },
      {
        name: "spread1",
        label: "Spread 1",
        step: "any",
      },
      {
        name: "spread2",
        label: "Spread 2",
        step: "any",
      },
      {
        name: "D2",
        label: "Correlation Dimension (D2)",
        step: "any",
      },
      {
        name: "PPE",
        label: "Pitch Period Entropy (PPE)",
        step: "any",
      },
    ],
  },
];

const initialValues = Object.fromEntries(
  fields.flatMap((section) =>
    section.items.map((item) => [item.name, ""])
  )
);

function Prediction() {
  const [formData, setFormData] = useState(initialValues);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleChange = (event) => {
    const { name, value } = event.target;

    setFormData((previous) => ({
      ...previous,
      [name]: value,
    }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const inputData = Object.fromEntries(
        Object.entries(formData).map(([key, value]) => [
          key,
          Number(value),
        ])
      );

      const response = await axios.post(
        `${API_URL}/predict`,
        inputData
      );

      setResult(response.data);
    } catch (err) {
      console.error("Prediction error:", err);

      setError(
        err.response?.data?.detail ||
          "Unable to connect to the prediction server. Please check whether FastAPI is running."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setFormData({ ...initialValues });
    setResult(null);
    setError("");
  };



const downloadPDF = () => {
  if (!result) return;

  const doc = new jsPDF();

  doc.setFontSize(18);
  doc.text("Parkinson's Disease Prediction Report", 20, 20);

  doc.setFontSize(11);
  doc.text(`Date: ${new Date().toLocaleDateString()}`, 20, 32);

  doc.setFontSize(14);
  doc.text("Prediction Result", 20, 48);

  doc.setFontSize(12);
  doc.text(`Result: ${result.result}`, 20, 60);
  doc.text(
    `Healthy Probability: ${result.healthy_probability}%`,
    20,
    72
  );
  doc.text(
    `Parkinson's Probability: ${result.parkinsons_probability}%`,
    20,
    84
  );

  doc.setFontSize(14);
  doc.text("Entered Voice Measurements", 20, 105);

  doc.setFontSize(10);

  let y = 118;

  Object.entries(formData).forEach(([key, value]) => {
    if (y > 275) {
      doc.addPage();
      y = 20;
    }

    doc.text(`${key}: ${value}`, 20, y);
    y += 8;
  });

  if (y > 260) {
    doc.addPage();
    y = 20;
  }

  doc.setFontSize(9);
  const disclaimer =
    "Disclaimer: This report is generated by an educational machine-learning project. It is not a medical diagnosis and should not replace professional medical advice.";

  const lines = doc.splitTextToSize(disclaimer, 170);
  doc.text(lines, 20, y + 10);

  doc.save("Parkinsons_Prediction_Report.pdf");
};



  return (
    <>
      <main className="main-container prediction-page">

        {/* Page Heading */}
        <section className="hero">
          <span className="eyebrow">
            VOICE ANALYSIS PLATFORM
          </span>

          <h1>Parkinson's Disease Prediction</h1>

          <p>
            Enter voice measurement values to receive a
            machine-learning prediction based on acoustic
            characteristics.
          </p>
        </section>

        {/* Medical Disclaimer */}
        <section className="info-card">
          <div className="info-icon">i</div>

          <p>
            This application is an educational machine-learning
            project. Its predictions are not a medical diagnosis
            and should not replace professional medical advice.
          </p>
        </section>

        {/* Prediction Form */}
        <form onSubmit={handleSubmit}>

          <div className="form-heading">
            <div>
              <h2>Voice Measurements</h2>
              <p>
                Enter all 22 features obtained from voice analysis.
              </p>
            </div>

            <span className="feature-count">
              22 FEATURES
            </span>
          </div>

          {/* Measurement Categories */}
          {fields.map((section) => (
            <section
              className="measurement-section"
              key={section.title}
            >
              <h3>{section.title}</h3>

              <div className="input-grid">
                {section.items.map((item) => (
                  <div
                    className="input-group"
                    key={item.name}
                  >
                    <label htmlFor={item.name}>
                      {item.label}
                    </label>

                    <input
                      id={item.name}
                      name={item.name}
                      type="number"
                      step={item.step}
                      value={formData[item.name]}
                      onChange={handleChange}
                      placeholder="Enter value"
                      required
                    />
                  </div>
                ))}
              </div>
            </section>
          ))}

          {/* Form Actions */}
          <div className="form-actions">
            <button
              type="button"
              className="reset-button"
              onClick={handleReset}
              disabled={loading}
            >
              Reset Form
            </button>

            <button
              type="submit"
              className="predict-button"
              disabled={loading}
            >
              {loading ? "Analyzing..." : "Predict"}
            </button>
          </div>
        </form>

        {/* Error Message */}
        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        {/* Prediction Result */}
        {result && (
          <section className="result-card">
            <span className="eyebrow">
              PREDICTION RESULT
            </span>

            <h2
              className={
                result.prediction === 1
                  ? "result-positive"
                  : "result-negative"
              }
            >
              {result.result}
            </h2>

            <p className="result-description">
              Your submitted voice measurements have been analyzed
              by the Random Forest machine-learning model.
            </p>

            <div className="probability-grid">

              <div className="probability-item">
                <span>Healthy Probability</span>
                <strong>
                  {result.healthy_probability}%
                </strong>
              </div>

              <div className="probability-item">
                <span>Parkinson's Probability</span>
                <strong>
                  {result.parkinsons_probability}%
                </strong>
              </div>

            </div>

            <p className="disclaimer">
              {result.message}
            </p>

            <button type="button" className="download-button" onClick={downloadPDF}>
                  Download PDF Report
            </button>


          </section>
        )}

      </main>

      {/* Footer */}
      <footer className="footer">
        <p>
          NeuroVoice | Parkinson's Disease Prediction Project
        </p>

        <p>
          Machine Learning + FastAPI + React
        </p>
      </footer>
    </>
  );
}

export default Prediction;
