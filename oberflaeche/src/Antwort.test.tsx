import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { App } from "./App";
import { mockeDienst, STAND, SUCHANTWORT, VORSCHAU } from "./testdaten";
import type { Assistentantwort, Stand } from "./typen";

afterEach(cleanup);

const LOKAL: Stand = { ...STAND, assistent: { ort: "lokal", modell: "qwen3", cloud_stufen: [] } };
const ERSTER = SUCHANTWORT.treffer[0];
const ANTWORT: Assistentantwort = {
  frage: "Kündigungsfrist Lagerhalle",
  antwort: "Die Kündigungsfrist beträgt sechs Monate [1]. Das steht auch im Nachtrag [2].",
  gefunden: true,
  belegt: true,
  quellen: [
    { nummer: 1, pfad: ERSTER.pfad, name: ERSTER.name, seite: 3, seitenwort: "Seite", abschnitt_id: 999,
      auszug: "Die Kündigungsfrist beträgt sechs Monate." },
    { nummer: 2, pfad: "korpus/Verträge/Nachtrag.docx", name: "Nachtrag.docx", seite: 1, seitenwort: null,
      abschnitt_id: 512, auszug: "Nachtrag zum Mietvertrag." },
  ],
  ort: "lokal",
  modell: "qwen3",
  gelesen: 5,
  zurueckgehalten: 0,
  hinweise: [],
  dauer_ms: 61400,
};

async function suche() {
  render(<App />);
  const feld = screen.getByRole("searchbox");
  fireEvent.change(feld, { target: { value: "Kündigungsfrist Lagerhalle" } });
  fireEvent.submit(feld.closest("form")!);
  await screen.findByText("2 Treffer · 142 ms");
}

describe("Assistent", () => {
  it("bleibt unsichtbar, solange er aus ist", async () => {
    mockeDienst({ "GET api/stand": STAND, "GET api/suche": SUCHANTWORT, "GET api/vorschau": VORSCHAU });
    await suche();
    expect(screen.queryByText("Antwort aus den Dokumenten")).toBeNull();
  });

  it("antwortet erst auf Knopfdruck und zeigt die Quelle in der Vorschau", async () => {
    const aufrufe = mockeDienst({
      "GET api/stand": LOKAL, "GET api/suche": SUCHANTWORT, "GET api/vorschau": VORSCHAU,
      "POST api/frage": ANTWORT,
    });
    await suche();
    expect(screen.getByText("Läuft auf diesem Rechner, nichts verlässt das Haus.")).toBeTruthy();
    expect(aufrufe.some((a) => a.adresse === "api/frage")).toBe(false);

    fireEvent.click(screen.getByRole("button", { name: "Antwort aus den Dokumenten" }));
    await screen.findByText("Die Kündigungsfrist beträgt sechs Monate", { exact: false });
    expect(aufrufe.find((a) => a.adresse === "api/frage")!.koerper).toEqual({ frage: "Kündigungsfrist Lagerhalle" });
    expect(screen.getByText(/Antwort von lokalem Sprachmodell \(qwen3\) aus 5 Fundstellen · 61 s/)).toBeTruthy();
    expect(screen.getByRole("list", { name: "Quellen" }).querySelectorAll("li").length).toBe(2);
    expect(screen.getByText("Seite 3")).toBeTruthy();

    // Beleg im Text: Die Vorschau springt zur belegten Stelle.
    fireEvent.click(screen.getByRole("button", { name: "Quelle 1 zeigen" }));
    await waitFor(() =>
      expect(aufrufe.some((a) => a.adresse.startsWith("api/vorschau") && a.adresse.includes("abschnitt=999")
        && a.adresse.includes("seite=3"))).toBe(true));
    // Quelle, die nicht in der Trefferliste steht
    fireEvent.click(screen.getByText("Nachtrag.docx"));
    await waitFor(() =>
      expect(aufrufe.some((a) => a.adresse.includes("Nachtrag.docx") && a.adresse.includes("abschnitt=512"))).toBe(true));
  });

  it("sagt bei Claude vorher, was das Haus verlässt, und kennzeichnet Unbelegtes", async () => {
    mockeDienst({
      "GET api/stand": { ...STAND, assistent: { ort: "claude", modell: "claude-opus-5-5", cloud_stufen: ["öffentlich", "intern"] } },
      "GET api/suche": SUCHANTWORT, "GET api/vorschau": VORSCHAU,
      "POST api/frage": {
        ...ANTWORT, antwort: "Vermutlich sechs Monate.", belegt: false, quellen: [], ort: "claude",
        modell: "claude-opus-5-5", gelesen: 2, zurueckgehalten: 3,
        hinweise: ["Das Sprachmodell hat keine Quelle genannt. Die Antwort ist nicht belegt."],
      },
    });
    await suche();
    expect(screen.getByText("Frage und Fundstellen gehen an Anthropic (nur Stufen: öffentlich, intern).")).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: "Antwort aus den Dokumenten" }));
    const text = await screen.findByText("Vermutlich sechs Monate.");
    expect(text.className).toContain("unbelegt");
    expect(screen.getByText(/nicht belegt/)).toBeTruthy();
    expect(screen.getByText(/Antwort von Claude \(Anthropic, Cloud, claude-opus-5-5\) aus 2 Fundstellen/)).toBeTruthy();
  });

  it("zeigt den Fehler des Sprachmodells", async () => {
    mockeDienst({
      "GET api/stand": LOKAL, "GET api/suche": SUCHANTWORT, "GET api/vorschau": VORSCHAU,
      "POST api/frage": new Response(JSON.stringify({ fehler: "Das lokale Sprachmodell antwortet nicht." }), { status: 502 }),
    });
    await suche();
    fireEvent.click(screen.getByRole("button", { name: "Antwort aus den Dokumenten" }));
    expect((await screen.findByRole("alert")).textContent).toBe("Das lokale Sprachmodell antwortet nicht.");
    expect(screen.getByRole("button", { name: "Antwort aus den Dokumenten" })).toBeTruthy();
  });
});
