import React from "react";
import LogComplaintForm from "./components/LogComplaintForm";
import AiAssistantPanel from "./components/AiAssistantPanel";
import "./App.css";

function App() {
  return (
    <div className="app-shell">
      <div className="app-grid">
        <LogComplaintForm />
        <AiAssistantPanel />
      </div>
    </div>
  );
}

export default App;
