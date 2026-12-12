import { useEffect, useRef, useState } from "react";
import { entferneOrdner, gleicheAb, holeFehler } from "./api";
import { mehrzahl, ordnerZustand, relativeZeit } from "./hilfen";
import { Ordnerwahl } from "./Ordnerwahl";
import type { Dateifehler, Stand } from "./typen";

const MODELLTEXT: Record<string, string> = {
  bereit: "Bedeutungssuche bereit",
  laedt: "Das Modell für die Bedeutungssuche lädt noch",
  fehlt: "Das Modell für die Bedeutungssuche fehlt",
  aus: "Dieser Index hat keine Bedeutungssuche",
};

/** Seitliche Lade: Quellordner verwalten, Zustand von Modell und Index. */
export function Ordnerlade(props: {
  stand: Stand | null;
  wahlOffen: boolean;
  setzeWahlOffen: (offen: boolean) => void;
  schliessen: () => void;
  aktualisiere: () => void;
}) {
  const { stand } = props;
  const [rueckfrage, setzeRueckfrage] = useState<string | null>(null);
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [dateifehler, setzeDateifehler] = useState<Dateifehler[] | null>(null);
  const [fehlerOffen, setzeFehlerOffen] = useState(false);
  const lade = useRef<HTMLElement>(null);

  useEffect(() => {
    lade.current?.focus();
  }, []);

  const fehlerzahl = stand?.index.fehler ?? 0;
  useEffect(() => {
    if (!fehlerOffen) return;
    holeFehler()
      .then(setzeDateifehler)
      .catch((f: Error) => setzeFehler(f.message));
  }, [fehlerOffen, fehlerzahl]);

  async function fuehreAus(aufgabe: () => Promise<void>) {
    try {
      await aufgabe();
      setzeFehler(null);
      props.aktualisiere();
    } catch (f) {
      setzeFehler((f as Error).message);
    }
  }

  const ordner = stand?.ordner ?? [];

  return (
    <div className="lade-hintergrund" onMouseDown={props.schliessen}>
      <aside
        className="lade"
        role="dialog"
        aria-modal="true"
        aria-label="Ordner und Zustand"
        tabIndex={-1}
        ref={lade}
        onMouseDown={(e) => e.stopPropagation()}
      >
        <header className="lade-kopf">
          <h2>Ordner</h2>
          <button type="button" className="still" aria-label="Schließen" onClick={props.schliessen}>
            ✕
          </button>
        </header>

        <p className="zusage">Quellordner werden nur gelesen. Nichts verlässt diesen Rechner.</p>

        {fehler && (
          <p className="meldung fehler" role="alert">
            {fehler}
          </p>
        )}

        {ordner.length === 0 && !props.wahlOffen && (
          <p className="leer-hinweis">Noch kein Ordner gewählt.</p>
        )}

        <ul className="ordnerliste">
          {ordner.map((o) => (
            <li key={o.kennung} className={o.vorhanden ? "ordner" : "ordner fehlt"}>
              <div className="ordner-name">{o.kennung}</div>
              <div className="ordner-pfad" title={o.pfad}>
                {o.pfad}
              </div>
              <div className="ordner-angaben">
                {mehrzahl(o.dateien, "Datei", "Dateien")}
                {o.fehler > 0 && (
                  <span className="warnung"> · {mehrzahl(o.fehler, "Fehler", "Fehler")}</span>
                )}
                {" · "}
                {ordnerZustand(o)}
                {" · "}Abgleich {relativeZeit(o.letzter_abgleich)}
              </div>
              {rueckfrage === o.kennung ? (
                <div className="rueckfrage" role="alertdialog" aria-label="Ordner entfernen">
                  <p>
                    „{o.kennung}“ aus der Suche entfernen? Die Dateien selbst bleiben unberührt.
                  </p>
                  <button
                    type="button"
                    className="gefahr"
                    onClick={() => {
                      setzeRueckfrage(null);
                      void fuehreAus(() => entferneOrdner(o.kennung));
                    }}
                  >
                    Ja, entfernen
                  </button>
                  <button type="button" onClick={() => setzeRueckfrage(null)}>
                    Abbrechen
                  </button>
                </div>
              ) : (
                <div className="ordner-knoepfe">
                  <button
                    type="button"
                    disabled={!o.vorhanden}
                    onClick={() => void fuehreAus(() => gleicheAb(o.kennung))}
                  >
                    Jetzt abgleichen
                  </button>
                  <button type="button" onClick={() => setzeRueckfrage(o.kennung)}>
                    Entfernen
                  </button>
                </div>
              )}
            </li>
          ))}
        </ul>

        {props.wahlOffen ? (
          <Ordnerwahl
            fertig={() => {
              props.setzeWahlOffen(false);
              props.aktualisiere();
            }}
            abbrechen={() => props.setzeWahlOffen(false)}
          />
        ) : (
          <button type="button" className="haupt" onClick={() => props.setzeWahlOffen(true)}>
            Ordner hinzufügen
          </button>
        )}

        {stand && (
          <section className="zustand" aria-label="Zustand">
            <h3>Zustand</h3>
            <p className={stand.modell.zustand === "fehlt" ? "warnung" : undefined}>
              {MODELLTEXT[stand.modell.zustand] ?? stand.modell.zustand}
              {stand.modell.zustand !== "aus" && ` (${stand.einbetter})`}.
              {stand.modell.meldung && ` ${stand.modell.meldung}`}
            </p>
            {!stand.ocr_verfuegbar && (
              <p className="warnung">
                Die Texterkennung (Tesseract) ist nicht eingerichtet. Scans und Fotos werden
                deshalb nicht gelesen.
              </p>
            )}
            {stand.arbeit.meldung && <p className="warnung">{stand.arbeit.meldung}</p>}
            <p>
              Im Index: {mehrzahl(stand.index.dateien, "Datei", "Dateien")},{" "}
              {mehrzahl(stand.index.seiten, "Seite", "Seiten")},{" "}
              {mehrzahl(stand.index.abschnitte, "Abschnitt", "Abschnitte")}.
            </p>
            {fehlerzahl > 0 && (
              <details
                open={fehlerOffen}
                onToggle={(e) => setzeFehlerOffen((e.target as HTMLDetailsElement).open)}
              >
                <summary>
                  {fehlerzahl === 1
                    ? "1 Datei konnte nicht gelesen werden"
                    : `${fehlerzahl} Dateien konnten nicht gelesen werden`}
                </summary>
                <ul className="fehlerliste">
                  {(dateifehler ?? []).map((f) => (
                    <li key={f.pfad}>
                      <span className="fehler-pfad">{f.pfad}</span>
                      <span className="fehler-text">{f.fehler}</span>
                    </li>
                  ))}
                </ul>
              </details>
            )}
            <p className="version">docnode {stand.version}</p>
          </section>
        )}
      </aside>
    </div>
  );
}
