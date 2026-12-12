import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { STAND, mockeDienst } from "./testdaten";
import type { Rechteverwaltung } from "./typen";
import { Verwaltung, rechteHinweis } from "./Verwaltung";
import { Zugangstor } from "./Zugangstor";

afterEach(cleanup);

const JETZT = Date.now() / 1000;
const RECHTE: Rechteverwaltung = {
  ordner: [
    { kennung: "daten", dateien: 40, dateien_mit_rechten: 38, pfade: 52, gelesen: JETZT - 600, freigaberechte: true },
    { kennung: "leitung", dateien: 7, dateien_mit_rechten: 0, pfade: 0, gelesen: null, freigaberechte: false },
  ],
  konten: { aktiv: 5, gesperrt: 1 },
  abgleich: { zeit: JETZT - 600, fehler: ["leitung: Freigaberechte nicht lesbar"], konten: 6, laeuft: false },
  abgleich_minuten: 15,
  hoechstalter_stunden: 24,
};
const PROTOKOLL = {
  eintraege: [
    { zeit: "2026-12-12T20:02:33+00:00", benutzer: "clara", werkzeug: "suche", frage: "Gehaltsliste",
      dateien: ["daten/Personal/Gehaltsliste.txt", "daten/Personal/Umzug.txt"] },
    { zeit: "2026-12-12T20:02:00+00:00", benutzer: "anna", werkzeug: "anmeldung", frage: null, dateien: [],
      abgelehnt: "Name oder Kennwort falsch" },
  ],
};

describe("Verwaltung", () => {
  it("zeigt Rechtestand, Fehler des Abgleichs und das Protokoll", async () => {
    mockeDienst({ "GET api/verwaltung/rechte": RECHTE, "GET api/verwaltung/protokoll": PROTOKOLL });
    render(<Verwaltung />);
    expect(await screen.findByText("leitung: Freigaberechte nicht lesbar")).toBeTruthy();
    expect(screen.getByText(/5 Konten aktiv, 1\s+gesperrt/)).toBeTruthy();
    expect(screen.getByText("2 Dateien ohne Rechte, bis zum nächsten Abgleich unsichtbar.")).toBeTruthy();
    expect(screen.getByText("Keine Rechte gelesen. Niemand findet hier etwas.")).toBeTruthy();
    expect(await screen.findByText("Gehaltsliste")).toBeTruthy();
    expect(screen.getByText("2 Dateien")).toBeTruthy();
    expect(screen.getByText("Anmeldung abgelehnt (Name oder Kennwort falsch)")).toBeTruthy();
  });

  it("startet den Abgleich und filtert das Protokoll nach Benutzer", async () => {
    const aufrufe = mockeDienst({
      "GET api/verwaltung/rechte": RECHTE,
      "GET api/verwaltung/protokoll": PROTOKOLL,
      "POST api/verwaltung/rechteabgleich": { gestartet: true },
    });
    render(<Verwaltung />);
    fireEvent.click(await screen.findByRole("button", { name: "Rechte jetzt abgleichen" }));
    await waitFor(() => expect(aufrufe.some((a) => a.methode === "POST")).toBe(true));
    fireEvent.change(screen.getByLabelText("Benutzer"), { target: { value: "clara" } });
    fireEvent.click(screen.getByRole("button", { name: "Anzeigen" }));
    await waitFor(() =>
      expect(aufrufe.some((a) => a.adresse === "api/verwaltung/protokoll?benutzer=clara")).toBe(true),
    );
  });

  it("erklärt, woran es bei einem Ordner hängt", () => {
    const gut = RECHTE.ordner[0];
    expect(rechteHinweis({ ...gut, dateien_mit_rechten: 40 }, 24)).toBe("");
    expect(rechteHinweis({ ...gut, dateien: 0, dateien_mit_rechten: 0 }, 24)).toContain("Keine Dateien im Index");
    expect(rechteHinweis({ ...gut, freigaberechte: false }, 24)).toContain("Freigaberechte fehlen");
    expect(rechteHinweis({ ...gut, gelesen: JETZT - 30 * 3600 }, 24)).toContain("zu alt");
    expect(rechteHinweis({ ...gut, gelesen: JETZT - 30 * 3600, dateien_mit_rechten: 40 }, 0)).toBe("");
  });

  it("ist nur für Verwalter im Firmenbetrieb erreichbar", async () => {
    mockeDienst({
      "GET api/ich": { firmenbetrieb: true, angemeldet: true, name: "vera", verwalter: true },
      "GET api/stand": STAND,
      "GET api/verwaltung/rechte": RECHTE,
      "GET api/verwaltung/protokoll": PROTOKOLL,
    });
    render(<Zugangstor />);
    fireEvent.click(await screen.findByRole("radio", { name: "Verwaltung" }));
    expect(await screen.findByRole("heading", { name: "Windows-Rechte" })).toBeTruthy();
    cleanup();
    mockeDienst({
      "GET api/ich": { firmenbetrieb: false, angemeldet: true, name: null, verwalter: true },
      "GET api/stand": STAND,
    });
    render(<Zugangstor />);
    expect(await screen.findByRole("radio", { name: "Bericht" })).toBeTruthy();
    expect(screen.queryByRole("radio", { name: "Verwaltung" })).toBeNull();
  });
});
