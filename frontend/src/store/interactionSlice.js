import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  id: null,
  hcp_name: "",
  interaction_type: "",
  interaction_date: "",
  interaction_time: "",
  attendees: [],
  topics_discussed: [],
  materials_distributed: [],
  sentiment: "",
  outcomes: "",
  follow_up_actions: [],
  ai_suggested_follow_ups: [],
  summary: ""
};

const interactionSlice = createSlice({
  name: "interaction",
  initialState,
  reducers: {
    setInteraction: (state, action) => {
      return {
        ...state,
        ...action.payload
      };
    },
    clearInteraction: () => initialState
  }
});

export const {
  setInteraction,
  clearInteraction
} = interactionSlice.actions;

export default interactionSlice.reducer;