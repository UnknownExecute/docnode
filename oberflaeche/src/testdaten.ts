// Beispielantworten nach docs/schnittstelle.md für die Komponententests.

import type { Stand, Suchantwort, Verzeichnisse, Vorschaudaten } from "./typen";

export const STAND: Stand = {
  version: "0.1.0",
  einbetter: "bge-m3",
  modell: { zustand: "bereit", meldung: null },
  ocr_verfuegbar: true,
  index: { dateien: 94, seiten: 212, abschnitte: 388, fehler: 0 },
  arbeit: { zustand: "ruht", ordner: null, datei: null, erledigt: 0, gesamt: 0, meldung: null },
  ordner: [
    {
      kennung: "korpus", pfad: "/home/ich/Dokumente/korpus", vorhanden: true, dateien: 94,
      fehler: 0, letzter_abgleich: 1765548000, ueberwacht: true, wartet: false,
    },
  ],
};

export const SUCHANTWORT: Suchantwort = {
  frage: "Kündigungsfrist Lagerhalle",
  modus: "hybrid",
  dauer_ms: 142,
  hinweis: null,
  treffer: [
    {
      abschnitt_id: 311, pfad: "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf", ordner: "korpus",
      rel_pfad: "Verträge/Mietvertrag_Lager_Halle3.pdf", name: "Mietvertrag_Lager_Halle3.pdf",
      art: "pdf", seite: 2, seiten: 4, seitenwort: "Seite",
      ausschnitt: "… Die Kündigungsfrist beträgt sechs Monate zum Quartalsende …",
      marken: [[6, 21]], quellen: { volltext: 1, vektor: 2 }, groesse: 48213,
      geaendert: 1765548000, textquelle: "text",
    },
    {
      abschnitt_id: 97, pfad: "korpus/Post/Scan_0412.pdf", ordner: "korpus",
      rel_pfad: "Post/Scan_0412.pdf", name: "Scan_0412.pdf", art: "pdf", seite: 1, seiten: 1,
      seitenwort: "Seite", ausschnitt: "Wir beenden das Mietverhältnis für die Halle zum Jahresende.",
      marken: [], quellen: { vektor: 4 }, groesse: 210000, geaendert: 1760000000, textquelle: "ocr",
    },
  ],
};

export const VORSCHAU: Vorschaudaten = {
  pfad: "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf",
  name: "Mietvertrag_Lager_Halle3.pdf",
  art: "pdf",
  seite: 2,
  seiten: 4,
  seitenwort: "Seite",
  text: "§ 7 Vertragsdauer\nDie Kündigungsfrist beträgt sechs Monate zum Quartalsende.\n§ 8 Nebenkosten",
  fundstelle: [18, 76],
  marken: [[22, 37]],
  original: "pdf",
  textquelle: "text",
  groesse: 48213,
  geaendert: 1765548000,
};

export const VERZEICHNISSE: Verzeichnisse = {
  pfad: null,
  eltern: null,
  eintraege: [{ name: "Persönlicher Ordner", pfad: "/home/ich" }],
  start: [{ name: "Persönlicher Ordner", pfad: "/home/ich" }],
};

/** Ersetzt fetch durch feste Antworten je Pfadanfang und merkt sich die Aufrufe. */
export function mockeDienst(antworten: Record<string, unknown>) {
  const aufrufe: { adresse: string; methode: string; koerper: unknown }[] = [];
  const ersatz = async (adresse: RequestInfo | URL, optionen?: RequestInit) => {
    const text = String(adresse);
    const methode = optionen?.method ?? "GET";
    aufrufe.push({
      adresse: text,
      methode,
      koerper: optionen?.body ? JSON.parse(String(optionen.body)) : undefined,
    });
    const schluessel = Object.keys(antworten)
      .filter((k) => `${methode} ${text}`.startsWith(k))
      .sort((a, b) => b.length - a.length)[0];
    if (schluessel === undefined) {
      return new Response(JSON.stringify({ fehler: "Unbekannter Aufruf" }), { status: 404 });
    }
    const daten = antworten[schluessel];
    if (daten === null) return new Response(null, { status: 204 });
    if (daten instanceof Response) return daten.clone();
    return new Response(JSON.stringify(daten), {
      status: 200,
      headers: { "Content-Type": "application/json" },
    });
  };
  globalThis.fetch = ersatz as typeof fetch;
  return aufrufe;
}
