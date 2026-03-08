import { useNavigate } from "react-router-dom";
import "../styles/Home.css";

export default function Home() {
  const navigate = useNavigate();

  return (
    <div className="home-container">
      <h1>AI Image Generator</h1>
      <div className="buttons">
        <button onClick={() => navigate("/login")}>I Already Have Account</button>
        <button onClick={() => navigate("/register")}>Register Free</button>
      </div>
    </div>
  );
}