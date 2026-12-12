import { describe, expect, it } from "vitest";
import {
  formatiereDatum, formatiereGroesse, mehrzahl, ordnerAnzeige, ordnerZustand, relativeZeit,
  formatiereZeitpunkt, prozent, seitenangabe, statusName, statusText, stufenName, verschiebe,
  verteilung, zerlege,
} from "./hilfen";
import type { Quellordner, Stand } from "./typen";

describe("zerlege", () => {
  it("liefert ohne Bereiche ein einziges Stück", () => {
    expect(zerlege("Hallo Welt", null, [])).toEqual([
      { text: "Hallo Welt", inFundstelle: false, marke: false },
    ]);
  });

  it("teilt an Marken und setzt den Text lückenlos wieder zusammen", () => {
    const text = "Die Kündigungsfrist beträgt sechs Monate.";
    const stuecke = zerlege(text, null, [[4, 19]]);
    expect(stuecke.map((s) => s.text).join("")).toBe(text);
    expect(stuecke.filter((s) => s.marke).map((s) => s.text)).toEqual(["Kündigungsfrist"]);
  });

  it("verbindet Fundstelle und Marken, auch wenn sie sich überschneiden", () => {
    const stuecke = zerlege("abcdefghij", [2, 6], [[4, 8]]);
    expect(stuecke).toEqual([
      { text: "ab", inFundstelle: false, marke: false },
      { text: "cd", inFundstelle: true, marke: false },
      { text: "ef", inFundstelle: true, marke: true },
      { text: "gh", inFundstelle: false, marke: true },
      { text: "ij", inFundstelle: false, marke: false },
    ]);
  });

  it("beschneidet Bereiche außerhalb des Textes und verwirft leere", () => {
    const stuecke = zerlege("abc", [-5, 99], [[2, 2], [5, 9], [1, 50]]);
    expect(stuecke).toEqual([
      { text: "a", inFundstelle: true, marke: false },
      { text: "bc", inFundstelle: true, marke: true },
    ]);
  });

  it("kommt mit leerem Text zurecht", () => {
    expect(zerlege("", [0, 3], [[0, 1]])).toEqual([]);
  });
});

describe("Formatierung", () => {
  it("formatiert Größen deutsch", () => {
    expect(formatiereGroesse(512)).toBe("512 Byte");
    expect(formatiereGroesse(48213)).toBe("47 KB");
    expect(formatiereGroesse(1.5 * 1024 * 1024)).toBe("1,5 MB");
    expect(formatiereGroesse(3 * 1024 ** 3)).toBe("3 GB");
    expect(formatiereGroesse(-1)).toBe("");
  });

  it("formatiert das Datum als Tag.Monat.Jahr", () => {
    const zeit = new Date(2026, 11, 5, 10, 0).getTime() / 1000;
    expect(formatiereDatum(zeit)).toBe("05.12.2026");
    expect(formatiereDatum(null)).toBe("");
  });

  it("gibt relative Zeiten an", () => {
    const jetzt = 1_000_000_000_000;
    const vor = (sekunden: number) => jetzt / 1000 - sekunden;
    expect(relativeZeit(null, jetzt)).toBe("noch nie");
    expect(relativeZeit(vor(10), jetzt)).toBe("gerade eben");
    expect(relativeZeit(vor(60), jetzt)).toBe("vor 1 Minute");
    expect(relativeZeit(vor(120), jetzt)).toBe("vor 2 Minuten");
    expect(relativeZeit(vor(3 * 3600), jetzt)).toBe("vor 3 Stunden");
    expect(relativeZeit(vor(2 * 86400), jetzt)).toBe("vor 2 Tagen");
  });

  it("zeigt den Ordnerteil eines Indexpfads", () => {
    expect(ordnerAnzeige("korpus/Verträge/Miete.pdf")).toBe("korpus › Verträge");
    expect(ordnerAnzeige("korpus/notiz.txt")).toBe("korpus");
  });

  it("nennt die Seite nur mit Seitenwort", () => {
    expect(seitenangabe("Seite", 2)).toBe("Seite 2");
    expect(seitenangabe("Folie", 2, 9)).toBe("Folie 2 von 9");
    expect(seitenangabe(null, 1, 1)).toBe("");
  });

  it("bildet Ein- und Mehrzahl", () => {
    expect(mehrzahl(1, "Datei", "Dateien")).toBe("1 Datei");
    expect(mehrzahl(1234, "Datei", "Dateien")).toBe("1.234 Dateien");
  });
});

const ordner: Quellordner = {
  kennung: "korpus", pfad: "/daten/korpus", vorhanden: true, dateien: 94, fehler: 0,
  letzter_abgleich: 1, ueberwacht: true, wartet: false,
};

function stand(teil: Partial<Stand> = {}): Stand {
  return {
    version: "0.1.0", einbetter: "bge-m3", modell: { zustand: "bereit", meldung: null },
    ocr_verfuegbar: true, index: { dateien: 94, seiten: 212, abschnitte: 388, fehler: 0 },
    arbeit: { zustand: "ruht", ordner: null, datei: null, erledigt: 0, gesamt: 0, meldung: null },
    ordner: [ordner], ...teil,
  };
}

describe("Statustexte", () => {
  it("beschreibt den Stand für den Knopf in der Kopfzeile", () => {
    expect(statusText(null)).toBe("Verbinde …");
    expect(statusText(stand())).toBe("94 Dateien · aktuell");
    expect(statusText(stand({ ordner: [] }))).toBe("Kein Ordner gewählt");
    expect(statusText(stand({
      arbeit: { zustand: "indexiert", ordner: "korpus", datei: "a.pdf", erledigt: 12, gesamt: 94, meldung: null },
    }))).toBe("Indexiert 12 von 94");
    expect(statusText(stand({
      arbeit: { zustand: "prueft", ordner: "korpus", datei: null, erledigt: 0, gesamt: 0, meldung: null },
    }))).toBe("Prüft auf Änderungen …");
    expect(statusText(stand({ ordner: [{ ...ordner, wartet: true }] }))).toBe("94 Dateien · Abgleich steht an");
  });

  it("beschreibt den Zustand eines Ordners", () => {
    expect(ordnerZustand(ordner)).toBe("wird überwacht");
    expect(ordnerZustand({ ...ordner, ueberwacht: false })).toBe("nur regelmäßiger Abgleich");
    expect(ordnerZustand({ ...ordner, wartet: true })).toBe("Abgleich steht an");
    expect(ordnerZustand({ ...ordner, vorhanden: false })).toBe("nicht erreichbar");
  });
});

describe("Hilfen für den Bericht", () => {
  const stufen = [
    { kennung: "intern", name: "intern" },
    { kennung: "streng_vertraulich", name: "streng vertraulich" },
  ];

  it("nennt Stufen beim Namen und lässt Unbekanntes lesbar", () => {
    expect(stufenName(stufen, "streng_vertraulich")).toBe("streng vertraulich");
    expect(stufenName(stufen, "geloescht")).toBe("geloescht");
    expect(stufenName(stufen, null)).toBe("–");
  });

  it("schreibt die Verteilung mit der höchsten Stufe zuerst", () => {
    expect(verteilung(stufen, { intern: 2, streng_vertraulich: 8, alt: 1 })).toBe(
      "8 streng vertraulich · 2 intern · 1 alt",
    );
    expect(verteilung(stufen, {})).toBe("");
  });

  it("formatiert Zeitpunkt, Prozent und Status", () => {
    const zeit = new Date(2026, 11, 12, 14, 5).getTime() / 1000;
    expect(formatiereZeitpunkt(zeit)).toBe("12.12.2026, 14:05");
    expect(formatiereZeitpunkt(null)).toBe("");
    expect(prozent(0.866)).toBe("87 %");
    expect(statusName("geerbt")).toBe("über Ordner bestätigt");
  });

  it("verschiebt Einträge und lässt die Liste an den Rändern gleich", () => {
    const liste = ["a", "b", "c"];
    expect(verschiebe(liste, 0, 1)).toEqual(["b", "a", "c"]);
    expect(verschiebe(liste, 2, -1)).toEqual(["a", "c", "b"]);
    expect(verschiebe(liste, 0, -1)).toBe(liste);
    expect(verschiebe(liste, 2, 1)).toBe(liste);
  });
});
