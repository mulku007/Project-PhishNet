import { BrowserRouter, Routes, Route } from "react-router-dom";
import UrlForm from "./components/UrlForm";
import PhishingList from "./views/PhishingList";

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-100 flex items-center justify-center">
        <Routes>
          <Route
            path="/"
            element={
              <div className="w-full max-w-lg">
                <h1 style={{ textAlign: "center" }}>
                  Bienvenue sur la plateforme de détection de phishing
                </h1>
                <UrlForm />
              </div>
            }
          />

          <Route path="/phishing" element={<PhishingList />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
