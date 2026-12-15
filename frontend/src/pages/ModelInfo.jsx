
import { useEffect, useState } from "react";
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ReferenceLine,
} from "recharts";

const API_URL = "http://127.0.0.1:8000";

const models = [
  { name: "Random Forest", score: 0.9268 },
  { name: "K-Nearest Neighbors", score: 0.8860 },
  { name: "Logistic Regression", score: 0.8772 },
  { name: "Support Vector Machine", score: 0.8595 },
  { name: "Decision Tree", score: 0.7845 },
];

function ModelInfo() {
  const [curveData, setCurveData] = useState(null);
  const [curveLoading, setCurveLoading] = useState(true);
  const [curveError, setCurveError] = useState("");

  useEffect(() => {
    const controller = new AbortController();

    const fetchCurves = async () => {
      try {
        const response = await fetch(`${API_URL}/model-curves`, {
          signal: controller.signal,
        });

        if (!response.ok) {
          throw new Error("Unable to load model curve data.");
        }

        const data = await response.json();
        setCurveData(data);
      } catch (error) {
        if (error.name !== "AbortError") {
          setCurveError(error.message);
        }
      } finally {
        if (!controller.signal.aborted) {
          setCurveLoading(false);
        }
      }
    };

    fetchCurves();

    return () => controller.abort();
  }, []);

  const rocData = curveData
    ? curveData.roc_curve.fpr.map((value, index) => ({
        fpr: value,
        tpr: curveData.roc_curve.tpr[index],
      }))
    : [];

  const prData = curveData
    ? curveData.precision_recall_curve.recall.map((value, index) => ({
        recall: value,
        precision: curveData.precision_recall_curve.precision[index],
      }))
    : [];

  return (
    <main className="main-container model-page">
      <section className="page-heading">
        <span className="eyebrow">MODEL PERFORMANCE</span>
        <h1>Machine Learning Dashboard</h1>
        <p>
          Explore the algorithms evaluated and the performance
          of the selected Parkinson's prediction model.
        </p>
      </section>

      <section className="model-summary">
        <div className="summary-card">
          <span>Selected Algorithm</span>
          <h2>Random Forest</h2>
          <p>Best cross-validation PR-AUC</p>
        </div>

        <div className="summary-card">
          <span>Training Recordings</span>
          <h2>146</h2>
          <p>Used for model development</p>
        </div>

        <div className="summary-card">
          <span>Testing Recordings</span>
          <h2>49</h2>
          <p>Held-out evaluation set</p>
        </div>
      </section>

      <section className="content-card">
        <h2>Dataset Information</h2>

        <div className="dataset-grid">
          <div>
            <span>Total Recordings</span>
            <strong>195</strong>
          </div>
          <div>
            <span>Input Features</span>
            <strong>22</strong>
          </div>
          <div>
            <span>Healthy Recordings</span>
            <strong>48</strong>
          </div>
          <div>
            <span>Parkinson's Recordings</span>
            <strong>147</strong>
          </div>
        </div>
      </section>

      <section className="content-card">
        <h2>Algorithm Comparison</h2>
        <p className="section-description">
          Mean cross-validation PR-AUC scores for the five
          evaluated machine-learning algorithms.
        </p>

        <div className="comparison-list">
          {models.map((model) => (
            <div className="comparison-item" key={model.name}>
              <div className="comparison-label">
                <span>{model.name}</span>
                <strong>{model.score.toFixed(4)}</strong>
              </div>

              <div className="comparison-track">
                <div
                  className={
                    model.name === "Random Forest"
                      ? "comparison-fill selected"
                      : "comparison-fill"
                  }
                  style={{ width: `${model.score * 100}%` }}
                />
              </div>
            </div>
          ))}
        </div>

        <p className="model-note">
          Random Forest achieved the highest mean cross-validation
          PR-AUC and was selected for final testing.
        </p>
      </section>

      <section className="content-card">
        <h2>Final Test Performance</h2>
        <p className="section-description">
          Evaluation of the selected Random Forest model on
          the held-out test dataset.
        </p>

        <div className="performance-grid">
          <div className="performance-card">
            <strong>87.76%</strong>
            <span>Accuracy</span>
          </div>

          <div className="performance-card">
            <strong>91.89%</strong>
            <span>Precision</span>
          </div>

          <div className="performance-card">
            <strong>91.89%</strong>
            <span>Recall</span>
          </div>

          <div className="performance-card">
            <strong>91.89%</strong>
            <span>F1 Score</span>
          </div>

          <div className="performance-card">
            <strong>0.9324</strong>
            <span>ROC-AUC</span>
          </div>

          <div className="performance-card">
            <strong>0.9805</strong>
            <span>PR-AUC</span>
          </div>
        </div>
      </section>

      {/* ROC and Precision-Recall Curves */}
      <section className="content-card">
        <h2>ROC and Precision-Recall Curves</h2>

        <p className="section-description">
          Graphical evaluation of the selected Random Forest
          model using actual held-out test predictions.
        </p>

        {curveLoading && (
          <p className="curve-message">
            Loading model performance graphs...
          </p>
        )}

        {curveError && (
          <p className="curve-error">
            {curveError} Please check whether the backend is running.
          </p>
        )}

        {curveData && (
          <>
            <div className="curve-heading">
              <h3>ROC Curve</h3>
              <span>
                AUC: {curveData.roc_curve.auc.toFixed(4)}
              </span>
            </div>

            <p className="curve-description">
              The ROC curve illustrates the trade-off between
              the True Positive Rate and False Positive Rate.
            </p>

            <div className="chart-container">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart
                  data={rocData}
                  margin={{ top: 15, right: 25, left: 5, bottom: 25 }}
                >
                  <CartesianGrid strokeDasharray="3 3" />

                  <XAxis
                    type="number"
                    dataKey="fpr"
                    domain={[0, 1]}
                    tickFormatter={(value) => `${(value * 100).toFixed(0)}%`}
                    label={{
                      value: "False Positive Rate",
                      position: "insideBottom",
                      offset: -15,
                    }}
                  />

                  <YAxis
                    type="number"
                    domain={[0, 1]}
                    tickFormatter={(value) => `${(value * 100).toFixed(0)}%`}
                    label={{
                      value: "True Positive Rate",
                      angle: -90,
                      position: "insideLeft",
                    }}
                  />

                  <Tooltip
                    formatter={(value) => `${(Number(value) * 100).toFixed(2)}%`}
                  />

                  <Legend />

                  <ReferenceLine
                    segment={[
                      { x: 0, y: 0 },
                      { x: 1, y: 1 },
                    ]}
                    stroke="#94a3b8"
                    strokeDasharray="5 5"
                  />

                  <Line
                    type="linear"
                    dataKey="tpr"
                    name="ROC Curve"
                    stroke="#2878c8"
                    strokeWidth={3}
                    dot={false}
                    activeDot={{ r: 5 }}
                  />
                </LineChart>
              </ResponsiveContainer>
            </div>

            <div className="curve-heading">
              <h3>Precision-Recall Curve</h3>
              <span>
                Average Precision:{" "}
                {curveData.precision_recall_curve.auc.toFixed(4)}
              </span>
            </div>

            <p className="curve-description">
              This curve shows the relationship between
              Precision and Recall at different classification thresholds.
            </p>

            <div className="chart-container">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart
                  data={prData}
                  margin={{ top: 15, right: 25, left: 5, bottom: 25 }}
                >
                  <CartesianGrid strokeDasharray="3 3" />

                  <XAxis
                    type="number"
                    dataKey="recall"
                    domain={[0, 1]}
                    tickFormatter={(value) => `${(value * 100).toFixed(0)}%`}
                    label={{
                      value: "Recall",
                      position: "insideBottom",
                      offset: -15,
                    }}
                  />

                  <YAxis
                    type="number"
                    domain={[0, 1]}
                    tickFormatter={(value) => `${(value * 100).toFixed(0)}%`}
                    label={{
                      value: "Precision",
                      angle: -90,
                      position: "insideLeft",
                    }}
                  />

                  <Tooltip
                    formatter={(value) => `${(Number(value) * 100).toFixed(2)}%`}
                  />

                  <Legend />

                  <Line
                    type="linear"
                    dataKey="precision"
                    name="Precision-Recall Curve"
                    stroke="#159b80"
                    strokeWidth={3}
                    dot={false}
                    activeDot={{ r: 5 }}
                  />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </>
        )}
      </section>

      <section className="content-card">
        <h2>Confusion Matrix</h2>
        <p className="section-description">
          Comparison of actual and predicted classes.
        </p>

        <div className="confusion-wrapper">
          <table className="confusion-table">
            <thead>
              <tr>
                <th>Actual / Predicted</th>
                <th>Healthy</th>
                <th>Parkinson's</th>
              </tr>
            </thead>

            <tbody>
              <tr>
                <th>Healthy</th>
                <td className="correct">9</td>
                <td className="incorrect">3</td>
              </tr>

              <tr>
                <th>Parkinson's</th>
                <td className="incorrect">3</td>
                <td className="correct">34</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div className="matrix-legend">
          <span><i className="legend-correct" /> Correct predictions</span>
          <span><i className="legend-incorrect" /> Incorrect predictions</span>
        </div>
      </section>

      <p className="model-disclaimer">
        These results are based on a small held-out dataset of
        49 recordings from 8 participant groups. They should not
        be interpreted as evidence of clinical diagnostic accuracy.
      </p>
    </main>
  );
}

export default ModelInfo;
