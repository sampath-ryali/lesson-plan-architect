import { useEffect } from "react";
import axios from "axios";

function App() {
  useEffect(() => {
    axios.get("http://localhost:5000/")
      .then(res => console.log("Backend says:", res.data))
      .catch(err => console.error("Error:", err));
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Lesson Plan Architect</h1>
      <p>Check console for backend response.</p>
    </div>
  );
}

export default App;