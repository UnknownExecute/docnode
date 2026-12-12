// Alle Aufrufe an den lokalen Dienst. Pfade sind relativ, damit die Oberfläche
// unter jeder Adresse läuft, unter der der Dienst sie ausliefert.

import type {
  Dateifehler, Modus, Quellordner, Stand, Suchantwort, Verzeichnisse, Vorschaudaten,
} from "./typen";

export class Dienstfehler extends Error {
  status: number;
  constructor(meldung: string, status: number) {
    super(meldung);
    this.status = status;
  }
}

async function rufe<T>(pfad: string, optionen?: RequestInit): Promise<T> {
  let antwort: Response;
  try {
    antwort = await fetch(pfad, optionen);
  } catch {
    throw new Dienstfehler("Der Dienst antwortet nicht.", 0);
  }
  if (!antwort.ok) {
    let meldung = `Der Dienst meldet einen Fehler (${antwort.status}).`;
    try {
      const daten = await antwort.json();
      if (daten && typeof daten.fehler === "string") meldung = daten.fehler;
    } catch {
      // Antwort ohne JSON: allgemeine Meldung behalten
    }
    throw new Dienstfehler(meldung, antwort.status);
  }
  if (antwort.status === 204 || antwort.status === 202) {
    return undefined as T;
  }
  return (await antwort.json()) as T;
}

function schreibend(methode: "POST" | "DELETE", koerper: unknown = {}): RequestInit {
  return {
    method: methode,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(koerper),
  };
}

const q = encodeURIComponent;

export const holeStand = (signal?: AbortSignal) => rufe<Stand>("api/stand", { signal });

export const suche = (frage: string, modus: Modus, signal?: AbortSignal, k = 20) =>
  rufe<Suchantwort>(`api/suche?q=${q(frage)}&modus=${modus}&k=${k}`, { signal });

export function holeVorschau(
  pfad: string,
  angaben: { seite?: number; abschnitt?: number; frage?: string },
  signal?: AbortSignal,
) {
  let adresse = `api/vorschau?pfad=${q(pfad)}`;
  if (angaben.seite !== undefined) adresse += `&seite=${angaben.seite}`;
  if (angaben.abschnitt !== undefined) adresse += `&abschnitt=${angaben.abschnitt}`;
  if (angaben.frage) adresse += `&q=${q(angaben.frage)}`;
  return rufe<Vorschaudaten>(adresse, { signal });
}

export const dateiAdresse = (pfad: string) => `api/datei?pfad=${q(pfad)}`;

export const oeffne = (pfad: string, ziel: "datei" | "ordner") =>
  rufe<void>("api/oeffnen", schreibend("POST", { pfad, ziel }));

export const fuegeOrdnerHinzu = (pfad: string) =>
  rufe<Quellordner>("api/ordner", schreibend("POST", { pfad }));

export const entferneOrdner = (kennung: string) =>
  rufe<void>(`api/ordner/${q(kennung)}`, schreibend("DELETE"));

export const gleicheAb = (kennung: string) =>
  rufe<void>(`api/ordner/${q(kennung)}/abgleich`, schreibend("POST"));

export const holeVerzeichnisse = (pfad?: string | null) =>
  rufe<Verzeichnisse>(pfad ? `api/verzeichnisse?pfad=${q(pfad)}` : "api/verzeichnisse");

export const holeFehler = () => rufe<Dateifehler[]>("api/fehler");
