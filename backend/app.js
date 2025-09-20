import React, { useEffect, useState } from "react";

function App() {
  const [message, setMessage] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/welcome/") // Django backend ko call
      .then((response) => response.json())
      .then((data) => {
        console.log("Backend Response:", data);
        setMessage(data.message);
      })
      .catch((error) => console.error("Error:", error));
  }, []);

  return (
    <div>
      <h1>React + Django Test</h1>
      <p>Backend Response: {message}</p>
    </div>
  );
}

export default App;
