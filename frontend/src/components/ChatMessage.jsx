function ChatMessage({ message }) {
  return (
    <div
      className={
        message.sender === "user"
          ? "user-message"
          : "assistant-message"
      }
    >
      <strong>
        {message.sender === "user"
          ? "You"
          : "AI"}
      </strong>

      <p>{message.text}</p>
    </div>
  );
}

export default ChatMessage;