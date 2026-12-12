import { useCallback, useEffect, useRef, useState } from "react";
import {
  EXPORTFORMATE, exportAdresse, holeKlassifizierung, holeUeberblick, lenke, stufeEin, type Exportformat,
} from "./api";
import { Dokumentliste } from "./Dokumentliste";
import { Duplikatliste } from "./Duplikatliste";
import { Einstufungsverlauf } from "./Einstufungsverlauf";
import { formatiereGroesse, formatiereZeitpunkt } from "./hilfen";
import { Ordnertabelle } from "./Ordnertabelle";
import { Stufenbearbeitung } from "./Stufenbearbeitung";
import type {
  Berichtsdokument, Kennzahlen, Klassifizierung, Lenkungsaenderung, Quellordner, Ueberblick,
} from "./typen";
import { Vorschau } from "./Vorschau";

const EXPORTNAMEN: Record<Exportformat, string> = {
  html: "HTML (zum Drucken)",
  xlsx: "Excel",
  csv: "CSV",
  md: "Markdown",
};

/** Hält eine Entscheidung fest. Gibt die Fehlermeldung zurück oder null, wenn es geklappt hat. */
export type Einstufen = (
  ziel: "datei" | "ordner",
  pfade: string[],
  stufe: string | null | "vorschlag",
) => Promise<string | null>;

/** Trägt Freigabe oder Prüfdatum ein. Gibt die Fehlermeldung zurück oder null, wenn es geklappt hat. */
export type Lenken = (
  ziel: "datei" | "ordner",
  pfade: string[],
  aenderung: Lenkungsaenderung,
) => Promise<string | null>;

function kennzahlenliste(k: Kennzahlen): { name: string; wert: string; achtung?: boolean }[] {
  const ganz = (x: number) => x.toLocaleString("de-DE");
  return [
    { name: "Dokumente", wert: ganz(k.dokumente) },
    { name: "bestätigt", wert: ganz(k.bestaetigt) },
    { name: "über Ordner bestätigt", wert: ganz(k.geerbt) },
    { name: "offen", wert: ganz(k.offen) },
    { name: "freigegeben", wert: ganz(k.freigegeben) },
    {
      name: "bestätigt, aber nicht freigegeben",
      wert: ganz(k.bestaetigt_ohne_freigabe),
      achtung: k.bestaetigt_ohne_freigabe > 0,
    },
    { name: "mit Prüfdatum", wert: ganz(k.mit_pruefdatum) },
    { name: "Prüfung fällig", wert: ganz(k.pruefung_faellig), achtung: k.pruefung_faellig > 0 },
    { name: "Hinweise zu prüfen", wert: ganz(k.abweichungen), achtung: k.abweichungen > 0 },
    { name: "mit personenbezogenen Daten", wert: ganz(k.mit_personendaten) },
    { name: "besondere Kategorien", wert: ganz(k.besondere_kategorien), achtung: k.besondere_kategorien > 0 },
    { name: "Duplikatgruppen", wert: ganz(k.duplikatgruppen) },
    { name: "mehrfach belegter Platz", wert: formatiereGroesse(k.ueberzaehlige_bytes) },
    { name: "nicht lesbar", wert: ganz(k.nicht_lesbar), achtung: k.nicht_lesbar > 0 },
  ];
}

export function Bericht(props: { quellordner: Quellordner[] }) {
  const { quellordner } = props;
  const [ordner, setzeOrdner] = useState(""); // Kennung des Quellordners, leer: alle
  const [ueberblick, setzeUeberblick] = useState<Ueberblick | null>(null);
  const [klassifizierung, setzeKlassifizierung] = useState<Klassifizierung | null>(null);
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [laedt, setzeLaedt] = useState(true);
  const [stand, setzeStand] = useState(0); // zählt hoch, wenn neu geladen werden soll
  const [pfad, setzePfad] = useState<string | null>(null); // Ordnerfilter der Dokumentliste
  const [vorschau, setzeVorschau] = useState<Berichtsdokument | null>(null);
  const dokumentbereich = useRef<HTMLElement>(null);

  const ladeNeu = useCallback(() => setzeStand((n) => n + 1), []);

  useEffect(() => {
    const abbruch = new AbortController();
    setzeLaedt(true);
    Promise.all([holeUeberblick(ordner, abbruch.signal), holeKlassifizierung(abbruch.signal)])
      .then(([u, k]) => {
        setzeUeberblick(u);
        setzeKlassifizierung(k);
        setzeFehler(null);
        setzeLaedt(false);
      })
      .catch((f: Error) => {
        if (abbruch.signal.aborted) return;
        setzeFehler(f.message);
        setzeLaedt(false);
      });
    return () => abbruch.abort();
  }, [ordner, stand]);

  // Ein entfernter Quellordner kann nicht gewählt bleiben.
  useEffect(() => {
    if (ordner && !quellordner.some((o) => o.kennung === ordner)) waehleOrdner("");
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [quellordner]);

  useEffect(() => {
    if (!vorschau) return;
    const hoere = (ereignis: globalThis.KeyboardEvent) => {
      if (ereignis.key === "Escape") setzeVorschau(null);
    };
    window.addEventListener("keydown", hoere);
    return () => window.removeEventListener("keydown", hoere);
  }, [vorschau]);

  function waehleOrdner(kennung: string) {
    setzeOrdner(kennung);
    setzePfad(null);
  }

  const einstufen: Einstufen = useCallback(
    async (ziel, pfade, stufe) => {
      try {
        await stufeEin(ziel, pfade, stufe);
        return null;
      } catch (f) {
        return (f as Error).message;
      } finally {
        ladeNeu();
      }
    },
    [ladeNeu],
  );

  const lenken: Lenken = useCallback(
    async (ziel, pfade, aenderung) => {
      try {
        const antwort = await lenke(ziel, pfade, aenderung);
        // Der Dienst schreibt nichts, wenn die Angabe schon so gilt oder nur von weiter oben geerbt ist.
        return antwort.geschrieben === 0
          ? "Es wurde nichts geändert: Die Angabe gilt schon so oder stammt von einem Ordner darüber."
          : null;
      } catch (f) {
        return (f as Error).message;
      } finally {
        ladeNeu();
      }
    },
    [ladeNeu],
  );

  function zeigeOrdner(ordnerpfad: string) {
    setzePfad(ordnerpfad);
    dokumentbereich.current?.scrollIntoView?.({ block: "start" });
  }

  const stufen = ueberblick?.stufen ?? [];

  return (
    <div className="bericht">
      <header className="bericht-kopf">
        <div className="bericht-titel">
          <h1>Klassifizierungsbericht</h1>
          <p className="bericht-stand" aria-live="polite">
            {laedt
              ? "Lädt …"
              : ueberblick
                ? `Stand ${formatiereZeitpunkt(ueberblick.erstellt)}`
                : ""}
          </p>
        </div>
        {quellordner.length > 1 && (
          <label className="feld">
            Quellordner
            <select value={ordner} onChange={(e) => waehleOrdner(e.target.value)}>
              <option value="">alle Ordner</option>
              {quellordner.map((o) => (
                <option key={o.kennung} value={o.kennung}>
                  {o.kennung}
                </option>
              ))}
            </select>
          </label>
        )}
        <button type="button" onClick={ladeNeu}>
          Aktualisieren
        </button>
      </header>

      <p className="meldung hinweis vorschlagshinweis">
        <strong>Vorschläge sind nur Vorschläge.</strong> Die Software schlägt je Dokument und Ordner
        eine Stufe vor. Gültig ist nur, was ein Mensch bestätigt hat.
      </p>

      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}

      {ueberblick && (
        <>
          <section aria-label="Überblick" className="bericht-teil">
            <h2>Überblick</h2>
            <dl className="kennzahlen">
              {kennzahlenliste(ueberblick.kennzahlen).map((z) => (
                <div key={z.name} className={z.achtung ? "kennzahl achtung" : "kennzahl"}>
                  <dt>{z.name}</dt>
                  <dd>{z.wert}</dd>
                </div>
              ))}
            </dl>
            <table className="tabelle schmal">
              <caption>Stufen</caption>
              <thead>
                <tr>
                  <th scope="col">Stufe</th>
                  <th scope="col" className="zahl">
                    vorgeschlagen
                  </th>
                  <th scope="col" className="zahl">
                    bestätigt
                  </th>
                </tr>
              </thead>
              <tbody>
                {ueberblick.kennzahlen.je_stufe.map((s) => (
                  <tr key={s.kennung}>
                    <th scope="row">
                      {s.name}
                      {s.kennung === ueberblick.standard && <span className="kennzeichen sanft">Standard</span>}
                    </th>
                    <td className="zahl">{s.vorgeschlagen}</td>
                    <td className="zahl">{s.bestaetigt}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            {ueberblick.kennzahlen.je_art.length > 0 && (
              <p className="angabe">
                Erkannte personenbezogene Daten:{" "}
                {ueberblick.kennzahlen.je_art.map((a) => `${a.name} (${a.dokumente})`).join(" · ")}
              </p>
            )}
          </section>

          <section aria-label="Export" className="bericht-teil">
            <h2>Export</h2>
            <p className="exporte">
              {EXPORTFORMATE.map((format) => (
                <a key={format} className="knopf" href={exportAdresse(format, ordner)} download>
                  {EXPORTNAMEN[format]}
                </a>
              ))}
            </p>
          </section>

          <section aria-label="Ordner" className="bericht-teil">
            <h2>Ordner</h2>
            <Ordnertabelle
              ordner={ueberblick.ordner}
              stufen={stufen}
              gewaehlt={pfad}
              waehle={zeigeOrdner}
              einstufen={einstufen}
              lenken={lenken}
            />
          </section>

          <section aria-label="Dokumente" className="bericht-teil" ref={dokumentbereich}>
            <h2>Dokumente</h2>
            <Dokumentliste
              stufen={stufen}
              arten={klassifizierung?.arten ?? []}
              ordner={ordner}
              pfad={pfad}
              setzePfad={setzePfad}
              stand={stand}
              einstufen={einstufen}
              lenken={lenken}
              zeigeVorschau={setzeVorschau}
            />
          </section>

          <section aria-label="Duplikate" className="bericht-teil">
            <h2>Duplikate</h2>
            <Duplikatliste ordner={ordner} stand={stand} stufen={stufen} />
          </section>

          {klassifizierung && (
            <section aria-label="Stufen und Regeln" className="bericht-teil">
              <h2>Stufen und Regeln</h2>
              <Stufenbearbeitung klassifizierung={klassifizierung} gespeichert={ladeNeu} />
            </section>
          )}

          <section aria-label="Verlauf" className="bericht-teil">
            <h2>Verlauf</h2>
            <Einstufungsverlauf ordner={ordner} stand={stand} stufen={stufen} />
          </section>
        </>
      )}

      {vorschau && (
        <div className="lade-hintergrund" onMouseDown={() => setzeVorschau(null)}>
          <div
            className="lade breit"
            role="dialog"
            aria-label={`Vorschau: ${vorschau.name}`}
            onMouseDown={(e) => e.stopPropagation()}
          >
            <div className="lade-kopf">
              <h2>Vorschau</h2>
              <button type="button" onClick={() => setzeVorschau(null)}>
                Schließen
              </button>
            </div>
            <Vorschau
              treffer={{
                pfad: vorschau.pfad, name: vorschau.name, seite: 1,
                seiten: Math.max(1, vorschau.seiten), seitenwort: null,
              }}
              frage=""
            />
          </div>
        </div>
      )}
    </div>
  );
}
