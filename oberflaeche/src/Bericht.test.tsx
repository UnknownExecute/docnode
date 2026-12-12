import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { Bericht } from "./Bericht";
import { BERICHTSANTWORTEN, mockeDienst, STAND, VORSCHAU } from "./testdaten";

afterEach(cleanup);

const ZWEI_ORDNER = [...STAND.ordner, { ...STAND.ordner[0], kennung: "archiv", pfad: "/home/ich/archiv" }];

describe("Bericht", () => {
  it("zeigt Kennzahlen, Stufen und den Hinweis, dass Vorschläge nur Vorschläge sind", async () => {
    mockeDienst(BERICHTSANTWORTEN);
    render(<Bericht quellordner={STAND.ordner} />);
    const ueberblick = await screen.findByRole("region", { name: "Überblick" });
    const zahl = (name: string) => within(ueberblick).getByText(name).parentElement!.textContent;
    expect(zahl("Dokumente")).toContain("94");
    expect(zahl("über Ordner bestätigt")).toContain("5");
    expect(zahl("Hinweise zu prüfen")).toContain("2");
    expect(zahl("mehrfach belegter Platz")).toContain("3 MB");
    expect(zahl("nicht lesbar")).toContain("4");
    const zeile = within(ueberblick).getByRole("row", { name: /^streng vertraulich/ });
    expect(zeile.textContent).toBe("streng vertraulich85");
    expect(screen.getByText(/Gültig ist nur, was ein Mensch bestätigt hat/)).toBeTruthy();
    // Nur ein Quellordner: keine Auswahl
    expect(screen.queryByLabelText("Quellordner")).toBeNull();
  });

  it("beschränkt Abrufe und Exporte auf den gewählten Quellordner", async () => {
    const aufrufe = mockeDienst(BERICHTSANTWORTEN);
    render(<Bericht quellordner={ZWEI_ORDNER} />);
    await screen.findByRole("region", { name: "Export" });
    const verweis = (name: string) => screen.getByRole("link", { name }) as HTMLAnchorElement;
    expect(verweis("Excel").getAttribute("href")).toBe("api/bericht/export?format=xlsx");
    expect(verweis("CSV").hasAttribute("download")).toBe(true);

    fireEvent.change(screen.getByLabelText("Quellordner"), { target: { value: "archiv" } });
    await waitFor(() => expect(aufrufe.some((a) => a.adresse === "api/bericht?ordner=archiv")).toBe(true));
    await waitFor(() =>
      expect(aufrufe.some((a) => a.adresse.startsWith("api/bericht/dokumente?ordner=archiv"))).toBe(true),
    );
    expect(verweis("Markdown").getAttribute("href")).toBe("api/bericht/export?format=md&ordner=archiv");
    expect(verweis("HTML (zum Drucken)").getAttribute("href")).toBe(
      "api/bericht/export?format=html&ordner=archiv",
    );
  });

  it("legt die Stufe eines Ordners fest, nimmt sie zurück und lädt danach neu", async () => {
    const aufrufe = mockeDienst({ ...BERICHTSANTWORTEN, "POST api/einstufung": { geschrieben: 1 } });
    render(<Bericht quellordner={STAND.ordner} />);
    const wahl = (await screen.findByLabelText("Stufe für Ordner korpus")) as HTMLSelectElement;
    expect(wahl.value).toBe("");
    expect((screen.getByLabelText("Stufe für Ordner korpus/Personal") as HTMLSelectElement).value).toBe(
      "streng_vertraulich",
    );
    const vorher = aufrufe.filter((a) => a.adresse === "api/bericht").length;

    fireEvent.change(wahl, { target: { value: "vertraulich" } });
    await waitFor(() => expect(aufrufe.some((a) => a.methode === "POST")).toBe(true));
    expect(aufrufe.find((a) => a.methode === "POST")).toMatchObject({
      adresse: "api/einstufung",
      koerper: { ziel: "ordner", pfade: ["korpus"], stufe: "vertraulich" },
    });
    await waitFor(() =>
      expect(aufrufe.filter((a) => a.adresse === "api/bericht").length).toBeGreaterThan(vorher),
    );

    await waitFor(() =>
      expect((screen.getByLabelText("Stufe für Ordner korpus/Personal") as HTMLSelectElement).disabled).toBe(false),
    );
    fireEvent.change(screen.getByLabelText("Stufe für Ordner korpus/Personal"), { target: { value: "" } });
    await waitFor(() => expect(aufrufe.filter((a) => a.methode === "POST")).toHaveLength(2));
    expect(aufrufe.filter((a) => a.methode === "POST")[1].koerper).toMatchObject({
      ziel: "ordner", pfade: ["korpus/Personal"], stufe: null,
    });
  });

  it("zeigt die Fehlermeldung des Dienstes beim Einstufen", async () => {
    mockeDienst({
      ...BERICHTSANTWORTEN,
      "POST api/einstufung": new Response(JSON.stringify({ fehler: "Die Stufe gibt es nicht." }), { status: 400 }),
    });
    render(<Bericht quellordner={STAND.ordner} />);
    fireEvent.change(await screen.findByLabelText("Stufe für Ordner korpus"), { target: { value: "intern" } });
    expect(await screen.findByText("Die Stufe gibt es nicht.")).toBeTruthy();
  });

  it("filtert die Dokumente mit einem Klick auf den Ordner", async () => {
    const aufrufe = mockeDienst(BERICHTSANTWORTEN);
    render(<Bericht quellordner={STAND.ordner} />);
    fireEvent.click(await screen.findByRole("button", { name: "korpus/Personal" }));
    await waitFor(() =>
      expect(
        aufrufe.some((a) => a.adresse.startsWith(`api/bericht/dokumente?pfad=${encodeURIComponent("korpus/Personal")}`)),
      ).toBe(true),
    );
    fireEvent.click(screen.getByRole("button", { name: "Ordnerfilter aufheben" }));
    await waitFor(() => expect(screen.queryByRole("button", { name: "Ordnerfilter aufheben" })).toBeNull());
  });

  it("öffnet die Vorschau mit einem Klick auf den Namen", async () => {
    const aufrufe = mockeDienst({ ...BERICHTSANTWORTEN, "GET api/vorschau": VORSCHAU });
    render(<Bericht quellordner={STAND.ordner} />);
    fireEvent.click(await screen.findByRole("button", { name: "Mietvertrag_Lager_Halle3.pdf" }));
    const dialog = await screen.findByRole("dialog", { name: "Vorschau: Mietvertrag_Lager_Halle3.pdf" });
    expect(await within(dialog).findByText(/Kündigungsfrist/)).toBeTruthy();
    const abruf = aufrufe.find((a) => a.adresse.startsWith("api/vorschau"))!;
    expect(abruf.adresse).not.toContain("abschnitt");
    fireEvent.click(within(dialog).getByRole("button", { name: "Schließen" }));
    expect(screen.queryByRole("dialog")).toBeNull();
  });

  it("meldet, wenn der Bericht nicht geladen werden kann", async () => {
    mockeDienst({});
    render(<Bericht quellordner={STAND.ordner} />);
    expect(await screen.findByRole("alert")).toBeTruthy();
  });
});
