import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { Dokumentliste } from "./Dokumentliste";
import { BERICHTSDOKUMENT, DOKUMENTE, KLASSIFIZIERUNG, mockeDienst } from "./testdaten";
import type { Berichtsdokument } from "./typen";

afterEach(cleanup);

function zeige(angaben: { pfad?: string | null; stand?: number } = {}) {
  const einstufen = vi.fn(async () => null as string | null);
  const lenken = vi.fn(async () => null as string | null);
  const zeigeVorschau = vi.fn();
  const teile = (stand: number) => (
    <Dokumentliste
      stufen={KLASSIFIZIERUNG.stufen}
      arten={KLASSIFIZIERUNG.arten}
      ordner=""
      pfad={angaben.pfad ?? null}
      setzePfad={() => {}}
      stand={stand}
      einstufen={einstufen}
      lenken={lenken}
      zeigeVorschau={zeigeVorschau}
    />
  );
  const { rerender } = render(teile(angaben.stand ?? 0));
  return { einstufen, lenken, zeigeVorschau, neuLaden: (stand: number) => rerender(teile(stand)) };
}

function karte(name: string) {
  return screen.getByRole("button", { name }).closest("li")!;
}

describe("Dokumentliste", () => {
  it("zeigt Vorschlag, Begründungen, geltende Stufe, Hinweis und personenbezogene Daten", async () => {
    mockeDienst({ "GET api/bericht/dokumente": DOKUMENTE });
    zeige();
    await screen.findByText("3 von 3 Dokumenten angezeigt");

    const offen = karte("Arbeitsvertrag_Reisinger_Lukas.pdf");
    expect(offen.textContent).toContain("Vorschlag: streng vertraulich");
    expect(offen.textContent).toContain("Pfad enthält „personal“; Text enthält „Arbeitsvertrag“");
    expect(offen.textContent).toContain("noch nicht bestätigt");
    expect(offen.textContent).toContain("Geburtsdatum (1×)");
    expect(offen.textContent).toContain("14.••.••96");

    const bestaetigt = karte("Mietvertrag_Lager_Halle3.pdf");
    expect(within(bestaetigt).getByRole("note").textContent).toContain("höher als die bestätigte Stufe");
    expect(bestaetigt.textContent).toContain("für dieses Dokument bestätigt, von anna am");
    expect(bestaetigt.textContent).toContain("Kennzeichnung im Dokument: vertraulich");
    expect(within(bestaetigt).getByRole("link", { name: "Duplikatgruppe 1" }).getAttribute("href")).toBe(
      "#duplikat-1",
    );
    expect(karte("Scan_0412.pdf").textContent).toContain("Nicht lesbar: OCR nötig, aber abgeschaltet");
  });

  it("nennt den Ordner, von dem eine Stufe geerbt ist", async () => {
    const geerbt: Berichtsdokument = {
      ...BERICHTSDOKUMENT, stufe: "streng_vertraulich", status: "geerbt",
      geerbt_von: "korpus/Personal", bestaetigt_von: "anna", bestaetigt_am: 1765548000,
    };
    mockeDienst({ "GET api/bericht/dokumente": { gesamt: 1, versatz: 0, dokumente: [geerbt] } });
    zeige();
    const eintrag = await screen.findByText(/vom Ordner korpus\/Personal übernommen, von anna/);
    expect(eintrag).toBeTruthy();
    // Geerbt ist nicht für das Dokument bestätigt: nichts zum Zurücknehmen
    expect(screen.queryByRole("button", { name: "Zurücknehmen" })).toBeNull();
  });

  it("schickt die Filter an den Dienst", async () => {
    const aufrufe = mockeDienst({ "GET api/bericht/dokumente": DOKUMENTE });
    zeige({ pfad: "korpus/Personal" });
    await screen.findByText("3 von 3 Dokumenten angezeigt");
    expect(aufrufe[0].adresse).toBe(
      `api/bericht/dokumente?pfad=${encodeURIComponent("korpus/Personal")}&versatz=0&anzahl=100`,
    );
    fireEvent.change(screen.getByLabelText("Vorschlag"), { target: { value: "vertraulich" } });
    fireEvent.change(screen.getByLabelText("Status"), { target: { value: "offen" } });
    fireEvent.change(screen.getByLabelText("Nur"), { target: { value: "personendaten" } });
    fireEvent.change(screen.getByLabelText("Art personenbezogener Daten"), { target: { value: "geburtsdatum" } });
    await waitFor(() => {
      const letzter = aufrufe[aufrufe.length - 1].adresse;
      expect(letzter).toContain("vorschlag=vertraulich");
      expect(letzter).toContain("status=offen");
      expect(letzter).toContain("art=geburtsdatum");
      expect(letzter).toContain("nur=personendaten");
    });
  });

  it("bestätigt die gewählte Stufe, übernimmt den Vorschlag und nimmt zurück", async () => {
    mockeDienst({ "GET api/bericht/dokumente": DOKUMENTE });
    const { einstufen } = zeige();
    await screen.findByText("3 von 3 Dokumenten angezeigt");

    const offen = karte("Arbeitsvertrag_Reisinger_Lukas.pdf");
    const wahl = within(offen).getByLabelText("Stufe für Arbeitsvertrag_Reisinger_Lukas.pdf") as HTMLSelectElement;
    expect(wahl.value).toBe("streng_vertraulich"); // vorbelegt mit dem Vorschlag
    fireEvent.change(wahl, { target: { value: "vertraulich" } });
    fireEvent.click(within(offen).getByRole("button", { name: "Bestätigen" }));
    await waitFor(() => expect(einstufen).toHaveBeenCalledWith("datei", [BERICHTSDOKUMENT.pfad], "vertraulich"));

    await waitFor(() =>
      expect((within(offen).getByRole("button", { name: "Vorschlag übernehmen" }) as HTMLButtonElement).disabled).toBe(false),
    );
    fireEvent.click(within(offen).getByRole("button", { name: "Vorschlag übernehmen" }));
    await waitFor(() => expect(einstufen).toHaveBeenCalledWith("datei", [BERICHTSDOKUMENT.pfad], "vorschlag"));

    const bestaetigt = karte("Mietvertrag_Lager_Halle3.pdf");
    await waitFor(() =>
      expect((within(bestaetigt).getByRole("button", { name: "Zurücknehmen" }) as HTMLButtonElement).disabled).toBe(false),
    );
    fireEvent.click(within(bestaetigt).getByRole("button", { name: "Zurücknehmen" }));
    await waitFor(() =>
      expect(einstufen).toHaveBeenCalledWith("datei", ["korpus/Verträge/Mietvertrag_Lager_Halle3.pdf"], null),
    );
    expect(within(offen).queryByRole("button", { name: "Zurücknehmen" })).toBeNull();
  });

  it("übernimmt die Vorschläge aller angezeigten offenen Dokumente erst nach Rückfrage", async () => {
    mockeDienst({ "GET api/bericht/dokumente": DOKUMENTE });
    const { einstufen } = zeige();
    await screen.findByText("3 von 3 Dokumenten angezeigt");
    fireEvent.click(
      screen.getByRole("button", { name: "Vorschläge für alle angezeigten offenen Dokumente übernehmen" }),
    );
    expect(einstufen).not.toHaveBeenCalled();
    const frage = screen.getByRole("alertdialog");
    expect(frage.textContent).toContain("Für 2 offene Dokumente");
    fireEvent.click(within(frage).getByRole("button", { name: "Abbrechen" }));
    expect(screen.queryByRole("alertdialog")).toBeNull();
    expect(einstufen).not.toHaveBeenCalled();

    fireEvent.click(
      screen.getByRole("button", { name: "Vorschläge für alle angezeigten offenen Dokumente übernehmen" }),
    );
    fireEvent.click(screen.getByRole("button", { name: "Ja, 2 übernehmen" }));
    await waitFor(() =>
      expect(einstufen).toHaveBeenCalledWith(
        "datei", [BERICHTSDOKUMENT.pfad, "korpus/Post/Scan_0412.pdf"], "vorschlag",
      ),
    );
  });

  it("lädt weitere Dokumente nach und danach wieder alle angezeigten", async () => {
    const seite = (von: number, anzahl: number) =>
      Array.from({ length: anzahl }, (_, i) => ({
        ...BERICHTSDOKUMENT, pfad: `korpus/d${von + i}.pdf`, name: `d${von + i}.pdf`,
      }));
    const aufrufe = mockeDienst({
      "GET api/bericht/dokumente?versatz=0&anzahl=100": { gesamt: 130, versatz: 0, dokumente: seite(0, 100) },
      "GET api/bericht/dokumente?versatz=100": { gesamt: 130, versatz: 100, dokumente: seite(100, 30) },
      "GET api/bericht/dokumente?versatz=0&anzahl=130": { gesamt: 130, versatz: 0, dokumente: seite(0, 130) },
    });
    const { neuLaden } = zeige();
    await screen.findByText("100 von 130 Dokumenten angezeigt");
    fireEvent.click(screen.getByRole("button", { name: "Weitere laden" }));
    await screen.findByText("130 von 130 Dokumenten angezeigt");
    expect(screen.queryByRole("button", { name: "Weitere laden" })).toBeNull();
    expect(screen.getByRole("button", { name: "d129.pdf" })).toBeTruthy();

    neuLaden(1);
    await waitFor(() =>
      expect(aufrufe[aufrufe.length - 1].adresse).toBe("api/bericht/dokumente?versatz=0&anzahl=130"),
    );
  });

  it("zeigt die Fehlermeldung einer Aktion und öffnet die Vorschau", async () => {
    mockeDienst({ "GET api/bericht/dokumente": DOKUMENTE });
    const { einstufen, zeigeVorschau } = zeige();
    einstufen.mockResolvedValueOnce("Das Dokument steht nicht im Index.");
    await screen.findByText("3 von 3 Dokumenten angezeigt");
    fireEvent.click(within(karte("Scan_0412.pdf")).getByRole("button", { name: "Bestätigen" }));
    expect(await screen.findByText("Das Dokument steht nicht im Index.")).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: "Scan_0412.pdf" }));
    expect(zeigeVorschau).toHaveBeenCalledWith(expect.objectContaining({ pfad: "korpus/Post/Scan_0412.pdf" }));
  });
});
