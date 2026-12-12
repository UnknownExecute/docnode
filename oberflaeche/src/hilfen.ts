// Reine Hilfsfunktionen ohne Zugriff auf Browser oder Dienst.

import type { Bereich, Einstufungsstatus, Quellordner, Stand, Stufe } from "./typen";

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

// --- Klassifizierung und Bericht ---------------------------------------------

/** Name einer Stufe zur Kennung. Unbekannte Kennungen bleiben lesbar stehen. */
export function stufenName(stufen: Stufe[], kennung: string | null | undefined): string {
  if (!kennung) return "–";
  return stufen.find((s) => s.kennung === kennung)?.name ?? kennung;
}

/** Unix-Zeit (Sekunden) als Datum mit Uhrzeit, z. B. "12.12.2026, 14:05". */
export function formatiereZeitpunkt(unixzeit: number | null | undefined): string {
  if (!unixzeit) return "";
  const d = new Date(unixzeit * 1000);
  const zwei = (x: number) => String(x).padStart(2, "0");
  return `${formatiereDatum(unixzeit)}, ${zwei(d.getHours())}:${zwei(d.getMinutes())}`;
}

/** Anteil 0…1 als ganze Prozent, z. B. "87 %". */
export function prozent(anteil: number): string {
  return `${Math.round(anteil * 100)} %`;
}

const STATUSNAMEN: Record<Einstufungsstatus, string> = {
  bestaetigt: "bestätigt",
  geerbt: "über Ordner bestätigt",
  offen: "offen",
};

export function statusName(status: Einstufungsstatus): string {
  return STATUSNAMEN[status] ?? status;
}

/** Verteilung der Vorschläge in der Rangfolge der Stufen, höchste zuerst:
 *  "8 streng vertraulich · 2 intern". */
export function verteilung(stufen: Stufe[], jeStufe: Record<string, number>): string {
  const bekannt = [...stufen].reverse().map((s) => s.kennung);
  const rest = Object.keys(jeStufe).filter((k) => !bekannt.includes(k));
  return [...bekannt, ...rest]
    .filter((k) => (jeStufe[k] ?? 0) > 0)
    .map((k) => `${ganz.format(jeStufe[k])} ${stufenName(stufen, k)}`)
    .join(" · ");
}

/** Verschiebt den Eintrag an `stelle` um `schritt` Plätze. Geht es nicht, bleibt die Liste gleich. */
export function verschiebe<T>(liste: T[], stelle: number, schritt: number): T[] {
  const ziel = stelle + schritt;
  if (stelle < 0 || stelle >= liste.length || ziel < 0 || ziel >= liste.length) return liste;
  const neu = [...liste];
  [neu[stelle], neu[ziel]] = [neu[ziel], neu[stelle]];
  return neu;
}

// --- Freigabe und Prüfdatum -----------------------------------------------------

/** Tag "JJJJ-MM-TT" als "TT.MM.JJJJ". Anderes bleibt stehen, wie es ist. */
export function formatiereTag(tag: string | null | undefined): string {
  if (!tag) return "";
  const teile = /^(\d{4})-(\d{2})-(\d{2})$/.exec(tag);
  return teile ? `${teile[3]}.${teile[2]}.${teile[1]}` : tag;
}

/** Der heutige Tag nach der Uhr des Rechners als "JJJJ-MM-TT". */
export function heutigerTag(jetzt: Date = new Date()): string {
  const zwei = (x: number) => String(x).padStart(2, "0");
  return `${jetzt.getFullYear()}-${zwei(jetzt.getMonth() + 1)}-${zwei(jetzt.getDate())}`;
}

/** Überfällig ist ein Prüfdatum, das vor heute liegt (so rechnet auch der Dienst). */
export function istUeberfaellig(pruefdatum: string | null | undefined, heute: string = heutigerTag()): boolean {
  return !!pruefdatum && pruefdatum < heute;
}

/** "freigegeben von eva am 12.12.2026" oder "nicht freigegeben". */
export function freigabeText(von: string | null | undefined, am: number | null | undefined): string {
  if (!von) return "nicht freigegeben";
  return am ? `freigegeben von ${von} am ${formatiereDatum(am)}` : `freigegeben von ${von}`;
}
