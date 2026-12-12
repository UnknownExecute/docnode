// Beispielantworten nach docs/schnittstelle.md für die Komponententests.

import type {
  Berichtsdokument, Dokumentliste, Duplikatgruppe, Klassifizierung, Lenkungseintrag, Stand, Suchantwort,
  Ueberblick,
  Verlaufseintrag, Verzeichnisse, Vorschaudaten,
} from "./typen";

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

export const KLASSIFIZIERUNG: Klassifizierung = {
  stufen: [
    { kennung: "oeffentlich", name: "öffentlich" },
    { kennung: "intern", name: "intern" },
    { kennung: "vertraulich", name: "vertraulich" },
    { kennung: "streng_vertraulich", name: "streng vertraulich" },
  ],
  standard: "intern",
  regeln: [{ art: "pfad", woerter: ["personal*", "lohn*"], stufe: "streng_vertraulich", ab: 1 }],
  regelstand: "4d2454611b6ca39d",
  arten: [
    { art: "gesundheit", name: "Hinweis auf Gesundheitsdaten", schwere: "besonders" },
    { art: "geburtsdatum", name: "Geburtsdatum", schwere: "hoch" },
  ],
};

export const UEBERBLICK: Ueberblick = {
  erstellt: 1797098933.4,
  bereich: null,
  regelstand: "4d2454611b6ca39d",
  stufen: KLASSIFIZIERUNG.stufen,
  standard: "intern",
  kennzahlen: {
    dokumente: 94, bestaetigt: 3, geerbt: 5, offen: 86, abweichungen: 2, mit_personendaten: 29,
    besondere_kategorien: 1, nicht_lesbar: 4, mit_kennzeichnung: 3,
    schutzbeduerftig_ohne_kennzeichnung: 0, duplikatgruppen: 6, dateien_in_duplikaten: 13,
    ueberzaehlige_bytes: 3 * 1024 * 1024,
    freigegeben: 7, bestaetigt_ohne_freigabe: 1, mit_pruefdatum: 9, pruefung_faellig: 2,
    je_stufe: [
      { kennung: "oeffentlich", name: "öffentlich", vorgeschlagen: 2, bestaetigt: 0 },
      { kennung: "intern", name: "intern", vorgeschlagen: 46, bestaetigt: 1 },
      { kennung: "vertraulich", name: "vertraulich", vorgeschlagen: 38, bestaetigt: 2 },
      { kennung: "streng_vertraulich", name: "streng vertraulich", vorgeschlagen: 8, bestaetigt: 5 },
    ],
    je_art: [{ art: "geburtsdatum", name: "Geburtsdatum", schwere: "hoch", dokumente: 2 }],
  },
  ordner: [
    {
      pfad: "korpus", dokumente: 94, je_stufe: { intern: 46, vertraulich: 38, streng_vertraulich: 8, oeffentlich: 2 },
      vorschlag: "streng_vertraulich", stufe: null, status: "offen", bestaetigt_von: null,
      bestaetigt_am: null, mit_personendaten: 29, offen: 86, abweichungen: 2,
      freigegeben_von: null, freigegeben_am: null, pruefdatum: null, lenkung_von: null,
    },
    {
      pfad: "korpus/Personal", dokumente: 8, je_stufe: { streng_vertraulich: 8 },
      vorschlag: "streng_vertraulich", stufe: "streng_vertraulich", status: "bestaetigt",
      bestaetigt_von: "anna", bestaetigt_am: 1765548000, mit_personendaten: 6, offen: 0, abweichungen: 0,
      freigegeben_von: "eva", freigegeben_am: 1765548000, pruefdatum: "2020-02-01", lenkung_von: null,
    },
  ],
};

export const BERICHTSDOKUMENT: Berichtsdokument = {
  pfad: "korpus/Personal/Arbeitsvertrag_Reisinger_Lukas.pdf",
  name: "Arbeitsvertrag_Reisinger_Lukas.pdf",
  groesse: 48211, geaendert: 1718200000, seiten: 3, fehler: null,
  vorschlag: "streng_vertraulich",
  gruende: ["Pfad enthält „personal“", "Text enthält „Arbeitsvertrag“"],
  stufe: null, status: "offen", bestaetigt_von: null, bestaetigt_am: null, geerbt_von: null,
  abweichung: null, kennzeichnung: null,
  personendaten: [
    { art: "geburtsdatum", name: "Geburtsdatum", schwere: "hoch", anzahl: 1, seiten: [1], beispiel: "14.••.••96" },
  ],
  duplikat: null,
  freigegeben_von: null, freigegeben_am: null, pruefdatum: null, lenkung_von: null, herkunft: null,
};

export const DOKUMENTE: Dokumentliste = {
  gesamt: 3,
  versatz: 0,
  dokumente: [
    BERICHTSDOKUMENT,
    {
      ...BERICHTSDOKUMENT,
      pfad: "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf", name: "Mietvertrag_Lager_Halle3.pdf",
      vorschlag: "vertraulich", gruende: ["Pfad enthält „verträge“"], personendaten: [],
      stufe: "intern", status: "bestaetigt", bestaetigt_von: "anna", bestaetigt_am: 1765548000,
      abweichung: "Der Vorschlag (vertraulich) ist höher als die bestätigte Stufe (intern).",
      kennzeichnung: "vertraulich", duplikat: 1,
      freigegeben_von: "eva", freigegeben_am: 1765548000, pruefdatum: "2999-06-30",
    },
    {
      ...BERICHTSDOKUMENT,
      pfad: "korpus/Post/Scan_0412.pdf", name: "Scan_0412.pdf", vorschlag: "intern",
      gruende: ["Keine Regel trifft zu (Standardstufe)"], personendaten: [],
      fehler: "OCR nötig, aber abgeschaltet",
    },
  ],
};

export const DUPLIKATE: Duplikatgruppe[] = [
  {
    nummer: 1, art: "aehnlich", aehnlichkeit: 0.87, ueberzaehlig: 0,
    dateien: [
      { pfad: "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf", groesse: 48213, geaendert: 1718200000, stufe: "intern", vorschlag: "vertraulich" },
      { pfad: "korpus/Verträge/Entwurf_Mietvertrag.docx", groesse: 30100, geaendert: 1718100000, stufe: null, vorschlag: "vertraulich" },
    ],
  },
  {
    nummer: 2, art: "gleich", aehnlichkeit: 1, ueberzaehlig: 2 * 1024 * 1024,
    dateien: [
      { pfad: "korpus/a.pdf", groesse: 2 * 1024 * 1024, geaendert: 1718200000, stufe: null, vorschlag: "intern" },
      { pfad: "korpus/Kopie/a.pdf", groesse: 2 * 1024 * 1024, geaendert: 1718200000, stufe: null, vorschlag: "intern" },
    ],
  },
];

export const VERLAUF: Verlaufseintrag[] = [
  { ziel: "ordner", pfad: "korpus/Personal", stufe: "streng_vertraulich", von: "anna", am: 1765548000, vorschlag: "streng_vertraulich", anmerkung: "", herkunft: "docnode" },
  { ziel: "datei", pfad: "archiv/alt.pdf", stufe: null, von: "anna", am: 1765540000, vorschlag: "intern", anmerkung: "Irrtum", herkunft: "docnode" },
];

export const LENKUNGSVERLAUF: Lenkungseintrag[] = [
  {
    ziel: "datei", pfad: "korpus/Verträge/Mietvertrag_Lager_Halle3.pdf", freigegeben_von: "eva",
    freigegeben_am: 1765548000, pruefdatum: "2999-06-30", von: "eva", am: 1765548000, herkunft: "docnode",
    anmerkung: "",
  },
  {
    ziel: "ordner", pfad: "archiv/Alt", freigegeben_von: null, freigegeben_am: null, pruefdatum: "2020-02-01",
    von: "anna", am: 1765540000, herkunft: "QM-Handbuch", anmerkung: "aus der Liste",
  },
];

/** Die Antworten, die die Bericht-Ansicht beim Öffnen abruft. */
export const BERICHTSANTWORTEN: Record<string, unknown> = {
  "GET api/bericht": UEBERBLICK,
  "GET api/klassifizierung": KLASSIFIZIERUNG,
  "GET api/bericht/dokumente": DOKUMENTE,
  "GET api/bericht/duplikate": DUPLIKATE,
  "GET api/einstufung/verlauf": VERLAUF,
  "GET api/lenkung/verlauf": LENKUNGSVERLAUF,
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
    // Eine Funktion als Antwort wird bei jedem Aufruf neu gefragt (für Abläufe wie die Anmeldung).
    const roh = antworten[schluessel];
    const daten = typeof roh === "function" ? (roh as () => unknown)() : roh;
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
