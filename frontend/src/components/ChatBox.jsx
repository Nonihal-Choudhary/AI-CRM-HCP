import { useState } from "react";
import api from "../services/api";

function ChatBox() {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");

  const sendMessage = async () => {
    try {
      const res = await api.post("/agent/chat", {
        message: message,
      });

      setResponse(res.data.result);
    } catch (err) {
      console.error(err);
      alert("Error connecting AI");
    }
  };

  return (
    <div className="container mt-4">
      <div className="card shadow p-4">

        <h3 className="mb-3">AI CRM Assistant</h3>

        <textarea
          className="form-control"
          rows="5"
          placeholder="Type interaction here..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
        />

        <button
          className="btn btn-success mt-3"
          onClick={sendMessage}
        >
          Generate AI Response
        </button>

        <hr />

        <h5>AI Response</h5>

        <div
          className="border rounded p-3 bg-light"
          style={{ minHeight: "120px" }}
        >
          {response}
        </div>

      </div>
    </div>
  );
}

export default ChatBox;