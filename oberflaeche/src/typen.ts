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

export interface Stand {
  version: string;
  einbetter: string;
  modell: Modellstand;
  ocr_verfuegbar: boolean;
  index: { dateien: number; seiten: number; abschnitte: number; fehler: number };
  arbeit: Arbeit;
  ordner: Quellordner[];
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
