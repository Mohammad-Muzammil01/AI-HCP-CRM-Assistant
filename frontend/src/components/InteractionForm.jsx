import { useSelector } from "react-redux";

function InteractionForm() {
  const interaction = useSelector(
    (state) => state.interaction
  );

  return (
    <div className="form-container">

      <h2>Interaction Details</h2>

      <label>HCP Name</label>
      <input
        value={interaction.hcp_name || ""}
        readOnly
      />

      <label>Interaction Type</label>
      <input
        value={interaction.interaction_type || ""}
        readOnly
      />

      <label>Date</label>
      <input
        value={interaction.interaction_date || ""}
        readOnly
      />

      <label>Time</label>
      <input
        value={interaction.interaction_time || ""}
        readOnly
      />

      <label>Sentiment</label>
      <input
        value={interaction.sentiment || ""}
        readOnly
      />

      <label>Topics Discussed</label>
      <textarea
        rows={3}
        readOnly
        value={interaction.topics_discussed?.join(", ") || ""}
      />

      <label>Materials Distributed</label>
      <textarea
        rows={2}
        readOnly
        value={interaction.materials_distributed?.join(", ") || ""}
      />

      <label>Outcome</label>
      <textarea
        rows={2}
        readOnly
        value={interaction.outcomes || ""}
      />

      <label>Summary</label>
      <textarea
        rows={5}
        readOnly
        value={interaction.summary || ""}
      />

      <h3 style={{ marginTop: "25px" }}>Follow-up Actions</h3>

      {interaction.follow_up_actions &&
      interaction.follow_up_actions.length > 0 ? (
        interaction.follow_up_actions.map((action, index) => (
          <div
            key={index}
            style={{
              border: "1px solid #ddd",
              borderRadius: "8px",
              padding: "12px",
              marginBottom: "15px",
              background: "#f9f9f9",
            }}
          >
            <label>Due Date</label>
            <input
              value={action.due_date || ""}
              readOnly
            />

            <label>Action Type</label>
            <input
              value={action.action_type || ""}
              readOnly
            />

            <label>Description</label>
            <textarea
              rows={3}
              value={action.description || ""}
              readOnly
            />
          </div>
        ))
      ) : (
        <textarea
          rows={2}
          readOnly
          value="No follow-up actions available."
        />
      )}
    </div>
  );
}

export default InteractionForm;