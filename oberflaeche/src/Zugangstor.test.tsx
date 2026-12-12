import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { STAND, mockeDienst } from "./testdaten";
import { Zugangstor } from "./Zugangstor";

afterEach(cleanup);

const ABGEMELDET = { firmenbetrieb: true, angemeldet: false, name: null, verwalter: false };
const DORA = { firmenbetrieb: true, angemeldet: true, name: "dora", verwalter: false };
const VERA = { firmenbetrieb: true, angemeldet: true, name: "vera", verwalter: true };
const LEER = { ...STAND, ordner: [] };

describe("Zugangstor", () => {
  it("zeigt am Einzelplatz sofort die Suche", async () => {
    mockeDienst({
      "GET api/ich": { firmenbetrieb: false, angemeldet: true, name: null, verwalter: true },
      "GET api/stand": STAND,
    });
    render(<Zugangstor />);
    expect(await screen.findByRole("searchbox")).toBeTruthy();
    expect(screen.queryByText("Abmelden")).toBeNull();
    expect(screen.getByRole("radio", { name: "Bericht" })).toBeTruthy();
  });

  it("verlangt im Firmenbetrieb die Anmeldung und zeigt danach nur die Suche", async () => {
    let angemeldet = false;
    const aufrufe = mockeDienst({
      "GET api/ich": () => (angemeldet ? DORA : ABGEMELDET),
      "POST api/anmeldung": () => {
        angemeldet = true;
        return { name: "dora", verwalter: false };
      },
      "GET api/stand": LEER,
    });
    render(<Zugangstor />);
    expect(await screen.findByRole("heading", { name: "Anmelden" })).toBeTruthy();
    expect(screen.queryByRole("searchbox")).toBeNull();

    fireEvent.change(screen.getByLabelText("Benutzername"), { target: { value: "dora" } });
    fireEvent.change(screen.getByLabelText("Kennwort"), { target: { value: "geheim" } });
    fireEvent.click(screen.getByRole("button", { name: "Anmelden" }));

    expect(await screen.findByRole("searchbox")).toBeTruthy();
    const anmeldung = aufrufe.find((a) => a.adresse === "api/anmeldung")!;
    expect(anmeldung.koerper).toEqual({ name: "dora", kennwort: "geheim" });
    expect(screen.getByText("dora")).toBeTruthy();
    expect(screen.getByRole("button", { name: "Abmelden" })).toBeTruthy();
    // Kein Bericht, keine Ordnerverwaltung, kein leerer Zustand „Ordner hinzufügen“
    expect(screen.queryByRole("radio", { name: "Bericht" })).toBeNull();
    expect(screen.queryByText("Ordner hinzufügen")).toBeNull();
    expect(screen.queryByTitle("Ordner und Zustand anzeigen")).toBeNull();
  });

  it("zeigt die Meldung des Dienstes bei falschem Kennwort", async () => {
    mockeDienst({
      "GET api/ich": ABGEMELDET,
      "POST api/anmeldung": new Response(
        JSON.stringify({ fehler: "Name oder Kennwort stimmen nicht." }),
        { status: 401 },
      ),
    });
    render(<Zugangstor />);
    fireEvent.change(await screen.findByLabelText("Benutzername"), { target: { value: "dora" } });
    fireEvent.change(screen.getByLabelText("Kennwort"), { target: { value: "falsch" } });
    fireEvent.click(screen.getByRole("button", { name: "Anmelden" }));
    expect(await screen.findByText("Name oder Kennwort stimmen nicht.")).toBeTruthy();
    expect(screen.getByRole("heading", { name: "Anmelden" })).toBeTruthy();
  });

  it("lässt Verwalter an Bericht und Ordner und meldet ab", async () => {
    let angemeldet = true;
    mockeDienst({
      "GET api/ich": () => (angemeldet ? VERA : ABGEMELDET),
      "POST api/abmeldung": () => {
        angemeldet = false;
        return null;
      },
      "GET api/stand": STAND,
    });
    render(<Zugangstor />);
    expect(await screen.findByRole("radio", { name: "Bericht" })).toBeTruthy();
    expect(screen.getByTitle("Ordner und Zustand anzeigen")).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: "Abmelden" }));
    await waitFor(() => expect(screen.getByRole("heading", { name: "Anmelden" })).toBeTruthy());
  });
});
