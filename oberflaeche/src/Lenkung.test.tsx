import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { Bericht } from "./Bericht";
import { Dokumentliste } from "./Dokumentliste";
import { Einstufungsverlauf } from "./Einstufungsverlauf";
import { formatiereTag, freigabeText, heutigerTag, istUeberfaellig } from "./hilfen";
import {
  BERICHTSANTWORTEN, BERICHTSDOKUMENT, DOKUMENTE, KLASSIFIZIERUNG, LENKUNGSVERLAUF, mockeDienst, STAND, VERLAUF,
} from "./testdaten";
import type { Berichtsdokument } from "./typen";

afterEach(cleanup);

const MIETVERTRAG = "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf";

function zeigeListe() {
  const lenken = vi.fn(async () => null as string | null);
  render(
    <Dokumentliste
      stufen={KLASSIFIZIERUNG.stufen}
      arten={KLASSIFIZIERUNG.arten}
      ordner=""
      pfad={null}
      setzePfad={() => {}}
      stand={0}
      einstufen={vi.fn(async () => null)}
      lenken={lenken}
      zeigeVorschau={() => {}}
    />,
  );
  return { lenken };
}

function karte(name: string) {
  return screen.getByRole("button", { name }).closest("li")!;
}

function liste(dokumente: Berichtsdokument[]) {
  return { gesamt: dokumente.length, versatz: 0, dokumente };
}

describe("Hilfen für Freigabe und Prüfdatum", () => {
  it("formatiert den Tag und erkennt ein überfälliges Prüfdatum", () => {
    expect(formatiereTag("2026-02-01")).toBe("01.02.2026");
    expect(formatiereTag(null)).toBe("");
    expect(heutigerTag(new Date(2026, 11, 12, 23, 30))).toBe("2026-12-12");
    expect(istUeberfaellig("2026-12-11", "2026-12-12")).toBe(true);
    expect(istUeberfaellig("2026-12-12", "2026-12-12")).toBe(false); // heute ist noch nicht überfällig
    expect(istUeberfaellig("2027-01-01", "2026-12-12")).toBe(false);
    expect(istUeberfaellig(null, "2026-12-12")).toBe(false);
    expect(freigabeText(null, null)).toBe("nicht freigegeben");
    expect(freigabeText("eva", null)).toBe("freigegeben von eva");
    expect(freigabeText("eva", 1765548000)).toMatch(/^freigegeben von eva am \d\d\.12\.2025$/);
  });
});

describe("Freigabe und Prüfdatum in der Dokumentliste", () => {
  it("zeigt Freigabe, Prüfdatum, geerbte Angaben und die Herkunft", async () => {
    const geerbt: Berichtsdokument = {
      ...BERICHTSDOKUMENT, pfad: "korpus/Personal/Zeugnis.pdf", name: "Zeugnis.pdf",
      freigegeben_von: "eva", freigegeben_am: 1765548000, pruefdatum: "2020-02-01",
      lenkung_von: "korpus/Personal", herkunft: "QM-Handbuch",
    };
    mockeDienst({ "GET api/bericht/dokumente": liste([...DOKUMENTE.dokumente, geerbt]) });
    zeigeListe();
    await screen.findByText("4 von 4 Dokumenten angezeigt");

    const eigen = karte("Mietvertrag_Lager_Halle3.pdf");
    expect(eigen.textContent).toMatch(/Freigabe: freigegeben von eva am \d\d\.12\.2025/);
    expect(eigen.textContent).toContain("Prüfdatum: 30.06.2999");
    expect(eigen.textContent).not.toContain("überfällig");
    expect(eigen.textContent).not.toContain("über Ordner");
    expect(eigen.textContent).not.toContain("eingelesen aus");

    const ohne = karte("Arbeitsvertrag_Reisinger_Lukas.pdf");
    expect(ohne.textContent).toContain("Freigabe: nicht freigegeben");
    expect(ohne.textContent).toContain("Prüfdatum: keines");

    const ueber = karte("Zeugnis.pdf");
    expect(ueber.textContent).toMatch(/freigegeben von eva am \d\d\.12\.2025 \(über Ordner korpus\/Personal\)/);
    expect(ueber.textContent).toContain("Prüfdatum: 01.02.2020");
    expect(within(ueber).getByText("überfällig")).toBeTruthy();
    expect(ueber.textContent).toContain("eingelesen aus QM-Handbuch");
    // Geerbtes lässt sich am Dokument nicht zurücknehmen oder löschen, nur durch Eigenes ersetzen.
    expect(within(ueber).queryByRole("button", { name: "Freigabe zurücknehmen" })).toBeNull();
    expect(within(ueber).queryByRole("button", { name: "Prüfdatum löschen" })).toBeNull();
    expect(within(ueber).getByRole("button", { name: "Freigeben" })).toBeTruthy();
  });

  it("gibt frei, nimmt die Freigabe zurück, setzt und löscht das Prüfdatum", async () => {
    mockeDienst({ "GET api/bericht/dokumente": DOKUMENTE });
    const { lenken } = zeigeListe();
    await screen.findByText("3 von 3 Dokumenten angezeigt");

    const ohne = karte("Arbeitsvertrag_Reisinger_Lukas.pdf");
    expect(within(ohne).queryByRole("button", { name: "Freigabe zurücknehmen" })).toBeNull();
    expect(within(ohne).queryByRole("button", { name: "Prüfdatum löschen" })).toBeNull();
    const setzen = within(ohne).getByRole("button", { name: "Prüfdatum setzen" }) as HTMLButtonElement;
    expect(setzen.disabled).toBe(true); // ohne Datum gibt es nichts zu setzen
    fireEvent.click(within(ohne).getByRole("button", { name: "Freigeben" }));
    await waitFor(() =>
      expect(lenken).toHaveBeenCalledWith("datei", [BERICHTSDOKUMENT.pfad], { freigabe: "erteilen" }),
    );

    await waitFor(() => expect(setzen.disabled).toBe(true));
    fireEvent.change(within(ohne).getByLabelText(`Prüfdatum für ${BERICHTSDOKUMENT.name}`), {
      target: { value: "2027-03-31" },
    });
    await waitFor(() => expect(setzen.disabled).toBe(false));
    fireEvent.click(setzen);
    await waitFor(() =>
      expect(lenken).toHaveBeenCalledWith("datei", [BERICHTSDOKUMENT.pfad], { pruefdatum: "2027-03-31" }),
    );

    const mit = karte("Mietvertrag_Lager_Halle3.pdf");
    const feld = within(mit).getByLabelText("Prüfdatum für Mietvertrag_Lager_Halle3.pdf") as HTMLInputElement;
    expect(feld.value).toBe("2999-06-30"); // vorbelegt mit dem geltenden Datum
    expect(within(mit).queryByRole("button", { name: "Freigeben" })).toBeNull();
    const zurueck = within(mit).getByRole("button", { name: "Freigabe zurücknehmen" }) as HTMLButtonElement;
    await waitFor(() => expect(zurueck.disabled).toBe(false));
    fireEvent.click(zurueck);
    await waitFor(() => expect(lenken).toHaveBeenCalledWith("datei", [MIETVERTRAG], { freigabe: "zuruecknehmen" }));

    const loeschen = within(mit).getByRole("button", { name: "Prüfdatum löschen" }) as HTMLButtonElement;
    await waitFor(() => expect(loeschen.disabled).toBe(false));
    fireEvent.click(loeschen);
    await waitFor(() => expect(lenken).toHaveBeenCalledWith("datei", [MIETVERTRAG], { pruefdatum: "" }));
    expect(lenken).toHaveBeenCalledTimes(4);
  });

  it("schickt die Filter „nicht freigegeben“ und „Prüfung fällig“ an den Dienst", async () => {
    const aufrufe = mockeDienst({ "GET api/bericht/dokumente": DOKUMENTE });
    zeigeListe();
    await screen.findByText("3 von 3 Dokumenten angezeigt");
    const nur = screen.getByLabelText("Nur") as HTMLSelectElement;
    expect(within(nur).getByRole("option", { name: "bestätigt, aber nicht freigegeben" })).toBeTruthy();
    expect(within(nur).getByRole("option", { name: "Prüfung fällig" })).toBeTruthy();

    fireEvent.change(nur, { target: { value: "ohne_freigabe" } });
    await waitFor(() => expect(aufrufe[aufrufe.length - 1].adresse).toContain("nur=ohne_freigabe"));
    fireEvent.change(nur, { target: { value: "pruefung_faellig" } });
    await waitFor(() => expect(aufrufe[aufrufe.length - 1].adresse).toContain("nur=pruefung_faellig"));
  });

  it("zeigt die Fehlermeldung, wenn das Eintragen scheitert", async () => {
    mockeDienst({ "GET api/bericht/dokumente": DOKUMENTE });
    const { lenken } = zeigeListe();
    lenken.mockResolvedValueOnce("Diese Datei steht nicht im Index: x.pdf");
    await screen.findByText("3 von 3 Dokumenten angezeigt");
    fireEvent.click(within(karte("Scan_0412.pdf")).getByRole("button", { name: "Freigeben" }));
    expect((await screen.findByRole("alert")).textContent).toBe("Diese Datei steht nicht im Index: x.pdf");
  });
});

describe("Freigabe und Prüfdatum im Bericht", () => {
  const posts = (aufrufe: { adresse: string; methode: string; koerper: unknown }[]) =>
    aufrufe.filter((a) => a.methode === "POST");

  function gruppe(name: string) {
    return screen.findByRole("group", { name: `Freigabe und Prüfdatum für ${name}` });
  }

  /** Zeile eines Ordners in der Ordnertabelle */
  async function zeile(pfad: string) {
    return (await screen.findByLabelText(`Prüfdatum für Ordner ${pfad}`)).closest("tr")!;
  }

  /** Wartet, bis die Knöpfe nach einer Aktion wieder frei sind. */
  async function frei(knopf: HTMLElement) {
    await waitFor(() => expect((knopf as HTMLButtonElement).disabled).toBe(false));
  }

  it("zeigt die vier Kennzahlen im Überblick", async () => {
    mockeDienst(BERICHTSANTWORTEN);
    render(<Bericht quellordner={STAND.ordner} />);
    const ueberblick = await screen.findByRole("region", { name: "Überblick" });
    const zahl = (name: string) => within(ueberblick).getByText(name).parentElement!;
    expect(zahl("freigegeben").textContent).toBe("freigegeben7");
    expect(zahl("bestätigt, aber nicht freigegeben").textContent).toContain("1");
    expect(zahl("bestätigt, aber nicht freigegeben").className).toContain("achtung");
    expect(zahl("mit Prüfdatum").textContent).toContain("9");
    expect(zahl("Prüfung fällig").textContent).toContain("2");
    expect(zahl("Prüfung fällig").className).toContain("achtung");
  });

  it("zeigt Freigabe und Prüfdatum je Ordner, überfällige markiert", async () => {
    mockeDienst(BERICHTSANTWORTEN);
    render(<Bericht quellordner={STAND.ordner} />);
    const ordner = await screen.findByRole("region", { name: "Ordner" });
    expect(within(ordner).getByRole("columnheader", { name: "Freigabe" })).toBeTruthy();
    expect(within(ordner).getByRole("columnheader", { name: "Prüfdatum" })).toBeTruthy();
    const personal = within(ordner).getByRole("button", { name: "korpus/Personal" }).closest("tr")!;
    expect(personal.textContent).toMatch(/freigegeben von eva am \d\d\.12\.2025/);
    expect(personal.textContent).toContain("01.02.2020");
    expect(within(personal).getByText("überfällig")).toBeTruthy();
    const wurzel = within(ordner).getByRole("button", { name: "korpus" }).closest("tr")!;
    expect(wurzel.textContent).toContain("nicht freigegeben");
    expect(within(wurzel).queryByText("überfällig")).toBeNull();
  });

  it("schickt für ein Dokument den richtigen Körper an POST /api/lenkung und lädt neu", async () => {
    const aufrufe = mockeDienst({ ...BERICHTSANTWORTEN, "POST api/lenkung": { geschrieben: 1 } });
    render(<Bericht quellordner={STAND.ordner} />);
    const offen = await gruppe(BERICHTSDOKUMENT.name);
    const vorher = aufrufe.filter((a) => a.adresse === "api/bericht").length;
    const vorherDokumente = aufrufe.filter((a) => a.adresse.startsWith("api/bericht/dokumente")).length;

    fireEvent.click(within(offen).getByRole("button", { name: "Freigeben" }));
    await waitFor(() => expect(posts(aufrufe)).toHaveLength(1));
    expect(posts(aufrufe)[0]).toEqual({
      adresse: "api/lenkung", methode: "POST",
      koerper: { ziel: "datei", pfade: [BERICHTSDOKUMENT.pfad], freigabe: "erteilen", anmerkung: "" },
    });
    await waitFor(() => {
      expect(aufrufe.filter((a) => a.adresse === "api/bericht").length).toBeGreaterThan(vorher);
      expect(aufrufe.filter((a) => a.adresse.startsWith("api/bericht/dokumente")).length).toBeGreaterThan(
        vorherDokumente,
      );
    });

    const setzen = within(offen).getByRole("button", { name: "Prüfdatum setzen" });
    fireEvent.change(within(offen).getByLabelText(`Prüfdatum für ${BERICHTSDOKUMENT.name}`), {
      target: { value: "2020-01-15" },
    });
    await frei(setzen);
    fireEvent.click(setzen);
    await waitFor(() => expect(posts(aufrufe)).toHaveLength(2));
    expect(posts(aufrufe)[1].koerper).toEqual({
      ziel: "datei", pfade: [BERICHTSDOKUMENT.pfad], pruefdatum: "2020-01-15", anmerkung: "",
    });

    const mit = await gruppe("Mietvertrag_Lager_Halle3.pdf");
    const zurueck = within(mit).getByRole("button", { name: "Freigabe zurücknehmen" });
    await frei(zurueck);
    fireEvent.click(zurueck);
    await waitFor(() => expect(posts(aufrufe)).toHaveLength(3));
    expect(posts(aufrufe)[2].koerper).toEqual({
      ziel: "datei", pfade: [MIETVERTRAG], freigabe: "zuruecknehmen", anmerkung: "",
    });

    const loeschen = within(mit).getByRole("button", { name: "Prüfdatum löschen" });
    await frei(loeschen);
    fireEvent.click(loeschen);
    await waitFor(() => expect(posts(aufrufe)).toHaveLength(4));
    expect(posts(aufrufe)[3].koerper).toEqual({ ziel: "datei", pfade: [MIETVERTRAG], pruefdatum: "", anmerkung: "" });
  });

  it("schickt dieselben Aktionen für einen Ordner mit ziel „ordner“", async () => {
    const aufrufe = mockeDienst({ ...BERICHTSANTWORTEN, "POST api/lenkung": { geschrieben: 1 } });
    render(<Bericht quellordner={STAND.ordner} />);
    const wurzel = await zeile("korpus");
    fireEvent.click(within(wurzel).getByRole("button", { name: "Freigeben" }));
    await waitFor(() => expect(posts(aufrufe)).toHaveLength(1));
    expect(posts(aufrufe)[0].koerper).toEqual({ ziel: "ordner", pfade: ["korpus"], freigabe: "erteilen", anmerkung: "" });

    const setzen = within(wurzel).getByRole("button", { name: "Prüfdatum setzen" });
    fireEvent.change(within(wurzel).getByLabelText("Prüfdatum für Ordner korpus"), { target: { value: "2027-06-30" } });
    await frei(setzen);
    fireEvent.click(setzen);
    await waitFor(() => expect(posts(aufrufe)).toHaveLength(2));
    expect(posts(aufrufe)[1].koerper).toEqual({
      ziel: "ordner", pfade: ["korpus"], pruefdatum: "2027-06-30", anmerkung: "",
    });

    const personal = await zeile("korpus/Personal");
    const zurueck = within(personal).getByRole("button", { name: "Freigabe zurücknehmen" });
    await frei(zurueck);
    fireEvent.click(zurueck);
    await waitFor(() => expect(posts(aufrufe)).toHaveLength(3));
    expect(posts(aufrufe)[2].koerper).toEqual({
      ziel: "ordner", pfade: ["korpus/Personal"], freigabe: "zuruecknehmen", anmerkung: "",
    });

    const loeschen = within(personal).getByRole("button", { name: "Prüfdatum löschen" });
    await frei(loeschen);
    fireEvent.click(loeschen);
    await waitFor(() => expect(posts(aufrufe)).toHaveLength(4));
    expect(posts(aufrufe)[3].koerper).toEqual({
      ziel: "ordner", pfade: ["korpus/Personal"], pruefdatum: "", anmerkung: "",
    });
  });

  it("zeigt die Fehlermeldung des Dienstes", async () => {
    mockeDienst({
      ...BERICHTSANTWORTEN,
      "POST api/lenkung": new Response(JSON.stringify({ fehler: "Diesen Ordner gibt es nicht im Index: korpus" }), {
        status: 400,
      }),
    });
    render(<Bericht quellordner={STAND.ordner} />);
    fireEvent.click(within(await zeile("korpus")).getByRole("button", { name: "Freigeben" }));
    expect(await screen.findByText("Diesen Ordner gibt es nicht im Index: korpus")).toBeTruthy();
  });

  it("sagt es, wenn der Dienst nichts geschrieben hat", async () => {
    mockeDienst({ ...BERICHTSANTWORTEN, "POST api/lenkung": { geschrieben: 0 } });
    render(<Bericht quellordner={STAND.ordner} />);
    fireEvent.click(
      within(await zeile("korpus/Personal")).getByRole("button", { name: "Freigabe zurücknehmen" }),
    );
    expect(await screen.findByText(/Es wurde nichts geändert/)).toBeTruthy();
  });
});

describe("Verlauf von Freigabe und Prüfdatum", () => {
  function klappeAuf() {
    const details = screen.getByText("Verlauf der Einstufungen").closest("details")!;
    details.open = true;
    fireEvent(details, new Event("toggle"));
  }

  it("zeigt die Einträge aus /api/lenkung/verlauf in einem eigenen Abschnitt", async () => {
    const aufrufe = mockeDienst({
      "GET api/einstufung/verlauf": VERLAUF, "GET api/lenkung/verlauf": LENKUNGSVERLAUF,
    });
    render(<Einstufungsverlauf ordner="" stand={0} stufen={KLASSIFIZIERUNG.stufen} />);
    klappeAuf();
    expect(await screen.findByRole("heading", { name: "Freigabe und Prüfdatum" })).toBeTruthy();
    expect(aufrufe.map((a) => a.adresse).sort()).toEqual(["api/einstufung/verlauf", "api/lenkung/verlauf"]);
    const tabelle = screen.getByRole("table", { name: "Verlauf von Freigabe und Prüfdatum" });
    const datei = within(tabelle).getByText(MIETVERTRAG).closest("tr")!;
    expect(datei.textContent).toMatch(/freigegeben von eva am \d\d\.12\.2025/);
    expect(datei.textContent).toContain("30.06.2999");
    expect(datei.textContent).not.toContain("eingelesen aus");
    const ordner = within(tabelle).getByText("archiv/Alt").closest("tr")!;
    expect(ordner.textContent).toContain("Ordner");
    expect(ordner.textContent).toContain("nicht freigegeben");
    expect(ordner.textContent).toContain("01.02.2020");
    expect(ordner.textContent).toContain("anna (eingelesen aus QM-Handbuch)");
    expect(ordner.textContent).toContain("aus der Liste");
  });

  it("nennt beim Einstufungsverlauf die Herkunft nur, wenn sie nicht docnode ist", async () => {
    mockeDienst({
      "GET api/einstufung/verlauf": [VERLAUF[0], { ...VERLAUF[1], herkunft: "QM-Handbuch" }],
      "GET api/lenkung/verlauf": [],
    });
    render(<Einstufungsverlauf ordner="" stand={0} stufen={KLASSIFIZIERUNG.stufen} />);
    klappeAuf();
    const eigen = (await screen.findByText("korpus/Personal")).closest("tr")!;
    expect(eigen.textContent).not.toContain("eingelesen aus");
    expect(screen.getByText("archiv/alt.pdf").closest("tr")!.textContent).toContain(
      "anna (eingelesen aus QM-Handbuch)",
    );
    expect(screen.getByText("Noch keine Freigabe und kein Prüfdatum eingetragen.")).toBeTruthy();
  });

  it("zeigt bei gewähltem Quellordner nur dessen Einträge", async () => {
    mockeDienst({ "GET api/einstufung/verlauf": VERLAUF, "GET api/lenkung/verlauf": LENKUNGSVERLAUF });
    render(<Einstufungsverlauf ordner="korpus" stand={0} stufen={KLASSIFIZIERUNG.stufen} />);
    klappeAuf();
    await screen.findByRole("table", { name: "Verlauf von Freigabe und Prüfdatum" });
    expect(screen.queryByText("archiv/Alt")).toBeNull();
  });
});
