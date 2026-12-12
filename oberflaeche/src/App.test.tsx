import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { App } from "./App";
import {
  BERICHTSANTWORTEN, mockeDienst, STAND, SUCHANTWORT, VERZEICHNISSE, VORSCHAU,
} from "./testdaten";

afterEach(cleanup);

describe("App", () => {
  it("sucht und zeigt Treffer mit Vorschau der ersten Fundstelle", async () => {
    const aufrufe = mockeDienst({
      "GET api/stand": STAND,
      "GET api/suche": SUCHANTWORT,
      "GET api/vorschau": VORSCHAU,
    });
    render(<App />);
    const feld = screen.getByRole("searchbox");
    fireEvent.change(feld, { target: { value: "Kündigungsfrist Lagerhalle" } });
    fireEvent.submit(feld.closest("form")!);

    expect(await screen.findByText("Scan_0412.pdf")).toBeTruthy();
    expect(screen.getByText("2 Treffer · 142 ms")).toBeTruthy();
    expect(screen.getByText("nur Bedeutung")).toBeTruthy();
    expect(screen.getByText("OCR")).toBeTruthy();

    // Vorschau des ersten Treffers mit Abschnitt und Frage
    await screen.findByText("§ 8 Nebenkosten", { exact: false });
    const suche = aufrufe.find((a) => a.adresse.startsWith("api/suche"))!;
    expect(suche.adresse).toContain("q=K%C3%BCndigungsfrist%20Lagerhalle");
    expect(suche.adresse).toContain("modus=hybrid");
    const vorschau = aufrufe.find((a) => a.adresse.startsWith("api/vorschau"))!;
    expect(vorschau.adresse).toContain("abschnitt=311");
    expect(vorschau.adresse).toContain("seite=2");
    expect(document.querySelector(".vorschau-text mark")?.textContent).toBe("Kündigungsfrist");
  });

  it("wechselt den Treffer mit der Pfeiltaste und die Suchart per Knopf", async () => {
    const aufrufe = mockeDienst({
      "GET api/stand": STAND,
      "GET api/suche": SUCHANTWORT,
      "GET api/vorschau": VORSCHAU,
    });
    render(<App />);
    const feld = screen.getByRole("searchbox");
    fireEvent.change(feld, { target: { value: "Halle" } });
    fireEvent.submit(feld.closest("form")!);
    await screen.findByText("Scan_0412.pdf");

    fireEvent.keyDown(feld, { key: "ArrowDown" });
    await waitFor(() =>
      expect(aufrufe.some((a) => a.adresse.includes("abschnitt=97"))).toBe(true),
    );
    const eintrag = document.querySelector(".trefferliste .treffer.gewaehlt")!;
    expect(eintrag.textContent).toContain("Scan_0412.pdf");
    expect(eintrag.getAttribute("aria-current")).toBe("true");

    fireEvent.click(screen.getByRole("radio", { name: "Wortlaut" }));
    await waitFor(() =>
      expect(aufrufe.some((a) => a.adresse.includes("modus=volltext"))).toBe(true),
    );
  });

  it("fordert ohne Ordner zum Hinzufügen auf und schickt den gewählten Pfad", async () => {
    const aufrufe = mockeDienst({
      "GET api/stand": { ...STAND, ordner: [], index: { dateien: 0, seiten: 0, abschnitte: 0, fehler: 0 } },
      "GET api/verzeichnisse": VERZEICHNISSE,
      "GET api/verzeichnisse?pfad=%2Fhome%2Fich": {
        pfad: "/home/ich", eltern: "/home", start: VERZEICHNISSE.start,
        eintraege: [{ name: "Dokumente", pfad: "/home/ich/Dokumente" }],
      },
      "POST api/ordner": { ...STAND.ordner[0], kennung: "ich", pfad: "/home/ich" },
    });
    render(<App />);
    fireEvent.click(await screen.findByRole("button", { name: "Ordner hinzufügen" }));
    fireEvent.click(await screen.findByRole("button", { name: "Persönlicher Ordner" }));
    await screen.findByRole("button", { name: "Dokumente" });
    fireEvent.click(screen.getByRole("button", { name: "Diesen Ordner hinzufügen" }));

    await waitFor(() => expect(aufrufe.some((a) => a.methode === "POST")).toBe(true));
    const post = aufrufe.find((a) => a.methode === "POST")!;
    expect(post.adresse).toBe("api/ordner");
    expect(post.koerper).toEqual({ pfad: "/home/ich" });
  });

  it("wechselt zwischen Suche und Bericht", async () => {
    mockeDienst({ "GET api/stand": STAND, ...BERICHTSANTWORTEN });
    render(<App />);
    // Die Suche ist der Start
    expect(screen.getByRole("radio", { name: "Suche" }).getAttribute("aria-checked")).toBe("true");
    expect(await screen.findByText("Suchen Sie in Ihren Dokumenten")).toBeTruthy();

    fireEvent.click(screen.getByRole("radio", { name: "Bericht" }));
    expect(await screen.findByRole("heading", { name: "Klassifizierungsbericht" })).toBeTruthy();
    expect(await screen.findByRole("region", { name: "Ordner" })).toBeTruthy();
    expect(screen.queryByRole("searchbox")).toBeNull();

    fireEvent.click(screen.getByRole("radio", { name: "Suche" }));
    expect(screen.getByRole("searchbox")).toBeTruthy();
    expect(screen.queryByRole("heading", { name: "Klassifizierungsbericht" })).toBeNull();
  });

  it("meldet ruhig, wenn der Dienst nicht antwortet", async () => {
    globalThis.fetch = (async () => {
      throw new TypeError("Netz weg");
    }) as typeof fetch;
    render(<App />);
    expect(await screen.findByText("Der Dienst antwortet nicht.")).toBeTruthy();
  });
});
