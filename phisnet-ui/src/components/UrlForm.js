import { useNavigate } from "react-router-dom";

import { useState } from "react";
import axios from "axios";

export default function UrlForm() {
  const [url, setUrl] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const navigate = useNavigate();


  const analyzeUrl = async () => {
    setLoading(true);
    setResult(null);

    try {
      const response = await axios.post(
        "http://localhost:8000/predict",
        { url: url }
      );
      setResult(response.data);

      if (response.data.label === "phishing") {
        alert("⚠️ Attention : URL de phishing détectée !");
      } else {
        alert("✅ URL légitime");
      }

    } catch (error) {
      alert("Erreur lors de l'analyse");
    }

    setLoading(false);
  };

  const signalerUrl = async () => {
  try {
    await axios.post("http://localhost:8000/signaler", {
      url: url
    });
    alert("URL signalée avec succès");
  } catch (error) {
    alert("Erreur lors du signalement");
  }
};



  return (
    <div style={{ maxWidth: 500, margin: "auto", padding: 30 }}>
      <h1 style={{ textAlign: "center" }}>🔐 PhishNet</h1>
      <p style={{ textAlign: "center" }}>
        Détection intelligente des sites de phishing
      </p>

      <input
        type="text"
        placeholder="https://exemple.com"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
        style={{ width: "96%", padding: 10 }}
      />

      <br /><br />

      <button
        onClick={analyzeUrl}
        style={{
          width: "100%",
          padding: 10,
          background: "#df4a05ff",
          color: "white",
          border: "none"
        }}
      >
        Analyser / Vérifier
      </button>

      <br /><br />

      <button
        onClick={signalerUrl}
        style={{
          width: "100%",
          padding: 10,
          background: "#d32f2f",
          color: "white",
          border: "none"
        }}
      >
        Signaler
      </button>
      
      <br /><br />
      
      <button
        onClick={() => navigate("/phishing")}
        style={{
          width: "100%",
          padding: 10,
          background: "#24c015d8",
          color: "white",
          border: "none"
        }}
      >
        Voir les phishing
      </button>

      <br /><br />

      {loading && <p>Analyse en cours...</p>}

      {result && (
        <div style={{ border: "1px solid #ccc", padding: 15 }}>
          <h3>Résultat</h3>
          <p>
            <b>Verdicte :</b>{" "}
            <span style={{
              color: result.label === "phishing" ? "red" : "green",
              fontWeight: "bold"
              }}>
              {result.label.toUpperCase()}
            </span>
          </p>

          
        </div>
      )}
    </div>
  );
}
