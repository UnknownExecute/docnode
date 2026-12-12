// Alle Aufrufe an den lokalen Dienst. Pfade sind relativ, damit die Oberfläche
// unter jeder Adresse läuft, unter der der Dienst sie ausliefert.

import type {
  Assistentantwort, Ich, Protokolleintrag, Rechteverwaltung,
  Dateifehler, Dokumentfilter, Dokumentliste, Duplikatgruppe, Klassifizierung,
  KlassifizierungNeu, Lenkungsaenderung, Lenkungseintrag, Modus, Quellordner, Stand, Suchantwort, Ueberblick, Verlaufseintrag,
  Verzeichnisse, Vorschaudaten,
} from "./typen";

export class Dienstfehler extends Error {
  status: number;
  constructor(meldung: string, status: number) {
    super(meldung);
    this.status = status;
  }
}

export const ABGEMELDET = "docnode-abgemeldet";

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
    if (antwort.status === 401 && pfad !== "api/anmeldung") {
      // Sitzung abgelaufen oder beendet: Die Oberfläche zeigt wieder die Anmeldung.
      window.dispatchEvent(new Event(ABGEMELDET));
    }
    throw new Dienstfehler(meldung, antwort.status);
  }
  if (antwort.status === 204 || antwort.status === 202) {
    return undefined as T;
  }
  return (await antwort.json()) as T;
}

function schreibend(methode: "POST" | "PUT" | "DELETE", koerper: unknown = {}): RequestInit {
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

export const frageAssistent = (frage: string, signal?: AbortSignal) =>
  rufe<Assistentantwort>("api/frage", { ...schreibend("POST", { frage }), signal });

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

// --- Klassifizierung und Bericht ---------------------------------------------

/** Hängt die gesetzten Angaben als Abfrage an. Leere Werte fallen weg. */
export function mitAngaben(pfad: string, angaben: Record<string, string | number | null | undefined>): string {
  const teile = Object.entries(angaben)
    .filter(([, wert]) => wert !== null && wert !== undefined && wert !== "")
    .map(([name, wert]) => `${name}=${q(String(wert))}`);
  return teile.length ? `${pfad}?${teile.join("&")}` : pfad;
}

export const holeKlassifizierung = (signal?: AbortSignal) =>
  rufe<Klassifizierung>("api/klassifizierung", { signal });

export const speichereKlassifizierung = (neu: KlassifizierungNeu) =>
  rufe<Klassifizierung>("api/klassifizierung", schreibend("PUT", neu));

export const holeUeberblick = (ordner?: string | null, signal?: AbortSignal) =>
  rufe<Ueberblick>(mitAngaben("api/bericht", { ordner }), { signal });

export const holeBerichtsdokumente = (
  filter: Dokumentfilter,
  versatz = 0,
  anzahl = 100,
  signal?: AbortSignal,
) => rufe<Dokumentliste>(mitAngaben("api/bericht/dokumente", { ...filter, versatz, anzahl }), { signal });

export const holeDuplikate = (ordner?: string | null, signal?: AbortSignal) =>
  rufe<Duplikatgruppe[]>(mitAngaben("api/bericht/duplikate", { ordner }), { signal });

/** Hält die Entscheidung eines Menschen fest. `stufe` null nimmt sie zurück,
 *  `"vorschlag"` übernimmt je Ziel die vorgeschlagene Stufe. */
export function stufeEin(ziel: "datei" | "ordner", pfade: string[], stufe: string | null | "vorschlag") {
  const koerper =
    stufe === "vorschlag"
      ? { ziel, pfade, vorschlag_uebernehmen: true, anmerkung: "" }
      : { ziel, pfade, stufe, anmerkung: "" };
  return rufe<{ geschrieben: number }>("api/einstufung", schreibend("POST", koerper));
}

export const holeVerlauf = (signal?: AbortSignal) =>
  rufe<Verlaufseintrag[]>("api/einstufung/verlauf", { signal });

/** Trägt Freigabe und Prüfdatum für Dateien oder Ordner ein. */
export const lenke = (ziel: "datei" | "ordner", pfade: string[], aenderung: Lenkungsaenderung) =>
  rufe<{ geschrieben: number }>("api/lenkung", schreibend("POST", { ziel, pfade, ...aenderung, anmerkung: "" }));

export const holeLenkungsverlauf = (pfad?: string | null, signal?: AbortSignal) =>
  rufe<Lenkungseintrag[]>(mitAngaben("api/lenkung/verlauf", { pfad }), { signal });

export const EXPORTFORMATE = ["html", "xlsx", "csv", "md"] as const;
export type Exportformat = (typeof EXPORTFORMATE)[number];

export const exportAdresse = (format: Exportformat, ordner?: string | null) =>
  mitAngaben("api/bericht/export", { format, ordner });

// --- Firmenbetrieb: Anmeldung -------------------------------------------------
export const holeIch = (signal?: AbortSignal) => rufe<Ich>("api/ich", { signal });

export const meldeAn = (name: string, kennwort: string) =>
  rufe<{ name: string; verwalter: boolean }>("api/anmeldung", schreibend("POST", { name, kennwort }));

export const meldeAb = () => rufe<void>("api/abmeldung", schreibend("POST"));

// --- Firmenbetrieb: Verwaltung ------------------------------------------------
export const holeRechteverwaltung = (signal?: AbortSignal) =>
  rufe<Rechteverwaltung>("api/verwaltung/rechte", { signal });

export const starteRechteabgleich = () =>
  rufe<{ gestartet: boolean }>("api/verwaltung/rechteabgleich", schreibend("POST", {}));

export const holeProtokoll = (benutzer?: string | null, signal?: AbortSignal) =>
  rufe<{ eintraege: Protokolleintrag[] }>(mitAngaben("api/verwaltung/protokoll", { benutzer }), { signal });
