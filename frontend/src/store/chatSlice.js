import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  messages: [],
  loading: false,
  error: null
};

const chatSlice = createSlice({
  name: "chat",

  initialState,

  reducers: {
    addUserMessage: (state, action) => {
      state.messages.push({
        sender: "user",
        text: action.payload
      });
    },

    addAIMessage: (state, action) => {
      state.messages.push({
        sender: "assistant",
        text: action.payload
      });
    },

    setLoading: (state, action) => {
      state.loading = action.payload;
    },

    setError: (state, action) => {
      state.error = action.payload;
    },

    clearChat: () => initialState
  }
});

export const {
  addUserMessage,
  addAIMessage,
  setLoading,
  setError,
  clearChat
} = chatSlice.actions;

export default chatSlice.reducer;