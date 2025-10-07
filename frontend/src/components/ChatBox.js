import React from "react";
import "./ChatBox.css";

function ChatBox({ messages }) {
  return (
    <div className="chat-box">
      {messages.map((msg, index) => (
        <div
          key={index}
          className={msg.sender === "user" ? "user-message" : "bot-message"}
        >
          {msg.text}
        </div>
      ))}
    </div>
  );
}

export default ChatBox;
