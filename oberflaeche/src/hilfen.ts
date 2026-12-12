// Reine Hilfsfunktionen ohne Zugriff auf Browser oder Dienst.

import type { Bereich, Quellordner, Stand } from "./typen";

export interface Stueck {
  text: string;
  inFundstelle: boolean;
  marke: boolean;
}

/** Zerlegt einen Text an den Grenzen von Fundstelle und Marken in Stücke.
 *  Bereiche sind `[von, bis)`. Bereiche außerhalb des Textes werden beschnitten. */
export function zerlege(text: string, fundstelle: Bereich | null, marken: Bereich[]): Stueck[] {
  const n = text.length;
  const klemme = (x: number) => Math.max(0, Math.min(n, Math.floor(x)));
  const gueltig = (b: Bereich | null): Bereich | null => {
    if (!b) return null;
    const von = klemme(b[0]);
    const bis = klemme(b[1]);
    return bis > von ? [von, bis] : null;
  };
  const stelle = gueltig(fundstelle);
  const saubereMarken = marken.map(gueltig).filter((b): b is Bereich => b !== null);

  const grenzen = new Set<number>([0, n]);
  if (stelle) {
    grenzen.add(stelle[0]);
    grenzen.add(stelle[1]);
  }
  for (const [von, bis] of saubereMarken) {
    grenzen.add(von);
    grenzen.add(bis);
  }
  const sortiert = [...grenzen].sort((a, b) => a - b);

  const stuecke: Stueck[] = [];
  for (let i = 0; i + 1 < sortiert.length; i++) {
    const von = sortiert[i];
    const bis = sortiert[i + 1];
    if (bis <= von) continue;
    const inFundstelle = !!stelle && von >= stelle[0] && bis <= stelle[1];
    const marke = saubereMarken.some(([a, b]) => von >= a && bis <= b);
    const letztes = stuecke[stuecke.length - 1];
    if (letztes && letztes.inFundstelle === inFundstelle && letztes.marke === marke) {
      letztes.text += text.slice(von, bis);
    } else {
      stuecke.push({ text: text.slice(von, bis), inFundstelle, marke });
    }
  }
  return stuecke;
}

const zahl = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 1 });
const ganz = new Intl.NumberFormat("de-DE");

export function formatiereGroesse(bytes: number): string {
  if (!Number.isFinite(bytes) || bytes < 0) return "";
  if (bytes < 1024) return `${ganz.format(bytes)} Byte`;
  if (bytes < 1024 * 1024) return `${ganz.format(Math.round(bytes / 1024))} KB`;
  if (bytes < 1024 ** 3) return `${zahl.format(bytes / 1024 / 1024)} MB`;
  return `${zahl.format(bytes / 1024 ** 3)} GB`;
}

/** Unix-Zeit (Sekunden) als Datum, z. B. "12.12.2026". */
export function formatiereDatum(unixzeit: number | null | undefined): string {
  if (!unixzeit) return "";
  const d = new Date(unixzeit * 1000);
  const zwei = (x: number) => String(x).padStart(2, "0");
  return `${zwei(d.getDate())}.${zwei(d.getMonth() + 1)}.${d.getFullYear()}`;
}

/** Relative Zeitangabe, z. B. "vor 2 Minuten". `jetzt` in Millisekunden. */
export function relativeZeit(unixzeit: number | null | undefined, jetzt: number = Date.now()): string {
  if (!unixzeit) return "noch nie";
  const sekunden = Math.max(0, Math.round(jetzt / 1000 - unixzeit));
  if (sekunden < 45) return "gerade eben";
  const minuten = Math.round(sekunden / 60);
  if (minuten < 60) return minuten === 1 ? "vor 1 Minute" : `vor ${minuten} Minuten`;
  const stunden = Math.round(minuten / 60);
  if (stunden < 24) return stunden === 1 ? "vor 1 Stunde" : `vor ${stunden} Stunden`;
  const tage = Math.round(stunden / 24);
  return tage === 1 ? "vor 1 Tag" : `vor ${tage} Tagen`;
}

/** Ordnerteil eines Indexpfads ohne Dateinamen, zur Anzeige mit " › " getrennt. */
export function ordnerAnzeige(indexpfad: string): string {
  const teile = indexpfad.split("/").filter(Boolean);
  teile.pop();
  return teile.join(" › ");
}

export function seitenangabe(seitenwort: string | null, seite: number, seiten?: number): string {
  if (!seitenwort) return "";
  return seiten && seiten > 1 ? `${seitenwort} ${seite} von ${seiten}` : `${seitenwort} ${seite}`;
}

export function mehrzahl(anzahl: number, einzahl: string, mehr: string): string {
  return `${ganz.format(anzahl)} ${anzahl === 1 ? einzahl : mehr}`;
}

/** Kurztext für den Statusknopf in der Kopfzeile. */
export function statusText(stand: Stand | null): string {
  if (!stand) return "Verbinde …";
  const { arbeit, index, ordner } = stand;
  if (arbeit.zustand === "indexiert") {
    return arbeit.gesamt > 0
      ? `Indexiert ${ganz.format(arbeit.erledigt)} von ${ganz.format(arbeit.gesamt)}`
      : "Indexiert …";
  }
  if (arbeit.zustand === "prueft") return "Prüft auf Änderungen …";
  if (ordner.length === 0) return "Kein Ordner gewählt";
  const dateien = mehrzahl(index.dateien, "Datei", "Dateien");
  if (ordner.some((o) => o.wartet)) return `${dateien} · Abgleich steht an`;
  return `${dateien} · aktuell`;
}

export function ordnerZustand(ordner: Quellordner): string {
  if (!ordner.vorhanden) return "nicht erreichbar";
  if (ordner.wartet) return "Abgleich steht an";
  return ordner.ueberwacht ? "wird überwacht" : "nur regelmäßiger Abgleich";
}
