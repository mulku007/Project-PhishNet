import { useEffect, useState } from "react";
import axios from "axios";

function PhishingList() {
  const [signaler, setSignaler] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/signaler")
      .then((response) => {
        setSignaler(response.data);
        setLoading(false);
      })
      .catch((error) => {
        console.error("Erreur API :", error);
        setLoading(false);
      });
  }, []);

  return (
    <div style={{ padding: 30 }}>
      <h1 style={{ textAlign: "center" }}>
        🚨 Liste des URLs de phishing signalées
      </h1>

      {loading ? (
        <p style={{ textAlign: "center" }}>Chargement...</p>
      ) : signaler.length === 0 ? (
        <p style={{ textAlign: "center" }}>
          Aucun site phishing signalé pour le moment.
        </p>
      ) : (
        <table
          border="1"
          cellPadding="10"
          style={{
            margin: "auto",
            borderCollapse: "collapse",
            width: "80%",
            //textAlign: "center"
          }}
        >
          <thead style={{ background: "#7A0B0B", color: "white" }}>
            <tr>
              <th>ID</th>
              <th>URL signalée</th>
              <th>Date</th>
            </tr>
          </thead>
          <tbody>
            {signaler.map((item) => (
              <tr key={item.signaler_id}>
                <td>{item.signaler_id}</td>
                <td>{item.url}</td>
                <td>{item.created_at}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default PhishingList;
