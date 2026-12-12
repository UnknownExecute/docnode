import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { Ordnerlade } from "./Ordnerlade";
import { mockeDienst, STAND } from "./testdaten";

afterEach(cleanup);

function zeige(stand = STAND) {
  const aktualisiere = vi.fn();
  render(
    <Ordnerlade
      stand={stand}
      wahlOffen={false}
      setzeWahlOffen={() => {}}
      schliessen={() => {}}
      aktualisiere={aktualisiere}
    />,
  );
  return aktualisiere;
}

describe("Ordnerlade", () => {
  it("entfernt einen Ordner erst nach Rückfrage", async () => {
    const aufrufe = mockeDienst({ "DELETE api/ordner/korpus": null });
    const aktualisiere = zeige();
    fireEvent.click(screen.getByRole("button", { name: "Entfernen" }));
    expect(aufrufe).toHaveLength(0);
    fireEvent.click(screen.getByRole("button", { name: "Ja, entfernen" }));
    await waitFor(() => expect(aktualisiere).toHaveBeenCalled());
    expect(aufrufe[0]).toMatchObject({ adresse: "api/ordner/korpus", methode: "DELETE" });
  });

  it("stößt den Abgleich an und zeigt Fehlermeldungen des Dienstes", async () => {
    const aufrufe = mockeDienst({
      "POST api/ordner/korpus/abgleich": new Response(
        JSON.stringify({ fehler: "Der Ordner ist nicht erreichbar." }),
        { status: 400 },
      ),
    });
    zeige();
    fireEvent.click(screen.getByRole("button", { name: "Jetzt abgleichen" }));
    expect(await screen.findByText("Der Ordner ist nicht erreichbar.")).toBeTruthy();
    expect(aufrufe[0].methode).toBe("POST");
  });

  it("nennt Modellzustand, fehlende Texterkennung und die Fehlerliste", async () => {
    mockeDienst({
      "GET api/fehler": [{ pfad: "korpus/Post/kaputt.pdf", fehler: "Text: PdfReadError" }],
    });
    zeige({
      ...STAND,
      ocr_verfuegbar: false,
      modell: { zustand: "fehlt", meldung: "Einmalig `docnode modell-laden` ausführen." },
      index: { ...STAND.index, fehler: 1 },
    });
    expect(screen.getByText(/Das Modell für die Bedeutungssuche fehlt/)).toBeTruthy();
    expect(screen.getByText(/Texterkennung \(Tesseract\) ist nicht eingerichtet/)).toBeTruthy();
    const aufklapper = screen.getByText("1 Datei konnte nicht gelesen werden");
    const details = aufklapper.closest("details")!;
    details.open = true;
    fireEvent(details, new Event("toggle"));
    expect(await screen.findByText("korpus/Post/kaputt.pdf")).toBeTruthy();
  });
});
