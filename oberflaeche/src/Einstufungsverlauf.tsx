import { useEffect, useState } from "react";
import { holeLenkungsverlauf, holeVerlauf } from "./api";
import { formatiereTag, formatiereZeitpunkt, freigabeText, stufenName } from "./hilfen";
import type { Lenkungseintrag, Stufe, Verlaufseintrag } from "./typen";

/** Wer es eingetragen hat, bei Eingelesenem mit der Quelle. */
function wer(von: string, herkunft: string | null | undefined): string {
  return herkunft && herkunft !== "docnode" ? `${von} (eingelesen aus ${herkunft})` : von;
}

/** Alle Entscheidungen zu Stufe, Freigabe und Prüfdatum, neueste zuerst. Lädt erst beim Aufklappen. */
export function Einstufungsverlauf(props: { ordner: string; stand: number; stufen: Stufe[] }) {
  const { ordner, stand, stufen } = props;
  const [offen, setzeOffen] = useState(false);
  const [eintraege, setzeEintraege] = useState<Verlaufseintrag[] | null>(null);
  const [lenkungen, setzeLenkungen] = useState<Lenkungseintrag[] | null>(null);
  const [fehler, setzeFehler] = useState<string | null>(null);

  useEffect(() => {
    if (!offen) return;
    const abbruch = new AbortController();
    Promise.all([holeVerlauf(abbruch.signal), holeLenkungsverlauf(null, abbruch.signal)])
      .then(([daten, lenkung]) => {
        setzeEintraege(daten);
        setzeLenkungen(lenkung);
        setzeFehler(null);
      })
      .catch((f: Error) => {
        if (!abbruch.signal.aborted) setzeFehler(f.message);
      });
    return () => abbruch.abort();
  }, [offen, stand]);

  // Der Dienst kennt hier keinen Parameter `ordner`, deshalb wird nach dem Pfadanfang gefiltert.
  const imOrdner = (e: { pfad: string }) => !ordner || e.pfad === ordner || e.pfad.startsWith(`${ordner}/`);
  const sichtbar = (eintraege ?? []).filter(imOrdner);
  const sichtbareLenkungen = (lenkungen ?? []).filter(imOrdner);

  return (
    <details className="aufklapper" onToggle={(e) => setzeOffen((e.target as HTMLDetailsElement).open)}>
      <summary>Verlauf der Einstufungen</summary>
      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}
      {eintraege && sichtbar.length === 0 && (
        <p className="leer-hinweis">Noch keine Entscheidungen festgehalten.</p>
      )}
      {sichtbar.length > 0 && (
        <div className="tabellenrahmen">
          <table className="tabelle">
            <thead>
              <tr>
                <th scope="col">Wann</th>
                <th scope="col">Wer</th>
                <th scope="col">Ziel</th>
                <th scope="col">Entscheidung</th>
                <th scope="col">Vorschlag damals</th>
                <th scope="col">Anmerkung</th>
              </tr>
            </thead>
            <tbody>
              {sichtbar.map((e, i) => (
                <tr key={`${e.am}-${e.pfad}-${i}`}>
                  <td>{formatiereZeitpunkt(e.am)}</td>
                  <td>{wer(e.von, e.herkunft)}</td>
                  <td>
                    <span className="angabe">{e.ziel === "ordner" ? "Ordner" : "Datei"}</span>{" "}
                    <span className="dateipfad">{e.pfad}</span>
                  </td>
                  <td>{e.stufe ? stufenName(stufen, e.stufe) : "zurückgenommen"}</td>
                  <td className="angabe">{stufenName(stufen, e.vorschlag)}</td>
                  <td>{e.anmerkung}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {lenkungen && (
        <>
          <h3 className="verlauf-titel">Freigabe und Prüfdatum</h3>
          {sichtbareLenkungen.length === 0 ? (
            <p className="leer-hinweis">Noch keine Freigabe und kein Prüfdatum eingetragen.</p>
          ) : (
            <div className="tabellenrahmen">
              <table className="tabelle" aria-label="Verlauf von Freigabe und Prüfdatum">
                <thead>
                  <tr>
                    <th scope="col">Wann</th>
                    <th scope="col">Wer</th>
                    <th scope="col">Ziel</th>
                    <th scope="col">Freigabe</th>
                    <th scope="col">Prüfdatum</th>
                    <th scope="col">Anmerkung</th>
                  </tr>
                </thead>
                <tbody>
                  {sichtbareLenkungen.map((e, i) => (
                    <tr key={`${e.am}-${e.pfad}-${i}`}>
                      <td>{formatiereZeitpunkt(e.am)}</td>
                      <td>{wer(e.von, e.herkunft)}</td>
                      <td>
                        <span className="angabe">{e.ziel === "ordner" ? "Ordner" : "Datei"}</span>{" "}
                        <span className="dateipfad">{e.pfad}</span>
                      </td>
                      <td>{freigabeText(e.freigegeben_von, e.freigegeben_am)}</td>
                      <td>{e.pruefdatum ? formatiereTag(e.pruefdatum) : "keines"}</td>
                      <td>{e.anmerkung}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </>
      )}
    </details>
  );
}
