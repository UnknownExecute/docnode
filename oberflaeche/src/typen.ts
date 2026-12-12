// Datentypen der HTTP-Schnittstelle, siehe docs/schnittstelle.md.

export type Bereich = [number, number];
export type Modus = "hybrid" | "volltext" | "vektor";

export interface Modellstand {
  zustand: "bereit" | "laedt" | "fehlt" | "aus";
  meldung: string | null;
}

export interface Arbeit {
  zustand: "ruht" | "prueft" | "indexiert";
  ordner: string | null;
  datei: string | null;
  erledigt: number;
  gesamt: number;
  meldung: string | null;
}

export interface Quellordner {
  kennung: string;
  pfad: string;
  vorhanden: boolean;
  dateien: number;
  fehler: number;
  letzter_abgleich: number | null;
  ueberwacht: boolean;
  wartet: boolean;
}

export interface Assistentstand {
  // "claude": Frage und Fundstellen der freigegebenen Stufen gehen an Anthropic.
  ort: "aus" | "lokal" | "claude";
  modell: string | null;
  cloud_stufen: string[];
}

export interface Antwortquelle {
  nummer: number;
  pfad: string;
  name: string;
  seite: number;
  seitenwort: string | null;
  abschnitt_id: number;
  auszug: string;
}

export interface Assistentantwort {
  frage: string;
  antwort: string;
  gefunden: boolean;
  belegt: boolean;
  quellen: Antwortquelle[];
  ort: "lokal" | "claude";
  modell: string;
  gelesen: number;
  zurueckgehalten: number;
  hinweise: string[];
  dauer_ms: number;
}

export interface Stand {
  version: string;
  einbetter: string;
  modell: Modellstand;
  ocr_verfuegbar: boolean;
  index: { dateien: number; seiten: number; abschnitte: number; fehler: number };
  arbeit: Arbeit;
  ordner: Quellordner[];
  assistent?: Assistentstand;
}

export interface Treffer {
  abschnitt_id: number;
  pfad: string;
  ordner: string;
  rel_pfad: string;
  name: string;
  art: string;
  seite: number;
  seiten: number;
  seitenwort: string | null;
  ausschnitt: string;
  marken: Bereich[];
  quellen: Record<string, number>;
  groesse: number;
  geaendert: number;
  textquelle: "text" | "ocr" | "gemischt";
}

export interface Suchantwort {
  frage: string;
  modus: Modus;
  dauer_ms: number;
  hinweis: string | null;
  treffer: Treffer[];
}

export interface Vorschaudaten {
  pfad: string;
  name: string;
  art: string;
  seite: number;
  seiten: number;
  seitenwort: string | null;
  text: string;
  fundstelle: Bereich | null;
  marken: Bereich[];
  original: "pdf" | "bild" | null;
  textquelle: "text" | "ocr" | "gemischt";
  groesse: number;
  geaendert: number;
}

export interface Verzeichniseintrag {
  name: string;
  pfad: string;
}

export interface Verzeichnisse {
  pfad: string | null;
  eltern: string | null;
  eintraege: Verzeichniseintrag[];
  start: Verzeichniseintrag[];
}

export interface Dateifehler {
  pfad: string;
  fehler: string;
}

// --- Klassifizierung und Bericht ---------------------------------------------

export interface Stufe {
  kennung: string;
  name: string;
}

export type Schwere = "besonders" | "hoch" | "normal";

export interface Regel {
  art: "pfad" | "text" | "personendaten";
  woerter: string[];
  stufe: string;
  ab: number;
}

export interface Datenart {
  art: string;
  name: string;
  schwere: Schwere;
}

export interface Klassifizierung {
  stufen: Stufe[];
  standard: string;
  regeln: Regel[];
  regelstand: string;
  arten: Datenart[];
}

/** Körper von PUT /api/klassifizierung. Eine Stufe ohne Kennung ist neu. */
export interface KlassifizierungNeu {
  stufen: { kennung?: string; name: string }[];
  standard: string;
  regeln: Regel[];
}

export type Einstufungsstatus = "bestaetigt" | "geerbt" | "offen";

export interface Kennzahlen {
  dokumente: number;
  bestaetigt: number;
  geerbt: number;
  offen: number;
  abweichungen: number;
  mit_personendaten: number;
  besondere_kategorien: number;
  nicht_lesbar: number;
  mit_kennzeichnung: number;
  schutzbeduerftig_ohne_kennzeichnung: number;
  duplikatgruppen: number;
  dateien_in_duplikaten: number;
  ueberzaehlige_bytes: number;
  freigegeben: number;
  bestaetigt_ohne_freigabe: number;
  mit_pruefdatum: number;
  pruefung_faellig: number;
  je_stufe: { kennung: string; name: string; vorgeschlagen: number; bestaetigt: number }[];
  je_art: { art: string; name: string; schwere: Schwere; dokumente: number }[];
}

export interface Berichtsordner {
  pfad: string;
  dokumente: number;
  je_stufe: Record<string, number>;
  vorschlag: string | null;
  stufe: string | null;
  status: Einstufungsstatus;
  bestaetigt_von: string | null;
  bestaetigt_am: number | null;
  mit_personendaten: number;
  offen: number;
  abweichungen: number;
  freigegeben_von: string | null;
  /** Unix-Sekunden */
  freigegeben_am: number | null;
  /** "JJJJ-MM-TT" */
  pruefdatum: string | null;
  /** Ordner darüber, von dem Freigabe und Prüfdatum geerbt sind; null bei eigener Angabe */
  lenkung_von: string | null;
}

export interface Ueberblick {
  erstellt: number;
  bereich: string | null;
  regelstand: string;
  stufen: Stufe[];
  standard: string;
  kennzahlen: Kennzahlen;
  ordner: Berichtsordner[];
}

export interface Personendatum {
  art: string;
  name: string;
  schwere: Schwere;
  anzahl: number;
  seiten: number[];
  beispiel: string;
}

export interface Berichtsdokument {
  pfad: string;
  name: string;
  groesse: number;
  geaendert: number;
  seiten: number;
  fehler: string | null;
  vorschlag: string | null;
  gruende: string[];
  stufe: string | null;
  status: Einstufungsstatus;
  bestaetigt_von: string | null;
  bestaetigt_am: number | null;
  geerbt_von: string | null;
  abweichung: string | null;
  kennzeichnung: string | null;
  personendaten: Personendatum[];
  duplikat: number | null;
  freigegeben_von: string | null;
  /** Unix-Sekunden */
  freigegeben_am: number | null;
  /** "JJJJ-MM-TT" */
  pruefdatum: string | null;
  /** Ordner, von dem Freigabe und Prüfdatum geerbt sind. null: eigene Angabe oder keine. */
  lenkung_von: string | null;
  /** Name der fremden Quelle, wenn Stufe oder Freigabe eingelesen wurden. */
  herkunft: string | null;
}

export interface Dokumentliste {
  gesamt: number;
  versatz: number;
  dokumente: Berichtsdokument[];
}

export type NurFilter =
  | "abweichungen" | "personendaten" | "duplikate" | "fehler" | "ohne_freigabe" | "pruefung_faellig";

/** Parameter von GET /api/bericht/dokumente. Leere Angaben filtern nicht. */
export interface Dokumentfilter {
  ordner?: string | null;
  pfad?: string | null;
  vorschlag?: string;
  status?: Einstufungsstatus | "";
  art?: string;
  nur?: NurFilter | "";
}

export interface Duplikatgruppe {
  nummer: number;
  art: "gleich" | "inhaltsgleich" | "aehnlich";
  aehnlichkeit: number;
  ueberzaehlig: number;
  dateien: {
    pfad: string;
    groesse: number;
    geaendert: number;
    stufe: string | null;
    vorschlag: string | null;
  }[];
}

export interface Verlaufseintrag {
  ziel: "datei" | "ordner";
  pfad: string;
  stufe: string | null;
  von: string;
  am: number;
  vorschlag: string | null;
  anmerkung: string;
  /** "docnode" oder der Name der Quelle, aus der eingelesen wurde. */
  herkunft: string;
}

/** Was POST /api/lenkung ändern soll. Weggelassenes bleibt unverändert.
 *  `pruefdatum`: "JJJJ-MM-TT" setzt, "" löscht. */
export interface Lenkungsaenderung {
  freigabe?: "erteilen" | "zuruecknehmen";
  pruefdatum?: string;
}

/** Eintrag von GET /api/lenkung/verlauf. */
export interface Lenkungseintrag {
  ziel: "datei" | "ordner";
  pfad: string;
  freigegeben_von: string | null;
  freigegeben_am: number | null;
  pruefdatum: string | null;
  von: string;
  am: number;
  herkunft: string;
  anmerkung: string;
}

// Wer vor der Oberfläche sitzt. Am Einzelplatz gibt es keine Anmeldung, und alles ist erlaubt.
export interface Ich {
  firmenbetrieb: boolean;
  angemeldet: boolean;
  name: string | null;
  verwalter: boolean;
}

// --- Verwaltung im Firmenbetrieb ----------------------------------------------
export interface Rechteordner {
  kennung: string;
  dateien: number;
  dateien_mit_rechten: number;
  pfade: number;
  gelesen: number | null; // ältester Stand der Rechte, Unix-Zeit
  freigaberechte: boolean;
}

export interface Rechteverwaltung {
  ordner: Rechteordner[];
  konten: { aktiv: number; gesperrt: number };
  abgleich: { zeit: number | null; fehler: string[]; konten: number; laeuft: boolean } | null;
  abgleich_minuten: number;
  hoechstalter_stunden: number;
}

export interface Protokolleintrag {
  zeit: string; // ISO-Zeit
  benutzer: string;
  werkzeug: string;
  frage: string | null;
  dateien: string[];
  abgelehnt?: string;
}
