import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { Dokumentliste } from "./Dokumentliste";
import { BERICHTSDOKUMENT, KLASSIFIZIERUNG, mockeDienst } from "./testdaten";
import type { Berichtsdokument } from "./typen";

afterEach(cleanup);

const A: Berichtsdokument = {
  ...BERICHTSDOKUMENT, pfad: "korpus/A.pdf", name: "A.pdf", status: "offen", stufe: null, vorschlag: "vertraulich",
  freigegeben_von: null, freigegeben_am: null, lenkung_von: null,
};
const B: Berichtsdokument = { ...A, pfad: "korpus/B.pdf", name: "B.pdf", vorschlag: null };
const C: Berichtsdokument = {
  ...A, pfad: "korpus/C.pdf", name: "C.pdf", status: "bestaetigt", stufe: "intern", freigegeben_von: "eva",
  freigegeben_am: 1765548000,
};

function zeige(antwort: (string | null)[] = []) {
  mockeDienst({ "GET api/bericht/dokumente": { gesamt: 3, versatz: 0, dokumente: [A, B, C] } });
  const einstufen = vi.fn(async () => antwort.shift() ?? null);
  const lenken = vi.fn(async () => null as string | null);
  render(
    <Dokumentliste
      stufen={KLASSIFIZIERUNG.stufen}
      arten={KLASSIFIZIERUNG.arten}
      ordner=""
      pfad={null}
      setzePfad={() => {}}
      stand={0}
      einstufen={einstufen}
      lenken={lenken}
      zeigeVorschau={() => {}}
    />,
  );
  return { einstufen, lenken };
}

const haken = (name: string) => screen.getByRole("checkbox", { name: `${name} auswählen` });
const leiste = () => within(screen.getByRole("group", { name: "Auswahl" }));

describe("Mehrere Dokumente auf einmal", () => {
  it("zeigt die Leiste erst mit einer Auswahl und bestätigt eine Stufe nur nach Rückfrage", async () => {
    const { einstufen } = zeige();
    await waitFor(() => haken("A.pdf"));
    expect(screen.queryByRole("group", { name: "Auswahl" })).toBeNull();

    fireEvent.click(haken("A.pdf"));
    fireEvent.click(haken("C.pdf"));
    expect(leiste().getByText("2 Dokumente ausgewählt")).toBeTruthy();

    fireEvent.change(leiste().getByLabelText("Stufe für die Auswahl"), { target: { value: "streng_vertraulich" } });
    fireEvent.click(leiste().getByRole("button", { name: "Stufe bestätigen" }));
    expect(einstufen).not.toHaveBeenCalled();
    fireEvent.click(leiste().getByRole("button", { name: "Ja, 2 bestätigen" }));
    expect(einstufen).toHaveBeenCalledWith("datei", ["korpus/A.pdf", "korpus/C.pdf"], "streng_vertraulich");
    // nach Erfolg ist die Auswahl erledigt
    await waitFor(() => expect(screen.queryByRole("group", { name: "Auswahl" })).toBeNull());
  });

  it("übernimmt Vorschläge nur, wo es einen gibt, und gibt nur frei, was noch nicht freigegeben ist", async () => {
    const { einstufen, lenken } = zeige();
    await waitFor(() => haken("A.pdf"));
    fireEvent.click(screen.getByRole("button", { name: "Alle angezeigten auswählen" }));
    expect(leiste().getByText("3 Dokumente ausgewählt")).toBeTruthy();

    fireEvent.click(leiste().getByRole("button", { name: "Vorschläge übernehmen" }));
    expect(leiste().getByRole("alertdialog").textContent).toContain("1 der ausgewählten haben keinen Vorschlag");
    fireEvent.click(leiste().getByRole("button", { name: "Abbrechen" }));
    expect(einstufen).not.toHaveBeenCalled();

    fireEvent.click(leiste().getByRole("button", { name: "Freigeben" }));
    fireEvent.click(leiste().getByRole("button", { name: "Ja, 2 freigeben" }));
    expect(lenken).toHaveBeenCalledWith("datei", ["korpus/A.pdf", "korpus/B.pdf"], { freigabe: "erteilen" });
  });

  it("setzt ein Prüfdatum für die Auswahl und behält sie nach einem Fehler", async () => {
    const { einstufen, lenken } = zeige(["Das geht nicht."]);
    await waitFor(() => haken("B.pdf"));
    fireEvent.click(haken("B.pdf"));
    fireEvent.change(leiste().getByLabelText("Prüfdatum für die Auswahl"), { target: { value: "2027-12-31" } });
    fireEvent.click(leiste().getByRole("button", { name: "Prüfdatum setzen" }));
    expect(leiste().getByRole("alertdialog").textContent).toContain("31.12.2027");
    fireEvent.click(leiste().getByRole("button", { name: "Ja, für 1 setzen" }));
    expect(lenken).toHaveBeenCalledWith("datei", ["korpus/B.pdf"], { pruefdatum: "2027-12-31" });

    await waitFor(() => haken("B.pdf"));
    fireEvent.click(haken("B.pdf"));
    fireEvent.click(leiste().getByRole("button", { name: "Stufe bestätigen" }));
    fireEvent.click(leiste().getByRole("button", { name: "Ja, 1 bestätigen" }));
    await waitFor(() => expect(einstufen).toHaveBeenCalled());
    await waitFor(() => expect(screen.getByRole("alert").textContent).toContain("Das geht nicht."));
    expect(leiste().getByText("1 Dokument ausgewählt")).toBeTruthy();
  });
});
