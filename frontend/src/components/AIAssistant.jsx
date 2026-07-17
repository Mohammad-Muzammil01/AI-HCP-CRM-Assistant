import { useState } from "react";
import { useDispatch, useSelector } from "react-redux";

import {
  addUserMessage,
  addAIMessage,
  setLoading,
  setError,
} from "../store/chatSlice";

import { setInteraction } from "../store/interactionSlice";

import { sendMessage } from "../services/api";

import ChatMessage from "./ChatMessage";

function AIAssistant() {
  const dispatch = useDispatch();

  
  const { messages, loading } = useSelector(
    (state) => state.chat
  );
  const interaction = useSelector(
  (state) => state.interaction
  );

  const [input, setInput] = useState("");

  const handleSend = async () => {
    if (!input.trim()) return;

    dispatch(addUserMessage(input));
    dispatch(setLoading(true));

    try {
      const response = await sendMessage(
        input,
        interaction
        );

      dispatch(addAIMessage(response.message));

      if (response.interaction) {
        dispatch(setInteraction(response.interaction));
      }

      setInput("");
    } catch (error) {
      dispatch(setError(error.message));
      dispatch(
        addAIMessage(
          "Something went wrong while contacting the AI backend."
        )
      );
    }

    dispatch(setLoading(false));
  };

  return (
    <div className="chat-container">

      <h2>AI Assistant</h2>

      <div className="chat-box">
        {messages.map((msg, index) => (
          <ChatMessage key={index} message={msg} />
        ))}
      </div>

      <div className="chat-input">

        <textarea
          rows={4}
          placeholder="Describe your interaction..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
        />

        <button
          disabled={loading}
          onClick={handleSend}
        >
          {loading ? "Thinking..." : "Send"}
        </button>

      </div>

    </div>
  );
}

export default AIAssistant;