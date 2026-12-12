/// <reference types="vitest" />
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Die Build-Ausgabe liegt im Python-Paket, damit `docnode dienst` sie ohne Node ausliefert.
export default defineConfig({
  plugins: [react()],
  base: "./",
  build: {
    outDir: "../src/docnode/web_statisch",
    emptyOutDir: true,
  },
  server: {
    // Entwicklung: `npm run dev` neben einem laufenden `docnode dienst`
    proxy: { "/api": "http://127.0.0.1:8765" },
  },
  test: {
    environment: "jsdom",
    globals: true,
  },
});
