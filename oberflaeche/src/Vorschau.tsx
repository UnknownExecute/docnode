import { useEffect, useRef, useState } from "react";
import { useIch } from "./zugang";
import { dateiAdresse, holeVorschau, oeffne } from "./api";
import { formatiereDatum, formatiereGroesse, ordnerAnzeige, seitenangabe } from "./hilfen";
import { Markiert } from "./Markiert";
import type { Treffer, Vorschaudaten } from "./typen";

type Reiter = "text" | "original";

/** Was die Vorschau von einem Treffer braucht. Ohne `abschnitt_id` (Aufruf aus dem Bericht)
 *  gibt es keine Fundstelle. */
export type Vorschauziel = Pick<Treffer, "pfad" | "name" | "seite" | "seiten" | "seitenwort"> & {
  abschnitt_id?: number;
};

export function Vorschau(props: { treffer: Vorschauziel; frage: string }) {
  const { treffer, frage } = props;
  const ich = useIch();
  // null: die Seite der Fundstelle; sonst hat der Mensch geblättert
  const [geblaettert, setzeGeblaettert] = useState<number | null>(null);
  const [daten, setzeDaten] = useState<Vorschaudaten | null>(null);
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [reiter, setzeReiter] = useState<Reiter>("text");
  const [meldung, setzeMeldung] = useState<string | null>(null);
  const fundstelle = useRef<HTMLSpanElement>(null);
  const textfeld = useRef<HTMLDivElement>(null);

  const schluessel = `${treffer.pfad}#${treffer.abschnitt_id}`;
  useEffect(() => {
    setzeGeblaettert(null);
    setzeReiter("text");
    setzeMeldung(null);
  }, [schluessel]);

  useEffect(() => {
    const abbruch = new AbortController();
    const angaben =
      geblaettert === null
        ? { seite: treffer.seite, abschnitt: treffer.abschnitt_id, frage }
        : { seite: geblaettert, frage };
    holeVorschau(treffer.pfad, angaben, abbruch.signal)
      .then((d) => {
        setzeDaten(d);
        setzeFehler(null);
      })
      .catch((f: Error) => {
        if (abbruch.signal.aborted) return;
        setzeDaten(null);
        setzeFehler(f.message);
      });
    return () => abbruch.abort();
    // Die Frage gehört zum Treffer; ein stilles Neuladen derselben Treffer lädt nicht neu.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [schluessel, geblaettert]);

  // Fundstelle in den sichtbaren Bereich holen
  useEffect(() => {
    if (reiter !== "text" || !daten) return;
    if (fundstelle.current?.scrollIntoView) {
      fundstelle.current.scrollIntoView({ block: "center" });
    } else if (textfeld.current) {
      textfeld.current.scrollTop = 0;
    }
  }, [daten, reiter]);

  const passt = daten !== null && daten.pfad === treffer.pfad;
  const seite = passt ? daten.seite : treffer.seite;
  const seiten = passt ? daten.seiten : treffer.seiten;
  const seitenwort = passt ? daten.seitenwort : treffer.seitenwort;
  const original = passt ? daten.original : null;

  async function starte(ziel: "datei" | "ordner") {
    try {
      await oeffne(treffer.pfad, ziel);
      setzeMeldung(null);
    } catch (f) {
      setzeMeldung((f as Error).message);
    }
  }

  return (
    <section className="vorschau" aria-label="Vorschau">
      <header className="vorschau-kopf">
        <div className="vorschau-titel">
          <h2>{treffer.name}</h2>
          <p className="vorschau-pfad">
            {ordnerAnzeige(treffer.pfad)}
            {passt && (
              <span className="vorschau-angaben">
                {" · "}
                {formatiereGroesse(daten.groesse)} · geändert {formatiereDatum(daten.geaendert)}
                {daten.textquelle !== "text" && " · Text per OCR"}
              </span>
            )}
          </p>
        </div>
        {/* Öffnen startet das Programm auf dem Rechner des Dienstes. Im Firmenbetrieb wäre das der Server. */}
        {!ich.firmenbetrieb && (
          <div className="vorschau-knoepfe">
            <button type="button" onClick={() => starte("datei")}>
              Öffnen
            </button>
            <button type="button" onClick={() => starte("ordner")}>
              Im Ordner zeigen
            </button>
          </div>
        )}
      </header>

      <div className="vorschau-leiste">
        <div role="tablist" aria-label="Ansicht" className="reiter">
          <button
            type="button"
            role="tab"
            aria-selected={reiter === "text"}
            onClick={() => setzeReiter("text")}
          >
            Text
          </button>
          {original && (
            <button
              type="button"
              role="tab"
              aria-selected={reiter === "original"}
              onClick={() => setzeReiter("original")}
            >
              Original
            </button>
          )}
        </div>
        {seitenwort && seiten > 1 && (
          <div className="blaettern">
            <button
              type="button"
              aria-label={`Vorige ${seitenwort}`}
              disabled={seite <= 1}
              onClick={() => setzeGeblaettert(seite - 1)}
            >
              ‹
            </button>
            <span aria-live="polite">{seitenangabe(seitenwort, seite, seiten)}</span>
            <button
              type="button"
              aria-label={`Nächste ${seitenwort}`}
              disabled={seite >= seiten}
              onClick={() => setzeGeblaettert(seite + 1)}
            >
              ›
            </button>
          </div>
        )}
      </div>

      {meldung && (
        <p className="meldung fehler" role="alert">
          {meldung}
        </p>
      )}

      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}

      {passt && reiter === "text" && (
        <div className="vorschau-text" ref={textfeld} tabIndex={0}>
          {daten.text.trim() ? (
            <Markiert
              text={daten.text}
              marken={daten.marken}
              fundstelle={daten.fundstelle}
              fundstelleRef={fundstelle}
            />
          ) : (
            <p className="leer-hinweis">Auf dieser {seitenwort ?? "Seite"} steht kein Text im Index.</p>
          )}
        </div>
      )}

      {passt && reiter === "original" && original === "pdf" && (
        <iframe
          className="vorschau-original"
          title={`Original: ${treffer.name}`}
          key={`${treffer.pfad}#${seite}`}
          src={`${dateiAdresse(treffer.pfad)}#page=${seite}`}
        />
      )}
      {passt && reiter === "original" && original === "bild" && (
        <div className="vorschau-bild">
          <img src={dateiAdresse(treffer.pfad)} alt={`Original: ${treffer.name}`} />
        </div>
      )}
    </section>
  );
}
