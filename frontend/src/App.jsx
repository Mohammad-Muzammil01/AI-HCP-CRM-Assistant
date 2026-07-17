import InteractionForm from "./components/InteractionForm";
import AIAssistant from "./components/AIAssistant";

function App() {
  return (
    <div className="container">

      <div className="left-panel">
        <InteractionForm />
      </div>

      <div className="right-panel">
        <AIAssistant />
      </div>

    </div>
  );
}

export default App;