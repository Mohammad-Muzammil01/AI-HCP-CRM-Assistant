import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8001"
});

export const sendMessage = async (message, interaction) => {
  const response = await api.post("/api/chat", {
    message,
    interaction_id: interaction?.id ?? null,
    current_interaction: interaction
  });

  return response.data;
};

export default api;