import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { Stufenbearbeitung } from "./Stufenbearbeitung";
import { KLASSIFIZIERUNG, mockeDienst } from "./testdaten";

afterEach(cleanup);

function zeige() {
  const gespeichert = vi.fn();
  render(<Stufenbearbeitung klassifizierung={KLASSIFIZIERUNG} gespeichert={gespeichert} />);
  return gespeichert;
}

const speichern = () => screen.getByRole("button", { name: "Stufen speichern" }) as HTMLButtonElement;

describe("Stufenbearbeitung", () => {
  it("benennt um, fügt an, ordnet um und schickt die Regeln unverändert mit", async () => {
    const aufrufe = mockeDienst({ "PUT api/klassifizierung": KLASSIFIZIERUNG });
    const gespeichert = zeige();
    expect(speichern().disabled).toBe(true);

    fireEvent.change(screen.getByLabelText("Name der Stufe 3"), { target: { value: "geheim" } });
    fireEvent.click(screen.getByRole("button", { name: "Stufe anfügen" }));
    expect(speichern().disabled).toBe(true); // die neue Stufe hat noch keinen Namen
    fireEvent.change(screen.getByLabelText("Name der Stufe 5"), { target: { value: "Vorstand" } });
    fireEvent.click(screen.getByRole("button", { name: "öffentlich nach unten" }));
    fireEvent.click(speichern());

    await waitFor(() => expect(gespeichert).toHaveBeenCalled());
    expect(aufrufe[0]).toMatchObject({ adresse: "api/klassifizierung", methode: "PUT" });
    const koerper = aufrufe[0].koerper as { stufen: unknown[]; standard: string; regeln: unknown[] };
    expect(koerper.stufen).toEqual([
      { kennung: "intern", name: "intern" },
      { kennung: "oeffentlich", name: "öffentlich" },
      { kennung: "vertraulich", name: "geheim" },
      { kennung: "streng_vertraulich", name: "streng vertraulich" },
      { name: "Vorstand" },
    ]);
    expect(koerper.standard).toBe("intern");
    expect(koerper.regeln).toEqual(KLASSIFIZIERUNG.regeln);
  });

  it("wählt die Standardstufe und entfernt eine Stufe", async () => {
    const aufrufe = mockeDienst({ "PUT api/klassifizierung": KLASSIFIZIERUNG });
    zeige();
    const wahl = screen.getAllByRole("radio", { name: "Standard" }) as HTMLInputElement[];
    expect(wahl.map((w) => w.checked)).toEqual([false, true, false, false]);
    // Die Standardstufe lässt sich nicht entfernen
    expect((screen.getByRole("button", { name: "intern entfernen" }) as HTMLButtonElement).disabled).toBe(true);
    // Eine Stufe, auf die eine Regel verweist, auch nicht
    const gesperrt = screen.getByRole("button", { name: "streng vertraulich entfernen" }) as HTMLButtonElement;
    expect(gesperrt.disabled).toBe(true);
    expect(gesperrt.title).toBe("Eine Regel verweist auf diese Stufe");
    fireEvent.click(wahl[2]);
    fireEvent.click(screen.getByRole("button", { name: "öffentlich entfernen" }));
    fireEvent.click(speichern());
    await waitFor(() => expect(aufrufe).toHaveLength(1));
    expect(aufrufe[0].koerper).toMatchObject({
      standard: "vertraulich",
      stufen: [{ kennung: "intern" }, { kennung: "vertraulich" }, { kennung: "streng_vertraulich" }],
    });
  });

  it("zeigt die Fehlermeldung des Dienstes und behält den Entwurf", async () => {
    mockeDienst({
      "PUT api/klassifizierung": new Response(
        JSON.stringify({ fehler: "Die Stufe „öffentlich“ ist noch vergeben." }),
        { status: 400 },
      ),
    });
    const gespeichert = zeige();
    fireEvent.click(screen.getByRole("button", { name: "öffentlich entfernen" }));
    fireEvent.click(speichern());
    expect(await screen.findByText("Die Stufe „öffentlich“ ist noch vergeben.")).toBeTruthy();
    expect(gespeichert).not.toHaveBeenCalled();
    expect(screen.queryByDisplayValue("öffentlich")).toBeNull();
    fireEvent.click(screen.getByRole("button", { name: "Änderungen verwerfen" }));
    expect(screen.getByDisplayValue("öffentlich")).toBeTruthy();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("zeigt die Regeln nur zum Lesen mit dem Befehl zum Ändern", () => {
    zeige();
    expect(screen.getByText("docnode klassifizierung --laden DATEI")).toBeTruthy();
    const regel = screen.getByText("personal*, lohn*").closest("li")!;
    expect(regel.textContent).toContain("Pfad enthält");
    expect(regel.textContent).toContain("streng vertraulich");
    expect(regel.querySelector("input, button, select")).toBeNull();
  });
});
