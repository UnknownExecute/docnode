import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { Duplikatliste } from "./Duplikatliste";
import { Einstufungsverlauf } from "./Einstufungsverlauf";
import { DUPLIKATE, KLASSIFIZIERUNG, LENKUNGSVERLAUF, mockeDienst, VERLAUF } from "./testdaten";

afterEach(cleanup);

describe("Duplikatliste", () => {
  it("zeigt Art, Übereinstimmung, mehrfach belegten Platz und die Dateien", async () => {
    const aufrufe = mockeDienst({ "GET api/bericht/duplikate": DUPLIKATE });
    render(<Duplikatliste ordner="korpus" stand={0} stufen={KLASSIFIZIERUNG.stufen} />);
    const erste = (await screen.findByText("Gruppe 1")).closest("li")!;
    expect(aufrufe[0].adresse).toBe("api/bericht/duplikate?ordner=korpus");
    expect(erste.textContent).toContain("ähnlicher Text");
    expect(erste.textContent).toContain("87 % Übereinstimmung");
    expect(erste.textContent).not.toContain("mehrfach belegt");
    expect(erste.textContent).toContain("korpus/Verträge/Entwurf_Mietvertrag.docx");
    expect(erste.textContent).toContain("bestätigt: intern");
    expect(erste.textContent).toContain("Vorschlag: vertraulich");
    const zweite = screen.getByText("Gruppe 2").closest("li")!;
    expect(zweite.textContent).toContain("gleiche Datei");
    expect(zweite.textContent).toContain("100 % Übereinstimmung");
    expect(zweite.textContent).toContain("2 MB mehrfach belegt");
  });

  it("sagt, wenn es keine Duplikate gibt", async () => {
    mockeDienst({ "GET api/bericht/duplikate": [] });
    render(<Duplikatliste ordner="" stand={0} stufen={KLASSIFIZIERUNG.stufen} />);
    expect(await screen.findByText("Keine Duplikate gefunden.")).toBeTruthy();
  });
});

describe("Einstufungsverlauf", () => {
  function klappeAuf() {
    const details = screen.getByText("Verlauf der Einstufungen").closest("details")!;
    details.open = true;
    fireEvent(details, new Event("toggle"));
  }

  it("lädt erst beim Aufklappen und zeigt Entscheidung und Rücknahme", async () => {
    const aufrufe = mockeDienst({ "GET api/einstufung/verlauf": VERLAUF, "GET api/lenkung/verlauf": LENKUNGSVERLAUF });
    render(<Einstufungsverlauf ordner="" stand={0} stufen={KLASSIFIZIERUNG.stufen} />);
    expect(aufrufe).toHaveLength(0);
    klappeAuf();
    const zeile = (await screen.findByText("korpus/Personal")).closest("tr")!;
    expect(zeile.textContent).toContain("anna");
    expect(zeile.textContent).toContain("Ordner");
    expect(zeile.textContent).toContain("streng vertraulich");
    const zurueck = screen.getByText("archiv/alt.pdf").closest("tr")!;
    expect(zurueck.textContent).toContain("zurückgenommen");
    expect(zurueck.textContent).toContain("Irrtum");
  });

  it("zeigt bei gewähltem Quellordner nur dessen Einträge", async () => {
    mockeDienst({ "GET api/einstufung/verlauf": VERLAUF, "GET api/lenkung/verlauf": LENKUNGSVERLAUF });
    render(<Einstufungsverlauf ordner="korpus" stand={0} stufen={KLASSIFIZIERUNG.stufen} />);
    klappeAuf();
    await screen.findByText("korpus/Personal");
    expect(screen.queryByText("archiv/alt.pdf")).toBeNull();
  });
});
