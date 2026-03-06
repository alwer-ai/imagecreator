import { useState } from "react";
import "../styles/Generator.css";

export default function Generator() {
  const [prompt, setPrompt] = useState("");
  const [images, setImages] = useState([]);

  const handleGenerate = async () => {
    // Backend API fetch (keyin ulanadi)
    // Shunchaki demo uchun placeholder
    const newImage = `https://picsum.photos/300/300?random=${Math.floor(Math.random()*1000)}`;
    setImages([newImage, ...images]);
  };

  return (
    <div className="generator-container">
      <h1>AI Image Generator</h1>
      <div className="prompt-container">
        <input
          placeholder="Write your prompt..."
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
        />
        <button onClick={handleGenerate}>Generate</button>
      </div>
      <div className="images-grid">
        {images.map((img, i) => (
          <div className="image-card" key={i}>
            <img src={img} alt={`AI ${i}`} />
          </div>
        ))}
      </div>
    </div>
  );
}