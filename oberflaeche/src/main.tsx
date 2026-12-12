import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { Zugangstor } from "./Zugangstor";
import "./stil.css";

createRoot(document.getElementById("wurzel")!).render(
  <StrictMode>
    <Zugangstor />
  </StrictMode>,
);
